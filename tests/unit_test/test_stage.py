"""The stage: the screen in miniature, its layers, the inspector beside it and where pages stand."""
import os
from pathlib import Path

import pytest
from PySide6.QtCore import QCoreApplication, QEvent, QMimeData, QPoint, QPointF, QRect, QSize, Qt, QUrl
from PySide6.QtGui import QColor, QDragEnterEvent, QDragMoveEvent, QDropEvent, QGuiApplication, QImage, QPainter
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QStackedWidget, QWidget

from frontengine.show.base_widget import BaseWidget
from frontengine.ui.nav.workspace import (BESIDE, FULL, INSPECTOR_WIDTH, PAGE_LEAST, PAGE_MOST, STAGE, STAGE_LEAST,
                                          Workspace)
from frontengine.ui.page.control_center.overlay_entries import OverlayKind, entries_of
from frontengine.ui.stage import wallpaper as wallpaper_module
from frontengine.ui.stage.canvas import SMALLEST, resized
from frontengine.ui.stage.inspector import LayerInspector
from frontengine.ui.stage.layer import EDGE, Layer, inside, layers_of, place_at
from frontengine.ui.stage.picture import picture_of
from frontengine.ui.stage.stage_view import StageView
from frontengine.ui.stage.wallpaper import Wallpaper

PICTURES = OverlayKind("tab_image_text", "Image", "image", "tab_image_text")
LEFT = Qt.MouseButton.LeftButton


def _settle() -> None:
    for _ in range(5):
        QCoreApplication.processEvents()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)


class Card(BaseWidget):
    """An overlay of one colour."""

    def __init__(self, name: str, color: str, rect: QRect) -> None:
        super().__init__()
        self.image_path, self.color, self.settled = Path(name), QColor(color), 0
        self.image = QImage(120, 60, QImage.Format.Format_RGB32)
        self.opacity = 1.0
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint)
        self.setGeometry(rect)

    def draw_content(self, painter: QPainter) -> None:
        painter.fillRect(self.rect(), self.color)

    def remember_geometry(self) -> None:
        self.settled += 1


class Desk:
    """A stage with whatever is in ``widgets`` on it."""

    def __init__(self) -> None:
        self.widgets: list[QWidget] = []
        self.stage = StageView(lambda: entries_of(self.widgets, PICTURES), (".png", ".mp4"))
        self.stage.resize(700, 760)
        self.stage.show()
        _settle()

    def put(self, name: str, color: str, rect: QRect, *, show: bool = True) -> Card:
        card = Card(name, color, rect)
        if show:
            card.show()
            card.setGeometry(rect)
        self.widgets.append(card)
        self.stage.refresh()
        _settle()
        return card

    def layer(self, card: QWidget) -> Layer:
        return next(layer for layer in self.stage.canvas.layers if layer.widget is card)

    def at(self, card: QWidget, across: float = .5, down: float = .5) -> QPoint:
        rect = self.stage.canvas.to_stage(card.geometry())
        return QPointF(rect.x() + rect.width() * across, rect.y() + rect.height() * down).toPoint()

    def close(self) -> None:
        for widget in self.widgets:
            widget.close()
        self.stage.close()
        _settle()


@pytest.fixture
def desk():
    made = Desk()
    yield made
    made.close()


@pytest.fixture
def area() -> QRect:
    return QGuiApplication.primaryScreen().availableGeometry()


# ----- the miniature ----------------------------------------------------------------------

def test_an_overlay_stands_on_the_stage_where_it_is_on_the_desktop(desk, area):
    card = desk.put("cat.png", "#d02020", QRect(area.x() + 100, area.y() + 200, 200, 100))
    canvas = desk.stage.canvas
    image = canvas.grab().toImage()
    ratio = image.devicePixelRatio()
    pixel = image.pixelColor((QPointF(desk.at(card)) * ratio).toPoint())
    assert (pixel.red(), pixel.green()) == (0xd0, 0x20)
    outside = image.pixelColor((QPointF(desk.at(card, 1.2)) * ratio).toPoint())
    assert outside.red() < 0xc0
    for point in (QPoint(area.x(), area.y()), QPoint(area.x() + 333, area.y() + 251)):
        back = canvas.to_desktop(canvas.to_stage(QRect(point, QSize(1, 1))).topLeft())
        assert (back - point).manhattanLength() <= 2


def test_clicking_selects_the_topmost_and_clicking_beside_them_selects_none(desk, area):
    low = desk.put("low.png", "#208020", QRect(area.x() + 100, area.y() + 100, 300, 300))
    top = desk.put("top.png", "#202080", QRect(area.x() + 200, area.y() + 200, 100, 100))
    seen = []
    desk.stage.selection_changed.connect(seen.append)
    QTest.mouseClick(desk.stage.canvas, LEFT, pos=desk.at(top))
    assert desk.stage.selected.widget is top
    QTest.mouseClick(desk.stage.canvas, LEFT, pos=desk.at(low, .1, .1))
    assert desk.stage.selected.widget is low
    assert [row.detail.full_text() for row in desk.stage.overlays.rows if row.is_selected] == ["low.png"]
    empty = desk.stage.canvas.to_stage(QRect(area.x() + 600, area.y() + 600, 1, 1)).topLeft().toPoint()
    QTest.mouseClick(desk.stage.canvas, LEFT, pos=empty)
    assert desk.stage.selected is None
    assert [layer and layer.widget for layer in seen] == [top, low, None]


def test_one_that_covers_the_screen_is_taken_only_where_nothing_else_is(desk, area):
    desk.put("small.png", "#208020", QRect(area.x() + 100, area.y() + 100, 100, 100))
    whole = desk.put("whole.png", "#202080", QGuiApplication.primaryScreen().geometry())
    canvas = desk.stage.canvas
    assert canvas.layer_at(QPointF(desk.at(desk.widgets[0]))).widget is desk.widgets[0]
    assert canvas.layer_at(QPointF(desk.at(whole, .9, .9))).widget is whole


def test_dragging_moves_the_overlay_and_remembers_it_once(desk, area):
    card = desk.put("cat.png", "#d02020", QRect(area.x() + 100, area.y() + 100, 200, 100))
    canvas, start = desk.stage.canvas, desk.at(card)
    QTest.mousePress(canvas, LEFT, pos=start)
    QTest.mouseMove(canvas, start + QPoint(1, 0))
    assert card.pos() == QPoint(area.x() + 100, area.y() + 100)               # an unsteady hand is no move
    _drag(canvas, start + QPoint(20, 10))
    _drag(canvas, start + QPoint(40, 30))
    assert card.settled == 0
    QTest.mouseRelease(canvas, LEFT, pos=start + QPoint(40, 30))
    moved = card.pos() - QPoint(area.x() + 100, area.y() + 100)
    assert abs(moved.x() - 40 / canvas.scale) <= 2
    assert abs(moved.y() - 30 / canvas.scale) <= 2
    assert card.size() == QSize(200, 100)
    assert card.settled == 1


def _drag(canvas, point: QPoint, modifiers=Qt.KeyboardModifier.NoModifier) -> None:
    from PySide6.QtGui import QMouseEvent
    event = QMouseEvent(QEvent.Type.MouseMove, QPointF(point), QPointF(canvas.mapToGlobal(point)),
                        Qt.MouseButton.NoButton, LEFT, modifiers)
    QCoreApplication.sendEvent(canvas, event)


def test_a_corner_resizes_it_in_its_shape_and_shift_frees_the_shape(desk, area):
    card = desk.put("cat.png", "#d02020", QRect(area.x() + 100, area.y() + 100, 200, 100))
    canvas = desk.stage.canvas
    desk.stage.select(desk.layer(card))
    corner = desk.at(card, 1, 1)
    QTest.mousePress(canvas, LEFT, pos=corner)
    _drag(canvas, corner + QPoint(50, 0))
    assert card.width() > 220
    assert card.width() == pytest.approx(card.height() * 2, abs=2)
    height = card.height()
    _drag(canvas, corner + QPoint(80, 0), Qt.KeyboardModifier.ShiftModifier)
    assert card.height() < height
    assert card.pos() == QPoint(area.x() + 100, area.y() + 100)
    QTest.mouseRelease(canvas, LEFT, pos=corner + QPoint(80, 0))


@pytest.mark.parametrize("corner", [(-1, -1), (1, -1), (-1, 1), (1, 1)])
def test_the_corner_across_stays_where_it_is(corner):
    rect = QRect(100, 100, 200, 100)
    for keep in (True, False):
        for step in (QPoint(40, 25), QPoint(-1000, -1000), QPoint(1000, 1000)):
            result = resized(rect, corner, step, keep_shape=keep)
            assert min(result.width(), result.height()) >= SMALLEST
            assert (result.left() == rect.left()) if corner[0] > 0 else (result.right() == rect.right())
            assert (result.top() == rect.top()) if corner[1] > 0 else (result.bottom() == rect.bottom())


def test_the_keyboard_picks_moves_and_lets_go(desk, area):
    low = desk.put("low.png", "#208020", QRect(area.x() + 100, area.y() + 100, 100, 100))
    top = desk.put("top.png", "#202080", QRect(area.x() + 300, area.y() + 300, 100, 100))
    canvas = desk.stage.canvas
    picked = []
    for _ in range(3):
        QTest.keyClick(canvas, Qt.Key.Key_Return)
        picked.append(desk.stage.selected.widget)
    assert picked == [top, low, top]
    QTest.keyClick(canvas, Qt.Key.Key_Right)
    QTest.keyClick(canvas, Qt.Key.Key_Up, Qt.KeyboardModifier.ShiftModifier)
    assert top.pos() == QPoint(area.x() + 310, area.y() + 299)
    QTest.keyClick(canvas, Qt.Key.Key_Escape)
    assert desk.stage.selected is None


def test_a_file_let_go_on_the_stage_says_where_on_the_desktop(desk, area, tmp_path):
    dropped = []
    notes, clip = tmp_path / "notes.txt", tmp_path / "clip.mp4"
    desk.stage.file_dropped.connect(lambda path, point: dropped.append((Path(path), point)))
    canvas, data = desk.stage.canvas, QMimeData()
    data.setUrls([QUrl.fromLocalFile(str(notes)), QUrl.fromLocalFile(str(clip))])
    target = QPoint(area.x() + 400, area.y() + 300)
    place = canvas.to_stage(QRect(target, QSize(1, 1))).topLeft()
    none, copy = Qt.KeyboardModifier.NoModifier, Qt.DropAction.CopyAction
    enter = QDragEnterEvent(place.toPoint(), copy, data, LEFT, none)
    QCoreApplication.sendEvent(canvas, enter)
    QCoreApplication.sendEvent(canvas, QDragMoveEvent(place.toPoint(), copy, data, LEFT, none))
    assert enter.isAccepted()                  # the outline of what would come
    assert not canvas.grab().isNull()
    QCoreApplication.sendEvent(canvas, QDropEvent(place, copy, data, LEFT, none))
    [(path, point)] = dropped
    assert path == clip
    assert (point - target).manhattanLength() <= 4
    data.setUrls([QUrl.fromLocalFile("C:/notes.txt")])
    refused = QDragEnterEvent(place.toPoint(), copy, data, LEFT, none)
    refused.ignore()
    QCoreApplication.sendEvent(canvas, refused)
    assert not refused.isAccepted()


def test_pictures_are_left_out_while_overlays_are_kept_from_capture(desk, area, monkeypatch):
    from frontengine.utils.screen_privacy import capture_affinity
    card = desk.put("cat.png", "#d02020", QRect(area.x() + 100, area.y() + 100, 200, 100))
    canvas = desk.stage.canvas
    assert canvas._pictures
    monkeypatch.setattr(capture_affinity, "hidden", lambda: True)
    canvas.tick()
    assert not canvas._pictures
    pixel = canvas.grab().toImage().pixelColor(desk.at(card))
    assert (pixel.red(), pixel.green(), pixel.blue()) != (0xd0, 0x20, 0x20)


def test_each_tick_renews_one_picture_and_a_hidden_stage_none(desk, area, monkeypatch):
    from frontengine.ui.stage import canvas as canvas_module
    for number in range(3):
        desk.put(f"{number}.png", "#d02020", QRect(area.x() + 100 * number, area.y() + 100, 80, 80))
    drawn = []
    monkeypatch.setattr(canvas_module, "picture_of", lambda widget, size: drawn.append(widget) or QImage(size, QImage.Format.Format_RGB32))
    for _ in range(3):
        desk.stage.canvas.tick()
    assert sorted(map(id, drawn)) == sorted(map(id, desk.widgets))
    assert desk.stage.canvas._timer.isActive()
    desk.stage.hide()
    assert not desk.stage.canvas._timer.isActive()


def test_a_window_that_closes_takes_no_screen_away_from_the_stage(desk):
    """PySide makes the screen a window names its child: deleting the window spoils that object for all."""
    from shiboken6 import delete
    held = desk.stage.canvas.screen_shown
    window = QWidget()
    window.show()
    assert window.screen() is held
    delete(window)
    desk.stage.canvas.tick()
    assert desk.stage.canvas.screen_shown.geometry() == QGuiApplication.primaryScreen().geometry()
    assert not desk.stage.canvas.grab().isNull()


def test_the_picture_wears_the_overlays_own_opacity(area):
    card = Card("cat.png", "#ff0000", QRect(area.x(), area.y(), 100, 100))
    card.opacity = .5
    pixel = picture_of(card, QSize(40, 40)).pixelColor(20, 20)
    assert pixel.alpha() == pytest.approx(128, abs=2)
    card.draw_content = lambda _painter: 1 / 0
    assert picture_of(card, QSize(40, 40)) is None
    assert picture_of(card, QSize()) is None


# ----- the list under it ------------------------------------------------------------------

def test_the_list_follows_what_lies_over_what(desk, area):
    first = desk.put("first.png", "#208020", QRect(area.x(), area.y(), 80, 80))
    desk.put("second.png", "#202080", QRect(area.x(), area.y(), 80, 80))

    def names():
        return [row.detail.full_text() for row in desk.stage.overlays.rows]

    assert names() == ["second.png", "first.png"]
    desk.stage.select(desk.layer(first))
    desk.stage.bring_to_front()
    assert names() == ["first.png", "second.png"]
    first.overlay_show_on_bottom = True
    desk.stage.refresh()
    assert names() == ["second.png", "first.png"]


def test_what_is_closed_is_no_longer_selected(desk, area):
    card = desk.put("cat.png", "#d02020", QRect(area.x(), area.y(), 80, 80))
    desk.stage.select_widget(card)
    assert desk.stage.selected.widget is card
    desk.widgets.remove(card)
    card.close()
    desk.stage.refresh()
    assert desk.stage.selected is None
    assert desk.stage.canvas.selected is None


def test_a_low_stage_keeps_its_height_for_the_miniature(desk):
    assert desk.stage.list_area.isVisible()
    desk.stage.resize(700, 420)
    _settle()
    assert not desk.stage.list_area.isVisible()
    assert not desk.stage.list_title.isVisible()
    desk.stage.resize(700, 760)
    _settle()
    assert desk.stage.list_area.isVisible()


# ----- a layer ----------------------------------------------------------------------------

def test_what_is_only_heard_and_what_is_gone_have_no_place():
    sound, shown = QWidget(), QWidget()
    sound.windowless = True
    assert [layer.widget for layer in layers_of(entries_of([sound, shown], PICTURES))] == [shown]


def test_a_layer_goes_to_nine_places_and_one_that_fills_the_screen_shrinks_first(area):
    card = Card("cat.png", "#d02020", QRect(area.x() + 9, area.y() + 9, 200, 100))
    layer = Layer(entries_of([card], PICTURES)[0], card)
    layer.align(1, 1)
    assert card.geometry().bottomRight() == area.bottomRight() - QPoint(EDGE, EDGE)
    layer.align(-1, 0)
    assert card.x() == area.x() + EDGE
    assert abs(card.geometry().center().y() - area.center().y()) <= 1
    assert card.settled == 2
    card.setGeometry(QGuiApplication.primaryScreen().geometry())
    layer.align(0, 0)
    assert card.width() < area.width() / 2
    assert not layer.fills_screen
    layer.restore_size()
    assert card.size() == QSize(120, 60)


def test_a_new_overlay_opens_around_the_point_and_stays_on_the_screen(area):
    card = Card("cat.png", "#d02020", QRect(0, 0, 10, 10))
    place_at(card, area.center())
    assert (card.geometry().center() - area.center()).manhattanLength() <= 2
    assert card.isVisible()
    place_at(card, area.bottomRight())
    assert area.contains(card.geometry())
    card.close()
    assert inside(QRect(-50, -50, 4000, 20), QRect(0, 0, 800, 600)).topLeft() == QPoint(0, 0)


def test_a_feature_that_covers_the_screen_can_be_neither_moved_nor_restacked():
    veil = Card("veil.png", "#101010", QRect(0, 0, 800, 800))
    [entry] = entries_of([veil], OverlayKind("tab_screen_care_text", "Filter", "screen_care", "", lambda: None))
    layer = Layer(entry, veil)
    assert not layer.movable
    assert not layer.resizable
    assert not layer.restackable


# ----- the inspector ----------------------------------------------------------------------

@pytest.fixture
def inspected(desk, area):
    card = desk.put("cat.png", "#d02020", QRect(area.x() + 100, area.y() + 100, 200, 100))
    inspector = LayerInspector()
    inspector.show_layer(desk.layer(card))
    inspector.show()
    _settle()
    yield inspector, card
    inspector.close()


def test_the_inspector_acts_on_the_overlay_itself(inspected, area):
    inspector, card = inspected
    changed = []
    inspector.changed.connect(lambda: changed.append(True))
    assert inspector.name.full_text() == "cat.png"
    assert inspector.opacity.value() == 100
    inspector.opacity.setValue(40)
    assert card.opacity == pytest.approx(.4)
    inspector.places[(-1, -1)].click()
    assert card.pos() == area.topLeft() + QPoint(EDGE, EDGE)
    inspector.size_button.click()
    assert card.size() == QSize(120, 60)
    inspector.mouse.click()
    assert card.overlay_locked is False
    assert inspector.mouse.isChecked()
    inspector.behind.click()
    assert card.overlay_show_on_bottom
    assert inspector.behind.isChecked()
    inspector.show_button.click()
    assert not card.isVisible()
    inspector.show_button.click()
    assert card.isVisible()
    assert len(changed) == 6


def test_the_inspector_offers_only_what_the_overlay_has(inspected):
    inspector, card = inspected
    assert not inspector.volume.isVisible()
    assert not inspector.speed.isVisible()
    pages, fronts = [], []
    inspector.page_requested.connect(pages.append)
    inspector.front_requested.connect(lambda: fronts.append(True))
    inspector.page_button.click()
    inspector.front_button.click()
    assert pages == ["tab_image_text"]
    assert fronts == [True]
    card.overlay_draggable = False
    inspector.refresh()
    assert not any(button.isEnabled() for button in inspector.places.values())
    assert not inspector.fill_button.isEnabled()


def test_following_the_overlay_changes_nothing_on_it(inspected):
    inspector, card = inspected
    card.set_ui_variable(.55)
    card.overlay_locked = False
    inspector.refresh()
    assert inspector.opacity.value() == 55
    assert card.opacity == pytest.approx(.55)
    assert inspector.mouse.isChecked()
    assert card.overlay_locked is False


# ----- where pages stand ------------------------------------------------------------------

class Page(QWidget):
    docked = None

    def set_docked(self, docked: bool) -> None:
        self.docked = docked


@pytest.fixture
def space():
    pages = QStackedWidget()
    made = Workspace(pages, QWidget())
    made.beside, made.desk, made.full = Page(), Page(), Page()
    for page, way in ((made.beside, BESIDE), (made.desk, STAGE), (made.full, FULL)):
        pages.addWidget(page)
        made.set_way(page, way)
    made.resize(1200, 700)
    made.show()
    _settle()
    yield made
    made.close()


def test_a_page_stands_beside_the_stage_and_the_inspector_on_its_other_side(space):
    space.pages.setCurrentWidget(space.beside)
    _settle()
    assert PAGE_LEAST <= space.pages.width() <= PAGE_MOST
    assert space.pages.x() == 0 < space.stage.x()
    assert space.beside.docked is True
    assert space.stage.isVisible()
    space.pages.setCurrentWidget(space.desk)
    _settle()
    assert space.pages.width() == INSPECTOR_WIDTH
    assert space.stage.x() == 0 < space.pages.x()
    space.pages.setCurrentWidget(space.full)
    _settle()
    assert space.pages.width() == space.width()
    assert not space.stage.isVisible()
    assert space.full.docked is False


def test_a_narrow_window_gives_a_page_everything_and_the_inspector_a_place_below(space):
    space.pages.setCurrentWidget(space.beside)
    space.resize(PAGE_LEAST + STAGE_LEAST - 1, 700)
    _settle()
    assert not space.stage.isVisible()
    assert space.pages.width() == space.width()
    assert space.beside.docked is False
    space.pages.setCurrentWidget(space.desk)
    space.resize(INSPECTOR_WIDTH + STAGE_LEAST - 1, 700)
    _settle()
    assert space.stage.isVisible()
    assert space.pages.y() > space.stage.y()
    assert space.desk.docked is True


# ----- in the window ----------------------------------------------------------------------

@pytest.fixture
def window(make_main_window):
    made = make_main_window({"language": "English", "theme": "dark"})
    made.resize(1360, 860)
    made.show()
    made.sidebar.select_page_id("tab_start_text")
    _settle()
    yield made
    made.control_center_ui.clear_all()
    _settle()


def _picture_file(folder: Path) -> str:
    image = QImage(120, 60, QImage.Format.Format_RGB32)
    image.fill(QColor("#20a040"))
    path = folder / "leaf.png"
    assert image.save(str(path))
    return str(path)


def test_a_dropped_file_opens_there_selected_with_its_settings_beside_it(window, tmp_path, area):
    point = area.center() + QPoint(60, 40)
    window._drop_on_stage(_picture_file(tmp_path), point)
    _settle()
    [overlay] = window.image_setting_ui.image_widget_list
    assert (overlay.geometry().center() - point).manhattanLength() <= 2
    assert overlay.size() == QSize(120, 60)
    assert window.stage.selected.widget is overlay
    page = window.start_page
    assert page.inspector.isVisible()
    assert page.inspector.layer.widget is overlay
    assert not page.banner.isVisible()
    page.inspector.done_button.click()
    _settle()
    assert window.stage.selected is None
    assert page.banner.isVisible()
    assert not page.inspector.isVisible()


def test_a_double_click_on_the_stage_beside_a_page_opens_the_inspector(window, tmp_path, area):
    window._drop_on_stage(_picture_file(tmp_path), area.center())
    window.sidebar.select_page_id("tab_text_text")
    _settle()
    canvas = window.stage.canvas
    [overlay] = window.image_setting_ui.image_widget_list
    QTest.mouseDClick(canvas, LEFT, pos=canvas.to_stage(overlay.geometry()).center().toPoint())
    _settle()
    assert window.page_stack.currentWidget() is window.start_page
    assert window.start_page.inspector.layer.widget is overlay
    window.start_page.inspector.close_button.click()
    _settle()
    assert window.stage.selected is None
    assert window.image_setting_ui.image_widget_list == []


@pytest.mark.parametrize("language", ["English", "Traditional_Chinese", "Simplified_Chinese", "Deutsch", "Russian",
                                      "France", "Italy"])
def test_no_page_beside_the_stage_is_wider_than_its_panel(make_main_window, language):
    window = make_main_window({"language": language, "theme": "light"})
    window.resize(1200, 800)
    window.show()
    for index in range(window.page_stack.count()):
        page = window.page_stack.widget(index)
        if window.workspace.way_of(page) == FULL:
            continue
        window.sidebar.select_page(index)
        _settle()
        assert page._scroll.horizontalScrollBar().maximum() == 0, (language, type(page).__name__)


def test_the_wallpaper_choice_is_kept_and_applied(make_main_window, monkeypatch, tmp_path):
    from frontengine.user_setting.user_setting_file import user_setting_dict
    picture = Path(_picture_file(tmp_path))
    monkeypatch.setattr(wallpaper_module, "desktop_wallpaper", lambda: picture)
    window = make_main_window({"language": "English", "theme": "dark"})
    window.show()
    window.sidebar.select_page_id("tab_start_text")
    _settle()
    assert not window.stage.canvas.wallpaper.isNull()
    assert window.wallpaper_backdrop_action.isChecked()
    window.wallpaper_backdrop_action.trigger()
    assert user_setting_dict["wallpaper_backdrop"] is False
    assert window.stage.canvas.wallpaper.isNull()
    again = make_main_window({"language": "English", "theme": "dark", "wallpaper_backdrop": False})
    again.show()
    _settle()
    assert again.stage.canvas.wallpaper.isNull()
    assert not again.wallpaper_backdrop_action.isChecked()


# ----- the wallpaper ----------------------------------------------------------------------

def test_the_wallpaper_is_read_small_and_again_only_when_it_changed(tmp_path):
    path = tmp_path / "wall.png"
    QImage(3000, 1500, QImage.Format.Format_RGB32).save(str(path))
    wallpaper = Wallpaper(lambda: path)
    assert wallpaper.refresh()
    assert wallpaper.image.size() == QSize(1280, 640)
    assert not wallpaper.refresh()
    os.utime(path, (1, 1))
    assert wallpaper.refresh()
    assert wallpaper.set_used(False)
    assert wallpaper.image.isNull()


@pytest.mark.parametrize("content", [b"", b"not a picture", None])
def test_an_unusable_wallpaper_leaves_a_plain_ground(tmp_path, content):
    path = tmp_path / "wall.jpg"
    if content is not None:
        path.write_bytes(content)
    wallpaper = Wallpaper(lambda: path)
    wallpaper.refresh()
    assert wallpaper.image.isNull()


def test_a_huge_wallpaper_file_is_not_read(tmp_path, monkeypatch):
    path = tmp_path / "wall.png"
    QImage(8, 8, QImage.Format.Format_RGB32).save(str(path))
    monkeypatch.setattr(wallpaper_module, "MAX_FILE_BYTES", 10)
    wallpaper = Wallpaper(lambda: path)
    wallpaper.refresh()
    assert wallpaper.image.isNull()


def test_a_wallpaper_on_the_network_is_never_touched(monkeypatch, tmp_path):
    monkeypatch.setenv("APPDATA", str(tmp_path))
    remote = Path(r"\\server\share\wall.jpg")
    assert wallpaper_module.is_remote(remote)
    assert not wallpaper_module.is_remote(tmp_path / "wall.png")
    copy = wallpaper_module.local_wallpaper(remote)
    assert copy.name == "TranscodedWallpaper"
    assert tmp_path in copy.parents
    assert wallpaper_module.local_wallpaper(tmp_path / "wall.png") == tmp_path / "wall.png"
    monkeypatch.delenv("APPDATA")
    assert wallpaper_module.local_wallpaper(remote) is None
    assert wallpaper_module.local_wallpaper(None) is None
