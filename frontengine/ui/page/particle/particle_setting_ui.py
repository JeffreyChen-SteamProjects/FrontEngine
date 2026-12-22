from __future__ import annotations

from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtGui import QGuiApplication, QPixmap
from PySide6.QtWidgets import QComboBox, QSpinBox, QWidget

from frontengine.show.particle.particle_ui import ParticleOpenGLWidget
from frontengine.ui.dialog.choose_file_dialog import choose_image
from frontengine.ui.page.media_page import MediaPage, SourceKind, source_alias
from frontengine.ui.page.utils import (
    add_translated_item, apply_slider_state, item_id, resolve_span, select_item_id, virtual_desktop_geometry,
)
from frontengine.ui.page.value_slider import ValueSlider
from frontengine.ui.runtime_lifetime import owned_action
from frontengine.utils.logging.loggin_instance import front_engine_logger

NORMAL_SPEED = 0.003            # how far a particle moves per frame at 100%; presets store this figure
STOPPED = ("particle_gpu_unavailable",
           "Particles stopped: this graphics driver turns the transparent background black. "
           "Update the graphics driver and try again.")


class ParticleSettingUI(MediaPage):
    source_kind = SourceKind(
        "particle", (".png", ".jpg", ".jpeg", ".webp", ".bmp"), "particle",
        drop=("particle_drop", "Drop the picture of one particle here"),
        choose=("image_setting_choose_file", "Choose a picture..."),
        missing=("particle_missing", "Choose a picture for the particles to start."))
    state_key = "image_path"
    image_path = source_alias()

    def __init__(self, *, lifetime) -> None:
        super().__init__("tab_particle_text", "page_subtitle_particle",
                         "Particle", "Snow, rain and other particle effects.", lifetime=lifetime)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.particle_list = self.overlays
        self.add_source()

        appearance = self.add_section("section_appearance", "Appearance")
        self.add_opacity_row(appearance)
        self.particle_size_slider = ValueSlider(10, 300, 50, " px")
        self.particle_size_slider.valueChanged.connect(self._field_changed)
        appearance.add_slider_row("particle_size", self.particle_size_slider,
                                  self.particle_size_slider.value_label, "Size")
        self.particle_count_spinbox = QSpinBox()
        self.particle_count_spinbox.setRange(10, 10000)
        self.particle_count_spinbox.setSingleStep(10)
        self.particle_count_spinbox.setValue(100)
        self.particle_count_spinbox.valueChanged.connect(self._field_changed)
        appearance.add_row("particle_count", self.particle_count_spinbox, "How many")

        behaviour = self.add_section("section_behaviour", "Behaviour")
        self.choose_direction_combobox = QComboBox()
        for direction in ("down", "up", "left", "right"):
            add_translated_item(self.choose_direction_combobox, f"particle_direction_{direction}", direction)
        self.choose_direction_combobox.currentIndexChanged.connect(self._field_changed)
        behaviour.add_row("choose_particle_direction", self.choose_direction_combobox, "Direction")
        self.particle_speed_slider = ValueSlider(30, 400, 100)
        self.particle_speed_slider.valueChanged.connect(self._field_changed)
        behaviour.add_slider_row("particle_speed", self.particle_speed_slider,
                                 self.particle_speed_slider.value_label, "Speed")

        self.add_placement(bottom=False)
        self.finish("particle_setting_ui_play", "Show the particles")

    def ask_for_file(self) -> Optional[str]:
        return choose_image(self)

    # ----- on screen -----------------------------------------------------------------------

    @property
    def _speed(self) -> float:
        return round(self.particle_speed_slider.value() / 100 * NORMAL_SPEED, 6)

    def show_source(self) -> None:
        self.present(self._create)

    def _create(self, monitor) -> ParticleOpenGLWidget:
        # The field has a fixed size from the start, so spanning builds it at the size of the whole
        # desktop: widening a screen-sized one would leave the particles in one corner.
        if resolve_span(self.target_monitor_combobox):
            area = virtual_desktop_geometry()
        else:
            area = (monitor or QGuiApplication.primaryScreen()).availableGeometry()
        widget = ParticleOpenGLWidget(
            pixmap=QPixmap(self.source_path), particle_size=self.particle_size_slider.value(),
            particle_direction=item_id(self.choose_direction_combobox),
            particle_count=self.particle_count_spinbox.value(), opacity=self.opacity_slider.value() / 100,
            screen_width=area.width(), screen_height=area.height(), particle_speed=self._speed)
        widget.set_ui_window_flag()
        widget.failed.connect(self._particle_failed)
        self.overlays.append(widget)
        return widget

    def place(self, widget: QWidget, monitor=None, _index: int = 0) -> None:
        if monitor is not None:
            widget.setScreen(monitor)
            widget.move(monitor.availableGeometry().topLeft())
        widget.showMaximized()

    @owned_action
    def _field_changed(self, _value: int) -> None:
        self.change_latest(lambda widget: widget.set_particle_variable(
            size=self.particle_size_slider.value(), count=self.particle_count_spinbox.value(),
            direction=item_id(self.choose_direction_combobox), speed=self._speed))

    def _particle_failed(self, reason: str) -> None:
        """The field stopped itself rather than black out the screen; say so instead of nothing."""
        front_engine_logger.warning(f"[ParticleSettingUI] particles stopped | {reason}")
        self.say(*STOPPED)

    # ----- presets -------------------------------------------------------------------------

    def get_state(self) -> dict:
        return {
            "opacity": self.opacity_slider.value(),
            "image_path": self.image_path,
            "direction": item_id(self.choose_direction_combobox),
            "size": self.particle_size_slider.value(),
            "count": self.particle_count_spinbox.value(),
            "speed": self._speed,
            **self.placement_state(),
        }

    def set_state(self, state: dict) -> None:
        with self.restoring():
            apply_slider_state(state, ((self.opacity_slider, "opacity"), (self.particle_size_slider, "size"),
                                       (self.particle_count_spinbox, "count")))
            self.apply_source_state(state)
            select_item_id(self.choose_direction_combobox, state.get("direction"))
            self._restore_speed(state.get("speed"))
            self.apply_placement_state(state)

    def _restore_speed(self, stored: object) -> None:
        try:
            percent = round(float(stored) / NORMAL_SPEED * 100)
        except (TypeError, ValueError, OverflowError):
            return
        slider = self.particle_speed_slider
        slider.setValue(max(slider.minimum(), min(slider.maximum(), percent)))
