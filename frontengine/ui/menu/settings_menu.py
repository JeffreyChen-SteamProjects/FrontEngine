"""The Settings menu: language and theme, the page with everything, and a submenu for each group."""
from __future__ import annotations

from typing import TYPE_CHECKING, Callable

from PySide6.QtGui import QAction, QActionGroup
from PySide6.QtWidgets import QMenu

from frontengine.ui.menu import settings_actions as act
from frontengine.ui.menu.settings_entries import (
    ADVANCED, APPEARANCE, AUTOMATION, KEYS, PRIVACY, STARTUP, SettingsGroup, add_action, shown,
)
from frontengine.ui.style.tokens import normalise_theme
from frontengine.user_setting.user_setting_file import user_setting_dict
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.retranslate import retranslator, translate

if TYPE_CHECKING:
    from frontengine.ui.main_ui import FrontEngineMainUI

SETTINGS_PAGE = "tab_settings_text"
THEMES = (("system", "settings_menu_theme_system", "Follow system"),
          ("light", "settings_menu_theme_light", "Light"),
          ("dark", "settings_menu_theme_dark", "Dark"))
BACKENDS = (("auto", "render_auto", "Auto"), ("gpu", "render_gpu", "GPU"), ("software", "render_software", "Software"))


def _submenu(menu: QMenu, key: str, fallback: str) -> QMenu:
    submenu = menu.addMenu(translate(key, fallback))
    retranslator.bind(submenu, key, fallback, "setTitle")
    return submenu


def _add_choice(menu: QMenu, choices, current: str, choose: Callable[[str], object]) -> dict[str, QAction]:
    """Exclusive entries, the current one ticked; ``{value: action}`` for whoever else shows the choice."""
    group = QActionGroup(menu)
    group.setExclusive(True)
    actions = {}
    for value, key, fallback in choices:
        action = QAction(translate(key, fallback), menu)
        retranslator.bind(action, key, fallback)
        action.setCheckable(True)
        action.setChecked(value == current)
        action.triggered.connect(lambda _checked=False, value=value: choose(value))
        group.addAction(action)
        menu.addAction(action)
        actions[value] = action
    return actions


def _add_entries(ui: "FrontEngineMainUI", menu: QMenu, group: SettingsGroup) -> None:
    for entry in group.entries:
        if entry.in_menu and entry.choice is None and shown(entry):
            add_action(ui, menu, entry)


def build_settings_menu(ui: "FrontEngineMainUI") -> None:
    """Build the menu and every settings QAction; the Settings page shows the same ones."""
    front_engine_logger.info(f"[SettingsMenu] build_settings_menu | ui={ui}")
    menu = ui.settings_menu = _submenu(ui.menu_bar, "menu_bar_settings", "Settings")
    ui.settings_actions = {}

    theme_menu = _submenu(menu, "settings_menu_theme", "Theme")
    ui.theme_actions = _add_choice(theme_menu, THEMES, normalise_theme(user_setting_dict.get("theme")),
                                   lambda theme: act.choose_theme(ui, theme))
    theme_menu.addSeparator()
    _add_entries(ui, theme_menu, APPEARANCE)

    menu.addSeparator()
    everything = QAction(translate("settings_menu_all", "All settings..."), menu)
    retranslator.bind(everything, "settings_menu_all", "All settings...")
    everything.triggered.connect(lambda: _open_page(ui))
    menu.addAction(everything)
    ui.all_settings_action = everything
    menu.addSeparator()

    for group in (STARTUP, AUTOMATION, KEYS, PRIVACY, ADVANCED):
        submenu = _submenu(menu, group.key, group.fallback)
        if group is ADVANCED:
            render_menu = _submenu(submenu, "render_backend", "Overlay rendering")
            ui.render_actions = _add_choice(render_menu, BACKENDS, user_setting_dict.get("render_backend", "auto"),
                                            lambda backend: act.set_render_backend(ui, backend))
        _add_entries(ui, submenu, group)


def _open_page(ui: "FrontEngineMainUI") -> None:
    ui.bring_to_front()
    ui.sidebar.select_page_id(SETTINGS_PAGE)
