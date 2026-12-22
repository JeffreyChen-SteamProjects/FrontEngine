"""The text page's section for text that is read from a file on this computer."""
from __future__ import annotations

from PySide6.QtCore import QObject, Signal
from PySide6.QtWidgets import QComboBox, QFileDialog, QLabel, QLineEdit, QPushButton, QSpinBox, QWidget

from frontengine.ui.page.layout_kit import Section
from frontengine.ui.runtime_lifetime import owned_action
from frontengine.utils.multi_language.retranslate import tr, translate
from frontengine.utils.text_source.local_file_source import LocalFileTextSource

PREVIEW_LENGTH = 256


class FileSourceControls(QObject):
    """Which file, which field of it and how often, with what is read from it just now."""

    changed = Signal()

    def __init__(self, page: QWidget, section: Section, lifetime) -> None:
        super().__init__(page)
        self.lifetime, self.section, self._preview = lifetime, section, None
        self.path_edit = QLineEdit()
        self.choose_button = tr(QPushButton(), "text_file_choose")
        self.field_combo = QComboBox()
        self.field_combo.setEditable(True)
        self.interval_spin = QSpinBox()
        self.interval_spin.setRange(1, 3600)
        self.status = QLabel()
        self.status.setWordWrap(True)
        section.add_row("text_file_path", self.path_edit)
        section.add_inline(self.choose_button)
        section.add_row("text_file_field", self.field_combo)
        section.add_row("text_file_interval", self.interval_spin)
        section.add_widget(self.status)
        self.choose_button.clicked.connect(self.choose)
        self.path_edit.editingFinished.connect(self._edited)
        self.field_combo.currentTextChanged.connect(self._edited)
        self.interval_spin.valueChanged.connect(self._edited)

    def source(self) -> LocalFileTextSource:
        return LocalFileTextSource(self.path_edit.text(), self.field_combo.currentText(),
                                   self.interval_spin.value() * 1000, lifetime=self.lifetime)

    @owned_action
    def choose(self) -> None:
        path, _ = self.lifetime.after_dialog(QFileDialog.getOpenFileName(
            self.parent(), translate("text_file_choose", "Choose file"), "", "Data (*.txt *.json *.csv)"))
        if path:
            self.path_edit.setText(path)
            self.field_combo.setCurrentText("")
            self._edited()

    @owned_action
    def _edited(self, *_args) -> None:
        self.restart()
        self.changed.emit()

    # ----- what is read just now -----------------------------------------------------------

    def show(self, wanted: bool) -> None:
        self.section.setVisible(wanted)
        self.restart() if wanted else self.stop()

    @owned_action
    def restart(self) -> None:
        self.stop()
        if self.section.isHidden():
            return
        self._preview = self.source()
        self._preview.setParent(self)
        self._preview.result_changed.connect(self._read)
        self.status.setText(self._preview.text())
        self._preview.start()

    def stop(self) -> None:
        """Release polling and ignore any pending read."""
        if self._preview is not None:
            self._preview.stop()
            self._preview.deleteLater()
            self._preview = None

    def _read(self, result) -> None:
        if result.status != "ready":
            self.status.setText(self._preview.text())
            return
        self.status.setText(translate("text_file_ready", "Ready") + "\n" + result.value[:PREVIEW_LENGTH])
        selected = self.field_combo.currentText()
        self.field_combo.blockSignals(True)
        self.field_combo.clear()
        self.field_combo.addItems(["", *result.fields])
        self.field_combo.setCurrentText(selected)
        self.field_combo.blockSignals(False)

    # ----- presets -------------------------------------------------------------------------

    def get_state(self) -> dict:
        return {"text_file": self.path_edit.text(), "text_file_field": self.field_combo.currentText(),
                "text_file_interval": self.interval_spin.value()}

    def set_state(self, state: dict) -> None:
        if "text_file" in state:
            self.path_edit.setText(str(state["text_file"]))
        if "text_file_field" in state:
            self.field_combo.setCurrentText(str(state["text_file_field"]))
        if "text_file_interval" in state:
            try:
                self.interval_spin.setValue(int(state["text_file_interval"]))
            except (ValueError, TypeError, OverflowError):
                self.interval_spin.setValue(1)
        self.restart()
