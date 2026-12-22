"""The live list: one row per thing on screen, with its own controls."""
from __future__ import annotations

from pathlib import Path

import pytest
from PySide6.QtCore import QCoreApplication, QEvent
from PySide6.QtWidgets import QWidget

from frontengine.show.base_widget import BaseWidget
from frontengine.show.video.video_player import VideoWidget
from frontengine.ui.page.control_center.overlay_entries import DETAIL_LIMIT, OverlayKind, describe, entries_of
from frontengine.ui.page.overlay_list import OPACITY_FROM_WIDTH


def _settle() -> None:
    for _ in range(5):
        QCoreApplication.processEvents()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    QCoreApplication.processEvents()


class _Picture(BaseWidget):
    def __init__(self, name: str = "cat.png") -> None:
        super().__init__()
        self.image_path = Path("somewhere") / name
        self.muted = False
        self.resize(20, 20)

    def set_muted(self, muted: bool) -> None:
        self.muted = muted


@pytest.fixture(name="window")
def _window(make_main_window):
    window = make_main_window()
    window.resize(1280, 800)
    window.show()
    window.sidebar.select_page_id("tab_control_center_text")
    _settle()
    yield window
    window.control_center_ui.clear_all()
    _settle()


def _open(window, *widgets) -> list:
    for widget in widgets:
        widget.show()
        window.image_setting_ui.image_widget_list.append(widget)
    window.control_center_ui.overlay_list.refresh()
    _settle()
    return window.control_center_ui.overlay_list.rows


def test_nothing_on_screen_says_so_and_offers_nothing(window):
    centre = window.control_center_ui
    assert centre.overlay_list.rows == [] and centre.overlay_list.empty_label.isVisible()
    assert not any(button.isEnabled() for button in (
        centre.hide_all_button, centre.show_all_button, centre.mute_all_button, centre.unlock_check))


def test_each_picture_is_a_row_with_its_file_name(window):
    rows = _open(window, _Picture("cat.png"), _Picture("dog.png"))
    assert [row.name.text() for row in rows] == ["Image", "Image"]
    assert [row.detail.full_text() for row in rows] == ["cat.png", "dog.png"]
    assert not window.control_center_ui.overlay_list.empty_label.isVisible()
    assert window.control_center_ui.hide_all_button.isEnabled()


def test_a_row_hides_fades_mutes_and_closes_only_its_own_overlay(window):
    first, second = _Picture("cat.png"), _Picture("dog.png")
    rows = _open(window, first, second)
    rows[0].visible_button.click()
    assert not first.isVisible() and second.isVisible()
    assert "hidden" in rows[0].detail.full_text()
    rows[0].visible_button.click()
    assert first.isVisible()
    rows[1].slider.setValue(70)
    assert second.opacity == pytest.approx(.7) and first.opacity == pytest.approx(.2)
    rows[1].mute_button.click()
    assert second.muted and not first.muted
    rows[0].close_button.click()
    _settle()
    assert window.image_setting_ui.image_widget_list == [second]
    assert [row.detail.full_text() for row in window.control_center_ui.overlay_list.rows] == ["dog.png"]


def test_a_row_follows_a_change_made_elsewhere(window):
    picture = _Picture()
    row = _open(window, picture)[0]
    window.control_center_ui.step_opacity_all(.3)
    window.control_center_ui.hide_all()
    window.control_center_ui.overlay_list.refresh()
    assert row.slider.value() == round(picture.opacity * 100)
    assert row.visible_button.toolTip() == "Show"


def test_a_feature_is_one_row_and_its_page_knows_it_was_closed(window):
    care = window.screen_care_setting_ui
    care.start_filter()
    care.start_filter()
    centre = window.control_center_ui
    centre.overlay_list.refresh()
    [row] = centre.overlay_list.rows
    assert row.name.text() == "Screen filter" and care.filter_button.text() == "Turn filter off"
    row.close_button.click()
    _settle()
    assert not care.filter_widget_list and care.filter_button.text() == "Turn filter on"
    assert centre.overlay_list.rows == []


def test_a_row_opens_the_page_it_came_from(window):
    row = _open(window, _Picture())[0]
    row.page_button.click()
    assert window.page_stack.currentWidget() is window.image_setting_ui


def test_every_registered_source_names_itself_and_an_existing_page(window):
    kinds = [kind for _provider, kind in window.control_center_ui._extra_overlay_sources]
    assert len(kinds) > 20
    for kind in kinds:
        assert kind.key != OverlayKind.key, kind
        assert window.sidebar.page_index(kind.page) is not None, kind


def test_a_dashboard_page_is_listed_once(window):
    pages = [QWidget(), QWidget()]
    for page in pages:
        page.show()
    window.web_setting_ui.web_widget_list.extend(pages)
    window.web_setting_ui.dashboard_widgets.extend(pages)
    [entry] = window.control_center_ui.overlay_entries()
    assert entry.label == "Web dashboard" and len(entry.widgets) == 2
    entry.close()
    assert not window.web_setting_ui.web_widget_list and not window.web_setting_ui.dashboard_widgets


def test_a_narrow_row_leaves_the_opacity_to_the_page(window):
    row = _open(window, _Picture())[0]
    assert row.width() >= OPACITY_FROM_WIDTH and row.slider.isVisible()
    row.resize(OPACITY_FROM_WIDTH - 1, row.height())
    assert not row.slider.isVisible() and not row.value.isVisible()


def test_an_overlay_qt_already_deleted_is_not_listed(window):
    picture = _Picture()
    _open(window, picture)
    picture.close()
    _settle()
    assert window.control_center_ui.overlay_entries() == []


def test_what_an_overlay_shows_is_described_in_one_short_line():
    class Note:
        text = "first line\n\n second   line " + "x" * 200
    said = describe(Note())
    assert said.startswith("first line second line") and len(said) == DETAIL_LIMIT and said.endswith("…")
    assert describe(object()) == ""
    assert entries_of([], OverlayKind()) == []


def test_the_lock_switch_shows_what_the_overlays_do(window):
    centre = window.control_center_ui
    picture = _Picture()
    _open(window, picture)
    assert centre.unlock_check.isEnabled() and not centre.unlock_check.isChecked()
    centre.unlock_check.click()
    assert picture.overlay_locked is False
    centre.toggle_lock_all()
    assert picture.overlay_locked is True and not centre.unlock_check.isChecked()


def test_mute_all_reaches_a_video(window, tmp_path):
    film = tmp_path / "film.mp4"
    film.write_bytes(b"")
    video = VideoWidget(str(film))
    window.video_setting_ui.video_widget_list.append(video)
    window.control_center_ui.set_mute_all(True)
    assert video.muted
    window.control_center_ui.set_mute_all(False)
    assert not video.muted
