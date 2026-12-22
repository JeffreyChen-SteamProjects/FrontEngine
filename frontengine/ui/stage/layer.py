"""One overlay as the stage sees it: where it is, and what can be done to it there.

All geometry is Qt's own (logical) coordinates. The stage never hands a number to the
system itself, so a desktop of screens with different scaling needs no conversion here.
"""
from __future__ import annotations

from typing import Iterable, Optional

from PySide6.QtCore import QPoint, QRect, QSize, Qt
from PySide6.QtGui import QGuiApplication, QImage, QScreen
from PySide6.QtWidgets import QWidget
from shiboken6 import isValid

from frontengine.show.window_helpers import set_overlay_behind, set_overlay_locked
from frontengine.ui.page.control_center.overlay_entries import OverlayEntry

SMALLEST = 48                   # an overlay cannot be made smaller than this from the stage
SHARE_WHEN_PLACED = 0.42        # of the screen: how large something dropped on the stage opens
EDGE = 24                       # between an aligned overlay and the edge of the screen
FILM = QSize(16, 9)             # the shape of a video that has not told its own yet
ALONG = {-1: 0.0, 0: 0.5, 1: 1.0}


class Layer:
    """An overlay window with the entry it is listed under."""

    def __init__(self, entry: OverlayEntry, widget: QWidget) -> None:
        self.entry, self.widget = entry, widget

    def __eq__(self, other) -> bool:
        return isinstance(other, Layer) and other.widget is self.widget

    def __hash__(self) -> int:
        return id(self.widget)

    @property
    def alive(self) -> bool:
        return isValid(self.widget)

    @property
    def rect(self) -> QRect:
        return self.widget.geometry()

    @property
    def fills_screen(self) -> bool:
        """A screen, or several of them."""
        reach = self.rect.adjusted(-EDGE // 4, -EDGE // 4, EDGE // 4, EDGE // 4)
        return self.widget.isFullScreen() or any(
            reach.contains(screen.geometry()) for screen in QGuiApplication.screens())

    # ----- what can be done with it --------------------------------------------------------

    @property
    def movable(self) -> bool:
        """A feature that covers the screen as a whole has no place to change, and a pet walks by itself."""
        return self.entry.kind.stop is None and bool(getattr(self.widget, "overlay_draggable", False))

    @property
    def resizable(self) -> bool:
        return self.movable and bool(getattr(
            self.widget, "overlay_resizable", getattr(self.widget, "overlay_remembers_geometry", False)))

    @property
    def restackable(self) -> bool:
        """Whether it can go behind other windows and be made to take the mouse."""
        return self.entry.kind.stop is None and hasattr(self.widget, "overlay_locked") \
            and bool(getattr(self.widget, "overlay_lockable", True))

    @property
    def behind(self) -> bool:
        return bool(getattr(self.widget, "overlay_show_on_bottom", False))

    def set_behind(self, behind: bool) -> None:
        set_overlay_behind(self.widget, behind)

    @property
    def takes_mouse(self) -> bool:
        return not getattr(self.widget, "overlay_locked", True)

    def set_takes_mouse(self, takes: bool) -> None:
        set_overlay_locked(self.widget, not takes)

    # ----- its place -----------------------------------------------------------------------

    def put(self, rect: QRect) -> None:
        """Move and size it; something that filled the screen becomes a window of this size."""
        widget = self.widget
        if widget.windowState() & (Qt.WindowState.WindowFullScreen | Qt.WindowState.WindowMaximized):
            widget.setWindowState(Qt.WindowState.WindowNoState)
        widget.setGeometry(rect)

    def settle(self) -> None:
        """After a move is over: later overlays of this kind open where this one was left."""
        remember = getattr(self.widget, "remember_geometry", None)
        if callable(remember):
            remember()

    @property
    def screen(self) -> QScreen:
        return QGuiApplication.screenAt(self.rect.center()) or self.widget.screen() or QGuiApplication.primaryScreen()

    def fill_screen(self) -> None:
        area = self.screen.geometry()
        if self.widget.isVisible():
            self.widget.move(area.topLeft())
            self.widget.showFullScreen()
        else:
            self.put(area)

    def align(self, across: int, down: int) -> None:
        """To one of nine places on its screen, -1 to 1 each way. One that fills the screen shrinks first:
        there is no corner to go to otherwise."""
        area = self.screen.availableGeometry().adjusted(EDGE, EDGE, -EDGE, -EDGE)
        size = self.rect.size()
        if size.width() > area.width() or size.height() > area.height():
            size = opening_size(self.widget, area.size())
        self.put(QRect(QPoint(area.left() + round((area.width() - size.width()) * ALONG[across]),
                              area.top() + round((area.height() - size.height()) * ALONG[down])), size))
        self.settle()

    def restore_size(self) -> None:
        """The size of what it shows, around where it is now, and no larger than its screen."""
        natural = natural_size(self.widget)
        if natural is None:
            return
        area = self.screen.availableGeometry()
        size = natural.scaled(area.size(), Qt.AspectRatioMode.KeepAspectRatio) \
            if natural.width() > area.width() or natural.height() > area.height() else natural
        rect = QRect(QPoint(), size)
        rect.moveCenter(self.rect.center())
        self.put(inside(rect, area))
        self.settle()


def natural_size(widget: QWidget) -> Optional[QSize]:
    """The size of the picture, animation or video it shows; None when it has none of its own."""
    size = None
    if isinstance(getattr(widget, "image", None), QImage):
        size = widget.image.size()
    elif hasattr(widget, "movie"):
        size = widget.movie.frameRect().size()
    elif hasattr(widget, "media_player") and hasattr(widget, "videoSink"):
        size = widget.videoSink().videoSize()
    return size if size is not None and not size.isEmpty() else None


def opening_size(widget: QWidget, room: QSize) -> QSize:
    """A size for something put on the stage: its own if that is modest, else a good part of the screen."""
    natural = natural_size(widget)
    if natural is None:
        natural = FILM * 1000 if getattr(widget, "overlay_resizable", False) else widget.size()
    limit = QSize(round(room.width() * SHARE_WHEN_PLACED), round(room.height() * SHARE_WHEN_PLACED))
    if natural.width() <= limit.width() and natural.height() <= limit.height():
        return natural
    return natural.scaled(limit, Qt.AspectRatioMode.KeepAspectRatio)


def inside(rect: QRect, area: QRect) -> QRect:
    """``rect`` pushed back into ``area``; its own top left corner wins when it is larger."""
    result = QRect(rect)
    result.moveLeft(max(area.left(), min(result.left(), area.right() + 1 - result.width())))
    result.moveTop(max(area.top(), min(result.top(), area.bottom() + 1 - result.height())))
    return result


def place_at(widget: QWidget, point: QPoint, screen: Optional[QScreen] = None) -> None:
    """Show an overlay that was just made with its middle on ``point``."""
    screen = screen or QGuiApplication.screenAt(point) or QGuiApplication.primaryScreen()
    area = screen.availableGeometry()
    rect = QRect(QPoint(), opening_size(widget, area.size()))
    rect.moveCenter(point)
    if hasattr(widget, "keep_place"):
        widget.keep_place()
    widget.setScreen(screen)
    widget.setGeometry(inside(rect, area))
    widget.show()
    if natural_size(widget) is None and hasattr(widget, "videoSink"):
        _shape_when_known(widget, widget.geometry())


def _shape_when_known(widget: QWidget, given: QRect) -> None:
    """A video tells its shape once it has loaded; until someone moves it, it then takes that shape."""
    sink = widget.videoSink()

    def shape() -> None:
        if not isValid(widget) or natural_size(widget) is None:
            return
        sink.videoSizeChanged.disconnect(shape)
        if widget.geometry() == given:
            area = widget.screen().availableGeometry()
            rect = QRect(QPoint(), opening_size(widget, area.size()))
            rect.moveCenter(given.center())
            widget.setGeometry(inside(rect, area))

    sink.videoSizeChanged.connect(shape)


class Stack:
    """Which overlay lies over which.

    Qt cannot be asked, so this keeps the order they appeared in and what was raised since; the ones
    kept behind other windows come under the rest."""

    def __init__(self) -> None:
        self._order: list[int] = []

    def sort(self, layers: Iterable[Layer]) -> list[Layer]:
        """Bottom first."""
        layers = list(layers)
        present = {id(layer.widget) for layer in layers}
        self._order = [key for key in self._order if key in present]
        self._order += [id(layer.widget) for layer in layers if id(layer.widget) not in self._order]
        return sorted(layers, key=lambda layer: (not layer.behind, self._order.index(id(layer.widget))))

    def raise_layer(self, layer: Layer) -> None:
        layer.widget.raise_()
        key = id(layer.widget)
        self._order = [other for other in self._order if other != key] + [key]


def layers_of(entries: Iterable[OverlayEntry]) -> list[Layer]:
    """Every overlay window behind these entries; what is only heard has no place on a screen."""
    return [Layer(entry, widget) for entry in entries for widget in entry.widgets
            if isValid(widget) and not getattr(widget, "windowless", False)]
