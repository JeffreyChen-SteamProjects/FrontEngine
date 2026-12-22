from __future__ import annotations

from typing import Optional

from frontengine.show.sound_player.sound_player import SoundPlayer
from frontengine.ui.dialog.choose_file_dialog import choose_player_sound
from frontengine.ui.page.media_page import MediaPage, SourceKind, source_alias
from frontengine.ui.page.utils import apply_slider_state, preset_media_path
from frontengine.ui.page.value_slider import ValueSlider
from frontengine.ui.runtime_lifetime import owned_action


class SoundPlayerSettingUI(MediaPage):
    """Every sound started here plays on in a loop until it is stopped, so several can be mixed."""

    source_kind = SourceKind(
        "sound", (".mp3", ".wav", ".mp4"), "sound",
        drop=("sound_drop", "Drop a sound here (.mp3, .wav, .mp4)"),
        choose=("sound_player_setting_choose_sound_file", "Choose a sound..."),
        missing=("sound_missing", "Choose a sound to start."))
    state_key = "player_sound_path"
    player_sound_path = source_alias()
    close_text = ("sound_stop_own", "Stop ({count})")
    live_text = ("sound_status_live", "Playing. The volume changes at once.")

    def __init__(self, *, lifetime) -> None:
        super().__init__("tab_sound_text", "page_subtitle_sound",
                         "Sound", "Play a sound or a piece of music.", lifetime=lifetime)
        self.sound_widget_list = self.overlays
        self.add_source()

        options = self.add_section("section_options", "Options")
        self.volume_slider = ValueSlider(0, 100, 100)
        self.volume_slider.valueChanged.connect(self._volume_changed)
        options.add_slider_row("Volume", self.volume_slider, self.volume_slider.value_label, "Volume")
        options.add_note("sound_loop_note", "A sound repeats until you stop it. Start another one to hear both.")

        self.finish("sound_player_setting_play_sound", "Play the sound")

    def ask_for_file(self) -> Optional[str]:
        return choose_player_sound(self)

    @owned_action
    def show_source(self) -> None:
        player = SoundPlayer(sound_path=self.source_path)
        player.set_player_variable(volume=self.volume_slider.value() / 100)
        self.overlays.append(player)
        player.showFullScreen()
        self.show_latest([player])

    @owned_action
    def _volume_changed(self, percent: int) -> None:
        self.change_latest(lambda player: player.set_player_variable(volume=percent / 100))

    def get_state(self) -> dict:
        return {"volume": self.volume_slider.value(), "player_sound_path": self.player_sound_path}

    def set_state(self, state: dict) -> None:
        with self.restoring():
            apply_slider_state(state, ((self.volume_slider, "volume"),))
            self.apply_source_state(state)
            # Presets from before the page had one place for every sound may hold a WAV file apart.
            _present, wav = preset_media_path(state, "wav_sound_path")
            if wav and not state.get("player_sound_path"):
                self.set_source(wav)
