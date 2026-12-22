"""Tiles: equal buttons with a picture and one or two lines, in as many columns as fit."""
from __future__ import annotations

from PySide6.QtCore import QEvent, QRect, QSize, Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel, QLayoutItem, QPushButton, QVBoxLayout, QWidget

from frontengine.ui.page.flow_layout import FlowLayout
from frontengine.ui.page.overlay_list import ElidedLabel
from frontengine.ui.style.glass import colors_of, set_hand
from frontengine.ui.style.nav_icons import icon
from frontengine.utils.multi_language.retranslate import retranslator

PICTURE = 20


class TileLayout(FlowLayout):
    """Equal columns, as many as ``least`` pixels each allow; every row as tall as its tallest tile."""

    def __init__(self, parent: QWidget | None = None, *, least: int = 190, spacing: int = 8) -> None:
        super().__init__(parent, spacing)
        self._least = least

    def _arrange(self, rect: QRect, measure_only: bool = False) -> int:
        left, top, right, bottom = self.getContentsMargins()
        area = rect.adjusted(left, top, -right, -bottom)
        items = [item for item in self._items if not item.isEmpty()]
        gap, y = self.spacing(), area.y()
        columns = max(1, (area.width() + gap) // (self._least + gap))
        width = max(1, (area.width() - gap * (columns - 1)) // columns)
        for start in range(0, len(items), columns):
            row: list[QLayoutItem] = items[start:start + columns]
            height = max(item.heightForWidth(width) if item.hasHeightForWidth() else item.sizeHint().height()
                         for item in row)
            if not measure_only:
                for column, item in enumerate(row):
                    item.setGeometry(QRect(area.x() + column * (width + gap), y, width, height))
            y += height + gap
        return y - (gap if items else 0) - rect.y() + bottom


class Tile(QPushButton):
    """A picture and a title, with an optional quieter line (a file name's type, a hint) under it."""

    def __init__(self, picture: str, title: str = "", detail: str = "", parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("tile")
        self.picture_name = picture
        row = QHBoxLayout(self)
        row.setContentsMargins(14, 9, 12, 9)
        row.setSpacing(12)
        self.picture, self.title, self.detail = QLabel(), ElidedLabel(), ElidedLabel()
        self.picture.setFixedSize(PICTURE, PICTURE)
        self.title.setObjectName("rowTitle")
        self.detail.setObjectName("rowDetail")
        texts = QVBoxLayout()
        texts.setSpacing(0)
        texts.addWidget(self.title)
        texts.addWidget(self.detail)
        row.addWidget(self.picture)
        row.addLayout(texts, 1)
        for part in (self.picture, self.title, self.detail):
            part.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        set_hand(self)
        self.set_texts(title, detail)
        self._draw()

    @classmethod
    def translated(cls, picture: str, key: str, fallback: str) -> "Tile":
        """A tile whose title follows the interface language."""
        tile = cls(picture)
        retranslator.bind(tile, key, fallback, "set_title")
        return tile

    def set_title(self, title: str) -> None:
        self.title.set_full_text(title)
        self.setAccessibleName(title)

    def set_texts(self, title: str, detail: str) -> None:
        self.set_title(title)
        self.detail.set_full_text(detail)
        self.detail.setVisible(bool(detail))

    def sizeHint(self) -> QSize:
        return self.layout().sizeHint()

    def minimumSizeHint(self) -> QSize:
        return self.layout().minimumSize()

    def _draw(self) -> None:
        self.picture.setPixmap(icon(self.picture_name, colors_of(self)["text"]).pixmap(PICTURE, PICTURE))

    def changeEvent(self, event) -> None:
        super().changeEvent(event)
        if event.type() == QEvent.Type.PaletteChange and hasattr(self, "picture"):
            self._draw()


class TileGrid(QWidget):
    """The tiles of one section; ``set_tiles`` replaces them."""

    def __init__(self, tiles: tuple[Tile, ...] = (), *, least: int = 190) -> None:
        super().__init__()
        self.setObjectName("inlineActions")
        self.tiles: list[Tile] = []
        self._grid = TileLayout(self, least=least)
        self.set_tiles(tiles)

    def set_tiles(self, tiles) -> None:
        for tile in self.tiles:
            self._grid.removeWidget(tile)
            tile.hide()
            tile.deleteLater()
        self.tiles = list(tiles)
        for tile in self.tiles:
            self._grid.addWidget(tile)
        self.updateGeometry()
