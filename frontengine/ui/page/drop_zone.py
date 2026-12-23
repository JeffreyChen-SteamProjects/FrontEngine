"""Where a file is dropped or chosen: a dashed panel that says what it takes."""
from __future__ import annotations

from typing import Callable, Iterable

from PySide6.QtCore import QEvent, QRectF, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QBoxLayout, QLabel, QPushButton, QWidget

from frontengine.ui.page.utils import enable_file_drop
from frontengine.ui.style.nav_icons import icon
from frontengine.ui.style.panels import colors_of, set_hand
from frontengine.ui.style.tokens import RADIUS_FIELD
from frontengine.utils.multi_language.retranslate import tr

PICTURE = 26
STACK_BELOW = 440                # narrower than this, the button goes under the words


class DropZone(QWidget):
    """Lights up while a file it takes is held over ``area`` (the zone itself unless a page passes its
    own); a click anywhere on it asks for one."""

    choose_requested = Signal()
    held_changed = Signal(bool)

    def __init__(self, key: str, fallback: str, suffixes: Iterable[str], on_file: Callable[[str], object],
                 parent: QWidget | None = None, *, area: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("dropZone")
        self._held = False
        row = self._row = QBoxLayout(QBoxLayout.Direction.LeftToRight, self)
        row.setContentsMargins(16, 16, 16, 16)
        row.setSpacing(12)
        self.picture = QLabel()
        self.picture.setFixedSize(PICTURE, PICTURE)
        self.text = tr(QLabel(), key, fallback)
        self.text.setWordWrap(True)
        self.choose_button = tr(QPushButton(), "drop_zone_choose", "Choose a file...")
        self.choose_button.clicked.connect(self.choose_requested)
        row.addWidget(self.picture)
        row.addWidget(self.text, 1)
        row.addWidget(self.choose_button)
        set_hand(self)
        self._drop_filter = enable_file_drop(area or self, suffixes, on_file, self._set_held)
        self._draw()

    def _draw(self) -> None:
        self.picture.setPixmap(icon("add", colors_of(self)["text"]).pixmap(PICTURE, PICTURE))

    def event(self, event) -> bool:
        if event.type() == QEvent.Type.PaletteChange and hasattr(self, "picture"):
            self._draw()
        return super().event(event)

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        stacked = event.size().width() < STACK_BELOW
        self._row.setDirection(QBoxLayout.Direction.TopToBottom if stacked else QBoxLayout.Direction.LeftToRight)
        for part in (self.picture, self.text, self.choose_button):
            self._row.setAlignment(part, Qt.AlignmentFlag.AlignHCenter if stacked and part is not self.text
                                   else Qt.AlignmentFlag(0))
        self.text.setAlignment(Qt.AlignmentFlag.AlignCenter if stacked else
                               Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)

    def _set_held(self, held: bool) -> None:
        if held != self._held:
            self._held = held
            self.update()
            self.held_changed.emit(held)

    def mouseReleaseEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton and self.rect().contains(event.position().toPoint()):
            self.choose_requested.emit()
        super().mouseReleaseEvent(event)

    def paintEvent(self, event) -> None:
        painter, colors = QPainter(self), colors_of(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(QPen(QColor(colors["accent_line"] if self._held else colors["border_strong"]), 1.5,
                            Qt.PenStyle.DashLine))
        painter.setBrush(QColor(colors["hover" if self._held else "panel_nested"]))
        painter.drawRoundedRect(QRectF(self.rect()).adjusted(1, 1, -1, -1), RADIUS_FIELD, RADIUS_FIELD)
