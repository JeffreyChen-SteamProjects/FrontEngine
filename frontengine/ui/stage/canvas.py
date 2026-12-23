"""The miniature of one screen, with its overlays to be picked, moved, sized and dropped on.

It shows the screen the way it is: the wallpaper, the strip the task bar takes, and every
overlay where it really is, drawn from what it shows (``picture.py``). One picture is
renewed at each tick, in turn, so the cost stays the same however many there are. While
overlays are hidden from screen capture their pictures are left out here too: this window
is still in the capture.
"""
from __future__ import annotations

from typing import Callable, Iterable, Optional

from PySide6.QtCore import QPoint, QPointF, QRect, QRectF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QGuiApplication, QImage, QPainter, QPainterPath, QPen, QPixmap, QScreen
from PySide6.QtWidgets import QSizePolicy, QWidget

from frontengine.ui.stage.layer import FILM, SHARE_WHEN_PLACED, SMALLEST, Layer
from frontengine.ui.stage.picture import picture_of
from frontengine.ui.style.panels import colors_of
from frontengine.ui.style.tokens import kind_of
from frontengine.utils.multi_language.retranslate import retranslator, translate
from frontengine.utils.power_mode.power_mode import scaled_interval
from frontengine.utils.screen_privacy import capture_affinity
from frontengine.user_setting.user_setting_file import user_setting_dict

TICK_MS = 250
BEZEL = 10                       # around the screen
HANDLE = 10                      # the side of a corner handle
REACH = 12                       # how far from a corner still takes it
STEP, FINE_STEP = 10, 1          # arrow keys, in screen pixels
CORNERS = {(-1, -1): Qt.CursorShape.SizeFDiagCursor, (1, 1): Qt.CursorShape.SizeFDiagCursor,
           (1, -1): Qt.CursorShape.SizeBDiagCursor, (-1, 1): Qt.CursorShape.SizeBDiagCursor}
_ARROWS = {Qt.Key.Key_Left: (-1, 0), Qt.Key.Key_Right: (1, 0), Qt.Key.Key_Up: (0, -1), Qt.Key.Key_Down: (0, 1)}


def _corner_point(rect: QRectF, corner: tuple[int, int]) -> QPointF:
    """Where a corner of ``rect`` is; -1 is left or top, 1 is right or bottom."""
    across, down = corner
    return QPointF(rect.left() if across < 0 else rect.right(), rect.top() if down < 0 else rect.bottom())


class StageCanvas(QWidget):
    """Draws ``layers`` (bottom first) on ``screen`` and reports what the user does to them."""

    picked = Signal(object)              # the layer clicked, or None beside them all
    opened = Signal(object)              # a double click: show me what can be set for it
    moved = Signal(object)               # a layer has a new place
    dropped = Signal(str, QPoint)        # a file, and where on the desktop it was let go

    def __init__(self, layers: Callable[[], Iterable[Layer]], parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setObjectName("stageCanvas")
        self._layers = layers
        self.layers: list[Layer] = []
        self.selected: Optional[Layer] = None
        self._screen_key: Optional[tuple] = None
        self.wallpaper = QImage()
        self._ground: tuple[Optional[tuple], QPixmap] = (None, QPixmap())
        self._pictures: dict[int, QImage] = {}
        self._turn = 0
        self._held: Optional[tuple] = None        # (corner or None, where it was pressed, the rect then)
        self._ghost: Optional[QPoint] = None      # where a dragged file would start, on the desktop
        self.suffixes: tuple[str, ...] = ()
        self.setMouseTracking(True)
        self.setAcceptDrops(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setMinimumSize(240, 160)
        self._timer = QTimer(self)
        self._timer.timeout.connect(self.tick)
        retranslator.bind_call(self._retranslate)

    def _retranslate(self) -> None:
        self.setAccessibleName(translate("stage_name", "The screen in miniature"))
        self.setAccessibleDescription(translate("stage_hint", "Drag to move it. Pull a corner to resize it."))
        self.update()

    # ----- following the desktop -----------------------------------------------------------

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self.refresh()
        self._timer.start(scaled_interval(TICK_MS, bool(user_setting_dict.get("low_power"))))

    def hideEvent(self, event) -> None:
        self._timer.stop()
        self._pictures.clear()
        super().hideEvent(event)

    def tick(self) -> None:
        """Follow where the overlays are, and renew the picture of one of them."""
        if self.window().isMinimized():
            return
        self.refresh()
        here = self.visible_layers()
        if here and not capture_affinity.hidden():
            self._turn = (self._turn + 1) % len(here)
            self._renew(here[self._turn])

    def refresh(self) -> None:
        """Ask again which overlays there are; one that appeared gets its picture at once."""
        self.layers = [layer for layer in self._layers() if layer.alive]
        if capture_affinity.hidden():
            self._pictures.clear()
        else:
            present = {id(layer.widget) for layer in self.layers}
            self._pictures = {key: picture for key, picture in self._pictures.items() if key in present}
            for layer in self.visible_layers():
                if id(layer.widget) not in self._pictures:
                    self._renew(layer)
        self.update()

    def _renew(self, layer: Layer) -> None:
        ratio = self.devicePixelRatioF()
        area = self.to_stage(layer.rect).size() * ratio
        picture = picture_of(layer.widget, QSize(max(1, round(area.width())), max(1, round(area.height()))))
        if picture is not None:
            self._pictures[id(layer.widget)] = picture

    def visible_layers(self) -> list[Layer]:
        """Those on the screen shown, bottom first."""
        area = self.screen_shown.geometry()
        return [layer for layer in self.layers
                if layer.alive and layer.widget.isVisible() and layer.rect.intersects(area)]

    @property
    def screen_shown(self) -> QScreen:
        """Looked up each time: closing any window that was asked for its ``screen()`` leaves PySide's
        object for that screen unusable, whoever else still holds it."""
        return next((screen for screen in QGuiApplication.screens() if _key_of(screen) == self._screen_key),
                    QGuiApplication.primaryScreen())

    def show_screen(self, screen: QScreen) -> None:
        if _key_of(screen) != self._screen_key:
            self._screen_key = _key_of(screen)
            self._pictures.clear()
            self.refresh()

    def set_wallpaper(self, image: QImage) -> None:
        self.wallpaper = image
        self._ground = (None, QPixmap())
        self.update()

    def select(self, layer: Optional[Layer]) -> None:
        self.selected = layer
        self.update()

    # ----- between the stage and the desktop -----------------------------------------------

    def height_for(self, width: int) -> int:
        """How high the miniature gets when it is this wide."""
        screen = self.screen_shown.geometry()
        return round((width - 2 * BEZEL) * screen.height() / max(1, screen.width())) + 2 * BEZEL

    def screen_area(self) -> QRectF:
        """Where the screen is drawn, in this widget."""
        room = QRectF(self.rect()).adjusted(BEZEL, BEZEL, -BEZEL, -BEZEL)
        size = QRectF(self.screen_shown.geometry()).size().scaled(room.size(), Qt.AspectRatioMode.KeepAspectRatio)
        return QRectF(room.center().x() - size.width() / 2, room.center().y() - size.height() / 2,
                      size.width(), size.height())

    @property
    def scale(self) -> float:
        return max(self.screen_area().width() / max(1, self.screen_shown.geometry().width()), 1e-4)

    def to_stage(self, rect: QRect) -> QRectF:
        area, origin, scale = self.screen_area(), self.screen_shown.geometry().topLeft(), self.scale
        return QRectF(area.x() + (rect.x() - origin.x()) * scale, area.y() + (rect.y() - origin.y()) * scale,
                      rect.width() * scale, rect.height() * scale)

    def to_desktop(self, point: QPointF) -> QPoint:
        area, origin, scale = self.screen_area(), self.screen_shown.geometry().topLeft(), self.scale
        return QPoint(origin.x() + round((point.x() - area.x()) / scale),
                      origin.y() + round((point.y() - area.y()) / scale))

    # ----- the mouse -----------------------------------------------------------------------

    def corner_at(self, point: QPointF) -> Optional[tuple[int, int]]:
        """The corner of the selected layer under the mouse."""
        if self.selected is None or not self.selected.alive or not self.selected.resizable:
            return None
        rect = self._shown_part(self.selected)
        for corner in CORNERS:
            spot = _corner_point(rect, corner)
            if abs(spot.x() - point.x()) <= REACH and abs(spot.y() - point.y()) <= REACH:
                return corner
        return None

    def _shown_part(self, layer: Layer) -> QRectF:
        """The layer on the stage, cut to the screen: the handles of a large one stay in reach."""
        return self.to_stage(layer.rect).intersected(self.screen_area())

    def layer_at(self, point: QPointF) -> Optional[Layer]:
        """The topmost layer there. One that covers everything is taken only where nothing else is."""
        found = [layer for layer in reversed(self.visible_layers()) if self.to_stage(layer.rect).contains(point)]
        return next((layer for layer in found if not layer.fills_screen), found[0] if found else None)

    def mousePressEvent(self, event) -> None:
        if event.button() != Qt.MouseButton.LeftButton:
            return super().mousePressEvent(event)
        corner = self.corner_at(event.position())
        if corner is None:
            layer = self.layer_at(event.position()) if self.screen_area().contains(event.position()) else None
            if layer != self.selected or layer is None:
                self.picked.emit(layer)
        if self.selected is not None and (corner is not None or self.selected.movable):
            self._held = (corner, event.position(), QRect(self.selected.rect))
        event.accept()

    def mouseDoubleClickEvent(self, event) -> None:
        self._held = None
        layer = self.layer_at(event.position()) if self.screen_area().contains(event.position()) else None
        if layer is not None and event.button() == Qt.MouseButton.LeftButton:
            self.picked.emit(layer)
            self.opened.emit(layer)

    def mouseMoveEvent(self, event) -> None:
        if self._held is None or not event.buttons() & Qt.MouseButton.LeftButton:
            self._show_cursor(event.position())
            return
        corner, start, before = self._held
        offset = (event.position() - start) / self.scale
        layer = self.selected
        if layer is None or not layer.alive:
            self._held = None
            return
        step = QPoint(round(offset.x()), round(offset.y()))
        if corner is None:
            if (event.position() - start).manhattanLength() < 3 and layer.rect == before:
                return                                   # a click with an unsteady hand is not a move
            layer.put(before.translated(step))
        else:
            free = bool(event.modifiers() & Qt.KeyboardModifier.ShiftModifier)
            layer.put(resized(before, corner, step, keep_shape=not free))
        self.moved.emit(layer)
        self.update()

    def mouseReleaseEvent(self, event) -> None:
        if self._held is not None and event.button() == Qt.MouseButton.LeftButton:
            _corner, _start, before = self._held
            self._held = None
            if self.selected is not None and self.selected.alive and self.selected.rect != before:
                self.selected.settle()
                self._renew(self.selected)
        self._show_cursor(event.position())
        super().mouseReleaseEvent(event)

    def _show_cursor(self, point: QPointF) -> None:
        corner = self.corner_at(point)
        if corner is not None:
            self.setCursor(CORNERS[corner])
            return
        layer = self.layer_at(point) if self.screen_area().contains(point) else None
        if layer is None:
            self.unsetCursor()
        else:
            self.setCursor(Qt.CursorShape.SizeAllCursor if layer.movable else Qt.CursorShape.PointingHandCursor)

    # ----- the keyboard --------------------------------------------------------------------

    def keyPressEvent(self, event) -> None:
        layer = self.selected if self.selected is not None and self.selected.alive else None
        if event.key() in _ARROWS and layer is not None and layer.movable:
            across, down = _ARROWS[event.key()]
            step = FINE_STEP if event.modifiers() & Qt.KeyboardModifier.ShiftModifier else STEP
            layer.put(layer.rect.translated(across * step, down * step))
            layer.settle()
            self.moved.emit(layer)
            self.update()
        elif event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Space) and self.visible_layers():
            here = list(reversed(self.visible_layers()))          # the next one down, then from the top again
            place = here.index(layer) + 1 if layer in here else 0
            self.picked.emit(here[place % len(here)])
        elif event.key() == Qt.Key.Key_Escape and layer is not None:
            self.picked.emit(None)
        else:
            super().keyPressEvent(event)

    # ----- files dropped on it -------------------------------------------------------------

    def _file_of(self, data) -> str:
        paths = [url.toLocalFile() for url in data.urls() if url.isLocalFile()] if data.hasUrls() else []
        return next((path for path in paths if path.lower().endswith(self.suffixes)), "") if self.suffixes else ""

    def dragEnterEvent(self, event) -> None:
        if self._file_of(event.mimeData()):
            event.acceptProposedAction()

    def dragMoveEvent(self, event) -> None:
        self._ghost = self.to_desktop(event.position()) if self.screen_area().contains(event.position()) else None
        self.update()
        event.acceptProposedAction()

    def dragLeaveEvent(self, event) -> None:
        self._ghost = None
        self.update()

    def dropEvent(self, event) -> None:
        self._ghost = None
        path = self._file_of(event.mimeData())
        self.update()
        if path:
            event.acceptProposedAction()
            area = self.screen_shown.availableGeometry()
            point = self.to_desktop(event.position())
            self.dropped.emit(path, QPoint(min(max(point.x(), area.left()), area.right()),
                                           min(max(point.y(), area.top()), area.bottom())))

    # ----- drawing -------------------------------------------------------------------------

    def paintEvent(self, event) -> None:
        painter, colors, area = QPainter(self), colors_of(self), self.screen_area()
        painter.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(colors["bezel"]))
        painter.drawRoundedRect(area.adjusted(-BEZEL + 1, -BEZEL + 1, BEZEL - 1, BEZEL - 1), 7, 7)
        painter.save()
        painter.setClipRect(area)
        self._paint_ground(painter, area, colors)
        here = self.visible_layers()
        for layer in here:
            self._paint_layer(painter, layer, colors)
        self._paint_task_bar(painter, colors)
        painter.restore()
        if self._ghost is not None:
            self._paint_ghost(painter, colors)
        elif not here:
            self._paint_text(painter, area, translate(
                "stage_empty", "Nothing is on this screen. Drop a file here, or pick something on the left."), colors)
        if self.selected is not None and self.selected in here:
            self._paint_selection(painter, self.selected, colors)
        if self.hasFocus():
            painter.setPen(QPen(QColor(colors["accent_line"]), 2))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawRoundedRect(area.adjusted(-BEZEL + 1, -BEZEL + 1, BEZEL - 1, BEZEL - 1), 7, 7)

    def _paint_ground(self, painter: QPainter, area: QRectF, colors) -> None:
        if self.wallpaper.isNull():
            painter.fillRect(area, QColor(colors["stage_ground"]))
            return
        ratio = self.devicePixelRatioF()
        size = QSize(round(area.width() * ratio), round(area.height() * ratio))
        key = (self.wallpaper.cacheKey(), size.width(), size.height())
        if self._ground[0] != key:
            whole = self.wallpaper.scaled(size, Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                                          Qt.TransformationMode.SmoothTransformation)
            left, top = (whole.width() - size.width()) // 2, (whole.height() - size.height()) // 2
            self._ground = (key, QPixmap.fromImage(whole.copy(left, top, size.width(), size.height())))
        painter.drawPixmap(area, self._ground[1], QRectF(self._ground[1].rect()))

    def _paint_task_bar(self, painter: QPainter, colors) -> None:
        """What the task bar (or a dock) takes off the screen."""
        whole, free = self.screen_shown.geometry(), self.screen_shown.availableGeometry()
        if whole == free:
            return
        path, inner = QPainterPath(), QPainterPath()
        path.addRect(self.to_stage(whole))
        inner.addRect(self.to_stage(free))
        painter.fillPath(path.subtracted(inner), QColor(colors["bezel"]))

    def _paint_layer(self, painter: QPainter, layer: Layer, colors) -> None:
        rect, picture = self.to_stage(layer.rect), self._pictures.get(id(layer.widget))
        if picture is not None:
            painter.drawImage(rect, picture)
            return
        tint = QColor(self._color_of(layer, colors))
        painter.setPen(QPen(tint, 1.5))
        tint.setAlpha(70)
        painter.setBrush(tint)
        painter.drawRect(rect.adjusted(1, 1, -1, -1))

    @staticmethod
    def _color_of(layer: Layer, colors) -> str:
        kind = kind_of(layer.entry.kind.icon)
        return colors[f"kind_{kind}"] if kind else colors["kind_scene"]

    def _paint_selection(self, painter: QPainter, layer: Layer, colors) -> None:
        rect = self._shown_part(layer)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(QColor(colors["bezel"]), 4))
        painter.drawRect(rect)
        painter.setPen(QPen(QColor(colors["stage_line"]), 2))
        painter.drawRect(rect)
        self._paint_tag(painter, rect, layer, colors)
        if not layer.resizable:
            return
        painter.setPen(QPen(QColor(colors["bezel"]), 1.5))
        painter.setBrush(QColor(colors["stage_line"]))
        for corner in CORNERS:
            spot = _corner_point(rect, corner)
            painter.drawRect(QRectF(spot.x() - HANDLE / 2, spot.y() - HANDLE / 2, HANDLE, HANDLE))

    def _paint_tag(self, painter: QPainter, rect: QRectF, layer: Layer, colors) -> None:
        """Its name, on a flag in the colour of its kind, above it or inside when there is no room."""
        font = QFont(self.font())
        font.setPixelSize(12)
        font.setWeight(QFont.Weight.DemiBold)
        painter.setFont(font)
        room = max(60, round(self.width() - rect.left() - 24))
        text = painter.fontMetrics().elidedText(layer.entry.title, Qt.TextElideMode.ElideMiddle, min(room, 260))
        width = painter.fontMetrics().horizontalAdvance(text) + 16
        top = rect.top() - 24 if rect.top() - 24 >= 0 else rect.top() + 4
        flag = QRectF(min(rect.left(), self.width() - width - 2.0), top, width, 20)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(self._color_of(layer, colors)))
        painter.drawRoundedRect(flag, 3, 3)
        painter.setPen(QColor(colors["on_kind"]))
        painter.drawText(flag, Qt.AlignmentFlag.AlignCenter, text)

    def _paint_ghost(self, painter: QPainter, colors) -> None:
        """Where a file held over the stage would start."""
        area = self.screen_shown.availableGeometry()
        size = (FILM * 1000).scaled(QSize(round(area.width() * SHARE_WHEN_PLACED), round(area.height() * SHARE_WHEN_PLACED)),
                                    Qt.AspectRatioMode.KeepAspectRatio)
        rect = QRect(QPoint(), size)
        rect.moveCenter(self._ghost)
        shown = self.to_stage(rect).intersected(self.screen_area())
        painter.setPen(QPen(QColor(colors["bezel"]), 4))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawRect(shown)
        painter.setPen(QPen(QColor(colors["stage_line"]), 2, Qt.PenStyle.DashLine))
        painter.drawRect(shown)
        self._paint_text(painter, shown, translate("stage_drop", "Let go and it starts here."), colors)

    def _paint_text(self, painter: QPainter, area: QRectF, text: str, colors) -> None:
        """Words on the stage, on a plate: there may be any picture under them."""
        font = QFont(self.font())
        font.setPixelSize(13)
        painter.setFont(font)
        flags = Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap
        room = area.adjusted(24, 8, -24, -8)
        words = painter.boundingRect(QRectF(room.left(), room.top(), min(room.width(), 380), room.height()), flags, text)
        words.moveCenter(area.center())
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(colors["bezel"]))
        painter.drawRoundedRect(words.adjusted(-14, -8, 14, 8), 5, 5)
        painter.setPen(QColor(colors["stage_line"]))
        painter.drawText(words, flags, text)


def _key_of(screen: QScreen) -> tuple:
    """Two monitors of one model have the same name; no two screens start at the same point."""
    return screen.name(), screen.geometry().topLeft().toTuple()


def resized(rect: QRect, corner: tuple[int, int], step: QPoint, *, keep_shape: bool) -> QRect:
    """``rect`` with one corner pulled by ``step`` and the opposite one held."""
    across, down = corner
    width = max(SMALLEST, rect.width() + across * step.x())
    height = max(SMALLEST, rect.height() + down * step.y())
    if keep_shape and rect.width() > 0 and rect.height() > 0:
        factor = max(width / rect.width(), height / rect.height())
        factor = max(factor, SMALLEST / min(rect.width(), rect.height()))
        width, height = round(rect.width() * factor), round(rect.height() * factor)
    left = rect.x() if across > 0 else rect.x() + rect.width() - width
    top = rect.y() if down > 0 else rect.y() + rect.height() - height
    return QRect(left, top, width, height)
