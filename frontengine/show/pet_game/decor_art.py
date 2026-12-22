"""Draws wallpaper and flooring: one small tile per pattern, repeated; walls get windows to the sky."""
from __future__ import annotations

from functools import lru_cache

from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import QBrush, QColor, QIcon, QPainter, QPainterPath, QPen, QPixmap, QPolygonF

from frontengine.show.pet_game.themes import NIGHT_TINT, night_shade
from frontengine.utils.pet_game.decor import PatternDefinition

WALL_UNIT, FLOOR_UNIT = 16, 8              # pixels: the size of a check, the height of a plank
WINDOW_EVERY, WINDOW_CELLS = 10, 3.0       # one window every ten cells
SKIRTING = 5
SWATCH = (40, 22)


def pattern_color(pattern: PatternDefinition) -> QColor:
    return QColor(*pattern.color)


def _stripes(painter: QPainter, u: int) -> None:
    painter.drawRect(0, 0, u, u)


def _dots(painter: QPainter, u: int) -> None:
    for x, y in ((0.5, 0.5), (1.5, 1.5)):
        painter.drawEllipse(QPointF(x * u, y * u), u * 0.26, u * 0.26)


def _checks(painter: QPainter, u: int) -> None:
    painter.drawRect(0, 0, u, u)
    painter.drawRect(u, u, u, u)


def _panels(painter: QPainter, u: int) -> None:
    line = max(1, u // 8)
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.setPen(QPen(painter.pen().color(), line))
    painter.drawRect(QRectF(u * 0.35, u * 0.35, u * 2.3, u * 3.3))
    painter.drawRect(QRectF(u * 0.7, u * 0.7, u * 1.6, u * 2.6))


def _stars(painter: QPainter, u: int) -> None:
    for x, y, size in ((1.0, 1.1, 0.42), (3.6, 2.2, 0.3), (1.9, 3.9, 0.36), (4.3, 4.4, 0.18)):
        painter.drawPolygon(QPolygonF([QPointF(x * u + dx * size * u, y * u + dy * size * u) for dx, dy in (
            (0, -1), (0.24, -0.24), (1, 0), (0.24, 0.24), (0, 1), (-0.24, 0.24), (-1, 0), (-0.24, -0.24))]))


def _bricks(painter: QPainter, u: int) -> None:
    line = max(1, u // 8)
    for row, joint in enumerate((0.0, 1.5)):
        painter.drawRect(QRectF(0, row * u, 3 * u, line))
        painter.drawRect(QRectF(joint * u, row * u, line, u))


def _planks(painter: QPainter, u: int) -> None:
    line = max(1, u // 8)
    for row, joint in enumerate((1.5, 6.0, 3.5)):
        painter.drawRect(QRectF(0, row * u, 8 * u, line))
        painter.drawRect(QRectF(joint * u, row * u, line, u))


def _mats(painter: QPainter, u: int) -> None:
    line = max(2, u // 4)
    painter.drawRect(QRectF(0, 0, 8 * u, line))
    painter.drawRect(QRectF(0, 0, line, 2 * u))


# style -> tile width and height in units, and what draws the accent on it
_TILES = {"plain": (1, 1, None), "stripes": (2, 1, _stripes), "dots": (2, 2, _dots), "checks": (2, 2, _checks),
          "panels": (3, 4, _panels), "stars": (5, 5, _stars), "bricks": (3, 2, _bricks),
          "planks": (8, 3, _planks), "mats": (8, 2, _mats)}


@lru_cache(maxsize=64)
def tile(pattern: PatternDefinition, unit: int) -> QPixmap:
    wide, high, draw = _TILES[pattern.style]
    pixmap = QPixmap(wide * unit, high * unit)
    pixmap.fill(pattern_color(pattern))
    if draw is not None:
        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, pattern.style in ("dots", "stars"))
        painter.setPen(QColor(*pattern.accent) if pattern.style == "panels" else Qt.PenStyle.NoPen)
        painter.setBrush(QColor(*pattern.accent))
        draw(painter, unit)
        painter.end()
    return pixmap


def paint_pattern(painter: QPainter, rect: QRectF, pattern: PatternDefinition, unit: int) -> None:
    """Fill the rectangle; the pattern is anchored to its corner, so it scrolls with the room."""
    painter.save()
    painter.setBrushOrigin(rect.topLeft())
    painter.fillRect(rect, QBrush(tile(pattern, unit)))
    painter.restore()


def windows(wall: QRectF, cell: float) -> list[QRectF]:
    """Openings to the sky, high enough on the wall for pets to walk below them."""
    height = min(wall.height() * 0.42, cell * 3.2)
    result, start = [], 4 * cell
    while start + WINDOW_CELLS * cell < wall.width() - cell:
        result.append(QRectF(wall.left() + start, wall.top() + wall.height() * 0.1, WINDOW_CELLS * cell, height))
        start += WINDOW_EVERY * cell
    return result


def paint_wall(painter: QPainter, wall: QRectF, pattern: PatternDefinition, cell: float, time_ms: int) -> None:
    """The wall over an already painted sky, which stays visible - with its weather - in the windows."""
    openings = windows(wall, cell)
    outline = QPainterPath()
    outline.addRect(wall)
    for opening in openings:
        outline.addRect(opening)                 # odd-even filling leaves these open
    painter.save()
    painter.setClipPath(outline, Qt.ClipOperation.IntersectClip)
    paint_pattern(painter, wall, pattern, WALL_UNIT)
    dusk = QColor(NIGHT_TINT)
    dusk.setAlpha(night_shade(time_ms))
    painter.fillRect(wall, dusk)
    painter.restore()
    frame = QColor(*pattern.accent).darker(135)
    painter.fillRect(QRectF(wall.left(), wall.bottom() - SKIRTING, wall.width(), SKIRTING), frame)
    painter.save()
    painter.setBrush(Qt.BrushStyle.NoBrush)
    for opening in openings:
        painter.setPen(QPen(frame, 3))
        painter.drawRect(opening)
        painter.setPen(QPen(frame, 1.5))
        painter.drawLine(QPointF(opening.center().x(), opening.top()), QPointF(opening.center().x(), opening.bottom()))
        painter.drawLine(QPointF(opening.left(), opening.center().y()), QPointF(opening.right(), opening.center().y()))
    painter.restore()


def swatch(pattern: PatternDefinition) -> QIcon:
    """A small sample for a list."""
    pixmap = QPixmap(*SWATCH)
    painter = QPainter(pixmap)
    paint_pattern(painter, QRectF(pixmap.rect()), pattern, FLOOR_UNIT)
    painter.setPen(QColor(0, 0, 0, 90))
    painter.drawRect(pixmap.rect().adjusted(0, 0, -1, -1))
    painter.end()
    return QIcon(pixmap)
