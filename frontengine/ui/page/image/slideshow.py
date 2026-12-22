"""The slideshow part of the image page: a folder whose pictures take turns."""
from __future__ import annotations

from pathlib import Path
from random import SystemRandom
from typing import Optional

from PySide6.QtCore import QObject, QTimer, Signal
from PySide6.QtWidgets import QCheckBox, QComboBox, QFileDialog, QPushButton, QWidget

from frontengine.ui.page.layout_kit import Section
from frontengine.ui.page.utils import apply_checkbox_state, list_media_files
from frontengine.ui.runtime_lifetime import owned_action, owned_callback
from frontengine.utils.multi_language.retranslate import retranslator, tr, translate

EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp", ".bmp")
SECONDS = ("3", "5", "10", "15", "30", "60")


class Slideshow(QObject):
    """Its controls, and the turn-taking on the pictures it was given."""

    changed = Signal()                       # switched on or off, or another folder

    def __init__(self, page: QWidget, lifetime) -> None:
        super().__init__(page)
        self.lifetime = lifetime
        self._folder: Optional[str] = None
        self.paths: list[str] = []
        self.widgets: list[QWidget] = []
        self._index = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.advance)
        self.switch = tr(QCheckBox(), "slideshow_label", "Show the pictures of a folder in turn")
        self.switch.toggled.connect(self._switched)
        self.folder_button = QPushButton()
        self.folder_button.clicked.connect(self.choose_folder)
        self.interval_combobox = QComboBox()
        self.interval_combobox.addItems(SECONDS)
        self.interval_combobox.setCurrentText("5")
        self.interval_combobox.currentIndexChanged.connect(self._interval_changed)
        self.shuffle_checkbox = tr(QCheckBox(), "slideshow_shuffle", "Shuffle")
        self.recursive_checkbox = tr(QCheckBox(), "slideshow_recursive", "Include subfolders")
        retranslator.bind_call(self._show_folder)
        self._show_folder()

    def add_to(self, section: Section) -> None:
        section.add_inline(self.switch)
        section.add_row("slideshow_folder_label", self.folder_button, "Folder")
        section.add_row("slideshow_interval_label", self.interval_combobox, "Seconds per picture")
        self._orders = section.add_inline(self.shuffle_checkbox, self.recursive_checkbox)
        self._section = section
        self._switched(self.switch.isChecked())

    @owned_callback
    def _switched(self, on: bool) -> None:
        for row in (self.folder_button, self.interval_combobox, self._orders):
            self._section.set_row_visible(row, on)
        self.changed.emit()

    # ----- the folder ----------------------------------------------------------------------

    @property
    def folder(self) -> Optional[str]:
        return self._folder

    @folder.setter
    def folder(self, path: Optional[str]) -> None:
        self._folder = path or None
        self._show_folder()
        self.changed.emit()

    def _show_folder(self) -> None:
        name = Path(self._folder).name or self._folder if self._folder else ""
        self.folder_button.setText(name.replace("&", "&&") or translate("slideshow_choose_folder", "Choose a folder..."))
        self.folder_button.setToolTip(self._folder or "")

    @owned_action
    def choose_folder(self) -> None:
        folder = self.lifetime.after_dialog(QFileDialog.getExistingDirectory(
            self.parent(), translate("slideshow_choose_folder", "Choose a folder..."), self._folder or ""))
        if folder:
            self.folder = folder

    def find(self) -> list[str]:
        """The folder's pictures; reads it, changes nothing."""
        if not self._folder:
            return []
        return list_media_files(self._folder, EXTENSIONS, recursive=self.recursive_checkbox.isChecked())

    # ----- taking turns --------------------------------------------------------------------

    def prime(self) -> Optional[str]:
        """Read the folder again and return its first picture; None when it holds none."""
        paths = self.find()
        if not paths:
            return None
        if self.shuffle_checkbox.isChecked():
            SystemRandom().shuffle(paths)
        self.paths, self._index = paths, 0
        return paths[0]

    def run(self, widgets: list[QWidget]) -> None:
        self.widgets.extend(widgets)
        self.timer.start(self._interval_ms())

    @owned_action
    def advance(self) -> None:
        """The next picture, on every overlay of the slideshow that is still there."""
        if not self.paths:
            self.timer.stop()
            return
        self._index = (self._index + 1) % len(self.paths)
        for widget in self.widgets[:]:
            try:
                widget.set_image_path(self.paths[self._index])
            except RuntimeError:                       # closed and deleted since the last turn
                self.widgets.remove(widget)
        if not self.widgets:
            self.timer.stop()

    def _interval_ms(self) -> int:
        return int(self.interval_combobox.currentText()) * 1000

    @owned_action
    def _interval_changed(self, _index: int) -> None:
        if self.timer.isActive():
            self.timer.start(self._interval_ms())

    # ----- presets -------------------------------------------------------------------------

    def _switches(self) -> tuple:
        return ((self.switch, "slideshow"), (self.shuffle_checkbox, "slideshow_shuffle"),
                (self.recursive_checkbox, "slideshow_recursive"))

    def get_state(self) -> dict:
        return {"slideshow_folder": self._folder or "", "slideshow_interval": self.interval_combobox.currentText(),
                **{key: checkbox.isChecked() for checkbox, key in self._switches()}}

    def set_state(self, state: dict) -> None:
        apply_checkbox_state(state, self._switches())
        if isinstance(state.get("slideshow_folder"), str):
            self.folder = state["slideshow_folder"]
        self.interval_combobox.setCurrentText(str(state.get("slideshow_interval", "")))
