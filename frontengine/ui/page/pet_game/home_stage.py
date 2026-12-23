"""The pet home as a game screen: tabs for the panels and a picture of the home-to-be.

The home overview sits on top of the page like a stage; everything you do to the
home - residents, work, furniture, shop, backpack, goals, inbox and its settings -
lives in tabs underneath. Each tab scrolls by itself, so the overview stays on screen
while you use them.
"""
from __future__ import annotations

from collections.abc import Sequence

from PySide6.QtCore import QRectF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QPainter, QPaintEvent, QResizeEvent
from PySide6.QtWidgets import (
    QBoxLayout, QComboBox, QFrame, QGridLayout, QHBoxLayout, QLabel, QListWidget, QProgressBar, QScrollArea,
    QSizePolicy, QSlider, QTabWidget, QVBoxLayout, QWidget,
)

from frontengine.show.pet_game.captions import NEED_KEYS
from frontengine.show.pet_game.furniture_art import picture
from frontengine.ui.page.flow_layout import FlowLayout
from frontengine.ui.page.layout_kit import SECTION_SPACING
from frontengine.ui.page.wrapping_buttons import WrappingPushButton
from frontengine.utils.multi_language.retranslate import retranslator, tr, translate

# Tab order: what the player does most often first, settings last.
TAB_ORDER = ("pet_home_residents_section", "pet_home_work_section", "pet_home_layout_section",
             "pet_home_shop_section", "pet_home_storage_section", "pet_home_goals_section",
             "pet_home_inbox_section", "pet_home_collection_section", "pet_home_settings_section")
TABS_HEIGHT = 240                 # the least a tab gets; a shorter window scrolls the whole page instead
SPLIT_WIDTH = 620                 # narrower than this, a bar's two halves stand under each other
LOW_NEED = 30


class HomeTabs(QTabWidget):
    """One tab per home panel."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("homeTabs")
        self.setDocumentMode(True)
        self.tabBar().setDrawBase(False)                  # no frame around the row of tabs
        self.setMinimumHeight(TABS_HEIGHT)
        self._keys: list[tuple[str, str]] = []
        retranslator.bind_call(self.retranslate)

    def add_section(self, key: str, fallback: str, *sections: QWidget) -> None:
        holder = QWidget()
        holder.setObjectName("homeTabPage")
        layout = QVBoxLayout(holder)
        layout.setContentsMargins(0, 10, 0, 4)
        layout.setSpacing(SECTION_SPACING)
        for section in sections:
            for combo in section.findChildren(QComboBox):
                combo.setMinimumWidth(100)
                combo.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed)
            for slider in section.findChildren(QSlider):
                slider.setMinimumWidth(80)
            layout.addWidget(section)
        # A tab whose list takes the height that is left needs no slack below it.
        if not any(getattr(grid, "fills", False) for grid in holder.findChildren(QListWidget)):
            layout.addStretch(1)
        area = QScrollArea()
        area.setObjectName("homeTabArea")
        area.setWidgetResizable(True)
        area.setFrameShape(QFrame.Shape.NoFrame)
        area.setWidget(holder)
        holder.setAutoFillBackground(False)               # a scroll area fills both with the window colour
        area.viewport().setAutoFillBackground(False)
        self.addTab(area, translate(key, fallback))
        self._keys.append((key, fallback))

    def sizeHint(self) -> QSize:  # NOSONAR - Qt override name
        """Take what the stage leaves; asking for a whole tab's height would scroll the page instead of the tab."""
        return QSize(super().sizeHint().width(), TABS_HEIGHT)

    def keys(self) -> list[str]:
        return [key for key, _fallback in self._keys]

    def select(self, key: str) -> bool:
        if key not in self.keys():
            return False
        self.setCurrentIndex(self.keys().index(key))
        self.currentWidget().verticalScrollBar().setValue(0)
        return True

    def retranslate(self) -> None:
        for index, (key, fallback) in enumerate(self._keys):
            self.setTabText(index, translate(key, fallback))


class EmptyHome(QWidget):
    """What a new home starts with - bed, table and desk on the floor - shown before there is one."""

    PIECES = (("bed_basic", 4), ("table_basic", 4), ("desk_basic", 3))

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setObjectName("emptyHome")
        self.setFixedHeight(150)

    def paintEvent(self, _event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        cell = 30.0
        gap = cell
        total = sum(width for _name, width in self.PIECES) * cell + gap * (len(self.PIECES) - 1)
        floor = self.height() - 18.0
        mid = self.palette().color(self.palette().ColorRole.Mid)
        painter.fillRect(QRectF(0, floor, self.width(), 3), QColor(mid))
        x = (self.width() - total) / 2
        for name, width in self.PIECES:
            image = picture("warm_home", name)
            if image is not None:
                span = width * cell
                height = span * image.height() / image.width()
                painter.drawImage(QRectF(x, floor - height + 2, span, height), image)
            x += width * cell + gap
        painter.end()


def make_tab_ready(section) -> None:
    """A section shown as a tab already has its title on the tab itself."""
    section.title_label.hide()
    section.set_foldable(False)
    section.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)


class SplitBar(QWidget):
    """Something wide on the left, a few controls on the right; on a narrow page the controls go below."""

    def __init__(self, main: QWidget, controls: Sequence[QWidget]) -> None:
        super().__init__()
        self.setObjectName("inlineActions")
        self._narrow = False
        self._layout = QBoxLayout(QBoxLayout.Direction.LeftToRight, self)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(10)
        self._layout.addWidget(main, 1)
        self.controls = QWidget()
        self.controls.setObjectName("inlineActions")
        row = QHBoxLayout(self.controls)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(10)
        for control in controls:
            row.addWidget(control)
        self._layout.addWidget(self.controls, 0, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

    def resizeEvent(self, event: QResizeEvent) -> None:  # NOSONAR - Qt override name
        super().resizeEvent(event)
        if (event.size().width() < SPLIT_WIDTH) != self._narrow:
            self._narrow = not self._narrow
            QTimer.singleShot(0, self, self._arrange)     # not from inside the layout pass it is part of

    def _arrange(self) -> None:
        self._layout.setDirection(QBoxLayout.Direction.TopToBottom if self._narrow
                                  else QBoxLayout.Direction.LeftToRight)
        side = Qt.AlignmentFlag.AlignLeft if self._narrow else Qt.AlignmentFlag.AlignRight
        self._layout.setAlignment(self.controls, side | Qt.AlignmentFlag.AlignVCenter)


class PendingBar(QWidget):
    """What waits for the player, one small button each; a click asks for the tab where it is settled."""

    chosen = Signal(str)

    def __init__(self) -> None:
        super().__init__()
        self.setObjectName("inlineActions")
        self.items: list[tuple[str, str]] = []
        self.buttons: list[WrappingPushButton] = []
        self.caption = tr(QLabel(), "pet_home_pending", "Waiting for you")
        self.caption.setObjectName("rowDetail")
        self._row = FlowLayout(self, spacing=8, centred=True)
        self._row.addWidget(self.caption)
        self.caption.hide()

    def set_items(self, items: list[tuple[str, str]]) -> None:
        """``(text, tab key)`` pairs; nothing is rebuilt while they stay the same."""
        if items == self.items:
            return
        self.items = list(items)
        for button in self.buttons:
            self._row.removeWidget(button)
            button.hide()
            button.deleteLater()
        self.buttons = []
        for text, key in items:
            button = WrappingPushButton(text.replace("&", "&&"))     # a pet's name may hold one
            button.setObjectName("pendingChip")
            button.clicked.connect(lambda _checked=False, tab=key: self.chosen.emit(tab))
            self._row.addWidget(button)
            button.show()
            self.buttons.append(button)
        self.caption.setVisible(bool(items))
        self.updateGeometry()


class NeedsGrid(QWidget):
    """A resident's needs side by side: the name, the number and a thin bar."""

    COLUMNS = ((720, 6), (330, 3), (0, 2))               # from this width on, so many beside each other

    def __init__(self) -> None:
        super().__init__()
        self.setObjectName("inlineActions")
        self.bars: dict[str, QProgressBar] = {}
        self._values: dict[str, QLabel] = {}
        self._cells: list[QWidget] = []
        self._grid = QGridLayout(self)
        self._grid.setContentsMargins(0, 0, 0, 0)
        self._grid.setHorizontalSpacing(18)
        self._grid.setVerticalSpacing(10)
        for need, key, fallback in NEED_KEYS:
            self._cells.append(self._cell(need, key, fallback))
        self._columns = 0
        self._arrange(3)

    def _cell(self, need: str, key: str, fallback: str) -> QWidget:
        cell = QWidget()
        cell.setObjectName("inlineActions")
        layout = QGridLayout(cell)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setVerticalSpacing(4)
        name = tr(QLabel(), key, fallback)
        value = self._values[need] = QLabel()
        bar = self.bars[need] = QProgressBar()
        bar.setObjectName("needBar")
        bar.setRange(0, 100)
        bar.setTextVisible(False)
        tr(bar, key, fallback, "setAccessibleName")
        layout.addWidget(name, 0, 0)
        layout.addWidget(value, 0, 1, Qt.AlignmentFlag.AlignRight)
        layout.addWidget(bar, 1, 0, 1, 2)
        layout.setColumnStretch(0, 1)
        return cell

    def set_needs(self, needs: dict[str, int]) -> None:
        for need, bar in self.bars.items():
            value = needs[need]
            if bar.value() == value and self._values[need].text():
                continue
            bar.setValue(value)
            self._values[need].setText(str(value))
            low = value <= LOW_NEED
            if bar.property("low") != low:
                bar.setProperty("low", low)
                bar.style().unpolish(bar)
                bar.style().polish(bar)

    def resizeEvent(self, event: QResizeEvent) -> None:  # NOSONAR - Qt override name
        super().resizeEvent(event)
        columns = next(count for width, count in self.COLUMNS if event.size().width() >= width)
        if columns != self._columns:
            QTimer.singleShot(0, self, lambda: self._arrange(columns))

    def _arrange(self, columns: int) -> None:
        if columns == self._columns:
            return
        self._columns = columns
        for index, cell in enumerate(self._cells):
            self._grid.removeWidget(cell)
            self._grid.addWidget(cell, index // columns, index % columns)
        for column in range(6):
            self._grid.setColumnStretch(column, int(column < columns))
