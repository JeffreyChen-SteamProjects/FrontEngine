"""Residents: a pet identity living in the home, with needs, skills and a routine.

A resident keeps the same UUID as its saved pet profile. Care values start from
that profile and, while the home owns the pet, the world is their only writer.
The current activity is runtime state: after a restart residents start idle
and paused work resumes from its saved progress.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field

from frontengine.utils.pet_companion.stats import MAX_AFFECTION
from frontengine.utils.pet_game.catalog import LEGACY_NEEDS, NEEDS, PROFESSIONS, V2_NEEDS
from frontengine.utils.pet_game.layout import RESIDENT_ID, MAX_ZONE_CELLS, check_local_id, checked_int
from frontengine.utils.pet_game.schedule import STEP_MS, TEMPLATES

TRAITS = ("diligent", "playful", "quiet", "social", "green_thumb", "bookish", "handy")
MAX_TRAITS = 2
# A liking for a profession: a little faster and happier at it, never required for it. Sociable
# pets like cooking for the others; a trait of its own would change every pet's derived character.
PROFESSION_TRAITS = {"gardening": "green_thumb", "writing": "bookish", "crafting": "handy", "cooking": "social"}
NEW_NEED_DEFAULT = 60
FRESH_HYGIENE = 80                 # a pet arrives, or an older home loads, freshly washed
MAX_EXPERIENCE = 10_000_000
WALK_MILLI_PER_MS = 64             # 64 logical pixels per second
LEVEL_STEPS = (0, 40, 120, 300, 700, 1500)
_CONTENT_NAME = re.compile(r"[a-z][a-z0-9_]{0,47}")


def skill_level(experience: int) -> int:
    return sum(1 for threshold in LEVEL_STEPS if experience >= threshold)


@dataclass
class Activity:
    """What a resident is doing now. Never persisted."""

    kind: str                       # sleep/eat/work/play/relax/wander/idle/wait/drag/nap/snack
    reason: str
    furniture: str | None = None
    point: int | None = None
    task: str | None = None
    phase: str = "moving"           # moving / using
    target_x: int = 0               # milli-pixels
    until_ms: int | None = None     # end of a timed activity
    started_ms: int = 0
    bonus: bool = False             # a meal with herbs from storage
    dish: str | None = None         # what is on the plate, when the meal was cooked in the kitchen
    partner: str | None = None      # the resident being greeted


@dataclass
class Trip:
    """A journey away from the home. Saved, so it goes on across a restart (see ``trips``)."""

    identifier: str                 # "j12": names its ledger transactions
    destination: str
    back_ms: int                    # by the home's clock
    back_at: int = 0                # by the player's own clock, whole seconds; 0 when unknown
    lunch: str | None = None        # the dish it took along

    def to_dict(self) -> dict:
        return {"id": self.identifier, "destination": self.destination, "back": self.back_ms,
                "back_at": self.back_at, "lunch": self.lunch}

    @classmethod
    def from_dict(cls, data: object) -> Trip:
        if not isinstance(data, dict) or set(data) != {"id", "destination", "back", "back_at", "lunch"}:
            raise ValueError("Invalid trip fields")
        for name in (data["destination"], data["lunch"]):
            if name is not None and (not isinstance(name, str) or not _CONTENT_NAME.fullmatch(name)):
                raise ValueError("Invalid trip content")
        if data["destination"] is None:
            raise ValueError("A trip needs a destination")
        return cls(check_local_id(data["id"], "j"), data["destination"], checked_int(data["back"], 0, 10 ** 13, "trip"),
                   checked_int(data["back_at"], 0, 10 ** 11, "trip"), data["lunch"])


@dataclass
class Resident:
    identifier: str
    name: str
    zone: str
    x_milli: int
    needs: dict[str, int]
    affection: int = 0
    skills: dict[str, int] = field(default_factory=dict)
    traits: tuple[str, ...] = ()
    routine: str = "standard"
    parked: bool = False
    away: bool = False              # runtime: identity is live elsewhere, not simulated
    facing: int = 1
    activity: Activity | None = None
    accumulators: dict[str, int] = field(default_factory=dict)
    commands: list[str] = field(default_factory=list)
    decide_after_ms: int = 0
    last_refusal: str | None = None
    trip: Trip | None = None

    @property
    def absence(self) -> str | None:
        """Why it cannot be asked for anything or meet anyone now; None while it is at home."""
        if self.parked or self.away:
            return "parked"
        return "on_trip" if self.trip is not None else None

    @property
    def present(self) -> bool:
        return self.absence is None

    def level(self, profession: str) -> int:
        return skill_level(self.skills.get(profession, 0))

    def to_dict(self) -> dict:
        data = {"id": self.identifier, "name": self.name, "zone": self.zone, "x": self.x_milli,
                "needs": dict(self.needs), "affection": self.affection,
                "skills": dict(sorted(self.skills.items())), "traits": list(self.traits),
                "routine": self.routine, "parked": self.parked}
        return data if self.trip is None else {**data, "trip": self.trip.to_dict()}

    @classmethod
    def from_dict(cls, data: object) -> Resident:
        keys = {"id", "name", "zone", "x", "needs", "affection", "skills", "traits", "routine", "parked"}
        if not isinstance(data, dict) or not keys <= set(data) <= keys | {"trip"}:
            raise ValueError("Invalid resident fields")
        if not isinstance(data["id"], str) or not RESIDENT_ID.fullmatch(data["id"]):
            raise ValueError("Invalid resident identity")
        return cls(data["id"], _checked_name(data["name"]), check_local_id(data["zone"], "z"),
                   _bounded(data["x"], 0, MAX_ZONE_CELLS * 32 * 1000, "resident position"),
                   _checked_needs(data["needs"]),
                   _bounded(data["affection"], 0, MAX_AFFECTION, "affection"),
                   _checked_skills(data["skills"]), _checked_traits(data["traits"]),
                   _checked_routine(data["routine"]), _checked_bool(data["parked"]),
                   trip=Trip.from_dict(data["trip"]) if "trip" in data else None)


def step_towards(resident: Resident, target_x: int) -> bool:
    """Walk one simulation step towards a spot, facing it; True once it stands there."""
    distance, reach = target_x - resident.x_milli, WALK_MILLI_PER_MS * STEP_MS
    if distance:
        resident.facing = 1 if distance > 0 else -1
    if abs(distance) > reach:
        resident.x_milli += reach * resident.facing
        return False
    resident.x_milli = target_x
    return True


_bounded = checked_int


def _checked_bool(value: object) -> bool:
    if type(value) is not bool:
        raise ValueError("Expected a boolean")
    return value


def _checked_name(value: object) -> str:
    if (not isinstance(value, str) or not 1 <= len(value.strip()) <= 64 or len(value) > 64
            or any(ord(char) < 32 or ord(char) == 127 for char in value)):
        raise ValueError("Invalid resident name")
    return value


def _checked_needs(value: object) -> dict[str, int]:
    """Older homes had fewer needs: comfort and social start neutral (version 1), hygiene fresh (before 7)."""
    if isinstance(value, dict) and set(value) == set(LEGACY_NEEDS):
        value = {**value, **{need: NEW_NEED_DEFAULT for need in V2_NEEDS if need not in LEGACY_NEEDS}}
    if isinstance(value, dict) and set(value) == set(V2_NEEDS):
        value = {**value, "hygiene": FRESH_HYGIENE}
    if not isinstance(value, dict) or set(value) != set(NEEDS):
        raise ValueError("Invalid resident needs")
    return {need: _bounded(value[need], 0, 100, need) for need in NEEDS}


def _checked_skills(value: object) -> dict[str, int]:
    if not isinstance(value, dict) or set(value) - set(PROFESSIONS):
        raise ValueError("Invalid resident skills")
    return {key: _bounded(amount, 0, MAX_EXPERIENCE, "experience") for key, amount in value.items()}


def _checked_traits(value: object) -> tuple[str, ...]:
    if (not isinstance(value, list) or len(value) > MAX_TRAITS or len(set(value)) != len(value)
            or any(trait not in TRAITS for trait in value)):
        raise ValueError("Invalid resident traits")
    return tuple(value)


def _checked_routine(value: object) -> str:
    if value not in TEMPLATES:
        raise ValueError("Unknown resident routine")
    return value


def traits_for(identifier: str) -> tuple[str, ...]:
    """Two stable traits derived from the identity, so a pet keeps its character everywhere."""
    digest = hashlib.sha256(identifier.encode("ascii")).digest()
    first = TRAITS[digest[0] % len(TRAITS)]
    others = [trait for trait in TRAITS if trait != first]
    return first, others[digest[1] % len(others)]


def resident_from_profile(profile: dict, zone: str, x_milli: int) -> Resident:
    """Adopt a validated pet profile; care values carry over, nothing is reset."""
    return Resident(profile["id"], profile["name"], zone, x_milli,
                    {"energy": profile.get("energy", 70), "fullness": profile["fullness"],
                     "mood": profile["mood"], "comfort": NEW_NEED_DEFAULT, "social": NEW_NEED_DEFAULT,
                     "hygiene": FRESH_HYGIENE},
                    affection=profile["affection"], traits=traits_for(profile["id"]))
