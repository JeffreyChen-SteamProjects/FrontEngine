"""Furniture and recipe definitions: tunable data, validated before any world uses it.

Rates are integer points per effective minute so simulation stays exact and
replayable. Prices are whole home coins; nothing in the economy is a float.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Iterable

from frontengine.utils.pet_game.decor import BUILTIN_PATTERNS, PatternDefinition, check_pattern

CELL_PIXELS = 32          # one layout grid cell in logical pixels
NEEDS = ("energy", "fullness", "mood", "comfort", "social", "hygiene")
V2_NEEDS = ("energy", "fullness", "mood", "comfort", "social")   # homes saved before version 7
LEGACY_NEEDS = ("energy", "fullness", "mood")     # homes saved before version 2
ACTIVITIES = ("sleep", "eat", "work", "play", "relax", "wash")
CATEGORIES = ("bed", "table", "workstation", "leisure", "decoration", "bath")
PROFESSIONS = ("writing", "crafting", "gardening", "cooking")
ITEM_KINDS = ("material", "food", "goods")
FURNITURE_PREFIX = "furniture:"
_IDENTIFIER = re.compile(r"[a-z][a-z0-9_]{0,47}")
MAX_WIDTH_CELLS = 16
MAX_POINTS = 6


@dataclass(frozen=True)
class FurnitureDefinition:
    """What a piece of furniture is; placement and use are in the world."""

    identifier: str
    label_key: str
    fallback: str
    category: str
    width: int                       # footprint in grid cells
    solid: bool                      # solid pieces cannot overlap other solid pieces
    points: tuple[int, ...] = ()     # interaction cell offsets, one user each
    activity: str | None = None
    effects: dict[str, int] = field(default_factory=dict)   # need -> points/minute
    price: int = 0
    sell_back: int = 0
    essential: bool = False          # basic facilities are never sold
    comfort: int = 0                 # home comfort while placed
    profession: str | None = None
    use_ms: tuple[int, int] = (0, 0)  # leisure duration range
    unlock_level: int = 1            # home level needed before the shop sells it
    raised: bool = False             # its point is up high: reached by climbing or by pet stairs beside it
    steps: bool = False              # pet stairs: anyone can climb onto a raised piece next to it
    art: str = ""                    # picture name in each theme folder; empty means the identifier
    poses: tuple[str, ...] = ()      # poses wanted from a character using it, best first; () means by activity
    merchant: bool = False           # only the travelling merchant sells it, see merchant.stock


@dataclass(frozen=True)
class ThemeDefinition:
    """A home theme from a content pack: its own colours over one built-in theme's furniture pictures."""

    identifier: str                  # <pack>__<id>
    name: str
    base: str                        # warm_home / green_studio / night_studio
    floor: tuple[int, int, int]
    day: tuple[int, int, int]
    night: tuple[int, int, int]


@dataclass(frozen=True)
class Recipe:
    """One unit of work at a station; rewards exist only after completion."""

    identifier: str
    label_key: str
    fallback: str
    profession: str
    duration_ms: int
    energy_per_minute: int
    coins: int
    experience: int
    inputs: dict[str, int] = field(default_factory=dict)
    outputs: dict[str, int] = field(default_factory=dict)
    min_level: int = 1
    phases: tuple[str, ...] = ("work",)      # equal shares of the duration, shown to the player
    unlock_level: int = 1                    # home level needed before anyone takes it up

    def phase_at(self, progress_ms: int) -> str:
        index = min(len(self.phases) - 1, progress_ms * len(self.phases) // self.duration_ms)
        return self.phases[index]


@dataclass(frozen=True)
class ItemDefinition:
    """A stackable thing in storage. buy_price 0 means the shop does not sell it."""

    identifier: str
    label_key: str
    fallback: str
    kind: str
    buy_price: int = 0
    sell_price: int = 0
    meal: dict[str, int] = field(default_factory=dict)      # a dish: need -> points when a pet eats it


def _check_identifier(value: object) -> None:
    if not isinstance(value, str) or not _IDENTIFIER.fullmatch(value):
        raise ValueError(f"Invalid catalog identifier: {value!r}")


def _check_counts(values: dict, label: str) -> None:
    for key, amount in values.items():
        _check_identifier(key.removeprefix(FURNITURE_PREFIX))
        if not _is_int(amount, 1, 999):
            raise ValueError(f"Invalid {label} amount for {key}")


def check_item(item: ItemDefinition) -> None:
    """Buying must always cost more than selling returns, so no buy-sell loop makes money."""
    _check_identifier(item.identifier)
    if item.kind not in ITEM_KINDS:
        raise ValueError("Unknown item kind")
    if not _is_int(item.sell_price, 0, 100000) or not _is_int(item.buy_price, 0, 100000):
        raise ValueError("Item prices must be whole coins")
    if item.buy_price and item.buy_price <= item.sell_price:
        raise ValueError("An item must not sell for as much as it costs")
    if item.meal and item.kind != "food":
        raise ValueError("Only food is eaten at a meal")
    if set(item.meal) - set(NEEDS) or not all(_is_int(points, 1, 60) for points in item.meal.values()):
        raise ValueError("Invalid meal effects")


def _is_int(value: object, low: int, high: int) -> bool:
    return isinstance(value, int) and not isinstance(value, bool) and low <= value <= high


def _check_footprint(definition: FurnitureDefinition) -> None:
    if not _is_int(definition.width, 1, MAX_WIDTH_CELLS):
        raise ValueError("Furniture width out of range")
    if len(definition.points) > MAX_POINTS or len(set(definition.points)) != len(definition.points):
        raise ValueError("Invalid interaction points")
    if not all(_is_int(point, 0, definition.width - 1) for point in definition.points):
        raise ValueError("Interaction point outside the footprint")


# What a character is asked to do while using a piece, best first; a character without a pose
# falls back to the next one and finally to standing (idle), so every piece stays usable.
POSES = ("sleep", "feed", "sit", "play", "greet", "write", "garden", "craft", "read", "music", "paint", "watch",
         "bathe", "dress", "idle")
ACTIVITY_POSES = {"sleep": ("sleep", "sit"), "eat": ("feed", "sit"), "relax": ("sit",), "play": ("play", "greet"),
                  "work": ("sit",), "wash": ("sit",)}


def art_name(definition: FurnitureDefinition) -> str:
    return definition.art or definition.identifier


def wanted_poses(definition: FurnitureDefinition) -> tuple[str, ...]:
    return definition.poses or ACTIVITY_POSES.get(definition.activity or "", ())


# What a pet stays at a piece for, until it is full of it.
FILLED_BY = {"sleep": "energy", "eat": "fullness", "wash": "hygiene"}


def check_furniture(definition: FurnitureDefinition) -> None:
    """Reject definitions the simulation could not honour."""
    _check_identifier(definition.identifier)
    if definition.category not in CATEGORIES:
        raise ValueError("Unknown furniture category")
    _check_footprint(definition)
    if (definition.activity is None) != (not definition.points):
        raise ValueError("Furniture with an activity needs interaction points")
    if definition.activity is not None and definition.activity not in ACTIVITIES:
        raise ValueError("Unknown furniture activity")
    need = FILLED_BY.get(definition.activity)
    if need is not None and definition.effects.get(need, 0) <= 0:
        raise ValueError(f"A place to {definition.activity} must restore {need}")      # or a pet never gets up
    if set(definition.effects) - set(NEEDS) or not all(
            _is_int(rate, -600, 600) for rate in definition.effects.values()):
        raise ValueError("Invalid furniture effects")
    if not 0 <= definition.sell_back <= definition.price // 2 or definition.price > 100000:
        raise ValueError("Sell-back must not exceed half the price")
    if (definition.category == "workstation") != (definition.profession in PROFESSIONS):
        raise ValueError("Workstations need exactly one known profession")
    low, high = definition.use_ms
    if not 0 <= low <= high <= 3600000:
        raise ValueError("Invalid use duration")
    if definition.art:
        _check_identifier(definition.art)          # a plain name: never a path
    if len(definition.poses) > len(POSES) or any(pose not in POSES for pose in definition.poses):
        raise ValueError("Unknown furniture pose")
    if definition.poses and definition.activity is None:
        raise ValueError("Only furniture with an activity asks for poses")


def check_recipe(recipe: Recipe) -> None:
    _check_identifier(recipe.identifier)
    if recipe.profession not in PROFESSIONS:
        raise ValueError("Unknown recipe profession")
    if type(recipe.duration_ms) is not int or not 1000 <= recipe.duration_ms <= 3600000:
        raise ValueError("Recipe duration out of range")
    for value in (recipe.energy_per_minute, recipe.coins, recipe.experience, recipe.min_level):
        if type(value) is not int or not 0 <= value <= 100000:
            raise ValueError("Recipe values must be nonnegative integers")
    _check_counts(recipe.inputs, "input")
    _check_counts(recipe.outputs, "output")
    if not 1 <= len(recipe.phases) <= 4:
        raise ValueError("A recipe has one to four phases")
    for phase in recipe.phases:
        _check_identifier(phase)


class Catalog:
    """Immutable lookup of validated furniture and recipes with unique identities."""

    def __init__(self, furniture: list[FurnitureDefinition], recipes: list[Recipe],
                 items: list[ItemDefinition] | None = None, themes: list[ThemeDefinition] | None = None,
                 patterns: Iterable[PatternDefinition] = ()) -> None:
        self.themes: dict[str, ThemeDefinition] = {theme.identifier: theme for theme in themes or []}
        self.patterns: dict[str, PatternDefinition] = {}
        for pattern in patterns:
            check_pattern(pattern)
            if pattern.identifier in self.patterns:
                raise ValueError("Duplicate pattern identity")
            self.patterns[pattern.identifier] = pattern
        self.furniture: dict[str, FurnitureDefinition] = {}
        self.recipes: dict[str, Recipe] = {}
        self.items: dict[str, ItemDefinition] = {}
        for item in items or []:
            check_item(item)
            if item.identifier in self.items:
                raise ValueError("Duplicate item identity")
            self.items[item.identifier] = item
        for definition in furniture:
            check_furniture(definition)
            if definition.identifier in self.furniture:
                raise ValueError("Duplicate furniture identity")
            self.furniture[definition.identifier] = definition
        for recipe in recipes:
            check_recipe(recipe)
            if recipe.identifier in self.recipes:
                raise ValueError("Duplicate recipe identity")
            self.recipes[recipe.identifier] = recipe
        for recipe in self.recipes.values():
            for name in (*recipe.inputs, *recipe.outputs):
                if not self.knows_item(name):
                    raise ValueError(f"Recipe {recipe.identifier} uses an unknown item {name}")
        self._reject_loops()

    def knows_item(self, name: str) -> bool:
        if name.startswith(FURNITURE_PREFIX):
            return name.removeprefix(FURNITURE_PREFIX) in self.furniture
        return name in self.items

    def sell_price(self, name: str) -> int:
        """What a thing sells for; nothing when the pack it came from is gone."""
        if name.startswith(FURNITURE_PREFIX):
            piece = self.furniture.get(name.removeprefix(FURNITURE_PREFIX))
            return piece.sell_back if piece is not None else 0
        item = self.items.get(name)
        return item.sell_price if item is not None else 0

    def _reject_loops(self) -> None:
        """No chain of recipes may turn an item back into itself (no endless conversion loop)."""
        edges: dict[str, set[str]] = {}
        for recipe in self.recipes.values():
            for source in recipe.inputs:
                edges.setdefault(source, set()).update(recipe.outputs)

        def reaches(start: str, goal: str, seen: set[str]) -> bool:
            for target in edges.get(start, ()):
                if target == goal or (target not in seen and reaches(target, goal, seen | {target})):
                    return True
            return False

        for item in edges:
            if reaches(item, item, {item}):
                raise ValueError(f"Recipes loop back to {item}")

    def recipes_for(self, profession: str) -> list[Recipe]:
        return [recipe for recipe in self.recipes.values() if recipe.profession == profession]


def _furniture() -> list[FurnitureDefinition]:
    return [
        FurnitureDefinition("bed_basic", "pet_game_bed_basic", "Simple bed", "bed", 4, True, (1,),
                            "sleep", {"energy": 30, "comfort": 20}, essential=True),
        FurnitureDefinition("table_basic", "pet_game_table_basic", "Dining table", "table", 4, True,
                            (0, 3), "eat", {"fullness": 60, "comfort": 5}, essential=True),
        FurnitureDefinition("desk_basic", "pet_game_desk_basic", "Writing desk", "workstation", 3, True,
                            (1,), "work", essential=True, profession="writing"),
        FurnitureDefinition("plant_pot", "pet_game_plant_pot", "Potted plant", "decoration", 1, False,
                            price=15, sell_back=7, comfort=2),
        FurnitureDefinition("toy_box", "pet_game_toy_box", "Toy box", "leisure", 2, True, (0, 1), "play",
                            {"mood": 20, "energy": -4}, price=40, sell_back=20, use_ms=(30000, 45000)),
        FurnitureDefinition("armchair", "pet_game_armchair", "Armchair", "leisure", 2, True, (0,), "relax",
                            {"mood": 10, "energy": 6, "comfort": 20}, price=60, sell_back=30, comfort=1,
                            use_ms=(40000, 60000)),
        FurnitureDefinition("bed_cozy", "pet_game_bed_cozy", "Cozy bed", "bed", 4, True, (1,), "sleep",
                            {"energy": 45, "mood": 2, "comfort": 30}, price=120, sell_back=60, comfort=2),
        FurnitureDefinition("wall_lamp", "pet_game_wall_lamp", "Wall lamp", "decoration", 1, False,
                            price=25, sell_back=12, comfort=3),
        FurnitureDefinition("planter", "pet_game_planter", "Planter", "workstation", 2, True, (0,), "work",
                            price=150, sell_back=75, comfort=1, profession="gardening"),
        FurnitureDefinition("workbench", "pet_game_workbench", "Workbench", "workstation", 3, True, (1,), "work",
                            price=220, sell_back=110, profession="crafting"),
        FurnitureDefinition("stool", "pet_game_stool", "Wooden stool", "leisure", 1, True, (0,), "relax",
                            {"mood": 6, "energy": 4, "comfort": 10}, price=45, sell_back=20, use_ms=(30000, 45000)),
        # The 1.0 collection: every piece has a use or a look of its own, some wait for a home level.
        FurnitureDefinition("pet_cushion", "pet_game_pet_cushion", "Pet cushion", "bed", 2, True, (0,), "sleep",
                            {"energy": 22, "comfort": 12}, price=35, sell_back=15),
        FurnitureDefinition("hammock", "pet_game_hammock", "Hammock", "bed", 3, True, (1,), "sleep",
                            {"energy": 25, "mood": 4, "comfort": 10}, price=90, sell_back=45, unlock_level=2),
        FurnitureDefinition("bunk_bed", "pet_game_bunk_bed", "Bunk bed", "bed", 4, True, (1, 2), "sleep",
                            {"energy": 30, "comfort": 15}, price=160, sell_back=80, comfort=1, unlock_level=2),
        FurnitureDefinition("snack_bar", "pet_game_snack_bar", "Snack bar", "table", 2, True, (0,), "eat",
                            {"fullness": 35, "mood": 2}, price=50, sell_back=25),
        FurnitureDefinition("round_table", "pet_game_round_table", "Round table", "table", 3, True, (0, 2), "eat",
                            {"fullness": 50, "comfort": 8}, price=80, sell_back=40),
        FurnitureDefinition("picnic_table", "pet_game_picnic_table", "Picnic table", "table", 4, True, (0, 3), "eat",
                            {"fullness": 55, "mood": 4, "social": 6}, price=110, sell_back=55, unlock_level=3),
        FurnitureDefinition("typewriter_desk", "pet_game_typewriter_desk", "Typewriter desk", "workstation", 3,
                            True, (1,), "work", price=180, sell_back=90, profession="writing", unlock_level=3),
        FurnitureDefinition("greenhouse_shelf", "pet_game_greenhouse_shelf", "Greenhouse shelf", "workstation", 2,
                            True, (0,), "work", price=200, sell_back=100, comfort=2, profession="gardening",
                            unlock_level=3),
        FurnitureDefinition("sewing_table", "pet_game_sewing_table", "Sewing table", "workstation", 2, True, (0,),
                            "work", price=190, sell_back=95, profession="crafting", unlock_level=3),
        FurnitureDefinition("scratching_post", "pet_game_scratching_post", "Scratching post", "leisure", 1, True,
                            (0,), "play", {"mood": 12, "energy": -3}, price=30, sell_back=15,
                            use_ms=(20000, 35000)),
        FurnitureDefinition("bean_bag", "pet_game_bean_bag", "Bean bag", "leisure", 2, True, (0,), "relax",
                            {"mood": 8, "energy": 8, "comfort": 18}, price=55, sell_back=25, use_ms=(40000, 60000)),
        FurnitureDefinition("bookshelf", "pet_game_bookshelf", "Bookshelf", "leisure", 2, True, (0,), "relax",
                            {"mood": 12, "comfort": 6}, price=70, sell_back=35, comfort=1, use_ms=(40000, 70000),
                            unlock_level=2, poses=("read", "sit")),
        FurnitureDefinition("ball_pit", "pet_game_ball_pit", "Ball pit", "leisure", 3, True, (0, 2), "play",
                            {"mood": 25, "energy": -6}, price=95, sell_back=45, use_ms=(30000, 45000),
                            unlock_level=2),
        FurnitureDefinition("sofa", "pet_game_sofa", "Sofa", "leisure", 4, True, (1, 2), "relax",
                            {"mood": 10, "energy": 6, "comfort": 25, "social": 4}, price=140, sell_back=70,
                            comfort=2, use_ms=(40000, 60000), unlock_level=2),
        FurnitureDefinition("piano", "pet_game_piano", "Piano", "leisure", 3, True, (1,), "play",
                            {"mood": 18, "social": 4, "energy": -3}, price=150, sell_back=75,
                            use_ms=(40000, 60000), unlock_level=4, poses=("music", "sit")),
        FurnitureDefinition("rug", "pet_game_rug", "Rug", "decoration", 4, False, price=40, sell_back=20, comfort=3),
        # Decorations a pet also uses: paint at the easel, watch the fish or the clock, dress up at the wardrobe.
        FurnitureDefinition("easel", "pet_game_easel", "Easel painting", "decoration", 1, False, (0,), "play",
                            {"mood": 14, "energy": -2}, price=30, sell_back=15, comfort=2, use_ms=(30000, 45000),
                            unlock_level=2, poses=("paint", "play")),
        FurnitureDefinition("string_lights", "pet_game_string_lights", "String lights", "decoration", 3, False,
                            price=35, sell_back=15, comfort=3, unlock_level=3),
        FurnitureDefinition("aquarium", "pet_game_aquarium", "Aquarium", "decoration", 2, False, (0,), "relax",
                            {"mood": 10, "comfort": 8}, price=130, sell_back=65, comfort=4, use_ms=(40000, 60000),
                            unlock_level=4, poses=("watch", "sit")),
        FurnitureDefinition("grandfather_clock", "pet_game_grandfather_clock", "Grandfather clock", "decoration", 1,
                            False, (0,), "relax", {"mood": 4, "comfort": 6}, price=60, sell_back=30, comfort=2,
                            use_ms=(20000, 30000), unlock_level=5, poses=("watch", "sit")),
        # Platforms: a raised point is reached by a pet that climbs, or by anyone over pet stairs beside it.
        FurnitureDefinition("pet_stairs", "pet_game_pet_stairs", "Pet stairs", "decoration", 2, False,
                            price=25, sell_back=12, steps=True),
        FurnitureDefinition("cat_tree", "pet_game_cat_tree", "Cat tree", "leisure", 2, True, (0,), "relax",
                            {"mood": 14, "energy": 6, "comfort": 14}, price=85, sell_back=40, comfort=1,
                            use_ms=(40000, 60000), unlock_level=2, raised=True),
        FurnitureDefinition("climbing_wall", "pet_game_climbing_wall", "Climbing wall", "leisure", 2, True, (1,),
                            "play", {"mood": 22, "energy": -6}, price=110, sell_back=55, use_ms=(30000, 45000),
                            unlock_level=3, raised=True),
        # Washing: the floor always works (a pet tidies itself up); a tub is quicker and nicer.
        FurnitureDefinition("bath_tub", "pet_game_bath_tub", "Bath tub", "bath", 3, True, (1,), "wash",
                            {"hygiene": 60, "mood": 3, "comfort": 10}, price=70, sell_back=35, comfort=1,
                            poses=("bathe", "sit")),
        # The second furniture collection: more to sleep on, eat at, relax with and look at.
        FurnitureDefinition("floor_lamp", "pet_game_floor_lamp", "Floor lamp", "decoration", 1, False,
                            price=30, sell_back=15, comfort=2),
        FurnitureDefinition("hanging_plants", "pet_game_hanging_plants", "Hanging plants", "decoration", 2, False,
                            price=45, sell_back=22, comfort=3, unlock_level=2),
        FurnitureDefinition("wardrobe_closet", "pet_game_wardrobe_closet", "Wardrobe", "decoration", 2, False,
                            (0,), "relax", {"mood": 10, "social": 2}, price=70, sell_back=35, comfort=2,
                            use_ms=(20000, 35000), unlock_level=2, poses=("dress", "greet")),
        FurnitureDefinition("futon", "pet_game_futon", "Futon", "bed", 3, True, (1,), "sleep",
                            {"energy": 35, "comfort": 18}, price=70, sell_back=35, comfort=1),
        FurnitureDefinition("kotatsu", "pet_game_kotatsu", "Kotatsu", "table", 3, True, (0, 2), "eat",
                            {"fullness": 50, "comfort": 15, "social": 4}, price=140, sell_back=70, comfort=2,
                            unlock_level=4),
        FurnitureDefinition("tv_set", "pet_game_tv_set", "TV set", "leisure", 2, True, (0, 1), "relax",
                            {"mood": 14, "energy": 2, "social": 3}, price=120, sell_back=60, use_ms=(40000, 60000),
                            unlock_level=3, poses=("watch", "sit")),
        FurnitureDefinition("fireplace", "pet_game_fireplace", "Fireplace", "leisure", 3, True, (1,), "relax",
                            {"mood": 8, "energy": 4, "comfort": 22}, price=160, sell_back=80, comfort=3,
                            use_ms=(40000, 60000), unlock_level=4, poses=("watch", "sit")),
        FurnitureDefinition("rocking_horse", "pet_game_rocking_horse", "Rocking horse", "leisure", 2, True, (0,),
                            "play", {"mood": 18, "energy": -4}, price=90, sell_back=45, use_ms=(30000, 45000),
                            unlock_level=2),
        FurnitureDefinition("telescope", "pet_game_telescope", "Telescope", "leisure", 1, True, (0,), "play",
                            {"mood": 16, "energy": -2}, price=75, sell_back=37, use_ms=(30000, 45000),
                            unlock_level=3, poses=("watch", "play")),
        FurnitureDefinition("shower", "pet_game_shower", "Shower", "bath", 1, True, (0,), "wash",
                            {"hygiene": 70, "mood": 2}, price=90, sell_back=45, unlock_level=3, poses=("bathe", "sit")),
        # The kitchen: a stove is enough to cook everything; the counter is the nicer place to do it.
        FurnitureDefinition("stove", "pet_game_stove", "Stove", "workstation", 2, True, (0,), "work",
                            price=120, sell_back=60, comfort=1, profession="cooking"),
        FurnitureDefinition("kitchen_counter", "pet_game_kitchen_counter", "Kitchen counter", "workstation", 3, True,
                            (1,), "work", price=210, sell_back=105, comfort=2, profession="cooking", unlock_level=3),
        FurnitureDefinition("vegetable_patch", "pet_game_vegetable_patch", "Vegetable patch", "workstation", 3, True,
                            (1,), "work", price=130, sell_back=65, comfort=1, profession="gardening"),
        # From the travelling merchant's cart, three at a time in this order.
        FurnitureDefinition("gramophone", "pet_game_gramophone", "Gramophone", "leisure", 1, True, (0,), "relax",
                            {"mood": 14, "social": 4}, price=180, sell_back=90, comfort=2, use_ms=(40000, 60000),
                            poses=("music", "sit"), merchant=True),
        FurnitureDefinition("bonsai", "pet_game_bonsai", "Bonsai", "decoration", 1, False, price=110, sell_back=55,
                            comfort=4, merchant=True),
        FurnitureDefinition("koi_pond", "pet_game_koi_pond", "Koi pond", "leisure", 3, True, (0, 2), "relax",
                            {"mood": 12, "comfort": 16}, price=260, sell_back=130, comfort=4, use_ms=(40000, 60000),
                            poses=("watch", "sit"), merchant=True),
        FurnitureDefinition("paper_lantern", "pet_game_paper_lantern", "Paper lantern", "decoration", 1, False,
                            price=80, sell_back=40, comfort=3, merchant=True),
        FurnitureDefinition("treasure_chest", "pet_game_treasure_chest", "Treasure chest", "leisure", 2, True, (0,),
                            "play", {"mood": 20, "energy": -4}, price=150, sell_back=75, comfort=2,
                            use_ms=(30000, 45000), merchant=True),
        FurnitureDefinition("wind_chime", "pet_game_wind_chime", "Wind chime", "decoration", 1, False, price=70,
                            sell_back=35, comfort=3, merchant=True),
    ]


def _recipes() -> list[Recipe]:
    return [
        Recipe("letter", "pet_game_recipe_letter", "Write a letter", "writing", 120000, 6, 12, 5,
               phases=("draft", "write", "deliver")),
        Recipe("story", "pet_game_recipe_story", "Write a short story", "writing", 300000, 8, 36, 14,
               min_level=2, phases=("plan", "write", "edit"), unlock_level=2),
        Recipe("herbs", "pet_game_recipe_herbs", "Grow herbs", "gardening", 150000, 5, 0, 5,
               outputs={"herb": 2}, phases=("sow", "water", "harvest")),
        Recipe("flowers", "pet_game_recipe_flowers", "Grow flowers", "gardening", 240000, 5, 0, 8,
               outputs={"flower": 2}, min_level=2, phases=("sow", "water", "harvest"), unlock_level=2),
        Recipe("toy", "pet_game_recipe_toy", "Make a toy", "crafting", 180000, 7, 0, 6,
               inputs={"wood": 2}, outputs={"toy": 1}, phases=("choose", "shape", "finish")),
        Recipe("stool", "pet_game_recipe_stool", "Build a stool", "crafting", 300000, 8, 0, 12,
               inputs={"wood": 4}, outputs={"furniture:stool": 1}, min_level=2,
               phases=("choose", "shape", "finish"), unlock_level=3),
        # Advanced trades: a skilled pet (level 4) in a grown home (level 4) makes something bigger.
        Recipe("novel", "pet_game_recipe_novel", "Write a novel", "writing", 600000, 9, 120, 30,
               min_level=4, phases=("outline", "write", "revise"), unlock_level=4),
        Recipe("bouquet", "pet_game_recipe_bouquet", "Arrange a bouquet", "gardening", 240000, 5, 0, 16,
               inputs={"flower": 3}, outputs={"bouquet": 1}, min_level=4, phases=("pick", "arrange", "wrap"),
               unlock_level=4),
        Recipe("music_box", "pet_game_recipe_music_box", "Build a music box", "crafting", 420000, 8, 0, 24,
               inputs={"wood": 3, "toy": 1}, outputs={"music_box": 1}, min_level=4,
               phases=("choose", "shape", "tune"), unlock_level=4),
        Recipe("vegetables", "pet_game_recipe_vegetables", "Grow vegetables", "gardening", 180000, 5, 0, 6,
               outputs={"vegetable": 3}, phases=("sow", "water", "harvest")),
        # Dishes. None of them pays by itself: they are eaten, asked for in commissions, or sold.
        Recipe("bread", "pet_game_recipe_bread", "Bake bread", "cooking", 120000, 5, 0, 5,
               inputs={"flour": 2}, outputs={"bread": 1}, phases=("knead", "bake", "serve")),
        Recipe("salad", "pet_game_recipe_salad", "Toss a salad", "cooking", 90000, 4, 0, 4,
               inputs={"vegetable": 2}, outputs={"salad": 1}, phases=("chop", "toss", "serve")),
        Recipe("soup", "pet_game_recipe_soup", "Cook vegetable soup", "cooking", 180000, 5, 0, 8,
               inputs={"vegetable": 2, "herb": 1}, outputs={"soup": 1}, min_level=2,
               phases=("chop", "simmer", "serve"), unlock_level=2),
        Recipe("pancakes", "pet_game_recipe_pancakes", "Fry pancakes", "cooking", 150000, 6, 0, 8,
               inputs={"flour": 3}, outputs={"pancakes": 1}, min_level=2, phases=("mix", "fry", "serve"),
               unlock_level=2),
        Recipe("flower_tea", "pet_game_recipe_flower_tea", "Brew flower tea", "cooking", 100000, 4, 0, 8,
               inputs={"flower": 1, "herb": 1}, outputs={"flower_tea": 1}, min_level=2,
               phases=("pick", "steep", "serve"), unlock_level=3),
        Recipe("veggie_pie", "pet_game_recipe_veggie_pie", "Bake a vegetable pie", "cooking", 300000, 6, 0, 14,
               inputs={"flour": 2, "vegetable": 2}, outputs={"veggie_pie": 1}, min_level=3,
               phases=("knead", "fill", "bake", "serve"), unlock_level=3),
        Recipe("hot_pot", "pet_game_recipe_hot_pot", "Cook a hot pot", "cooking", 360000, 6, 0, 20,
               inputs={"vegetable": 3, "herb": 2}, outputs={"hot_pot": 1}, min_level=4,
               phases=("chop", "simmer", "serve"), unlock_level=4),
    ]


def _items() -> list[ItemDefinition]:
    return [
        ItemDefinition("wood", "pet_game_item_wood", "Wood", "material", buy_price=3, sell_price=1),
        ItemDefinition("herb", "pet_game_item_herb", "Herbs", "food", sell_price=2),
        ItemDefinition("flower", "pet_game_item_flower", "Flowers", "goods", sell_price=6),
        ItemDefinition("toy", "pet_game_item_toy", "Toy", "goods", sell_price=24),
        ItemDefinition("bouquet", "pet_game_item_bouquet", "Bouquet", "goods", sell_price=30),
        ItemDefinition("music_box", "pet_game_item_music_box", "Music box", "goods", sell_price=80),
        ItemDefinition("pebble", "pet_game_item_pebble", "Painted pebble", "goods", sell_price=5),
        ItemDefinition("shell", "pet_game_item_shell", "Seashell", "goods", sell_price=10),
        ItemDefinition("pinecone", "pet_game_item_pinecone", "Pine cone", "goods", sell_price=13),
        ItemDefinition("snow_globe", "pet_game_item_snow_globe", "Snow globe", "goods", sell_price=28),
        ItemDefinition("paper_fan", "pet_game_item_paper_fan", "Paper fan", "goods", sell_price=40),
        ItemDefinition("vegetable", "pet_game_item_vegetable", "Vegetables", "food", buy_price=4, sell_price=2),
        ItemDefinition("flour", "pet_game_item_flour", "Flour", "material", buy_price=3, sell_price=1),
        ItemDefinition("bread", "pet_game_item_bread", "Bread", "food", sell_price=9,
                       meal={"fullness": 15, "comfort": 5}),
        ItemDefinition("salad", "pet_game_item_salad", "Salad", "food", sell_price=11,
                       meal={"fullness": 10, "energy": 8}),
        ItemDefinition("soup", "pet_game_item_soup", "Vegetable soup", "food", sell_price=16,
                       meal={"fullness": 10, "comfort": 15}),
        ItemDefinition("pancakes", "pet_game_item_pancakes", "Pancakes", "food", sell_price=15,
                       meal={"fullness": 10, "mood": 12}),
        ItemDefinition("flower_tea", "pet_game_item_flower_tea", "Flower tea", "food", sell_price=14,
                       meal={"mood": 8, "comfort": 12}),
        ItemDefinition("veggie_pie", "pet_game_item_veggie_pie", "Vegetable pie", "food", sell_price=34,
                       meal={"fullness": 20, "mood": 10, "energy": 6}),
        ItemDefinition("hot_pot", "pet_game_item_hot_pot", "Hot pot", "food", sell_price=45,
                       meal={"social": 20, "mood": 10, "comfort": 10}),
    ]


def builtin_catalog() -> Catalog:
    """The playable built-in content; content packs extend this through the same checks."""
    return Catalog(_furniture(), _recipes(), _items(), patterns=BUILTIN_PATTERNS)


STARTER_KIT = {"furniture:bed_basic": 1, "furniture:table_basic": 1, "furniture:desk_basic": 1}
STARTER_COINS = 10
