from frontengine.ui.runtime_lifetime import owned_action
from frontengine.ui.runtime_lifetime import OwnedWidgetList
from typing import Optional

from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QSlider, QLabel, QPushButton, QCheckBox, QComboBox, QFileDialog,
)

from frontengine.show.image.paint_image import ImageWidget
from frontengine.show.reference.reference_board import ReferenceBoardWidget
from frontengine.ui.dialog.choose_file_dialog import choose_image
from frontengine.ui.page.layout_kit import SettingPage
from frontengine.ui.page.utils import (
    build_recent_combobox,
    apply_target_monitor_state,
    target_monitor_state,
    build_target_monitor_combobox,
    coerce_int,
    preset_media_path,
    dispatch_to_monitors,
    enable_file_drop,
    list_media_files,
    reload_recent_combobox,
    resolve_preferred_monitor,
    resolve_span,
    show_on_primary_screen,
    show_on_selected_monitor,
)
from frontengine.user_setting.user_setting_file import add_recent_file
from frontengine.utils.logging.loggin_instance import front_engine_logger

# 輪播支援的圖片副檔名 / Image extensions the slideshow accepts
_SLIDESHOW_EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp", ".bmp")
from frontengine.utils.multi_language.language_wrapper import language_wrapper
from frontengine.utils.multi_language.retranslate import retranslator, tr


class ImageSettingUI(SettingPage):
    def __init__(self, *, lifetime):
        front_engine_logger.info("[ImageSettingUI] Init")
        super().__init__("tab_image_text", "page_subtitle_image",
                         "Image", "Put a picture on top of everything else.", lifetime=lifetime)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

        # Init variable
        self.image_widget_list = OwnedWidgetList(self.lifetime)
        self.show_all_screen = False
        self.ready_to_play = False
        self.image_path: Optional[str] = None

        # Slideshow state
        self.slideshow_folder: Optional[str] = None
        self._slideshow_paths: list = []
        self._slideshow_widgets: list = []
        self._slideshow_index: int = 0
        self._slideshow_timer = QTimer(self)
        self._slideshow_timer.timeout.connect(self._advance_slideshow)

        # Opacity setting
        self.opacity_label = tr(QLabel(), "Opacity")
        self.opacity_slider = QSlider(Qt.Orientation.Horizontal)
        self.opacity_slider.setRange(1, 100)
        self.opacity_slider.setValue(20)
        self.opacity_slider_value_label = QLabel(str(self.opacity_slider.value()))
        self.opacity_slider.valueChanged.connect(self.opacity_trick)

        # Choose file button
        self.choose_file_button = tr(QPushButton(), "image_setting_choose_file")
        self.choose_file_button.clicked.connect(self.choose_and_copy_file_to_cwd_image_dir_then_play)

        # Ready label
        self.ready_label = tr(QLabel(), "Not Ready")

        # Start button
        self.start_button = tr(QPushButton(), "image_setting_ui_play")
        self.start_button.clicked.connect(self.start_play_image)

        # Checkboxes
        self.fullscreen_checkbox = tr(QCheckBox(), "fullscreen_checkbox_label")
        self.fullscreen_checkbox.setChecked(True)

        self.show_on_all_screen_checkbox = tr(QCheckBox(), "Show on all screen")
        self.show_on_all_screen_checkbox.clicked.connect(self.set_show_all_screen)

        self.show_on_bottom_checkbox = tr(QCheckBox(), "Show on bottom")

        # Target monitor selector
        self.target_monitor_label = tr(QLabel(), "target_monitor_label", "Target monitor")
        self.target_monitor_combobox = build_target_monitor_combobox()

        # Recent files
        self.recent_files_label = tr(QLabel(), "recent_files_label", "Recent")
        self.recent_files_combobox = build_recent_combobox("image")
        self.recent_files_combobox.activated.connect(self._apply_recent_file)

        # Slideshow controls
        self.slideshow_checkbox = tr(QCheckBox(), "slideshow_label", "Slideshow")
        self.slideshow_folder_button = tr(QPushButton(), "slideshow_choose_folder",
            "Choose folder")
        self.slideshow_folder_button.clicked.connect(self.choose_slideshow_folder)
        self.slideshow_interval_label = tr(QLabel(), "slideshow_interval_label", "Interval (s)")
        self.slideshow_interval_combobox = QComboBox()
        self.slideshow_interval_combobox.addItems(["3", "5", "10", "15", "30", "60"])
        self.slideshow_interval_combobox.setCurrentText("5")
        self.slideshow_shuffle_checkbox = tr(QCheckBox(), "slideshow_shuffle", "Shuffle")
        # 參考圖板：好幾張圖攤在同一塊畫布上，各自可以搬動
        # Reference board: several pictures on one canvas, each movable
        self.board_widget_list: list = OwnedWidgetList(self.lifetime)
        self.board_choose_button = tr(QPushButton(), "image_board_choose",
                                      "Open reference board...")
        self.board_choose_button.clicked.connect(self.open_reference_board)
        self.board_close_button = tr(QPushButton(), "image_board_close", "Close boards")
        self.board_close_button.clicked.connect(self.close_reference_boards)
        self.compare_dialog = None
        self.compare_button = tr(QPushButton(), 'image_compare_title')
        self.compare_button.clicked.connect(self.open_image_compare)
        self.board_hint_label = tr(
            QLabel(), "image_board_hint",
            "Pick several pictures at once. Drag each one to arrange it, drag the "
            "background to pan, scroll to zoom, Delete removes the selected one and "
            "Escape closes the board.")
        self.board_hint_label.setWordWrap(True)

        self.slideshow_recursive_checkbox = tr(QCheckBox(), "slideshow_recursive",
            "Include subfolders")

        # Accept dropped image files
        self._drop_filter = enable_file_drop(self, _SLIDESHOW_EXTENSIONS, self._on_file_dropped)

        # Layout
        source = self.add_section("section_source", "Source")
        source.add_inline(self.choose_file_button)
        source.add_row(self.recent_files_label, self.recent_files_combobox)

        appearance = self.add_section("section_appearance", "Appearance")
        appearance.add_slider_row(
            self.opacity_label, self.opacity_slider, self.opacity_slider_value_label)

        slideshow = self.add_section("section_options", "Options")
        slideshow.add_inline(self.slideshow_checkbox, self.slideshow_folder_button)
        slideshow.add_row(self.slideshow_interval_label, self.slideshow_interval_combobox)
        slideshow.add_inline(self.slideshow_shuffle_checkbox, self.slideshow_recursive_checkbox)

        board = self.add_section("image_board_label", "Reference board")
        board.add_inline(self.board_choose_button, self.board_close_button)
        board.add_inline(self.compare_button)
        board.add_widget(self.board_hint_label)

        where = self.add_section("section_where", "Where")
        where.add_row(self.target_monitor_label, self.target_monitor_combobox)
        where.add_inline(self.show_on_all_screen_checkbox, self.show_on_bottom_checkbox,
                         self.fullscreen_checkbox)

        self.finish_body()
        self.set_footer(primary=self.start_button, status=self.ready_label)

    @owned_action
    def open_reference_board(self):
        """
        挑幾張圖開一塊參考圖板。一張都沒挑就不要開空白畫布——那看起來像壞掉。
        Open a board from several chosen pictures. Nothing chosen opens nothing:
        an empty canvas reads as a fault.
        """
        paths, _ = self.lifetime.after_dialog(QFileDialog.getOpenFileNames(
            self,
            language_wrapper.language_word_dict.get("image_board_choose", "Open reference board..."),
            "",
            "Images (*.png *.jpg *.jpeg *.webp *.bmp *.gif)"))
        if not paths:
            return None
        board = ReferenceBoardWidget()
        if board.add_images(paths) == 0:
            # 全部讀不進來就不要留一塊空畫布在畫面上。
            # With nothing readable, do not leave an empty canvas on screen.
            board.close()
            return None
        board.showMaximized()
        self.board_widget_list.append(board)
        return board

    def close_reference_boards(self) -> None:
        """關掉開過的參考圖板。"""
        for board in list(self.board_widget_list):
            try:
                board.close()
            except RuntimeError:  # pragma: no cover - 底層物件已消失
                pass
        self.board_widget_list.clear()

    @owned_action
    def add_reference_image(self, image) -> None:
        """Place an explicitly reused history image into a registered reference board."""
        from PySide6.QtGui import QPixmap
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

    @owned_action
    def set_show_all_screen(self) -> None:
        front_engine_logger.info("[ImageSettingUI] set_show_all_screen")
        self.show_all_screen = self.show_on_all_screen_checkbox.isChecked()

    @owned_action
    def _create_image_widget(self, path: "str | None" = None) -> ImageWidget:
        front_engine_logger.info("[ImageSettingUI] _create_image_widget")
        image_widget = ImageWidget(image_path=path or self.image_path)
        image_widget.set_ui_variable(opacity=float(self.opacity_slider.value()) / 100)
        image_widget.set_ui_window_flag(self.show_on_bottom_checkbox.isChecked())
        self.image_widget_list.append(image_widget)
        return image_widget

    def has_playable_source(self) -> bool:
        """Whether start_play_image would show a picture without asking for one."""
        if self.slideshow_checkbox.isChecked() and self._slideshow_has_images():
            return True
        return bool(self.image_path and self.ready_to_play)

    def _slideshow_has_images(self) -> bool:
        """Whether the chosen slideshow folder holds a picture; reads the folder, changes nothing."""
        if not self.slideshow_folder:
            return False
        return bool(list_media_files(
            self.slideshow_folder,
            _SLIDESHOW_EXTENSIONS,
            recursive=self.slideshow_recursive_checkbox.isChecked(),
        ))

    @owned_action
    def start_play_image(self) -> None:
        front_engine_logger.info("[ImageSettingUI] start_play_image")
        # In slideshow mode, the first image of the chosen folder.
        if self.slideshow_checkbox.isChecked() and self._prime_slideshow():
            self._show(self._slideshow_paths[0], slideshow=True)
        elif not self.image_path or not self.ready_to_play:
            self.choose_and_copy_file_to_cwd_image_dir_then_play()  # nothing chosen yet: choosing one shows it
        else:
            self._show(self.image_path)

    def _show(self, path: str, *, slideshow: bool = False) -> None:
        """Put one picture on screen; a slideshow's goes on changing, and only its own."""
        shown = []

        def create(_monitor):
            widget = self._create_image_widget(path)
            shown.append(widget)
            return widget

        dispatch_to_monitors(
            parent=self,
            show_all_screen=self.show_all_screen,
            factory=create,
            present_primary=lambda widget: show_on_primary_screen(widget, self.fullscreen_checkbox),
            present_on_monitor=lambda widget, monitor, _idx: show_on_selected_monitor(
                widget, self.fullscreen_checkbox, monitor
            ),
            preferred_monitor_index=resolve_preferred_monitor(self.target_monitor_combobox),
            span_all_screens=resolve_span(self.target_monitor_combobox),
        )
        if slideshow:
            self._slideshow_widgets.extend(widget for widget in shown if widget is not None)
            self._slideshow_timer.start(self._slideshow_interval_ms())

    @owned_action
    def choose_slideshow_folder(self) -> None:
        front_engine_logger.info("[ImageSettingUI] choose_slideshow_folder")
        folder = self.lifetime.after_dialog(QFileDialog.getExistingDirectory(
            self, language_wrapper.language_word_dict.get("slideshow_choose_folder", "Choose folder")
        ))
        if folder:
            self.slideshow_folder = folder

    def _slideshow_interval_ms(self) -> int:
        try:
            return max(1, int(self.slideshow_interval_combobox.currentText())) * 1000
        except (TypeError, ValueError):
            return 5000

    @owned_action
    def _prime_slideshow(self) -> bool:
        """載入資料夾清單並以第一張圖作為起始 / Load the folder and prime the first image."""
        if not self.slideshow_folder:
            return False
        self._slideshow_paths = list_media_files(
            self.slideshow_folder,
            _SLIDESHOW_EXTENSIONS,
            recursive=self.slideshow_recursive_checkbox.isChecked(),
        )
        if not self._slideshow_paths:
            return False
        if self.slideshow_shuffle_checkbox.isChecked():
            # SystemRandom (os.urandom) avoids the insecure-PRNG warning; order
            # only needs to look random, so the cost is irrelevant.
            from random import SystemRandom

            SystemRandom().shuffle(self._slideshow_paths)
        self._slideshow_index = 0
        return True

    @owned_action
    def _advance_slideshow(self) -> None:
        """輪播下一張，並清除已被關閉的覆蓋層 / Advance to the next image, pruning dead overlays."""
        if not self._slideshow_paths:
            self._slideshow_timer.stop()
            return
        self._slideshow_index = (self._slideshow_index + 1) % len(self._slideshow_paths)
        next_path = self._slideshow_paths[self._slideshow_index]
        self._slideshow_widgets = [widget for widget in self._slideshow_widgets if widget in self.image_widget_list]
        for widget in self._slideshow_widgets[:]:
            try:
                widget.set_image_path(next_path)
            except RuntimeError:
                self._slideshow_widgets.remove(widget)
                if widget in self.image_widget_list:
                    self.image_widget_list.remove(widget)
        if not self._slideshow_widgets:
            self._slideshow_timer.stop()

    @owned_action
    def choose_and_copy_file_to_cwd_image_dir_then_play(self) -> None:
        front_engine_logger.info("[ImageSettingUI] choose_and_copy_file_to_cwd_image_dir_then_play")
        retranslator.set_text(self.ready_label, "Not Ready")
        self.ready_to_play = False
        self.image_path = self.lifetime.after_dialog(choose_image(self))
        if self.image_path:
            retranslator.set_text(self.ready_label, "Ready")
            self.ready_to_play = True
            add_recent_file("image", self.image_path)
            reload_recent_combobox(self.recent_files_combobox, "image")
            self._show(self.image_path)  # chosen means shown: no second click

    @owned_action
    def _apply_recent_file(self, _index: int = 0) -> None:
        path = self.recent_files_combobox.currentData()
        self.recent_files_combobox.setCurrentIndex(0)
        if not path:
            return
        front_engine_logger.info(f"[ImageSettingUI] _apply_recent_file | path={path}")
        self.image_path = path
        self.ready_to_play = True
        retranslator.set_text(self.ready_label, "Ready")

    @owned_action
    def _on_file_dropped(self, path: str) -> None:
        front_engine_logger.info(f"[ImageSettingUI] _on_file_dropped | path={path}")
        self.image_path = path
        self.ready_to_play = True
        retranslator.set_text(self.ready_label, "Ready")
        add_recent_file("image", path)
        reload_recent_combobox(self.recent_files_combobox, "image")
        self._show(path)  # a dropped file is shown at once

    def show_file(self, path: str) -> None:
        """Put a file on screen with this page's settings, as dropping it here does."""
        self._on_file_dropped(path)

    @owned_action
    def opacity_trick(self) -> None:
        front_engine_logger.info("[ImageSettingUI] opacity_trick")
        self.opacity_slider_value_label.setText(str(self.opacity_slider.value()))

    def get_state(self) -> dict:
        return {
            "opacity": self.opacity_slider.value(),
            "image_path": self.image_path,
            "fullscreen": self.fullscreen_checkbox.isChecked(),
            "show_on_all_screen": self.show_on_all_screen_checkbox.isChecked(),
            "show_on_bottom": self.show_on_bottom_checkbox.isChecked(),
            "target_monitor": target_monitor_state(self.target_monitor_combobox),
            "slideshow": self.slideshow_checkbox.isChecked(),
            "slideshow_folder": self.slideshow_folder or "",
            "slideshow_interval": self.slideshow_interval_combobox.currentText(),
            "slideshow_shuffle": self.slideshow_shuffle_checkbox.isChecked(),
            "slideshow_recursive": self.slideshow_recursive_checkbox.isChecked(),
        }

    def _set_media_path(self, path: Optional[str]) -> None:
        """Point the page at a preset's file, or clear it when the preset stored none."""
        self.image_path = path
        self.ready_to_play = path is not None
        retranslator.set_text(self.ready_label, "Ready" if path else "Not Ready")

    def set_state(self, state: dict) -> None:
        opacity = coerce_int(state.get("opacity"))
        if opacity is not None:
            self.opacity_slider.setValue(opacity)
        present, path = preset_media_path(state, "image_path")
        if present:
            self._set_media_path(path)
        if "fullscreen" in state:
            self.fullscreen_checkbox.setChecked(bool(state["fullscreen"]))
        if "show_on_all_screen" in state:
            self.show_on_all_screen_checkbox.setChecked(bool(state["show_on_all_screen"]))
            self.show_all_screen = bool(state["show_on_all_screen"])
        if "show_on_bottom" in state:
            self.show_on_bottom_checkbox.setChecked(bool(state["show_on_bottom"]))
        apply_target_monitor_state(self.target_monitor_combobox, state.get("target_monitor"))
        for checkbox, key in ((self.slideshow_checkbox, "slideshow"),
                              (self.slideshow_shuffle_checkbox, "slideshow_shuffle"),
                              (self.slideshow_recursive_checkbox, "slideshow_recursive")):
            if key in state:
                checkbox.setChecked(bool(state[key]))
        if isinstance(state.get("slideshow_folder"), str):
            self.slideshow_folder = state["slideshow_folder"]
        self.slideshow_interval_combobox.setCurrentText(str(state.get("slideshow_interval", "")))
