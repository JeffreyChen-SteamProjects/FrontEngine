"""The list of what is on screen right now, with the few things wanted for each."""
from __future__ import annotations

from typing import Callable

from PySide6.QtCore import QEvent, QRectF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QPainter, QPainterPath
from PySide6.QtWidgets import QHBoxLayout, QLabel, QSizePolicy, QSlider, QToolButton, QVBoxLayout, QWidget

from frontengine.ui.page.control_center.overlay_entries import OverlayEntry
from frontengine.ui.style.nav_icons import icon
from frontengine.ui.style.panels import colors_of, paint_panel, set_hand
from frontengine.ui.style.tokens import RADIUS_FIELD, kind_of
from frontengine.utils.multi_language.retranslate import retranslator, tr, translate

REFRESH_MS = 1000
OPACITY_FROM_WIDTH = 520        # a narrower row leaves the opacity to the page
BAR = 6                         # the kind's colour at the left end of a row
OPACITY_LOWEST = 5              # percent: at nothing at all it would look closed
ICON_SIZE = 18


class ElidedLabel(QLabel):
    """One line that ends in an ellipsis instead of holding its row wide."""

    def __init__(self) -> None:
        super().__init__()
        self._full = ""
        self.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
        self.setTextFormat(Qt.TextFormat.PlainText)      # file names and web text are not markup

    def set_full_text(self, text: str) -> None:
        if text != self._full:
            self._full = text
            self.setToolTip(text)
            self._elide()

    def full_text(self) -> str:
        return self._full

    def _elide(self) -> None:
        self.setText(self.fontMetrics().elidedText(self._full, Qt.TextElideMode.ElideMiddle, self.width()))

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._elide()


class OverlayRow(QWidget):
    """One overlay: what it is, its opacity, and mute, hide, settings and close."""

    changed = Signal()
    page_requested = Signal(str)
    selected = Signal(object)

    def __init__(self, entry: OverlayEntry, parent: QWidget | None = None, *, selectable: bool = False) -> None:
        super().__init__(parent)
        self.setObjectName("overlayRow")
        self.entry = entry
        self._state: tuple = ()
        self._selectable, self.is_selected = selectable, False
        if selectable:
            set_hand(self)
            self.setFocusPolicy(Qt.FocusPolicy.TabFocus)
        row = QHBoxLayout(self)
        row.setContentsMargins(BAR + 12, 7, 8, 7)
        row.setSpacing(10)
        self.picture = QLabel()
        self.picture.setFixedSize(ICON_SIZE, ICON_SIZE)
        row.addWidget(self.picture)
        texts = QVBoxLayout()
        texts.setSpacing(0)
        self.name = QLabel()
        self.name.setObjectName("rowTitle")
        self.detail = ElidedLabel()
        self.detail.setObjectName("rowDetail")
        texts.addWidget(self.name)
        texts.addWidget(self.detail)
        row.addLayout(texts, 1)
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setRange(OPACITY_LOWEST, 100)
        self.slider.setFixedWidth(120)
        self.slider.valueChanged.connect(self._fade)
        self.value = QLabel()
        self.value.setObjectName("rowDetail")
        self.value.setFixedWidth(38)
        self.value.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        row.addWidget(self.slider)
        row.addWidget(self.value)
        self.mute_button = self._button(row, self._mute)
        self.visible_button = self._button(row, self._show_or_hide)
        self.page_button = self._button(row, lambda: self.page_requested.emit(self.entry.kind.page))
        self.close_button = self._button(row, self._close)
        self.refresh()

    def _button(self, row: QHBoxLayout, callback) -> QToolButton:
        button = QToolButton()
        button.setObjectName("rowAction")
        button.setIconSize(QSize(ICON_SIZE, ICON_SIZE))
        button.setFixedSize(30, 30)
        button.clicked.connect(lambda _checked=False: callback())
        row.addWidget(button)
        return button

    # ----- what the buttons do -----------------------------------------------------------

    def _mute(self) -> None:
        self.entry.set_muted(not self.entry.muted)
        self._after()

    def _show_or_hide(self) -> None:
        self.entry.set_visible(not self.entry.visible)
        self._after()

    def _close(self) -> None:
        self.entry.close()
        self.changed.emit()

    def _fade(self, percent: int) -> None:
        self.entry.set_opacity(percent)
        self.value.setText(f"{percent}%")

    def _after(self) -> None:
        self.refresh()
        self.changed.emit()

    # ----- how it looks ------------------------------------------------------------------

    def refresh(self) -> None:
        """Follow what hotkeys, the page or the overlay itself changed."""
        entry = self.entry
        visible = entry.visible or not entry.has_window
        opacity = entry.opacity
        state = (entry.label, visible, entry.muted, opacity is None)
        self.detail.set_full_text(" · ".join(part for part in (
            entry.detail, "" if visible else translate("overlay_hidden", "hidden")) if part))
        self.detail.setVisible(bool(self.detail.full_text()))
        if opacity is not None and not self.slider.isSliderDown():
            self.slider.blockSignals(True)
            self.slider.setValue(opacity)
            self.slider.blockSignals(False)
            self.value.setText(f"{opacity}%")
        self._fit()
        if state != self._state:
            self._state = state
            self._draw(visible)

    def _draw(self, visible: bool) -> None:
        entry, colors = self.entry, colors_of(self)
        self.name.setText(entry.label)
        self.picture.setPixmap(icon(entry.kind.icon, colors["text" if visible else "faint"]).pixmap(
            ICON_SIZE, ICON_SIZE))
        self.setAccessibleName(entry.title)
        self.mute_button.setVisible(entry.can_mute)
        self.visible_button.setVisible(entry.has_window)
        self.page_button.setVisible(bool(entry.kind.page))
        for button, picture, key, fallback in (
                (self.mute_button, "mute" if entry.muted else "sound",
                 "overlay_row_unmute" if entry.muted else "overlay_row_mute", "Unmute" if entry.muted else "Mute"),
                (self.visible_button, "hide" if not visible else "eye",
                 "overlay_row_hide" if visible else "overlay_row_show", "Hide" if visible else "Show"),
                (self.page_button, "control", "overlay_row_page", "Open its page"),
                (self.close_button, "close", "overlay_row_close", "Close")):
            text = translate(key, fallback)
            button.setIcon(icon(picture, colors["muted"]))
            button.setToolTip(text)
            button.setAccessibleName(f"{text}: {entry.label}")
        self.slider.setAccessibleName(f"{translate('Opacity', 'Opacity')}: {entry.label}")
        self.slider.setToolTip(translate("Opacity", "Opacity"))

    def _fit(self) -> None:
        room = self.entry.opacity is not None and self.width() >= OPACITY_FROM_WIDTH
        self.slider.setVisible(room)
        self.value.setVisible(room)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self._fit()

    def changeEvent(self, event) -> None:
        super().changeEvent(event)
        if event.type() == QEvent.Type.PaletteChange and hasattr(self, "close_button"):
            self._state = ()
            self.refresh()

    def set_selected(self, selected: bool) -> None:
        if selected != self.is_selected:
            self.is_selected = selected
            self.update()

    def mouseReleaseEvent(self, event) -> None:
        if self._selectable and event.button() == Qt.MouseButton.LeftButton \
                and self.rect().contains(event.position().toPoint()):
            self.selected.emit(self.entry)
        super().mouseReleaseEvent(event)

    def keyPressEvent(self, event) -> None:
        if self._selectable and event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter, Qt.Key.Key_Space):
            self.selected.emit(self.entry)
        else:
            super().keyPressEvent(event)

    def focusInEvent(self, event) -> None:
        super().focusInEvent(event)
        self.update()

    def focusOutEvent(self, event) -> None:
        super().focusOutEvent(event)
        self.update()

    def paintEvent(self, event) -> None:
        painter, colors, area = QPainter(self), colors_of(self), QRectF(self.rect())
        outline = colors["selected"] if self.is_selected else None
        if self.hasFocus():
            outline = colors["accent_line"]
        paint_panel(painter, area, colors, nested=True, radius=RADIUS_FIELD, outline=outline)
        kind = kind_of(self.entry.kind.icon)
        bar = QPainterPath()
        bar.addRoundedRect(area.adjusted(1, 1, -1, -1) if outline else area, RADIUS_FIELD, RADIUS_FIELD)
        painter.setClipPath(bar)
        painter.fillRect(QRectF(0, 0, BAR, area.height()), QColor(colors[f"kind_{kind}" if kind else "border_strong"]))


class OverlayList(QWidget):
    """Rows for whatever ``entries`` returns, asked again every second while on screen."""

    count_changed = Signal(int)
    changed = Signal()                    # the user did something to one of them here
    page_requested = Signal(str)
    row_selected = Signal(object)         # the entry of the row that was clicked, when rows can be

    def __init__(self, entries: Callable[[], list[OverlayEntry]], parent: QWidget | None = None, *,
                 selectable: bool = False) -> None:
        super().__init__(parent)
        self._entries, self._selectable = entries, selectable
        self._selected: tuple | None = None
        self._count = -1
        self.rows: list[OverlayRow] = []
        self._column = QVBoxLayout(self)
        self._column.setContentsMargins(0, 0, 0, 0)
        self._column.setSpacing(6)
        self.empty_label = tr(QLabel(), "overlay_list_empty",
                              "Nothing is on screen. Whatever you start on a page is listed here.")
        self.empty_label.setObjectName("sectionNote")
        self.empty_label.setWordWrap(True)
        self._column.addWidget(self.empty_label)
        self._timer = QTimer(self)
        self._timer.setInterval(REFRESH_MS)
        self._timer.timeout.connect(self.refresh)
        retranslator.bind_call(self.refresh)
        self.refresh()

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self.refresh()
        self._timer.start()

    def hideEvent(self, event) -> None:
        self._timer.stop()
        super().hideEvent(event)

    def refresh(self) -> None:
        entries = self._entries()
        if [entry.identity for entry in entries] != [row.entry.identity for row in self.rows]:
            self._rebuild(entries)
        for row in self.rows:
            row.refresh()
        self.empty_label.setVisible(not entries)
        if len(entries) != self._count:
            self._count = len(entries)
            self.count_changed.emit(self._count)

    def _rebuild(self, entries: list[OverlayEntry]) -> None:
        """Rows of overlays that are still there stay, so a slider in use is not replaced."""
        kept = {row.entry.identity: row for row in self.rows}
        wanted = {entry.identity for entry in entries}
        for identity, row in kept.items():
            if identity not in wanted:
                self._column.removeWidget(row)
                row.hide()
                row.deleteLater()
        self.rows = []
        for position, entry in enumerate(entries):
            row = kept.get(entry.identity)
            if row is None:
                row = OverlayRow(entry, self, selectable=self._selectable)
                row.selected.connect(self.row_selected)
                row.set_selected(entry.identity == self._selected)
                row.changed.connect(self._row_changed)
                row.page_requested.connect(self.page_requested)
            self._column.insertWidget(position + 1, row)
            self.rows.append(row)

    def select(self, identity: tuple | None) -> None:
        """Mark the row of this entry; None marks none."""
        self._selected = identity
        for row in self.rows:
            row.set_selected(row.entry.identity == identity)

    def _row_changed(self) -> None:
        # After this click is over: the row that sent it may be one that goes away.
        QTimer.singleShot(0, self, self.refresh)
        self.changed.emit()
