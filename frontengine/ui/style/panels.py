"""
Panels, drawn: flat sheets told apart by brightness.

``colors_of`` gives a widget the tokens of the theme its window was styled with,
``paint_panel`` draws a sheet in them and ``paint_mark`` the coloured square that stands for
one kind of overlay wherever it is named.
"""
from __future__ import annotations

from typing import Dict, Optional

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QPainter, QPalette, QPen, QPixmap, QPixmapCache
from PySide6.QtWidgets import QWidget

from frontengine.ui.style.nav_icons import pixmap
from frontengine.ui.style.tokens import RADIUS_CARD, RADIUS_NESTED, kind_of, palette_for

THEME_PROPERTY = "feTheme"       # "light" or "dark", set on a window by apply_app_style


def tone_of(widget: QWidget) -> str:
    """``light`` or ``dark``: the theme the widget's window wears.

    Read from the theme its window was styled with rather than from a palette: a stylesheet
    background rewrites a widget's own palette, so a dark panel in the light theme would read as
    the dark theme."""
    ancestor: Optional[QWidget] = widget
    while ancestor is not None:
        theme = ancestor.property(THEME_PROPERTY)
        if theme in ("light", "dark"):
            return theme
        ancestor = ancestor.parentWidget()
    return "dark" if widget.palette().color(QPalette.ColorRole.Window).lightness() < 128 else "light"


def colors_of(widget: QWidget) -> Dict[str, str]:
    """The design tokens for this widget."""
    return palette_for(tone_of(widget))


def paint_panel(painter: QPainter, rect: QRectF, colors: Dict[str, str], *, nested: bool = False,
                radius: Optional[float] = None, fill: Optional[str] = None, outline: Optional[str] = None) -> None:
    """A sheet: ``fill`` and ``outline`` are colours that replace the usual ones."""
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    if radius is None:
        radius = RADIUS_NESTED if nested else RADIUS_CARD
    painter.setPen(QPen(QColor(outline), 1.5) if outline else Qt.PenStyle.NoPen)
    painter.setBrush(QColor(fill or colors["panel_nested" if nested else "panel"]))
    painter.drawRoundedRect(rect.adjusted(1, 1, -1, -1) if outline else rect, radius, radius)


def _mark(picture: str, color: str, side: int) -> QPixmap:
    """The rendered picture, kept in Qt's own cache: a list paints one per row, every time."""
    key, found = f"fe-mark/{picture}/{color}/{side}", QPixmap()
    if not QPixmapCache.find(key, found):
        found = pixmap(picture, color, side)
        QPixmapCache.insert(key, found)
    return found


def paint_mark(painter: QPainter, rect: QRectF, picture: str, colors: Dict[str, str], *,
               ink: Optional[str] = None, faded: bool = False) -> None:
    """A picture on a square in the colour of its kind; one that is no kind of overlay goes without."""
    painter.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
    kind, side = kind_of(picture), min(rect.width(), rect.height())
    painter.save()
    painter.setOpacity(0.45 if faded else 1.0)
    if kind:
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(colors[f"kind_{kind}"]))
        painter.drawRoundedRect(rect, side * 0.18, side * 0.18)
    inner = side * (0.66 if kind else 0.78)
    mark = _mark(picture, colors["on_kind"] if kind else ink or colors["text"], round(inner))
    painter.drawPixmap(QRectF(rect.center().x() - inner / 2, rect.center().y() - inner / 2, inner, inner),
                       mark, QRectF(mark.rect()))
    painter.restore()


def set_hand(widget: QWidget) -> None:
    widget.setCursor(Qt.CursorShape.PointingHandCursor)
