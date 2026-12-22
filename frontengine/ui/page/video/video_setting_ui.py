from __future__ import annotations

from typing import Optional

from PySide6.QtWidgets import QWidget

from frontengine.show.video.video_player import VideoWidget
from frontengine.ui.dialog.choose_file_dialog import choose_video
from frontengine.ui.page.media_page import MediaPage, SourceKind, source_alias
from frontengine.ui.page.utils import apply_slider_state
from frontengine.ui.page.value_slider import ValueSlider
from frontengine.ui.runtime_lifetime import owned_action


class VideoSettingUI(MediaPage):
    source_kind = SourceKind(
        "video", (".mp4",), "video",
        drop=("video_drop", "Drop a video here (.mp4)"),
        choose=("video_setting_choose_file", "Choose a video..."),
        missing=("video_missing", "Choose a video to start."))
    state_key = "video_path"
    video_path = source_alias()

    def __init__(self, *, lifetime) -> None:
        super().__init__("tab_video_text", "page_subtitle_video",
                         "Video", "Play a video on top of everything else.", lifetime=lifetime)
        self.video_widget_list = self.overlays
        self.add_source()

        appearance = self.add_section("section_appearance", "Appearance")
        self.add_opacity_row(appearance)
        self.play_rate_slider = ValueSlider(1, 200, 100)
        self.volume_slider = ValueSlider(0, 100, 100)
        for slider, key in ((self.play_rate_slider, "Play rate"), (self.volume_slider, "Volume")):
            slider.valueChanged.connect(self._playback_changed)
            appearance.add_slider_row(key, slider, slider.value_label, key)

        self.add_placement(fullscreen=True)
        self.finish("video_setting_start_play", "Play the video")

    def ask_for_file(self) -> Optional[str]:
        return choose_video(self)

    def show_source(self) -> None:
        self.present(self._create)

    def _create(self, _monitor) -> VideoWidget:
        widget = VideoWidget(video_path=self.source_path)
        widget.set_ui_variable(opacity=self.opacity_slider.value() / 100)
        self._apply_playback(widget)
        widget.set_ui_window_flag(self.show_on_bottom_checkbox.isChecked())
        self.overlays.append(widget)
        return widget

    def place(self, widget: QWidget, monitor=None, index: int = 0) -> None:
        if self.everywhere and index >= 1:
            widget.silent_copy = True           # or the same track comes out of every copy
            self._apply_playback(widget)
        super().place(widget, monitor, index)

    def _apply_playback(self, widget: VideoWidget) -> None:
        volume = 0 if getattr(widget, "silent_copy", False) else self.volume_slider.value() / 100
        widget.set_player_variable(play_rate=self.play_rate_slider.value() / 100, volume=volume)

    @owned_action
    def _playback_changed(self, _value: int) -> None:
        self.change_latest(self._apply_playback)

    def get_state(self) -> dict:
        return {
            "opacity": self.opacity_slider.value(),
            "play_rate": self.play_rate_slider.value(),
            "volume": self.volume_slider.value(),
            "video_path": self.video_path,
            **self.placement_state(),
        }

    def set_state(self, state: dict) -> None:
        with self.restoring():
            apply_slider_state(state, ((self.opacity_slider, "opacity"), (self.play_rate_slider, "play_rate"),
                                       (self.volume_slider, "volume")))
            self.apply_source_state(state)
            self.apply_placement_state(state)
