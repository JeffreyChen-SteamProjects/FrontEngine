"""Wallpaper and flooring: patterns drawn from two colours, one for a zone's wall and one for its floor.

A pattern is data only - a style and two colours - so a content pack can bring one without any
picture, and a saved home stays valid when the pack is gone (the zone then shows its theme again).
"""
from __future__ import annotations

import re
from dataclasses import dataclass

SURFACES = ("wall", "floor")
STYLES = ("plain", "stripes", "dots", "checks", "panels", "stars", "bricks", "planks", "mats")
_PACK_PATTERN = re.compile(r"[a-z][a-z0-9_]{0,23}__[a-z][a-z0-9_]{0,21}")


@dataclass(frozen=True)
class PatternDefinition:
    identifier: str                      # a pack's is <pack>__<id>
    label_key: str                       # empty for a pack's: ``fallback`` is its name
    fallback: str
    surface: str
    style: str
    color: tuple[int, int, int]
    accent: tuple[int, int, int]


def _pattern(name: str, fallback: str, surface: str, style: str, color: tuple, accent: tuple) -> PatternDefinition:
    return PatternDefinition(name, "pet_home_pattern_" + name, fallback, surface, style, color, accent)


BUILTIN_PATTERNS = (
    _pattern("cream_stripes", "Cream stripes", "wall", "stripes", (247, 235, 212), (236, 214, 178)),
    _pattern("green_dots", "Green dots", "wall", "dots", (208, 222, 196), (170, 194, 152)),
    _pattern("blue_checks", "Blue checks", "wall", "checks", (210, 225, 238), (186, 208, 228)),
    _pattern("rose_panels", "Rose panels", "wall", "panels", (238, 210, 206), (212, 170, 168)),
    _pattern("night_stars", "Starry night", "wall", "stars", (52, 58, 104), (244, 214, 130)),
    _pattern("red_bricks", "Bricks", "wall", "bricks", (190, 112, 88), (160, 88, 68)),
    _pattern("oak_planks", "Oak planks", "floor", "planks", (200, 152, 104), (160, 114, 72)),
    _pattern("walnut_planks", "Walnut planks", "floor", "planks", (120, 82, 58), (88, 58, 40)),
    _pattern("kitchen_tiles", "Kitchen tiles", "floor", "checks", (240, 236, 226), (128, 150, 150)),
    _pattern("straw_mats", "Straw mats", "floor", "mats", (196, 194, 134), (110, 122, 72)),
    _pattern("red_carpet", "Red carpet", "floor", "dots", (164, 62, 62), (222, 172, 92)),
    _pattern("stone_slabs", "Stone slabs", "floor", "bricks", (166, 164, 158), (128, 126, 122)),
)
_SURFACE_OF = {pattern.identifier: pattern.surface for pattern in BUILTIN_PATTERNS}


def known_pattern(value: object, surface: str) -> bool:
    """A built-in pattern for this surface, or a well-formed content pack id (its pack may be missing)."""
    return isinstance(value, str) and (_SURFACE_OF.get(value) == surface
                                       or _PACK_PATTERN.fullmatch(value) is not None)


def check_pattern(pattern: PatternDefinition) -> None:
    colors = (pattern.color, pattern.accent)
    if (pattern.surface not in SURFACES or pattern.style not in STYLES
            or not known_pattern(pattern.identifier, pattern.surface)
            or any(len(color) != 3 or any(type(c) is not int or not 0 <= c <= 255 for c in color)
                   for color in colors)):
        raise ValueError(f"Invalid pattern {pattern.identifier!r}")
