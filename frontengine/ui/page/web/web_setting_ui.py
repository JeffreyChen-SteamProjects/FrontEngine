from __future__ import annotations

from pathlib import Path
from typing import Optional

from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QCheckBox, QComboBox, QFileDialog, QLineEdit, QPlainTextEdit, QPushButton

from frontengine.show.web.webview import WebWidget
from frontengine.ui.page.overlay_page import OverlayPage, Text
from frontengine.ui.page.page_overlays import alive, close_all
from frontengine.ui.page.utils import (
    add_translated_item, apply_checkbox_state, apply_combobox_text_state, apply_slider_state, ask_for_input,
    enable_file_drop, item_id, resolve_preferred_monitor,
)
from frontengine.ui.runtime_lifetime import OwnedWidgetList, owned_action
from frontengine.utils.multi_language.retranslate import tr, translate
from frontengine.utils.web_url import next_page_index, normalize_web_url, parse_dashboard_urls

ZOOMS = (("50%", 0.5), ("75%", 0.75), ("100%", 1.0), ("125%", 1.25), ("150%", 1.5), ("200%", 2.0))
REFRESHES = (("30s", 30), ("1m", 60), ("5m", 300), ("15m", 900))
FILE_TYPES = (".html", ".htm")


class WEBSettingUI(OverlayPage):
    def __init__(self, *, lifetime) -> None:
        super().__init__("tab_web_text", "page_subtitle_web",
                         "Web", "Keep a web page on top of everything else.", lifetime=lifetime)
        self.web_widget_list = self.overlays
        # A dashboard opens several addresses at once and shows one of them at a time.
        self.dashboard_widgets: list = OwnedWidgetList(self.lifetime)
        self.dashboard_index = 0
        self._build_source()
        self._build_appearance()
        self.add_placement()
        self._build_dashboard()
        self.finish("web_setting_open_url", "Open the page")

    def _build_source(self) -> None:
        source = self.add_section("section_source", "Source")
        source.set_foldable(False)
        self.web_url_input = tr(QLineEdit(), "web_address_hint", "example.com, or a web page file on this computer",
                                "setPlaceholderText")
        self.web_url_input.returnPressed.connect(lambda: self.start())   # paste, Enter, open
        self.web_url_input.textChanged.connect(lambda _text: self.refresh_status())
        source.add_row("web_address_label", self.web_url_input, "Address")
        self.choose_file_button = tr(QPushButton(), "web_choose_file", "Choose a web page file...")
        self.choose_file_button.clicked.connect(self.choose_file)
        self.enable_input_checkbox = tr(QCheckBox(), "web_setting_open_enable_input", "Let me click and type in it")
        source.add_inline(self.choose_file_button, self.enable_input_checkbox)
        self._drop_filter = enable_file_drop(self, FILE_TYPES, self.show_file)

    def _build_appearance(self) -> None:
        appearance = self.add_section("section_appearance", "Appearance")
        self.add_opacity_row(appearance)
        self.zoom_combobox = QComboBox()
        for label, factor in ZOOMS:
            self.zoom_combobox.addItem(label, factor)
        self.zoom_combobox.setCurrentText("100%")
        self.zoom_combobox.currentIndexChanged.connect(self._zoom_changed)
        appearance.add_row("web_zoom_label", self.zoom_combobox, "Zoom")
        self.refresh_combobox = QComboBox()
        add_translated_item(self.refresh_combobox, "web_refresh_off", "Off", 0)
        for label, seconds in REFRESHES:
            self.refresh_combobox.addItem(label, seconds)
        self.refresh_combobox.currentIndexChanged.connect(self._refresh_changed)
        appearance.add_row("web_refresh_label", self.refresh_combobox, "Load it again every")

    def _build_dashboard(self) -> None:
        dashboard = self.add_section("web_dashboard_section", "Dashboard")
        dashboard.add_note("web_dashboard_note",
                           "Opens several addresses at once and shows one at a time, with the settings above.")
        self.dashboard_edit = tr(QPlainTextEdit(), "web_dashboard_hint",
                                 "One address per line; lines starting with # are ignored.", "setPlaceholderText")
        self.dashboard_edit.setMaximumHeight(90)
        dashboard.add_widget(self.dashboard_edit, "web_dashboard_label", "Addresses")
        self.dashboard_start_button = tr(QPushButton(), "web_dashboard_start", "Start the dashboard")
        self.dashboard_start_button.clicked.connect(self.start_dashboard)
        self.dashboard_next_button = tr(QPushButton(), "web_dashboard_next", "Next page")
        self.dashboard_next_button.clicked.connect(self.show_next_dashboard_page)
        dashboard.add_inline(self.dashboard_start_button, self.dashboard_next_button)

    # ----- what to open --------------------------------------------------------------------

    @property
    def open_file(self) -> bool:
        """Whether the address is the path of a file rather than something on the web."""
        return Path(self.web_url_input.text().strip()).is_absolute()

    @owned_action
    def choose_file(self) -> None:
        path, _ = self.lifetime.after_dialog(QFileDialog.getOpenFileName(
            self, translate("web_choose_file", "Choose a web page file..."), "", "HTML (*.html *.htm)"))
        if path:
            self.show_file(path)

    @owned_action
    def show_file(self, path: str) -> None:
        self.web_url_input.setText(str(Path(path)))
        self.start()

    def missing(self) -> Optional[Text]:
        return None if self.web_url_input.text().strip() else ("web_missing", "Type an address to start.")

    # ----- on screen -----------------------------------------------------------------------

    @owned_action
    def start(self) -> None:
        if self.missing():
            ask_for_input(self.web_url_input)        # no dialog to dismiss: the field asks for the address
            return
        self.present(lambda _monitor: self._create())

    def _create(self, url: Optional[str] = None) -> WebWidget:
        """The page typed in, or ``url``: a dashboard's addresses are never local files."""
        is_file = self.open_file and url is None
        address = self.web_url_input.text().strip() if url is None else url
        widget = WebWidget(address if is_file else normalize_web_url(address), is_file=is_file)
        widget.set_ui_variable(self.opacity_slider.value() / 100)
        widget.set_ui_window_flag(enable_input=self.enable_input_checkbox.isChecked(),
                                  show_on_bottom=self.show_on_bottom_checkbox.isChecked())
        widget.set_zoom(self.zoom_combobox.currentData())
        widget.set_auto_refresh(self.refresh_combobox.currentData())
        self.overlays.append(widget)
        return widget

    @owned_action
    def _zoom_changed(self, _index: int) -> None:
        self.change_latest(lambda widget: widget.set_zoom(self.zoom_combobox.currentData()))

    @owned_action
    def _refresh_changed(self, _index: int) -> None:
        self.change_latest(lambda widget: widget.set_auto_refresh(self.refresh_combobox.currentData()))

    def close_overlays(self) -> None:
        self.close_dashboard()
        super().close_overlays()

    # ----- dashboard -----------------------------------------------------------------------

    def dashboard_urls(self) -> list:
        return parse_dashboard_urls(self.dashboard_edit.toPlainText())

    @owned_action
    def start_dashboard(self) -> None:
        """Open every address but show only the first; the rest wait until they are switched to."""
        self.close_dashboard()
        urls = self.dashboard_urls()
        if not urls:
            ask_for_input(self.dashboard_edit)
            return
        index, screens = resolve_preferred_monitor(self.target_monitor_combobox), QGuiApplication.screens()
        monitor = screens[index] if index is not None and 0 <= index < len(screens) else None
        for url in urls:
            widget = self._create(url)
            self.dashboard_widgets.append(widget)
            self.place(widget, monitor)
        self.dashboard_index = 0
        self._apply_dashboard_visibility()
        self.show_latest(list(self.dashboard_widgets))

    @owned_action
    def show_next_dashboard_page(self) -> None:
        """The next page, round and round; nothing happens without a dashboard."""
        if not self._alive_dashboard_widgets():
            return
        self.dashboard_index = next_page_index(self.dashboard_index, len(self.dashboard_widgets))
        self._apply_dashboard_visibility()

    def close_dashboard(self) -> None:
        pages = list(self.dashboard_widgets)
        close_all(self.dashboard_widgets)
        for widget in pages:
            if widget in self.overlays and widget not in self.dashboard_widgets:
                self.overlays.remove(widget)
        self.dashboard_index = 0

    def _alive_dashboard_widgets(self) -> list:
        self.dashboard_widgets[:] = alive(self.dashboard_widgets)
        return self.dashboard_widgets

    @owned_action
    def _apply_dashboard_visibility(self) -> None:
        widgets = self._alive_dashboard_widgets()
        if not widgets:
            return
        self.dashboard_index = self.dashboard_index % len(widgets)
        for index, widget in enumerate(widgets):
            widget.held_back = index != self.dashboard_index          # not for "show all" to show
            if widget.held_back:
                widget.hide()
            else:
                widget.show()
                widget.raise_()

    def refresh_status(self, count: int = 0) -> None:
        super().refresh_status(count)
        self.dashboard_next_button.setEnabled(len(alive(self.dashboard_widgets)) > 1)

    # ----- presets -------------------------------------------------------------------------

    def get_state(self) -> dict:
        return {
            "opacity": self.opacity_slider.value(),
            "url": self.web_url_input.text(),
            "open_file": self.open_file,                 # tells a preset package to take the file along
            "enable_input": self.enable_input_checkbox.isChecked(),
            "zoom": self.zoom_combobox.currentText(),
            "refresh": item_id(self.refresh_combobox),
            "dashboard": self.dashboard_edit.toPlainText(),
            **self.placement_state(),
        }

    def set_state(self, state: dict) -> None:
        with self.restoring():
            apply_slider_state(state, ((self.opacity_slider, "opacity"),))
            apply_combobox_text_state(state, ((self.zoom_combobox, "zoom"), (self.refresh_combobox, "refresh")))
            apply_checkbox_state(state, ((self.enable_input_checkbox, "enable_input"),))
            if "url" in state:
                address = str(state.get("url") or "")
                if address and state.get("open_file") is True:    # older presets could hold a relative path
                    address = str(Path(address).absolute())
                self.web_url_input.setText(address)
            if state.get("dashboard") is not None:
                self.dashboard_edit.setPlainText(str(state["dashboard"]))
            self.apply_placement_state(state)
