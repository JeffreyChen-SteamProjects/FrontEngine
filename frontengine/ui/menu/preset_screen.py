"""What a preset remembers of the screen: the things that were on it when the preset was saved.

Settings alone left the screen as it was, so a rotation of presets on an unattended display showed nothing
new. A preset saved with something on screen puts that back and takes the rest away; one saved with an empty
screen, or by an older version, holds settings only and leaves the screen alone.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, TYPE_CHECKING

from frontengine.ui.page.page_overlays import alive
from frontengine.utils.logging.loggin_instance import front_engine_logger

if TYPE_CHECKING:
    from frontengine.ui.main_ui import FrontEngineMainUI

SCREEN_KEY = "on_screen"


@dataclass(frozen=True)
class Feature:
    """One thing a page can keep on the screen."""

    name: str
    page: str                                # the main window's attribute
    is_on: Callable[[object], bool]
    start: Callable[[object], object]
    stop: Callable[[object], object]


def _start_ready(page) -> None:
    # Asked first: with nothing set up, start opens a file dialog, and nobody may be there to close it.
    if page.has_playable_source():
        page.start()


def _media(name: str, page: str) -> Feature:
    return Feature(name, page, lambda ui: bool(alive(ui.overlays)), _start_ready, lambda ui: ui.close_overlays())


def _listed(name: str, page: str, widgets: str) -> Feature:
    return Feature(name, page, lambda ui: bool(alive(getattr(ui, widgets))),
                   lambda ui: getattr(ui, f"start_{name}")(), lambda ui: getattr(ui, f"stop_{name}")())


# Tools used for a moment (drawing, measuring, capturing) are not part of a setup, and pets come back by themselves.
FEATURES = (
    Feature("wallpaper", "wallpaper_setting_ui", lambda ui: bool(ui.wallpaper_widgets),
            lambda ui: ui.start_wallpaper(), lambda ui: ui.stop_wallpaper()),
    _media("video", "video_setting_ui"), _media("image", "image_setting_ui"), _media("web", "web_setting_ui"),
    _media("gif", "gif_setting_ui"), _media("sound", "sound_player_setting_ui"), _media("text", "text_setting_ui"),
    _media("particle", "particle_setting_ui"),
    _listed("spectrum", "widgets_setting_ui", "spectrum_widget_list"),
    _listed("monitor", "widgets_setting_ui", "monitor_widget_list"),
    _listed("now_playing", "widgets_setting_ui", "now_playing_widget_list"),
    _listed("dim", "focus_setting_ui", "dim_widget_list"), _listed("mask", "focus_setting_ui", "mask_widget_list"),
    _listed("filter", "screen_care_setting_ui", "filter_widget_list"),
    _listed("ruler", "screen_care_setting_ui", "ruler_widget_list"),
)


def _present(ui: "FrontEngineMainUI") -> list[tuple[Feature, object]]:
    return [(feature, getattr(ui, feature.page)) for feature in FEATURES if getattr(ui, feature.page, None) is not None]


def screen_state(ui: "FrontEngineMainUI") -> dict:
    """The preset section naming what is on screen now; empty when nothing is."""
    names = [feature.name for feature, page in _present(ui) if feature.is_on(page)]
    return {SCREEN_KEY: {"features": names}} if names else {}


def wanted_features(state: dict) -> set[str]:
    """The names a preset holds; anything malformed or unknown is ignored."""
    section = state.get(SCREEN_KEY)
    names = section.get("features") if isinstance(section, dict) else None
    known = {feature.name for feature in FEATURES}
    return {name for name in names if isinstance(name, str) and name in known} if isinstance(names, list) else set()


def restore_screen(ui: "FrontEngineMainUI", state: dict) -> bool:
    """Make the screen what it was when the preset was saved; False when the preset does not say."""
    wanted = wanted_features(state)
    if not wanted:
        return False
    for feature, page in _present(ui):
        try:
            if feature.is_on(page):
                feature.stop(page)
            if feature.name in wanted:
                feature.start(page)
        except Exception as error:  # pragma: no cover - one page must not keep the others off the screen
            front_engine_logger.warning(f"[PresetScreen] {feature.name} failed: {error!r}")
    return True
