"""The Qt owner of one pet home: clock, identity leases, saving and lifecycle.

One shared 200 ms timer drives the world; no furniture or resident has its own
timer. Elapsed time comes from a monotonic clock and gaps longer than a few
seconds (sleep, hibernation, a stalled event loop, a clock jump) are dropped,
not caught up, matching the pets' existing "no offline care" rule. Only a trip
goes on meanwhile: it ends by the player's own clock (``trips.catch_up``).

Each resident holds the ordinary ``PetProfileSession`` lease for its identity,
so the same pet cannot also run as a desktop pet, but the session's own care
timer is never started: the world is the only time source. Care values are
written back to the pet profile after the home save, which is the record of
truth if the second write fails.
"""
from __future__ import annotations

import json
import secrets
import uuid
from concurrent.futures import Executor, Future
from dataclasses import replace
from time import monotonic, time
from typing import Callable, TypeVar

from PySide6.QtCore import QObject, Qt, QTimer, Signal

from frontengine.show.pet.pet_profile_session import PetProfileSession
from frontengine.user_setting.pet_game_save import HomeSaveStore, LoadResult
from frontengine.user_setting.pet_profiles import PetProfiles
from frontengine.user_setting.storage_session import StorageBusy
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.retranslate import translate
from frontengine.utils.pet_game import simulation, snapshot, trips
from frontengine.utils.pet_game.behaviour import cancel_activity
from frontengine.utils.pet_game.world import MODES, World

TICK_MS = simulation.STEP_MS
MAX_GAP_MS = 5000             # longer gaps are not simulated
SAVE_DELAY_MS = 800           # coalesces drags and bursts of commands
PERIODIC_SAVE_MS = 30000
RETRY_MS = 5000
_SAVE_EVENTS = {"settled", "placed", "arrived", "settle_failed", "trip_returned", "guest_left"}
_T = TypeVar("_T")


SWITCHING = "switching"           # pause reason while one mode's home is swapped for the other


class _ModePreparation:
    def __init__(self, target: HomeSaveStore) -> None:
        self.target = target
        self.sessions: dict[str, PetProfileSession] = {}
        self.tokens = []


class _PreparedHomeClose:
    def __init__(self, service: HomeService) -> None:
        self.service = service
        self.pets = []

    def cancel(self) -> None:
        service = self.service
        if service._prepared_close is not self:
            return
        for pet in self.pets:
            pet.cancel()
        service._prepared_close = None
        service.resume("closing")

    def finalize(self) -> None:
        service = self.service
        if service._prepared_close is not self:
            return
        if service._executor is not None:
            service._executor.shutdown(wait=True)
        if isinstance(service.store, HomeSaveStore):
            service.store._close_service(service)
        for pet in self.pets:
            pet.finalize()
        service.sessions.clear()
        service.save_timer.stop()
        service._closed = True
        service._prepared_close = None


RETURN_CHECK_MS = 5000          # between looks for pets that were live elsewhere


def _cancel_all(world: World, reason: str) -> None:
    for resident in world.residents.values():
        cancel_activity(world, resident, reason)


def _detached_copy(world: World) -> World:
    """A copy sharing nothing mutable with ``world``: the saved state (the JSON round trip saving
    uses) plus the runtime activities and reservations that cancelling them changes."""
    copy = snapshot.from_dict(json.loads(json.dumps(snapshot.to_dict(world))), world.catalog)
    for identifier, resident in world.residents.items():
        if resident.activity is not None and identifier in copy.residents:
            copy.residents[identifier].activity = replace(resident.activity)
    for identifier, piece in world.furniture.items():
        if identifier in copy.furniture:
            copy.furniture[identifier].users = dict(piece.users)
    return copy


def _take_in(world: World, resident, session: PetProfileSession) -> None:
    """The pet comes under the home's care with what it was outside: the profile is where a desktop pet
    keeps its care, and the home's copy is as old as the day the pet left. Affection is never lost, even
    if the last mirroring into the profile failed. Free arranging keeps its own values."""
    try:
        profile = session.state()
    except (OSError, ValueError, KeyError):
        return
    resident.name = profile.get("name", resident.name)
    if world.sandbox:
        return
    resident.affection = max(resident.affection, int(profile.get("affection", 0)))
    for need, key in (("energy", "energy"), ("fullness", "fullness"), ("mood", "mood")):
        value = profile.get(key)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            resident.needs[need] = max(0, min(100, int(value)))


class HomeService(QObject):
    """Commands go through ``run``; views read ``world`` and listen to signals."""

    ticked = Signal()
    events_ready = Signal(list)
    save_failed = Signal(str)
    saved = Signal()
    running_changed = Signal(bool)
    mode_changed = Signal(str)
    _written = Signal(object, int)      # emitted from the writer thread

    def __init__(self, parent: QObject | None, store: HomeSaveStore, profiles: PetProfiles,
                 clock: Callable[[], float] = monotonic,
                 session_factory: Callable[..., PetProfileSession] = PetProfileSession,
                 executor: Executor | None = None, wall: Callable[[], float] = time) -> None:
        super().__init__(parent)
        self.store, self.profiles, self._wall = store, profiles, wall
        if isinstance(store, HomeSaveStore):
            store._attach_service(self)
        try:
            self.world: World | None = None
            self.sessions: dict[str, PetProfileSession] = {}
            self._pending_mode: _ModePreparation | None = None
            self.pause_reasons: set[str] = {"stopped"}    # nothing runs until start()
            self._clock = clock
            self._session_factory = session_factory
            self._last: float | None = None
            self._dirty = False
            self._closed = False
            self._prepared_close: _PreparedHomeClose | None = None
            self._revision = 0
            self._executor = executor      # None writes synchronously (tests)
            self._future: Future | None = None
            self._pending = False
            self._written.connect(self._on_written, Qt.ConnectionType.QueuedConnection)
            self.timer = QTimer(self)
            self.timer.setInterval(TICK_MS)
            self.timer.timeout.connect(self._tick)
            self.save_timer = QTimer(self)
            self.save_timer.setSingleShot(True)
            self.save_timer.timeout.connect(self._save_soon)
            self.periodic = QTimer(self)
            self.periodic.setInterval(PERIODIC_SAVE_MS)
            self.periodic.timeout.connect(self._periodic_save)
            self.returns = QTimer(self)
            self.returns.setInterval(RETURN_CHECK_MS)
            self.returns.timeout.connect(self._look_for_returns)
            self.returns.start()
        except BaseException:
            if isinstance(store, HomeSaveStore):
                store._detach_service(self)
            raise

    # ----- opening ----------------------------------------------------------------

    def open(self) -> LoadResult:
        """Load the saved home without creating one; a protected save stays untouched."""
        self._require_mutable()
        result = self.store.load()
        if result.world is not None:
            self._adopt_world(result.world)
        return result

    @property
    def mode(self) -> str:
        return self.store.mode

    def switch_mode(self, mode: str) -> LoadResult | None:
        """Transfer modes only after target admission and old-state persistence succeed."""
        self._require_mutable()
        if mode == self.store.mode or mode not in MODES or not self._discard_pending_mode():
            return None
        self.pause(SWITCHING)
        try:
            target = self.store.for_mode(mode)
            self._pending_mode = preparation = _ModePreparation(target)
            target._attach_service(self)
            result = target.load()
            if not self._save_departure('mode_switch'):
                return None
            for session in self.sessions.values():
                token = session._prepare_close()
                if token is None:
                    return None
                preparation.tokens.append(token)
            next_sessions = self._stage_mode_sessions(result.world)
            self._commit_mode(target, result.world, next_sessions, preparation.tokens)
            self._pending_mode = None
            self.mode_changed.emit(mode)
            return result
        except (OSError, ValueError, StorageBusy) as error:
            self._failed(error)
            return None
        finally:
            self._discard_pending_mode()
            self.resume(SWITCHING)

    def _save_departure(self, reason: str) -> bool:
        """Save the home as it is left (activities cancelled); the live world changes only once saved."""
        world = self.world
        if world is None:
            return self.save_now()
        departing = _detached_copy(world)
        _cancel_all(departing, reason)
        if not self._save_world(departing):
            return False
        _cancel_all(world, reason)
        return True

    def _stage_mode_sessions(self, world: World | None) -> dict[str, PetProfileSession]:
        sessions = {}
        for identifier in sorted(world.residents if world else ()):
            if identifier in self.sessions:
                sessions[identifier] = self.sessions[identifier]
                continue
            try:
                session = self._session_factory(self, identifier, self.profiles)
            except ValueError:
                cancel_activity(world, world.residents[identifier], 'active_elsewhere')
                world.residents[identifier].away = True
                continue
            session.pause()
            self._pending_mode.sessions[identifier] = session
            sessions[identifier] = session
            _take_in(world, world.residents[identifier], session)
        return sessions

    def _commit_mode(self, target: HomeSaveStore, world: World | None,
                     sessions: dict[str, PetProfileSession], tokens: list) -> None:
        old = self.store
        old._close_service(self)
        for token in tokens:
            if token.session.identifier in sessions:
                token.cancel()
                token.session.pause()
            else:
                token.finalize()
        self.store, self.world, self.sessions = target, world, sessions

    def _discard_pending_mode(self) -> bool:
        preparation = self._pending_mode
        if preparation is None:
            return True
        for token in preparation.tokens:
            token.cancel()
        preparation.tokens.clear()
        for identifier, session in list(preparation.sessions.items()):  # NOSONAR - the loop pops from the dict
            if session.close():
                preparation.sessions.pop(identifier)
        if preparation.sessions:
            return False
        preparation.target._close_service(self)
        self._pending_mode = None
        return True

    def restore_backup(self) -> LoadResult:
        self._require_mutable()
        result = self.store.restore_backup()
        if result.world is not None:
            self._adopt_world(result.world)
            self.schedule_save()
        return result

    def create_home(self, screen: str, x: int, y: int, width_cells: int, seed: int | None = None,
                    furnish: bool = False, home: str | None = None) -> World:
        """Start a new home with the starter kit (set out at once with ``furnish``); never replaces one.

        ``home`` fixes the home's identity (weather and commissions are seeded from it) for replays.
        """
        self._require_mutable()
        if self.world is not None:
            raise ValueError("A home is already open")
        world = World(self.store.catalog, home or uuid.uuid4().hex, self.store.mode,
                      secrets.randbits(63) if seed is None else seed)
        zone = world.add_zone(screen, x, y, width_cells)
        if world.mode == "manage":
            world.grant_starter_kit()
            if furnish:
                world.furnish(zone)
        self._adopt_world(world)
        self.save_now()
        return world

    def _adopt_world(self, world: World) -> None:
        self.world = world
        for identifier in sorted(world.residents):
            resident = world.residents[identifier]
            if self._lease(identifier):
                _take_in(world, resident, self.sessions[identifier])
            else:
                cancel_activity(world, resident, "active_elsewhere")
                resident.away = True

    def retry_leases(self) -> list[str]:
        """Bring back parked residents whose identity is no longer live elsewhere."""
        self._require_mutable()
        returned = []
        for identifier in sorted(self.world.residents if self.world else ()):
            if identifier not in self.sessions and self._lease(identifier, quiet=True):
                resident = self.world.residents[identifier]
                _take_in(self.world, resident, self.sessions[identifier])
                resident.away = False
                returned.append(identifier)
        return returned

    def _look_for_returns(self) -> None:
        """A pet that was live elsewhere is let back in once it no longer is."""
        if self.world is None or self._closed or self._prepared_close is not None or self._pending_mode is not None:
            return
        if any(resident.away for resident in self.world.residents.values()) and self.retry_leases():
            self._publish()
            self.schedule_save()

    def _lease(self, identifier: str, quiet: bool = False) -> bool:
        """Hold the identity like a desktop pet would; never start its care timer."""
        try:
            session = self._session_factory(self, identifier, self.profiles)
        except ValueError as error:
            log = front_engine_logger.debug if quiet else front_engine_logger.warning
            log(f"[PetHome] resident {identifier} unavailable: {error}")
            return False
        session.pause()
        self.sessions[identifier] = session
        return True

    # ----- residents --------------------------------------------------------------

    def adopt(self, identifier: str, zone: str | None = None) -> str:
        """Move a saved pet into the home; the pet must not be live elsewhere."""
        self._require_mutable()
        if self.world is None:
            return "no_home"
        if identifier in self.world.residents:
            return "duplicate"
        if identifier not in self.sessions and not self._lease(identifier):
            return "active_elsewhere"
        target = zone or next(iter(self.world.zones))
        result = self.world.add_resident(self.sessions[identifier].state(), target)
        if result != "accepted":
            if self.sessions[identifier].close():
                self.sessions.pop(identifier)
            return result
        self.schedule_save()
        return result

    def release(self, identifier: str) -> str:
        """Move a resident out; its care values go back to the profile first."""
        self._require_mutable()
        if self.world is None or identifier not in self.world.residents:
            return "unknown"
        if not self._mirror(identifier):
            return "save_failed"
        session = self.sessions.get(identifier)
        token = session._prepare_close() if session is not None else None
        if session is not None and token is None:
            return "save_failed"
        result = self.world.remove_resident(identifier)
        if token is not None:
            if result == 'accepted':
                token.finalize()
                self.sessions.pop(identifier)
            else:
                token.cancel()
        self.schedule_save()
        return result

    def _mirror(self, identifier: str) -> bool:
        """Copy home-owned care values into the profile through its single session.

        Free arranging is a playground: nothing done there reaches the pet's profile.
        """
        session = self.sessions.get(identifier)
        resident = self.world.residents.get(identifier) if self.world else None
        if session is None or resident is None:
            return True
        try:
            resident.name = session.profiles.get(identifier)["name"]          # renamed since
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            pass
        if self.world.sandbox:
            return True
        companion = session.companion
        companion.energy = resident.needs["energy"]
        companion.hunger.value = resident.needs["fullness"]
        companion.mood.value = resident.needs["mood"]
        companion.growth.affection = resident.affection
        return session.flush()

    # ----- commands and time --------------------------------------------------------

    def run(self, command: Callable[[World], _T]) -> _T:
        """Apply one player command to the world and persist it soon."""
        self._require_mutable()
        if self.world is None:
            raise ValueError("No home is open")
        result = command(self.world)
        self._publish()
        self.schedule_save()
        return result

    def send_on_trip(self, identifier: str, destination: str) -> str:
        """The one command that needs the player's clock: when the pet is due back, whatever the home does."""
        return self.run(lambda world: trips.depart(world, identifier, destination, int(self._wall())))

    def _require_mutable(self) -> None:
        if self._closed or self._prepared_close is not None:
            raise ValueError("Home is closing or closed")

    @property
    def running(self) -> bool:
        return self.timer.isActive()

    def start(self) -> None:
        self._set_paused("stopped", False)

    def pause(self, reason: str) -> None:
        self._set_paused(reason, True)

    def resume(self, reason: str) -> None:
        self._set_paused(reason, False)

    def _set_paused(self, reason: str, paused: bool) -> None:
        if paused:
            self.pause_reasons.add(reason)
        else:
            self.pause_reasons.discard(reason)
        should_run = (self.world is not None and not self.pause_reasons
                      and not self._closed and self._prepared_close is None)
        if should_run and not self.timer.isActive():
            trips.catch_up(self.world, int(self._wall()))       # trips go on while the home stands still
            self._last = self._clock()
            self.timer.start()
            self.periodic.start()
            self.running_changed.emit(True)
        elif not should_run and self.timer.isActive():
            self.timer.stop()
            self.periodic.stop()
            self._last = None
            self.running_changed.emit(False)
            self.schedule_save()

    def _tick(self) -> None:
        if self._closed or self._prepared_close is not None:
            return
        now = self._clock()
        elapsed = int(round((now - self._last) * 1000)) if self._last is not None else 0
        self._last = now
        if 0 < elapsed <= MAX_GAP_MS and self.world is not None:
            simulation.advance(self.world, elapsed)
            self._dirty = True
        elif elapsed > MAX_GAP_MS and self.world is not None:
            trips.catch_up(self.world, int(self._wall()))
        self._publish()

    def _publish(self) -> None:
        events = self.world.drain_events() if self.world is not None else []
        if events:
            self.events_ready.emit(events)
            if any(event["kind"] in _SAVE_EVENTS for event in events):
                self.schedule_save()
        self.ticked.emit()

    # ----- saving --------------------------------------------------------------------

    def schedule_save(self) -> None:
        self._dirty = True
        self._revision += 1
        if not self._closed and self._prepared_close is None:
            self.save_timer.start(SAVE_DELAY_MS)

    def _periodic_save(self) -> None:
        if self._dirty:
            self._save_soon()

    def _save_soon(self) -> None:
        """Encode on the GUI thread, write on the worker; one write in flight, latest wins."""
        if self._closed or self._prepared_close is not None:
            return
        if self._executor is None:
            self.save_now()
            return
        if self.world is None:
            return
        if self._future is not None:
            self._pending = True
            return
        try:
            data = self.store.encode(self.world)
        except ValueError as error:
            self._failed(error)
            return
        revision = self._revision
        self._future = self._executor.submit(self.store.write_encoded, data)
        self._future.add_done_callback(lambda future: self._written.emit(future, revision))

    def _on_written(self, future: Future, revision: int) -> None:
        if future is not self._future:
            return
        self._future = None
        error = future.exception()
        if error is not None:
            self._failed(error)
        else:
            self._succeeded(revision)
        if self._pending and not self._closed:
            self._pending = False
            self._save_soon()

    def _failed(self, error: object) -> None:
        front_engine_logger.warning(f"[PetHome] save failed: {error!r}")
        self.save_failed.emit(str(error))
        if not self._closed:
            self.save_timer.start(RETRY_MS)

    def _succeeded(self, revision: int) -> bool:
        mirrored = True
        for identifier in sorted(self.sessions):      # every profile, even after a failure
            mirrored = self._mirror(identifier) and mirrored
        if not mirrored:
            self._dirty = True
            self._failed(translate("pet_profile_save_failed", "Could not save the latest pet state."))
            return False
        if revision == self._revision:
            self._dirty = False
        self.saved.emit()
        return True

    def save_now(self) -> bool:
        """Blocking save (shutdown, tests): home first, then profiles; failure keeps memory."""
        return self._save_world(self.world)

    def _save_world(self, world: World | None) -> bool:
        """Blocking save of ``world`` (the live one or a prepared copy of it)."""
        if self._closed:
            return True
        self.save_timer.stop()
        future, self._future = self._future, None
        self._pending = False
        if future is not None:
            try:
                future.result()
            except (OSError, ValueError) as error:
                self._failed(error)
                return False
        if world is None:
            return True
        revision = self._revision
        try:
            self.store.save(world)
        except (OSError, ValueError) as error:
            self._failed(error)
            return False
        return self._succeeded(revision)

    def shutdown(self) -> bool:
        """Stop time, cancel activities without rewards, save and release identities."""
        if self._closed:
            return True
        prepared = self._prepare_close()
        if prepared is None:
            return False
        prepared.finalize()
        return True

    def _prepare_close(self) -> _PreparedHomeClose | None:
        if self._closed or self._prepared_close is not None:
            return None
        if not self._discard_pending_mode():
            return None
        prepared = self._prepared_close = _PreparedHomeClose(self)
        self.pause("closing")
        if self.world is not None:
            for identifier in sorted(self.world.residents):
                cancel_activity(self.world, self.world.residents[identifier], "closing")
        if not self.save_now():
            prepared.cancel()
            return None
        for identifier in sorted(self.sessions):
            pet = self.sessions[identifier]._prepare_close()
            if pet is None:
                prepared.cancel()
                return None
            prepared.pets.append(pet)
        return prepared
