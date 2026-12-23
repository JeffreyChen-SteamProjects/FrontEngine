"""The picture that stands for a page or an overlay, on a square in the colour of its kind."""
from __future__ import annotations

from PySide6.QtCore import QRectF
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QWidget

from frontengine.ui.style.panels import colors_of, paint_mark


class KindMark(QWidget):
    """Draws nothing until it has a picture; one that is no kind of overlay goes without a square."""

    def __init__(self, side: int, picture: str = "", parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.picture = picture
        self.setFixedSize(side, side)

    def set_picture(self, picture: str) -> None:
        self.picture = picture
        self.update()

    def paintEvent(self, event) -> None:
        if self.picture:
            paint_mark(QPainter(self), QRectF(self.rect()), self.picture, colors_of(self))
