"""A slider that says what it is set to, with its unit."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QSlider, QWidget


class ValueSlider(QSlider):
    """``value_label`` follows the slider; pass both to ``Section.add_slider_row``."""

    def __init__(self, low: int, high: int, value: int, unit: str = "%", parent: QWidget | None = None) -> None:
        super().__init__(Qt.Orientation.Horizontal, parent)
        self._unit = unit
        self.value_label = QLabel()
        self.setRange(low, high)
        self.valueChanged.connect(self._say)
        self.setValue(value)
        self._say(self.value())

    def _say(self, value: int) -> None:
        self.value_label.setText(f"{value}{self._unit}")
