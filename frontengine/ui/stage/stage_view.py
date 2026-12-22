"""The stage with what belongs to it: one tab per screen above, the overlays on it listed below.

There is one stage in the window. Beside a page it shows what the page's settings do; on its
own page it stands next to the inspector (``inspector.py``), which follows ``selection_changed``.
"""
from __future__ import annotations

from typing import Callable, Optional

from PySide6.QtCore import QEvent, QPoint, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QButtonGroup, QFrame, QHBoxLayout, QLabel, QPushButton, QScrollArea, QVBoxLayout, QWidget

from frontengine.ui.page.control_center.overlay_entries import OverlayEntry
from frontengine.ui.page.overlay_list import OverlayList
from frontengine.ui.stage.canvas import StageCanvas
from frontengine.ui.stage.layer import Layer, Stack, layers_of
from frontengine.ui.stage.wallpaper import Wallpaper
from frontengine.utils.multi_language.retranslate import retranslator, tr, translate

SHORT = 460                      # a stage lower than this gives the list's room to the miniature
LIST_SHARE = 0.36                # of the height for the list, or more where the miniature leaves it


class StageView(QWidget):
    selection_changed = Signal(object)          # the selected Layer, or None
    layer_opened = Signal(object)               # double-clicked
    layer_moved = Signal(object)
    file_dropped = Signal(str, QPoint)
    page_requested = Signal(str)
    changed = Signal()                          # something was hidden, closed or muted from the list

    def __init__(self, entries: Callable[[], list[OverlayEntry]], suffixes: tuple[str, ...] = (),
                 parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setObjectName("stageView")
        self._entries = entries
        self.stack = Stack()
        self.wallpaper = Wallpaper()
        self.selected: Optional[Layer] = None
        self.canvas = StageCanvas(self._sorted_layers)
        self.canvas.suffixes = suffixes
        self.canvas.picked.connect(self.select)
        self.canvas.opened.connect(self.layer_opened)
        self.canvas.moved.connect(self.layer_moved)
        self.canvas.dropped.connect(self.file_dropped)
        self._column = QVBoxLayout(self)
        self._column.setContentsMargins(20, 14, 20, 14)
        self._column.setSpacing(10)
        self._build_tabs()
        self._column.addWidget(self.canvas, 100000)
        self._build_list()
        self._column.addStretch(1000)                         # what neither of them needs stays below
        app = QGuiApplication.instance()
        for signal in (app.screenAdded, app.screenRemoved, app.primaryScreenChanged):
            signal.connect(self._screens_changed)
        retranslator.bind_call(self._name_tabs)
        self._fill_tabs()

    def _build_tabs(self) -> None:
        row = QHBoxLayout()
        row.setSpacing(6)
        self._tab_row = QHBoxLayout()
        self._tab_row.setSpacing(4)
        self.tabs: list[QPushButton] = []
        self._tab_group = QButtonGroup(self)
        self._tab_group.idClicked.connect(self._show_screen)
        self.hint = tr(QLabel(), "stage_hint", "Drag to move it. Pull a corner to resize it.")
        self.hint.setObjectName("stageHint")
        self.hint.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.hint.setWordWrap(True)
        row.addLayout(self._tab_row)
        row.addWidget(self.hint, 1)
        self._column.addLayout(row)

    def _build_list(self) -> None:
        self.list_title = tr(QLabel(), "stage_layers", "On the desktop, the topmost first")
        self.list_title.setObjectName("sectionHeader")
        self.overlays = OverlayList(self._listed, selectable=True)
        self.overlays.row_selected.connect(self._select_entry)
        self.overlays.changed.connect(self._list_changed)
        self.overlays.page_requested.connect(self.page_requested)
        self.overlays.count_changed.connect(lambda _count: QTimer.singleShot(0, self, self._fit))
        holder = QWidget()
        holder.setObjectName("stageLayers")
        column = QVBoxLayout(holder)
        column.setContentsMargins(0, 0, 0, 0)
        column.addWidget(self.overlays)
        column.addStretch(1)
        self.list_area = QScrollArea()
        self.list_area.setWidgetResizable(True)
        self.list_area.setFrameShape(QFrame.Shape.NoFrame)
        self.list_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.list_area.setWidget(holder)
        holder.setAutoFillBackground(False)
        self.list_area.viewport().setAutoFillBackground(False)
        self._column.addWidget(self.list_title)
        self._column.addWidget(self.list_area)

    # ----- which overlays ------------------------------------------------------------------

    def _sorted_layers(self) -> list[Layer]:
        return self.stack.sort(layers_of(self._entries()))

    def _listed(self) -> list[OverlayEntry]:
        """The entries, the topmost first; what is only heard comes last."""
        entries = self._entries()
        height = {id(layer.widget): place for place, layer in enumerate(self.stack.sort(layers_of(entries)), 1)}
        return sorted(entries, key=lambda entry: -max(height.get(id(widget), 0) for widget in entry.widgets))

    def refresh(self) -> None:
        self.canvas.refresh()
        self.overlays.refresh()
        if self.selected is not None and self.selected not in self.canvas.layers:
            self.select(None)

    def select(self, layer: Optional[Layer]) -> None:
        """Show this one as selected everywhere; None for none."""
        if layer is not None and not layer.alive:
            layer = None
        changed = layer != self.selected
        self.selected = layer
        self.canvas.select(layer)
        self.overlays.select(layer.entry.identity if layer is not None else None)
        if changed:
            self.selection_changed.emit(layer)

    def select_widget(self, widget: QWidget) -> None:
        """Select an overlay that was just put on screen, on the screen it is on."""
        self.canvas.refresh()
        layer = next((layer for layer in self.canvas.layers if layer.widget is widget), None)
        if layer is not None:
            self.show_screen_of(layer)
            self.select(layer)
            self.overlays.refresh()

    def bring_to_front(self) -> None:
        if self.selected is not None and self.selected.alive:
            self.stack.raise_layer(self.selected)
            self.refresh()

    def _select_entry(self, entry: OverlayEntry) -> None:
        layer = next((layer for layer in self.canvas.layers if layer.widget in entry.widgets), None)
        if layer is not None:
            self.show_screen_of(layer)
        self.select(layer)

    def _list_changed(self) -> None:
        self.canvas.refresh()
        QTimer.singleShot(0, self, self.refresh)             # after a closing one is gone
        self.changed.emit()

    # ----- screens -------------------------------------------------------------------------

    def _screens_changed(self, *_args) -> None:
        # After Qt has finished: the screen that went away is still in the list during its own signal.
        QTimer.singleShot(0, self, self._fill_tabs)

    def _fill_tabs(self) -> None:
        for tab in self.tabs:
            self._tab_group.removeButton(tab)
            self._tab_row.removeWidget(tab)
            tab.hide()
            tab.deleteLater()
        self.tabs = []
        screens = QGuiApplication.screens()
        for number, _screen in enumerate(screens):
            tab = QPushButton()
            tab.setObjectName("screenTab")
            tab.setCheckable(True)
            self._tab_group.addButton(tab, number)
            self._tab_row.addWidget(tab)
            self.tabs.append(tab)
        self.canvas.show_screen(self.canvas.screen_shown)      # the main one if the one on show is gone
        self.tabs[screens.index(self.canvas.screen_shown)].setChecked(True)
        self._name_tabs()

    def _name_tabs(self) -> None:
        screens, primary = QGuiApplication.screens(), QGuiApplication.primaryScreen()
        for number, (tab, screen) in enumerate(zip(self.tabs, screens), 1):
            key, fallback = ("stage_screen_main", "Screen {number} (main)") if screen is primary \
                else ("target_monitor_number", "Screen {number}")
            tab.setText(translate(key, fallback).format(number=number))
            size = screen.size() * screen.devicePixelRatio()
            tab.setToolTip(f"{screen.name()}  {size.width()} × {size.height()}")

    def _show_screen(self, number: int) -> None:
        screens = QGuiApplication.screens()
        if number < len(screens):
            self.canvas.show_screen(screens[number])
            self._fit()

    def show_screen_of(self, layer: Layer) -> None:
        screens, screen = QGuiApplication.screens(), layer.screen
        if layer.rect.intersects(self.canvas.screen_shown.geometry()) or screen not in screens:
            return
        self.canvas.show_screen(screen)
        self._fit()
        self.tabs[screens.index(screen)].setChecked(True)

    # ----- how it looks --------------------------------------------------------------------

    def show_wallpaper(self, used: bool) -> None:
        self.wallpaper.set_used(used)
        self.canvas.set_wallpaper(self.wallpaper.image)

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self._look_at_wallpaper()

    def _look_at_wallpaper(self) -> None:
        if self.wallpaper.refresh():
            self.canvas.set_wallpaper(self.wallpaper.image)

    def changeEvent(self, event) -> None:
        super().changeEvent(event)
        # Coming back to the window is when a changed wallpaper is noticed.
        if event.type() == QEvent.Type.ActivationChange and self.isActiveWindow() and self.isVisible():
            self._look_at_wallpaper()

    def _fit(self) -> None:
        """The miniature as large as it gets, then the list; in a low window only the miniature."""
        margins = self._column.contentsMargins()
        width = self.width() - margins.left() - margins.right()
        wanted = self.canvas.height_for(max(1, width))
        self.canvas.setMaximumHeight(max(self.canvas.minimumHeight(), wanted))
        shown = self.height() >= SHORT
        self.list_title.setVisible(shown)
        self.list_area.setVisible(shown)
        if not shown:
            return
        rows = self.overlays.rows
        height = sum(row.sizeHint().height() for row in rows) + self.overlays.layout().spacing() * max(0, len(rows) - 1)
        if not rows:
            height = self.overlays.empty_label.heightForWidth(max(1, width))
        above = self.canvas.y() + self.list_title.sizeHint().height() + margins.bottom()
        rest = self.height() - above - wanted - 2 * self._column.spacing()
        self.list_area.setFixedHeight(max(1, min(height + 2, max(round(self.height() * LIST_SHARE), rest))))

    def minimumSizeHint(self) -> QSize:
        """Without the list, which goes first when the window gets low."""
        margins, least = self._column.contentsMargins(), self.canvas.minimumSize()
        return QSize(least.width() + margins.left() + margins.right(),
                     least.height() + self.tabs[0].sizeHint().height() + self._column.spacing()
                     + margins.top() + margins.bottom())

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        QTimer.singleShot(0, self, self._fit)                # after this layout pass, not inside it
