"""Pictures for everything the home lists: furniture, items and jobs, shown as a grid of tiles.

Furniture uses its Blender picture in the zone's theme, items and jobs use the
Blender item icons (``show/pet_game/items``). A tile is the picture, the name and
one short caption (a price, a count, progress).
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np
from PySide6.QtCore import QEvent, QRect, QRectF, QSize, Qt, QTimer
from PySide6.QtGui import QIcon, QImage, QPainter, QPaintEvent, QPixmap, QResizeEvent
from PySide6.QtWidgets import (
    QListView, QListWidget, QListWidgetItem, QSizePolicy, QStyle, QStyleOptionViewItem,
)

from frontengine.show.pet_game.furniture_art import item_picture, picture, postcard_picture
from frontengine.utils.multi_language.retranslate import translate
from frontengine.utils.pet_game.catalog import FURNITURE_PREFIX

ROLE_KEY = Qt.ItemDataRole.UserRole
TILE_ICON = 64
NAME_WIDTH = 172                  # a longer name ends in dots; its tooltip has all of it
PET_ICON = 40
POSTCARD = QSize(150, 100)
POSTCARD_SMALL = QSize(120, 80)
UNSEEN_OPACITY = 0.4              # a postcard nobody has sent yet
PET_ROWS = 2                      # more residents than fit in two rows scroll
EMPTY_HEIGHT = 56
QWIDGETSIZE_MAX = 16777215        # Qt's own "no limit", which PySide does not export
# A job without an output of its own shows what it makes.
RECIPE_ICONS = {"letter": "letter", "story": "story", "herbs": "herb", "flowers": "flower", "toy": "toy",
                "stool": FURNITURE_PREFIX + "stool", "novel": "novel", "bouquet": "bouquet",
                "music_box": "music_box", "vegetables": "vegetable", "bread": "bread", "salad": "salad", "soup": "soup",
                "pancakes": "pancakes", "flower_tea": "flower_tea", "veggie_pie": "veggie_pie", "hot_pot": "hot_pot"}


def _fit(image: QImage | None, size: int) -> QPixmap:
    """The picture centred on a square transparent tile, aspect kept; an empty tile without one."""
    tile = QImage(size * 2, size * 2, QImage.Format.Format_ARGB32_Premultiplied)
    tile.fill(Qt.GlobalColor.transparent)
    if image is not None and not image.isNull():
        scale = min(tile.width() / image.width(), tile.height() / image.height())
        width, height = image.width() * scale, image.height() * scale
        painter = QPainter(tile)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        painter.drawImage(QRectF((tile.width() - width) / 2, tile.height() - height, width, height), image)
        painter.end()
    result = QPixmap.fromImage(tile)
    result.setDevicePixelRatio(2.0)
    return result


@lru_cache(maxsize=256)
def thing_pixmap(key: str, theme: str = "warm_home", size: int = TILE_ICON) -> QPixmap:
    """``furniture:<id>`` / a furniture id, an item id, or ``recipe:<id>`` as a square picture."""
    if key.startswith("recipe:"):
        key = RECIPE_ICONS.get(key.removeprefix("recipe:"), "coin")
    if key.startswith(FURNITURE_PREFIX):
        return _fit(picture(theme, key.removeprefix(FURNITURE_PREFIX)), size)
    image = item_picture(key)
    if image is None:
        image = picture(theme, key)
    return _fit(image, size)


@lru_cache(maxsize=64)
def postcard_icon(destination: str, unseen: bool = False) -> QIcon:
    """A trip's postcard; faint until a pet has brought it home."""
    tile = QImage(POSTCARD * 2, QImage.Format.Format_ARGB32_Premultiplied)
    tile.fill(Qt.GlobalColor.transparent)
    image = postcard_picture(destination)
    if image is not None:
        painter = QPainter(tile)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        painter.setOpacity(UNSEEN_OPACITY if unseen else 1.0)
        painter.drawImage(tile.rect(), image)
        painter.end()
    pixmap = QPixmap.fromImage(tile)
    pixmap.setDevicePixelRatio(2.0)
    return plain_icon(pixmap)


def portrait_pixmap(frame: QImage | None, size: int = TILE_ICON) -> QPixmap:
    """A pet's frame as a tile, without the empty margin its canvas has around it."""
    if frame is None or frame.isNull():
        return _fit(None, size)
    return _fit(frame.copy(drawn_rect(frame)), size)


def drawn_rect(frame: QImage) -> QRect:
    """The part of the picture that has anything on it."""
    alpha = frame.convertToFormat(QImage.Format.Format_Alpha8)
    rows = np.frombuffer(alpha.constBits(), np.uint8).reshape((alpha.height(), alpha.bytesPerLine()))
    drawn = rows[:, :alpha.width()] > 8
    ys, xs = np.flatnonzero(drawn.any(axis=1)), np.flatnonzero(drawn.any(axis=0))
    if not len(ys):
        return frame.rect()
    return QRect(int(xs[0]), int(ys[0]), int(xs[-1] - xs[0] + 1), int(ys[-1] - ys[0] + 1))


def thing_icon(key: str, theme: str = "warm_home") -> QIcon:
    return plain_icon(thing_pixmap(key, theme))


def plain_icon(pixmap: QPixmap) -> QIcon:
    """The picture as it is, also while its tile is selected (Qt would tint it with the highlight)."""
    icon = QIcon(pixmap)
    icon.addPixmap(pixmap, QIcon.Mode.Selected)
    return icon


def tile_text(text: str) -> str:
    """Name on the first line, price or count on the second, so neither is cut off in a tile."""
    return text.replace(" — ", "\n", 1)


class ThingGrid(QListWidget):
    """Tiles that wrap to the width; keeps the selection when refilled.

    As high as its rows, up to ``rows`` of them (``None``: all). With ``fill`` it takes the height its
    tab has left instead, so the buttons below it stay in view. Empty, it says so in one line.
    """

    ALIGNMENT = Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop

    def __init__(self, rows: int | None = 2, *, empty: tuple[str, str] = ("", ""), fill: bool = False) -> None:
        super().__init__()
        self._empty, self.fills = empty, fill
        self.setObjectName("thingGrid")
        self.setViewMode(QListView.ViewMode.IconMode)
        self.setResizeMode(QListView.ResizeMode.Adjust)
        self.setMovement(QListView.Movement.Static)
        self.setWrapping(True)
        self.setWordWrap(False)
        self.setUniformItemSizes(True)
        self.setIconSize(QSize(TILE_ICON, TILE_ICON))
        self.setSpacing(4)
        self._rows = rows
        self._update_tile_size()
        self.iconSizeChanged.connect(self._update_tile_size)

    def _update_tile_size(self) -> None:
        option = QStyleOptionViewItem()
        self.initViewItemOption(option)
        option.features |= (QStyleOptionViewItem.ViewItemFeature.HasDisplay
                            | QStyleOptionViewItem.ViewItemFeature.HasDecoration)
        option.text = "M\u2028M"
        height = self.style().sizeFromContents(QStyle.ContentsType.CT_ItemViewItem,
                                              option, QSize(), self).height()
        width = 132
        for row in range(self.count()):
            name, separator, caption = self.item(row).text().partition('\n')
            width = max(width, min(NAME_WIDTH, self.fontMetrics().horizontalAdvance(name) + 16))
            if separator:
                option.text = caption
                width = max(width, self.style().sizeFromContents(
                    QStyle.ContentsType.CT_ItemViewItem, option, QSize(), self).width())
        size = QSize(width, max(128, height))
        self.setGridSize(size)
        for row in range(self.count()):
            self.item(row).setSizeHint(size)
        self._fit_rows()

    def _fit_rows(self) -> None:
        size, frame = self.gridSize(), 2 * self.frameWidth() + 10
        if self.count() == 0:
            self.setFixedHeight(EMPTY_HEIGHT)
        elif self.fills:
            self.setMinimumHeight(size.height() + frame)
            self.setMaximumHeight(QWIDGETSIZE_MAX)
            self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        else:
            beside = max(1, (self.viewport().width() - 1) // max(1, size.width()))
            rows = -(-self.count() // beside)
            self.setFixedHeight(size.height() * (rows if self._rows is None else min(self._rows, rows)) + frame)

    def resizeEvent(self, event: QResizeEvent) -> None:  # NOSONAR - Qt override name
        super().resizeEvent(event)
        if event.size().width() != event.oldSize().width():
            QTimer.singleShot(0, self, self._fit_rows)    # not from inside the layout pass it is part of

    def sizeHint(self) -> QSize:  # NOSONAR - Qt override name
        """A filling grid asks for one row and grows into what is left."""
        return QSize(super().sizeHint().width(), self.minimumHeight()) if self.fills else super().sizeHint()

    def paintEvent(self, event: QPaintEvent) -> None:  # NOSONAR - Qt override name
        super().paintEvent(event)
        if self.count() == 0 and self._empty[0]:
            painter = QPainter(self.viewport())
            painter.setPen(self.palette().color(self.foregroundRole()))
            painter.setOpacity(0.7)
            painter.drawText(self.viewport().rect().adjusted(12, 0, -12, 0),
                             Qt.AlignmentFlag.AlignVCenter | Qt.TextFlag.TextWordWrap, translate(*self._empty))

    def changeEvent(self, event: QEvent) -> None:
        super().changeEvent(event)
        if event.type() in (QEvent.Type.FontChange, QEvent.Type.StyleChange) and hasattr(self, '_rows'):
            self._update_tile_size()

    def set_things(self, things: list[tuple[str, QIcon, str]]) -> None:
        """``(key, icon, text)`` tiles; the selected key stays selected if it is still there."""
        current = self.current_key()
        things = [(key, icon, tile_text(text)) for key, icon, text in things]
        if [self.item(row).data(ROLE_KEY) for row in range(self.count())] == [key for key, _i, _t in things]:
            for row, (_key, icon, text) in enumerate(things):
                item = self.item(row)
                if item.text() != text:
                    item.setText(text)
                item.setIcon(icon)
                item.setToolTip(text.replace("\n", " "))
            self._update_tile_size()
            return
        self.clear()
        for key, icon, text in things:
            item = QListWidgetItem(icon, text)
            item.setToolTip(text.replace("\n", " "))
            item.setData(ROLE_KEY, key)
            item.setTextAlignment(self.ALIGNMENT)
            self.addItem(item)
            if key == current:
                self.setCurrentItem(item)
        self._update_tile_size()

    def current_key(self) -> str | None:
        item = self.currentItem()
        return item.data(ROLE_KEY) if item is not None and item.isSelected() else None

    def select_key(self, key: str) -> bool:
        for row in range(self.count()):
            if self.item(row).data(ROLE_KEY) == key:
                self.setCurrentRow(row)
                return True
        return False


class PetPicker(ThingGrid):
    """The residents as portraits with their names beside them, as low as its rows allow."""

    ALIGNMENT = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter

    def __init__(self) -> None:
        super().__init__(rows=PET_ROWS)
        self.setObjectName("petPicker")
        self.setViewMode(QListView.ViewMode.ListMode)
        self.setFlow(QListView.Flow.LeftToRight)
        self.setWrapping(True)
        self.setResizeMode(QListView.ResizeMode.Adjust)
        self.setIconSize(QSize(PET_ICON, PET_ICON))
        self._update_tile_size()

    def _update_tile_size(self) -> None:
        names = [self.fontMetrics().horizontalAdvance(self.item(row).text()) for row in range(self.count())]
        size = QSize(PET_ICON + 44 + min(180, max(names, default=0)), PET_ICON + 12)
        self.setGridSize(size)
        for row in range(self.count()):
            self.item(row).setSizeHint(size)
        self._fit_rows()
