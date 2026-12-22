from frontengine.ui.runtime_lifetime import owned_action
from frontengine.ui.runtime_lifetime import OwnedWidgetList
from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QSlider, QLabel, QPushButton, QCheckBox

from frontengine.show.video.video_player import VideoWidget
from frontengine.ui.dialog.choose_file_dialog import choose_video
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
    reload_recent_combobox,
    resolve_preferred_monitor,
    resolve_span,
    show_on_primary_screen,
    show_on_selected_monitor,
)
from frontengine.user_setting.user_setting_file import add_recent_file
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.retranslate import retranslator, tr


class VideoSettingUI(SettingPage):
    def __init__(self, *, lifetime):
        front_engine_logger.info("[VideoSettingUI] Init")
        super().__init__("tab_video_text", "page_subtitle_video",
                         "Video", "Play a video on top of everything else.", lifetime=lifetime)

        # Init variable
        self.video_widget_list = OwnedWidgetList(self.lifetime)
        self.show_all_screen = False
        self.ready_to_play = False
        self.video_path: Optional[str] = None

        # Opacity setting
        self.opacity_label = tr(QLabel(), "Opacity")
        self.opacity_slider = QSlider(Qt.Orientation.Horizontal)
        self.opacity_slider.setRange(1, 100)
        self.opacity_slider.setValue(20)
        self.opacity_slider_value_label = QLabel(str(self.opacity_slider.value()))
        self.opacity_slider.valueChanged.connect(self.opacity_trick)

        # Play rate setting
        self.play_rate_label = tr(QLabel(), "Play rate")
        self.play_rate_slider = QSlider(Qt.Orientation.Horizontal)
        self.play_rate_slider.setRange(1, 200)
        self.play_rate_slider.setValue(100)
        self.play_rate_slider_value_label = QLabel(str(self.play_rate_slider.value()))
        self.play_rate_slider.valueChanged.connect(self.play_rate_trick)

        # Volume setting
        self.volume_label = tr(QLabel(), "Volume")
        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setRange(1, 100)
        self.volume_slider.setValue(100)
        self.volume_slider_value_label = QLabel(str(self.volume_slider.value()))
        self.volume_slider.valueChanged.connect(self.volume_trick)

        # Ready label
        self.ready_label = tr(QLabel(), "Not Ready")

        # Choose file button
        self.choose_file_button = tr(QPushButton(), "video_setting_choose_file")
        self.choose_file_button.clicked.connect(self.choose_and_copy_file_to_cwd_video_dir_then_play)

        # Start button
        self.start_button = tr(QPushButton(), "video_setting_start_play")
        self.start_button.clicked.connect(self.start_play_video)

        # Expand
        self.fullscreen_checkbox = tr(QCheckBox(), "fullscreen_checkbox_label")
        self.fullscreen_checkbox.setChecked(True)

        # Show on all screen
        self.show_on_all_screen_checkbox = tr(QCheckBox(), "Show on all screen")
        self.show_on_all_screen_checkbox.clicked.connect(self.set_show_all_screen)

        # Show on bottom
        self.show_on_bottom_checkbox = tr(QCheckBox(), "Show on bottom")

        # Target monitor selector
        self.target_monitor_label = tr(QLabel(), "target_monitor_label", "Target monitor")
        self.target_monitor_combobox = build_target_monitor_combobox()

        # Recent files
        self.recent_files_label = tr(QLabel(), "recent_files_label", "Recent")
        self.recent_files_combobox = build_recent_combobox("video")
        self.recent_files_combobox.activated.connect(self._apply_recent_file)

        # Accept dropped video files
        self._drop_filter = enable_file_drop(self, (".mp4",), self._on_file_dropped)

        # Layout: 先選片子，再調外觀，最後決定放在哪一個螢幕
        # Layout: pick the file, then how it looks, then where it goes
        source = self.add_section("section_source", "Source")
        source.add_inline(self.choose_file_button)
        source.add_row(self.recent_files_label, self.recent_files_combobox)

        appearance = self.add_section("section_appearance", "Appearance")
        appearance.add_slider_row(
            self.opacity_label, self.opacity_slider, self.opacity_slider_value_label)
        appearance.add_slider_row(
            self.play_rate_label, self.play_rate_slider, self.play_rate_slider_value_label)
        appearance.add_slider_row(
            self.volume_label, self.volume_slider, self.volume_slider_value_label)

        where = self.add_section("section_where", "Where")
        where.add_row(self.target_monitor_label, self.target_monitor_combobox)
        where.add_inline(self.show_on_all_screen_checkbox, self.show_on_bottom_checkbox,
                         self.fullscreen_checkbox)

        self.finish_body()
        self.set_footer(primary=self.start_button, status=self.ready_label)

    @owned_action
    def set_show_all_screen(self) -> None:
        front_engine_logger.info("[VideoSettingUI] set_show_all_screen")
        self.show_all_screen = self.show_on_all_screen_checkbox.isChecked()

    @owned_action
    def _create_video_widget(self) -> VideoWidget:
        front_engine_logger.info("[VideoSettingUI] _create_video_widget")
        video_widget = VideoWidget(video_path=self.video_path)
        video_widget.set_ui_variable(opacity=float(self.opacity_slider.value()) / 100)
        video_widget.set_player_variable(
            play_rate=float(self.play_rate_slider.value()) / 100,
            volume=float(self.volume_slider.value()) / 100
        )
        video_widget.set_ui_window_flag(self.show_on_bottom_checkbox.isChecked())
        self.video_widget_list.append(video_widget)
        return video_widget

    @owned_action
    def start_play_video(self) -> None:
        if not self.video_path or not self.ready_to_play:
            self.choose_and_copy_file_to_cwd_video_dir_then_play()  # nothing chosen yet: choosing one shows it
            return

        front_engine_logger.info("[VideoSettingUI] start_play_video")

        def present_on_monitor(widget: VideoWidget, monitor, index: int) -> None:
            # Mute secondary monitors when we duplicate audio across screens
            # to avoid the same track playing out of every output.
            if self.show_all_screen and index >= 1:
                widget.media_player.audioOutput().setVolume(0)
            show_on_selected_monitor(widget, self.fullscreen_checkbox, monitor)

        dispatch_to_monitors(
            parent=self,
            show_all_screen=self.show_all_screen,
            factory=lambda _monitor: self._create_video_widget(),
            present_primary=lambda widget: show_on_primary_screen(widget, self.fullscreen_checkbox),
            present_on_monitor=present_on_monitor,
            preferred_monitor_index=resolve_preferred_monitor(self.target_monitor_combobox),
            span_all_screens=resolve_span(self.target_monitor_combobox),
        )

    @owned_action
    def choose_and_copy_file_to_cwd_video_dir_then_play(self) -> None:
        front_engine_logger.info("[VideoSettingUI] choose_and_copy_file_to_cwd_video_dir_then_play")
        retranslator.set_text(self.ready_label, "Not Ready")
        self.ready_to_play = False
        self.video_path = self.lifetime.after_dialog(choose_video(self))
        if self.video_path:
            retranslator.set_text(self.ready_label, "Ready")
            self.ready_to_play = True
            add_recent_file("video", self.video_path)
            reload_recent_combobox(self.recent_files_combobox, "video")
            self.start_play_video()  # chosen means shown: no second click

    @owned_action
    def _apply_recent_file(self, _index: int = 0) -> None:
        path = self.recent_files_combobox.currentData()
        self.recent_files_combobox.setCurrentIndex(0)
        if not path:
            return
        front_engine_logger.info(f"[VideoSettingUI] _apply_recent_file | path={path}")
        self.video_path = path
        self.ready_to_play = True
        retranslator.set_text(self.ready_label, "Ready")

    @owned_action
    def _on_file_dropped(self, path: str) -> None:
        front_engine_logger.info(f"[VideoSettingUI] _on_file_dropped | path={path}")
        self.video_path = path
        self.ready_to_play = True
        retranslator.set_text(self.ready_label, "Ready")
        add_recent_file("video", path)
        reload_recent_combobox(self.recent_files_combobox, "video")
        self.start_play_video()  # a dropped file is shown at once

    def show_file(self, path: str) -> None:
        """Put a file on screen with this page's settings, as dropping it here does."""
        self._on_file_dropped(path)

    @owned_action
    def opacity_trick(self) -> None:
        front_engine_logger.info("[VideoSettingUI] opacity_trick")
        self.opacity_slider_value_label.setText(str(self.opacity_slider.value()))

    @owned_action
    def play_rate_trick(self) -> None:
        front_engine_logger.info("[VideoSettingUI] play_rate_trick")
        self.play_rate_slider_value_label.setText(str(self.play_rate_slider.value()))

    @owned_action
    def volume_trick(self) -> None:
        front_engine_logger.info("[VideoSettingUI] volume_trick")
        self.volume_slider_value_label.setText(str(self.volume_slider.value()))

    def get_state(self) -> dict:
        return {
            "opacity": self.opacity_slider.value(),
            "play_rate": self.play_rate_slider.value(),
            "volume": self.volume_slider.value(),
            "video_path": self.video_path,
            "fullscreen": self.fullscreen_checkbox.isChecked(),
            "show_on_all_screen": self.show_on_all_screen_checkbox.isChecked(),
            "show_on_bottom": self.show_on_bottom_checkbox.isChecked(),
            "target_monitor": target_monitor_state(self.target_monitor_combobox),
        }

    def _set_media_path(self, path: Optional[str]) -> None:
        """Point the page at a preset's file, or clear it when the preset stored none."""
        self.video_path = path
        self.ready_to_play = path is not None
        retranslator.set_text(self.ready_label, "Ready" if path else "Not Ready")

    def set_state(self, state: dict) -> None:
        opacity = coerce_int(state.get("opacity"))
        if opacity is not None:
            self.opacity_slider.setValue(opacity)
        play_rate = coerce_int(state.get("play_rate"))
        if play_rate is not None:
            self.play_rate_slider.setValue(play_rate)
        volume = coerce_int(state.get("volume"))
        if volume is not None:
            self.volume_slider.setValue(volume)
        present, path = preset_media_path(state, "video_path")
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