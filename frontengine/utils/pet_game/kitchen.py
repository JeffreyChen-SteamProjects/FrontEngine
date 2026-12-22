"""Cooking: dishes made at a kitchen workstation and what they do for the pet that eats them.

A dish is an item with ``meal`` effects. A pet that sits down at a table takes one from
storage by itself, its favourite first; a dish an open commission still needs is left
alone. A home with a kitchen keeps itself supplied: while there are fewer dishes than
pets, or hardly any vegetables, the next pet looking for a job sees to that first.
Nothing here is required - without a kitchen, meals work exactly as before.
"""
from __future__ import annotations

import hashlib
from typing import TYPE_CHECKING

from frontengine.utils.pet_companion.stats import MAX_AFFECTION

if TYPE_CHECKING:
    from frontengine.utils.pet_game.catalog import Catalog, ItemDefinition, Recipe
    from frontengine.utils.pet_game.resident import Resident
    from frontengine.utils.pet_game.world import World

COOKING = "cooking"
VEGETABLE = "vegetable"
VEGETABLES_KEPT = 4              # below this the garden comes first in a home with a kitchen
FAVOURITE_MOOD, FAVOURITE_AFFECTION = 8, 1


def dishes(catalog: Catalog) -> list[ItemDefinition]:
    return [item for item in catalog.items.values() if item.meal]


def favourite_dish(catalog: Catalog, identifier: str) -> str | None:
    """The dish a pet loves, fixed by its identity; a new dish changes it only for the pets that prefer the new one."""
    names = [item.identifier for item in dishes(catalog)]
    return max(names, key=lambda name: hashlib.sha256(f"{identifier}|{name}".encode("ascii")).digest(),
               default=None)


def has_kitchen(world: World) -> bool:
    return any(world.definition(piece).profession == COOKING for piece in world.furniture.values())


def dishes_known(world: World) -> int:
    """How many different dishes this home has cooked."""
    names = {item.identifier for item in dishes(world.catalog)}
    return sum(1 for recipe in world.catalog.recipes.values()
               if names & set(recipe.outputs) and world.progress.stats.get("settled:" + recipe.identifier, 0))


def queued(world: World, item: str) -> int:
    """How many of ``item`` the open work orders will still make."""
    total = 0
    for task in world.tasks.values():
        if task.open:
            outputs = world.catalog.recipes[task.recipe].outputs
            total += (task.units - task.done) * outputs.get(item, 0)
    return total


def spare(world: World, item: str) -> int:
    """What is in storage beyond what today's open commissions ask for."""
    promised = sum(offer["count"] for offer in world.progress.commissions["offers"]
                   if offer["item"] == item and not offer["done"])
    return world.ledger.available(item) - promised


def _coming(world: World, item: str) -> int:
    return world.ledger.available(item) + queued(world, item)


def wanted(world: World, recipe: Recipe) -> bool:
    """Whether the home's own kitchen needs this job done next."""
    if not has_kitchen(world):
        return False
    if recipe.profession == COOKING:
        return sum(_coming(world, item.identifier) for item in dishes(world.catalog)) < len(world.residents)
    return VEGETABLE in recipe.outputs and _coming(world, VEGETABLE) < VEGETABLES_KEPT


def dish_stock(world: World, recipe: Recipe) -> int:
    """How much of a cooking recipe's dish is there already, so pets cook what is running out; 0 for other jobs."""
    if recipe.profession != COOKING:
        return 0
    return sum(_coming(world, item) for item in recipe.outputs)


def choose_dish(world: World, resident: Resident) -> str | None:
    """The favourite when there is one to spare, otherwise what does this pet the most good now."""
    favourite = favourite_dish(world.catalog, resident.identifier)
    best = None
    for dish in dishes(world.catalog):
        if spare(world, dish.identifier) <= 0:
            continue
        gain = sum(min(amount, 100 - resident.needs[need]) for need, amount in dish.meal.items())
        rank = (dish.identifier == favourite, gain, dish.identifier)
        if best is None or rank > best:
            best = rank
    return best[2] if best is not None else None


def serve(world: World, resident: Resident, transaction: str) -> str | None:
    """Take one dish from storage for this meal and give its effects at once; None without a dish."""
    dish = choose_dish(world, resident)
    if dish is None or world.ledger.apply(transaction, "meal", items={dish: -1}) != "accepted":
        return None
    for need, amount in world.catalog.items[dish].meal.items():
        resident.needs[need] = min(100, resident.needs[need] + amount)
    loved = dish == favourite_dish(world.catalog, resident.identifier)
    if loved:
        resident.needs["mood"] = min(100, resident.needs["mood"] + FAVOURITE_MOOD)
        resident.affection = min(MAX_AFFECTION, resident.affection + FAVOURITE_AFFECTION)
    world.emit("served", resident=resident.identifier, dish=dish, favourite=loved)
    return dish
