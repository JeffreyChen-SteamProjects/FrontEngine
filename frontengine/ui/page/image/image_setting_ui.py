from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QFileDialog, QPushButton, QWidget

from frontengine.show.image.paint_image import ImageWidget
from frontengine.show.reference.reference_board import ReferenceBoardWidget
from frontengine.ui.dialog.choose_file_dialog import choose_image
from frontengine.ui.page.image.slideshow import EXTENSIONS, Slideshow
from frontengine.ui.page.media_page import MediaPage, SourceKind, source_alias
from frontengine.ui.page.overlay_page import Text
from frontengine.ui.page.page_overlays import close_all
from frontengine.ui.page.utils import apply_slider_state
from frontengine.ui.runtime_lifetime import OwnedWidgetList, owned_action
from frontengine.utils.multi_language.retranslate import tr, translate


class ImageSettingUI(MediaPage):
    source_kind = SourceKind(
        "image", EXTENSIONS, "image",
        drop=("image_drop", "Drop a picture here (.png, .jpg, .webp, .bmp)"),
        choose=("image_setting_choose_file", "Choose a picture..."),
        missing=("image_missing", "Choose a picture to start."))
    state_key = "image_path"
    image_path = source_alias()

    def __init__(self, *, lifetime) -> None:
        super().__init__("tab_image_text", "page_subtitle_image",
                         "Image", "Put a picture on top of everything else.", lifetime=lifetime)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.image_widget_list = self.overlays
        self.add_source()
        self.add_opacity_row(self.add_section("section_appearance", "Appearance"))

        self.slideshow = Slideshow(self, self.lifetime)
        self.slideshow.add_to(self.add_section("slideshow_section", "Slideshow"))
        self.add_placement(fullscreen=True)
        self._build_board()
        self.finish("image_setting_ui_play", "Show the picture")
        self.slideshow.changed.connect(self.refresh_status)

    def ask_for_file(self) -> Optional[str]:
        return choose_image(self)

    # ----- on screen -----------------------------------------------------------------------

    def has_playable_source(self) -> bool:
        return bool(self.slideshow.find()) if self.slideshow.switch.isChecked() else super().has_playable_source()

    def missing(self) -> Optional[Text]:
        if self.slideshow.switch.isChecked():
            return None if self.slideshow.folder else ("slideshow_missing", "Choose a folder to start.")
        return super().missing()

    @owned_action
    def start(self) -> None:
        if not self.slideshow.switch.isChecked():
            super().start()
            return
        if not self.slideshow.folder:
            self.slideshow.choose_folder()
        first = self.slideshow.prime()
        if first is not None:
            self.slideshow.run(self.show_picture(first))
        elif self.slideshow.folder:
            self.say("slideshow_empty", "There are no pictures in that folder.")

    def show_source(self) -> None:
        self.show_picture(self.source_path)

    def show_picture(self, path: str) -> list[QWidget]:
        return self.present(lambda _monitor: self._create(path)) or []

    def _create(self, path: str) -> ImageWidget:
        widget = ImageWidget(image_path=path)
        widget.set_ui_variable(opacity=self.opacity_slider.value() / 100)
        widget.set_ui_window_flag(self.show_on_bottom_checkbox.isChecked())
        self.overlays.append(widget)
        return widget

    # ----- the reference board and comparing two pictures ----------------------------------

    def _build_board(self) -> None:
        self.board_widget_list = OwnedWidgetList(self.lifetime)
        self.compare_dialog = None
        self.board_choose_button = tr(QPushButton(), "image_board_choose", "Open a reference board...")
        self.board_choose_button.clicked.connect(self.open_reference_board)
        self.board_close_button = tr(QPushButton(), "image_board_close", "Close boards")
        self.board_close_button.clicked.connect(self.close_reference_boards)
        self.compare_button = tr(QPushButton(), "image_compare_title")
        self.compare_button.clicked.connect(self.open_image_compare)
        board = self.add_section("image_board_label", "Reference board")
        board.add_note("image_board_hint",
                       "Pick several pictures at once. Drag each one to arrange it, drag the background to pan, "
                       "scroll to zoom, Delete removes the selected one and Escape closes the board.")
        board.add_inline(self.board_choose_button, self.board_close_button, self.compare_button)

    @owned_action
    def open_reference_board(self):
        """Open a board from several chosen pictures. Nothing chosen, or nothing readable, opens
        nothing: an empty canvas reads as a fault."""
        paths, _ = self.lifetime.after_dialog(QFileDialog.getOpenFileNames(
            self, translate("image_board_choose", "Open a reference board..."), "",
            "Images (*.png *.jpg *.jpeg *.webp *.bmp *.gif)"))
        if not paths:
            return None
        board = ReferenceBoardWidget()
        if board.add_images(paths) == 0:
            board.close()
            return None
        board.showMaximized()
        self.board_widget_list.append(board)
        return board

    def close_reference_boards(self) -> None:
        close_all(self.board_widget_list)

    @owned_action
    def add_reference_image(self, image) -> None:
        """Place an explicitly reused history image into a registered reference board."""
        board = ReferenceBoardWidget()
        if board.add_pixmap(QPixmap.fromImage(image)):
            board.resize(640, 480)
            board.show()
            self.board_widget_list.append(board)
        else:
            board.close()

    @owned_action
    def open_image_compare(self) -> None:
        """Open a fresh comparison dialog after a previous one released its images."""
        from frontengine.ui.dialog.image_compare_dialog import ImageCompareDialog
        if self.compare_dialog is None or self.compare_dialog._closed:
            if self.compare_dialog is not None:
                self.compare_dialog.deleteLater()
            self.compare_dialog = ImageCompareDialog(self)
        self.compare_dialog.show()
        self.compare_dialog.raise_()
        self.compare_dialog.activateWindow()

    def close_image_compare(self) -> None:
        """Release every comparison pixmap and reject pending worker deliveries."""
        if self.compare_dialog is not None:
            self.compare_dialog.close()
            self.compare_dialog.deleteLater()
            self.compare_dialog = None

    def closeEvent(self, event) -> None:
        self.close_image_compare()
        super().closeEvent(event)

    # ----- presets -------------------------------------------------------------------------

    def get_state(self) -> dict:
        return {
            "opacity": self.opacity_slider.value(),
            "image_path": self.image_path,
            **self.placement_state(),
            **self.slideshow.get_state(),
        }

    def set_state(self, state: dict) -> None:
        with self.restoring():
            apply_slider_state(state, ((self.opacity_slider, "opacity"),))
            self.apply_source_state(state)
            self.apply_placement_state(state)
            self.slideshow.set_state(state)
