from frontengine.ui.runtime_lifetime import owned_action
from frontengine.ui.runtime_lifetime import OwnedWidgetList
from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QSlider, QPushButton, QMessageBox

from frontengine.show.sound_player.sound_effect import SoundEffectWidget
from frontengine.show.sound_player.sound_player import SoundPlayer
from frontengine.ui.dialog.choose_file_dialog import choose_player_sound, choose_wav_sound
from frontengine.ui.page.layout_kit import SettingPage
from frontengine.ui.page.utils import coerce_int, preset_media_path
from frontengine.user_setting.user_setting_file import add_recent_file
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.language_wrapper import language_wrapper
from frontengine.utils.multi_language.retranslate import retranslator, tr, translate


# 四處共用的語系鍵
# The language key shared by four call sites.
_NOT_READY = "Not Ready"


class SoundPlayerSettingUI(SettingPage):
    def __init__(self, *, lifetime):
        front_engine_logger.info("[SoundPlayerSettingUI] Init")
        super().__init__("tab_sound_text", "page_subtitle_sound",
                         "Sound", "Play a sound or a piece of music.", lifetime=lifetime)

        # Init variable
        self.sound_widget_list = OwnedWidgetList(self.lifetime)
        # 這一頁有兩個各自獨立的選擇器。共用一個 ready_to_play 的話，在音樂選擇
        # 對話框按下取消會把「WAV 已就緒」一起清掉，明明選好的音效反而變成
        # 「尚未準備」。就緒狀態要跟著各自的路徑走。
        # This page has two independent pickers. Sharing one ready_to_play meant
        # cancelling the music dialog also cleared "the WAV is ready", so a
        # perfectly good sound effect reported itself as not prepared. Readiness
        # belongs to each path.
        self.wav_ready_to_play = False
        self.wav_sound_path: Optional[str] = None
        self.player_sound_path: Optional[str] = None

        # Volume setting
        self.volume_label = tr(QLabel(), "Volume")
        self.volume_slider = QSlider(Qt.Orientation.Horizontal)
        self.volume_slider.setRange(1, 100)
        self.volume_slider.setValue(100)
        self.volume_slider_value_label = QLabel(str(self.volume_slider.value()))
        self.volume_slider.valueChanged.connect(self.volume_trick)

        # Choose WAV file
        self.choose_wav_file_button = tr(QPushButton(), "sound_player_setting_choose_wav_file")
        self.choose_wav_file_button.clicked.connect(self.choose_and_copy_wav_file_to_cwd_sound_dir_then_play)
        self.wav_ready_label = QLabel(translate(_NOT_READY))
        retranslator.bind(self.wav_ready_label, _NOT_READY)

        # Choose general sound file
        self.choose_player_file_button = tr(
            QPushButton(), "sound_player_setting_choose_sound_file",
)
        self.choose_player_file_button.clicked.connect(self.choose_and_copy_sound_file_to_cwd_sound_dir_then_play)
        self.player_ready_label = QLabel(translate(_NOT_READY))
        retranslator.bind(self.player_ready_label, _NOT_READY)

        # Start buttons
        self.start_wav_button = tr(QPushButton(), "sound_player_setting_play_wav")
        self.start_wav_button.clicked.connect(self.start_play_wav)

        self.start_player_button = tr(QPushButton(), "sound_player_setting_play_sound")
        self.start_player_button.clicked.connect(self.start_play_sound)

        # Layout
        # 音效與音樂是兩件事，各自有檔案與就緒狀態，所以分成兩列而不是混在一起
        # A sound effect and a piece of music are separate errands with separate
        # files and readiness, so they get a row each rather than one pile.
        # The button first, its readiness beside it: the status is not a field label.
        source = self.add_section("section_source", "Source")
        for label in (self.wav_ready_label, self.player_ready_label):
            label.setObjectName("pageStatus")
            label.setMinimumHeight(32)
            label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        source.add_inline(self.choose_wav_file_button, self.wav_ready_label)
        source.add_inline(self.choose_player_file_button, self.player_ready_label)

        options = self.add_section("section_options", "Options")
        options.add_slider_row(
            self.volume_label, self.volume_slider, self.volume_slider_value_label)

        self.finish_body()
        self.set_footer(primary=self.start_player_button, extra=[self.start_wav_button])

    @owned_action
    def start_play_wav(self) -> None:
        front_engine_logger.info("[SoundPlayerSettingUI] start_play_wav")
        if not self.wav_sound_path or not self.wav_ready_to_play:
            message_box = QMessageBox(self)
            message_box.setText(language_wrapper.language_word_dict.get("sound_player_setting_message_box_wav"))
            self.lifetime.after_dialog(message_box.exec())
            return

        sound_widget = SoundEffectWidget(sound_path=self.wav_sound_path)
        sound_widget.set_sound_effect_variable(volume=float(self.volume_slider.value()) / 100)
        self.sound_widget_list.append(sound_widget)
        sound_widget.showFullScreen()

    @owned_action
    def start_play_sound(self) -> None:
        front_engine_logger.info("[SoundPlayerSettingUI] start_play_sound")
        if not self.player_sound_path:
            self.choose_and_copy_sound_file_to_cwd_sound_dir_then_play()  # choosing one plays it
            return

        sound_player = SoundPlayer(sound_path=self.player_sound_path)
        sound_player.set_player_variable(volume=float(self.volume_slider.value()) / 100)
        self.sound_widget_list.append(sound_player)
        sound_player.showFullScreen()

    @owned_action
    def choose_and_copy_wav_file_to_cwd_sound_dir_then_play(self) -> None:
        front_engine_logger.info("[SoundPlayerSettingUI] choose_and_copy_wav_file_to_cwd_sound_dir_then_play")
        retranslator.set_text(self.wav_ready_label, _NOT_READY)
        self.wav_ready_to_play = False
        self.wav_sound_path = self.lifetime.after_dialog(choose_wav_sound(self))
        if self.wav_sound_path:
            retranslator.set_text(self.wav_ready_label, "Ready")
            self.wav_ready_to_play = True

    @owned_action
    def choose_and_copy_sound_file_to_cwd_sound_dir_then_play(self) -> None:
        front_engine_logger.info("[SoundPlayerSettingUI] choose_and_copy_sound_file_to_cwd_sound_dir_then_play")
        retranslator.set_text(self.player_ready_label, _NOT_READY)
        self.player_sound_path = self.lifetime.after_dialog(choose_player_sound(self))
        if self.player_sound_path:
            self.show_file(self.player_sound_path)    # chosen means playing: no second click

    @owned_action
    def show_file(self, path: str) -> None:
        """Play a sound file at once with this page's settings."""
        self.player_sound_path = path
        retranslator.set_text(self.player_ready_label, "Ready")
        add_recent_file("sound", path)
        self.start_play_sound()

    @owned_action
    def volume_trick(self) -> None:
        front_engine_logger.info("[SoundPlayerSettingUI] volume_trick")
        self.volume_slider_value_label.setText(str(self.volume_slider.value()))

    def get_state(self) -> dict:
        return {
            "volume": self.volume_slider.value(),
            "wav_sound_path": self.wav_sound_path,
            "player_sound_path": self.player_sound_path,
        }

    def _set_wav_path(self, path: Optional[str]) -> None:
        """Point the page at a preset's file, or clear it when the preset stored none."""
        self.wav_sound_path = path
        self.wav_ready_to_play = path is not None
        retranslator.set_text(self.wav_ready_label, "Ready" if path else _NOT_READY)

    def set_state(self, state: dict) -> None:
        volume = coerce_int(state.get("volume"))
        if volume is not None:
            self.volume_slider.setValue(volume)
        present, path = preset_media_path(state, "wav_sound_path")
        if present:
            self._set_wav_path(path)
        present, path = preset_media_path(state, "player_sound_path")
        if present:
            self.player_sound_path = path
            retranslator.set_text(self.player_ready_label, "Ready" if path else _NOT_READY)