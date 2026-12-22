from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Qt

from frontengine.show.gif.paint_gif import GifWidget
from frontengine.ui.dialog.choose_file_dialog import choose_gif
from frontengine.ui.page.media_page import MediaPage, SourceKind, source_alias
from frontengine.ui.page.utils import apply_slider_state
from frontengine.ui.page.value_slider import ValueSlider
from frontengine.ui.runtime_lifetime import owned_action


class GIFSettingUI(MediaPage):
    source_kind = SourceKind(
        "gif", (".gif", ".webp"), "gif",
        drop=("gif_drop", "Drop an animation here (.gif, .webp)"),
        choose=("gif_setting_ui_choose_file", "Choose an animation..."),
        missing=("gif_missing", "Choose an animation to start."))
    state_key = "gif_image_path"
    gif_image_path = source_alias()

    def __init__(self, *, lifetime) -> None:
        super().__init__("tab_gif_text", "page_subtitle_gif",
                         "GIF and WEBP", "Put an animation on top of everything else.", lifetime=lifetime)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.gif_widget_list = self.overlays
        self.add_source()

        appearance = self.add_section("section_appearance", "Appearance")
        self.add_opacity_row(appearance)
        self.speed_slider = ValueSlider(1, 200, 100)
        self.speed_slider.valueChanged.connect(self._speed_changed)
        appearance.add_slider_row("Speed", self.speed_slider, self.speed_slider.value_label, "Speed")

        self.add_placement(fullscreen=True)
        self.finish("gif_setting_ui_play", "Play the animation")

    def ask_for_file(self) -> Optional[str]:
        return choose_gif(self)

    def show_source(self) -> None:
        self.present(self._create)

    def _create(self, _monitor) -> GifWidget:
        widget = GifWidget(gif_image_path=self.source_path)
        widget.set_gif_variable(speed=self.speed_slider.value())
        widget.set_ui_variable(opacity=self.opacity_slider.value() / 100)
        widget.set_ui_window_flag(show_on_bottom=self.show_on_bottom_checkbox.isChecked())
        self.overlays.append(widget)
        return widget

    @owned_action
    def _speed_changed(self, percent: int) -> None:
        self.change_latest(lambda widget: widget.set_gif_variable(speed=percent))

    def get_state(self) -> dict:
        return {
            "opacity": self.opacity_slider.value(),
            "speed": self.speed_slider.value(),
            "gif_image_path": self.gif_image_path,
            **self.placement_state(),
        }

    def set_state(self, state: dict) -> None:
        with self.restoring():
            apply_slider_state(state, ((self.opacity_slider, "opacity"), (self.speed_slider, "speed")))
            self.apply_source_state(state)
            self.apply_placement_state(state)
