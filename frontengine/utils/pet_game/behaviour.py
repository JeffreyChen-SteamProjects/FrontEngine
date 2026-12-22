"""How residents choose what to do and the select → reserve → move → use → release lifecycle.

Priority order: safety recovery, the player's direct command, urgent needs,
the daily routine, assigned work, then free activities. Every activity that
holds furniture releases it through ``cancel_activity`` or completion; nothing
else touches reservations.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

from frontengine.utils.pet_game.catalog import CELL_PIXELS, Recipe
from frontengine.utils.pet_game import kitchen
from frontengine.utils.pet_game.goals import complete_wish, unlocked
from frontengine.utils.pet_game.layout import AREA_FOR_ACTIVITY
from frontengine.utils.pet_game.resident import PROFESSION_TRAITS, Activity, Resident
from frontengine.utils.pet_game.schedule import block_at, game_hour

if TYPE_CHECKING:
    from frontengine.utils.pet_game.world import World

URGENT_ENERGY = 15
URGENT_FULLNESS = 25
WORK_MIN_ENERGY = 25
LOW_MOOD = 30
LOW_SOCIAL = 35
LOW_HYGIENE = 30                 # below this a pet goes to wash, and feeling grubby wears on mood
GREET_MS = 2500
GREET_REACH_CELLS = 8
GREET_COOLDOWN_MS = 5 * 60 * 1000
SQUABBLE_COOLDOWN_MS = 10 * 60 * 1000
WAIT_MS = 5000
FREE_WEIGHTS = {"play": 3, "relax": 3, "wander": 4, "idle": 2, "greet": 2}
VISIT_WEIGHT = 1                 # free time over a crossing point into the linked zone
HELP_WEIGHT = 2                  # free time lending a hand to a pet at work
MAX_HELPERS = 2                  # each helper adds a quarter to the worker's speed
HELP_MS = (30000, 60000)
# Free time out on the desktop: the pet leaves the strip and roams the screen like a desktop pet.
# Only offered while the page allows it (world.outings_allowed), and short: a minute to three
# of home time, so the home's own life (meals, sleep, work) is never long without it.
OUTING_WEIGHT = 3
OUTING_MS = (60_000, 180_000)
AUTO_STOCK_LIMIT = 20            # automatic jobs stop making goods once storage holds this many
TRAIT_WEIGHTS = {"playful": {"play": 3}, "quiet": {"relax": 3, "play": -2, "greet": -1},
                 "social": {"wander": 2, "greet": 3}}
SHARED_COOLDOWN_MS = 10 * 60 * 1000


def cancel_activity(world: World, resident: Resident, reason: str) -> None:
    """Stop now without a completion reward; work keeps its progress, paused."""
    activity = resident.activity
    if activity is None:
        return
    release(world, resident)
    if activity.task is not None and activity.task in world.tasks:
        task = world.tasks[activity.task]
        if task.open:
            task.state = "paused"
    resident.activity = None
    resident.decide_after_ms = world.time_ms + 1000
    world.emit("interrupted", resident=resident.identifier, activity=activity.kind, reason=reason)


def release(world: World, resident: Resident) -> None:
    activity = resident.activity
    if activity is None or activity.furniture is None:
        return
    piece = world.furniture.get(activity.furniture)
    if piece is not None and piece.users.get(activity.point) == resident.identifier:
        del piece.users[activity.point]


def start(world: World, resident: Resident, kind: str, reason: str, furniture: str | None = None,
          point: int | None = None, task: str | None = None, duration: int | None = None) -> None:
    """Reserve the interaction point (if any) and begin walking there."""
    target = resident.x_milli
    if furniture is not None:
        piece = world.furniture[furniture]
        piece.users[point] = resident.identifier
        target = piece.point_x_milli(world.definition(piece), point)
    elif kind == "wander":
        width = world.zones[resident.zone].width_pixels
        target = world.rng.randint(0, width - 1) * 1000
    until = None if duration is None else world.time_ms + duration
    resident.activity = Activity(kind, reason, furniture, point, task, "moving", target, until,
                                 world.time_ms)
    resident.last_refusal = None
    world.emit("activity", resident=resident.identifier, activity=kind, reason=reason)


def _area_rank(world: World, piece, activity: str) -> int:
    """0 inside an area labelled for this activity, 1 unlabelled, 2 in an area meant for something else."""
    tag = world.zones[piece.zone].area_at(piece.cell)
    if tag is None:
        return 1
    return 0 if tag == AREA_FOR_ACTIVITY.get(activity) else 2


def _free_piece(world: World, resident: Resident, activity: str,
                owner_first: bool = False) -> tuple[str, int] | None:
    """Pick a free interaction point; beds prefer their owner and skip other owners' beds."""
    candidates = []
    for piece, definition in world.in_zone(resident.zone):
        if definition.activity != activity:
            continue
        if activity == "sleep" and piece.owner not in (None, resident.identifier):
            continue
        if not world.reachable(resident, piece):
            continue
        point = piece.free_point(definition)
        if point is not None:
            rank = 0 if owner_first and piece.owner == resident.identifier else 1
            candidates.append((rank, _area_rank(world, piece, activity),
                               abs(piece.point_x_milli(definition, point) - resident.x_milli),
                               int(piece.identifier[1:]), piece.identifier, point))
    if not candidates:
        return None
    best = min(candidates)
    return best[4], best[5]


def _has_kind(world: World, resident: Resident, activity: str) -> bool:
    return any(definition.activity == activity for _piece, definition in world.in_zone(resident.zone))


def _home_bed_elsewhere(world: World, resident: Resident) -> bool:
    """Its own bed is across the crossing point, so going to sleep starts with walking home."""
    target = world.crossing(resident.zone)
    return target is not None and any(piece.owner == resident.identifier and piece.zone == target
                                      for piece in world.furniture.values())


def start_visit(world: World, resident: Resident, reason: str) -> None:
    """Walk to the entrance; arriving there crosses into the linked zone."""
    start(world, resident, "visit", reason)
    entrance = world.zones[resident.zone].entrance
    resident.activity.target_x = (entrance * CELL_PIXELS + CELL_PIXELS // 2) * 1000


def start_rest(world: World, resident: Resident, reason: str) -> None:
    if _home_bed_elsewhere(world, resident):
        start_visit(world, resident, "going_home")
        return
    found = _free_piece(world, resident, "sleep", owner_first=True)
    if found is None:
        start(world, resident, "nap", reason)      # resting is always possible
    else:
        start(world, resident, "sleep", reason, *found)


def start_meal(world: World, resident: Resident, reason: str) -> None:
    found = _free_piece(world, resident, "eat")
    if found is not None:
        start(world, resident, "eat", reason, *found)
    elif _has_kind(world, resident, "eat") and resident.needs["fullness"] > URGENT_FULLNESS - 10:
        squabble(world, resident, "eat")
        start(world, resident, "wait", "table_full", duration=WAIT_MS)
    else:
        start(world, resident, "snack", reason)    # basic food is always available


def start_wash(world: World, resident: Resident, reason: str) -> None:
    """A free bath tub when there is one; otherwise the pet tidies itself up where it stands."""
    found = _free_piece(world, resident, "wash")
    if found is not None:
        start(world, resident, "wash", reason, *found)
    else:
        start(world, resident, "tidy", reason)


def _station_for(world: World, resident: Resident, task) -> tuple[str, int] | str:
    """An explicit station is honoured; otherwise any free station of the profession.

    Automatic choices are not stored on the task, so a paused order never keeps a
    desk away from other residents.
    """
    recipe = world.catalog.recipes[task.recipe]
    if task.station is not None and task.station not in world.furniture:
        task.station = None
    candidates = []
    for piece, definition in world.in_zone(resident.zone):
        if task.station is not None and piece.identifier != task.station:
            continue
        if definition.profession != recipe.profession:
            continue
        point = piece.free_point(definition)
        if point is not None:
            distance = abs(piece.point_x_milli(definition, point) - resident.x_milli)
            candidates.append((_area_rank(world, piece, "work"), distance, int(piece.identifier[1:]),
                               piece.identifier, point))
    if candidates:
        best = min(candidates)
        return best[3], best[4]
    if task.station is not None or any(definition.profession == recipe.profession
                                       for _piece, definition in world.in_zone(resident.zone)):
        return "station_busy"
    return "no_station"


def start_work(world: World, resident: Resident, reason: str) -> str | None:
    """Begin the most important open task; returns why not when impossible."""
    blocked = None
    for task in world.open_tasks(resident.identifier):
        recipe = world.catalog.recipes[task.recipe]
        if not task.inputs_reserved:
            if not world.ledger.reserve(recipe.inputs):
                task.state = "waiting_materials"
                blocked = blocked or "waiting_materials"
                continue
            task.inputs_reserved = True
            task.state = "reserved"
        found = _station_for(world, resident, task)
        if isinstance(found, str):
            blocked = blocked or found
            continue
        task.state = "travelling"
        start(world, resident, "work", reason, found[0], found[1], task.identifier)
        return None
    return blocked or "no_task"


def _auto_recipe_available(world: World, recipe: Recipe) -> bool:
    if not unlocked(world, recipe.unlock_level):
        return False
    if any(world.ledger.available(item) < count for item, count in recipe.inputs.items()):
        return False
    return not recipe.outputs or any(world.ledger.available(item) < AUTO_STOCK_LIMIT for item in recipe.outputs)


def auto_task(world: World, resident: Resident) -> str | None:
    """A resident with nothing to do takes a job it can do here, without anyone setting it up.

    Only recipes with a matching workstation in its zone, a high enough skill and
    every input already in storage are considered: what the home's kitchen is short of
    first, then its own trade (the trait that names it), then the trade it is best at,
    then what pays most; cooks make the dish there is least of. Returns the new task's
    identifier, or None when nothing fits.
    """
    trades = {definition.profession for _piece, definition in world.in_zone(resident.zone) if definition.profession}
    best = None
    for recipe in world.catalog.recipes.values():
        if recipe.profession not in trades or resident.level(recipe.profession) < recipe.min_level:
            continue
        if not _auto_recipe_available(world, recipe):
            continue
        rank = (kitchen.wanted(world, recipe), PROFESSION_TRAITS.get(recipe.profession) in resident.traits,
                resident.level(recipe.profession), -kitchen.dish_stock(world, recipe),
                recipe.min_level, recipe.coins + recipe.experience, recipe.identifier)
        if best is None or rank > best[0]:
            best = (rank, recipe.identifier)
    if best is None:
        return None
    result, identifier = world.create_task(best[1], resident.identifier)
    if result == "accepted":
        world.emit("auto_job", resident=resident.identifier, recipe=best[1])
        return identifier
    return None


def refusal(world: World, resident: Resident, command: str) -> str | None:
    """Why a direct command cannot be followed right now, or None."""
    if command == "work":
        if resident.needs["energy"] <= WORK_MIN_ENERGY:
            return "too_tired"
        if not world.open_tasks(resident.identifier):
            return "no_task"
    if command in ("play", "relax") and not _has_kind(world, resident, command):
        return "no_furniture"
    return None


def _free_choices(world: World, resident: Resident, reason: str) -> list[tuple[str, int]]:
    weights = dict(FREE_WEIGHTS)
    if reason == "cheer_up":
        weights["idle"] = 0
    for trait in resident.traits:
        for kind, change in TRAIT_WEIGHTS.get(trait, {}).items():
            weights[kind] = max(0, weights[kind] + change)
    choices = [(kind, weight) for kind, weight in weights.items()
               if kind in ("wander", "idle") or (kind == "greet" and _greet_partner(world, resident))
               or (kind not in ("greet", "wander", "idle") and _free_piece(world, resident, kind) is not None)]
    if world.crossing(resident.zone) is not None:
        choices.append(("visit", VISIT_WEIGHT))
    if _help_partner(world, resident) is not None:
        choices.append(("help", HELP_WEIGHT))
    if world.outings_allowed and reason != "cheer_up":
        choices.append(("outing", OUTING_WEIGHT))
    return choices


def _start_free(world: World, resident: Resident, reason: str = "free_time") -> None:
    kind = world.rng.weighted(_free_choices(world, resident, reason))
    if kind == "visit":
        start_visit(world, resident, "visiting")
        return
    if kind == "help":
        start_help(world, resident, _help_partner(world, resident))
        return
    if kind == "greet" and start_greet(world, resident):
        return
    if kind in ("play", "relax"):
        piece_id, point = _free_piece(world, resident, kind)
        low, high = world.definition(world.furniture[piece_id]).use_ms
        start(world, resident, kind, reason, piece_id, point, duration=world.rng.randint(low, high))
    elif kind == "outing":
        start_outing(world, resident, reason)
    else:
        low, high = (4000, 10000) if kind == "wander" else (3000, 8000)
        start(world, resident, kind, reason, duration=world.rng.randint(low, high))


def start_outing(world: World, resident: Resident, reason: str) -> None:
    """Leave from where it stands; the desktop shows it roaming until the time is up."""
    start(world, resident, "outing", reason, duration=world.rng.randint(*OUTING_MS))


def outing_refusal(world: World, resident: Resident) -> str | None:
    """Why a pet cannot go out when asked, or None: outings are off, it is out already, or it needs
    a meal or sleep first (it would only be called straight back)."""
    if not world.outings_allowed:
        return "outings_off"
    if resident.activity is not None and resident.activity.kind == "outing":
        return "already_out"
    if resident.needs["energy"] <= URGENT_ENERGY or resident.needs["fullness"] <= URGENT_FULLNESS:
        return "needs_care"
    return None


def _follow_command(world: World, resident: Resident, command: str) -> None:
    reason = refusal(world, resident, command)
    if reason is None and command == "work":
        reason = start_work(world, resident, "command")
        if reason is None:
            return
    if reason is not None:
        world.emit("refused", resident=resident.identifier, command=command, reason=reason)
        decide(world, resident)
        resident.last_refusal = reason
    elif command == "sleep":
        start_rest(world, resident, "command")
    elif command == "eat":
        start_meal(world, resident, "command")
    elif command == "wash":
        start_wash(world, resident, "command")
    else:
        found = _free_piece(world, resident, command)
        if found is None:
            squabble(world, resident, command)
            start(world, resident, "wait", "furniture_busy", duration=WAIT_MS)
        else:
            low, high = world.definition(world.furniture[found[0]]).use_ms
            start(world, resident, command, "command", *found, duration=world.rng.randint(low, high))


def _cared_for(world: World, resident: Resident, block: str) -> bool:
    """Urgent needs, the routine, company and mood come before work; True when one started."""
    needs = resident.needs
    if needs["energy"] <= URGENT_ENERGY:
        start_rest(world, resident, "tired")
    elif needs["fullness"] <= URGENT_FULLNESS:
        start_meal(world, resident, "hungry")
    elif block == "sleep" and needs["energy"] < 90:
        start_rest(world, resident, "bedtime")
    elif block == "meal" and needs["fullness"] < 80:
        start_meal(world, resident, "mealtime")
    elif needs["hygiene"] <= LOW_HYGIENE:
        start_wash(world, resident, "grubby")
    elif needs["social"] <= LOW_SOCIAL and start_greet(world, resident):
        return True                        # walking over to say hello
    elif needs["mood"] <= LOW_MOOD:
        _start_free(world, resident, "cheer_up")
    else:
        return False
    return True


def decide(world: World, resident: Resident) -> None:
    """Choose the next activity for an idle resident."""
    zone = world.zones[resident.zone]
    resident.x_milli = max(0, min(zone.width_pixels * 1000 - 1, resident.x_milli))   # safety
    if resident.commands:
        _follow_command(world, resident, resident.commands.pop(0))
        return
    block = block_at(resident.routine, game_hour(world.time_ms))
    if _cared_for(world, resident, block):
        return None
    if block in ("work", "free") and resident.needs["energy"] > WORK_MIN_ENERGY:
        why = start_work(world, resident, "scheduled_work")
        if why == "no_task" and block == "work" and world.automatic and auto_task(world, resident) is not None:
            why = start_work(world, resident, "scheduled_work")
        if why is None:
            return None
        if why not in ("no_task",):
            _start_free(world, resident)
            resident.last_refusal = why
            return None
    _start_free(world, resident)

# ----- residents together -------------------------------------------------------------

def _available(other: Resident) -> bool:
    return (not other.parked and not other.away
            and (other.activity is None or other.activity.kind in ("wander", "idle")))


def _greet_partner(world: World, resident: Resident) -> Resident | None:
    """The nearest free resident within reach that this one has not greeted lately."""
    zone = world.zones[resident.zone]
    reach = GREET_REACH_CELLS * zone.width_pixels // zone.width_cells * 1000
    candidates = []
    for other in world.residents.values():
        if other is resident or other.zone != resident.zone or not _available(other):
            continue
        distance = abs(other.x_milli - resident.x_milli)
        ready = world.social_ready.get(world.pair(resident.identifier, other.identifier), 0) <= world.time_ms
        if distance <= reach and ready:
            candidates.append((distance, other.identifier))
    return world.residents[min(candidates)[1]] if candidates else None


def start_greet(world: World, resident: Resident) -> bool:
    """Walk over to a nearby free resident to say hello."""
    partner = _greet_partner(world, resident)
    if partner is None:
        return False
    world.social_ready[world.pair(resident.identifier, partner.identifier)] = world.time_ms + GREET_COOLDOWN_MS
    side = 1 if resident.x_milli < partner.x_milli else -1
    start(world, resident, "greet", "lonely", duration=GREET_MS)
    resident.activity.target_x = max(0, partner.x_milli - side * 24000)
    resident.activity.partner = partner.identifier
    return True


def greet_arrived(world: World, resident: Resident) -> None:
    """The greeted resident turns to answer if it is free; busy ones simply carry on."""
    partner = world.residents.get(resident.activity.partner)
    if partner is not None and _available(partner):
        partner.activity = None
        start(world, partner, "greet", "greeted", duration=GREET_MS)
        partner.activity.phase = "using"
        partner.facing = 1 if resident.x_milli > partner.x_milli else -1


def helpers(world: World, worker: Resident) -> int:
    """How many pets are lending this worker a hand right now (at most ``MAX_HELPERS`` count)."""
    count = sum(1 for other in world.residents.values()
                if other.activity is not None and other.activity.kind == "help"
                and other.activity.phase == "using" and other.activity.partner == worker.identifier)
    return min(MAX_HELPERS, count)


def _help_partner(world: World, resident: Resident) -> Resident | None:
    """The nearest pet in this zone working at a station that still has room for a helper."""
    candidates = []
    for other in world.residents.values():
        activity = other.activity
        if (other is resident or other.zone != resident.zone or other.parked or activity is None
                or activity.kind != "work" or activity.phase != "using"):
            continue
        busy = sum(1 for r in world.residents.values()
                   if r.activity is not None and r.activity.kind == "help" and r.activity.partner == other.identifier)
        if busy < MAX_HELPERS:
            candidates.append((abs(other.x_milli - resident.x_milli), other.identifier, other))
    return min(candidates)[2] if candidates else None


def start_help(world: World, resident: Resident, worker: Resident) -> None:
    side = 1 if resident.x_milli < worker.x_milli else -1
    start(world, resident, "help", "helping", duration=world.rng.randint(*HELP_MS))
    resident.activity.target_x = max(0, worker.x_milli - side * 24000)
    resident.activity.partner = worker.identifier


def help_completed(world: World, resident: Resident, worker_id: str) -> None:
    """A helper learns a little of the worker's trade and enjoys the company."""
    worker = world.residents.get(worker_id)
    task = world.tasks.get(worker.activity.task) if worker is not None and worker.activity is not None else None
    if task is not None and task.recipe in world.catalog.recipes:
        trade = world.catalog.recipes[task.recipe].profession
        resident.skills[trade] = resident.skills.get(trade, 0) + 1
    resident.needs["social"] = min(100, resident.needs["social"] + 8)
    if worker is not None:
        world.adjust_relation(resident.identifier, worker_id, 1)
        world.emit("helped", resident=resident.identifier, partner=worker_id)


def tag_completed(world: World, resident: Resident, partner_id: str | None) -> None:
    """Both players of a game of tag enjoy it; the chaser records the friendship once."""
    resident.needs["mood"] = min(100, resident.needs["mood"] + 8)
    resident.needs["social"] = min(100, resident.needs["social"] + 10)
    resident.needs["energy"] = max(0, resident.needs["energy"] - 3)
    if partner_id is not None and partner_id in world.residents:
        world.adjust_relation(resident.identifier, partner_id, 2)
        world.emit("tagged", resident=resident.identifier, partner=partner_id)


def greet_completed(world: World, resident: Resident, partner_id: str) -> None:
    partner = world.residents.get(partner_id)
    if partner is None:
        return
    for member in (resident, partner):
        member.needs["social"] = min(100, member.needs["social"] + 15)
    world.adjust_relation(resident.identifier, partner_id, 2)
    world.emit("greeted", resident=resident.identifier, partner=partner_id)


def squabble(world: World, resident: Resident, activity: str) -> None:
    """Wanting the same seat as someone else costs a little mood and friendship, rarely."""
    for piece, definition in world.in_zone(resident.zone):
        if definition.activity != activity:
            continue
        for user in piece.users.values():
            key = "squabble:" + world.pair(resident.identifier, user)
            if user == resident.identifier or world.social_ready.get(key, 0) > world.time_ms:
                continue
            world.social_ready[key] = world.time_ms + SQUABBLE_COOLDOWN_MS
            world.adjust_relation(resident.identifier, user, -1)
            resident.needs["mood"] = max(0, resident.needs["mood"] - 2)
            world.emit("squabble", resident=resident.identifier, partner=user)
            return


def shared_completed(world: World, resident: Resident, piece_id: str | None) -> None:
    """Finishing a meal or a game next to someone makes them a little closer."""
    piece = world.furniture.get(piece_id) if piece_id else None
    if piece is None:
        return
    if resident.activity is not None and resident.activity.kind == "eat":
        for user in piece.users.values():
            partner = world.residents.get(user)
            if user != resident.identifier and partner is not None and partner.activity is not None \
                    and partner.activity.kind == "eat":
                complete_wish(world, resident, "friend_meal")
                complete_wish(world, partner, "friend_meal")
    for user in piece.users.values():
        key = "shared:" + world.pair(resident.identifier, user)
        if user == resident.identifier or world.social_ready.get(key, 0) > world.time_ms:
            continue
        world.social_ready[key] = world.time_ms + SHARED_COOLDOWN_MS
        world.adjust_relation(resident.identifier, user, 1)
        world.emit("shared", resident=resident.identifier, partner=user)


def together(world: World, resident: Resident) -> int:
    """How many others are using the same piece of furniture for the same thing right now."""
    activity = resident.activity
    if activity is None or activity.furniture is None or activity.phase != "using":
        return 0
    piece = world.furniture.get(activity.furniture)
    if piece is None:
        return 0
    return sum(1 for user in piece.users.values() if user != resident.identifier
               and world.residents[user].activity is not None
               and world.residents[user].activity.phase == "using")

