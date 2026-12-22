"""What each entry of the Settings menu and the Settings page does.

The menu and the page run the same functions through the same QActions
(``settings_entries.py``), so neither can do something the other does not.
"""
from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

from PySide6.QtWidgets import QDialog, QFileDialog, QMessageBox

from frontengine.ui.dialog.clipboard_dialog import ClipboardDialog
from frontengine.ui.dialog.hotkey_settings_dialog import HotkeySettingsDialog
from frontengine.ui.dialog.remote_control_dialog import RemoteControlDialog
from frontengine.ui.dialog.signage_dialog import SignageDialog
from frontengine.ui.dialog.usage_report_dialog import UsageReportDialog
from frontengine.user_setting.user_setting_file import (
    export_user_setting,
    import_user_setting,
    user_setting_dict,
    write_user_setting,
)
from frontengine.utils.autostart import autostart_service
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.retranslate import translate

if TYPE_CHECKING:
    from frontengine.ui.main_ui import FrontEngineMainUI

# The same wording names the entry and titles its message box.
AUTOSTART = "Start with the system"
PLUGINS = "Load plugins (advanced)"
EXPORT_SETTINGS = "Export settings..."
IMPORT_SETTINGS = "Import settings..."


def dispose(dialog: QDialog) -> None:
    """
    對話框用完就排定銷毀。它們的 parent 是主視窗，也就是說 C++ 這邊由主視窗
    持有——放掉 Python 參考什麼都不會發生，每開一次設定就多留一個活著的對話框
    （連同它抓著的剪貼簿內容）直到程式結束。用 deleteLater 而不是
    WA_DeleteOnClose：exec() 回來之後呼叫端還要讀 dialog.settings()。
    Schedule the dialog for destruction once it is done with. They are parented
    to the main window, so C++ owns them: dropping the Python reference does
    nothing, and every visit to the menu left another live dialog - along with
    whatever clipboard text it held - alive until the process ended.
    deleteLater rather than WA_DeleteOnClose, because callers still read
    dialog.settings() after exec() returns.
    """
    dialog.deleteLater()


def run_dialog(dialog: QDialog) -> None:
    """Run a self-saving settings dialog, then release it."""
    dialog.exec()
    dispose(dialog)


def toggle_keep_awake(ui: "FrontEngineMainUI", enabled: bool) -> None:
    """開關保持喚醒，並把選擇記下來。做不到時把勾勾拿掉，不要留一個假的開著。"""
    service = getattr(ui, "keep_awake", None)
    if service is None:
        return
    if enabled and not service.enable():
        # 開不起來就把選單的勾勾收回去：勾著卻沒生效比沒有這個選項更糟。
        # If it could not be held, untick: a ticked box that does nothing is
        # worse than no box at all.
        action = getattr(ui, "keep_awake_action", None)
        if action is not None:
            action.setChecked(False)
        return
    if not enabled:
        service.disable()
    user_setting_dict["keep_awake"] = bool(enabled)
    write_user_setting()


def open_signage_dialog(ui: "FrontEngineMainUI") -> None:
    """開看板設定；按下確定後立刻套用新的輪播狀態。"""
    front_engine_logger.info("[SettingsMenu] open SignageDialog")
    dialog = SignageDialog(ui)
    accepted = dialog.exec() == QDialog.DialogCode.Accepted
    if accepted:
        if dialog.settings().get("enabled"):
            ui.start_signage()
        else:
            ui.stop_signage()
    dispose(dialog)


def open_remote_dialog(ui: "FrontEngineMainUI") -> None:
    """開遙控設定，並把它接上 MIDI 的「學習」流程。"""
    front_engine_logger.info("[SettingsMenu] open RemoteControlDialog")
    dialog = RemoteControlDialog(ui, remote=getattr(ui, "remote_server", None),
                                 midi=getattr(ui, "midi_input", None))
    ui.remote_dialog = dialog
    dialog.exec()
    ui.remote_dialog = None
    dispose(dialog)


def open_usage_dialog(ui: "FrontEngineMainUI") -> None:
    """開使用時間報告；開關與清除都由對話框直接作用在主視窗的服務上。"""
    front_engine_logger.info("[SettingsMenu] open UsageReportDialog")
    dialog = UsageReportDialog(
        ui.usage_tracker, ui,
        enabled=bool(user_setting_dict.get("usage_tracking")),
        on_toggle=ui.set_usage_tracking)
    dialog.exec()
    dispose(dialog)


def open_clipboard_dialog(ui: "FrontEngineMainUI") -> None:
    """開剪貼簿歷史。"""
    front_engine_logger.info("[SettingsMenu] open ClipboardDialog")
    dialog = ClipboardDialog(ui.clipboard_history, ui)
    dialog.exec()
    dispose(dialog)


def open_dialog(ui: "FrontEngineMainUI", dialog_class) -> bool:
    """
    開一個設定對話框並回傳使用者是否按下確定。三個規則類對話框都自己負責寫回
    設定，這裡只管開窗與記錄。
    Open one of the rule dialogs and report whether it was accepted. Each dialog
    persists its own settings; this only opens it and logs the outcome.
    """
    front_engine_logger.info(f"[SettingsMenu] open {dialog_class.__name__}")
    dialog = dialog_class(ui)
    accepted = dialog.exec() == QDialog.DialogCode.Accepted
    if accepted:
        refresh = getattr(ui, "refresh_rule_services", None)
        if refresh is not None:
            refresh()
    dispose(dialog)
    return accepted


def toggle_autostart(ui: "FrontEngineMainUI", enabled: bool) -> None:
    """開關開機自動啟動；設定失敗時把勾選狀態改回去並告知使用者。"""
    if autostart_service.set_enabled(enabled):
        return
    action = getattr(ui, "autostart_action", None)
    if action is not None:
        action.blockSignals(True)
        action.setChecked(not enabled)
        action.blockSignals(False)
    QMessageBox.warning(
        ui,
        translate("settings_menu_autostart", AUTOSTART),
        translate("settings_autostart_failed", "Could not change the autostart setting."),
    )


def toggle_restore_session(enabled: bool) -> None:
    """開關「還原上次工作階段」。"""
    user_setting_dict["restore_last_session"] = bool(enabled)
    write_user_setting()


def toggle_plugins(ui: "FrontEngineMainUI", enabled: bool) -> None:
    """
    開關外掛載入。外掛是 Python 程式、與本程式同權限，無法沙箱化，
    因此開啟時明確告知風險，並在下次啟動才生效。
    Toggle plugin loading. Plugins are Python and run with this application's
    own privileges — they cannot be sandboxed — so say so plainly when it is
    switched on. It takes effect on the next launch.
    """
    user_setting_dict["load_plugins"] = bool(enabled)
    write_user_setting()
    if enabled:
        QMessageBox.warning(
            ui,
            translate("settings_menu_plugins", PLUGINS),
            translate("settings_plugins_warning",
               "Plugins are Python code and run with the same privileges as FrontEngine. "
               "Only install plugins you trust. Takes effect on the next launch."),
        )


def revoke_plugin_grants(ui) -> None:
    user_setting_dict['plugin_grants'] = {}
    write_user_setting()
    QMessageBox.information(ui, translate('plugin_grant_title', 'Plugin permissions'),
                            translate('plugin_revoked', 'Plugin grants revoked. Restart to unload running plugins.'))


def set_render_backend(ui, backend: str) -> None:
    user_setting_dict['render_backend'] = backend
    write_user_setting()
    def apply(widget):
        setter = getattr(widget, 'set_render_backend', None)
        if setter:
            setter(backend)
    ui.control_center_ui._for_each_overlay(apply)


def show_render_status(ui) -> None:
    lines = []
    def collect(widget):
        if hasattr(widget, 'render_backend'):
            lines.append(f'{type(widget).__name__}: {widget.render_backend} '
                         f'{getattr(widget, "render_failure_reason", "")}')
    ui.control_center_ui._for_each_overlay(collect)
    QMessageBox.information(ui, translate('render_status', 'Rendering status...'),
                            '\n'.join(lines) or translate('render_no_overlays', 'No composited overlays are open.'))


def choose_backdrop(ui: "FrontEngineMainUI", use: bool) -> None:
    ui.set_wallpaper_backdrop(use)
    write_user_setting()


def choose_theme(ui: "FrontEngineMainUI", theme: str) -> None:
    ui._apply_theme(theme)
    write_user_setting()


def toggle_theme_schedule(ui: "FrontEngineMainUI", enabled: bool) -> None:
    """啟用/停用排程主題並立即套用 / Enable/disable scheduled theme and apply now."""
    front_engine_logger.info(f"[SettingsMenu] toggle theme schedule | enabled={enabled}")
    schedule = user_setting_dict.get("theme_schedule")
    if not isinstance(schedule, dict):
        from frontengine.utils.theme_schedule.theme_schedule_service import DEFAULT_THEME_SCHEDULE

        schedule = dict(DEFAULT_THEME_SCHEDULE)
        user_setting_dict["theme_schedule"] = schedule
    schedule["enabled"] = bool(enabled)
    write_user_setting()
    service = getattr(ui, "theme_schedule_service", None)
    if not enabled:
        ui._apply_theme(user_setting_dict.get("theme"))   # back to the user's own theme
    elif service is not None:
        service.refresh()    # apply the scheduled theme immediately when enabling


def open_hotkey_dialog(ui: "FrontEngineMainUI") -> None:
    dialog = HotkeySettingsDialog(ui)
    if dialog.exec() == QDialog.DialogCode.Accepted:
        ui.reload_hotkeys()
    dispose(dialog)


def export_settings(ui: "FrontEngineMainUI") -> None:
    title = translate("settings_menu_export", EXPORT_SETTINGS)
    destination, _ok = QFileDialog.getSaveFileName(
        ui, title, "frontengine_settings.json", translate("settings_file_filter", "Settings files (*.json)")
    )
    if not destination:
        return
    try:
        export_user_setting(Path(destination))
    except (OSError, ValueError) as error:
        QMessageBox.warning(ui, title, str(error))
        return
    QMessageBox.information(ui, title, translate("settings_exported", "Settings exported."))


def import_settings(ui: "FrontEngineMainUI") -> None:
    title = translate("settings_menu_import", IMPORT_SETTINGS)
    source, _ok = QFileDialog.getOpenFileName(
        ui, title, "", translate("settings_file_filter", "Settings files (*.json)")
    )
    if not source:
        return
    try:
        import_user_setting(Path(source))
    except (OSError, ValueError) as error:
        QMessageBox.warning(ui, title, str(error))
        return
    # Hotkeys can be re-applied live; language/theme need a restart.
    if hasattr(ui, "reload_hotkeys"):
        ui.reload_hotkeys()
    QMessageBox.information(
        ui, title, translate("settings_imported", "Settings imported. Restart to apply theme/language.")
    )


def show_macos_capabilities(ui) -> None:
    """Show current TCC permissions and unsupported public API operations."""
    from frontengine.utils.macos.backend import get_backend
    backend = get_backend()
    lines = []
    for name in ('screen_capture', 'system_audio', 'window_geometry', 'window_move',
                 'microphone', 'midi', 'media_keys', 'global_hotkey', 'foreign_opacity',
                 'foreign_topmost', 'spaces', 'capture_exclusion'):
        capability = backend.capability(name)
        status = 'unavailable' if capability.supported else 'unsupported'
        if capability.available:
            status = 'available'
        lines.append(f"{translate('macos_' + name, name)}: {translate('macos_status_' + status, status)}"
                     + (f"\n  {capability.reason}" if capability.reason else ''))
    QMessageBox.information(ui, translate('macos_permissions', 'macOS permissions and capabilities'), '\n'.join(lines))
