"""What can be changed about the overlay selected on the stage."""
from __future__ import annotations

from typing import Optional

from PySide6.QtCore import QRectF, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QAbstractButton, QCheckBox, QGridLayout, QHBoxLayout, QPushButton, QVBoxLayout, QWidget

from frontengine.ui.page.kind_mark import KindMark
from frontengine.ui.page.layout_kit import ContentSection, Section
from frontengine.ui.page.overlay_list import OPACITY_LOWEST, ElidedLabel
from frontengine.ui.page.value_slider import ValueSlider
from frontengine.ui.stage.layer import ALONG, Layer, natural_size
from frontengine.ui.style.panels import colors_of, set_hand
from frontengine.utils.multi_language.retranslate import retranslator, tr, translate

PLACES = {(-1, -1): ("text_align_topleft", "Top left"), (0, -1): ("stage_top", "Top"),
          (1, -1): ("text_align_topright", "Top right"), (-1, 0): ("stage_left", "Left"),
          (0, 0): ("text_align_center", "Centre"), (1, 0): ("stage_right", "Right"),
          (-1, 1): ("text_align_bottomleft", "Bottom left"), (0, 1): ("stage_bottom", "Bottom"),
          (1, 1): ("text_align_bottomright", "Bottom right")}


class PlaceButton(QAbstractButton):
    """A small screen with a block where the overlay would go."""

    def __init__(self, across: int, down: int) -> None:
        super().__init__()
        self.across, self.down = across, down
        self.setFixedSize(44, 28)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        set_hand(self)
        retranslator.bind(self, *PLACES[(across, down)], setter="setToolTip")
        retranslator.bind(self, *PLACES[(across, down)], setter="setAccessibleName")

    def paintEvent(self, event) -> None:
        painter, colors, area = QPainter(self), colors_of(self), QRectF(self.rect()).adjusted(1, 1, -1, -1)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setPen(QPen(QColor(colors["accent_line" if self.hasFocus() else "well_edge"]), 1.5))
        painter.setBrush(QColor(colors["hover" if self.underMouse() and self.isEnabled() else "well"]))
        painter.drawRoundedRect(area, 4, 4)
        block, inner = QSize(12, 8), area.adjusted(4, 4, -4, -4)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(colors["text" if self.isEnabled() else "border"]))
        painter.drawRoundedRect(QRectF(inner.x() + (inner.width() - block.width()) * ALONG[self.across],
                                       inner.y() + (inner.height() - block.height()) * ALONG[self.down],
                                       block.width(), block.height()), 1.5, 1.5)

    def enterEvent(self, event) -> None:
        super().enterEvent(event)
        self.update()

    def leaveEvent(self, event) -> None:
        super().leaveEvent(event)
        self.update()


class LayerInspector(QWidget):
    """Follows one layer; everything here acts on the overlay itself, not on the page that made it."""

    changed = Signal()                       # it moved, was hidden or closed: the stage looks again
    page_requested = Signal(str)
    front_requested = Signal()
    deselected = Signal()

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setObjectName("pageColumn")
        self.layer: Optional[Layer] = None
        self._loading = False
        column = QVBoxLayout(self)
        column.setContentsMargins(0, 0, 0, 0)
        column.setSpacing(0)
        self.sections: list[QWidget] = []
        self._build_head(column)
        self._build_look(column)
        self._build_place(column)
        self._build_actions(column)
        self._timer = QTimer(self)
        self._timer.setInterval(500)
        self._timer.timeout.connect(self.refresh)
        retranslator.bind_call(self.refresh)

    def _add(self, column: QVBoxLayout, section: QWidget) -> QWidget:
        section.set_docked(True)
        section.set_foldable(False)
        self.sections.append(section)
        column.addWidget(section)
        return section

    def _build_head(self, column: QVBoxLayout) -> None:
        row = QHBoxLayout()
        row.setContentsMargins(0, 18, 0, 16)
        row.setSpacing(12)
        self.mark = KindMark(34)
        self.name, self.facts = ElidedLabel(), ElidedLabel()
        self.name.setObjectName("rowTitle")
        self.facts.setObjectName("rowDetail")
        texts = QVBoxLayout()
        texts.setSpacing(0)
        texts.addWidget(self.name)
        texts.addWidget(self.facts)
        row.addWidget(self.mark)
        row.addLayout(texts, 1)
        column.addLayout(row)

    def _build_look(self, column: QVBoxLayout) -> None:
        self.look = self._add(column, Section(""))
        self.opacity = self._slider("Opacity", "Opacity", OPACITY_LOWEST, 100, self._set_opacity)
        self.volume = self._slider("Volume", "Volume", 0, 100, self._set_volume)
        self.speed = self._slider("Play rate", "Speed", 10, 300, self._set_speed)

    def _slider(self, key: str, fallback: str, lowest: int, highest: int, change) -> ValueSlider:
        slider = ValueSlider(lowest, highest, highest)
        slider.valueChanged.connect(lambda value: None if self._loading or self.layer is None else change(value))
        self.look.add_slider_row(key, slider, slider.value_label, fallback)
        slider.setMinimumWidth(120)
        return slider

    def _build_place(self, column: QVBoxLayout) -> None:
        self.place = self._add(column, ContentSection("stage_place", "Place on the screen"))
        grid_holder = QWidget()
        grid_holder.setObjectName("inlineActions")
        grid = QGridLayout(grid_holder)
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setSpacing(5)
        self.places: dict[tuple[int, int], PlaceButton] = {}
        for across, down in PLACES:
            button = self.places[(across, down)] = PlaceButton(across, down)
            button.clicked.connect(lambda _checked=False, where=(across, down): self._do(
                lambda layer: layer.align(*where)))
            grid.addWidget(button, down + 1, across + 1)
        grid.setColumnStretch(3, 1)
        self.place.add_widget(grid_holder)
        self.fill_button = tr(QPushButton(), "fullscreen_checkbox_label", "Fill the screen")
        self.fill_button.clicked.connect(lambda: self._do(lambda layer: layer.fill_screen()))
        self.size_button = tr(QPushButton(), "stage_own_size", "Its own size")
        self.size_button.clicked.connect(lambda: self._do(lambda layer: layer.restore_size()))
        self.place.add_inline(self.fill_button, self.size_button)
        self.behind = tr(QCheckBox(), "Show on bottom", "Behind other windows")
        self.behind.toggled.connect(lambda on: self._switch(lambda layer: layer.set_behind(on)))
        self.mouse = tr(QCheckBox(), "stage_takes_mouse", "The mouse can click and drag it")
        self.mouse.toggled.connect(lambda on: self._switch(lambda layer: layer.set_takes_mouse(on)))
        self.place.add_widget(self.behind)
        self.place.add_widget(self.mouse)

    def _build_actions(self, column: QVBoxLayout) -> None:
        actions = self._add(column, ContentSection(""))
        self.front_button = tr(QPushButton(), "stage_to_front", "Bring to the front")
        self.front_button.clicked.connect(self.front_requested)
        self.show_button = QPushButton()
        self.show_button.clicked.connect(self._show_or_hide)
        self.page_button = tr(QPushButton(), "overlay_row_page", "Open its page")
        self.page_button.clicked.connect(lambda: self.page_requested.emit(self.layer.entry.kind.page))
        self.close_button = tr(QPushButton(), "overlay_row_close", "Close")
        self.close_button.setProperty("tone", "danger")
        self.close_button.clicked.connect(self._close)
        self.done_button = tr(QPushButton(), "stage_done", "Done")
        self.done_button.clicked.connect(self.deselected)
        actions.add_inline(self.front_button, self.show_button, self.page_button)
        actions.add_inline(self.close_button, self.done_button)

    # ----- following the layer -------------------------------------------------------------

    def show_layer(self, layer: Optional[Layer]) -> None:
        self.layer = layer
        self.setVisible(layer is not None)
        if layer is None:
            self._timer.stop()
            return
        self.mark.set_picture(layer.entry.kind.icon)
        self.refresh()
        self._timer.start()

    def refresh(self) -> None:
        """Follow what the stage, a hotkey or the overlay itself changed."""
        layer = self.layer
        if layer is None or not layer.alive:
            return
        entry, widget = layer.entry, layer.widget
        self.name.set_full_text(entry.title)
        self.facts.set_full_text(self._facts(layer))
        self._loading = True
        try:
            self._load(self.opacity, entry.opacity)
            self._load(self.volume, _percent(widget, "volume") if entry.can_mute else None)
            self._load(self.speed, _speed(widget))
            self.look.setVisible(any(value is not None for value in (
                entry.opacity, _percent(widget, "volume") if entry.can_mute else None, _speed(widget))))
            self.behind.setChecked(layer.behind)
            self.mouse.setChecked(layer.takes_mouse)
        finally:
            self._loading = False
        for button in self.places.values():
            button.setEnabled(layer.movable)
        self.fill_button.setEnabled(layer.resizable and not layer.fills_screen)
        self.size_button.setEnabled(layer.resizable and natural_size(widget) is not None)
        self.place.setVisible(layer.movable or layer.restackable)
        self.behind.setVisible(layer.restackable)
        self.mouse.setVisible(layer.restackable)
        self.front_button.setVisible(entry.kind.stop is None)
        self.page_button.setVisible(bool(entry.kind.page))
        key = ("overlay_row_hide", "Hide") if entry.visible else ("overlay_row_show", "Show")
        self.show_button.setText(translate(*key))

    def _load(self, slider: ValueSlider, value: Optional[int]) -> None:
        self.look.set_row_visible(slider, value is not None)
        if value is not None and not slider.isSliderDown():
            slider.setValue(value)

    @staticmethod
    def _facts(layer: Layer) -> str:
        """What kind it is and how large, in the pixels of its own screen."""
        ratio = layer.widget.devicePixelRatioF()
        size = layer.rect.size() * ratio
        return f"{layer.entry.label}  {size.width()} × {size.height()}"

    # ----- what it does --------------------------------------------------------------------

    def _do(self, action) -> None:
        if self.layer is not None and self.layer.alive:
            action(self.layer)
            self.refresh()
            self.changed.emit()

    def _switch(self, action) -> None:
        if not self._loading:
            self._do(action)

    def _set_opacity(self, percent: int) -> None:
        self.layer.entry.set_opacity(percent)

    def _set_volume(self, percent: int) -> None:
        widget = self.layer.widget
        rate = getattr(widget, "play_rate", None)
        if rate is None:
            widget.set_player_variable(volume=percent / 100)
        else:
            widget.set_player_variable(play_rate=rate, volume=percent / 100)

    def _set_speed(self, percent: int) -> None:
        widget = self.layer.widget
        if hasattr(widget, "set_gif_variable"):
            widget.set_gif_variable(speed=percent)
        else:
            widget.set_player_variable(play_rate=percent / 100, volume=widget.volume)

    def _show_or_hide(self) -> None:
        self._do(lambda layer: layer.entry.set_visible(not layer.entry.visible))

    def _close(self) -> None:
        layer = self.layer
        if layer is not None and layer.alive:
            layer.entry.close()
            self.changed.emit()


def _percent(widget: QWidget, name: str) -> Optional[int]:
    value = getattr(widget, name, None)
    if not hasattr(widget, "set_player_variable") or isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return round(value * 100)


def _speed(widget: QWidget) -> Optional[int]:
    """In percent of its own speed: a video's play rate or an animation's speed."""
    if hasattr(widget, "set_gif_variable"):
        return round(widget.speed)
    return _percent(widget, "play_rate")
