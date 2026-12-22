"""
The window frame's own pieces: the two ends of the header row - brand and fold button,
command search and overlay status - and the panel that holds the sidebar.

They paint their icons from the design tokens of the current theme and redraw
them when the palette changes, like the sidebar does. The panel folds to a rail
of icons - by its button, Ctrl+B, or by itself while the window is narrow.
"""
from __future__ import annotations

from PySide6.QtCore import QEvent, QRectF, QSize, QTimer, Qt, Signal
from PySide6.QtGui import QColor, QIcon, QImage, QPainter, QPixmap
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

from frontengine.ui.nav.sidebar import RAIL_WIDTH, SIDEBAR_WIDTH, NavigationSidebar
from frontengine.ui.style.nav_icons import icon, pixmap
from frontengine.ui.style.panels import colors_of, tone_of as _tone
from frontengine.ui.style.tokens import palette_for
from frontengine.utils.multi_language.retranslate import retranslator, translate

SHORTCUT_HINT = "Ctrl+K"
FOLD_SHORTCUT = "Ctrl+B"
NARROW_WINDOW = 860         # below this window width the panel folds by itself
NARROW_STATUS = 720         # and below this one the overlay status shows icons instead of words
NARROW_SEARCH = 1180        # and below this one the command search is a button without its words
EDGE = 8                    # between the panel's edge and what is on it
HEADER_HEIGHT = 48
PANEL_WIDTH = SIDEBAR_WIDTH + 2 * EDGE
RAIL_PANEL_WIDTH = RAIL_WIDTH + 2 * EDGE


def brand_pixmap(tone: str, size: int = 26, ratio: float = 2.0) -> QPixmap:
    """An orange tile with an ink paw: the colour of the pets, as a small app mark."""
    colors = palette_for(tone)
    side = round(size * ratio)
    image = QImage(side, side, QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(colors["kind_pet"]))
    painter.drawRoundedRect(QRectF(0, 0, side, side), side * 0.18, side * 0.18)
    paw = pixmap("pet", colors["on_kind"], size, ratio).toImage()
    inset = side * 0.16
    painter.drawImage(QRectF(inset, inset, side - 2 * inset, side - 2 * inset), paw)
    painter.end()
    result = QPixmap.fromImage(image)
    result.setDevicePixelRatio(ratio)
    return result


class BrandMark(QWidget):
    """App mark and name."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("brandMark")
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(9)
        self.mark = QLabel()
        self.mark.setFixedSize(26, 26)
        self.name = QLabel("FrontEngine")
        self.name.setObjectName("appBrand")
        layout.addWidget(self.mark)
        layout.addWidget(self.name, 1)
        self._refresh()

    def _refresh(self) -> None:
        self.mark.setPixmap(brand_pixmap(_tone(self), 26))

    def set_compact(self, compact: bool) -> None:
        self.name.setVisible(not compact)

    def changeEvent(self, event: QEvent) -> None:
        super().changeEvent(event)
        if event.type() == QEvent.Type.PaletteChange:
            self._refresh()


class CommandSearchButton(QPushButton):
    """A search field look-alike that opens the command palette: icon, caption and shortcut hint."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("commandSearch")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 10, 0)
        layout.setSpacing(8)
        self.glass = QLabel()
        self.caption = QLabel()
        self.caption.setObjectName("commandSearchCaption")
        self.hint = QLabel(SHORTCUT_HINT)
        self.hint.setObjectName("shortcutHint")
        for label in (self.glass, self.caption, self.hint):
            label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.hint.setFixedHeight(20)
        layout.addWidget(self.glass)
        layout.addWidget(self.caption, 1)
        layout.addWidget(self.hint, 0, Qt.AlignmentFlag.AlignVCenter)
        self.set_compact(False)
        self._refresh()

    def _refresh(self) -> None:
        self.glass.setPixmap(pixmap("search", palette_for(_tone(self))["muted"], 16))

    def set_compact(self, compact: bool) -> None:
        for label in (self.caption, self.hint):
            label.setVisible(not compact)
        self.setFixedWidth(34 if compact else 260)
        self.layout().setContentsMargins(8 if compact else 10, 0, 8, 0)

    def changeEvent(self, event: QEvent) -> None:
        super().changeEvent(event)
        if event.type() == QEvent.Type.PaletteChange:
            self._refresh()


class FoldButton(QPushButton):
    """Folds and opens the navigation panel: an icon beside the brand, its name in the tool tip."""

    SIDE = 30

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("foldButton")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedSize(self.SIDE, self.SIDE)
        self._text = ("nav_fold", "Fold the sidebar")
        retranslator.bind_call(self._retranslate)
        self.set_compact(False)

    def set_compact(self, compact: bool) -> None:
        self._text = ("nav_unfold", "Open the sidebar") if compact else ("nav_fold", "Fold the sidebar")
        self._retranslate()
        self._refresh()

    def _retranslate(self) -> None:
        text = translate(*self._text)
        self.setAccessibleName(text)
        self.setToolTip(f"{text} ({FOLD_SHORTCUT})")

    def _refresh(self) -> None:
        self.setIcon(icon("panel", palette_for(_tone(self))["muted"]))
        self.setIconSize(QSize(18, 18))

    def changeEvent(self, event: QEvent) -> None:
        super().changeEvent(event)
        if event.type() == QEvent.Type.PaletteChange:
            self._refresh()


class NavigationPanel(QWidget):
    """The pages, on a panel along the window's left side. ``fold_button`` sits in the header row."""

    compact_changed = Signal(bool)      # the user's own choice, for persistence

    def __init__(self, sidebar: NavigationSidebar, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("navigationPanel")
        self.sidebar = sidebar
        self.fold_button = FoldButton()
        self.fold_button.clicked.connect(self.toggle)
        self._chosen = False            # folded by the user
        self._narrow = False            # the window leaves no room
        self._opened_narrow = False     # opened by hand although it is narrow
        layout = QVBoxLayout(self)
        layout.setContentsMargins(EDGE, EDGE, EDGE, EDGE)
        layout.addWidget(sidebar, 1)
        self._apply()

    def paintEvent(self, event) -> None:
        QPainter(self).fillRect(self.rect(), QColor(colors_of(self)["panel"]))

    def changeEvent(self, event: QEvent) -> None:
        super().changeEvent(event)
        if event.type() == QEvent.Type.PaletteChange:
            self.update()

    @property
    def compact(self) -> bool:
        return self.sidebar.compact

    def sizeHint(self) -> QSize:
        return QSize(RAIL_PANEL_WIDTH if self.compact else PANEL_WIDTH, super().sizeHint().height())

    def set_chosen(self, compact: bool) -> None:
        """The stored choice, applied without reporting it back."""
        self._chosen = bool(compact)
        self._apply()

    def set_window_width(self, width: int) -> None:
        """Fold while the window is narrow and open again when it widens."""
        narrow = width < NARROW_WINDOW
        if narrow != self._narrow:
            self._narrow, self._opened_narrow = narrow, False
            self._apply()

    def toggle(self) -> None:
        if self._narrow:
            self._opened_narrow = self.compact
        else:
            self._chosen = not self.compact
            self.compact_changed.emit(self._chosen)
        self._apply()

    def _apply(self) -> None:
        compact = not self._opened_narrow if self._narrow else self._chosen
        self.sidebar.set_compact(compact)
        # At least a rail, whatever is showing: the open panel must not hold the window wide, or it
        # could never be made narrow enough to fold the panel.
        self.setMinimumWidth(RAIL_PANEL_WIDTH)
        self.setMaximumWidth(RAIL_PANEL_WIDTH if compact else PANEL_WIDTH)
        self.updateGeometry()
        self.fold_button.set_compact(compact)


class HeaderStart(QWidget):
    """The left end of the header row: the fold button and the app's name."""

    def __init__(self, fold_button: FoldButton, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("headerEnd")
        self.brand = BrandMark()
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 12, 0)
        layout.setSpacing(8)
        layout.addWidget(fold_button)
        layout.addWidget(self.brand)
        self.setMinimumHeight(HEADER_HEIGHT)


class HeaderEnd(QWidget):
    """Its right end: command search, and what is on screen with the two things to do about it."""

    def __init__(self, search: CommandSearchButton, status: "OverlayStatusBar", parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("headerEnd")
        self.search = search
        layout = QHBoxLayout(self)
        layout.setContentsMargins(8, 0, 12, 0)
        layout.setSpacing(12)
        layout.addWidget(search)
        layout.addWidget(status)
        self.setMinimumHeight(HEADER_HEIGHT)


class OverlayStatusBar(QWidget):
    """What is on screen right now, and the two things to do about it, on every page.

    It sits at the end of the header row, so it takes no height from the page."""

    toggle_requested = Signal(bool)          # True: hide every overlay; False: show them again
    close_requested = Signal()
    relabelled = Signal()                    # its width changed: whoever placed it lays it out again

    POLL_MS = 1000
    HEIGHT = 29                              # a menu title's height, so the words share its line

    def __init__(self, overlays, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("overlayStatus")
        self._overlays = overlays            # returns the live overlays, asked again every time
        self.visible_count, self.hidden_count, self.heard_count = 0, 0, 0
        self._compact = False
        self.lamp, self.text = QLabel(), QLabel()
        self.text.setObjectName("statusText")
        self.toggle_button, self.close_button = QPushButton(), QPushButton()
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self.setMinimumHeight(self.HEIGHT)
        layout.setSpacing(6)
        layout.addWidget(self.lamp)
        layout.addWidget(self.text, 1)
        for button in (self.toggle_button, self.close_button):
            button.setObjectName("statusAction")
            button.setCursor(Qt.CursorShape.PointingHandCursor)
            layout.addWidget(button)
        self.toggle_button.clicked.connect(lambda: self.toggle_requested.emit(self.visible_count > 0))
        self.close_button.clicked.connect(self.close_requested.emit)
        self._timer = QTimer(self)
        self._timer.setInterval(self.POLL_MS)
        self._timer.timeout.connect(self.refresh)
        retranslator.bind_call(self._retranslate)
        self._retranslate()

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self.refresh()
        self._timer.start()

    def hideEvent(self, event) -> None:
        self._timer.stop()
        super().hideEvent(event)

    def changeEvent(self, event: QEvent) -> None:
        super().changeEvent(event)
        if event.type() == QEvent.Type.PaletteChange:
            self._retranslate()

    def set_compact(self, compact: bool) -> None:
        """Icons and a count instead of words, where the menus need the room."""
        if compact == self._compact:
            return
        self._compact = compact
        for button in (self.toggle_button, self.close_button):
            button.setProperty("iconOnly", compact)
            button.style().unpolish(button)
            button.style().polish(button)
        self._retranslate()

    def refresh(self) -> None:
        """Count the overlays again and relabel only when something changed."""
        visible = hidden = heard = 0
        seen = set()
        for overlay in self._overlays():
            if id(overlay) in seen:
                continue
            seen.add(id(overlay))
            try:
                if getattr(overlay, "windowless", False) or getattr(overlay, "held_back", False):
                    heard += 1          # a sound, or a dashboard page not up now: to close, not to show or hide
                elif overlay.isVisible():
                    visible += 1
                else:
                    hidden += 1
            except (RuntimeError, AttributeError):       # closed, or not a widget
                continue
        if (visible, hidden, heard) != (self.visible_count, self.hidden_count, self.heard_count):
            self.visible_count, self.hidden_count, self.heard_count = visible, hidden, heard
            self._retranslate()

    def _summary(self) -> str:
        if self.visible_count:
            return translate("overlay_status_visible", "Overlays on screen: {count}").format(count=self.visible_count)
        if self.hidden_count:
            return translate("overlay_status_hidden", "Overlays hidden: {count}").format(count=self.hidden_count)
        return translate("overlay_status_none", "Nothing on screen")

    def _retranslate(self) -> None:
        colors = palette_for(_tone(self))
        self.lamp.setPixmap(_lamp(colors["kind_web"] if self.visible_count else colors["border_strong"]))
        summary, count = self._summary(), self.visible_count or self.hidden_count
        number = str(count) if count else ""
        self.text.setText(number if self._compact else summary)
        self.setToolTip(summary if self._compact else "")
        self.setAccessibleName(summary)
        hides = bool(self.visible_count or not self.hidden_count)
        toggle = ("control_center_hide_all", "Hide all") if hides else ("control_center_show_all", "Show all")
        self._label(self.toggle_button, *toggle, "hide" if hides else "eye")
        self._label(self.close_button, "control_center_close_all", "Close all", "close")
        self.toggle_button.setEnabled(bool(self.visible_count or self.hidden_count))
        self.close_button.setEnabled(bool(self.visible_count or self.hidden_count or self.heard_count))
        # With nothing to act on the buttons are only noise beside the menus.
        for button in (self.toggle_button, self.close_button):
            button.setVisible(button.isEnabled())
        self.updateGeometry()
        self.relabelled.emit()

    def _label(self, button: QPushButton, key: str, fallback: str, icon_name: str) -> None:
        text = translate(key, fallback)
        button.setText("" if self._compact else text)
        button.setIcon(icon(icon_name, palette_for(_tone(self))["text"]) if self._compact else QIcon())
        button.setAccessibleName(text)
        button.setToolTip(text if self._compact else "")


def _lamp(color: str, size: int = 8, ratio: float = 2.0) -> QPixmap:
    """A small round light in ``color``."""
    result = QPixmap(round(size * ratio), round(size * ratio))
    result.fill(Qt.GlobalColor.transparent)
    painter = QPainter(result)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(color))
    painter.drawEllipse(QRectF(0, 0, size * ratio, size * ratio))
    painter.end()
    result.setDevicePixelRatio(ratio)
    return result
