from frontengine.ui.runtime_lifetime import owned_action
from frontengine.ui.runtime_lifetime import OwnedWidgetList, owned_callback
from contextlib import contextmanager
from typing import Optional
from pathlib import Path
import sys

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import (
    QLabel, QPushButton, QMessageBox, QComboBox, QCheckBox, QFileDialog, QWidget,
)

from frontengine.show.pet.desktop_pet import (
    DesktopPetWidget, BEHAVIOUR_ACTIONS, BEHAVIOUR_FLOOR, BEHAVIOUR_WANDER, BEHAVIOUR_CHASE, PetTagGame,
)
from frontengine.show.pet.asset_library import PetAssetLibrary
from frontengine.ui.dialog.choose_file_dialog import choose_pet, choose_wav_sound
from frontengine.ui.style.app_style import mark_ink
from frontengine.ui.page.utils import (
    add_translated_item,
    apply_checkbox_state,
    apply_combobox_data_state,
    apply_combobox_text_state,
    build_recent_combobox,
    apply_target_monitor_state,
    target_monitor_state,
    build_target_monitor_combobox,
    enable_file_drop,
    reload_recent_combobox,
    resolve_preferred_monitor,
)
from frontengine.user_setting.desktop_pets import PETS_KEY, RETURN_KEY, checked_returning, desktop_record
from frontengine.user_setting.user_setting_file import add_recent_file, import_waits_for_restart, user_setting_dict
from frontengine.utils.audio_meter.microphone_meter import microphone_level
from frontengine.utils.audio_meter.screen_audio import audio_level_provider_for_screen
from frontengine.utils.pet_chat.pet_chat_service import PetChatService
from frontengine.utils.focus_timer.focus_timer import (
    PHASE_BREAK, PHASE_FOCUS, PHASE_LONG_BREAK, FocusTimer,
)
from frontengine.ui.page.flow_layout import FlowLayout
from frontengine.ui.page.layout_kit import SettingPage
from frontengine.utils.input_watch.input_watch_service import InputWatchService
from frontengine.utils.input_watch.typing_watch import TypingWatch
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.language_wrapper import language_wrapper
from frontengine.utils.multi_language.retranslate import retranslator, tr
from frontengine.ui.page.pet.pet_profile_controls import PetProfileControls
from frontengine.ui.page.pet.pet_quick import PetQuickStart

# Pets are layered characters; the only file a pet is started from is a Puppet model.
_PET_EXTENSIONS = (".puppet",)


PORTRAIT_DELAY_MS = 1500     # let a Puppet settle into its idle pose before the home keeps a still of it


class PetSettingUI(SettingPage):
    workshop_requested = Signal()
    focus_phase = Signal(str)           # "focus", "break", "long_break" or "stopped"
    def __init__(self, *, lifetime):
        front_engine_logger.info("[PetSettingUI] Init")
        super().__init__("tab_pet_text", "page_subtitle_pet",
                         "Pet", "A companion that lives on your desktop.", lifetime=lifetime)
        mark_ink(self)                         # the pet side of the app wears the INKSIDE ink look

        # Init variable
        self.pet_list: list = OwnedWidgetList(self.lifetime)
        # 打字時安分：按鍵由既有的全域監聽服務推過來，這裡只記時間並在停手後放行
        # Settling while typing: keys come from the existing global watch
        # service; this only times them and lets the pet go once typing stops.
        self._typing_watch = TypingWatch()
        self._input_watch: Optional[InputWatchService] = None
        self._settle_timer = QTimer(self)
        self._settle_timer.setSingleShot(True)
        self._settle_timer.timeout.connect(lambda: self._apply_settled(False))
        self.ready_to_play = False
        # A Puppet model to start instead of a layered pet (the preset key keeps its old name).
        self.pet_image_path: Optional[str] = None
        self.pet_sound_path: Optional[str] = None
        self.puppet_script_path: Optional[str] = None
        # 鬼抓人：由本頁統一驅動，寵物只負責套用被指派的角色
        # Tag game: driven from this page, pets only apply the role they are given.
        self.tag_game = PetTagGame()
        self.tag_timer = QTimer(self)
        self.tag_timer.timeout.connect(self._tick_tag_game)
        # 專注計時：寵物在每個階段開始時說一句，並在旁邊陪著
        # Focus timer: the pet announces each phase and keeps you company.
        self.focus_timer = FocusTimer()
        from frontengine.show.pet.focus_companions import FocusCompanions
        self.focus_companions = FocusCompanions()
        self.focus_tick_timer = QTimer(self)
        self.focus_tick_timer.timeout.connect(self._tick_focus_timer)
        # AI 對話服務（懶建立，沒有金鑰就自動不可用）
        # Lazily built chat service; reports itself unavailable without a key.
        self._chat_service = None

        # Choose file
        self.choose_puppet_button = tr(QPushButton(), "pet_choose_puppet", "Choose Puppet model...")
        self.choose_puppet_button.clicked.connect(self.choose_puppet)
        self.workshop_button = tr(QPushButton(), "workshop_manage")
        self.workshop_button.clicked.connect(self.workshop_requested.emit)
        self.choose_sound_button = tr(QPushButton(), "pet_choose_sound", "Choose sound (optional)")
        self.choose_sound_button.clicked.connect(self.choose_sound)
        self.choose_script_button = tr(QPushButton(), 'pet_choose_script', 'Choose puppet script...')
        self.choose_script_button.clicked.connect(self.choose_puppet_script)
        from frontengine.show.pet.inkside.library import builtin_names
        self.builtin_character = QComboBox()
        tr(self.builtin_character, 'pet_builtin_character_pick', 'Built-in character', 'setAccessibleName')
        for identifier, name in builtin_names():
            self.builtin_character.addItem(name, identifier)
        self.builtin_character_button = tr(QPushButton(), 'pet_builtin_character', 'Use built-in character')
        self.builtin_character_button.clicked.connect(self.use_builtin_character)
        self.builtin_puppet_button = tr(QPushButton(), 'pet_builtin_puppet', 'Use built-in Puppet model')
        self.builtin_puppet_button.clicked.connect(self.use_builtin_puppet)
        self._puppet_export = None
        self._installing: dict = {}      # built-in character id -> its PetBuiltinCharacter job
        self._waiting: list = []         # (character id, profile id, spawn arguments) until it is installed
        self._wardrobe_installs = []     # characters already on the desktop whose wardrobe still installs
        # The built-in character a new pet is dressed as (Use built-in character, a card), or None.
        self._chosen_character: str | None = None
        self._chosen_for: str | None = None          # the identity selected when it was chosen
        self.ready_label = tr(QLabel(), "Not Ready")

        # Size
        self.size_label = tr(QLabel(), "pet_size_label", "Size")
        self.size_combobox = QComboBox()
        self.size_combobox.addItems(["64", "96", "128", "192", "256"])
        self.size_combobox.setCurrentText("128")

        # Speed
        self.speed_label = tr(QLabel(), "pet_speed_label", "Speed")
        self.speed_combobox = QComboBox()
        self.speed_combobox.addItems([str(n) for n in range(1, 11)])
        self.speed_combobox.setCurrentText("3")

        # Behaviour
        self.behaviour_label = tr(QLabel(), "pet_behaviour_label", "Behaviour")
        self.behaviour_combobox = QComboBox()
        # First item is the default: the floor mode cycling through every action at random.
        add_translated_item(self.behaviour_combobox, "pet_behaviour_actions", "Cycle all actions (random)", BEHAVIOUR_ACTIONS)
        add_translated_item(self.behaviour_combobox, "pet_behaviour_floor", "Walk on floor", BEHAVIOUR_FLOOR)
        add_translated_item(self.behaviour_combobox, "pet_behaviour_wander", "Free wander", BEHAVIOUR_WANDER)
        add_translated_item(self.behaviour_combobox, "pet_behaviour_chase", "Chase cursor", BEHAVIOUR_CHASE)

        # Climb walls / ceiling (only meaningful in floor mode)
        self.climb_checkbox = tr(QCheckBox(), "pet_climb_label", "Climb walls")
        self.climb_checkbox.setChecked(True)
        self.talk_checkbox = tr(QCheckBox(), "pet_talk_label", "Speech bubbles")
        self.talk_checkbox.setChecked(True)
        self.sit_checkbox = tr(QCheckBox(), "pet_sit_label", "Sit on windows")
        self.sit_checkbox.setChecked(True)
        self.tag_checkbox = tr(QCheckBox(), "pet_tag_label", "Play tag with each other")
        self.tag_checkbox.toggled.connect(self._on_tag_toggled)
        # 打字時安分：寵物在螢幕上跑過你正在看的那一行，是最常被抱怨的一點。
        # Settle while typing: a pet walking over the line you are reading is
        # the single thing people complain about most.
        self.settle_typing_checkbox = tr(QCheckBox(), "pet_settle_typing",
                                         "Settle while typing")
        self.settle_typing_checkbox.clicked.connect(self._on_settle_typing_toggled)
        self.return_checkbox = tr(QCheckBox(), "pet_return_on_start", "Bring pets back when FrontEngine starts")
        self.return_checkbox.setChecked(bool(user_setting_dict.get(RETURN_KEY, True)))
        self.return_checkbox.toggled.connect(self._set_return)

        self.speech_checkbox = tr(QCheckBox(), "pet_speech_label", "Speak out loud")
        self.chat_checkbox = tr(QCheckBox(), "pet_chat_label", "AI chat (needs API key)")
        self.chat_checkbox.setToolTip(
            language_wrapper.language_word_dict.get(
                "pet_chat_hint",
                "Reads the ANTHROPIC_API_KEY environment variable; the key is never stored."))

        # Focus timer (pomodoro) controls
        self.focus_label = tr(QLabel(), "pet_focus_label", "Focus timer (min)")
        self.focus_minutes_combobox = QComboBox()
        self.focus_minutes_combobox.addItems(["15", "20", "25", "30", "45", "50"])
        self.focus_minutes_combobox.setCurrentText("25")
        self.break_minutes_combobox = QComboBox()
        self.break_minutes_combobox.addItems(["3", "5", "10", "15"])
        self.break_minutes_combobox.setCurrentText("5")
        self.focus_button = tr(QPushButton(), "pet_focus_start", "Start focus")
        self.focus_button.clicked.connect(self.toggle_focus_session)

        # Target monitor + sound volume
        self.target_monitor_label = tr(QLabel(), "target_monitor_label", "Target monitor")
        self.target_monitor_combobox = build_target_monitor_combobox()
        self.volume_label = tr(QLabel(), "pet_volume_label", "Volume")
        self.volume_combobox = QComboBox()
        for label, value in (("0%", 0), ("25%", 25), ("50%", 50), ("75%", 75), ("100%", 100)):
            self.volume_combobox.addItem(label, value)
        self.volume_combobox.setCurrentText("100%")
        self.audio_source_combobox = QComboBox()
        add_translated_item(self.audio_source_combobox, "pet_audio_speakers", "Speakers", "speakers")
        add_translated_item(self.audio_source_combobox, "pet_audio_microphone", "Microphone", "microphone")
        self.audio_react_checkbox = tr(QCheckBox(), "pet_audio_label", "React to audio")
        self.drop_hint_label = tr(QLabel(), "pet_drop_hint",
            "Tip: drop a file onto the pet to feed it, or a link to have it fetched.")
        self.drop_hint_label.setWordWrap(True)

        # Start
        self.start_button = tr(QPushButton(), "pet_start", "Spawn pet")
        self.start_button.clicked.connect(self.start_play_pet)

        # Recent files
        self.recent_files_label = tr(QLabel(), "recent_files_label", "Recent")
        self.recent_files_combobox = build_recent_combobox("pet", keep=_is_puppet)
        self.recent_files_combobox.activated.connect(self._apply_recent_file)

        # Drag and drop
        self._drop_filter = enable_file_drop(self, _PET_EXTENSIONS, self._on_file_dropped)

        # Layout: one click to a pet on top, everything else folded away below.
        self.quick = PetQuickStart(self)
        source = self.add_section("pet_more_sources", "More ways to add a pet", collapsed=True)
        source.add_actions(self.choose_puppet_button, self.choose_sound_button, self.choose_script_button,
                           self.workshop_button)
        source.add_row(self.recent_files_label, self.recent_files_combobox)
        puppet_row = QWidget()
        puppet_layout = FlowLayout(puppet_row, spacing=8, centred=True)
        puppet_layout.addWidget(self.builtin_character)
        puppet_layout.addWidget(self.builtin_character_button)
        puppet_layout.addWidget(self.builtin_puppet_button)
        source.add_row('pet_builtin_character_pick', puppet_row, 'Built-in character')
        self.profile_controls = PetProfileControls(self)

        appearance = self.add_section("section_appearance", "Appearance", collapsed=True)
        appearance.add_row(self.size_label, self.size_combobox)
        appearance.add_row(self.speed_label, self.speed_combobox)

        behaviour = self.add_section("section_behaviour", "Behaviour", collapsed=True)
        behaviour.add_row(self.behaviour_label, self.behaviour_combobox)
        behaviour.add_inline(self.climb_checkbox, self.sit_checkbox)
        behaviour.add_inline(self.settle_typing_checkbox)
        behaviour.add_inline(self.return_checkbox)

        sound = self.add_section("section_options", "Sound and speech", collapsed=True)
        sound.add_row(self.volume_label, self.volume_combobox)
        sound.add_inline(self.talk_checkbox, self.speech_checkbox)
        sound.add_inline(self.audio_react_checkbox, self.audio_source_combobox)

        # 專注計時器是寵物幫你顧的，不是外觀設定，所以自成一區
        # The focus timer is something the pet keeps for you rather than a look,
        # so it gets its own group.
        focus = self.add_section(self.focus_label, collapsed=True)
        focus.add_inline(self.focus_minutes_combobox, self.break_minutes_combobox)
        focus.add_inline(self.focus_button)

        together = self.add_section("section_actions", "Together", collapsed=True)
        together.add_inline(self.tag_checkbox, self.chat_checkbox)

        self.add_body_widget(self.drop_hint_label)
        self.finish_body()
        self.set_footer(primary=self.start_button, status=self.ready_label)

    def _start_typing_watch(self) -> bool:
        """開始監聽按鍵（只在第一次需要時建立）。pynput 不能用時安靜跳過。"""
        if self._input_watch is None:
            self._input_watch = InputWatchService(self)
            # 按鍵在 pynput 自己的執行緒觸發，一定要排回 UI 執行緒才能碰 widget。
            # Keys fire on pynput's own thread; this has to hop to the UI thread
            # before touching any widget.
            self._input_watch.key_pressed.connect(
                self._on_key_pressed, Qt.ConnectionType.QueuedConnection)
        # start() 本身是冪等的：已經在監聽時再呼叫不會多開一個 listener。
        # start() is idempotent: calling it again does not add a second listener.
        return self._input_watch.start(keyboard=True, mouse=False)

    def _stop_typing_watch(self) -> None:
        """停止監聽並讓所有寵物恢復走動。"""
        self._settle_timer.stop()
        self._typing_watch.clear()
        if self._input_watch is not None:
            self._input_watch.stop()
        self._apply_settled(False)

    @owned_action
    def _on_settle_typing_toggled(self) -> None:
        if any(self._pet_typing_enabled(pet) for pet in self._alive_pets()):
            self._start_typing_watch()
            self._apply_settled(self._typing_watch.typing())
        else:
            # 關掉時一定要放行。少了這一步，剛好在打字時關掉這個選項的寵物會
            # 永遠停在原地——看起來就是寵物壞了。
            # Releasing on the way out matters: switched off mid-keystroke
            # without it, the pet stays frozen for good and simply looks broken.
            self._stop_typing_watch()

    @owned_action
    def _on_key_pressed(self, _keys) -> None:
        """有人按了鍵：寵物先停下來，停手一段時間後再放行。"""
        if not any(self._pet_typing_enabled(pet) for pet in self._alive_pets()):
            return
        self._typing_watch.note_key()
        self._apply_settled(True)
        self._settle_timer.start(int(self._typing_watch.settle_seconds * 1000))

    @owned_action
    def _apply_settled(self, settled: bool) -> None:
        """把安分狀態套到目前所有寵物身上。"""
        for pet in self.pet_list[:]:
            try:
                pet_settled = settled and self._pet_typing_enabled(pet)
                if hasattr(pet, 'set_settled'):
                    pet.set_settled(pet_settled)
                else:
                    pet.motion.settled = pet_settled
            except RuntimeError:  # pragma: no cover - 底層物件已消失
                continue
        self._start_tag_game()

    def _pet_typing_enabled(self, pet) -> bool:
        session = getattr(pet, 'profile_session', None)
        presentation = session.companion.preferences.get('presentation') if session else None
        return (presentation['settle_typing'] if presentation is not None
                else self.settle_typing_checkbox.isChecked())

    def customization_defaults(self) -> dict:
        return {'size': max(16, min(512, int(self.size_combobox.currentText()))),
                'speed': max(1, min(20, int(self.speed_combobox.currentText()))),
                'behaviour': self.behaviour_combobox.currentData(),
                'climb': self.climb_checkbox.isChecked(),
                'sit_on_windows': self.sit_checkbox.isChecked(),
                'speech_bubbles': self.talk_checkbox.isChecked(),
                'volume': int(self.volume_combobox.currentData()),
                'settle_typing': self.settle_typing_checkbox.isChecked()}

    @owned_action
    def _spawn_pet(self, clone_source: dict | None = None, *, source_pet=None) -> None:
        """建立、顯示並開始移動一隻寵物（供 Start 與右鍵複製共用）。"""
        created = None
        try:
            identifier = self.profile_controls.selector.currentData()
            if clone_source is not None:
                identifier = created = self.profile_controls.profiles.create(source=clone_source)['id']
            self._spawn_profile_pet(identifier, source_pet=source_pet)
            self.profile_controls.refresh()
        except (OSError, ValueError, RuntimeError) as error:
            self.profile_controls.status.setText(str(error))
            if created is not None:          # an identity for a pet that never came
                self.profile_controls.forget_unused(created)

    @contextmanager
    def _until_tracked(self, pet):
        """Release a pet that fails before it reaches pet_list; nothing else would close it."""
        try:
            yield
        except BaseException:
            self._abandon_spawn(pet)
            raise

    def _abandon_spawn(self, pet) -> None:
        try:
            pet.close()
        except RuntimeError:  # pragma: no cover - the C++ widget is already gone
            return
        session = getattr(pet, 'profile_session', None)
        if session is not None and not session._closed and pet not in self.pet_list:
            # The identity could not be released, so keep the pet where shutdown flushes and retries it.
            self.pet_list.append(pet)

    def _set_return(self, enabled: bool) -> None:
        user_setting_dict[RETURN_KEY] = bool(enabled)

    def remember_desktop_pets(self) -> None:
        """Record which pets are on the desktop now, so the next start brings them back."""
        if not import_waits_for_restart(PETS_KEY):
            user_setting_dict[PETS_KEY] = desktop_record(self.pet_list)

    @owned_action
    def bring_pets_back(self) -> int:
        """Put the pets that were on the desktop at the last close back, as themselves."""
        if not user_setting_dict.get(RETURN_KEY, True):
            return 0
        returned = 0
        for entry in checked_returning(user_setting_dict.get(PETS_KEY)):
            try:
                self._spawn_profile_pet(entry['id'], path=entry.get('path'), script=entry.get('script'),
                                        report=False, returning=True)
            except (OSError, ValueError, RuntimeError, KeyError) as error:
                # Gone from the profiles, living in the home, or its character no longer loads: it stays away.
                front_engine_logger.info(f"[PetSettingUI] pet {entry['id']} stays away: {error!r}")
                continue
            returned += 1
        if returned:
            self.quick.refresh()
        return returned

    def _desktop_pet_inputs(self, source_pet) -> tuple[dict, str | None, bool]:
        """Presentation, sound and audio reaction: copied from the source pet of a clone, else the page."""
        if source_pet is None:
            return self.customization_defaults(), self.pet_sound_path, self.audio_react_checkbox.isChecked()
        sound = source_pet._sound.source().toLocalFile() if source_pet._sound is not None else None
        return source_pet._presentation_defaults, sound, source_pet._audio_react

    def _connect_desktop_pet(self, pet) -> None:
        pet.clone_requested.connect(lambda: self._spawn_pet(pet.profile_session.state(), source_pet=pet))
        pet.customize_requested.connect(lambda: self.profile_controls.customize(pet.profile_session.identifier))
        pet.profile_session.changed.connect(self._on_settle_typing_toggled)
        pet.set_peers_provider(lambda me=pet: self._peer_centers(me))
        pet.profile_session.changed.connect(self._start_tag_game)
        pet.wardrobe_requested.connect(lambda: self.profile_controls.wardrobe(pet.profile_session.identifier))

    def _give_voice(self, pet, source_pet) -> None:
        """Speech and chat: a clone keeps its source's, a new pet follows the page."""
        speak = source_pet._speak if source_pet is not None else self.speech_checkbox.isChecked()
        if speak:
            pet.set_speech_enabled(True)
        if source_pet is not None:
            pet.set_chat_service(source_pet._chat_service)
        elif self.chat_checkbox.isChecked():
            pet.set_chat_service(self.chat_service())

    @owned_action
    def _spawn_profile_pet(self, identifier: str | None, *, source_pet=None, path: str | None = None,
                           script: str | None = None, report: bool = True, returning: bool = False) -> None:
        """Spawn a Puppet pet from its model, or a layered pet wearing its character."""
        if path is None:
            path = getattr(source_pet, 'path', None) if source_pet is not None else self.pet_image_path
        if _is_puppet(path):
            self._spawn_puppet(identifier, source_pet=source_pet, path=path if returning else None,
                               script=script, report=report)
            return
        wear = self._wanted_character(identifier, returning=returning, source_pet=source_pet)
        if wear is not None and not self._builtin_installed(wear):
            self._install_then_spawn(wear, identifier, source_pet=source_pet)
            return
        self._spawn_layered(identifier, source_pet, wear)

    def _pet_library(self) -> PetAssetLibrary:
        return PetAssetLibrary(self.lifetime.storage.directory / 'pet-assets')

    def _resolves(self, reference) -> bool:
        try:
            catalog, _errors = self._pet_library().scan()
            catalog.resolve(reference, 'character')
        except (OSError, ValueError, KeyError, TypeError):
            return False
        return True

    def _builtin_installed(self, character: str) -> bool:
        from frontengine.show.pet.inkside.library import VERSION
        return self._resolves({'id': character, 'version': VERSION})

    def _wanted_character(self, identifier: str | None, *, returning: bool, source_pet) -> str | None:
        """The built-in a layered pet is dressed as before it appears, or None to keep its own character.

        A clone keeps its source's look; a new pet takes the chosen built-in; a pet whose own character
        is installed keeps it; anything else wears its stable built-in, the one the home draws it as.
        """
        if source_pet is not None:
            return None
        # A built-in chosen while another identity was selected is not a choice for this one.
        meant = self._chosen_for == identifier
        if not returning and self._chosen_character is not None and (meant or identifier is None):
            return self._chosen_character
        if identifier is not None:
            record = self.profile_controls.profiles.get(identifier)     # an unknown identity fails here
            own = (record.get('appearance') or {}).get('character')
            if own is not None and self._resolves(own):
                return None
            if not returning and self._chosen_character is not None:
                return self._chosen_character
            from frontengine.show.pet_game.resident_art import fallback_character
            return fallback_character(identifier)
        return self.builtin_character.currentData()

    def _spawn_layered(self, identifier: str | None, source_pet, wear: str | None) -> None:
        presentation, sound, audio_react = self._desktop_pet_inputs(source_pet)
        pet = DesktopPetWidget(
            size=presentation['size'], speed=presentation['speed'],
            behaviour=presentation['behaviour'], climb=presentation['climb'],
            talk=presentation['speech_bubbles'], sound_path=sound,
            sit_on_windows=presentation['sit_on_windows'], volume=presentation['volume'] / 100.0,
            audio_react=audio_react,
            asset_library=getattr(source_pet, 'asset_library', None) or self._pet_library(),
            profile_id=identifier, profiles=self.profile_controls.profiles,
            profile_name=self.profile_controls.name.text(),
        )
        with self._until_tracked(pet):
            if wear is not None:
                self._dress_as_builtin(pet, wear)
            if pet.profile_session.appearance_renderer is None:
                raise ValueError(pet.appearance_error or 'This pet has no layered character to wear')
            self._connect_desktop_pet(pet)
            self._give_voice(pet, source_pet)
            geometry = self._target_geometry()
            if audio_react:
                pet.set_audio_level_provider(self._audio_provider(geometry))
            pet.set_pet_window_flag()
        self.pet_list.append(pet)
        self._on_settle_typing_toggled()
        pet.show()
        self._start_tag_game()
        if geometry is not None:
            pet.setScreen(geometry[1])
            bounds = geometry[0]
            pet.start_moving((bounds.left(), bounds.top(), bounds.right(), bounds.bottom()))

    @owned_action
    def _spawn_puppet(self, identifier: str | None = None, *, source_pet=None, path: str | None = None,
                      script: str | None = None, report: bool = True) -> None:
        from frontengine.show.pet.puppet_pet import PuppetPetWidget
        if path is None:
            path = source_pet.path if source_pet is not None else self.pet_image_path
            script = source_pet.script_path if source_pet is not None else self.puppet_script_path
        try:
            width = max(64, int(self.size_combobox.currentText()))
            pet = PuppetPetWidget(path,
                                  source_pet._initial_size if source_pet is not None else (width, int(width * 1.5)),
                                  script_path=script,
                                  parameters=source_pet.canvas.parameter_values() if source_pet is not None else None,
                                  profile_id=identifier,
                                  profiles=self.profile_controls.profiles,
                                  profile_name=self.profile_controls.name.text())
        except (ValueError, OSError, RuntimeError) as error:
            if not report:
                raise
            self.lifetime.after_dialog(QMessageBox.warning(self, 'Rigora puppet', str(error)))
            return
        with self._until_tracked(pet):
            if source_pet is not None:
                for expression in source_pet.canvas.active_expressions():
                    pet.canvas.add_expression(expression)
            pet.clone_requested.connect(lambda: self._spawn_pet(pet.profile_session.state(), source_pet=pet))
            pet.customize_requested.connect(lambda: self.profile_controls.customize(pet.profile_session.identifier))
            pet.profile_session.changed.connect(self._on_settle_typing_toggled)
            geometry = self._target_geometry()
            if geometry is not None:
                pet.setScreen(geometry[1])
                bounds = geometry[0]
                pet.move(bounds.left(), bounds.bottom() - pet.height())
        self.pet_list.append(pet)
        pet.show()
        self._on_settle_typing_toggled()
        QTimer.singleShot(PORTRAIT_DELAY_MS, pet, lambda: self._remember_portrait(pet))

    @owned_callback
    def _remember_portrait(self, pet) -> None:
        """A still of the Puppet, from its own canvas, so the pet home can show it as itself."""
        try:
            image = pet.photo_image()
        except (ValueError, RuntimeError) as error:       # no GL canvas: the home uses a stand-in
            front_engine_logger.info(f"[PetSettingUI] no portrait for the pet home: {error}")
            return
        self.profile_controls.profiles.remember_portrait(pet.profile_session.identifier, image)

    @owned_action
    def use_builtin_puppet(self) -> None:
        """Generate the chosen INKSIDE character as a Puppet model with its reaction script."""
        from frontengine.ui.dialog.pet_asset_install import PuppetExport
        if self._puppet_export is not None:
            return
        self.builtin_puppet_button.setEnabled(False)
        job = PuppetExport(self.builtin_character.currentData(),
                           self.lifetime.storage.directory / 'pet-assets' / 'puppets')
        self._puppet_export = job
        job.signals.finished.connect(self._builtin_puppet_ready, Qt.ConnectionType.QueuedConnection)
        self.lifetime.submit(job)

    @owned_callback
    def _builtin_puppet_ready(self, model: str, script: str, error: str) -> None:
        self._puppet_export = None
        self.builtin_puppet_button.setEnabled(True)
        if error:
            self.profile_controls.status.setText(error)
            return
        self.pet_image_path = model
        self.puppet_script_path = script
        self.ready_to_play = True
        self.ready_label.setText(language_wrapper.language_word_dict.get("Ready"))

    @owned_action
    def quick_builtin(self, identifier: str) -> None:
        """A character card: put a pet dressed as it on the desktop, installing it first if needed."""
        index = self.builtin_character.findData(identifier)
        if index < 0 or self._installing:
            return
        self.builtin_character.setCurrentIndex(index)
        self._choose_character(identifier)
        self._spawn_pet()
        self.quick.refresh()

    @owned_action
    def use_builtin_character(self) -> None:
        """Choose the INKSIDE character new pets wear and install it now, so Start shows it at once."""
        identifier = self.builtin_character.currentData()
        self._choose_character(identifier)
        if not self._builtin_installed(identifier):
            self._install(identifier)

    def _choose_character(self, identifier: str) -> None:
        self._chosen_character = identifier
        self._chosen_for = self.profile_controls.selector.currentData()
        self.pet_image_path = None
        self.puppet_script_path = None
        self.ready_to_play = True
        self.ready_label.setText(language_wrapper.language_word_dict.get("Ready"))

    def _install(self, character: str) -> None:
        from frontengine.ui.dialog.pet_asset_install import PetBuiltinCharacter
        if character in self._installing:
            return
        self.builtin_character_button.setEnabled(False)
        job = PetBuiltinCharacter(self._pet_library(), character)
        self._installing[character] = job
        job.signals.finished.connect(self._character_installed, Qt.ConnectionType.QueuedConnection)
        job.signals.wardrobe.connect(self._wardrobe_installed, Qt.ConnectionType.QueuedConnection)
        self.lifetime.submit(job)

    def _install_then_spawn(self, character: str, identifier: str | None, **spawn) -> None:
        self._waiting.append((character, identifier, spawn))
        self._install(character)

    @owned_callback
    def _wardrobe_installed(self, _error: str) -> None:
        self._wardrobe_installs = [job for job in self._wardrobe_installs if not job.done]

    @owned_callback
    def _character_installed(self, character: str, error: str) -> None:
        job = self._installing.pop(character, None)
        if job is not None and not error:
            self._wardrobe_installs.append(job)
        self.builtin_character_button.setEnabled(not self._installing)
        waiting = [entry for entry in self._waiting if entry[0] == character]
        self._waiting = [entry for entry in self._waiting if entry[0] != character]
        if error:
            self.profile_controls.status.setText(error)
            return
        for _character, identifier, spawn in waiting:
            try:
                self._spawn_layered(identifier, spawn.get('source_pet'), character)
            except (OSError, ValueError, RuntimeError) as failure:
                self.profile_controls.status.setText(str(failure))
        if waiting:
            self.profile_controls.refresh()
            self.quick.refresh()

    def _dress_as_builtin(self, pet, identifier: str) -> None:
        """Give the pet's identity the built-in character, unless it already wears it."""
        from frontengine.show.pet.inkside.library import VERSION
        from frontengine.show.pet.wardrobe import WardrobeDraft
        reference = {'id': identifier, 'version': VERSION}
        if (pet.profile_session.state().get('appearance') or {}).get('character') == reference:
            return
        catalog, _errors = pet.asset_library.scan()
        draft = WardrobeDraft(self.profile_controls.profiles, pet.profile_session.identifier, catalog)
        draft.choose_character(reference)
        draft.apply(present=False)   # no outfit show: a summoned pet sets off at once

    @owned_action
    def choose_puppet_script(self) -> None:
        path, _ = self.lifetime.after_dialog(QFileDialog.getOpenFileName(self, 'Rigora pet script', '', 'Pet script (*.petscript.json)'))
        if path:
            self.puppet_script_path = path

    def chat_service(self) -> PetChatService:
        """共用的 AI 對話服務（懶建立；沒有金鑰時它自己會回報不可用）。"""
        if self._chat_service is None:
            self._chat_service = PetChatService(lifetime=self.lifetime)
        return self._chat_service

    # --- focus timer -----------------------------------------------------
    FOCUS_TICK_MS = 1000

    @owned_action
    def toggle_focus_session(self) -> None:
        """開始或停止一次專注（沒有寵物時仍可計時，只是沒人陪你）。"""
        if self.focus_timer.running:
            self.stop_focus_session()
        else:
            self.start_focus_session()

    @owned_action
    def start_focus_session(self) -> None:
        """依目前設定開始專注，並讓寵物宣布 / Start focusing; the pet announces it."""
        self.focus_timer.focus_minutes = int(self.focus_minutes_combobox.currentText())
        self.focus_timer.break_minutes = int(self.break_minutes_combobox.currentText())
        self.focus_timer.start()
        self.focus_companions.begin(self._alive_pets())
        self.focus_phase.emit("focus")
        front_engine_logger.info(
            f"[PetSettingUI] focus started | focus={self.focus_timer.focus_minutes}, "
            f"break={self.focus_timer.break_minutes}"
        )
        self.focus_tick_timer.start(self.FOCUS_TICK_MS)
        self._announce_focus("focus_start")
        retranslator.set_text(
            self.focus_button, "pet_focus_stop", "Stop focus")

    def stop_focus_session(self) -> None:
        """停止專注 / Stop the focus session."""
        front_engine_logger.info("[PetSettingUI] focus stopped")
        self.focus_timer.stop()
        self.focus_companions.stop()
        self.focus_phase.emit("stopped")
        self.focus_tick_timer.stop()
        retranslator.set_text(
            self.focus_button, "pet_focus_start", "Start focus")

    @owned_action
    def _tick_focus_timer(self) -> None:
        """每秒推進一次；換階段時讓寵物說話。"""
        phase = self.focus_timer.tick()
        if phase is None:
            return
        self.focus_companions.transition(phase, self.focus_timer.completed_focus)
        self.focus_phase.emit(phase)
        if phase == PHASE_FOCUS:
            self._announce_focus("focus_back")
        elif phase == PHASE_BREAK:
            self._announce_focus("focus_break")
        elif phase == PHASE_LONG_BREAK:
            self._announce_focus("focus_done")

    @owned_action
    def _announce_focus(self, pool_name: str) -> None:
        """讓所有寵物說出該階段的台詞（沒有寵物就安靜略過）。"""
        for pet in self._alive_pets():
            pool = pet._messages.get(pool_name) or []
            if pool:
                pet.say(pool[0])

    def _target_geometry(self):
        """回傳 (available_geometry, screen) 依所選目標螢幕，否則主螢幕。"""
        screens = QGuiApplication.screens()
        index = resolve_preferred_monitor(self.target_monitor_combobox)
        if index is not None and 0 <= index < len(screens):
            screen = screens[index]
        else:
            screen = QGuiApplication.primaryScreen()
        if screen is None:
            return None
        return (screen.availableGeometry(), screen)

    def _alive_pets(self) -> list:
        """回傳仍存活的寵物，並把已被銷毀者從清單移除。"""
        alive = []
        for pet in self.pet_list[:]:
            try:
                pet.center()
            except RuntimeError:
                self.pet_list.remove(pet)  # underlying C++ object already deleted
                continue
            alive.append(pet)
        return alive

    def _peer_centers(self, me) -> list:
        """回傳其他仍存活寵物的中心座標（略過已被銷毀者）。"""
        if not getattr(me, 'can_socialize', False):
            return []
        return [pet.center() for pet in self._alive_pets()
                if pet is not me and getattr(pet, 'can_socialize', False)]

    TAG_INTERVAL_MS = 100

    @owned_action
    def _on_tag_toggled(self, checked: bool) -> None:
        """切換鬼抓人：關掉時停錶並把所有寵物放回平常的行為。"""
        front_engine_logger.info(f"[PetSettingUI] tag game | enabled={checked}")
        if checked:
            self._start_tag_game()
            return
        self.tag_timer.stop()
        self.tag_game.reset()
        for pet in self._alive_pets():
            if hasattr(pet, 'apply_tag_role'):
                pet.apply_tag_role(None)

    @owned_action
    def _start_tag_game(self) -> None:
        """有兩隻以上寵物且已勾選時才需要開錶 / Only run the game with 2+ pets."""
        eligible = [pet for pet in self._alive_pets() if getattr(pet, 'can_socialize', False)]
        if self.tag_checkbox.isChecked() and len(eligible) >= 2:
            if not self.tag_timer.isActive():
                self.tag_timer.start(self.TAG_INTERVAL_MS)
        else:
            self._on_tag_toggled(False)

    @owned_action
    def _tick_tag_game(self) -> None:
        """每一拍把座標餵給遊戲，再把角色發回各隻寵物。"""
        alive = self._alive_pets()
        pets = [pet for pet in alive if getattr(pet, 'can_socialize', False)]
        for pet in alive:
            if pet not in pets and hasattr(pet, 'apply_tag_role'):
                pet.apply_tag_role(None)
        if len(pets) < 2:
            self.tag_timer.stop()
            self.tag_game.reset()
            for pet in pets:
                pet.apply_tag_role(None)
            return
        # 用每隻寵物的物件識別碼當鍵，避免有寵物關閉後索引位移導致「鬼」換人
        # Key by object identity so closing a pet cannot shift who is "it".
        by_key = {id(pet): pet for pet in pets}
        roles = self.tag_game.update({key: pet.center() for key, pet in by_key.items()})
        tagged = self.tag_game.just_tagged
        for key, pet in by_key.items():
            pet.apply_tag_role(roles.get(key))
            if key == tagged:
                pet.on_tagged()

    @owned_action
    def start_play_pet(self) -> None:
        """Spawn the selected pet: a Puppet when one is chosen, else a layered pet wearing its character."""
        front_engine_logger.info("[PetSettingUI] start_play_pet")
        self._spawn_pet()

    @owned_action
    def choose_puppet(self) -> None:
        """Choose a Puppet model (.puppet) and show it at once."""
        front_engine_logger.info("[PetSettingUI] choose_puppet")
        path = self.lifetime.after_dialog(choose_pet(self))
        if path:
            self._use_puppet(path)
            self.start_play_pet()  # chosen means shown: no second click

    def _use_puppet(self, path: str) -> None:
        self.pet_image_path = path
        self._chosen_character = None
        self.ready_to_play = True
        self.ready_label.setText(language_wrapper.language_word_dict.get("Ready"))
        add_recent_file("pet", path)
        reload_recent_combobox(self.recent_files_combobox, "pet", keep=_is_puppet)

    @owned_action
    def choose_sound(self) -> None:
        """選擇點擊時播放的音效（選填）/ Choose an optional click sound."""
        front_engine_logger.info("[PetSettingUI] choose_sound")
        path = self.lifetime.after_dialog(choose_wav_sound(self))
        if path:
            self.pet_sound_path = path

    def stop_asset_preparation(self) -> None:
        self._waiting = []
        for job in (*self._installing.values(), *self._wardrobe_installs):
            job.cancel.set()
        for dialog in self.profile_controls.open_wardrobes():
            dialog.reject()          # drawing a whole wardrobe would hold up closing

    @owned_action
    def _apply_recent_file(self, _index: int = 0) -> None:
        path = self.recent_files_combobox.currentData()
        self.recent_files_combobox.setCurrentIndex(0)
        if _is_puppet(path):
            self._use_puppet(path)

    @owned_action
    def _on_file_dropped(self, path: str) -> None:
        front_engine_logger.info(f"[PetSettingUI] _on_file_dropped | path={path}")
        if not _is_puppet(path):
            return
        self._use_puppet(path)
        self.start_play_pet()  # a dropped model is shown at once

    def show_file(self, path: str) -> None:
        """Put a file on screen with this page's settings, as dropping it here does."""
        self._on_file_dropped(path)

    def _audio_provider(self, geometry):
        """
        寵物要跟著什麼聲音動：喇叭（跟隨牠所在螢幕的輸出裝置）或麥克風
        （你說話時牠才動）。兩者都只讀電表數值，不擷取音訊內容。
        What the pet reacts to: the speakers on its own screen, or the
        microphone so it only moves while you talk. Both read a meter value and
        capture no audio content.
        """
        if sys.platform.startswith('linux'):
            from frontengine.utils.linux.audio import owned_level_provider
            return owned_level_provider(self.lifetime, microphone=self.audio_source_combobox.currentData() == 'microphone')
        if sys.platform == 'darwin':
            from frontengine.utils.macos.audio import MacAudioLevelProvider
            return MacAudioLevelProvider(microphone=self.audio_source_combobox.currentData() == 'microphone')
        if self.audio_source_combobox.currentData() == "microphone":
            return microphone_level
        # 跟隨寵物所在螢幕的音源（比對不到就用系統預設輸出裝置）
        # Follow the audio of the screen the pet lives on; default endpoint otherwise.
        return audio_level_provider_for_screen(geometry[1] if geometry is not None else None)

    def get_state(self) -> dict:
        return {
            "pet_image_path": self.pet_image_path,
            'puppet_script': self.puppet_script_path,
            "size": self.size_combobox.currentText(),
            "speed": self.speed_combobox.currentText(),
            "behaviour": self.behaviour_combobox.currentData(),
            "climb": self.climb_checkbox.isChecked(),
            "talk": self.talk_checkbox.isChecked(),
            "sound": self.pet_sound_path,
            "sit": self.sit_checkbox.isChecked(),
            "target_monitor": target_monitor_state(self.target_monitor_combobox),
            "volume": self.volume_combobox.currentText(),
            "audio_react": self.audio_react_checkbox.isChecked(),
            "audio_source": self.audio_source_combobox.currentData(),
            "tag": self.tag_checkbox.isChecked(),
            "speech": self.speech_checkbox.isChecked(),
            "chat": self.chat_checkbox.isChecked(),
            "settle_typing": self.settle_typing_checkbox.isChecked(),
            "focus_minutes": self.focus_minutes_combobox.currentText(),
            "break_minutes": self.break_minutes_combobox.currentText(),
        }

    def set_state(self, state: dict) -> None:
        """把預設集的內容還原到這一頁的控制項上。"""
        apply_target_monitor_state(self.target_monitor_combobox, state.get("target_monitor"))
        self._restore_media(state)
        apply_combobox_data_state(self.behaviour_combobox, self._behaviour_from(state))
        apply_combobox_data_state(self.audio_source_combobox, state.get("audio_source"))
        apply_combobox_text_state(state, (
            (self.size_combobox, "size"),
            (self.speed_combobox, "speed"),
            (self.volume_combobox, "volume"),
            (self.focus_minutes_combobox, "focus_minutes"),
            (self.break_minutes_combobox, "break_minutes"),
        ))
        apply_checkbox_state(state, (
            (self.climb_checkbox, "climb"),
            (self.talk_checkbox, "talk"),
            (self.sit_checkbox, "sit"),
            (self.audio_react_checkbox, "audio_react"),
            (self.tag_checkbox, "tag"),
            (self.speech_checkbox, "speech"),
            (self.chat_checkbox, "chat"),
            (self.settle_typing_checkbox, "settle_typing"),
        ))
        if "settle_typing" in state:
            self._on_settle_typing_toggled()

    def _restore_media(self, state: dict) -> None:
        """還原 Puppet 模型與音效的路徑；舊預設集裡的圖片或動作包不再使用。
        Restore the Puppet model and sound; pictures and sprite packs in older presets are ignored."""
        if _is_puppet(state.get("pet_image_path")):
            self.pet_image_path = str(state["pet_image_path"])
            self._chosen_character = None
            self.ready_to_play = True
            self.ready_label.setText(language_wrapper.language_word_dict.get("Ready"))
        if state.get("sound"):
            self.pet_sound_path = str(state["sound"])
        script = state.get('puppet_script')
        self.puppet_script_path = script if isinstance(script, str) and script else None

    @staticmethod
    def _behaviour_from(state: dict):
        """
        取出行為模式。舊的預設集只存了 gravity 布林值，這裡把它翻譯成對應的
        行為，免得舊檔案還原後寵物不會動。
        The behaviour to use. Older presets only stored a `gravity` flag, so it
        is translated here rather than leaving an old file with no behaviour.
        """
        behaviour = state.get("behaviour")
        if behaviour is None and "gravity" in state:
            behaviour = BEHAVIOUR_FLOOR if state.get("gravity") else BEHAVIOUR_WANDER
        return behaviour


def _is_puppet(path) -> bool:
    """Whether ``path`` names a Puppet model, the only file a pet is started from."""
    return isinstance(path, str) and bool(path) and Path(path).suffix.lower() == '.puppet'
