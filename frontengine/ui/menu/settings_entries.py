"""The settings, once: what each is called, what it is for, what it does and how it stands now.

The Settings menu is built from this table and the Settings page lists it, both on the same
QActions, so a switch turned in one place has turned in the other. The page adds the note and
the state; the menu keeps to the names.
"""
from __future__ import annotations

from dataclasses import dataclass
import sys
from typing import TYPE_CHECKING, Callable, Optional

from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMenu

from frontengine.ui.dialog import (
    app_profile_dialog, preset_schedule_dialog, remote_control_dialog, reminder_dialog, rules_dialog,
    screen_privacy_dialog, screensaver_dialog, signage_dialog, smart_pause_dialog,
)
from frontengine.ui.menu import settings_actions as act
from frontengine.user_setting.preset_repository import PresetRepository
from frontengine.user_setting.user_setting_file import get_hotkey_bindings, user_setting_dict, write_user_setting
from frontengine.utils.autostart import autostart_service
from frontengine.utils.keep_awake.keep_awake import available as keep_awake_available
from frontengine.utils.multi_language.retranslate import retranslator, translate

if TYPE_CHECKING:
    from frontengine.ui.main_ui import FrontEngineMainUI

State = Callable[["FrontEngineMainUI"], str]


@dataclass(frozen=True)
class Choice:
    """One of several values, shown as a drop-down on the page."""

    options: Callable[["FrontEngineMainUI"], list[tuple[str, str]]]     # (value, label) in order
    current: Callable[["FrontEngineMainUI"], str]
    choose: Callable[["FrontEngineMainUI", str], object]


@dataclass(frozen=True)
class SettingsEntry:
    """A switch (``toggle``), a window or command (``run``) or one of several values (``choice``)."""

    name: str                                                        # its QAction is ui.<name>_action
    key: str
    fallback: str
    note: str = ""                                                   # English of settings_note_<name>
    run: Optional[Callable[["FrontEngineMainUI"], object]] = None
    toggle: Optional[Callable[["FrontEngineMainUI", bool], object]] = None
    checked: Callable[[], bool] = bool
    choice: Optional[Choice] = None
    state: Optional[State] = None
    usable: Callable[[], bool] = lambda: True
    in_menu: bool = True

    @property
    def note_key(self) -> str:
        return f"settings_note_{self.name}"


@dataclass(frozen=True)
class SettingsGroup:
    name: str
    key: str
    fallback: str
    entries: tuple[SettingsEntry, ...]


def _is_set(key: str) -> Callable[[], bool]:
    return lambda: bool(user_setting_dict.get(key))


def _on_off(enabled: Callable[[], object]) -> State:
    return lambda _ui: translate("settings_state_on", "On") if enabled() else translate("settings_state_off", "Off")


def _count(items: Callable[[], object]) -> State:
    def state(_ui) -> str:
        count = len(items())
        if not count:
            return translate("settings_state_none", "None yet")
        return translate("settings_state_count", "{count} set up").format(count=count)
    return state


def _smart_pause_on() -> bool:
    rules = smart_pause_dialog.current_rules()
    return bool(user_setting_dict.get("smart_pause", True)
                and (rules.get("fullscreen") or rules.get("battery") or rules.get("apps")))


def _theme_schedule_on() -> bool:
    schedule = user_setting_dict.get("theme_schedule")
    return bool(isinstance(schedule, dict) and schedule.get("enabled"))


def _from_actions(attribute: str) -> Choice:
    """The choice a group of exclusive menu actions already makes: ``{value: QAction}`` on the window."""
    def actions(ui) -> dict[str, QAction]:
        return getattr(ui, attribute, {})
    return Choice(
        options=lambda ui: [(value, action.text()) for value, action in actions(ui).items()],
        current=lambda ui: next((value for value, action in actions(ui).items() if action.isChecked()), ""),
        choose=lambda ui, value: actions(ui)[value].trigger())


def _choose_startup_preset(_ui, name: str) -> None:
    user_setting_dict["startup_preset"] = name
    write_user_setting()


def _startup_preset() -> str:
    name = user_setting_dict.get("startup_preset")
    return name if isinstance(name, str) else ""


def _startup_presets(_ui) -> list[tuple[str, str]]:
    """No preset, then the saved ones; one that is gone is still shown, being what is set."""
    names = PresetRepository().list_presets()
    chosen = _startup_preset()
    if chosen and chosen not in names:
        names.append(chosen)
    return [("", translate("settings_startup_preset_none", "None"))] + [(name, name) for name in names]


APPEARANCE = SettingsGroup("appearance", "section_appearance", "Appearance", (
    SettingsEntry("language", "menu_bar_language", "Language", "Changes at once, without a restart.",
                  choice=_from_actions("language_actions")),
    SettingsEntry("theme", "settings_menu_theme", "Theme", "For this window. Overlays keep their own look.",
                  choice=_from_actions("theme_actions")),
    SettingsEntry("wallpaper_backdrop", "settings_menu_wallpaper_backdrop", "Background from the desktop wallpaper",
                  "Your wallpaper, blurred, behind the window. Off shows a built-in picture.",
                  toggle=act.choose_backdrop, checked=lambda: user_setting_dict.get("wallpaper_backdrop") is not False),
    SettingsEntry("theme_schedule", "settings_menu_theme_schedule", "Scheduled day/night theme",
                  "Light by day and dark by night. While it is on, it wins over the theme above.",
                  toggle=act.toggle_theme_schedule, checked=_theme_schedule_on),
))

STARTUP = SettingsGroup("startup", "settings_group_startup", "Startup", (
    SettingsEntry("autostart", "settings_menu_autostart", act.AUTOSTART,
                  "FrontEngine opens when you sign in to the computer.",
                  toggle=act.toggle_autostart, checked=autostart_service.is_enabled),
    SettingsEntry("restore_session", "settings_menu_restore_session", "Restore last session",
                  "Every page keeps the settings you left it with. Overlays are not started again.",
                  toggle=lambda _ui, checked: act.toggle_restore_session(checked),
                  checked=_is_set("restore_last_session")),
    SettingsEntry("startup_preset", "preset_startup_title", "Startup preset",
                  "Applied each time FrontEngine starts, after the last session.",
                  choice=Choice(_startup_presets, lambda _ui: _startup_preset(), _choose_startup_preset),
                  in_menu=False),
))

AUTOMATION = SettingsGroup("automation", "settings_group_automation", "Automation", (
    SettingsEntry("smart_pause", "settings_menu_smart_pause", "Smart pause...",
                  "Hides overlays while an app is full screen, on battery, or while an app you name is in front.",
                  run=lambda ui: act.open_dialog(ui, smart_pause_dialog.SmartPauseDialog),
                  state=_on_off(_smart_pause_on)),
    SettingsEntry("app_profile", "settings_menu_app_profiles", "App profiles...",
                  "Applies a preset when an app you name comes to the front.",
                  run=lambda ui: act.open_dialog(ui, app_profile_dialog.AppProfileDialog),
                  state=_count(app_profile_dialog.current_profiles)),
    # The rules are re-read on every poll, so saving needs no service restart.
    SettingsEntry("rules", "settings_menu_rules", "Rules...",
                  "When the time, day and app match, does something: applies a preset, plays a scene, hides overlays.",
                  run=lambda ui: act.open_dialog(ui, rules_dialog.RulesDialog),
                  state=_count(rules_dialog.current_rules)),
    SettingsEntry("reminder", "settings_menu_reminders", "Reminders...",
                  "A small card to drink water or stretch, every so often or at a set time.",
                  run=lambda ui: act.open_dialog(ui, reminder_dialog.ReminderDialog),
                  state=_count(reminder_dialog.current_reminders)),
    SettingsEntry("preset_schedule", "settings_menu_preset_schedule", "Scheduled preset...",
                  "Applies a preset at a set time on the days you pick.",
                  run=lambda ui: act.run_dialog(preset_schedule_dialog.PresetScheduleDialog(ui)),
                  state=_on_off(lambda: preset_schedule_dialog.current_settings()["enabled"])),
    SettingsEntry("screensaver", "settings_menu_screensaver", "Screensaver...",
                  "Shows a video, picture or particles once the computer has been idle.",
                  run=lambda ui: act.run_dialog(screensaver_dialog.ScreensaverDialog(ui)),
                  state=_on_off(lambda: screensaver_dialog.current_settings()["enabled"])),
    SettingsEntry("signage", "settings_menu_signage", "Signage mode...",
                  "Goes through your presets one after another, for a screen nobody sits at.",
                  run=act.open_signage_dialog, state=_on_off(lambda: signage_dialog.current_settings()["enabled"])),
    SettingsEntry("keep_awake", "settings_menu_keep_awake", "Keep the screen awake",
                  "The display does not turn off by itself while FrontEngine runs.",
                  toggle=act.toggle_keep_awake, checked=_is_set("keep_awake"), usable=keep_awake_available),
))

KEYS = SettingsGroup("keys", "settings_group_keys", "Hotkeys and remote", (
    SettingsEntry("hotkey", "settings_menu_hotkeys", "Hotkeys...",
                  "They work in every app, and each can be given another combination.",
                  run=act.open_hotkey_dialog, state=_count(get_hotkey_bindings)),
    SettingsEntry("remote", "settings_menu_remote", "Remote control...",
                  "Your phone or a MIDI controller runs the same actions as the hotkeys.",
                  run=act.open_remote_dialog, state=_on_off(
                      lambda: remote_control_dialog.remote_enabled() or remote_control_dialog.current_bindings())),
))

PRIVACY = SettingsGroup("privacy", "settings_group_privacy", "Privacy and data", (
    SettingsEntry("screen_privacy", "settings_menu_screen_privacy", "Screen-sharing privacy...",
                  "Takes overlays out of the picture while a meeting app shares your screen.",
                  run=lambda ui: act.open_dialog(ui, screen_privacy_dialog.ScreenPrivacyDialog),
                  state=_on_off(lambda: screen_privacy_dialog.current_settings()["enabled"])),
    SettingsEntry("usage", "settings_menu_usage", "Screen time...",
                  "How long each app was in front. It stays on this computer.",
                  run=act.open_usage_dialog, state=_on_off(_is_set("usage_tracking"))),
    SettingsEntry("clipboard_toggle", "settings_menu_clipboard_record", "Record clipboard",
                  "Keeps the text you copy, in memory only unless you choose to save it.",
                  toggle=lambda ui, checked: ui.set_clipboard_history(checked), checked=_is_set("clipboard_history")),
    SettingsEntry("clipboard", "settings_menu_clipboard", "Clipboard history...",
                  "Copy something again, save the list or clear it.", run=act.open_clipboard_dialog),
    SettingsEntry("image_history", "image_history_title", "Image clipboard history",
                  "Pictures you copied. Off until you turn it on in its window.",
                  run=lambda ui: ui.open_image_history(),
                  state=_on_off(lambda: _enabled("image_clipboard_history"))),
    SettingsEntry("capture_history", "capture_history_title", "Capture history and search",
                  "Region captures to find again later. Off until you turn it on in its window.",
                  run=lambda ui: ui.open_capture_history(), state=_on_off(lambda: _enabled("capture_history"))),
    SettingsEntry("assets", "assets_title", "Asset library",
                  "Pictures, puppets and scenes you have added, with tags to find them by.",
                  run=lambda ui: ui.open_asset_library()),
    SettingsEntry("export", "settings_menu_export", act.EXPORT_SETTINGS, "Saves every setting to one file.",
                  run=act.export_settings),
    SettingsEntry("import", "settings_menu_import", act.IMPORT_SETTINGS,
                  "Replaces your settings with those in a file.", run=act.import_settings),
))

ADVANCED = SettingsGroup("advanced", "settings_group_advanced", "Advanced", (
    SettingsEntry("render_backend", "render_backend", "Overlay rendering",
                  "Automatic suits most computers. Try the others if an overlay is black or flickers.",
                  choice=_from_actions("render_actions")),
    SettingsEntry("render_status", "render_status", "Rendering status...",
                  "How each overlay on screen is being drawn.", run=act.show_render_status),
    SettingsEntry("plugins", "settings_menu_plugins", act.PLUGINS,
                  "Plugins are programs with the same access as FrontEngine. They load at the next start.",
                  toggle=act.toggle_plugins, checked=_is_set("load_plugins")),
    SettingsEntry("plugin_revoke", "plugin_revoke", "Revoke plugin grants...",
                  "Every plugin has to ask again before it is loaded.", run=act.revoke_plugin_grants),
    SettingsEntry("macos", "macos_permissions", "macOS permissions and capabilities",
                  "What macOS allows FrontEngine to do.", run=act.show_macos_capabilities,
                  usable=lambda: sys.platform == "darwin"),
))

GROUPS = (APPEARANCE, STARTUP, AUTOMATION, KEYS, PRIVACY, ADVANCED)


def _enabled(key: str) -> bool:
    stored = user_setting_dict.get(key)
    return bool(isinstance(stored, dict) and stored.get("enabled"))


def shown(entry: SettingsEntry) -> bool:
    """An entry of another platform is left out; one this computer cannot do is shown greyed."""
    return entry.name != "macos" or entry.usable()


def add_action(ui: "FrontEngineMainUI", menu: QMenu, entry: SettingsEntry) -> QAction:
    """The entry's one QAction, in ``menu`` and on the window as ``<name>_action``."""
    action = QAction(translate(entry.key, entry.fallback), menu)
    retranslator.bind(action, entry.key, entry.fallback)
    if entry.toggle is not None:
        action.setCheckable(True)
        action.setChecked(entry.checked())
        action.toggled.connect(lambda checked: entry.toggle(ui, checked))
    else:
        action.triggered.connect(lambda: entry.run(ui))
    action.setEnabled(entry.usable())
    menu.addAction(action)
    setattr(ui, f"{entry.name}_action", action)
    ui.settings_actions[entry.name] = action
    return action
