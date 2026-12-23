"""Which page shows a file, for the places that take any kind: the Start page and its recent files.

A page's ``show_file`` puts the file on screen with the page's current settings, the way a file
dropped on that page does.
"""
from __future__ import annotations

from contextlib import nullcontext
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Optional

from PySide6.QtCore import QPoint

from frontengine.user_setting.user_setting_file import get_recent_media

if TYPE_CHECKING:
    from frontengine.ui.main_ui import FrontEngineMainUI


@dataclass(frozen=True)
class MediaRoute:
    category: str                    # what the file is remembered under in the recent files
    page: str                        # the page's attribute on the main window
    label_key: str
    icon: str
    suffixes: tuple[str, ...]


# A dropped file goes to the first route that takes it, so an animated format precedes stills.
ROUTES = (
    MediaRoute("gif", "gif_setting_ui", "tab_gif_text", "gif", (".gif", ".webp")),
    MediaRoute("video", "video_setting_ui", "tab_video_text", "video", (".mp4",)),
    MediaRoute("image", "image_setting_ui", "tab_image_text", "image", (".png", ".jpg", ".jpeg", ".bmp")),
    MediaRoute("sound", "sound_player_setting_ui", "tab_sound_text", "sound", (".mp3", ".wav")),
    MediaRoute("pet", "pet_setting_ui", "tab_pet_text", "pet", (".puppet",)),
)
SUFFIXES = tuple(suffix for route in ROUTES for suffix in route.suffixes)


def route_of(path: str, category: Optional[str] = None) -> Optional[MediaRoute]:
    """By the category it was remembered under, else by its file type."""
    if category is not None:
        return next((route for route in ROUTES if route.category == category), None)
    suffix = Path(path).suffix.lower()
    return next((route for route in ROUTES if suffix in route.suffixes), None)


def show_file(ui: "FrontEngineMainUI", path: str, category: Optional[str] = None,
              at: Optional[QPoint] = None) -> bool:
    """``at`` is a place on the desktop, for a file dropped on the stage."""
    route = route_of(path, category)
    if route is None or not Path(path).is_file():
        return False
    page = getattr(ui, route.page)
    placed = page.placed_at(at) if at is not None and hasattr(page, "placed_at") else nullcontext()
    with placed:
        page.show_file(path)
    return True


def recent_media(limit: int) -> list[tuple[MediaRoute, str]]:
    """The files shown last, newest first, that are still there."""
    found = []
    for category, path in get_recent_media():
        route = route_of(path, category)
        if route is not None and Path(path).is_file():
            found.append((route, path))
            if len(found) == limit:
                break
    return found
