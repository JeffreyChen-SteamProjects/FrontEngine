from __future__ import annotations

import threading
from typing import Optional

from PySide6.QtGui import QFont
from PySide6.QtWidgets import QCheckBox, QComboBox, QFontComboBox, QLabel, QLineEdit

from frontengine.show.text.draw_text import TextWidget
from frontengine.ui.page.overlay_page import OverlayPage, Text
from frontengine.ui.page.text.file_source import FileSourceControls
from frontengine.ui.page.utils import (
    add_alignment_items, add_translated_item, apply_checkbox_state, apply_combobox_data_state,
    apply_combobox_text_state, apply_slider_state, ask_for_input, item_id, select_item_id,
)
from frontengine.ui.page.value_slider import ValueSlider
from frontengine.ui.runtime_lifetime import owned_action
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.retranslate import retranslator, tr, translate
from frontengine.utils.system_stats.system_stats import SAMPLE_FIELDS, system_stats
from frontengine.utils.text_source.local_file_source import LocalFileTextSource
from frontengine.utils.text_source.text_source import (
    DEFAULT_TEMPLATES, SOURCE_CLOCK, SOURCE_COUNTDOWN, SOURCE_DATE, SOURCE_STATIC,
    SOURCE_STOPWATCH, SOURCE_SYSTEM, SOURCE_WEATHER, TextSource,
)
from frontengine.utils.weather.weather_service import (
    FORECAST_FIELDS, current_weather, lookup_city, weather_service,
)

SOURCE_FILE = "local_file"
SOURCES = ((SOURCE_STATIC, "Text I type"), (SOURCE_CLOCK, "Clock"), (SOURCE_DATE, "Date"),
           (SOURCE_COUNTDOWN, "Countdown"), (SOURCE_STOPWATCH, "Stopwatch"), (SOURCE_SYSTEM, "System stats"),
           (SOURCE_WEATHER, "Weather"), (SOURCE_FILE, "Local file"))
_TEXT_COLORS = (
    ("Black", "#000000"), ("White", "#ffffff"), ("Red", "#ff0000"), ("Green", "#00ff00"), ("Blue", "#0000ff"),
    ("Yellow", "#ffff00"), ("Cyan", "#00ffff"), ("Magenta", "#ff00ff"))

# Which sources take a `{field}` template, and which fields each offers. Clock and date go through
# strftime rather than format, so they are not listed.
TEMPLATE_FIELDS = {SOURCE_SYSTEM: SAMPLE_FIELDS, SOURCE_WEATHER: FORECAST_FIELDS}


def _color_combobox(selected: str) -> QComboBox:
    combobox = QComboBox()
    for name, value in _TEXT_COLORS:
        add_translated_item(combobox, f"color_name_{name.lower()}", name, value)
    select_item_id(combobox, selected)
    return combobox


class TextSettingUI(OverlayPage):
    def __init__(self, *, lifetime) -> None:
        super().__init__("tab_text_text", "page_subtitle_text",
                         "Text", "Put a line of text on top of everything else.", lifetime=lifetime)
        self.text_widget_list = self.overlays
        self._weather_city_resolved = None        # looked up already, so each screen does not ask again
        self._build_content()
        self._build_appearance()
        self._build_behaviour()
        self.add_placement()
        self.finish("text_setting_start_draw", "Show the text")
        self._show_source_kind()

    # ----- building ------------------------------------------------------------------------

    def _build_content(self) -> None:
        content = self.content_section = self.add_section("section_content", "Content")
        content.set_foldable(False)
        self.text_source_combobox = QComboBox()
        for kind, fallback in SOURCES:
            add_translated_item(self.text_source_combobox, f"text_source_{kind}", fallback, kind)
        self.text_source_combobox.currentIndexChanged.connect(self._source_kind_changed)
        content.add_row("text_source_label", self.text_source_combobox, "Show")
        self.line_edit = QLineEdit()
        self.line_edit.returnPressed.connect(lambda: self.start())   # type, Enter, shown
        self.line_edit.textChanged.connect(self._typed)
        self.line_edit.editingFinished.connect(self._typing_finished)
        content.add_row("text_label", self.line_edit, "Text")
        self.weather_location_edit = tr(QLineEdit(), "weather_location_hint", "e.g. Taipei", "setPlaceholderText")
        self.weather_location_edit.editingFinished.connect(self._typing_finished)
        content.add_row("weather_location_label", self.weather_location_edit, "City")
        self.text_source_hint_label = QLabel()
        self.text_source_hint_label.setObjectName("sectionNote")
        self.text_source_hint_label.setWordWrap(True)
        content.add_widget(self.text_source_hint_label)
        retranslator.bind_call(self._write_source_hint)          # composed, so written again as a whole
        self.file_source = FileSourceControls(self, self.add_section("text_source_local_file"), self.lifetime)
        self.file_source.changed.connect(self._source_changed)

    def _build_appearance(self) -> None:
        appearance = self.appearance_section = self.add_section("section_appearance", "Appearance")
        self.add_opacity_row(appearance)
        self.font_size_slider = ValueSlider(1, 600, 100, " pt")
        self.font_size_slider.valueChanged.connect(self._look_changed)
        appearance.add_slider_row("Font size", self.font_size_slider, self.font_size_slider.value_label, "Font size")
        self.font_family_combobox = QFontComboBox()
        self.font_family_combobox.currentFontChanged.connect(self._look_changed)
        appearance.add_row("font_family_label", self.font_family_combobox, "Font")
        self.text_color_combobox = _color_combobox("Black")
        self.text_color_combobox.currentIndexChanged.connect(self._look_changed)
        appearance.add_row("text_color_label", self.text_color_combobox, "Colour")
        self.outline_checkbox = tr(QCheckBox(), "outline_label", "Outline, to stay readable on any background")
        self.outline_checkbox.toggled.connect(self._look_changed)
        appearance.add_inline(self.outline_checkbox)
        self.outline_color_combobox = _color_combobox("White")
        self.outline_color_combobox.currentIndexChanged.connect(self._look_changed)
        appearance.add_row("outline_color_label", self.outline_color_combobox, "Outline colour")

    def _build_behaviour(self) -> None:
        behaviour = self.behaviour_section = self.add_section("section_behaviour", "Behaviour")
        self.text_position_combobox = QComboBox()
        add_alignment_items(self.text_position_combobox)
        self.text_position_combobox.currentIndexChanged.connect(self._look_changed)
        behaviour.add_row("text_setting_choose_alignment", self.text_position_combobox, "Position")
        self.marquee_checkbox = tr(QCheckBox(), "marquee_label", "Scroll across the screen")
        self.marquee_checkbox.toggled.connect(self._scrolling_changed)
        behaviour.add_inline(self.marquee_checkbox)
        self.marquee_speed_slider = ValueSlider(1, 20, 4, "")
        self.marquee_speed_slider.valueChanged.connect(self._scrolling_changed)
        behaviour.add_slider_row("marquee_speed_label", self.marquee_speed_slider,
                                 self.marquee_speed_slider.value_label, "Scrolling speed")

    # ----- where the words come from -------------------------------------------------------

    @property
    def source_kind(self) -> str:
        return self.text_source_combobox.currentData() or SOURCE_STATIC

    def _show_source_kind(self) -> None:
        """Only the fields the chosen source uses."""
        kind = self.source_kind
        self.content_section.set_row_visible(self.line_edit, kind not in (SOURCE_FILE, SOURCE_STOPWATCH))
        self.content_section.set_row_visible(self.weather_location_edit, kind == SOURCE_WEATHER)
        self.file_source.show(kind == SOURCE_FILE)
        self.appearance_section.set_row_visible(self.outline_color_combobox, self.outline_checkbox.isChecked())
        self.behaviour_section.set_row_visible(self.marquee_speed_slider, self.marquee_checkbox.isChecked())
        self._write_source_hint()
        self.refresh_status()

    def _write_source_hint(self) -> None:
        """What the text field means for this source, and the ``{fields}`` a template may use."""
        kind = self.source_kind
        hint = translate(f"text_source_hint_{kind}") if kind != SOURCE_STATIC else ""
        default = DEFAULT_TEMPLATES.get(kind, "")
        lines = [f"{hint}  ({default})" if default else hint]
        fields = TEMPLATE_FIELDS.get(kind)
        if fields:
            lines.append(f"{translate('text_source_fields', 'Fields')}: " + "  ".join(f"{{{name}}}" for name in fields))
        self.text_source_hint_label.setText("\n".join(lines))
        self.content_section.set_row_visible(self.text_source_hint_label, any(lines))

    @owned_action
    def _source_kind_changed(self, _index: int) -> None:
        self._show_source_kind()
        self._source_changed()

    @owned_action
    def _typed(self, _text: str) -> None:
        self.refresh_status()
        if self.source_kind == SOURCE_STATIC:          # the others would start over at every letter
            self._source_changed()

    @owned_action
    def _typing_finished(self) -> None:
        if self.source_kind != SOURCE_STATIC:
            self._source_changed()

    @owned_action
    def _source_changed(self) -> None:
        self.change_latest(lambda widget: widget.set_text_source(self._build_text_source()))

    def _build_text_source(self) -> TextSource | LocalFileTextSource:
        kind = self.source_kind
        if kind == SOURCE_FILE:
            return self.file_source.source()
        if kind == SOURCE_WEATHER:
            self._apply_weather_location()
        return TextSource(kind=kind, template=self.line_edit.text(), stats_provider=system_stats,
                          weather_provider=current_weather)

    @owned_action
    def _apply_weather_location(self) -> None:
        """Turn the city into coordinates; one that is not found keeps the last place.

        On a background thread: the lookup is a synchronous request with a 10 second timeout, and it
        is made once per screen from the Start button."""
        city = self.weather_location_edit.text().strip()
        if not city or city == self._weather_city_resolved:
            return
        self._weather_city_resolved = city

        def resolve() -> None:
            found = lookup_city(city)
            # This runs off the UI thread: a retired page neither raises here nor touches the service.
            if not self.lifetime.accepting:
                return
            if found is None:
                front_engine_logger.warning(f"[TextSettingUI] weather city not found: {city}")
                self._weather_city_resolved = None               # the next Start tries again
                return
            weather_service().set_location(found[0], found[1])

        threading.Thread(target=resolve, name="frontengine-city-lookup", daemon=True).start()

    def stop_file_preview(self) -> None:
        self.file_source.stop()

    def closeEvent(self, event) -> None:
        self.stop_file_preview()
        super().closeEvent(event)

    # ----- on screen -----------------------------------------------------------------------

    def missing(self) -> Optional[Text]:
        """Only typed text has to be there; every other source has a default."""
        if self.source_kind == SOURCE_STATIC and not self.line_edit.text().strip():
            return "text_missing", "Type a text to start."
        return None

    @owned_action
    def start(self) -> None:
        if self.missing():
            ask_for_input(self.line_edit)            # no dialog to dismiss: the field asks for the text
            return
        self.present(self._create)

    def _create(self, _monitor=None) -> TextWidget:
        widget = TextWidget(text=self.line_edit.text(), alignment=item_id(self.text_position_combobox))
        self._apply_look(widget)
        widget.set_ui_variable(self.opacity_slider.value() / 100)
        widget.set_ui_window_flag(self.show_on_bottom_checkbox.isChecked())
        self._apply_scrolling(widget)
        widget.set_text_source(self._build_text_source())
        self.overlays.append(widget)
        return widget

    def _apply_look(self, widget: TextWidget) -> None:
        widget.set_font_variable(self.font_size_slider.value())
        widget.set_font_family(self.font_family_combobox.currentFont().family())
        widget.set_color(self.text_color_combobox.currentData())
        widget.set_outline(self.outline_checkbox.isChecked(), self.outline_color_combobox.currentData())
        widget.set_alignment(item_id(self.text_position_combobox))

    def _apply_scrolling(self, widget: TextWidget) -> None:
        widget.set_marquee(self.marquee_checkbox.isChecked(), self.marquee_speed_slider.value())

    @owned_action
    def _look_changed(self, _value=None) -> None:
        self.appearance_section.set_row_visible(self.outline_color_combobox, self.outline_checkbox.isChecked())
        self.change_latest(self._apply_look)

    @owned_action
    def _scrolling_changed(self, _value=None) -> None:
        self.behaviour_section.set_row_visible(self.marquee_speed_slider, self.marquee_checkbox.isChecked())
        self.change_latest(self._apply_scrolling)

    # ----- presets -------------------------------------------------------------------------

    def _switches(self) -> tuple:
        return (self.marquee_checkbox, "marquee"), (self.outline_checkbox, "outline")

    def _choices(self) -> tuple:
        return ((self.text_position_combobox, "alignment"), (self.text_color_combobox, "color"),
                (self.outline_color_combobox, "outline_color"))

    def _sliders(self) -> tuple:
        return ((self.opacity_slider, "opacity"), (self.font_size_slider, "font_size"),
                (self.marquee_speed_slider, "marquee_speed"))

    def get_state(self) -> dict:
        return {
            "text": self.line_edit.text(),
            "text_source": self.source_kind,
            "weather_location": self.weather_location_edit.text(),
            "font_family": self.font_family_combobox.currentFont().family(),
            **{key: slider.value() for slider, key in self._sliders()},
            **{key: item_id(combobox) for combobox, key in self._choices()},
            **{key: checkbox.isChecked() for checkbox, key in self._switches()},
            **self.placement_state(),
            **self.file_source.get_state(),
        }

    def set_state(self, state: dict) -> None:
        with self.restoring():
            apply_slider_state(state, self._sliders())
            apply_combobox_text_state(state, self._choices())
            apply_checkbox_state(state, self._switches())
            apply_combobox_data_state(self.text_source_combobox, state.get("text_source"))
            if "text" in state:
                self.line_edit.setText(str(state.get("text") or ""))
            if state.get("font_family"):
                self.font_family_combobox.setCurrentFont(QFont(str(state["font_family"])))
            if state.get("weather_location") is not None:
                self.weather_location_edit.setText(str(state["weather_location"]))
            self.file_source.set_state(state)
            self.apply_placement_state(state)
