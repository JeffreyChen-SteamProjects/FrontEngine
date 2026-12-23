from PySide6.QtCore import Signal
from frontengine.ui.runtime_lifetime import (CloseDisposition, DefaultSettingsLifetime, MainRuntimeInUse, RuntimeState, owned_callback)
from frontengine.user_setting.storage_session import StorageInUse, StorageUnavailable
import os
import sys
from os import getcwd
from pathlib import Path
from typing import Any, Dict, Optional, Type

from PySide6.QtCore import QByteArray, QTimer
from PySide6.QtGui import QGuiApplication, QIcon, Qt, QAction, QKeySequence, QResizeEvent, QShortcut
from PySide6.QtWidgets import (
    QMainWindow, QApplication, QGridLayout, QHBoxLayout, QStackedWidget, QStyle,
    QMenuBar, QWidget, QMessageBox, QLayout, QVBoxLayout,
)

from frontengine.ui.nav.sidebar import NavigationSidebar
from frontengine.ui.nav.shell import (
    FOLD_SHORTCUT, NARROW_SEARCH, NARROW_STATUS, NARROW_WINDOW, CommandSearchButton, HeaderEnd, HeaderStart,
    NavigationPanel, OverlayStatusBar,
)
from frontengine.ui.nav.workspace import BESIDE, FULL, STAGE, Workspace
from frontengine.ui.stage.stage_view import StageView
from frontengine.ui.style.app_style import apply_app_style
from frontengine.ui.style.tokens import normalise_theme

from frontengine.show.shortcuts.shortcut_sheet import build_sheet
from frontengine.show.toast.toast_widget import show_toast
from frontengine.system_tray.extend_system_tray import ExtendSystemTray
from frontengine.ui.menu.help_menu import build_help_menu
from frontengine.ui.menu.language_menu import build_language_menu
from frontengine.ui.menu.preset_menu import (
    apply_named_preset, apply_startup_preset, build_preset_menu, restore_last_session,
    save_last_session, save_preset,
)
from frontengine.ui import media_routes
from frontengine.ui.menu.settings_entries import GROUPS as SETTINGS_GROUPS, shown as setting_shown
from frontengine.ui.menu.settings_menu import build_settings_menu
from frontengine.ui.page.control_center.control_center_ui import ControlCenterUI, capture_report_message
from frontengine.ui.page.control_center.overlay_entries import OverlayKind
from frontengine.ui.page.focus.focus_setting_ui import FocusSettingUI
from frontengine.ui.page.gif.gif_setting_ui import GIFSettingUI
from frontengine.ui.page.image.image_setting_ui import ImageSettingUI
from frontengine.ui.page.particle.particle_setting_ui import ParticleSettingUI
from frontengine.ui.page.pet.pet_setting_ui import PetSettingUI
from frontengine.ui.page.pet_game.home_page import PetHomePage
from frontengine.ui.menu.features_menu import build_features_menu, open_page
from frontengine.ui.page.scene_setting.scene_setting_ui import SceneSettingUI
from frontengine.ui.page.presentation.presentation_setting_ui import PresentationSettingUI
from frontengine.ui.page.screen_care.screen_care_setting_ui import ScreenCareSettingUI
from frontengine.ui.page.settings.settings_page import SettingsPage
from frontengine.ui.page.sound_player.sound_player_setting_ui import SoundPlayerSettingUI
from frontengine.ui.page.start.start_page import HomeSummary, RecentFile, StartPage, StartSources
from frontengine.ui.page.text.text_setting_ui import TextSettingUI
from frontengine.ui.page.tools.tools_setting_ui import ToolsSettingUI
from frontengine.ui.page.video.video_setting_ui import VideoSettingUI
from frontengine.ui.page.wallpaper.wallpaper_setting_ui import WallpaperSettingUI
from frontengine.ui.page.web.web_setting_ui import WEBSettingUI
from frontengine.ui.page.widgets.widgets_setting_ui import WidgetsSettingUI
from frontengine.user_setting.preset_repository import PresetRepository
from frontengine.user_setting.user_setting_file import (
    import_waits_for_restart,
    get_hotkey_bindings,
    is_stored,
    read_user_setting,
    user_setting_dict,
    write_user_setting,
)
from frontengine.utils.autostart import autostart_service
from frontengine.utils.steam.steam_language import steam_language
from frontengine.utils.workshop.workshop_service import WorkshopService
from frontengine.utils.critical_exit.critical_exit import CriticalExit
from frontengine.utils.critical_exit.win32_vk import keyboard_keys_table
from frontengine.utils.hotkey.hotkey_service import HotkeyService
from frontengine.utils.actions.action_registry import Action, ActionRegistry
from frontengine.utils.actions.deferred_action import DeferredAction
from frontengine.utils.actions.command_history import CommandHistory
from frontengine.ui.dialog.command_palette_dialog import CommandPaletteDialog
from frontengine.utils.keep_awake.keep_awake import KeepAwake
from frontengine.utils.media_keys.media_keys import send_media_key
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.language_wrapper import language_wrapper
from frontengine.utils.multi_language.qt_texts import qt_texts
from frontengine.utils.multi_language.retranslate import retranslator, translate
from frontengine.utils.plugins.plugin_loader import load_plugins
from frontengine.utils.preset_schedule.preset_schedule_service import PresetScheduleService
from frontengine.ui.dialog.remote_control_dialog import (
    MIDI_KEY, current_bindings, remote_enabled,
)
from frontengine.ui.dialog.screen_privacy_dialog import current_settings as current_privacy_settings
from frontengine.ui.dialog.signage_dialog import current_settings as current_signage_settings
from frontengine.utils.signage.signage_service import SignageService
from frontengine.utils.midi.midi_input import MidiInput, binding_key
from frontengine.utils.remote.remote_server import RemoteServer
from frontengine.ui.dialog.hotkey_settings_dialog import action_label as hotkey_action_label
from frontengine.ui.dialog.smart_pause_dialog import current_rules
from frontengine.utils.screen_privacy.share_watch import ShareWatchService
from frontengine.utils.screensaver.screensaver_service import ScreensaverService
from frontengine.utils.app_profile.app_profile_service import AppProfileService
from frontengine.utils.clipboard.clipboard_history import DEFAULT_LIMIT, ClipboardHistory
from frontengine.utils.clipboard.clipboard_watcher import ClipboardWatcher
from frontengine.utils.json.json_repository import JsonRepository
from frontengine.utils.usage_tracking.usage_service import UsageTrackingService
from frontengine.utils.usage_tracking.usage_tracker import USAGE_FILE, UsageTracker
from frontengine.utils.reminder.reminder_service import ReminderService
from frontengine.utils.smart_pause.smart_pause_service import SmartPauseService
from frontengine.utils.theme_schedule.theme_schedule_service import ThemeScheduleService
from frontengine.utils.rules.rule_engine import RuleEngineService
from frontengine.ui.dialog.rules_dialog import SETTING_KEY as RULES_SETTING_KEY
from frontengine.utils.virtual_desktop.virtual_desktop import VirtualDesktopService
from frontengine.utils.window_pin.monitor_move import move_to_next_monitor

# 可擴充的外部 Tab 註冊表
# Registry for external tabs
FrontEngine_EXTEND_TAB: Dict[str, Type[QWidget]] = {}


def tray_can_restore_window(window: Any) -> bool:
    """
    系統匣能不能把主視窗叫回來。任何「把主視窗藏起來」的功能都得先問這件事，
    不然藏掉的就是唯一能把該功能關掉的畫面。
    Whether the tray can bring the main window back. Anything that hides the
    window has to ask first: otherwise what it hides is the only screen that
    can turn that same thing off.
    """
    tray = getattr(window, "system_tray", None)
    return bool(ExtendSystemTray.isSystemTrayAvailable()
                and getattr(window, "show_system_tray_ray", False)
                and tray is not None and tray.isVisible())


# Pages that need the whole window; the others stand beside the stage, which shows what they do.
FULL_PAGES = ("tab_pet_home_text", "tab_scene_text", "tab_control_center_text", "tab_settings_text")
LAST_PAGE_KEY = "last_page"            # setting: the stable ID of the page the window was left on


class FrontEngineMainUI(QMainWindow):
    """
    FrontEngine 主視窗
    FrontEngine Main Window
    """

    shutdown_finished = Signal()
    shutdown_failed = Signal(object)
    _critical_requested = Signal()

    def __init__(self,
                 main_app: QApplication = None,
                 debug: bool = False,
                 show_system_tray_ray: bool = True,
                 redirect_output: bool = True):
        super().__init__()

        self.main_app = main_app
        self._shutdown_done = False
        self.system_tray = None
        self.lifetime = DefaultSettingsLifetime.open(main=True)
        self._frontengine_lifetime = self.lifetime
        self.lifetime.finished.connect(self._runtime_finished)
        self.lifetime.failed.connect(self._retirement_failed)
        self.lifetime.register_pending(self._workers_pending)
        try:
            self._initialize(main_app, debug, show_system_tray_ray, redirect_output)
        except BaseException:
            self._abort_construction()
            raise

    def _initialize(self, main_app, debug, show_system_tray_ray, redirect_output):
        # 基本設定
        # Basic settings
        self.id = "FrontEngine"
        self.main_app = main_app
        self._shutdown_done = False
        # Qt 6 一律啟用高 DPI 縮放，AA_EnableHighDpiScaling 已無作用且被標為棄用
        # Qt 6 always scales for high DPI; AA_EnableHighDpiScaling is a deprecated
        # no-op there.

        # Windows 平台設定 AppUserModelID
        # Set AppUserModelID for Windows platform
        if sys.platform == "win32":
            from ctypes import windll
            windll.shell32.SetCurrentProcessExplicitAppUserModelID(self.id)

        # 讀取使用者設定
        # Load user settings
        read_user_setting()

        # 語言支援
        # Language support
        self.language_wrapper = language_wrapper
        self.language_wrapper.reset_language(self._startup_language())
        if main_app is not None:                 # embedded in another program, the buttons there are its own
            qt_texts.start()

        # 初始化 UI
        # Initialize UI
        self.setWindowTitle("FrontEngine")
        self.grid_layout = QGridLayout()
        self.grid_layout.setContentsMargins(0, 0, 0, 0)

        # 主介面：左側導覽 + 右側頁面堆疊
        # Main interface: navigation on the left, the page stack on the right
        self.sidebar = NavigationSidebar(self)
        self.page_stack = QStackedWidget(self)
        self.page_stack.setObjectName("pageBody")
        self.lifetime.connect_owned(self.sidebar.page_requested, self.page_stack.setCurrentIndex)

        central = QWidget(self)
        self._central_column = QVBoxLayout(central)
        self._central_column.setContentsMargins(0, 0, 0, 0)
        self._central_column.setSpacing(0)
        central_layout = QHBoxLayout()
        central_layout.setSpacing(0)
        self._central_column.addLayout(central_layout, 1)
        self.navigation = NavigationPanel(self.sidebar, self)
        self.navigation.set_chosen(user_setting_dict.get("sidebar_compact") is True)
        self.lifetime.connect_owned(self.navigation.compact_changed, self._remember_sidebar_compact)
        fold_shortcut = QShortcut(QKeySequence(FOLD_SHORTCUT), self)
        fold_shortcut.setContext(Qt.ShortcutContext.WidgetWithChildrenShortcut)
        self.lifetime.connect_owned(fold_shortcut.activated, self.navigation.toggle)
        self._build_header()
        self.stage = StageView(self._stage_entries, media_routes.SUFFIXES)
        self.stage.show_wallpaper(user_setting_dict.get("wallpaper_backdrop") is not False)
        self.workspace = Workspace(self.page_stack, self.stage)
        central_layout.addWidget(self.navigation)
        central_layout.addWidget(self.workspace, 1)
        self.setCentralWidget(central)

        # 各功能頁面初始化
        # Initialize each functional page
        self.video_setting_ui = VideoSettingUI(lifetime=self.lifetime)
        self.image_setting_ui = ImageSettingUI(lifetime=self.lifetime)
        self.web_setting_ui = WEBSettingUI(lifetime=self.lifetime)
        self.gif_setting_ui = GIFSettingUI(lifetime=self.lifetime)
        self.sound_player_setting_ui = SoundPlayerSettingUI(lifetime=self.lifetime)
        self.text_setting_ui = TextSettingUI(lifetime=self.lifetime)
        self.scene_setting_ui = SceneSettingUI(lifetime=self.lifetime)
        self.particle_setting_ui = ParticleSettingUI(lifetime=self.lifetime)
        self.pet_setting_ui = PetSettingUI(lifetime=self.lifetime)
        self.pet_home_ui = PetHomePage(lifetime=self.lifetime)
        self.screen_care_setting_ui = ScreenCareSettingUI(lifetime=self.lifetime)
        self.presentation_setting_ui = PresentationSettingUI(lifetime=self.lifetime)
        self.wallpaper_setting_ui = WallpaperSettingUI(lifetime=self.lifetime)
        self.focus_setting_ui = FocusSettingUI(lifetime=self.lifetime)
        self.widgets_setting_ui = WidgetsSettingUI(lifetime=self.lifetime)
        self.tools_setting_ui = ToolsSettingUI(lifetime=self.lifetime)

        # 控制中心
        # Control Center
        self.control_center_ui = ControlCenterUI(
            self.video_setting_ui,
            self.image_setting_ui,
            self.web_setting_ui,
            self.gif_setting_ui,
            self.sound_player_setting_ui,
            self.text_setting_ui,
            self.scene_setting_ui,
            self.particle_setting_ui,
            redirect_output,
            pet_setting_ui=self.pet_setting_ui,
            lifetime=self.lifetime,
        )
        self._register_extra_overlays()
        self.start_page = StartPage(self._start_sources(), lifetime=self.lifetime)
        self._connect_stage()
        self.settings_page = SettingsPage(lifetime=self.lifetime)
        self.lifetime.connect_owned(self.control_center_ui.page_requested, self.sidebar.select_page_id)
        self.lifetime.connect_owned(self.pet_home_ui.open_requested, self._open_pet_home)
        self.lifetime.connect_owned(self.pet_home_ui.desktop_requested, self.step_aside)
        self.lifetime.connect_owned(self.control_center_ui.performance_changed, self.scene_setting_ui.apply_performance_policy)
        self.lifetime.connect_owned(self.control_center_ui.overlay_visibility_changed, self.scene_setting_ui.actions.set_group_hidden)
        self.action_registry = self._build_action_registry()

        # Menu Bar
        self.menu_bar = QMenuBar()
        self.setMenuBar(self.menu_bar)
        self._place_header()

        # 使用者明確開啟時才載入外掛（外掛與本程式同權限，無法沙箱化）
        # Plugins load only when explicitly enabled; they run with our privileges.
        loaded_plugins = load_plugins(
            FrontEngine_EXTEND_TAB, enabled=bool(user_setting_dict.get('load_plugins')),
            grants=self._plugin_grants(), authorizer=self._authorize_plugin)
        if loaded_plugins:
            front_engine_logger.info(f"[FrontEngineMainUI] plugin tabs: {loaded_plugins}")
        if user_setting_dict.get('load_plugins'):
            write_user_setting()

        # 加入各 Tab
        # Add tabs
        self._add_tabs()

        # 建立選單
        # Build menus
        self.workshop_service = WorkshopService(self)
        self.workshop_dialog = None
        self.lifetime.connect_owned(self.scene_setting_ui.scene_manager_ui.workshop_requested, lambda: self.open_workshop("scene"))
        self.lifetime.connect_owned(self.pet_setting_ui.focus_phase, self.pet_home_ui.focus_phase_changed)
        self.lifetime.connect_owned(self.pet_setting_ui.workshop_requested, lambda: self.open_workshop("preset"))
        build_preset_menu(self)
        build_settings_menu(self)
        build_language_menu(self)
        build_help_menu(self)
        self.settings_page.populate(self, SETTINGS_GROUPS, setting_shown)
        self._register_setting_commands()
        self._setup_command_palette()
        build_features_menu(self)

        # 致命退出設定
        # Critical exit setting
        self.lifetime.connect_owned(self._critical_requested, self.request_shutdown, Qt.ConnectionType.QueuedConnection)
        self.critical_ext = CriticalExit(on_exit=self._critical_requested.emit)
        self.critical_ext.set_critical_key(keyboard_keys_table.get("f12"))
        self.critical_ext.init_critical_exit()

        # 全域快速鍵 / Global hotkeys
        # 快速鍵在 pynput 的背景執行緒觸發，明確使用 QueuedConnection 確保
        # 對應動作在 UI 主執行緒執行，避免跨執行緒操作 Qt widget 造成崩潰。
        # The hotkey fires on pynput's background thread; use an explicit
        # QueuedConnection so the action runs on the GUI thread rather than
        # mutating Qt widgets off-thread.
        self.hotkey_service = HotkeyService(get_hotkey_bindings())
        self.lifetime.connect_owned(self.hotkey_service.hotkey_triggered,
            self._handle_hotkey, Qt.ConnectionType.QueuedConnection
        )
        self.hotkey_service.start()

        # 設定 Icon 與系統托盤
        # Set icon and system tray
        self._setup_icon(show_system_tray_ray)

        # 智慧暫停：全螢幕程式、電池供電或指定程式取得焦點時暫時收起覆蓋層
        # Smart pause: stand the overlays down for a fullscreen app, battery
        # power, or one of the user's own apps taking focus.
        self._smart_pause_hid = False
        self.smart_pause_service = None
        if user_setting_dict.get("smart_pause", True):
            self.smart_pause_service = SmartPauseService(rules_provider=current_rules)
            self.lifetime.connect_owned(self.smart_pause_service.pause_changed, self._on_smart_pause_changed)
            self.smart_pause_service.start()

        # 依前景程式自動套用預設集 / Apply a preset when a configured app takes focus
        self.app_profile_service = AppProfileService(
            config_provider=lambda: user_setting_dict.get("app_profiles", {})
        )
        self.lifetime.connect_owned(self.app_profile_service.profile_due,
            lambda name: apply_named_preset(self, name)
        )
        self.app_profile_service.start()

        # 手機遙控與 MIDI：兩者都只呼叫既有的快速鍵動作，做不到別的事
        # The phone remote and MIDI both call the existing hotkey actions and
        # can do nothing beyond them.
        # 兩者的訊息都來自別的執行緒（HTTP 伺服器、winmm），所以明確用
        # QueuedConnection 接回 UI 執行緒——和全域快速鍵同樣的理由。
        # Both deliver from another thread (the HTTP server, winmm), so an
        # explicit QueuedConnection brings them back to the UI thread - the same
        # reason the global hotkeys use one.
        self.remote_server = RemoteServer()
        self.lifetime.connect_owned(self.remote_server.action_requested,
            self._handle_hotkey, Qt.ConnectionType.QueuedConnection)
        if remote_enabled():
            self.remote_server.start()
        self.midi_input = MidiInput()
        self.lifetime.connect_owned(self.midi_input.message_received,
            self._on_midi_message, Qt.ConnectionType.QueuedConnection)
        if user_setting_dict.get(MIDI_KEY):
            self.midi_input.start(user_setting_dict.get("midi_device") or 0)

        # 看板模式：依序輪播預設集，主視窗可以收起來
        # Signage mode: rotate presets, with the main window out of the way.
        self.signage_service = SignageService(config_provider=current_signage_settings)
        self.lifetime.connect_owned(self.signage_service.preset_due, lambda name: apply_named_preset(self, name))
        if current_signage_settings().get("enabled"):
            self.start_signage()

        # 分享畫面時把覆蓋層藏出擷取結果（自己仍看得到）
        # Hide the overlays from the capture while sharing; they stay on screen here.
        self.share_watch_service = ShareWatchService(config_provider=current_privacy_settings)
        self.lifetime.connect_owned(self.share_watch_service.sharing_changed, self._on_sharing_changed)
        self.share_watch_service.start()

        # 使用時間統計：預設關閉，只寫本機檔案，使用者可隨時清除
        # Usage tracking: off by default, local file only, clearable at any time.
        self.usage_tracker = UsageTracker(JsonRepository(Path(getcwd()) / USAGE_FILE))
        self.usage_service = UsageTrackingService(self.usage_tracker)
        if user_setting_dict.get("usage_tracking"):
            self.usage_service.start()

        # 剪貼簿歷史：預設關閉；未勾選保存時只留在記憶體
        # Clipboard history: off by default, memory only unless saving is on.
        self.clipboard_history = ClipboardHistory(
            limit=user_setting_dict.get("clipboard_limit", DEFAULT_LIMIT))
        if user_setting_dict.get("clipboard_persist"):
            self.clipboard_history.load(user_setting_dict.get("clipboard_entries"))
        self.clipboard_watcher = ClipboardWatcher(self.clipboard_history)
        self._initialize_image_history()
        self._initialize_capture_history()
        self._initialize_tasks()
        self._initialize_asset_library()
        self._initialize_window_follow()
        self._initialize_monitor_profiles()
        if user_setting_dict.get("clipboard_history"):
            self.clipboard_watcher.start()

        # 自訂提醒（喝水、久坐、每日鬧鐘），到期時以提示卡顯示
        # Custom reminders - water, posture, a daily alarm - shown as a toast.
        self.reminder_service = ReminderService(
            config_provider=lambda: user_setting_dict.get("reminders", [])
        )
        self.lifetime.connect_owned(self.reminder_service.reminder_due, self._show_reminder)
        self.reminder_service.start()
        # 最近一張提示卡；它會自己關掉，這裡留著只是為了測試與除錯
        # The most recent toast. It closes itself; this reference is for tests and debugging.
        self._last_toast = None

        # 依時間自動切換日/夜主題（始終運行，尊重 enabled 旗標）
        # Scheduled day/night theme (always running; respects the enabled flag)
        self.theme_schedule_service = ThemeScheduleService(
            config_provider=lambda: user_setting_dict.get("theme_schedule", {})
        )
        self._scheduled_theme: Optional[str] = None
        self.lifetime.connect_owned(self.theme_schedule_service.theme_changed, self._apply_scheduled_theme)
        self.theme_schedule_service.start()
        # "Follow system" re-styles when the operating system switches light / dark.
        try:
            self.lifetime.connect_owned(QGuiApplication.styleHints().colorSchemeChanged, self._on_system_scheme_changed)
        except AttributeError:   # Qt before 6.5
            pass

        # 每天在指定時間自動套用預設集 / Scheduled daily preset apply
        self.preset_schedule_service = PresetScheduleService(
            config_provider=lambda: user_setting_dict.get("preset_schedule", {})
        )
        self.lifetime.connect_owned(self.preset_schedule_service.preset_due,
            lambda name: apply_named_preset(self, name)
        )
        self.preset_schedule_service.start()

        # 保持喚醒：覆蓋層放著的時候別讓螢幕睡著
        # Keep awake: do not let the display sleep while an overlay is up
        self.keep_awake = KeepAwake()
        if user_setting_dict.get("keep_awake"):
            self.keep_awake.enable()

        # 條件式規則：「當 <條件> 成立時，做 <動作>」。既有的四套排程各自只認得
        # 一種條件，這裡補的是它們之間的組合。
        # Conditional rules. The four existing schedulers each know one kind of
        # condition; this fills in the combinations between them.
        self.rule_engine_service = RuleEngineService(
            rules_provider=lambda: user_setting_dict.get(RULES_SETTING_KEY, []))
        self.lifetime.connect_owned(self.rule_engine_service.rule_fired, self._on_rule_fired)
        self.rule_engine_service.start()

        # 把覆蓋層綁在目前的虛擬桌面（預設關閉，使用者在控制中心切換）
        # Pin the overlays to the current virtual desktop; off by default and
        # toggled from the control center.
        self.virtual_desktop_service = VirtualDesktopService(
            widgets_provider=self.control_center_ui.all_overlays)
        self.lifetime.connect_owned(self.control_center_ui.desktop_pin_changed, self._on_desktop_pin_changed)

        # 閒置夠久就把選定的覆蓋層放上來 / Show the chosen overlay once idle
        self._screensaver_overlays: list = []
        self.screensaver_service = ScreensaverService(
            config_provider=lambda: user_setting_dict.get("screensaver", {})
        )
        self.lifetime.connect_owned(self.screensaver_service.screensaver_started, self._start_screensaver)
        self.lifetime.connect_owned(self.screensaver_service.screensaver_stopped, self._stop_screensaver)
        self.screensaver_service.start()

        self._restore_startup_state()

        # Debug 模式下自動關閉
        # Auto close in debug mode
        if debug:
            self.debug_timer = QTimer()
            self.debug_timer.setInterval(10000)
            self.lifetime.connect_owned(self.debug_timer.timeout, self.debug_close)
            self.debug_timer.start()

    def _restore_startup_state(self) -> None:
        # 還原上次工作階段（若有開啟），再套用啟動預設集
        # Restore the last session when enabled, then apply the startup preset.
        if user_setting_dict.get("restore_last_session"):
            restore_last_session(self)
        if user_setting_dict.get("sticky_notes_restore"):
            self.widgets_setting_ui.restore_saved_notes()
        apply_startup_preset(self)
        # Once the window and the home are up: the pets on the desktop at the last close come back.
        QTimer.singleShot(0, self.pet_setting_ui, self.pet_setting_ui.bring_pets_back)
        if not self._open_last_page():
            self._open_first_pet_page()
        self.lifetime.connect_owned(self.sidebar.page_requested, self._remember_page)

    def _open_last_page(self) -> bool:
        """Come back to the page the last session was on, if it still exists."""
        page = user_setting_dict.get(LAST_PAGE_KEY)
        return isinstance(page, str) and self.sidebar.select_page_id(page)

    @owned_callback
    def _remember_page(self, index: int) -> None:
        user_setting_dict[LAST_PAGE_KEY] = self.sidebar.page_id(index)

    def _open_first_pet_page(self) -> None:
        """Nobody has a pet or a home yet: start where one click puts a pet on the desktop."""
        home = getattr(self, 'pet_home_ui', None)
        if home is not None and home.service.world is not None:
            return
        try:
            if self.pet_setting_ui.profile_controls.profiles.profiles():
                return
        except (OSError, ValueError):
            return
        self.sidebar.select_page_id("tab_pet_text")

    def _open_pet_home(self) -> None:
        """The desktop home's button brings the main window back on the Pet home page."""
        self.bring_to_front()
        self.sidebar.select_page_id("tab_pet_home_text")

    def _register_extra_overlays(self) -> None:
        """
        把較新的分頁（護眼、簡報、桌布、專注）開的覆蓋層也交給控制中心管理，
        「全部隱藏／鎖定／畫質檔位」這些整批操作才不會漏掉它們。
        Hand the newer pages' overlays - screen care, presenting, wallpaper,
        focus - to the control center, so the batch actions (hide all, lock,
        quality tier) reach them too.
        """
        centre = self.control_center_ui
        for page, page_id, icon, lists in self._extra_overlay_lists():
            for attribute, key, fallback, stop in lists:
                centre.register_overlay_source(
                    lambda page=page, attribute=attribute: getattr(page, attribute, []),
                    OverlayKind(key, fallback, icon, page_id, stop))
        # 桌布是以螢幕編號為鍵的 dict，取它的值
        # The wallpaper page keys its widgets by monitor, so hand over the values.
        centre.register_overlay_source(
            lambda: list(self.wallpaper_setting_ui.wallpaper_widgets.values()),
            OverlayKind("tab_wallpaper_text", "Wallpaper", "wallpaper", "tab_wallpaper_text",
                        self.wallpaper_setting_ui.stop_wallpaper))
        cleanup = getattr(self.wallpaper_setting_ui, 'release_overlay_resources', None)
        if callable(cleanup):
            centre.register_cleanup(cleanup)
        # 批次關閉之後，沒有覆蓋層在聽就把全域輸入監聽收掉
        # After a batch close nothing is listening, so drop the global input hook.
        centre.register_cleanup(self.presentation_setting_ui.release_input_watch)
        centre.register_before_close(self.widgets_setting_ui.keep_open_notes)
        for page in (self.widgets_setting_ui, self.presentation_setting_ui, self.screen_care_setting_ui,
                     self.focus_setting_ui, self.tools_setting_ui):
            centre.register_cleanup(page.stop_overlays)

    def _start_sources(self) -> StartSources:
        """What the Start page shows and does, without it knowing any other page."""
        return StartSources(
            open_page=self.sidebar.select_page_id,
            file_types=media_routes.SUFFIXES,
            show_file=lambda path, category=None: media_routes.show_file(self, path, category),
            recent=lambda limit: [
                RecentFile(route.icon, translate(route.label_key), path, route.category)
                for route, path in media_routes.recent_media(limit)],
            presets=lambda: PresetRepository().list_presets(),
            apply_preset=lambda name: apply_named_preset(self, name),
            save_preset=lambda: save_preset(self),
            home=lambda: HomeSummary(*self.pet_home_ui.summary()))

    def _stage_entries(self) -> list:
        centre = getattr(self, "control_center_ui", None)
        return centre.overlay_entries() if centre is not None else []

    def _connect_stage(self) -> None:
        """The stage and the desktop's page know nothing of each other: the window passes it on."""
        stage, page = self.stage, self.start_page
        for signal, slot in (
                (stage.selection_changed, page.show_layer), (stage.layer_moved, self._layer_moved),
                (stage.layer_opened, self._open_desktop), (stage.page_requested, self.sidebar.select_page_id),
                (stage.file_dropped, self._drop_on_stage), (stage.changed, self.overlay_status.refresh),
                (page.inspector.changed, self._stage_acted), (page.inspector.front_requested, stage.bring_to_front),
                (page.inspector.deselected, lambda: stage.select(None))):
            self.lifetime.connect_owned(signal, slot)

    @owned_callback
    def _layer_moved(self, _layer) -> None:
        self.start_page.inspector.refresh()

    @owned_callback
    def _open_desktop(self, _layer=None) -> None:
        self.sidebar.select_page_id("tab_start_text")

    @owned_callback
    def _stage_acted(self) -> None:
        self.stage.refresh()
        self.overlay_status.refresh()

    @owned_callback
    def _drop_on_stage(self, path: str, point) -> None:
        """Show a dropped file where it was let go, and select it."""
        before = {id(widget) for widget in self._live_overlays()}
        if not media_routes.show_file(self, path, at=point):
            return
        new = [widget for widget in self._live_overlays() if id(widget) not in before]
        if new:
            self.stage.select_widget(new[-1])
        self.overlay_status.refresh()

    def _extra_overlay_lists(self) -> tuple:
        """(page, page ID, icon, ((list, label key, fallback, the page's own stop), ...)).

        With a ``stop`` the live list shows one entry for the whole list and closes it through the
        page; without one every overlay is an entry of its own.
        """
        care, present, focus = self.screen_care_setting_ui, self.presentation_setting_ui, self.focus_setting_ui
        widgets, tools = self.widgets_setting_ui, self.tools_setting_ui
        return (
            (care, "tab_screen_care_text", "eye", (
                ("filter_widget_list", "screen_filter_label", "Screen filter", care.stop_filter),
                ("ruler_widget_list", "reading_ruler_label", "Reading ruler", care.stop_ruler),
                ("break_overlay_list", "overlay_eye_break", "Eye break", care.end_break),
                ("color_vision_widget_list", "color_vision_label", "Colour vision", care.stop_color_vision))),
            (present, "tab_presentation_text", "present", (
                ("annotation_widget_list", "annotate_label", "Screen annotation", present.stop_annotation),
                ("cursor_widget_list", "cursor_effect_label", "Cursor emphasis", present.stop_cursor_effects),
                ("keystroke_widget_list", "keystroke_label", "Keystroke display", present.stop_keystrokes),
                ("magnifier_widget_list", "magnifier_label", "Magnifier", present.stop_magnifier),
                ("whiteboard_widget_list", "whiteboard_start", "Whiteboard", present.stop_whiteboard),
                ("freeze_widget_list", "presentation_freeze_label", "Freeze screen", present.unfreeze))),
            (focus, "tab_focus_text", "focus", (
                ("dim_widget_list", "focus_dim_label", "Dim background windows", focus.stop_dim),
                ("mask_widget_list", "focus_mask_label", "Cover a distraction", focus.stop_mask))),
            (widgets, "tab_widgets_text", "widgets", (
                ("spectrum_widget_list", "widgets_spectrum_label", "Audio spectrum", widgets.stop_spectrum),
                ("monitor_widget_list", "widgets_monitor_label", "System monitor", widgets.stop_monitor),
                ("now_playing_widget_list", "overlay_now_playing", "Now playing", widgets.stop_now_playing),
                ("note_widget_list", "widgets_note_label", "Sticky note", None),
                ("todo_widget_list", "todo_title", "Tasks and calendar", None))),
            (tools, "tab_tools_text", "tools", (
                ("measure_widget_list", "tools_measure_label", "Measure", tools.stop_measure),
                ("capture_widget_list", "tools_capture_label", "Region capture", None),
                ("camera_widget_list", "tools_camera_label", "Camera", tools.stop_camera),
                ("pinned_widget_list", "overlay_pinned_capture", "Pinned capture", None),
                ("ocr_widget_list", "live_ocr_title", "Live OCR window", None),
                ("replica_widget_list", "overlay_window_copy", "Window copy", None))),
            (self.web_setting_ui, "tab_web_text", "web", (
                ("dashboard_widgets", "overlay_web_dashboard", "Web dashboard",
                 self.web_setting_ui.close_dashboard),)),
            # 參考圖板也要進控制中心，否則「全部關閉」關不掉它
            # The reference boards belong here too, or "close all" cannot reach them
            (self.image_setting_ui, "tab_image_text", "image", (
                ("board_widget_list", "image_board_label", "Reference board", None),)),
            (self.pet_home_ui, "tab_pet_home_text", "home", (
                ("strip_list", "tab_pet_home_text", "Pet home", self.pet_home_ui.hide_from_desktop),)),
        )

    # 螢幕保護能顯示哪些分頁：來源名稱 -> 頁面屬性
    # What the screensaver can show: source -> page attribute.
    _SCREENSAVER_SOURCES = {
        "video": "video_setting_ui", "image": "image_setting_ui", "gif": "gif_setting_ui",
        "particle": "particle_setting_ui", "web": "web_setting_ui",
    }

    def _start_screensaver(self, source: str) -> None:
        """閒置夠久了：把選定分頁的覆蓋層放上來，並記住是哪幾個。"""
        attribute = self._SCREENSAVER_SOURCES.get(source)
        page = getattr(self, attribute, None) if attribute is not None else None
        if page is None:
            return
        overlays = page.overlays
        # Asked first: with nothing set up, start opens a file dialog, and nobody is there to close it.
        if not page.has_playable_source():
            front_engine_logger.info(
                f"[FrontEngineMainUI] screensaver source '{source}' has nothing set up")
            return
        before = len(overlays)
        try:
            page.start()
        except Exception as error:  # pragma: no cover - defensive boundary
            front_engine_logger.warning(f"[FrontEngineMainUI] screensaver start failed: {error!r}")
            return
        # 只記下這次新增的那幾個。人回來時關掉的就只有這些，使用者自己開著的
        # 覆蓋層不會跟著被收走。
        # Only what this call added. Coming back closes these and nothing else,
        # so overlays the user opened themselves survive.
        self._screensaver_overlays = [(overlays, widget) for widget in overlays[before:]]

    def _stop_screensaver(self) -> None:
        """人回來了：關掉螢幕保護開的那幾個覆蓋層，其他的留著。"""
        for overlays, widget in self._screensaver_overlays:
            try:
                # 先 close() 再從清單移除：只丟掉參考不會跑 closeEvent，計時器與
                # 媒體都停不下來。
                # close() before dropping the reference: dropping it alone never
                # runs closeEvent, so timers and media keep going.
                widget.close()
            except RuntimeError:  # pragma: no cover - 底層物件已消失
                pass
            if widget in overlays:
                overlays.remove(widget)
        self._screensaver_overlays = []

    @staticmethod
    def _startup_language() -> str:
        """
        啟動要用哪一個語言。使用者挑過就用他挑的；還沒挑過而 Steam 有裝，就跟著
        Steam 客戶端的語言，並寫回設定——寫回之後這件事就只會發生這一次。
        Which language to start in. The user's choice if they have made one;
        otherwise the Steam client's language when Steam is installed, written
        back to the settings so it happens exactly once.
        """
        if is_stored("language"):
            return user_setting_dict.get("language", "English")
        from_steam = steam_language()
        if from_steam is None:
            return user_setting_dict.get("language", "English")
        front_engine_logger.info(f"[FrontEngineMainUI] first launch, following Steam: {from_steam}")
        user_setting_dict["language"] = from_steam
        return from_steam

    def _add_tabs(self) -> None:
        """
        建立左側導覽與頁面堆疊 / Build the sidebar and the page stack.

        分頁依用途分組。先前十六個分頁擠成一排，視窗一窄就長出捲動箭頭，而且並排
        的十六個詞看不出誰跟誰是一類；分組之後「我要放東西上螢幕」和「我要專心
        工作」是兩件不同的事，找起來不必逐一讀過去。
        The pages are grouped by what they are for. Sixteen tabs in one row grew
        scroll arrows as soon as the window narrowed, and gave no clue which
        belonged together; grouped, "put something on screen" and "help me
        concentrate" are visibly different errands rather than sixteen words to
        read through.
        """
        self.command_pages = []
        self.plugin_pages = {}
        groups = [
            ("nav_group_home", "", [
                (self.start_page, "tab_start_text", "stage"),
                (self.pet_home_ui, "tab_pet_home_text", "home"),
            ]),
            ("nav_group_on_screen", "Put on the desktop", [
                (self.video_setting_ui, "tab_video_text", "video"),
                (self.image_setting_ui, "tab_image_text", "image"),
                (self.gif_setting_ui, "tab_gif_text", "gif"),
                (self.web_setting_ui, "tab_web_text", "web"),
                (self.text_setting_ui, "tab_text_text", "text"),
                (self.sound_player_setting_ui, "tab_sound_text", "sound"),
                (self.widgets_setting_ui, "tab_widgets_text", "widgets"),
                (self.scene_setting_ui, "tab_scene_text", "scene"),
                (self.particle_setting_ui, "tab_particle_text", "particle"),
                (self.pet_setting_ui, "tab_pet_text", "pet"),
            ]),
            ("nav_group_work", "The whole screen", [
                (self.wallpaper_setting_ui, "tab_wallpaper_text", "wallpaper"),
                (self.focus_setting_ui, "tab_focus_text", "focus"),
                (self.screen_care_setting_ui, "tab_screen_care_text", "eye"),
                (self.presentation_setting_ui, "tab_presentation_text", "present"),
                (self.tools_setting_ui, "tab_tools_text", "tools"),
            ]),
        ]
        for group in groups:
            self._add_page_group(*group)

        # 外掛註冊的分頁自成一組，使用者才看得出哪些不是內建的
        # Plugin tabs get their own group, so it is visible which pages did not
        # ship with the application.
        if FrontEngine_EXTEND_TAB:
            self.sidebar.add_group("nav_group_extensions", "Extensions")
            for widget_name, widget in FrontEngine_EXTEND_TAB.items():
                self._add_plugin_tab(widget_name, widget)

        # Last, whatever plugins added: the pages about everything else.
        self._add_page_group("nav_group_control", "", [
            (self.control_center_ui, "tab_control_center_text", "control"),
            (self.settings_page, "tab_settings_text", "settings"),
        ])

        self.sidebar.select_page_id("tab_pet_home_text")
        collapsed = user_setting_dict.get("sidebar_collapsed_groups")
        for group in collapsed if isinstance(collapsed, list) else []:
            if isinstance(group, str) and self.sidebar.has_group(group):
                self.sidebar.set_group_collapsed(group, True)
        self.lifetime.connect_owned(self.sidebar.collapsed_changed, self._remember_collapsed_groups)

    def _add_page_group(self, group_key: str, group_fallback: str, entries: list) -> None:
        """One sidebar group and its pages; a group without a name is only set off by a line."""
        if group_fallback:
            self.sidebar.add_group(group_key, group_fallback)
        else:
            self.sidebar.add_divided_group(group_key)
        for widget, lang_key, icon_name in entries:
            way = FULL if lang_key in FULL_PAGES else BESIDE
            self.workspace.set_way(widget, STAGE if widget is self.start_page else way)
            widget.set_mark(icon_name)
            index = self.page_stack.addWidget(widget)
            self.sidebar.add_page(lang_key, index, icon_name=icon_name)
            self.command_pages.append((widget, lang_key, index))

    @owned_callback
    def _remember_sidebar_compact(self, compact: bool) -> None:
        user_setting_dict["sidebar_compact"] = compact

    def resizeEvent(self, event) -> None:
        super().resizeEvent(event)
        if self.lifetime.closed:                     # its parts are already being deleted
            return
        # Not event.size(): shown maximised, Windows delivers one event that still carries the size from
        # before, and no other after it, which left the sidebar folded on a full screen.
        size = self.size()
        self.navigation.set_window_width(size.width())
        self.command_search_button.set_compact(size.width() < NARROW_SEARCH)
        self.overlay_status.set_compact(size.width() < NARROW_STATUS)
        self.brand.set_compact(size.width() < NARROW_WINDOW)
        if self._header_row is None:
            self._fit_menu_corner()

    def set_wallpaper_backdrop(self, use: bool) -> None:
        """Whether the screens on the stage stand on the user's own wallpaper."""
        user_setting_dict["wallpaper_backdrop"] = bool(use)
        self.stage.show_wallpaper(use)

    def _build_header(self) -> None:
        """The two ends of the header row; ``_place_header`` puts them around the menus."""
        self.command_search_button = CommandSearchButton()
        retranslator.bind(self.command_search_button.caption, "command_palette_title")
        retranslator.bind(self.command_search_button, "command_palette_search", setter="setToolTip")
        retranslator.bind(self.command_search_button, "command_palette_title", setter="setAccessibleName")
        self.lifetime.connect_owned(self.command_search_button.clicked, self.open_command_palette)
        self.overlay_status = OverlayStatusBar(self._live_overlays)
        self.lifetime.connect_owned(self.overlay_status.toggle_requested, self._toggle_overlays)
        self.lifetime.connect_owned(self.overlay_status.close_requested, self._close_overlays)
        self.header_start = HeaderStart(self.navigation.fold_button)
        self.header_end = HeaderEnd(self.command_search_button, self.overlay_status)
        self.brand = self.header_start.brand
        self._header_row: Optional[QWidget] = None

    def _place_header(self) -> None:
        """Around the menus; in a row of its own where the system shows the menus itself (macOS)."""
        if self.menu_bar.isNativeMenuBar():
            self._header_row = QWidget()
            self._header_row.setObjectName("headerRow")
            row = QHBoxLayout(self._header_row)
            row.setContentsMargins(0, 0, 0, 0)
            row.addWidget(self.header_start)
            row.addStretch(1)
            row.addWidget(self.header_end)
            self._central_column.insertWidget(0, self._header_row)
            return
        self.menu_bar.setCornerWidget(self.header_start, Qt.Corner.TopLeftCorner)
        self.menu_bar.setCornerWidget(self.header_end, Qt.Corner.TopRightCorner)
        self.lifetime.connect_owned(self.overlay_status.relabelled, self._fit_menu_corner)

    def _fit_menu_corner(self) -> None:
        """The menu bar measures its corners only when it is resized itself."""
        if getattr(self, "menu_bar", None) is not None:
            size = self.menu_bar.size()
            QApplication.sendEvent(self.menu_bar, QResizeEvent(size, size))

    def _live_overlays(self) -> list:
        centre = getattr(self, "control_center_ui", None)
        return centre.all_overlays() if centre is not None else []

    @owned_callback
    def _toggle_overlays(self, hide: bool) -> None:
        if hide:
            self.control_center_ui.hide_all()
        else:
            self.control_center_ui.show_all()
        self.overlay_status.refresh()

    @owned_callback
    def _close_overlays(self) -> None:
        self.control_center_ui.clear_all()
        self.overlay_status.refresh()

    @owned_callback
    def _remember_collapsed_groups(self, groups: list) -> None:
        user_setting_dict["sidebar_collapsed_groups"] = groups

    def _add_plugin_tab(self, name: str, factory: type) -> None:
        from frontengine.ui.plugin_pages import attach_page
        try:
            page = attach_page(name, factory, self.control_center_ui)
            self.plugin_pages[name] = page
            index = self.page_stack.addWidget(page)
            page_id = f"plugin:{name}"
            self.sidebar.add_page(page_id, index, name)
            self.command_pages.append((page, page_id, index))
        except Exception as error:
            front_engine_logger.warning(f'[plugins] invalid page: {name}: {error}')

    def _setup_icon(self, show_system_tray_ray: bool) -> None:
        """設定視窗 Icon 與系統托盤 / Setup window icon and system tray"""
        self.icon_path = Path(os.getcwd()) / "frontengine.ico"
        self.icon = QIcon(str(self.icon_path))
        self.show_system_tray_ray = show_system_tray_ray
        self.system_tray: Optional[ExtendSystemTray] = None

        if self.icon.isNull():
            # 從別的目錄啟動（pip 安裝的情況幾乎都是）就找不到 frontengine.ico。
            # 托盤選單是唯一會存檔再離開的出口，不能因為少一張圖就整個不見，
            # 改用系統內建圖示。
            # Launched from any other directory - which is the normal case for a
            # pip install - frontengine.ico is simply not there. The tray menu is
            # the only exit that saves settings, so it must not disappear along
            # with the picture; fall back to a built-in icon.
            front_engine_logger.info(f"[FrontEngineMainUI] icon not found: {self.icon_path}")
            self.icon = self.style().standardIcon(QStyle.StandardPixmap.SP_ComputerIcon)
        self.setWindowIcon(self.icon)

        if ExtendSystemTray.isSystemTrayAvailable() and self.show_system_tray_ray:
            self.system_tray = ExtendSystemTray(main_window=self)
            self.system_tray.setIcon(self.icon)
            self.system_tray.show()
            self.system_tray.setToolTip("FrontEngine")

    def startup_setting(self) -> None:
        """啟動時套用樣式並還原視窗大小/位置（無記錄時最大化） / Apply stylesheet
        and restore the saved window geometry (maximize when none is stored)."""
        # Legacy qt-material names (dark_amber.xml, ...) become light / dark.
        user_setting_dict["theme"] = normalise_theme(user_setting_dict.get("theme"))
        apply_app_style(self, self.active_theme(), application=True)  # a running day/night schedule wins
        # 還原上次選的畫質檔位（設定檔一直有存，只是從來沒有人讀回來）
        # Restore the quality tier chosen last time: it was always written to the
        # settings file, just never read back.
        self.control_center_ui.set_quality_tier(user_setting_dict.get("quality_tier"))
        self.control_center_ui.set_low_power(bool(user_setting_dict.get('low_power', False)))
        if not self._restore_window_geometry():
            self.showMaximized()
        if self.signage_service.running and current_signage_settings().get("hide_window", True):
            self._hide_for_signage()

    def _restore_window_geometry(self) -> bool:
        """
        還原上次的視窗大小/位置。無記錄、格式錯誤或還原失敗時回傳 False，
        讓呼叫端退回最大化。
        Restore the previous window geometry. Returns False on missing /
        malformed / failed data so the caller can fall back to maximizing.
        """
        stored = user_setting_dict.get("window_geometry")
        if not isinstance(stored, str) or not stored:
            return False
        try:
            if not self.restoreGeometry(QByteArray.fromBase64(stored.encode("ascii"))):
                return False
        except Exception as error:
            front_engine_logger.warning(f"[FrontEngineMainUI] restore geometry failed: {error!r}")
            return False
        if user_setting_dict.get("window_maximized"):
            self.showMaximized()
        else:
            self.show()
        return True

    def _save_window_geometry(self) -> None:
        """將目前視窗大小/位置寫入設定 / Persist the current window geometry."""
        if import_waits_for_restart("window_geometry"):
            return
        encoded = bytes(self.saveGeometry().toBase64().data()).decode("ascii")
        user_setting_dict["window_geometry"] = encoded
        user_setting_dict["window_maximized"] = self.isMaximized()

    def retranslate(self) -> int:
        """
        用目前語言把畫面上的文字重寫一遍，回傳重寫了幾條。
        換語言不必重開程式，所以開著的覆蓋層與各分頁的設定都留在原地。
        Rewrite the interface in the current language and return how many
        strings were rewritten. Changing language needs no restart, so open
        overlays and the settings on every page stay exactly where they are.
        """
        applied = retranslator.apply()
        front_engine_logger.info(f"[FrontEngineMainUI] retranslate | {applied} strings")
        return applied

    def step_aside(self) -> None:
        """Back to the desktop: into the tray when there is one, otherwise minimised."""
        if self.system_tray is not None:
            self.hide()
        else:
            self.showMinimized()

    @owned_callback
    def _apply_theme(self, theme: str) -> None:
        """Apply the theme the user chose (system / light / dark) and remember it."""
        theme = normalise_theme(theme)
        front_engine_logger.info(f"[FrontEngineMainUI] _apply_theme | theme={theme}")
        user_setting_dict["theme"] = theme
        self._scheduled_theme = None
        apply_app_style(self, theme, application=True)

    @owned_callback
    def _apply_scheduled_theme(self, theme: str) -> None:
        """The day/night schedule's choice: shown, but the user's own theme setting stays as it was."""
        self._scheduled_theme = normalise_theme(theme)
        apply_app_style(self, self._scheduled_theme, application=True)

    def active_theme(self) -> str:
        """The theme name on screen now: the schedule's while it runs, else the user's choice."""
        return self._scheduled_theme or normalise_theme(user_setting_dict.get("theme"))

    @owned_callback
    def _on_system_scheme_changed(self, _scheme=None) -> None:
        if self.active_theme() == "system":
            apply_app_style(self, "system", application=True)

    def closeEvent(self, event) -> None:
        """關閉事件：若系統托盤可用則隱藏視窗 / Close event: hide window if system tray is available"""
        # 托盤有可能沒建起來（平台不支援、或啟動時關掉了），沒有就照一般關閉走
        # The tray may not exist at all - unsupported platform, or switched off at
        # startup - in which case this is an ordinary close.
        if not self._shutdown_done and self.system_tray is not None and self.system_tray.isVisible():
            self.hide()
            event.ignore()
            return
        # 這條路是真的要關了（X 按鈕、登出、closeAllWindows），所以收尾要在這裡做
        # This branch really is closing - X button, logout, closeAllWindows - so
        # the teardown belongs here.
        if self.request_shutdown() is not CloseDisposition.CLOSED:
            event.ignore()
            return
        super().closeEvent(event)

    @owned_callback
    def reload_hotkeys(self) -> None:
        """
        以最新設定重建全域快速鍵服務（設定對話框存檔後呼叫）。
        Rebuild the global hotkey service from the latest settings (called
        after the settings dialog saves).
        """
        front_engine_logger.info("[FrontEngineMainUI] reload_hotkeys")
        if getattr(self, "hotkey_service", None) is not None:
            self.hotkey_service.stop()
        self.lifetime.register_pending(self.hotkey_service.pending)
        self.hotkey_service = HotkeyService(get_hotkey_bindings())
        self.lifetime.connect_owned(self.hotkey_service.hotkey_triggered,
            self._handle_hotkey, Qt.ConnectionType.QueuedConnection
        )
        self.hotkey_service.start()

    def _build_action_registry(self) -> ActionRegistry:
        """Bind shared action IDs once; every input route uses these callbacks."""
        registry = ActionRegistry(lifetime=self.lifetime)
        callbacks = {
            "close_all": self.control_center_ui.clear_all,
            "hide_all": self.control_center_ui.hide_all,
            "show_all": self.control_center_ui.show_all,
            "mute_all": self.control_center_ui.toggle_mute_all,
            "opacity_up": lambda: self.control_center_ui.step_opacity_all(0.1),
            "opacity_down": lambda: self.control_center_ui.step_opacity_all(-0.1),
            "dashboard_next": self.web_setting_ui.show_next_dashboard_page,
            "toggle_lock": self.control_center_ui.toggle_lock_all,
            "show_shortcuts": self.toggle_shortcut_sheet,
            "toggle_freeze": self.presentation_setting_ui.toggle_freeze,
            "move_window_next_monitor": move_to_next_monitor,
        }
        for identifier, callback in callbacks.items():
            registry.bind(identifier, lambda _value, run=callback: run())
        for identifier in ("media_play_pause", "media_next", "media_previous"):
            registry.bind(identifier, lambda _value, action=identifier: send_media_key(action))
        registry.bind("apply_preset", lambda value: apply_named_preset(self, value), takes_value=True)
        registry.bind("quality_tier", self.control_center_ui.set_quality_tier, takes_value=True)
        FrontEngineMainUI._bind_scene_actions(self, registry)
        return registry

    def _bind_scene_actions(self, registry: ActionRegistry) -> None:
        actions = self.scene_setting_ui.actions
        registry.bind('scene_load', lambda value: actions.request(value, load_only=True), takes_value=True)
        registry.bind('scene_start', actions.request, takes_value=True, optional_value=True)
        registry.bind('scene_stop', actions.stop_playback)
        for identifier in ('scene_pause', 'scene_resume', 'scene_seek', 'scene_rate', 'scene_loop'):
            registry.bind(identifier, lambda value, action=identifier: actions.playback(action, value),
                          takes_value=identifier not in ('scene_pause', 'scene_resume'))
        for identifier in ('layer_show', 'layer_hide', 'layer_opacity', 'layer_position', 'layer_transform'):
            registry.bind(identifier, lambda value, action=identifier: actions.layer(action, value), takes_value=True)

    @owned_callback
    def _handle_hotkey(self, action: str) -> None:
        """Dispatch hotkey, remote and MIDI actions on the GUI thread."""
        self.action_registry.execute(action)

    def _setup_command_palette(self) -> None:
        """Expose existing actions and attached pages with stable searchable IDs."""
        self.command_palette = None
        for _widget, key, index in self.command_pages:
            self.action_registry.register(Action(
                "page." + key, key, self.sidebar.page_label(index),
                lambda _value, page=key: open_page(self, page)))
        for identifier, key, fallback, callback in (
            ("capture_area", "tools_capture_start", "Capture area", self.tools_setting_ui.start_capture),
            ("palette", "palette_title", "Color palette", self.tools_setting_ui.open_palette),
            ("new_note", "widgets_note_add", "New note", self.widgets_setting_ui.add_note),
            ("toggle_filter", "screen_filter_start", "Turn filter on", self.screen_care_setting_ui.toggle_filter),
            ("workshop", "workshop_manage", "Workshop", self.open_workshop),
            ('scene_templates', 'scene_templates', 'Scene templates', self.scene_setting_ui.open_templates),
        ):
            self.action_registry.register(Action(identifier, key, fallback, lambda _value, run=callback: run()))
        self.command_history = CommandHistory.for_storage(self.lifetime.storage)
        action = QAction(self)
        retranslator.bind(action, "command_palette_title")
        action.setShortcuts([QKeySequence("Ctrl+K"), QKeySequence("Ctrl+Shift+P")])
        action.setShortcutContext(Qt.ShortcutContext.ApplicationShortcut)
        self.lifetime.connect_owned(action.triggered, self.open_command_palette)
        self.addAction(action)              # the shortcut; the sidebar's search field is the visible way in
        self.command_palette_action = action

    def _register_setting_commands(self) -> None:
        """Every setting is found by its name in the palette too, and runs through the menu's own action."""
        for entry in (entry for group in SETTINGS_GROUPS for entry in group.entries):
            action = self.settings_actions.get(entry.name)
            if action is not None:
                self.action_registry.register(Action("setting." + entry.name, entry.key, entry.fallback,
                                                     lambda _value, run=action.trigger: run()))

    def bring_to_front(self) -> None:
        """Show the window the way it was left: a maximised one stays maximised."""
        self.setWindowState(self.windowState() & ~Qt.WindowState.WindowMinimized)
        self.show()
        self.raise_()
        self.activateWindow()

    def open_command_palette(self) -> None:
        """Show one persistent palette; reopening never duplicates dialogs."""
        if self.command_palette is None:
            self.command_palette = CommandPaletteDialog(self.action_registry, self.command_history, self)
        self.command_palette.show()
        self.command_palette.raise_()
        self.command_palette.activateWindow()

    def toggle_shortcut_sheet(self) -> None:
        """
        開關快速鍵速查表。已經開著就收起來，所以同一個快速鍵按第二次是關閉——
        不然使用者得去找別的方法把它關掉。
        Toggle the shortcut sheet: pressing the same shortcut again closes it,
        rather than leaving the user hunting for another way to dismiss it.
        """
        existing = getattr(self, "shortcut_sheet", None)
        if existing is not None:
            try:
                existing.close()
            except RuntimeError:  # pragma: no cover - 底層物件已消失
                pass
            self.shortcut_sheet = None
            return
        sheet = build_sheet(
            get_hotkey_bindings(),
            lambda action: hotkey_action_label(action),
            title=translate("shortcut_sheet_title", "Shortcuts"))
        if sheet is None:
            return
        sheet.set_ui_window_flag()
        sheet.showFullScreen()
        self.shortcut_sheet = sheet

    @owned_callback
    def _on_rule_fired(self, rule: dict) -> None:
        """
        一條規則剛剛成立。動作全部對應到既有的能力，所以規則引擎不會做出
        使用者在別的地方做不到的事。
        A rule just became true. Every action maps to something already
        available elsewhere, so the engine can do nothing the user cannot.
        """
        action = rule.get("action")
        value = str(rule.get("value", ""))
        front_engine_logger.info(
            f"[FrontEngineMainUI] rule '{rule.get('label')}' -> {action} {value}")
        try:
            result = self.action_registry.invoke(action, value)
            service = getattr(self, 'rule_engine_service', None)
            if isinstance(result, DeferredAction):
                if service is not None:
                    if result.result is None:
                        self.lifetime.connect_owned(result.finished, lambda success, error: service.record_execution(rule, success, error))
                    else:
                        service.record_execution(rule, result.result, result.error)
                return
            success = result is not False
            error = '' if success else 'Action did not complete'
        except (OSError, ValueError, RuntimeError) as exception:
            success, error = False, str(exception)
            front_engine_logger.warning(f"[MainUI] rule action failed: {exception!r}")
        service = getattr(self, 'rule_engine_service', None)
        if service is not None:
            service.record_execution(rule, success, error)

    def _on_desktop_pin_changed(self, pinned: bool) -> None:
        """
        控制中心切換了「綁在虛擬桌面」。停止時服務會把自己藏起來的放回來，
        所以關掉之後不會留下一堆看不見的覆蓋層。
        The control center toggled the virtual desktop pin. Stopping restores
        what the service hid, so switching it off leaves nothing invisible
        behind.
        """
        front_engine_logger.info(f"[FrontEngineMainUI] desktop pin | pinned={pinned}")
        if pinned:
            self.virtual_desktop_service.start()
        else:
            self.virtual_desktop_service.stop()

    @owned_callback
    def _on_smart_pause_changed(self, paused: bool, reason: str) -> None:
        """
        智慧暫停回呼：規則成立時隱藏覆蓋層，規則解除時還原（僅還原本服務
        自己隱藏的部分，避免覆蓋使用者手動操作）。正在使用的工具不收。
        Smart-pause callback: hide the overlays while a rule holds and restore
        them when it lifts — only restoring what this service hid. Tools in use
        (``stays_while_paused``) stay on screen.
        """
        front_engine_logger.info(f"[MainUI] smart pause | paused={paused}, reason={reason or '-'}")
        if paused:
            self.control_center_ui.stand_down()
            self._smart_pause_hid = True
        elif self._smart_pause_hid:
            self.control_center_ui.stand_up()
            self._smart_pause_hid = False

    @owned_callback
    def _on_midi_message(self, message: dict) -> None:
        """
        處理一則 MIDI 訊息（已經由 QueuedConnection 帶回 UI 執行緒）。
        旋鈕轉到底才算一次按下，避免轉動途中連續觸發。
        Handle one MIDI message, already brought back to the UI thread by the
        queued connection. A knob only counts once it reaches the top, so
        turning it does not fire repeatedly on the way.
        """
        if message.get("kind") == "note" and not message.get("pressed"):
            return
        if message.get("kind") == "control" and int(message.get("value", 0)) < 127:
            return
        key = binding_key(message)
        # 遙控設定對話框正在「學習」的話，這一則訊息是拿來新增綁定的，不是拿來
        # 觸發動作的。少了這一段，那顆「學習」按鈕從頭到尾沒有任何東西呼叫它，
        # 整個 UI 也就沒有辦法建立 MIDI 綁定。
        # While the remote dialog is learning, this message defines a binding
        # rather than triggering one. Without this the Learn button had no caller
        # at all, and there was no way to create a MIDI binding from the UI.
        dialog = getattr(self, "remote_dialog", None)
        if dialog is not None:
            try:
                if dialog.learn(key):
                    return
            except RuntimeError:  # pragma: no cover - dialog closed mid-message
                self.remote_dialog = None
        action = current_bindings().get(key)
        if action:
            self._handle_hotkey(action)

    def start_signage(self) -> Optional[str]:
        """開始輪播；設定要求、而且托盤能把視窗叫回來時才收起主視窗。"""
        first = self.signage_service.start()
        if first is not None and current_signage_settings().get("hide_window", True):
            self._hide_for_signage()
        return first

    def _hide_for_signage(self) -> None:
        """
        收起主視窗——但只在系統匣真的能把它叫回來的時候。沒有系統匣就等於
        把唯一能關掉輪播的畫面藏起來，重開也只會再被藏一次，使用者就只能去
        手動改設定檔了。
        Put the main window away - but only when the tray can actually bring it
        back. Without a tray this would hide the only screen that can turn the
        rotation off, and restarting just hides it again, leaving the settings
        file as the only way out.
        """
        if tray_can_restore_window(self):
            self.hide()
            return
        front_engine_logger.info(
            "[FrontEngineMainUI] signage kept the window visible: no tray to restore it from")

    def stop_signage(self) -> None:
        """停止輪播並把主視窗放回來。"""
        self.signage_service.stop()
        self.show()

    @owned_callback
    def _on_sharing_changed(self, sharing: bool, match: str) -> None:
        """
        偵測到會議程式開著／關掉時，自動把覆蓋層藏出擷取結果或放回去。
        遮蔽用的覆蓋層不受影響——它們本來就是要被看到的。
        Hide the overlays from the capture when a meeting app appears, and put
        them back when it goes. Masking overlays are left alone: being seen is
        the whole point of them.
        """
        front_engine_logger.info(
            f"[MainUI] screen sharing={sharing}" + (f" | {match}" if match else ""))
        report = self.control_center_ui.set_auto_hide_from_capture(sharing)
        self.pet_home_ui.sharing_changed(sharing)
        if sharing and report is not None:
            self._last_toast = show_toast(capture_report_message(report, sharing=True))

    @owned_callback
    def _show_reminder(self, label: str) -> None:
        """提醒到期：在畫面上方顯示一張會自己消失的提示卡。"""
        front_engine_logger.info(f"[MainUI] reminder | {label}")
        self._last_toast = show_toast(label)

    def _persist_clipboard(self) -> None:
        """
        只有使用者勾選「保存到檔案」時才把剪貼簿歷史寫下來；沒勾就確保
        設定裡不留任何內容。
        Write the clipboard history down only when the user asked for it; when
        they did not, make sure nothing is left behind in the settings.
        """
        if user_setting_dict.get("clipboard_persist"):
            user_setting_dict["clipboard_entries"] = self.clipboard_history.to_list()
        else:
            user_setting_dict["clipboard_entries"] = []

    def set_usage_tracking(self, enabled: bool) -> bool:
        """
        開關使用時間統計並記住選擇。
        Stopping takes effect before the choice is saved, so a failed write cannot keep
        sampling going; True when the choice was saved.
        """
        if not enabled:
            self.usage_service.stop()
        saved = self._remember_collection_choice("usage_tracking", enabled)
        if enabled:
            self.usage_service.start()
        return saved

    def set_clipboard_history(self, enabled: bool) -> bool:
        """
        開關剪貼簿歷史紀錄並記住選擇。
        Stopping takes effect before the choice is saved, so a failed write cannot keep
        the watcher reading the clipboard; True when the choice was saved.
        """
        if not enabled:
            self.clipboard_watcher.stop()
        saved = self._remember_collection_choice("clipboard_history", enabled)
        if enabled:
            self.clipboard_watcher.start()
        return saved

    def _remember_collection_choice(self, key: str, enabled: bool) -> bool:
        """
        Keep the choice in the live settings and save it; on a failed write tell the user
        that this session follows the choice but the next launch may not.
        """
        user_setting_dict[key] = bool(enabled)
        try:
            write_user_setting()
        except (OSError, TypeError, ValueError) as error:
            front_engine_logger.warning(f"[MainUI] could not save {key}={bool(enabled)}: {error!r}")
            self._last_toast = show_toast(translate(
                "settings_choice_not_saved",
                "Applied for now, but the choice could not be saved: "
                "the next launch may still use the previous setting"))
            return False
        return True

    def refresh_rule_services(self) -> None:
        """
        設定對話框按下確定後呼叫：規則與對照表都是每次輪詢重讀，所以只要把
        提醒的計時歸零，其餘服務下一輪就會自己拿到新設定。
        Called after a rule dialog is accepted. Rules and profiles are re-read on
        every poll, so only the reminder timers need resetting here.
        """
        if getattr(self, "reminder_service", None) is not None:
            self.reminder_service.tracker.reset()

    # 關閉時要停掉的背景服務，依相依性由外而內排列
    # The background services to stop on close, outermost first.
    def open_workshop(self, kind: str = "scene", path: str = "") -> None:
        """Show one persistent manager; hiding it leaves an upload running."""
        from frontengine.ui.dialog.workshop_dialog import WorkshopDialog
        if self.workshop_dialog is None:
            self.workshop_dialog = WorkshopDialog(self, self.workshop_service)
        self.workshop_dialog.select_source(kind, path)
        self.workshop_dialog.show()
        self.workshop_dialog.raise_()
        self.workshop_dialog.activateWindow()

    def _initialize_image_history(self) -> None:
        """Create a lazy image history owner; defaults do not read the clipboard or start a worker."""
        from frontengine.utils.image_history.service import ImageHistoryService
        config = user_setting_dict.get('image_clipboard_history')
        config = config if isinstance(config, dict) else {}
        self.image_history_service = ImageHistoryService(Path(getcwd()) / 'clipboard-images.sqlite3', config, self)
        self.lifetime.connect_owned(self.image_history_service.result, self._image_history_result)
        self.image_history_dialog = None

    @owned_callback
    def _image_history_result(self, kind: str, value) -> None:
        if kind == 'configure':
            user_setting_dict['image_clipboard_history'] = dict(value)
            write_user_setting()

    def open_image_history(self) -> None:
        """Open explicit image reuse/settings without enabling clipboard recording."""
        from frontengine.ui.dialog.image_history_dialog import ImageHistoryDialog
        if self.image_history_dialog is None:
            self.image_history_dialog = ImageHistoryDialog(self.image_history_service, self)
        self.image_history_dialog.show()
        self.image_history_dialog.raise_()
        self.image_history_dialog.activateWindow()

    def _initialize_capture_history(self) -> None:
        """Subscribe only explicit region captures to an independently opted-in local index."""
        from frontengine.utils.image_history.capture_service import CaptureHistoryService
        config = user_setting_dict.get('capture_history')
        config = config if isinstance(config, dict) else {}
        self.capture_history_service = CaptureHistoryService(Path(getcwd()) / 'capture-history.sqlite3', config, self)
        self.lifetime.connect_owned(self.tools_setting_ui.captured, self.capture_history_service.capture)
        self.lifetime.connect_owned(self.capture_history_service.result, self._capture_history_result)
        self.capture_history_dialog = None

    def _initialize_tasks(self) -> None:
        """Own local task persistence without a timer/thread until a user opens it."""
        from frontengine.utils.todo.service import TodoService
        self.todo_service = TodoService(Path(getcwd()) / 'tasks.json', self)
        self.widgets_setting_ui.configure_tasks(self.todo_service)

    def _initialize_asset_library(self) -> None:
        """Own a lazy local catalog; do not scan files until the user opens it."""
        from frontengine.utils.asset_library.service import AssetLibraryService
        self.asset_library_service = AssetLibraryService(Path(getcwd()), self)
        self.asset_library_dialog = None

    def _initialize_window_follow(self) -> None:
        """Keep temporary native target bindings under the shared batch lifecycle."""
        from frontengine.utils.window_pin.follow_window import WindowFollowService
        self.window_follow_service = WindowFollowService(self)
        self.window_follow_dialog = None
        self.lifetime.connect_owned(self.control_center_ui.overlay_visibility_changed, self.window_follow_service.set_group_hidden)
        self.lifetime.connect_owned(self.control_center_ui.window_follow_requested, self.open_window_follow)
        self.control_center_ui.register_cleanup(self.window_follow_service.detach_all)

    def open_window_follow(self) -> None:
        """Choose a registered overlay and explicit native window in one reusable manager."""
        from frontengine.ui.dialog.window_follow_dialog import WindowFollowDialog
        if self.window_follow_dialog is None:
            self.window_follow_dialog = WindowFollowDialog(self.window_follow_service,
                                                          self.control_center_ui._all_overlay_widget_lists, self)
        self.window_follow_dialog.show()
        self.window_follow_dialog.raise_()

    def _initialize_monitor_profiles(self) -> None:
        """Adapt only registered Qt windows, respecting active target-follow bindings."""
        from frontengine.utils.window_pin.topology_profiles import MonitorProfileService
        self.monitor_profiles_service = MonitorProfileService(
            Path(getcwd()) / 'monitor-profiles.json', self.control_center_ui._all_overlay_widget_lists,
            self, excluded=lambda widget: id(widget) in self.window_follow_service.bindings)
        self.monitor_profiles_dialog = None
        self.monitor_profiles_service.set_enabled(bool(user_setting_dict.get('monitor_profiles_auto')))
        self.lifetime.connect_owned(self.control_center_ui.monitor_profiles_requested, self.open_monitor_profiles)

    def _monitor_profiles_enabled(self, enabled: bool) -> None:
        user_setting_dict['monitor_profiles_auto'] = bool(enabled)
        write_user_setting()

    def open_monitor_profiles(self) -> None:
        """Review explicit save/restore and separate automatic adaptation opt-in."""
        from frontengine.ui.dialog.monitor_profiles_dialog import MonitorProfilesDialog
        if self.monitor_profiles_dialog is None:
            self.monitor_profiles_dialog = MonitorProfilesDialog(
                self.monitor_profiles_service, self, enabled_changed=self._monitor_profiles_enabled)
        self.monitor_profiles_dialog.show()
        self.monitor_profiles_dialog.raise_()

    def open_asset_library(self) -> None:
        """Manage selected assets and review exact scene/preset reference repairs."""
        from frontengine.ui.dialog.asset_library_dialog import AssetLibraryDialog
        if self.asset_library_dialog is None:
            self.asset_library_dialog = AssetLibraryDialog(self.asset_library_service,
                                                         self.scene_setting_ui.visual_editor.document, self)
        self.asset_library_dialog.show()
        self.asset_library_dialog.raise_()

    def _close_asset_library(self) -> None:
        dialog = getattr(self, 'asset_library_dialog', None)
        if dialog is not None:
            dialog.abort_repair()
            dialog.close()

    @owned_callback
    def _capture_history_result(self, kind: str, value) -> None:
        if kind == 'configure':
            user_setting_dict['capture_history'] = dict(value)
            write_user_setting()

    def open_capture_history(self) -> None:
        """Review/search saved captures; opening alone never enables saving or OCR."""
        from frontengine.ui.dialog.image_history_dialog import ImageHistoryDialog
        if self.capture_history_dialog is None:
            self.capture_history_dialog = ImageHistoryDialog(self.capture_history_service, self, capture_mode=True)
        self.capture_history_dialog.show()
        self.capture_history_dialog.raise_()
        self.capture_history_dialog.activateWindow()

    _CLOSING_SERVICES = (
        "image_history_service",
        "capture_history_service",
        "todo_service",
        "asset_library_service",
        "window_follow_service",
        "monitor_profiles_service",
        "workshop_service",
        "preset_schedule_service", "theme_schedule_service", "usage_service",
        "signage_service", "screensaver_service",
        "remote_server", "midi_input", "share_watch_service", "reminder_service",
        "app_profile_service", "smart_pause_service", "virtual_desktop_service",
        "rule_engine_service", "hotkey_service",
    )

    def _close_history_dialogs(self) -> None:
        for attribute in ('image_history_dialog', 'capture_history_dialog', 'window_follow_dialog',
                          'monitor_profiles_dialog', 'platform_capabilities_dialog'):
            dialog = getattr(self, attribute, None)
            if dialog is not None:
                dialog.close()
    def _plugin_grants(self) -> dict:
        grants = user_setting_dict.get('plugin_grants')
        if not isinstance(grants, dict):
            grants = {}
            user_setting_dict['plugin_grants'] = grants
        return grants

    def _authorize_plugin(self, manifest) -> bool:
        words = language_wrapper.language_word_dict
        body = words.get('plugin_grant_body',
                        'Plugin: {name}\nDeclared capabilities: {permissions}\n'
                        'Digest: {digest}\n\nThis Python plugin runs with full application '
                        'privileges. The declaration is not an OS sandbox. Trust this version?')
        response = QMessageBox.question(
            self, words.get('plugin_grant_title', 'Plugin permissions'),
            body.format(name=manifest.plugin_id, permissions=', '.join(manifest.permissions) or 'ui',
                        digest=manifest.digest),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No)
        return response == QMessageBox.StandardButton.Yes

    def _prepare_pet_profiles(self) -> list | None:
        sessions = {}
        for widget in self.control_center_ui.all_overlays():
            session = getattr(widget, 'profile_session', None)
            if session is not None and not getattr(session, '_closed', False):
                sessions[id(session)] = session
        prepared, success = [], True
        for session in sessions.values():
            try:
                pet = session._prepare_close()
            except Exception:  # keep the pets already prepared cancellable
                front_engine_logger.exception('[FrontEngineMainUI] pet close preparation failed')
                pet = None
            if pet is None:
                success = False
            else:
                prepared.append(pet)
        if not success:
            for pet in prepared:
                pet.cancel()
            self.statusBar().showMessage(translate('pet_profile_save_failed'))
            return None
        return prepared

    def _prepare_shutdown(self) -> list | None:
        versions = getattr(self, 'preset_versions_dialog', None)
        if versions is not None and not versions.cancel_preview():
            self.statusBar().showMessage(translate('pet_home_result_save_failed'))
            return None
        pet_page = getattr(self, 'pet_setting_ui', None)
        if pet_page is not None:
            pet_page.stop_focus_session()
        prepared = self._prepare_pet_profiles()
        if prepared is None:
            return None
        try:
            home = getattr(self, 'pet_home_ui', None)
            if home is not None and not home.service._closed:
                token = home._prepare_shutdown()
                if token is None:
                    raise ValueError(translate('pet_home_save_failed_exit'))
                prepared.append(token)
            if user_setting_dict.get("restore_last_session") and not save_last_session(self):
                raise ValueError(translate('pet_home_result_save_failed'))
            self._save_page_state()
            self.pet_setting_ui.remember_desktop_pets()
            self._persist_clipboard()
            self._save_window_geometry()
            usage = getattr(self, 'usage_service', None)
            if usage is not None:
                usage.save()
            write_user_setting()
        except Exception as error:  # any failure must hand back the prepared pets and home
            for token in reversed(prepared):
                token.cancel()
            front_engine_logger.warning(f"[FrontEngineMainUI] shutdown save failed: {error!r}")
            self.statusBar().showMessage(translate('pet_home_result_save_failed') + " " + str(error))
            return None
        return prepared

    def request_shutdown(self) -> CloseDisposition:
        if self.lifetime.closed:
            return CloseDisposition.CLOSED
        if self.lifetime.state is RuntimeState.RETIRING:
            return CloseDisposition.DRAINING
        for child in self.children():
            if not isinstance(child, QLayout):
                self.lifetime.adopt(child)
        self.lifetime.begin_prepare()
        try:
            prepared = self._prepare_shutdown()
        except Exception:  # an unexpected error must not leave the lifetime stuck preparing
            front_engine_logger.exception('[FrontEngineMainUI] shutdown preparation failed')
            prepared = None
        if prepared is None:
            self.lifetime.cancel_prepare()
            if getattr(self, 'system_tray', None) is not None and not self.isVisible():
                self.bring_to_front()          # the reason is in its status bar
            return CloseDisposition.REFUSED
        self._shutdown_done = True
        if self.main_app is not None:
            # Teardown closes the overlays; with the main window hidden (tray quit) the last
            # visible one would make Qt quit before retirement drains. _runtime_finished exits.
            self.main_app.setQuitOnLastWindowClosed(False)
        self.lifetime.block(RuntimeError('Retirement cleanup is in progress'))
        self.lifetime.close()
        try:
            self._teardown(prepared)
        except Exception as error:
            self.lifetime.block(error, report=True)
            front_engine_logger.exception('[FrontEngineMainUI] retirement cleanup failed')
        else:
            self.lifetime.error = None
        return CloseDisposition.DRAINING

    def _shutdown(self) -> bool:
        return self.request_shutdown() is not CloseDisposition.REFUSED

    def _teardown(self, prepared) -> None:
        for token in prepared:
            token.finalize()
        home = getattr(self, 'pet_home_ui', None)
        if home is not None:
            home._finish_shutdown()
        front_engine_logger.info("[FrontEngineMainUI] shutdown")
        if getattr(self, "command_palette", None) is not None:
            self.command_palette.close()
        if getattr(self, "preset_versions_dialog", None) is not None:
            self.preset_versions_dialog.close()
        self._close_history_dialogs()
        self._close_asset_library()
        self._stop_services()
        self.text_setting_ui.stop_file_preview()
        self.image_setting_ui.close_image_compare()
        self.pet_setting_ui.stop_asset_preparation()
        self.tools_setting_ui.close_palette()
        self.tools_setting_ui.close_capture_editor()
        self.tools_setting_ui.close_live_ocr()
        self.widgets_setting_ui.close_task_editor()
        from frontengine.user_setting.scene_setting import release_scene_packages
        if hasattr(self, 'tools_setting_ui'):
            self.tools_setting_ui.recorder.close()
        self._stop_page_services()
        # Assets must outlive all scene/pet widgets that may still read them.
        self.scene_setting_ui.shutdown_scene()
        self._clear_overlays()
        from frontengine.ui.plugin_pages import shutdown_pages
        shutdown_pages(self)
        release_scene_packages()
        # 執行緒執行狀態跟著行程活著，不放開的話關掉程式之後螢幕還是不會睡。
        # The execution state lives with the process: without releasing it the
        # display keeps refusing to sleep after the application is gone.
        if getattr(self, "keep_awake", None) is not None:
            self.keep_awake.disable()
        self.scene_setting_ui.close_scene()


    def close(self) -> bool:
        """Ask to shut down; False when refused, with the reason in the status bar."""
        return self._shutdown()

    def _retirement_failed(self, error) -> None:
        self.statusBar().showMessage(translate('runtime_shutdown_failed').format(error=error))
        self.shutdown_failed.emit(error)

    def _runtime_finished(self) -> None:
        application = self.main_app
        QMainWindow.close(self)
        self.shutdown_finished.emit()
        if application is not None:
            application.exit(0)

    def _abort_construction(self) -> None:
        for child in self.children():
            if not isinstance(child, QLayout):
                self.lifetime.adopt(child)
        self._shutdown_done = True
        self.lifetime.block(RuntimeError('Constructor cleanup is in progress'))
        self.lifetime.close()
        try:
            self._stop_services()
            home = getattr(self, 'pet_home_ui', None)
            if home is not None and not home.shutdown():
                raise RuntimeError('Partially constructed home could not close')
            pet = getattr(self, 'pet_setting_ui', None)
            if pet is not None:
                pet.stop_asset_preparation()
        except Exception as error:
            self.lifetime.block(error, report=True)
        else:
            self.lifetime.error = None

    def _workers_pending(self) -> bool:
        critical = getattr(self, "critical_ext", None)
        if critical is not None and critical.is_alive():
            return True
        for name in ('hotkey_service', 'remote_server'):
            service = getattr(self, name, None)
            if service is not None and service.pending():
                return True
        for name in ('asset_library_service', 'todo_service', 'image_history_service', 'capture_history_service'):
            service = getattr(self, name, None)
            worker = getattr(service, 'worker', service)
            thread = getattr(worker, 'thread', None)
            if thread is not None and thread.is_alive():
                return True
        return False

    def _stop_services(self) -> None:
        """停掉所有背景服務（沒建立起來的就跳過）。"""
        for name in self._CLOSING_SERVICES:
            service = getattr(self, name, None)
            if service is not None:
                if name == "usage_service":
                    service.stop(save=False)
                else:
                    service.stop()
        if getattr(self, "clipboard_watcher", None) is not None:
            self.clipboard_watcher.stop()
        if getattr(self, "critical_ext", None) is not None:
            self.critical_ext.stop()

    def _save_page_state(self) -> None:
        if getattr(self, "widgets_setting_ui", None) is not None:
            self.widgets_setting_ui.save_notes()

    def _stop_page_services(self) -> None:
        if getattr(self, "widgets_setting_ui", None) is not None:
            self.widgets_setting_ui.stop_spectrum()
        if getattr(self, "tools_setting_ui", None) is not None:
            self.tools_setting_ui.release_pinned_windows()
            self.tools_setting_ui.close_pinned()
            # 複本註冊的是 DWM 縮圖，那是系統資源：視窗沒了也不會自己消失。
            # A replica holds a DWM thumbnail, a system resource that does not
            # go away just because the process is closing.
            self.tools_setting_ui.close_replicas()
            self.tools_setting_ui.stop_camera()
            self.tools_setting_ui.stop_virtual_camera()

    def _clear_overlays(self) -> None:
        """
        關閉並清空各分頁記著的覆蓋層。要先 close() 才丟參考：closeEvent 才是
        停計時器、放掉媒體與攝影機的地方。
        Close the overlays each page is holding, then empty the lists. close()
        comes first because closeEvent is what stops timers and releases media.
        """
        self.control_center_ui.clear_all()
        self.wallpaper_setting_ui.wallpaper_widgets.clear()

    def debug_close(self) -> None:
        """Debug 模式下強制退出 / Force exit in debug mode"""
        self.request_shutdown()


def _tell_start_failed(reason: str) -> None:
    if QGuiApplication.platformName() == "offscreen":
        return
    QMessageBox.critical(None, "FrontEngine", translate("start_failed", "FrontEngine could not start: {reason}").format(
        reason=reason))


def start_front_engine(debug: bool = False, preset: Optional[str] = None) -> None:
    """
    啟動 FrontEngine 主程式
    Start FrontEngine main application

    :param debug: 是否啟用 Debug 模式 (Enable debug mode)
    :param preset: 啟動時要套用的預設集名稱，覆蓋設定中的啟動預設集
        (Preset name to apply on launch; overrides the configured startup preset)
    """
    if sys.platform == 'darwin':
        # macOS needs the core format before QApplication creates internal contexts.
        from PySide6.QtGui import QSurfaceFormat
        from frontengine.show.scene.view3d import surface_format
        QSurfaceFormat.setDefaultFormat(surface_format())
    main_app = QApplication(sys.argv)
    if QGuiApplication.platformName() != "offscreen":
        autostart_service.refresh()
    try:
        window = FrontEngineMainUI(main_app=main_app, debug=debug)
    except (StorageInUse, StorageUnavailable, MainRuntimeInUse) as error:
        front_engine_logger.error(f"[FrontEngineMainUI] cannot start: {error!r}")
        # The packaged build has no console: without this, starting it twice does nothing at all.
        if sys.stderr is not None:
            print(str(error), file=sys.stderr)
        _tell_start_failed(str(error))
        raise SystemExit(1) from error
    if preset:
        apply_named_preset(window, preset)
    try:
        window.startup_setting()
    except Exception as error:
        print(repr(error))
    sys.exit(main_app.exec())


def main() -> None:
    """
    命令列進入點，支援 --preset 與 --debug。
    Command-line entry point supporting --preset and --debug.
    """
    import argparse

    parser = argparse.ArgumentParser(
        prog="frontengine", description="FrontEngine desktop overlay"
    )
    parser.add_argument(
        "--preset", default=None, help="Preset name to auto-apply on launch"
    )
    parser.add_argument(
        "--debug", action="store_true", help="Enable debug auto-close timer"
    )
    parser.add_argument(
        autostart_service.AUTOSTART_FLAG, action="store_true",
        help="Started with the session: run in the data directory recorded when that was switched on"
    )
    # Ignore unknown args so Qt's own flags don't break parsing.
    args, _unknown = parser.parse_known_args()
    if args.autostart:
        directory = autostart_service.recorded_directory()
        if directory is not None:
            os.chdir(directory)
    start_front_engine(debug=args.debug, preset=args.preset)
