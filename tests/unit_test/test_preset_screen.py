"""A preset covers every page with settings, and brings back what was on the screen when it was saved."""
import json
from types import SimpleNamespace

import pytest
from PySide6.QtCore import QObject
from PySide6.QtWidgets import QApplication

from frontengine.ui.menu import preset_menu
from frontengine.ui.menu.preset_menu import (
    _apply_state, _collect_state, apply_named_preset, apply_startup_preset, restore_last_session, save_last_session,
)
from frontengine.ui.menu.preset_screen import FEATURES, SCREEN_KEY, restore_screen, screen_state, wanted_features
from frontengine.ui.page.focus.focus_setting_ui import FocusSettingUI
from frontengine.ui.page.screen_care.screen_care_setting_ui import ScreenCareSettingUI
from frontengine.ui.page.text.text_setting_ui import TextSettingUI
from frontengine.ui.page.video.video_setting_ui import VideoSettingUI
from frontengine.ui.page.wallpaper.wallpaper_setting_ui import WallpaperSettingUI
from frontengine.user_setting.preset_repository import PresetRepository
from frontengine.user_setting.user_setting_file import user_setting_dict


class Window(QObject):
    """The few pages these tests need, under the names the main window gives them."""


@pytest.fixture
def window(lifetime_factory, monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    window = Window()
    lifetime = lifetime_factory()
    window.text_setting_ui = TextSettingUI(lifetime=lifetime)
    window.text_setting_ui.line_edit.setText("Back at three")
    window.video_setting_ui = VideoSettingUI(lifetime=lifetime)
    window.focus_setting_ui = FocusSettingUI(lifetime=lifetime)
    window.screen_care_setting_ui = ScreenCareSettingUI(lifetime=lifetime)
    window.wallpaper_setting_ui = WallpaperSettingUI(lifetime=lifetime)
    yield window
    for feature in FEATURES:
        page = getattr(window, feature.page, None)
        if page is not None:
            feature.stop(page)


def _save(window, name):
    PresetRepository().save(name, {**_collect_state(window), **screen_state(window)})


def _on(window):
    return wanted_features(screen_state(window))


def test_a_preset_keeps_the_pages_that_used_to_be_left_out(window):
    window.focus_setting_ui.dim_slider.setValue(33)
    window.wallpaper_setting_ui.shuffle_checkbox.setChecked(True)
    window.screen_care_setting_ui.filter_strength_slider.setValue(21)
    state = _collect_state(window)
    window.focus_setting_ui.dim_slider.setValue(60)
    window.wallpaper_setting_ui.shuffle_checkbox.setChecked(False)
    window.screen_care_setting_ui.filter_strength_slider.setValue(50)

    _apply_state(window, json.loads(json.dumps(state)))

    assert window.focus_setting_ui.dim_slider.value() == 33
    assert window.wallpaper_setting_ui.shuffle_checkbox.isChecked()
    assert window.screen_care_setting_ui.filter_strength_slider.value() == 21


def test_every_page_that_can_save_its_settings_is_part_of_a_preset():
    named = {attribute for _name, attribute in preset_menu._PRESET_PAGES}
    assert {feature.page for feature in FEATURES} <= named
    assert {"presentation_setting_ui", "tools_setting_ui", "widgets_setting_ui"} <= named


def test_loading_puts_back_what_was_on_the_screen_and_takes_the_rest_away(window):
    window.text_setting_ui.start()
    window.screen_care_setting_ui.start_filter()
    assert _on(window) == {"text", "filter"}
    _save(window, "Reading")
    window.text_setting_ui.close_overlays()
    window.focus_setting_ui.start_dim()

    assert apply_named_preset(window, "Reading")

    assert _on(window) == {"text", "filter"}
    assert not window.focus_setting_ui.dim_widget_list


def test_loading_the_same_preset_twice_does_not_stack_copies(window):
    window.text_setting_ui.start()
    _save(window, "Note")
    apply_named_preset(window, "Note")
    apply_named_preset(window, "Note")
    assert len(window.text_setting_ui.overlays) == 1


def test_a_preset_saved_with_an_empty_screen_leaves_the_screen_alone(window):
    _save(window, "Quiet")
    assert SCREEN_KEY not in PresetRepository().load("Quiet")
    window.text_setting_ui.start()
    apply_named_preset(window, "Quiet")
    assert _on(window) == {"text"}


def test_nothing_asks_for_a_file_when_the_saved_one_is_gone(window, monkeypatch):
    asked = []
    monkeypatch.setattr(window.video_setting_ui, "start", lambda: asked.append(True))
    assert restore_screen(window, {SCREEN_KEY: {"features": ["video"]}})
    assert not asked


@pytest.mark.parametrize("section", [None, [], "video", {"features": "video"}, {"features": [1, None, "nonsense"]}])
def test_a_malformed_screen_section_is_ignored(window, section):
    window.text_setting_ui.start()
    assert not restore_screen(window, {SCREEN_KEY: section})
    assert _on(window) == {"text"}


def test_the_last_session_brings_back_settings_only(window):
    window.text_setting_ui.start()
    window.focus_setting_ui.dim_slider.setValue(44)
    assert save_last_session(window)
    window.text_setting_ui.close_overlays()
    window.focus_setting_ui.dim_slider.setValue(70)
    assert restore_last_session(window)
    assert window.focus_setting_ui.dim_slider.value() == 44
    assert not _on(window)


def test_the_startup_preset_shows_its_overlays_once_the_window_is_up(window, monkeypatch):
    window.text_setting_ui.start()
    _save(window, "Morning")
    window.text_setting_ui.close_overlays()
    monkeypatch.setitem(user_setting_dict, "startup_preset", "Morning")
    apply_startup_preset(window)
    assert not _on(window)
    QApplication.processEvents()
    assert _on(window) == {"text"}


def test_pages_that_are_missing_are_skipped():
    assert screen_state(SimpleNamespace()) == {}
    assert restore_screen(SimpleNamespace(), {SCREEN_KEY: {"features": ["text"]}})
