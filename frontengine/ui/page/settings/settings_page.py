"""The Settings page: how FrontEngine itself looks, starts and behaves, in one place.

It lists what the Settings menu holds, on the menu's own QActions (``ui/menu/settings_entries.py``),
with a line about each and how it stands now. What an overlay looks like is set on that overlay's
own page, not here.
"""
from __future__ import annotations

from typing import TYPE_CHECKING, Iterable

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QVBoxLayout, QWidget

from frontengine.ui.page.layout_kit import SettingPage
from frontengine.ui.page.settings.setting_row import SIDE, SettingRow
from frontengine.utils.multi_language.retranslate import retranslator

if TYPE_CHECKING:
    from frontengine.ui.main_ui import FrontEngineMainUI
    from frontengine.ui.menu.settings_entries import SettingsGroup


class SettingsPage(SettingPage):
    """Filled by ``populate`` once the menus exist: their actions are what it shows."""

    def __init__(self, *, lifetime) -> None:
        super().__init__(
            "tab_settings_text", "page_settings_subtitle", "Settings",
            "How FrontEngine itself looks, starts and behaves. Each overlay is set up on its own page.",
            lifetime=lifetime)
        self.rows: dict[str, SettingRow] = {}
        self._refresh_timer = QTimer(self)               # one refresh for a burst of changed actions
        self._refresh_timer.setSingleShot(True)
        self._refresh_timer.timeout.connect(self.refresh)

    def populate(self, ui: "FrontEngineMainUI", groups: Iterable["SettingsGroup"], shown) -> None:
        for group in groups:
            section = self.add_content_section(group.key, group.fallback)
            section.set_row_inset(SIDE)
            holder = QWidget()
            column = QVBoxLayout(holder)
            column.setContentsMargins(0, 0, 0, 0)
            column.setSpacing(0)
            entries = [entry for entry in group.entries if shown(entry)]
            for entry in entries:
                row = self.rows[entry.name] = SettingRow(ui, entry, entry is entries[0])
                column.addWidget(row)
            section.add_widget(holder)
        self.finish_body()
        for action in (*ui.settings_actions.values(), *ui.theme_actions.values(), *ui.language_actions.values(),
                       *ui.render_actions.values()):
            action.changed.connect(self._refresh_timer.start)
            action.triggered.connect(self._refresh_timer.start)   # after its window has been closed
        retranslator.bind_call(self.refresh)

    def refresh(self) -> None:
        for row in self.rows.values():
            row.refresh()

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self.refresh()                           # presets, rules and the like change on other pages
