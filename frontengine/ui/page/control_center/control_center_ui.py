from frontengine.ui.runtime_lifetime import owned_action
from typing import Callable, Optional

from PySide6.QtCore import QTimer, Qt, Signal
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QLabel, QPushButton, QScrollArea, QTextEdit, QWidget,
)

from frontengine.show.toast.toast_widget import show_toast
from frontengine.show.window_helpers import set_overlay_locked
from frontengine.ui.color.global_color import error_color, output_color
from frontengine.ui.page.control_center.overlay_entries import OverlayEntry, OverlayKind, entries_of
from frontengine.ui.page.gif.gif_setting_ui import GIFSettingUI
from frontengine.ui.page.image.image_setting_ui import ImageSettingUI
from frontengine.ui.page.particle.particle_setting_ui import ParticleSettingUI
from frontengine.ui.page.scene_setting.scene_setting_ui import SceneSettingUI
from frontengine.ui.page.sound_player.sound_player_setting_ui import SoundPlayerSettingUI
from frontengine.ui.page.text.text_setting_ui import TextSettingUI
from frontengine.ui.page.video.video_setting_ui import VideoSettingUI
from frontengine.ui.page.web.web_setting_ui import WEBSettingUI
from frontengine.user_setting.user_setting_file import clear_overlay_geometry, user_setting_dict
from frontengine.ui.page.layout_kit import SettingPage
from frontengine.ui.page.overlay_list import OverlayList
from frontengine.ui.page.action_menu import ActionMenu
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.retranslate import retranslator, tr, translate
from frontengine.utils.screen_privacy import capture_affinity
from frontengine.utils.screen_privacy.capture_affinity import CaptureReport
from frontengine.utils.virtual_desktop import virtual_desktop
from frontengine.utils.power_mode.power_mode import (
    TIER_BALANCED, TIER_HIGH, TIER_SAVER, normalize_tier,
)
from frontengine.utils.redirect_manager.redirect_manager_class import redirect_manager_instance


# What a capture pass tells the user, by outcome; sharing adds the cases manual hiding never toasts.
_CAPTURE_MESSAGES = {
    "all": ("screen_privacy_toast", "Overlays hidden from screen capture"),
    "partial": ("screen_privacy_toast_partial",
                "Only {succeeded} of {eligible} overlays could be hidden from screen capture"),
    "failed": ("screen_privacy_toast_failed", "Overlays could not be hidden from screen capture"),
    "none": ("screen_privacy_toast_none", "Screen sharing detected: no overlays are open to hide"),
    "unsupported": ("screen_privacy_toast_unsupported",
                    "Screen sharing detected, but this system cannot hide overlays from capture"),
}


def capture_report_message(report: CaptureReport, sharing: bool = True) -> str:
    """The toast for a capture pass: claims success only when every shown overlay took it."""
    outcome = report.outcome
    if not sharing and outcome in ("none", "unsupported"):
        return ""
    key, fallback = _CAPTURE_MESSAGES[outcome]
    values = {"succeeded": report.succeeded, "eligible": report.eligible}
    try:
        return translate(key, fallback).format(**values)
    except (IndexError, KeyError, ValueError):
        return fallback.format(**values)


class ControlCenterUI(SettingPage):
    """
    ControlCenterUI: 控制中心面板，集中管理各種 widget 與 log panel
    ControlCenterUI: Control center panel to manage widgets and log panel
    """
    performance_changed = Signal(str, bool)

    # 「綁在目前的虛擬桌面」的開關。實際的隱藏／還原是主視窗上的服務在做，
    # 這個頁面只負責狀態；用訊號通知才不必讓分頁反過來抓住主視窗。
    # The virtual-desktop pin toggle. The hiding and restoring belongs to the
    # main window's service; a signal keeps this page from reaching back up to
    # the main window to reach it.
    desktop_pin_changed = Signal(bool)
    overlay_visibility_changed = Signal(bool)
    page_requested = Signal(str)          # a row's own page, by its stable ID
    window_follow_requested = Signal()
    monitor_profiles_requested = Signal()

    def __init__(
            self,
            video_setting_ui: VideoSettingUI,
            image_setting_ui: ImageSettingUI,
            web_setting_ui: WEBSettingUI,
            gif_setting_ui: GIFSettingUI,
            sound_player_setting_ui: SoundPlayerSettingUI,
            text_setting_ui: TextSettingUI,
            scene_setting_ui: SceneSettingUI,
            particle_setting_ui: ParticleSettingUI,
            redirect_output: bool = True,
            pet_setting_ui=None,
            *, lifetime):
        front_engine_logger.info(
            f"[ControlCenterUI] Init | video={video_setting_ui}, image={image_setting_ui}, web={web_setting_ui}, "
            f"gif={gif_setting_ui}, sound={sound_player_setting_ui}, text={text_setting_ui}, "
            f"scene={scene_setting_ui}, particle={particle_setting_ui}, redirect_output={redirect_output}"
        )
        super().__init__("tab_control_center_text", "page_subtitle_control_center",
                         "Control Center",
                         "Reach every overlay on screen, whichever page opened it.", lifetime=lifetime)

        # Layout
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

        # UI instance
        self.video_setting_ui = video_setting_ui
        self.image_setting_ui = image_setting_ui
        self.web_setting_ui = web_setting_ui
        self.gif_setting_ui = gif_setting_ui
        self.sound_player_setting_ui = sound_player_setting_ui
        self.text_setting_ui = text_setting_ui
        self.scene_setting_ui = scene_setting_ui
        self.particle_setting_ui = particle_setting_ui
        self.pet_setting_ui = pet_setting_ui

        # Buttons
        self.clear_video_button = self._create_button("control_center_close_all_video", self.clear_video)
        self.clear_image_button = self._create_button("control_center_close_all_image", self.clear_image)
        self.clear_gif_button = self._create_button("control_center_close_all_gif", self.clear_gif)
        self.clear_web_button = self._create_button("control_center_close_all_web", self.clear_web)
        self.clear_sound_button = self._create_button("control_center_close_all_sound", self.clear_sound)
        self.clear_text_button = self._create_button("control_center_close_all_text", self.clear_text)
        self.clear_scene_button = self._create_button("control_center_scene", self.clear_scene)
        self.clear_redirect_button = self._create_button("control_center_clear_log_panel", self.clear_redirect)
        self.hide_all_button = self._create_button("control_center_hide_all", self.hide_all)
        self.show_all_button = self._create_button("control_center_show_all", self.show_all)
        # 全域靜音狀態 / Global mute state
        self._muted = False
        # 全域不透明度（None 表示尚未使用過）/ Global opacity level (None until first used)
        self._global_opacity = None
        self.mute_all_button = self._create_button("control_center_mute_all", self.toggle_mute_all)
        # 覆蓋層鎖定（點擊穿透）與綠幕背景 / Overlay lock (click-through) and chroma key
        self._chroma_key = False
        self.unlock_check = self._create_switch(
            "control_center_unlocked", "Overlays take the mouse, so they can be dragged",
            lambda on: self.set_lock_all(not on))
        self.chroma_key_check = self._create_switch(
            "control_center_chroma_key", "Green background for chroma key", self.set_chroma_key)
        self.reset_positions_button = self._create_button(
            "control_center_reset_positions", self.reset_overlay_positions)
        self._low_power = False
        # 其他分頁登記進來的覆蓋層來源（桌布、專注、護眼、簡報…）
        # Overlay sources registered by the other pages: wallpaper, focus, screen care, presenting.
        self._extra_overlay_sources: list[tuple[Callable[[], list], OverlayKind]] = []
        self._cleanup_callbacks: list = []
        self._before_close_callbacks: list = []
        self.low_power_check = self._create_switch(
            "control_center_low_power", "Low power", self.set_low_power)
        self._hidden_from_capture = False       # either of the two below
        self._capture_manual = False            # the user's own "Hide from capture"
        self._capture_auto = False              # meeting detection asked for it
        self._capture_toast = None
        capture_affinity.set_hidden(False)
        lifetime.connect_owned(lifetime.overlay_added, self._join_the_others)
        # What hide_all and smart pause did, so that resuming gives back only what it took.
        self._groups_hidden = False
        self._stood_down: list = []
        self._stand_down_hid_groups = False
        self.capture_check = self._create_switch(
            "control_center_hide_from_capture", "Hide from screen capture", self._hide_from_capture_switched)
        self.capture_check.setEnabled(capture_affinity.available())
        # 綁在虛擬桌面上：切到別的桌面就把覆蓋層收起來，切回來再放出來。
        # Pin to this virtual desktop: put the overlays away on another desktop
        # and bring them back on return.
        self._desktop_pinned = False
        self.desktop_pin_check = self._create_switch(
            "control_center_desktop_pin", "Stay on this virtual desktop", self.set_desktop_pin)
        self.desktop_pin_check.setEnabled(virtual_desktop.available())
        self.clear_all_button = self._create_button("control_center_close_all", self.clear_all)

        # 畫質檔位：比省電模式更細，一次套用到所有覆蓋層
        # Quality tier: finer than the low-power switch, applied to every overlay.
        self.quality_label = tr(QLabel(), "control_center_quality", "Quality")
        self.quality_combobox = QComboBox()
        for tier, key, fallback in (
                (TIER_HIGH, "control_center_quality_high", "High"),
                (TIER_BALANCED, "control_center_quality_balanced", "Balanced"),
                (TIER_SAVER, "control_center_quality_saver", "Saver")):
            self.quality_combobox.addItem("", tier)
            retranslator.bind(self.quality_combobox, key, fallback, "setItemText",
                              self.quality_combobox.count() - 1)
        self.quality_combobox.currentIndexChanged.connect(self._apply_quality_tier)

        # Log panel
        self.log_panel = QTextEdit()
        self.log_panel.setLineWrapMode(self.log_panel.LineWrapMode.NoWrap)
        self.log_panel.setReadOnly(True)
        self.log_panel_scroll_area = QScrollArea()
        self.log_panel_scroll_area.setWidgetResizable(True)
        self.log_panel_scroll_area.setViewportMargins(0, 0, 0, 0)
        self.log_panel_scroll_area.setWidget(self.log_panel)

        self.follow_button = tr(QPushButton(), 'follow_title')
        self.follow_button.clicked.connect(self.window_follow_requested.emit)
        self.monitor_profiles_button = tr(QPushButton(), 'monitors_title')
        self.monitor_profiles_button.clicked.connect(self.monitor_profiles_requested.emit)
        self._lay_out_sections()
        self._fit_to_what_is_on(len(self.overlay_list.rows))

        close_by_type = ActionMenu((
            self.clear_video_button, self.clear_image_button, self.clear_gif_button,
            self.clear_web_button, self.clear_sound_button, self.clear_text_button,
            self.clear_scene_button), "ui_close_by_type")

        log = self.add_section("section_log", "Messages", collapsed=True)
        log.add_actions(self.clear_redirect_button)
        log.add_widget(self.log_panel_scroll_area)

        self.finish_body()
        self.set_footer(primary=self.clear_all_button, extra=(close_by_type,))
        self.clear_all_button.setProperty("tone", "danger")

        # Redirect
        if redirect_output:
            self.redirect_timer = QTimer(self)
            self.redirect_timer.setInterval(10)
            self.redirect_timer.timeout.connect(self.redirect)
            self.redirect_timer.start()
            redirect_manager_instance.set_redirect()

    def _lay_out_sections(self) -> None:
        """What is on screen comes first; what applies to all of it follows."""
        now = self.add_content_section("section_on_screen_now", "On screen now")
        now.set_foldable(False)
        self.overlay_list = now.add_widget(OverlayList(self.overlay_entries))
        self.overlay_list.page_requested.connect(self.page_requested)
        self.overlay_list.count_changed.connect(self._fit_to_what_is_on)

        everything = self.add_section("section_everything", "Everything at once")
        everything.add_inline(self.hide_all_button, self.show_all_button, self.mute_all_button)
        for switch in (self.unlock_check, self.chroma_key_check, self.capture_check, self.desktop_pin_check,
                       self.low_power_check):
            everything.add_widget(switch)
        everything.add_row(self.quality_label, self.quality_combobox)

        places = self.add_section("section_overlay_places", "Where overlays sit")
        places.add_inline(self.follow_button, self.monitor_profiles_button, self.reset_positions_button)

    def _fit_to_what_is_on(self, count: int) -> None:
        """With nothing on screen there is nothing to hide, mute or close."""
        for button in (self.hide_all_button, self.show_all_button, self.mute_all_button):
            button.setEnabled(count > 0)
        self._show_lock_state()

    @owned_action
    def _create_switch(self, label_key: str, fallback: str, callback: Callable[[bool], object]) -> QCheckBox:
        """A setting that is on or off for every overlay, shown as what it is right now."""
        switch = tr(QCheckBox(), label_key, fallback)
        switch.toggled.connect(callback)
        return switch

    @staticmethod
    def _show_switch(switch: QCheckBox, on: bool) -> None:
        """Follow a change made by a hotkey, the phone remote or a rule."""
        switch.blockSignals(True)
        switch.setChecked(on)
        switch.blockSignals(False)

    @owned_action
    def _create_button(self, label_key: str, callback) -> QPushButton:
        """
        建立按鈕、綁定事件，並記住文字來自哪個鍵，換語言時才跟得上。
        Create the button, bind the callback, and remember the key behind its
        text so a language change reaches it.
        """
        button = QPushButton(translate(label_key))
        retranslator.bind(button, label_key)
        button.clicked.connect(callback)
        return button

    def _clear_widget_list(self, widget_list: list, name: str) -> None:
        """
        關掉這一類的所有覆蓋層。和 clear_all 一樣要真的 close()：只丟 Python
        參考不會跑 closeEvent，計時器、媒體、全域監聽都停不掉，而被別處也記著的
        覆蓋層（例如網頁儀表板）根本會留在螢幕上關不掉。
        Close every overlay of this kind. As in clear_all, close() has to happen:
        dropping the Python reference never runs closeEvent, so timers, media and
        global listeners stay alive - and an overlay something else also holds a
        reference to, like the web dashboard, simply stays on screen with no way
        to dismiss it.
        """
        front_engine_logger.info(f"[ControlCenterUI] clear_{name}")
        retained = []
        for widget in widget_list[:]:
            try:
                if widget.close() is False:
                    retained.append(widget)
            except RuntimeError:  # 已經被關掉，C++ 物件不在了 / already deleted
                continue
        widget_list[:] = retained

    def clear_video(self) -> None:
        self._clear_widget_list(self.video_setting_ui.video_widget_list, "video")

    def clear_image(self) -> None:
        self._clear_widget_list(self.image_setting_ui.image_widget_list, "image")

    def clear_gif(self) -> None:
        self._clear_widget_list(self.gif_setting_ui.gif_widget_list, "gif")

    def clear_web(self) -> None:
        self._clear_widget_list(self.web_setting_ui.web_widget_list, "web")

    def clear_sound(self) -> None:
        self._clear_widget_list(self.sound_player_setting_ui.sound_widget_list, "sound")

    def clear_text(self) -> None:
        self._clear_widget_list(self.text_setting_ui.text_widget_list, "text")

    def clear_redirect(self) -> None:
        front_engine_logger.info("ControlCenterUI clear_redirect")
        self.log_panel.clear()

    def clear_scene(self) -> None:
        front_engine_logger.info("ControlCenterUI clear_scene")
        self.scene_setting_ui.close_scene()

    def clear_all(self) -> None:
        """
        關閉所有覆蓋層。先真的 close() 再清空清單：close() 會跑到 closeEvent，
        計時器、媒體、全域監聽才停得掉；只丟掉 Python 參考做不到這件事，而且
        對「其他分頁註冊進來的」覆蓋層根本沒作用——它們會留在螢幕上。
        Close every overlay. Actually call close() before emptying the lists:
        that runs closeEvent, which is what stops timers, releases media and
        drops global listeners. Merely dropping a Python reference does none of
        that, and for the overlays other pages registered it did nothing at all
        - they stayed on screen.
        """
        front_engine_logger.info("ControlCenterUI clear_all")
        for callback in self._before_close_callbacks:
            callback()
        retained = set()
        def close_overlay(widget):
            if widget.close() is False:
                retained.add(id(widget))
        self._for_each_overlay(close_overlay)
        for widget_list in self._all_overlay_widget_lists():
            widget_list[:] = [widget for widget in widget_list if id(widget) in retained]
        if retained:
            return
        self.scene_setting_ui.close_scene()
        for callback in self._cleanup_callbacks:
            try:
                callback()
            except Exception as error:
                front_engine_logger.warning(
                    f"[ControlCenterUI] cleanup failed: {error!r}")

    def register_overlay_source(self, provider: Callable[[], list], kind: Optional[OverlayKind] = None) -> None:
        """
        讓控制中心也管得到其他分頁開的覆蓋層。provider 是一個回傳 widget 清單
        的函式（每次都重新問，才拿得到當下還活著的那些）。
        Let a page hand its overlays to the control center. The provider returns
        the widget list and is asked again every time, so it always reflects
        what is actually on screen right now. ``kind`` names it in the live list.
        """
        self._extra_overlay_sources.append((provider, kind or OverlayKind()))

    def register_cleanup(self, callback: Callable[[], None]) -> None:
        """
        批次關閉之後要順手收掉的東西。例如全域輸入監聽：覆蓋層都關掉了就
        沒有東西需要它，繼續掛著只是白吃資源。
        Something to release after a batch close - a global input listener,
        say: with every overlay gone nothing needs it, and leaving it hooked
        just costs for nothing.
        """
        self._cleanup_callbacks.append(callback)

    def register_before_close(self, callback: Callable[[], None]) -> None:
        """Something to save before every overlay is closed at once."""
        self._before_close_callbacks.append(callback)

    def all_overlays(self) -> list:
        """
        目前所有還活著的覆蓋層（每次都重新問各分頁）。給需要逐一處理覆蓋層的
        服務用，例如虛擬桌面綁定。
        Every live overlay right now, re-asked from the pages each time. For
        services that work overlay by overlay, such as the virtual desktop pin.
        """
        widgets = []
        for widget_list in self._all_overlay_widget_lists():
            widgets.extend(widget_list)
        return widgets

    def overlay_entries(self) -> list[OverlayEntry]:
        """The live list: one entry per overlay, or per feature that is stopped as a whole."""
        pages = (
            (self.video_setting_ui.video_widget_list, "tab_video_text", "Video", "video"),
            (self.image_setting_ui.image_widget_list, "tab_image_text", "Image", "image"),
            (self.web_setting_ui.web_widget_list, "tab_web_text", "Web", "web"),
            (self.gif_setting_ui.gif_widget_list, "tab_gif_text", "GIF & WebP", "gif"),
            (self.text_setting_ui.text_widget_list, "tab_text_text", "Text", "text"),
            (self.sound_player_setting_ui.sound_widget_list, "tab_sound_text", "Sound", "sound"),
            (self.particle_setting_ui.particle_list, "tab_particle_text", "Particle", "particle"),
            (getattr(self.pet_setting_ui, "pet_list", []), "tab_pet_text", "Pet", "pet"),
        )
        sources = [(widgets, OverlayKind(key, fallback, icon, page=key)) for widgets, key, fallback, icon in pages]
        scene = getattr(self.scene_setting_ui, "scene", None)
        in_scene = [*(getattr(scene, "native_widgets", None) or ()), *(getattr(scene, "view_list", None) or ())]
        sources.append((in_scene, OverlayKind(
            "tab_scene_text", "Scene", "scene", page="tab_scene_text", stop=self.clear_scene)))
        for provider, kind in self._extra_overlay_sources:
            try:
                widgets = provider()
            except Exception as error:  # pragma: no cover - defensive boundary
                front_engine_logger.warning(f"[ControlCenterUI] overlay source failed: {error!r}")
                continue
            sources.append((widgets if isinstance(widgets, list) else list(widgets or ()), kind))
        # A web dashboard page is in the web page's own list as well: it belongs to the dashboard.
        claimed = {id(widget) for widgets, kind in sources if kind.stop is not None for widget in widgets}
        entries = []
        for widgets, kind in sources:
            found = entries_of(widgets, kind)
            entries += found if kind.stop is not None else [
                entry for entry in found if not claimed.intersection(entry.identity)]
        return entries

    @owned_action
    def set_desktop_pin(self, pinned: bool) -> None:
        """
        開關「綁在目前的虛擬桌面」。真正的隱藏／還原由主視窗上的服務執行，
        這裡只負責狀態與開關。
        Toggle pinning to the current virtual desktop. The hiding and restoring
        is the main window's service; this owns the state and the switch.
        """
        self._desktop_pinned = bool(pinned) and virtual_desktop.available()
        self._show_switch(self.desktop_pin_check, self._desktop_pinned)
        self.desktop_pin_changed.emit(self._desktop_pinned)

    def desktop_pinned(self) -> bool:
        return self._desktop_pinned

    @owned_action
    def toggle_desktop_pin(self) -> None:
        self.set_desktop_pin(not self._desktop_pinned)

    def _all_overlay_widget_lists(self) -> list:
        """回傳所有覆蓋層 widget 清單 / All overlay widget lists."""
        lists = [
            self.video_setting_ui.video_widget_list,
            self.image_setting_ui.image_widget_list,
            self.web_setting_ui.web_widget_list,
            self.gif_setting_ui.gif_widget_list,
            self.sound_player_setting_ui.sound_widget_list,
            self.text_setting_ui.text_widget_list,
            self.particle_setting_ui.particle_list,
        ]
        if self.pet_setting_ui is not None:
            lists.append(self.pet_setting_ui.pet_list)
        native_scene_widgets = getattr(getattr(self.scene_setting_ui, 'scene', None), 'native_widgets', None)
        if native_scene_widgets is not None:
            lists.append(native_scene_widgets)
        scene_views = getattr(getattr(self.scene_setting_ui, 'scene', None), 'view_list', None)
        if scene_views is not None:
            lists.append(scene_views)
        for provider, _kind in self._extra_overlay_sources:
            try:
                widgets = provider()
            except Exception as error:  # pragma: no cover - defensive boundary
                front_engine_logger.warning(f"[ControlCenterUI] overlay source failed: {error!r}")
                continue
            # 交回原本的清單物件（不是複本），死掉的參考才清得掉、
            # 「全部關閉」也才真的能把它們清空。
            # Hand back the provider's own list rather than a copy, so pruning
            # a dead reference - and closing everything - reaches the real one.
            if widgets:
                lists.append(widgets if isinstance(widgets, list) else list(widgets))
        return lists

    def _for_each_overlay(self, action: Callable[[QWidget], None]) -> None:
        """
        對每個仍存活的覆蓋層 widget 執行 action(widget)。手動關閉的覆蓋層因
        WA_DeleteOnClose 已被銷毀，其 Python 參考仍留在清單中，呼叫時會
        丟出 RuntimeError，這裡逐一保護並清除，避免崩潰。
        Run `action(widget)` on every live overlay widget. A widget the user
        already closed is deleted (WA_DeleteOnClose) while its Python
        reference lingers in the list, so calls raise RuntimeError — each is
        guarded and the dead reference is pruned so one cannot crash the batch.
        """
        seen = set()
        for widget_list in self._all_overlay_widget_lists():
            for widget in widget_list[:]:
                if id(widget) in seen:
                    continue
                seen.add(id(widget))
                try:
                    action(widget)
                except RuntimeError:
                    # Underlying C++ object already deleted; drop it.
                    try:
                        widget_list.remove(widget)
                    except ValueError:
                        pass
                except Exception as error:
                    front_engine_logger.warning(f'[ControlCenterUI] overlay action failed: {error!r}')

    @owned_action
    def hide_all(self) -> None:
        """暫時隱藏所有覆蓋層 / Temporarily hide every overlay."""
        front_engine_logger.info("ControlCenterUI hide_all")
        self._forget_stand_down()
        self._set_groups_hidden(True)
        self._for_each_overlay(lambda widget: widget.hide())

    @owned_action
    def stand_down(self) -> None:
        """Smart pause: hide every overlay except the tools in use (``stays_while_paused``)."""
        front_engine_logger.info("ControlCenterUI stand_down")
        self._forget_stand_down()
        self._stand_down_hid_groups = not self._groups_hidden
        self._set_groups_hidden(True)

        def apply(widget) -> None:
            if not getattr(widget, "stays_while_paused", False) and widget.isVisible():
                widget.hide()
                self._stood_down.append(widget)

        self._for_each_overlay(apply)

    @owned_action
    def stand_up(self) -> None:
        """Smart pause is over: show again what ``stand_down`` hid, and nothing the user hid."""
        front_engine_logger.info("ControlCenterUI stand_up")
        hidden = {id(widget) for widget in self._stood_down}
        groups = self._stand_down_hid_groups

        def apply(widget) -> None:
            if id(widget) in hidden:
                widget.show()

        self._for_each_overlay(apply)
        self._forget_stand_down()
        if groups:
            self._set_groups_hidden(False)

    def _forget_stand_down(self) -> None:
        self._stood_down, self._stand_down_hid_groups = [], False

    def _set_groups_hidden(self, hidden: bool) -> None:
        self._groups_hidden = hidden
        self.overlay_visibility_changed.emit(hidden)

    @owned_action
    def show_all(self) -> None:
        """重新顯示所有覆蓋層 / Re-show every overlay."""
        front_engine_logger.info("ControlCenterUI show_all")
        self._forget_stand_down()

        def apply(widget) -> None:
            if not getattr(widget, "windowless", False) and not getattr(widget, "held_back", False):
                widget.show()

        self._for_each_overlay(apply)
        self._set_groups_hidden(False)

    @owned_action
    def set_mute_all(self, muted: bool) -> None:
        """靜音／取消靜音所有支援的覆蓋層 / Mute or unmute every overlay that supports it."""
        front_engine_logger.info(f"ControlCenterUI set_mute_all | muted={muted}")
        self._muted = bool(muted)

        def apply(widget) -> None:
            setter = getattr(widget, "set_muted", None)
            if setter is not None:
                setter(self._muted)

        self._for_each_overlay(apply)
        retranslator.set_text(
            self.mute_all_button,
            "control_center_unmute_all" if self._muted else "control_center_mute_all",
            "Unmute all" if self._muted else "Mute all",)

    @owned_action
    def toggle_mute_all(self) -> None:
        """切換全域靜音狀態 / Toggle the global mute state."""
        self.set_mute_all(not getattr(self, "_muted", False))

    # --- lock / chroma key / positions -----------------------------------
    CHROMA_KEY_COLOR = "#00ff00"

    @owned_action
    def set_lock_all(self, locked: bool) -> None:
        """
        鎖定＝所有覆蓋層點擊穿透；解鎖＝可以用滑鼠把覆蓋層拖到想要的位置，
        放開時位置會被記住。寵物不受影響（它本來就要接收滑鼠）。
        Locked overlays are click-through; unlocked ones can be dragged into
        place and remember where they were dropped. The pet is left alone as it
        needs the mouse either way.
        """
        front_engine_logger.info(f"ControlCenterUI set_lock_all | locked={locked}")
        self._for_each_overlay(lambda widget: set_overlay_locked(widget, bool(locked)))
        self._show_lock_state()

    def _show_lock_state(self) -> None:
        """The switch says what the overlays do: a playing scene opens unlocked by itself."""
        states = []

        def collect(widget) -> None:
            if getattr(widget, "overlay_lockable", True) and hasattr(widget, "overlay_locked"):
                states.append(bool(widget.overlay_locked))

        self._for_each_overlay(collect)
        self._show_switch(self.unlock_check, not all(states))
        self.unlock_check.setEnabled(bool(states))

    @owned_action
    def toggle_lock_all(self) -> None:
        """切換覆蓋層鎖定狀態；有任何一個在接滑鼠時先全部鎖上。
        Toggle the overlay lock: while any overlay takes the mouse, lock them all."""
        self._show_lock_state()
        self.set_lock_all(self.unlock_check.isChecked())

    @owned_action
    def set_chroma_key(self, enabled: bool) -> None:
        """開關綠幕背景（給 OBS 之類的軟體去背用）。"""
        front_engine_logger.info(f"ControlCenterUI set_chroma_key | enabled={enabled}")
        self._chroma_key = bool(enabled)
        color = self.CHROMA_KEY_COLOR if self._chroma_key else None

        def apply(widget) -> None:
            setter = getattr(widget, "set_background_color", None)
            if setter is not None:
                setter(color)

        self._for_each_overlay(apply)
        self._show_switch(self.chroma_key_check, self._chroma_key)

    @owned_action
    def toggle_chroma_key(self) -> None:
        """切換綠幕背景 / Toggle the chroma key background."""
        self.set_chroma_key(not getattr(self, "_chroma_key", False))

    @owned_action
    def reset_overlay_positions(self) -> None:
        """忘掉記住的覆蓋層位置，之後開的覆蓋層回到各自的預設顯示方式。"""
        front_engine_logger.info("ControlCenterUI reset_overlay_positions")
        clear_overlay_geometry()

    @owned_action
    def set_low_power(self, enabled: bool) -> None:
        """省電模式：讓支援的覆蓋層把更新頻率調慢。"""
        front_engine_logger.info(f"ControlCenterUI set_low_power | enabled={enabled}")
        self._low_power = bool(enabled)
        user_setting_dict['low_power'] = self._low_power

        def apply(widget) -> None:
            setter = getattr(widget, "set_low_power", None)
            if setter is not None:
                setter(self._low_power)

        self._for_each_overlay(apply)
        self.performance_changed.emit(self.current_quality_tier(), self._low_power)
        self._show_switch(self.low_power_check, self._low_power)

    def _join_the_others(self, widget) -> None:
        """An overlay just opened takes on what "mute all" and "hide from capture" set."""
        try:
            if self._muted and hasattr(widget, "set_muted"):
                widget.set_muted(True)
            if getattr(widget, "isVisible", bool)():
                capture_affinity.follow(widget)
        except RuntimeError:          # gone already
            return

    @owned_action
    def set_hide_from_capture(self, hidden: bool) -> CaptureReport:
        """
        分享畫面時把覆蓋層藏起來（自己看得到、對方看不到）。標了
        keep_in_capture 的覆蓋層不會被藏——遮蔽層本來就是要被看到的。
        Hide the overlays from screen capture: still visible here, blank for the
        people you are sharing with. Overlays marked keep_in_capture are left
        alone, since a mask is meant to be seen.
        This is the user's own choice; meeting detection asks separately through
        set_auto_hide_from_capture, and either one keeps the overlays excluded.
        """
        self._capture_manual = bool(hidden)
        report = self._apply_capture_policy()
        self._show_switch(self.capture_check, self._capture_manual)
        return report

    @owned_action
    def set_auto_hide_from_capture(self, hidden: bool) -> CaptureReport:
        """Meeting detection's request; ending it leaves a manual choice to hide in place."""
        self._capture_auto = bool(hidden)
        return self._apply_capture_policy()

    def _apply_capture_policy(self) -> CaptureReport:
        """Give every overlay the combined capture policy and count how the shown ones took it."""
        hidden = self._capture_manual or self._capture_auto
        self._hidden_from_capture = hidden
        capture_affinity.set_hidden(hidden)
        counts = {True: 0, False: 0}

        def apply(widget) -> None:
            if getattr(widget, "keep_in_capture", False):
                capture_affinity.apply_to_widget(widget, False)
                return
            if getattr(widget, "needs_capture_exclusion", False):
                return          # it reads the screen: included, it would photograph itself
            visible = getattr(widget, "isVisible", None)
            shown = visible() if callable(visible) else True    # a deleted widget raises: pruned
            took = bool(capture_affinity.apply_to_widget(widget, hidden))
            if shown:
                counts[took] += 1

        self._for_each_overlay(apply)
        report = CaptureReport(hidden, capture_affinity.available(), counts[True], counts[False])
        front_engine_logger.info(
            f"ControlCenterUI capture policy | manual={self._capture_manual}, auto={self._capture_auto}, "
            f"succeeded={report.succeeded}, failed={report.failed}, supported={report.supported}")
        return report

    @owned_action
    def toggle_hide_from_capture(self) -> None:
        """切換分享時是否隱藏覆蓋層。"""
        self._hide_from_capture_switched(not self._capture_manual)

    @owned_action
    def _hide_from_capture_switched(self, hidden: bool) -> None:
        report = self.set_hide_from_capture(hidden)
        if report is not None and report.hidden and report.outcome in ("partial", "failed"):
            self._capture_toast = show_toast(capture_report_message(report, sharing=False))

    @property
    def hidden_from_capture(self) -> bool:
        return self._hidden_from_capture

    @property
    def hidden_from_capture_by_user(self) -> bool:
        return self._capture_manual

    @owned_action
    def toggle_low_power(self) -> None:
        """切換省電模式 / Toggle low-power mode."""
        self.set_low_power(not getattr(self, "_low_power", False))

    def current_quality_tier(self) -> str:
        """目前選到的畫質檔位。"""
        return normalize_tier(self.quality_combobox.currentData())

    @owned_action
    def set_quality_tier(self, tier: str) -> None:
        """把畫質檔位套用到所有支援的覆蓋層，並記住這個選擇。"""
        tier = normalize_tier(tier)
        front_engine_logger.info(f"ControlCenterUI set_quality_tier | tier={tier}")
        index = self.quality_combobox.findData(tier)
        if index >= 0 and index != self.quality_combobox.currentIndex():
            self.quality_combobox.setCurrentIndex(index)
            return  # currentIndexChanged 會再走一次 _apply_quality_tier
        # user_setting_dict 裡本來就有 "quality_tier" 這個鍵，每次存檔都會寫出去，
        # 但從來沒有人寫進它、也沒有人讀它——選了「省電」重開就變回「高」。
        # user_setting_dict already carried a "quality_tier" key, written out on
        # every save, that nothing ever wrote to and nothing ever read: choosing
        # Saver and restarting put it straight back on High.
        user_setting_dict["quality_tier"] = tier

        def apply(widget) -> None:
            setter = getattr(widget, "set_quality_tier", None)
            if setter is not None:
                setter(tier)

        self._for_each_overlay(apply)
        self.performance_changed.emit(tier, bool(getattr(self, '_low_power', False)))

    def _apply_quality_tier(self) -> None:
        self.set_quality_tier(self.current_quality_tier())

    def _sample_overlay_opacity(self) -> float:
        """取一個現有覆蓋層的不透明度作為起始值 / Seed from an existing overlay's opacity."""
        for widget_list in self._all_overlay_widget_lists():
            for widget in widget_list:
                value = getattr(widget, "opacity", None)
                if isinstance(value, (int, float)) and 0.0 < value <= 1.0:
                    return float(value)
        return 0.2

    @owned_action
    def step_opacity_all(self, delta: float) -> None:
        """
        以 delta 調整所有覆蓋層的不透明度（夾在 0.1~1.0），套用到支援
        set_ui_variable 的覆蓋層並重繪。
        Step every overlay's opacity by `delta` (clamped to 0.1..1.0) and apply
        it to overlays exposing set_ui_variable, repainting each.
        """
        if self._global_opacity is None:
            self._global_opacity = self._sample_overlay_opacity()
        self._global_opacity = round(min(1.0, max(0.1, self._global_opacity + delta)), 2)
        value = self._global_opacity
        front_engine_logger.info(f"ControlCenterUI step_opacity_all | value={value}")

        def apply(widget) -> None:
            setter = getattr(widget, "set_ui_variable", None)
            if setter is None:
                return
            setter(value)
            updater = getattr(widget, "update", None)
            if callable(updater):
                updater()

        self._for_each_overlay(apply)

    @owned_action
    def redirect(self) -> None:
        if not redirect_manager_instance.std_out_queue.empty():
            output_message = redirect_manager_instance.std_out_queue.get_nowait()
            output_message = str(output_message).strip()
            if output_message:
                self.log_panel.append(output_message)
        self.log_panel.setTextColor(error_color)
        if not redirect_manager_instance.std_err_queue.empty():
            error_message = redirect_manager_instance.std_err_queue.get_nowait()
            error_message = str(error_message).strip()
            if error_message:
                self.log_panel.append(error_message)
        self.log_panel.setTextColor(output_color)
