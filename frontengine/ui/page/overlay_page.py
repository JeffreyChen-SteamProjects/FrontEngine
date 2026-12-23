"""What every page that puts one kind of overlay on screen has in common.

Where it goes, a start button, a button that closes what the page itself opened, and settings that
change the overlay while it is on screen. Such a change goes to what was shown last: starting another
one leaves the earlier ones as they are.
"""
from __future__ import annotations

from contextlib import contextmanager
from typing import Callable, Optional

from PySide6.QtCore import QPoint
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QCheckBox, QLabel, QPushButton, QWidget

from frontengine.ui.page.layout_kit import Section, SettingPage
from frontengine.ui.page.page_overlays import PageOverlays, alive, close_all
from frontengine.ui.page.utils import (
    apply_checkbox_state, apply_target_monitor_state, build_target_monitor_combobox,
    dispatch_to_monitors, resolve_everywhere, resolve_preferred_monitor, resolve_span, select_all_screens,
    target_monitor_state,
)
from frontengine.ui.page.value_slider import ValueSlider
from frontengine.ui.runtime_lifetime import OwnedWidgetList, owned_action
from frontengine.ui.stage.layer import place_at
from frontengine.utils.multi_language.retranslate import retranslator, tr

Text = tuple[str, str]                      # a language key and its English
READY: Text = ("Ready", "Ready")


class OverlayPage(SettingPage):
    close_text: Text = ("page_close_own", "Close ({count})")
    live_text: Text = ("page_status_live", "On screen. Changes made here show on it.")

    def __init__(self, title_key: str, subtitle_key: str, title: str, subtitle: str, *, lifetime) -> None:
        super().__init__(title_key, subtitle_key, title, subtitle, lifetime=lifetime)
        self.overlays = OwnedWidgetList(self.lifetime)
        self.fullscreen_checkbox: Optional[QCheckBox] = None
        self.show_on_bottom_checkbox: Optional[QCheckBox] = None
        self._latest: list[QWidget] = []        # what the last start put up, one per screen
        self._restoring = False
        self._at: Optional[QPoint] = None       # where on the desktop, instead of what the page says

    # ----- building ------------------------------------------------------------------------

    def add_opacity_row(self, section: Section) -> None:
        self.opacity_slider = ValueSlider(1, 100, 20)
        self.opacity_slider.valueChanged.connect(self._opacity_changed)
        section.add_slider_row("Opacity", self.opacity_slider, self.opacity_slider.value_label, "Opacity")

    def add_placement(self, *extra: QWidget, fullscreen: bool = False, bottom: bool = True) -> Section:
        """Which screen, and how the overlay sits there."""
        section = self.add_section("section_where", "Where")
        self.target_monitor_combobox = build_target_monitor_combobox(everywhere=True)
        section.add_row("target_monitor_label", self.target_monitor_combobox, "Show on")
        switches = []
        if fullscreen:
            self.fullscreen_checkbox = tr(QCheckBox(), "fullscreen_checkbox_label", "Fill the screen")
            self.fullscreen_checkbox.setChecked(True)
            switches.append(self.fullscreen_checkbox)
        if bottom:
            self.show_on_bottom_checkbox = tr(QCheckBox(), "Show on bottom", "Behind other windows")
            switches.append(self.show_on_bottom_checkbox)
        switches.extend(extra)
        if switches:
            section.add_inline(*switches)
        return section

    def finish(self, key: str, fallback: str) -> None:
        """Close the body and lay out the footer; ``key`` names the start button."""
        self.finish_body()
        self.start_button = tr(QPushButton(), key, fallback)
        self.start_button.clicked.connect(self.start)
        self.ready_label = QLabel()
        self.on_screen = PageOverlays(lambda: len(alive(self.overlays)), self.close_overlays, *self.close_text)
        self.on_screen.changed.connect(self.refresh_status)
        self.lifetime.connect_owned(self.lifetime.overlay_added, self._overlay_added)
        self.set_footer(primary=self.start_button, status=self.ready_label, extra=[self.on_screen])
        self.refresh_status()

    # ----- on screen -----------------------------------------------------------------------

    @property
    def everywhere(self) -> bool:
        """Whether every screen gets a copy."""
        return resolve_everywhere(self.target_monitor_combobox)

    @owned_action
    def start(self) -> None:
        """Put it on screen, or ask for what is missing."""
        raise NotImplementedError

    @owned_action
    def present(self, create: Callable[[object], QWidget]) -> list[QWidget]:
        """Create one overlay per chosen screen and show it there; settings now follow these."""
        shown: list[QWidget] = []
        if self._at is not None:
            screen = QGuiApplication.screenAt(self._at) or QGuiApplication.primaryScreen()
            shown.append(create(screen))
            place_at(shown[0], self._at, screen)
            self.show_latest(shown)
            return shown

        def factory(monitor):
            widget = create(monitor)
            shown.append(widget)
            return widget

        dispatch_to_monitors(
            parent=self, show_all_screen=self.everywhere, factory=factory,
            present_primary=self.place, present_on_monitor=self.place,
            preferred_monitor_index=resolve_preferred_monitor(self.target_monitor_combobox),
            span_all_screens=resolve_span(self.target_monitor_combobox))
        if shown:
            self.show_latest(shown)
        return shown

    @contextmanager
    def placed_at(self, point: QPoint):
        """What is started meanwhile goes to this place on the desktop, as one window."""
        self._at = point
        try:
            yield
        finally:
            self._at = None

    def show_latest(self, widgets: list[QWidget]) -> None:
        """From here on the settings change these."""
        self._latest = widgets
        self.refresh_status()

    def place(self, widget: QWidget, monitor=None, _index: int = 0) -> None:
        if monitor is not None:
            widget.setScreen(monitor)
        if self.fullscreen_checkbox is None or self.fullscreen_checkbox.isChecked():
            if monitor is not None:
                widget.move(monitor.availableGeometry().topLeft())
            widget.showFullScreen()
            return
        if monitor is not None:
            widget.move(monitor.availableGeometry().center() - widget.rect().center())
        widget.show()

    @property
    def latest(self) -> list[QWidget]:
        """What the settings change while it is on screen."""
        return [widget for widget in alive(self._latest) if widget in self.overlays]

    def change_latest(self, change: Callable[[QWidget], object]) -> None:
        if self._restoring:
            return
        for widget in self.latest:
            change(widget)
            widget.update()

    @contextmanager
    def restoring(self):
        """A preset sets the page up; it does not touch what is already on screen."""
        self._restoring = True
        try:
            yield
        finally:
            self._restoring = False

    def close_overlays(self) -> None:
        close_all(self.overlays)

    @owned_action
    def _opacity_changed(self, percent: int) -> None:
        self.change_latest(lambda widget: widget.set_ui_variable(percent / 100))

    def _overlay_added(self, _widget) -> None:
        self.on_screen.refresh()

    # ----- the status line -----------------------------------------------------------------

    def missing(self) -> Optional[Text]:
        """What has to be filled in before anything can be shown; None when nothing is."""
        return None

    def has_playable_source(self) -> bool:
        """Whether ``start`` would show something without asking first; the screensaver runs unattended."""
        return self.missing() is None

    def refresh_status(self, _count: int = 0) -> None:
        self.say(*(self.live_text if self.latest else (self.missing() or READY)))

    def say(self, key: str, fallback: str) -> None:
        retranslator.set_text(self.ready_label, key, fallback)

    # ----- presets -------------------------------------------------------------------------

    def placement_state(self) -> dict:
        state = {"show_on_all_screen": self.everywhere,
                 "target_monitor": "here" if self.everywhere else target_monitor_state(self.target_monitor_combobox)}
        for checkbox, key in self._placement_switches():
            state[key] = checkbox.isChecked()
        return state

    def apply_placement_state(self, state: dict) -> None:
        if "show_on_all_screen" in state:
            select_all_screens(self.target_monitor_combobox, bool(state["show_on_all_screen"]))
        # A preset from before the two were one choice can hold both; every screen won then as well.
        if not state.get("show_on_all_screen") or state.get("target_monitor") == "span":
            apply_target_monitor_state(self.target_monitor_combobox, state.get("target_monitor"))
        apply_checkbox_state(state, self._placement_switches())

    def _placement_switches(self) -> list:
        return [(checkbox, key) for checkbox, key in ((self.show_on_bottom_checkbox, "show_on_bottom"),
                                                      (self.fullscreen_checkbox, "fullscreen")) if checkbox is not None]

