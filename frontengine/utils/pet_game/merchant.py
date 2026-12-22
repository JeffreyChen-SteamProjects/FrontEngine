"""The travelling merchant: every few days a cart stands in the home, with furniture the shop never has.

Which day and which pieces follow from the home's identity and the calendar, so there is nothing to
save and nothing to miss for good: every piece comes round again.
"""
from __future__ import annotations

import hashlib
from typing import TYPE_CHECKING

from frontengine.utils.pet_game.schedule import game_day

if TYPE_CHECKING:
    from frontengine.utils.pet_game.catalog import FurnitureDefinition
    from frontengine.utils.pet_game.world import World

MERCHANT = "merchant"               # its record beside the neighbours' in the saved progress
EVERY_DAYS, FIRST_DAY = 4, 2
STOCK = 3                           # pieces on the cart
CART_CELLS = 3


def _first_visit(home: str) -> int:
    return FIRST_DAY + hashlib.sha256(f"{home}|merchant".encode("ascii")).digest()[0] % EVERY_DAYS


def _visit_number(world: World) -> int | None:
    """0 for the first visit, 1 for the second...; None on days without one."""
    since = game_day(world.time_ms) - _first_visit(world.home)
    return since // EVERY_DAYS if since >= 0 and since % EVERY_DAYS == 0 else None


def here(world: World) -> bool:
    return not world.sandbox and _visit_number(world) is not None


def next_day(world: World) -> int:
    """The game day of the next visit, today's not counted."""
    today, first = game_day(world.time_ms), _first_visit(world.home)
    return first if today < first else today + EVERY_DAYS - (today - first) % EVERY_DAYS


def goods(world: World) -> list[FurnitureDefinition]:
    return [definition for definition in world.catalog.furniture.values() if definition.merchant]


def stock(world: World) -> list[str]:
    """What is on the cart today, a different part of the goods each visit; empty while it is away."""
    everything = [definition.identifier for definition in goods(world)]
    number = _visit_number(world)
    if world.sandbox or number is None or not everything:
        return []
    start = number * STOCK
    return [everything[(start + step) % len(everything)] for step in range(min(STOCK, len(everything)))]


def refusal(world: World, definition: FurnitureDefinition) -> str | None:
    """Why the piece cannot be bought now, or None; anything the shop always has is never refused here."""
    if not definition.merchant or world.sandbox or definition.identifier in stock(world):
        return None
    return "merchant_away"


def announce(world: World) -> None:
    """Say once a visit that the cart is here."""
    today = game_day(world.time_ms)
    if here(world) and world.progress.guests.get(MERCHANT, {}).get("day", 0) < today:
        world.progress.record_guest(MERCHANT, today)
        world.emit("merchant_arrived")


def stand(world: World, zone: str) -> int | None:
    """The cell where the cart stands in this zone: free floor, as far from the entrance as there is."""
    if not here(world) or zone != next((key for key in world.zones if key not in world.offline_zones), None):
        return None
    room = world.zones[zone]
    taken = {room.entrance, *room.restricted}
    for piece, definition in world.in_zone(zone):
        taken.update(range(piece.cell, piece.cell + definition.width))
    fitting = [cell for cell in range(room.width_cells - CART_CELLS + 1)
               if not taken.intersection(range(cell, cell + CART_CELLS))]
    return max(fitting, key=lambda cell: abs(cell - room.entrance), default=None)
