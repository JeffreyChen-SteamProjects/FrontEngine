"""Neighbours who drop by: a pet from next door greets everyone and leaves a small gift.

Who comes, and when, follows from the home's identity and the day, so only the last visit has to be
remembered: after a restart in the middle of one the neighbour simply comes in again, and the gift
is paid once, under the day's own transaction. When nobody is at home they come another day.

The guest is not a resident: it has no needs, takes no commands and is never saved.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from frontengine.utils.pet_game import merchant
from frontengine.utils.pet_game.catalog import NEEDS
from frontengine.utils.pet_game.resident import Activity, Resident, step_towards
from frontengine.utils.pet_game.schedule import HOUR_MS, game_day, game_hour

if TYPE_CHECKING:
    from frontengine.utils.pet_game.world import World

NEIGHBOURS = {"pip": "Pip", "momo": "Momo", "hazel": "Hazel", "taro": "Taro", "luna": "Luna", "coco": "Coco"}
# Part of every neighbour's identity, chosen so that each of them is drawn as a different character.
STREET = "neighbour 418"
GIFTS = (("flower", 2), ("herb", 3), ("wood", 4), ("vegetable", 3), ("flour", 3), ("pebble", 1), ("shell", 1))
KEEPSAKES = (("paper_fan", 1), ("snow_globe", 1), ("music_box", 1))
KEEPSAKE_EVERY = 4                  # a neighbour's every fourth visit brings something better
FIRST_DAY, VISIT_HOURS = 2, 2
VISITS_IN_256 = 150                 # a little more than every other day
CHECK_MS = 5000
GREET_MS, REST_MS = 5000, 7000
COMPANY, CHEER = 12, 4              # what a greeting does for the pet that lives here
BESIDE_MILLI = 40_000


@dataclass(frozen=True)
class Call:
    """One day's visit, before anyone has come."""

    neighbour: str
    day: int
    hour: int
    pick: int


@dataclass
class Visit:
    call: Call
    until_ms: int
    greeted: set[str] = field(default_factory=set)
    strolls: int = 0


def expected(home: str, day: int) -> Call | None:
    """Who comes on this day, or None on a quiet one."""
    digest = hashlib.sha256(f"{home}|guest|{day}".encode("ascii")).digest()
    if day < FIRST_DAY or digest[0] >= VISITS_IN_256:
        return None
    return Call(list(NEIGHBOURS)[digest[1] % len(NEIGHBOURS)], day, 10 + digest[2] % 9, digest[3])


def guest_identity(neighbour: str) -> str:
    """A fixed identity, so a neighbour always looks the same (it is drawn as a built-in character)."""
    return hashlib.sha256(f"{STREET}|{neighbour}".encode("ascii")).hexdigest()[:32]


def update(world: World) -> None:
    """Called every simulation step; nobody comes while the home's automation is off."""
    if world.guest is not None:
        _stay(world, world.guest, world.visit)
    elif world.automatic and world.time_ms % CHECK_MS == 0:
        merchant.announce(world)
        _open_door(world)


def _open_door(world: World) -> None:
    today = game_day(world.time_ms)
    call = expected(world.home, today)
    if call is None or not call.hour <= game_hour(world.time_ms) < call.hour + VISIT_HOURS:
        return
    if any(card["day"] >= today for key, card in world.progress.guests.items() if key in NEIGHBOURS):
        return
    zone = next((world.residents[key].zone for key in sorted(world.residents)
                 if world.residents[key].present and world.residents[key].zone not in world.offline_zones), None)
    if zone is None:
        return
    name = NEIGHBOURS[call.neighbour]
    world.guest = Resident(guest_identity(call.neighbour), name, zone, world.entrance_x(zone), dict.fromkeys(NEEDS, 100))
    world.visit = Visit(call, world.time_ms + VISIT_HOURS * HOUR_MS)
    world.emit("guest_arrived", resident=world.guest.identifier, name=name)


def _stay(world: World, guest: Resident, visit: Visit) -> None:
    if guest.zone not in world.zones or guest.zone in world.offline_zones:
        _say_goodbye(world, guest, visit)             # its screen is gone: it was here all the same
        return
    activity = guest.activity
    if activity is None:
        guest.activity = _next(world, guest, visit)
    elif activity.phase == "moving":
        if step_towards(guest, activity.target_x):
            _reached(world, guest, visit)
    elif world.time_ms >= activity.until_ms:
        guest.activity = None


def _next(world: World, guest: Resident, visit: Visit) -> Activity:
    """Say hello to whoever has not been greeted, look around, and leave when the time is up."""
    if world.time_ms >= visit.until_ms:
        return Activity("visit", "leaving", target_x=world.entrance_x(guest.zone))
    limit = world.zones[guest.zone].width_pixels * 1000 - 1
    hosts = sorted((abs(host.x_milli - guest.x_milli), key) for key, host in world.residents.items()
                   if key not in visit.greeted and host.zone == guest.zone and host.present)
    if hosts:
        host = world.residents[hosts[0][1]]
        side = -BESIDE_MILLI if host.x_milli > guest.x_milli else BESIDE_MILLI
        return Activity("greet", "visiting", partner=host.identifier, target_x=max(0, min(limit, host.x_milli + side)))
    visit.strolls += 1
    return Activity("wander", "visiting", target_x=(visit.call.pick * 7919 + visit.strolls * 104_729_000) % (limit + 1))


def _reached(world: World, guest: Resident, visit: Visit) -> None:
    activity = guest.activity
    if activity.reason == "leaving":
        _say_goodbye(world, guest, visit)
        return
    activity.phase, activity.started_ms = "using", world.time_ms
    activity.until_ms = world.time_ms + (GREET_MS if activity.kind == "greet" else REST_MS)
    host = world.residents.get(activity.partner) if activity.partner else None
    if host is None:
        return
    visit.greeted.add(host.identifier)
    if host.present:
        guest.facing = 1 if host.x_milli >= guest.x_milli else -1
        if host.activity is None or host.activity.kind in ("idle", "wander"):
            host.facing = -guest.facing
        for need, amount in (("social", COMPANY), ("mood", CHEER)):
            host.needs[need] = min(100, host.needs[need] + amount)
        world.emit("guest_greeted", resident=guest.identifier, host=host.identifier)


def gift_for(call: Call, visits_before: int) -> tuple[str, int]:
    pool = KEEPSAKES if (visits_before + 1) % KEEPSAKE_EVERY == 0 else GIFTS
    return pool[call.pick % len(pool)]


def _say_goodbye(world: World, guest: Resident, visit: Visit) -> None:
    call = visit.call
    item, count = gift_for(call, world.progress.guests.get(call.neighbour, {}).get("count", 0))
    world.ledger.apply(f"guest:{call.day}", "guest", items={item: count})
    world.progress.record_guest(call.neighbour, call.day)
    world.guest = world.visit = None
    world.emit("guest_left", resident=guest.identifier, name=guest.name, item=item, count=count)
