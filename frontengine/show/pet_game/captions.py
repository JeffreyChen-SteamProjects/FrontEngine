"""Words for what a resident is doing, shared by the overview card and the desktop card."""
from __future__ import annotations

from typing import TYPE_CHECKING

from frontengine.utils.multi_language.retranslate import translate
from frontengine.utils.pet_game import kitchen
from frontengine.utils.pet_game.catalog import FURNITURE_PREFIX
from frontengine.utils.pet_game.resident import Resident
from frontengine.utils.pet_game.trips import DESTINATIONS

if TYPE_CHECKING:
    from frontengine.utils.pet_game.commission_work import Dispatch
    from frontengine.utils.pet_game.world import World

NEED_KEYS = (("energy", "pet_home_energy", "Energy"), ("fullness", "pet_home_fullness", "Fullness"),
             ("mood", "pet_home_mood", "Mood"), ("comfort", "pet_home_comfort", "Comfort"),
             ("social", "pet_home_social", "Company"), ("hygiene", "pet_home_hygiene", "Cleanliness"))
FRIENDS_SHOWN = 3


def result_text(code: str) -> str:
    return translate("pet_home_result_" + code, code)


def activity_text(resident: Resident, world: World | None = None) -> str:
    """Current activity with its reason and time left, plus why the last command was declined."""
    if resident.trip is not None:
        text = trip_text(world, resident)
    elif resident.away:
        text = result_text("active_elsewhere")
    elif resident.parked:
        text = result_text("parked")
    else:
        text = _doing_text(resident, world)
    if resident.last_refusal:
        text += "\n" + translate("pet_home_refused", "Declined: {reason}").format(
            reason=result_text(resident.last_refusal))
    return text


def _doing_text(resident: Resident, world: World | None) -> str:
    """What a pet at home is doing, why, and for how much longer."""
    activity = resident.activity
    if activity is None:
        return translate("pet_home_activity_idle", "idle")
    text = translate("pet_home_activity_" + activity.kind, activity.kind)
    if activity.dish is not None and world is not None:
        text = translate("pet_home_eating_dish", "Eating: {dish}").format(dish=item_label(world, activity.dish))
    if activity.reason:
        text = translate("pet_home_activity_line", "{activity} ({reason})").format(
            activity=text, reason=translate("pet_home_reason_" + activity.reason, activity.reason))
    left = time_left_ms(world, resident) if world is not None else None
    if left:
        text += " · " + translate("pet_home_time_left", "about {minutes} min left").format(
            minutes=max(1, round(left / 60000)))
    return text


def place_label(destination: str) -> str:
    place = DESTINATIONS.get(destination)
    return translate(place.label_key, place.fallback) if place is not None else destination


def trip_text(world: World | None, resident: Resident) -> str:
    """Where a travelling pet is and when it is due."""
    trip = resident.trip
    text = translate("pet_home_on_trip", "On a trip: {place}").format(place=place_label(trip.destination))
    if world is None:
        return text
    return text + " · " + translate("pet_home_time_left", "about {minutes} min left").format(
        minutes=max(1, round((trip.back_ms - world.time_ms) / 60000)))


def time_left_ms(world: World, resident: Resident) -> int | None:
    """Real milliseconds until a timed activity or the current unit of work ends, when known."""
    activity = resident.activity
    if activity is None:
        return None
    if activity.kind == "work" and activity.task in world.tasks:
        task = world.tasks[activity.task]
        return world.catalog.recipes[task.recipe].duration_ms - task.progress_ms
    if activity.until_ms is not None:
        return max(0, activity.until_ms - world.time_ms)
    return None


def traits_text(resident: Resident) -> str:
    names = ", ".join(translate("pet_game_trait_" + trait, trait) for trait in resident.traits)
    return translate("pet_home_traits", "Personality: {traits}").format(traits=names or "—")


def friends_text(world: World, resident: Resident) -> str:
    """Closest companions first; the line is empty for a pet living alone."""
    scores = []
    for other in world.residents.values():
        if other is not resident:
            scores.append((-world.relation(resident.identifier, other.identifier), other.name))
    if not scores:
        return ""
    parts = [f"{name} ({-score:+d})" for score, name in sorted(scores)[:FRIENDS_SHOWN]]
    return translate("pet_home_friends", "Friends: {names}").format(names=", ".join(parts))


def item_label(world: World, name: str) -> str:
    """Display name of a stack: an item, or furniture kept in storage."""
    if name.startswith(FURNITURE_PREFIX):
        definition = world.catalog.furniture.get(name.removeprefix(FURNITURE_PREFIX))
        return translate(definition.label_key, definition.fallback) if definition else name
    item = world.catalog.items.get(name)
    return translate(item.label_key, item.fallback) if item else name


def meal_text(world: World, dish: str) -> str:
    """What a dish does for the pet that eats it, as ``Comfort +15 · Fullness +10``."""
    meal = world.catalog.items[dish].meal
    return " · ".join(f"{translate(key, fallback)} +{meal[need]}" for need, key, fallback in NEED_KEYS if need in meal)


def favourite_text(world: World, resident: Resident) -> str:
    """The dish it loves; empty while the home has no kitchen to cook it in."""
    dish = kitchen.favourite_dish(world.catalog, resident.identifier) if kitchen.has_kitchen(world) else None
    if dish is None:
        return ""
    return translate("pet_home_favourite_dish", "Favourite dish: {dish}").format(dish=item_label(world, dish))


def wish_text(world: World, resident: Resident) -> str:
    """What the resident would love right now, worded with how to make it happen."""
    wish = world.progress.wishes.get(resident.identifier, {}).get("wish")
    if not wish:
        return ""
    return translate("pet_home_wish", "Wishes for: {wish}").format(
        wish=translate("pet_game_wish_" + wish, wish))


def card_text(resident: Resident, world: World | None = None) -> str:
    needs = " · ".join(f"{translate(key, fallback)} {resident.needs[need]}" for need, key, fallback in NEED_KEYS)
    lines = [resident.name, activity_text(resident, world), needs, traits_text(resident)]
    if world is not None:
        lines += [friends_text(world, resident), favourite_text(world, resident), wish_text(world, resident)]
    return "\n".join(line for line in lines if line)


DISPATCH_TEXT = {
    "accepted": ("pet_home_dispatch_accepted", "{pet} will make {units} × {item}."),
    "later": ("pet_home_dispatch_later", "{pet} will make {units} × {item} after a rest."),
    "delivered": ("pet_home_dispatch_delivered", "Handed in: {item}."),
    "already_queued": ("pet_home_dispatch_already_queued", "A pet is already making it."),
    "no_station": ("pet_home_dispatch_no_station", "Nobody can make it yet: there is no {trade} workstation."),
    "skill_too_low": ("pet_home_dispatch_skill_too_low", "Nobody is skilled enough yet: {trade} level {level} needed."),
    "missing_materials": ("pet_home_dispatch_missing_materials", "Missing materials: {items}."),
    "no_recipe": ("pet_home_dispatch_no_recipe", "Nothing in this home makes it."),
    "unknown": ("pet_home_dispatch_unknown", "Choose a commission that is still open."),
}


def dispatch_text(world: World, sent: Dispatch, item: str) -> str:
    """One sentence for what sending a pet to a commission did, or why nobody could go."""
    key = "later" if sent.result == "accepted" and sent.later else sent.result
    if key not in DISPATCH_TEXT:
        return result_text(sent.result)            # locked, too many orders, ...
    recipe = world.catalog.recipes.get(sent.recipe) if sent.recipe else None
    resident = world.residents.get(sent.resident) if sent.resident else None
    values = {"pet": resident.name if resident else "", "units": sent.units, "item": item_label(world, item),
              "trade": translate("pet_home_profession_" + recipe.profession, recipe.profession) if recipe else "",
              "level": recipe.min_level if recipe else 0,
              "items": ", ".join(f"{count} × {item_label(world, name)}" for name, count in sent.missing.items())}
    return translate(*DISPATCH_TEXT[key]).format(**values)
