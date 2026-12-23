"""
FrontEngine's own design tokens: two palettes and one spacing / type scale.

The window is a stage: a small copy of the user's own screens with everything FrontEngine
has put on them (``ui/stage``). What is on the stage carries the colour, so the frame around
it is a neutral grey that takes no side, like the frame of a picture or video editor. The
one use of colour in the frame is telling the kinds of overlay apart: a video is blue in the
navigation, in the list, and on its page's main button (``KINDS``).

Panels are flat and opaque and told apart by brightness, not by shadows or outlines.

Theme names: ``light``, ``dark`` and ``system`` (follow the operating system).
Settings written by earlier versions hold qt-material file names such as
``dark_amber.xml``; ``resolve_theme`` maps those onto light or dark instead of
failing.
"""
from __future__ import annotations

from typing import Dict, Optional

THEMES = ("system", "light", "dark")
DEFAULT_THEME = "system"

# One colour for each kind of overlay and a lighter one for hovering, both read with ``on_kind`` ink
# on them. The same in both themes: a kind keeps its colour.
KINDS: Dict[str, tuple[str, str]] = {
    "video": ("#6FA8FF", "#8FBBFF"),
    "image": ("#F2C14A", "#F7D27A"),
    "web": ("#62CDA0", "#86DAB6"),
    "text": ("#D3A8F5", "#DFC0F8"),
    "sound": ("#F59CB0", "#F8B5C4"),
    "widgets": ("#7ADAE3", "#9BE4EA"),
    "scene": ("#BFC9D2", "#D0D8DF"),
    "pet": ("#FF7E48", "#FF986C"),
}
# The kind behind a navigation picture that is not named after one.
_KIND_OF_PICTURE = {"gif": "image", "particle": "scene", "home": "pet"}
_KIND_TOKENS = {name: color for kind, (plain, hover) in KINDS.items()
                for name, color in ((f"kind_{kind}", plain), (f"kind_{kind}_hover", hover))}

LIGHT: Dict[str, str] = {
    **_KIND_TOKENS,
    "on_kind": "#14171A",
    "header": "#F6F6F5",          # the row of menus
    "window": "#CDD0D2",          # what the stage stands on, and the ground of a full page
    "panel": "#E6E7E8",           # navigation, a page beside the stage, a section of a full page
    "panel_nested": "#F4F4F3",    # something set apart inside a panel
    "hover": "#D6D8DA",
    "button": "#FFFFFF",          # stands out from both kinds of panel
    "button_edge": "#B4B9BD",
    "button_hover": "#DDDFE1",
    "surface": "#FFFFFF",         # menus, lists that pop up
    "surface_alt": "#EDEEEE",
    "input": "#FFFFFF",
    "well": "#FFFFFF",            # inputs and lists
    "well_edge": "#A9AEB2",
    "line": "#C2C6C9",            # between the sections of a page
    "selected": "#1F2225",        # the selected page or row
    "on_selected": "#FFFFFF",
    "bezel": "#1F2123",           # around a screen on the stage
    "stage_ground": "#5B6B78",    # a screen whose wallpaper is not shown
    "stage_line": "#FFFFFF",      # what is drawn over a screen: outlines, handles, words on a plate
    "knob": "#FFFFFF",            # slider handles
    "track": "#1F2225",           # the filled part of a slider
    "border": "#C2C6C9",
    "border_strong": "#70767B",
    "text": "#17191B",
    "muted": "#3F4549",
    "faint": "#4C5257",
    "accent": "#1F2225",          # the main action, where no kind gives it a colour
    "accent_hover": "#3A3F43",
    "accent_pressed": "#0C0E0F",
    "accent_line": "#1B5FC4",     # keyboard focus
    "accent_soft": "#C6CED4",     # selected rows and text
    "on_accent": "#FFFFFF",
    "danger": "#A3271A",
    "danger_soft": "#F3D3CE",
    "success": "#1D6233",
    "tooltip": "#1F2225",
    "on_tooltip": "#FFFFFF",
}

DARK: Dict[str, str] = {
    **_KIND_TOKENS,
    "on_kind": "#14171A",
    "header": "#2C2E31",
    "window": "#3A3D40",
    "panel": "#45484C",
    "panel_nested": "#53575C",
    "hover": "#5C6166",
    "button": "#61666B",
    "button_edge": "#61666B",
    "button_hover": "#696E74",
    "surface": "#35383B",
    "surface_alt": "#45484C",
    "input": "#303336",
    "well": "#303336",
    "well_edge": "#73787E",
    "line": "#5C6166",
    "selected": "#F3F3F1",
    "on_selected": "#14171A",
    "bezel": "#1F2123",
    "stage_ground": "#5B6B78",
    "stage_line": "#FFFFFF",
    "knob": "#F3F3F1",
    "track": "#F3F3F1",
    "border": "#5C6166",
    "border_strong": "#9AA0A5",
    "text": "#F3F3F1",
    "muted": "#D8DADC",
    "faint": "#C7CACD",
    "accent": "#F3F3F1",
    "accent_hover": "#FFFFFF",
    "accent_pressed": "#D3D5D6",
    "accent_line": "#9CC3FF",
    "accent_soft": "#626B73",
    "on_accent": "#14171A",
    "danger": "#FFB9AE",
    "danger_soft": "#71403B",
    "success": "#A6EBC0",
    "tooltip": "#F3F3F1",
    "on_tooltip": "#14171A",
}

PALETTES = {"light": LIGHT, "dark": DARK}

# One spacing and type scale for every page (pixels).
RADIUS = 6              # buttons and fields
RADIUS_SMALL = 5
RADIUS_FIELD = 6        # controls of more than one line
RADIUS_CARD = 8
RADIUS_NESTED = 6
# jf open huninn (粉圓, SIL OFL 1.1): rounded, and it covers every character of the Traditional
# Chinese interface. It lacks much of Simplified Chinese, so that language keeps the system font
# rather than mixing two typefaces in one line.
INK_FONT = "jf-openhuninn-2.1"
INK_FONT_SKIPPED_FOR = ("Simplified_Chinese",)
CONTROL_HEIGHT = 34
FONT_SIZE = 13
FONT_SMALL = 12
FONT_TITLE = 20
FONT_SECTION = 14


def kind_of(picture: str) -> str:
    """The kind of overlay a navigation picture stands for, or an empty string: it has no colour."""
    kind = _KIND_OF_PICTURE.get(picture, picture)
    return kind if kind in KINDS else ""


def resolve_theme(name: Optional[str], system_dark: bool = False) -> str:
    """``light`` or ``dark`` for a stored theme name, including legacy qt-material file names."""
    value = (name or DEFAULT_THEME).strip().lower() if isinstance(name, str) else DEFAULT_THEME
    if value in ("light", "dark"):
        return value
    if value.endswith(".xml"):                  # qt-material: light_blue.xml, dark_amber.xml, ...
        return "light" if value.startswith("light") else "dark"
    return "dark" if system_dark else "light"


def normalise_theme(name: Optional[str]) -> str:
    """The stored form: one of THEMES; legacy names become the light or dark they looked like."""
    if isinstance(name, str) and name.strip().lower() in THEMES:
        return name.strip().lower()
    if isinstance(name, str) and name.strip().lower().endswith(".xml"):
        return resolve_theme(name)
    return DEFAULT_THEME


def palette_for(theme: str) -> Dict[str, str]:
    """The colour tokens of a resolved theme (``light`` or ``dark``)."""
    return PALETTES.get(theme, LIGHT)
