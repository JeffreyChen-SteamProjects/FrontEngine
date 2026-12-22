"""Trips: a pet leaves with a packed lunch and comes back with a souvenir and a postcard.

The home's clock only runs while FrontEngine does, but a trip goes on without it: ``back_at``
remembers when the pet is due by the player's own clock, and ``catch_up`` shortens what is left
after a pause or a restart. It never makes a trip longer, so a clock set back costs nothing.

While away the pet's needs stand still. Calling it home early returns the lunch and brings no
souvenir; nothing else is lost.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from frontengine.utils.pet_companion.stats import MAX_AFFECTION
from frontengine.utils.pet_game import goals, kitchen
from frontengine.utils.pet_game.behaviour import URGENT_ENERGY, URGENT_FULLNESS, cancel_activity
from frontengine.utils.pet_game.resident import Trip
from frontengine.utils.pet_game.schedule import HOUR_MS, game_day

if TYPE_CHECKING:
    from frontengine.utils.pet_game.resident import Resident
    from frontengine.utils.pet_game.world import World

TRIP_CHANGES = {"mood": 20, "social": 10, "energy": -15, "hygiene": -15}
TIRED_FLOOR = 40                # coming home never leaves a pet below this
FINDS = 2                       # at most this many of the place's material, on top of the souvenir


@dataclass(frozen=True)
class Destination:
    identifier: str
    fallback: str
    unlock_level: int
    hours: int                  # of the home's day
    souvenir: str
    material: str               # what a pet may pick up on the way

    @property
    def label_key(self) -> str:
        return "pet_game_trip_" + self.identifier

    @property
    def duration_ms(self) -> int:
        return self.hours * HOUR_MS


DESTINATIONS = {place.identifier: place for place in (
    Destination("park", "Park", 1, 6, "pebble", "flower"),
    Destination("beach", "Beach", 2, 10, "shell", "herb"),
    Destination("forest", "Forest", 3, 12, "pinecone", "wood"),
    Destination("mountain", "Mountains", 5, 18, "snow_globe", "herb"),
    Destination("old_town", "Old town", 6, 24, "paper_fan", "flour"),
)}


def refusal(world: World, resident: Resident, destination: str) -> str | None:
    """Why this pet cannot leave for there now, or None."""
    place = DESTINATIONS.get(destination)
    if place is None:
        return "unknown"
    if not resident.present:
        return resident.absence
    if not goals.unlocked(world, place.unlock_level):
        return "locked"
    if resident.needs["energy"] <= URGENT_ENERGY or resident.needs["fullness"] <= URGENT_FULLNESS:
        return "needs_care"
    if not world.sandbox and kitchen.choose_dish(world, resident) is None:
        return "no_lunch"
    return None


def depart(world: World, identifier: str, destination: str, now: int = 0) -> str:
    """Send a pet off; ``now`` is the player's clock in whole seconds (0 when nobody supplies one)."""
    resident = world.residents.get(identifier)
    if resident is None:
        return "unknown"
    reason = refusal(world, resident, destination)
    if reason is not None:
        return reason
    lunch, trip = kitchen.choose_dish(world, resident), world.new_id("j")
    if lunch is not None:
        packed = world.ledger.apply(trip + ":lunch", "trip", items={lunch: -1})
        if packed != "accepted":
            return packed
    place = DESTINATIONS[destination]
    resident.commands.clear()
    cancel_activity(world, resident, "trip")
    back_at = now + place.duration_ms // 1000 if now > 0 else 0
    resident.trip = Trip(trip, destination, world.time_ms + place.duration_ms, back_at, lunch)
    world.emit("trip_started", resident=identifier, destination=destination)
    return "accepted"


def recall(world: World, identifier: str) -> str:
    """Call a pet home before its time: the lunch comes back, no souvenir does."""
    resident = world.residents.get(identifier)
    if resident is None:
        return "unknown"
    trip = resident.trip
    if trip is None:
        return "not_on_trip"
    unpack(world, resident)
    _arrive(world, resident)
    world.emit("trip_ended", resident=identifier, destination=trip.destination)
    return "accepted"


def unpack(world: World, resident: Resident) -> None:
    """The lunch of a trip that ends early goes back into storage."""
    trip = resident.trip
    if trip is not None and trip.lunch in world.catalog.items:
        world.ledger.apply(trip.identifier + ":unpacked", "trip", items={trip.lunch: 1})


def update(world: World) -> None:
    """Called every simulation step: whoever is due comes home."""
    for identifier in sorted(world.residents):
        resident = world.residents[identifier]
        if resident.trip is not None and world.time_ms >= resident.trip.back_ms:
            _come_home(world, resident)


def catch_up(world: World, now: int) -> None:
    """The player's clock went on while the home stood still: shorten every trip to match it."""
    for resident in world.residents.values():
        trip = resident.trip
        if trip is not None and trip.back_at:
            left = max(0, trip.back_at - now) * 1000
            trip.back_ms = min(trip.back_ms, world.time_ms + left)


def settle_loaded(world: World) -> None:
    """After loading: a place that no longer exists ends the trip, and none can last longer than it should."""
    for resident in world.residents.values():
        trip = resident.trip
        if trip is None:
            continue
        place = DESTINATIONS.get(trip.destination)
        if place is None:
            resident.trip = None
        else:
            trip.back_ms = min(trip.back_ms, world.time_ms + place.duration_ms)


def _arrive(world: World, resident: Resident) -> None:
    """Back inside the door, free to choose what to do next."""
    resident.trip = None
    resident.x_milli = world.entrance_x(resident.zone)
    resident.decide_after_ms = world.time_ms


def _come_home(world: World, resident: Resident) -> None:
    trip, place = resident.trip, DESTINATIONS[resident.trip.destination]
    found = {place.souvenir: 1}
    extra = world.rng.randint(0, FINDS)
    if extra:
        found[place.material] = extra
    world.ledger.apply(trip.identifier + ":souvenir", "trip", items=found)
    _arrive(world, resident)
    lunch = world.catalog.items.get(trip.lunch) if trip.lunch else None
    for need, amount in (lunch.meal if lunch is not None else {}).items():
        resident.needs[need] = min(100, resident.needs[need] + amount)
    for need, change in TRIP_CHANGES.items():
        value = resident.needs[need]
        resident.needs[need] = min(100, value + change) if change > 0 else max(min(value, TIRED_FLOOR), value + change)
    resident.affection = min(MAX_AFFECTION, resident.affection + 1)
    world.progress.record_postcard(place.identifier, resident.identifier, game_day(world.time_ms))
    world.emit("trip_returned", resident=resident.identifier, destination=place.identifier,
               souvenir=place.souvenir, material=place.material, extra=extra)
