"""
The capsules and library art: the painted desktop, overlays lying on it, and the pets on its taskbar.

Steam allows a capsule the name and artwork only, so there is no tagline, and wants the logo to fill
at least a third of it. The pets are drawn by the
application itself (``pet_portraits``); the overlays are the sample files of ``scene.py``.
"""
from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QPointF, QRect, QRectF, QSize, Qt
from PySide6.QtGui import (QColor, QFont, QFontDatabase, QIcon, QImage, QPainter, QPainterPath, QPen, QTransform)

import scene

NAME = "FrontEngine"
FONT = Path(__file__).resolve().parents[1] / "frontengine" / "ui" / "style" / "fonts" / "jf-openhuninn-2.1.ttf"
PET_CELLS = 5.0          # room above the floor for the tallest ears, in home cells; a pet is four tall
INK = QColor("#17191b")
KINDS = ("header", "small", "main", "vertical", "library", "hero", "background")


def pet_portraits(view, height: int = 700) -> list[QImage]:
    """Every resident on its own, transparent, trimmed, its feet on the lower edge."""
    from frontengine.show.pet_game.home_view import seen
    cell, floor = view.cell_width(), view._floor_y()
    scale = height / (PET_CELLS * cell)
    portraits = []
    for resident in seen(view.world, view.zone):
        image = QImage(round(8 * cell * scale), height, QImage.Format.Format_ARGB32)
        image.fill(Qt.GlobalColor.transparent)
        painter = QPainter(image)
        painter.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        painter.scale(scale, scale)
        painter.translate(4 * cell - view.resident_center(resident).x(), PET_CELLS * cell - floor)
        view._paint_body(painter, resident)
        painter.end()
        portraits.append(image.copy(_used(image)))
    return portraits


def _used(image: QImage) -> QRect:
    """The part of a transparent picture that has anything in it."""
    import numpy as np
    pixels = np.frombuffer(image.constBits(), np.uint8).reshape((image.height(), image.bytesPerLine() // 4, 4))
    rows, columns = np.nonzero(pixels[:, :image.width(), 3] > 8)
    if not rows.size:
        return image.rect()
    left, top = int(columns.min()), int(rows.min())
    return QRect(left, top, int(columns.max()) - left + 1, int(rows.max()) - top + 1)


def _ground(painter: QPainter, width: int, height: int, taskbar: float) -> None:
    """The wallpaper covering the picture, its hills kept, and a taskbar for the pets to stand on."""
    share = max(width / scene.SCREEN.width(), height / scene.SCREEN.height())
    picture = scene.wallpaper(share)
    painter.drawImage(QPointF((width - picture.width()) / 2, height - picture.height()), picture)
    if taskbar:
        painter.fillRect(QRectF(0, height - taskbar, width, taskbar), QColor(24, 26, 30))


def _card(painter: QPainter, picture: QImage, rect: QRectF, selected: bool = False) -> None:
    """An overlay lying on the desktop; the selected one has the outline and handles of the stage."""
    unit = rect.width() / 100
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(0, 0, 0, 14))
    for reach in range(1, 8):
        spread = reach * unit * 0.7
        painter.drawRoundedRect(rect.adjusted(-spread, -spread + unit, spread, spread + unit), spread, spread)
    painter.drawImage(rect, picture)
    if not selected:
        return
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.setPen(QPen(QColor("white"), max(2.0, unit * 1.1), Qt.PenStyle.SolidLine, Qt.PenCapStyle.SquareCap,
                        Qt.PenJoinStyle.MiterJoin))
    painter.drawRect(rect)
    side = max(7.0, unit * 4.6)
    painter.setPen(QPen(INK, max(1.5, unit * 0.8)))
    painter.setBrush(QColor("white"))
    for corner in (rect.topLeft(), rect.topRight(), rect.bottomLeft(), rect.bottomRight()):
        painter.drawRect(QRectF(corner.x() - side / 2, corner.y() - side / 2, side, side))


def _pets(painter: QPainter, pets: list[QImage], centers, floor: float, tall: float) -> None:
    """Pets side by side on the taskbar, each ``tall`` for a full-size portrait."""
    for picture, center in zip(pets, centers):
        share = tall / 700 * PET_CELLS / 4
        size = QSize(round(picture.width() * share), round(picture.height() * share))
        painter.drawImage(QRectF(center - size.width() / 2, floor - size.height(), size.width(), size.height()),
                          picture)


def _name(painter: QPainter, rect: QRectF) -> QRectF:
    """The name as large as ``rect`` allows, centred in it; returns where it went. A path, so nothing is cut."""
    QFontDatabase.addApplicationFont(str(FONT))
    font = QFont("jf-openhuninn-2.1")
    font.setPixelSize(200)
    path = QPainterPath()
    path.addText(0, 0, font, NAME)
    bounds, stroke = path.boundingRect().adjusted(-6, -6, 6, 6), 9.0        # one weight only: thickened here
    share = min(rect.width() / bounds.width(), rect.height() / bounds.height())
    corner = rect.center() - QPointF(bounds.width(), bounds.height()) * share / 2
    place = QTransform().translate(corner.x(), corner.y()).scale(share, share).translate(-bounds.x(), -bounds.y())
    path = place.map(path)
    for shift, color in ((share * 7, QColor(10, 16, 22, 110)), (0.0, QColor("white"))):
        painter.setBrush(color)
        painter.setPen(QPen(color, stroke * share, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap,
                            Qt.PenJoinStyle.RoundJoin))
        painter.drawPath(path.translated(0, shift))
    return place.mapRect(bounds)


def _icon(painter: QPainter, icon: QIcon | None, rect: QRectF) -> None:
    if icon is not None:
        painter.drawPixmap(rect.toRect(), icon.pixmap(QSize(256, 256)))


def _wide(painter: QPainter, w: int, h: int, icon, pets) -> None:
    """Header and main capsule: the name on the left, the overlays on the right."""
    bar = h * 0.075
    _ground(painter, w, h, bar)
    _card(painter, scene.poster(), QRectF(w * 0.675, h * 0.09, h * 0.255, h * 0.34))
    video = QRectF(w * 0.73, h * 0.16, w * 0.235, w * 0.235 * 9 / 16)
    _card(painter, scene.harbour(1.0), video, selected=True)
    side = h * 0.33
    _icon(painter, icon, QRectF(w * 0.04, h * 0.04, side, side))
    _name(painter, QRectF(w * 0.04, h * 0.405, w * 0.615, h * 0.25))
    _pets(painter, pets, (w * 0.14, w * 0.37, w * 0.61, w * 0.85), h - bar * 0.8, h * 0.27)


def _tall(painter: QPainter, w: int, h: int, icon, pets) -> None:
    """Vertical and library capsule: icon, name, one overlay and two pets, from top to bottom."""
    bar = h * 0.045
    _ground(painter, w, h, bar)
    side = h * 0.24
    _icon(painter, icon, QRectF((w - side) / 2, h * 0.03, side, side))
    name = _name(painter, QRectF(w * 0.045, h * 0.29, w * 0.91, h * 0.16))
    wide = min(w * 0.60, h * 0.40)
    left, top = (w - wide * 1.27) / 2, name.bottom() + h * 0.035
    _card(painter, scene.poster(), QRectF(left, top, wide * 0.435, wide * 0.58))
    _card(painter, scene.harbour(1.0), QRectF(left + wide * 0.27, top + wide * 0.06, wide, wide * 9 / 16),
          selected=True)
    _pets(painter, pets[1:3], (w * 0.27, w * 0.73), h - bar * 0.8, min(w * 0.42, h * 0.25))


def _small(painter: QPainter, w: int, h: int, icon, pets) -> None:
    """Shown at 120 x 45: the icon and the name, which have to fill most of the picture."""
    _ground(painter, w, h, 0)
    painter.fillRect(0, 0, w, h, QColor(20, 26, 32, 120))
    side = h * 0.86
    _icon(painter, icon, QRectF(h * 0.03, (h - side) / 2, side, side))
    _name(painter, QRectF(h * 0.03 + side + h * 0.02, h * 0.12, w - side - h * 0.11, h * 0.76))


def _hero(painter: QPainter, w: int, h: int, icon, pets) -> None:
    """The library banner. Steam lays the logo over the lower left and may crop all but the middle
    45 % by 61 %, so the overlays and the pets stand just right of the centre."""
    bar = h * 0.15
    _ground(painter, w, h, bar)
    _card(painter, scene.poster(), QRectF(w * 0.435, h * 0.08, h * 0.33, h * 0.44))
    _card(painter, scene.harbour(1.0, 1920, 1080), QRectF(w * 0.515, h * 0.12, w * 0.20, w * 0.20 * 9 / 16),
          selected=True)
    _pets(painter, pets, (w * 0.43, w * 0.53, w * 0.63, w * 0.73), h - bar * 0.9, h * 0.38)


def _background(painter: QPainter, w: int, h: int, icon, pets) -> None:
    """Behind the whole store page: the wallpaper alone, dark enough for the text of the page."""
    _ground(painter, w, h, 0)
    painter.fillRect(0, 0, w, h, QColor(18, 24, 30, 150))


def compose(kind: str, width: int, height: int, icon, pets) -> QImage:
    """One capsule; ``kind`` is one of ``KINDS``."""
    image = QImage(width, height, QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    painter.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
    draw = {"header": _wide, "main": _wide, "vertical": _tall, "library": _tall, "small": _small, "hero": _hero,
            "background": _background}[kind]
    draw(painter, width, height, icon, pets)
    painter.end()
    return image


def library_logo(icon) -> QImage:
    """The icon and the name on nothing, for Steam to lay over the library banner."""
    image = QImage(1280, 720, QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    painter.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
    _icon(painter, icon, QRectF(500, 90, 280, 280))
    _name(painter, QRectF(60, 400, 1160, 250))
    painter.end()
    return image
