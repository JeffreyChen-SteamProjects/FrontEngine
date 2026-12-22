"""
One look for the controls that float over the screen: the drawing toolbar, the whiteboard's
bar, the buttons on the pet home's strip and the instruction banner.

They sit on whatever the screen shows, so they do not follow the app theme: a dark sheet with
light words on it, whatever is behind. The colours are those of the window's own dark theme;
they are repeated here because overlays do not depend on ``frontengine.ui``.
"""
from __future__ import annotations

from pathlib import Path

TEXT, MUTED, DISABLED = "#F3F3F1", "#9AA0A5", "#8C9297"
SHEET, SHEET_RGBA = "#F42C2E31", "rgba(44, 46, 49, 244)"      # for a painter, and for a stylesheet
EDGE, HOVER = "#73787E", "#5C6166"
CHOSEN, ON_CHOSEN = "#F3F3F1", "#14171A"
ACCENT, ACCENT_HOVER = "#FF7E48", "#FF986C"                   # the way out, with ON_CHOSEN on it
CORNER = 8
# The light arrow of the dark theme: a picture beside the stylesheet, not an import from it.
ARROW = Path(__file__).resolve().parents[1] / "ui" / "style" / "icons" / "arrow-down-dark.svg"

BAR_STYLE = f"""
QPushButton {{ color: {TEXT}; background: transparent; border: none; border-radius: 6px;
    padding: 7px 14px; font-size: 13px; font-weight: 500; }}
QPushButton:hover {{ background: {HOVER}; }}
QPushButton:checked {{ color: {ON_CHOSEN}; background: {CHOSEN}; }}
QPushButton:disabled {{ color: {DISABLED}; }}
QPushButton#finishDrawing {{ color: {ON_CHOSEN}; background: {ACCENT}; font-weight: 600; }}
QPushButton#finishDrawing:hover {{ background: {ACCENT_HOVER}; }}
QLabel {{ color: {TEXT}; background: transparent; font-size: 13px; }}
QComboBox {{ color: {TEXT}; background: {HOVER}; border: none; border-radius: 6px; padding: 7px 12px; font-size: 13px; }}
QComboBox::drop-down {{ background: transparent; border: none; width: 22px; }}
QComboBox::down-arrow {{ image: url({ARROW.as_posix()}); width: 12px; height: 12px; }}
QComboBox QAbstractItemView {{ color: {TEXT}; background: {SHEET_RGBA}; selection-color: {ON_CHOSEN};
    selection-background-color: {CHOSEN}; }}
QToolTip {{ color: {ON_CHOSEN}; background: {CHOSEN}; border: none; padding: 4px 8px; }}
"""

SMALL_STYLE = f"""
QFrame {{ background: {SHEET_RGBA}; border: none; border-radius: 6px; }}
QLabel {{ color: {TEXT}; background: transparent; font-size: 12px; padding: 2px 6px; }}
QToolButton {{ color: {TEXT}; background: transparent; border: none; border-radius: 4px; font-size: 12px; padding: 2px 6px; }}
QToolButton:hover {{ background: {HOVER}; }}
"""
