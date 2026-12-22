"""One setting on the Settings page: what it is, a line saying what it does, and its control."""
from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtCore import QEvent, QRectF, QSize, Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QCheckBox, QComboBox, QHBoxLayout, QLabel, QToolButton, QVBoxLayout, QWidget

from frontengine.ui.style.glass import colors_of, set_hand
from frontengine.ui.style.nav_icons import icon
from frontengine.ui.style.tokens import RADIUS_SMALL
from frontengine.utils.multi_language.retranslate import translate

if TYPE_CHECKING:
    from frontengine.ui.main_ui import FrontEngineMainUI
    from frontengine.ui.menu.settings_entries import SettingsEntry

CHOICE_WIDTH = 200                     # drop-downs in one column, whatever they hold
SIDE = 10                              # the room its highlight has left and right of the text


class SettingRow(QWidget):
    """A click anywhere on it does what its control does; the control is what the keyboard reaches."""

    def __init__(self, ui: "FrontEngineMainUI", entry: "SettingsEntry", first: bool, parent: QWidget | None = None):
        super().__init__(parent)
        self.setObjectName("settingRow")
        self.ui, self.entry, self._first, self._hovered = ui, entry, first, False
        row = QHBoxLayout(self)
        row.setContentsMargins(SIDE, 9, SIDE, 9)
        row.setSpacing(16)
        texts = QVBoxLayout()
        texts.setSpacing(1)
        self.title, self.note, self.state = QLabel(), QLabel(), QLabel()
        self.title.setObjectName("rowTitle")
        for label in (self.note, self.state):
            label.setObjectName("rowDetail")
        for label in (self.title, self.note):
            label.setWordWrap(True)
            texts.addWidget(label)
        row.addLayout(texts, 1)
        row.addWidget(self.state)
        self.switch = self.choice = self.open_button = None
        if entry.toggle is not None:
            self.switch = QCheckBox()
            self.switch.clicked.connect(self.activate)
        elif entry.choice is not None:
            self.choice = QComboBox()
            self.choice.setFixedWidth(CHOICE_WIDTH)
            self.choice.activated.connect(self._choose)
        else:
            self.open_button = QToolButton()
            self.open_button.setObjectName("rowAction")
            self.open_button.setFixedSize(30, 30)
            self.open_button.setIconSize(QSize(16, 16))
            self.open_button.clicked.connect(self.activate)
        self.control = self.switch or self.choice or self.open_button
        row.addWidget(self.control, 0, Qt.AlignmentFlag.AlignVCenter)
        if self.choice is None:
            set_hand(self)
        self.refresh()

    @property
    def action(self):
        """The menu's own action for this setting, or None for one of several values."""
        return self.ui.settings_actions.get(self.entry.name)

    def activate(self) -> None:
        if self.action is not None and self.action.isEnabled():
            self.action.trigger()

    def _choose(self, index: int) -> None:
        value = self.choice.itemData(index)
        if value != self.entry.choice.current(self.ui):
            self.entry.choice.choose(self.ui, value)

    def refresh(self) -> None:
        """Texts in the current language, and the setting as it stands now."""
        entry = self.entry
        title = translate(entry.key, entry.fallback).rstrip(" .…⋯")
        usable = self.choice is not None or (self.action is not None and self.action.isEnabled())
        self.title.setText(title)
        self.note.setText(translate(entry.note_key, entry.note))
        self.control.setAccessibleName(title)
        self.control.setEnabled(usable)
        if not usable:
            self.state.setText(translate("settings_state_unavailable", "Not available here"))
        else:
            self.state.setText(entry.state(self.ui) if entry.state is not None else "")
        self.state.setVisible(bool(self.state.text()))
        if self.switch is not None:
            self.switch.setChecked(self.action is not None and self.action.isChecked())
        if self.choice is not None:
            self._fill_choice()
        if self.open_button is not None:
            self.open_button.setIcon(icon("chevron-right", colors_of(self)["muted"]))

    def _fill_choice(self) -> None:
        options, current = self.entry.choice.options(self.ui), self.entry.choice.current(self.ui)
        shown = [(self.choice.itemData(index), self.choice.itemText(index)) for index in range(self.choice.count())]
        if options != shown:
            self.choice.clear()
            for value, label in options:
                self.choice.addItem(label, value)
        self.choice.setCurrentIndex(self.choice.findData(current))

    # ----- how it looks ------------------------------------------------------------------

    def mouseReleaseEvent(self, event) -> None:
        if self.choice is None and event.button() == Qt.MouseButton.LeftButton \
                and self.rect().contains(event.position().toPoint()):
            self.activate()
        super().mouseReleaseEvent(event)

    def event(self, event) -> bool:
        if event.type() in (QEvent.Type.Enter, QEvent.Type.Leave):
            self._hovered = event.type() == QEvent.Type.Enter
            self.update()
        elif event.type() == QEvent.Type.PaletteChange and getattr(self, "control", None) is not None:
            self.refresh()
        return super().event(event)

    def paintEvent(self, event) -> None:
        painter, colors, area = QPainter(self), colors_of(self), QRectF(self.rect())
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        if not self._first:
            painter.setPen(QPen(QColor(colors["well_edge"]), 1))
            painter.drawLine(int(area.left()) + SIDE, 0, int(area.right()) - SIDE, 0)
        if self._hovered and self.choice is None and self.control.isEnabled():
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(colors["glass_hover"]))
            painter.drawRoundedRect(area.adjusted(0, 2, 0, -1), RADIUS_SMALL, RADIUS_SMALL)
