"""Where the page and the stage go in the window, page by page.

- ``BESIDE``: the page is a panel on the left and the stage shows what its settings do.
- ``STAGE``: the stage comes first and the page, its inspector, stands on the right.
- ``FULL``: the page needs the room (the home, the scene editor, the settings).

In a narrow window a page has it to itself, and the inspector goes under the stage.
"""
from __future__ import annotations

from PySide6.QtCore import QSize, Signal
from PySide6.QtWidgets import QBoxLayout, QStackedWidget, QWidget

BESIDE, STAGE, FULL = "beside", "stage", "full"
PAGE_LEAST, PAGE_MOST, PAGE_SHARE = 408, 470, 0.36       # the panel's width: a share of the workspace, bounded
INSPECTOR_WIDTH = 348
STAGE_LEAST = 340                 # with less than this beside it, the stage gives way
_ANY = 16_777_215                 # Qt's own "no limit" on a widget's size


class Workspace(QWidget):
    arranged = Signal()

    def __init__(self, pages: QStackedWidget, stage: QWidget, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.pages, self.stage = pages, stage
        self._ways: dict[int, str] = {}
        self._row = QBoxLayout(QBoxLayout.Direction.LeftToRight, self)
        self._row.setContentsMargins(0, 0, 0, 0)
        self._row.setSpacing(0)
        self._row.addWidget(pages, 1)
        self._row.addWidget(stage, 1)
        stage.hide()
        pages.currentChanged.connect(lambda _index: self.arrange())

    def set_way(self, page: QWidget, way: str) -> None:
        self._ways[id(page)] = way
        self.arrange()

    def way_of(self, page: QWidget | None) -> str:
        return self._ways.get(id(page), FULL)

    def arrange(self) -> None:
        page, room = self.pages.currentWidget(), self.width()
        way = self.way_of(page)
        side = INSPECTOR_WIDTH if way == STAGE else max(PAGE_LEAST, min(PAGE_MOST, round(room * PAGE_SHARE)))
        fits = room >= side + STAGE_LEAST
        docked = way == STAGE or (way == BESIDE and fits)
        direction = QBoxLayout.Direction.LeftToRight
        if way == STAGE:
            direction = QBoxLayout.Direction.RightToLeft if fits else QBoxLayout.Direction.BottomToTop
        self._row.setDirection(direction)
        self.pages.setMinimumWidth(side if docked and fits else 0)
        self.pages.setMaximumWidth(side if docked and fits else _ANY)
        if self.pages.property("docked") is not docked:
            self.pages.setProperty("docked", docked)
            self.pages.style().unpolish(self.pages)
            self.pages.style().polish(self.pages)
        if hasattr(page, "set_docked"):
            page.set_docked(docked)
        self.stage.setVisible(docked)
        self.arranged.emit()

    def minimumSizeHint(self) -> QSize:
        """What the pages need. Counting the panel's width too would keep the window too wide to ever
        become a narrow one."""
        return self.pages.minimumSizeHint()

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        self.arrange()
