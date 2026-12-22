"""The Start page: files, errands, what is on screen, presets and the home, through plain functions."""
from pathlib import Path

import pytest
from PySide6.QtCore import QEvent, QMimeData, QPoint, QPointF, Qt, QUrl
from PySide6.QtGui import QDragEnterEvent, QDragLeaveEvent, QDropEvent
from PySide6.QtWidgets import QApplication, QFileDialog, QWidget

from frontengine.ui import media_routes
from frontengine.ui.page.control_center.overlay_entries import OverlayKind, entries_of
from frontengine.ui.page.start.start_page import ERRANDS, HomeSummary, RecentFile, StartPage, StartSources
from frontengine.ui.page.tiles import Tile, TileGrid
from frontengine.user_setting.user_setting_file import add_recent_file, get_recent_media, user_setting_dict


class Desk:
    """What the main window would hand over, recorded."""

    def __init__(self):
        self.calls, self.widgets, self.files, self.names = [], [], [], []
        self.can_show = True
        self.home = HomeSummary(False, "No home yet.")

    def _note(self, *call):
        self.calls.append(call)
        return self.can_show

    def sources(self) -> StartSources:
        return StartSources(
            overlays=lambda: entries_of(self.widgets, OverlayKind("tab_image_text", "Image", "image", "tab_image_text")),
            open_page=lambda page: self._note("page", page), file_types=(".png", ".mp4"),
            show_file=lambda path, category=None: self._note("file", path, category),
            recent=lambda limit: self.files[:limit], presets=lambda: self.names,
            apply_preset=lambda name: self._note("preset", name), save_preset=lambda: self._note("save"),
            home=lambda: self.home)


@pytest.fixture
def desk():
    return Desk()


@pytest.fixture
def page(desk, lifetime_factory):
    made = StartPage(desk.sources(), lifetime=lifetime_factory())
    made.resize(1000, 760)
    made.show()
    QApplication.processEvents()
    yield made
    made.hide()


def _file(path: str) -> QMimeData:
    data = QMimeData()
    data.setUrls([QUrl.fromLocalFile(path)])
    return data


def _enter(page, data) -> QDragEnterEvent:
    event = QDragEnterEvent(QPoint(400, 700), Qt.DropAction.CopyAction, data, Qt.MouseButton.LeftButton,
                            Qt.KeyboardModifier.NoModifier)
    event.ignore()
    QApplication.sendEvent(page, event)
    return event


def test_every_errand_opens_its_page(page, desk):
    for tile in page.errands.tiles:
        tile.click()
    assert desk.calls == [("page", entry[1]) for entry in ERRANDS]


def test_a_file_dropped_anywhere_on_the_page_is_shown(page, desk, tmp_path):
    path = str(tmp_path / "photo.png")
    data = _file(path)
    assert _enter(page, data).isAccepted() and page.drop_zone._held
    QApplication.sendEvent(page, QDragLeaveEvent())
    assert not page.drop_zone._held
    _enter(page, data)                                 # Qt delivers a drop only where a drag has entered
    QApplication.sendEvent(page, QDropEvent(QPointF(400, 700), Qt.DropAction.CopyAction, data,
                                            Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier,
                                            QEvent.Type.Drop))
    [(kind, shown, category)] = desk.calls
    assert (kind, Path(shown), category) == ("file", Path(path), None)
    assert page.message.isHidden()


def test_a_file_it_does_not_take_is_refused(page, desk):
    data = _file("C:/notes.txt")                       # held here: an event does not own its data
    _enter(page, data)
    assert not page.drop_zone._held and desk.calls == []


def test_choosing_a_file_shows_it_and_cancelling_does_nothing(page, desk, monkeypatch):
    answers = [("C:/clip.mp4", ""), ("", "")]
    monkeypatch.setattr(QFileDialog, "getOpenFileName", lambda *_args: answers.pop(0))
    page.drop_zone.choose_button.click()
    page.drop_zone.choose_button.click()
    assert desk.calls == [("file", "C:/clip.mp4", None)]


def test_a_file_that_cannot_be_shown_is_named(page, desk):
    desk.can_show = False
    page.show_dropped("C:/gone/clip.mp4")
    assert "clip.mp4" in page.message.text() and not page.message.isHidden()
    desk.can_show = True
    page.show_dropped("C:/clip.mp4")
    assert page.message.isHidden()


def test_files_shown_before_are_offered_again(page, desk):
    assert page.recent_section.isHidden()
    desk.files = [RecentFile("video", "Video", "C:/a/clip.mp4", "video"), RecentFile("image", "Image", "C:/b.webp", "image")]
    page.refresh()
    assert not page.recent_section.isHidden()
    first, second = page.recent.tiles
    assert (first.title.full_text(), first.detail.full_text(), first.toolTip()) == ("clip.mp4", "Video", "C:/a/clip.mp4")
    second.click()
    assert desk.calls == [("file", "C:/b.webp", "image")]           # back to the page it was shown from
    page.refresh()
    assert page.recent.tiles == [first, second]                    # unchanged: the tiles stay


def test_presets_are_applied_from_here(page, desk):
    assert "preset" in page.preset_note.text().lower() and page.presets.isHidden()
    desk.names = ["Evening", "Work"]
    page.refresh()
    assert not page.presets.isHidden()
    page.presets.tiles[1].click()
    assert desk.calls == [("preset", "Work")]
    assert page.preset_note.text().startswith("Work is set")
    desk.can_show = False
    page.presets.tiles[0].click()
    assert "Evening" in page.preset_note.text() and "could not" in page.preset_note.text()


def test_the_home_is_summed_up(page, desk):
    assert page.home_status.text() == "No home yet." and page.home_waiting.isHidden()
    desk.home = HomeSummary(True, "Day 3", ("Mochi has a wish", "2 jobs wait for materials"))
    page.refresh()
    assert page.home_waiting.text() == "Mochi has a wish · 2 jobs wait for materials"
    page.home_button.click()
    assert desk.calls == [("page", "tab_pet_home_text")]


def test_what_is_on_screen_is_listed(page, desk):
    overlay = QWidget()
    overlay.show()
    desk.widgets.append(overlay)
    page.refresh()
    try:
        [row] = page.overlays.rows
        row.page_button.click()
        assert desk.calls == [("page", "tab_image_text")]
    finally:
        overlay.close()


# ----- tiles ------------------------------------------------------------------------------

def test_tiles_share_the_width_in_equal_columns():
    grid = TileGrid(tuple(Tile("text", str(number)) for number in range(5)), least=190)
    grid.resize(620, 400)
    grid.show()
    QApplication.processEvents()
    try:
        assert [tile.x() for tile in grid.tiles[:3]] == [0, 209, 418]
        assert len({tile.width() for tile in grid.tiles}) == 1
        assert grid.tiles[3].y() == grid.tiles[4].y() > grid.tiles[0].y()
        grid.resize(200, 400)
        QApplication.processEvents()
        assert {tile.x() for tile in grid.tiles} == {0} and grid.tiles[0].width() == 200
    finally:
        grid.close()


# ----- the files behind it ----------------------------------------------------------------

def test_a_file_goes_to_the_page_that_shows_its_type():
    assert media_routes.route_of("C:/X.GIF").page == "gif_setting_ui"
    assert media_routes.route_of("x.webp").page == "gif_setting_ui"
    assert media_routes.route_of("x.webp", "image").page == "image_setting_ui"     # it was a still
    assert media_routes.route_of("x.wav").page == "sound_player_setting_ui"
    assert media_routes.route_of("x.txt") is None and media_routes.route_of("x.png", "particle") is None


def test_every_route_leads_to_a_page_that_can_show_a_file(make_main_window, tmp_path, monkeypatch):
    window = make_main_window()
    for route in media_routes.ROUTES:
        page, shown = getattr(window, route.page), []
        monkeypatch.setattr(page, "show_file", shown.append)
        path = tmp_path / f"{route.category}{route.suffixes[0]}"
        assert media_routes.show_file(window, str(path)) is False and shown == []      # not there yet
        path.write_bytes(b"x")
        assert media_routes.show_file(window, str(path)) is True and shown == [str(path)]


def test_recent_files_are_kept_newest_first_across_the_pages(tmp_path):
    user_setting_dict["recent_files"] = {"image": ["old.png"], "particle": ["spark.png"]}
    user_setting_dict["recent_media"] = [["video"], "junk", ["image", 3]]
    first, second = tmp_path / "one.png", tmp_path / "two.mp4"
    for path in (first, second):
        path.write_bytes(b"x")
    add_recent_file("image", str(first))
    add_recent_file("video", str(second))
    add_recent_file("image", str(first))
    assert get_recent_media() == [("image", str(first)), ("video", str(second)), ("image", "old.png"),
                                  ("particle", "spark.png")]
    assert [path for _route, path in media_routes.recent_media(6)] == [str(first), str(second)]   # old.png is gone
    assert len(media_routes.recent_media(1)) == 1


def test_the_window_opens_the_home_first_and_offers_start_above_it(make_main_window):
    window = make_main_window()
    assert window.sidebar.page_id(0) == "tab_start_text"
    window.sidebar.select_page_id("tab_start_text")
    assert window.page_stack.currentWidget() is window.start_page
    assert window.start_page.home_status.text()
