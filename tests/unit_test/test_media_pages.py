"""The pages that show a file, a web page or a text: one place for the file, one question for where,
settings that reach what is on screen, and a button that closes what the page itself opened."""
import wave

import pytest
from PIL import Image
from PySide6.QtCore import QEventLoop, QSize, QTimer
from PySide6.QtWidgets import QWidget

from frontengine.ui.page import overlay_page, utils
from frontengine.ui.page.media_preview import MediaProbe, length_text, read_picture, size_text
from frontengine.ui.page.page_overlays import close_all
from frontengine.ui.page.source_card import SourceCard
from frontengine.ui.page.utils import (
    ALL_SCREENS_DATA, build_target_monitor_combobox, resolve_everywhere, select_all_screens, target_monitor_state,
)
from frontengine.ui.page.value_slider import ValueSlider
from frontengine.utils.multi_language.retranslate import translate

PAGES = {
    "video": ("video.video_setting_ui", "VideoSettingUI", "VideoWidget", "video_path"),
    "image": ("image.image_setting_ui", "ImageSettingUI", "ImageWidget", "image_path"),
    "gif": ("gif.gif_setting_ui", "GIFSettingUI", "GifWidget", "gif_image_path"),
    "particle": ("particle.particle_setting_ui", "ParticleSettingUI", "ParticleOpenGLWidget", "image_path"),
    "sound": ("sound_player.sound_player_setting_ui", "SoundPlayerSettingUI", "SoundPlayer", "player_sound_path"),
}


class Told(QWidget):
    """An overlay that writes down what it is told instead of playing anything."""

    class _Failed:
        def connect(self, _slot):
            pass

    def __init__(self, *_args, **_kwargs):
        super().__init__()
        self.told, self.failed = [], self._Failed()

    def __getattr__(self, name):
        if name.startswith("set_"):
            return lambda *args, **kwargs: self.told.append((name, args, kwargs))
        raise AttributeError(name)

    def last(self, name):
        return next((args, kwargs) for told, args, kwargs in reversed(self.told) if told == name)


def _open(kind, lifetime, monkeypatch):
    import importlib
    module_name, class_name, widget_name, _field = PAGES[kind]
    module = importlib.import_module("frontengine.ui.page." + module_name)
    monkeypatch.setattr(module, widget_name, Told)
    return getattr(module, class_name)(lifetime=lifetime)


@pytest.fixture
def media_page(lifetime_factory, monkeypatch):
    opened = []

    def build(kind):
        page = _open(kind, lifetime_factory(), monkeypatch)
        opened.append(page)
        return page
    yield build
    for page in opened:
        close_all(page.overlays)
        page.close()


def _file(tmp_path, name="file.png", size=(40, 30)):
    path = tmp_path / name
    Image.new("RGB", size, "teal").save(path)
    return str(path)


def _wait(done, limit=8000):
    loop, tick = QEventLoop(), QTimer()
    tick.timeout.connect(lambda: loop.quit() if done() else None)
    tick.start(10)
    QTimer.singleShot(limit, loop.quit)
    loop.exec()
    assert done()


# ----- one file, shown at once ------------------------------------------------------------------

@pytest.mark.parametrize("kind", PAGES)
def test_a_file_is_shown_however_it_was_picked(kind, media_page, tmp_path, monkeypatch):
    page, path = media_page(kind), _file(tmp_path)
    monkeypatch.setattr(page, "ask_for_file", lambda: path)
    page.start()                                               # nothing chosen: start asks and then shows it
    assert len(page.overlays) == 1 and getattr(page, PAGES[kind][3]) == path
    page.show_file(path)
    monkeypatch.setattr(page, "accepts", lambda _path: True)
    page._show_recent()
    page.recent_files_combobox.setCurrentIndex(1)
    page._apply_recent_file()
    assert len(page.overlays) == 3
    page.start()
    assert len(page.overlays) == 4


def test_cancelling_keeps_the_file_there_was(media_page, tmp_path, monkeypatch):
    page, path = media_page("image"), _file(tmp_path)
    page.set_source(path)
    monkeypatch.setattr(page, "ask_for_file", lambda: None)
    page.choose_file()
    assert page.image_path == path and page.overlays == []


def test_a_file_that_is_gone_is_said_so_and_start_asks_for_another(media_page, tmp_path, monkeypatch):
    page, asked = media_page("image"), []
    page.set_source(str(tmp_path / "gone.png"))
    page.show()
    assert page.source_card.gone
    assert page.source_card.file_panel.facts.full_text() == translate("media_gone")
    assert page.ready_label.text() == translate("image_missing")
    monkeypatch.setattr(page, "ask_for_file", lambda: asked.append(1))
    page.start()
    assert asked == [1] and page.overlays == []


def test_the_recent_files_appear_with_the_first_one(media_page, tmp_path):
    page = media_page("image")
    page.show()
    row = page.recent_files_combobox
    assert row.count() == 1 and row.isHidden()
    page.show_file(_file(tmp_path))
    assert row.count() == 2 and not row.isHidden()


# ----- the card ---------------------------------------------------------------------------------

def test_the_card_shows_the_picture_and_its_facts_only_once_it_is_seen(tmp_path):
    card = SourceCard("image_drop", "Drop", (".png",), lambda _path: None, "image")
    path = _file(tmp_path, size=(900, 600))
    card.show_file(path)
    assert card.file_panel.thumbnail.image.isNull()              # a preset fills pages nobody looks at
    card.resize(600, 120)
    card.show()
    assert not card.file_panel.thumbnail.image.isNull()
    assert card.file_panel.name.full_text() == "file.png"
    assert "900 × 600" in card.file_panel.facts.full_text() and size_text(path) in card.file_panel.facts.full_text()
    card.show_file(None)
    assert card.drop_zone.isVisible() and card.file_panel.isHidden()
    card.close()


def test_a_sound_tells_its_length_and_a_broken_file_ends_too(tmp_path):
    path, root = tmp_path / "tone.wav", QWidget()
    with wave.open(str(path), "wb") as sound:
        sound.setnchannels(1)
        sound.setsampwidth(2)
        sound.setframerate(8000)
        sound.writeframes(b"\0\0" * 16000)
    (tmp_path / "broken.mp4").write_bytes(b"not a video")
    answers = []
    for name in ("tone.wav", "broken.mp4"):
        probe = MediaProbe(str(tmp_path / name), root)
        probe.found.connect(lambda image, length: answers.append((image.isNull(), length)))
        _wait(lambda expected=len(answers) + 1: len(answers) >= expected)
    assert answers == [(True, 2000), (True, 0)]


def test_lengths_and_large_pictures(tmp_path):
    assert [length_text(value) for value in (900, 80100, 3_725_000)] == ["0:01", "1:20", "1:02:05"]
    image, size = read_picture(_file(tmp_path, size=(1200, 300)), QSize(300, 176))
    assert size == QSize(1200, 300) and image.width() == 300
    assert size_text(str(tmp_path / "nothing")) == ""


def test_a_slider_says_its_value_with_the_unit():
    slider = ValueSlider(10, 300, 50, " px")
    slider.setValue(120)
    assert slider.value_label.text() == "120 px"


# ----- settings reach what is on screen ---------------------------------------------------------

def test_moving_a_slider_changes_the_overlay_started_last(media_page, tmp_path):
    page, path = media_page("video"), _file(tmp_path, "clip.png")
    page.show_file(path)
    page.show_file(path)
    first, second = page.overlays
    before = len(first.told)
    page.opacity_slider.setValue(70)
    page.volume_slider.setValue(0)
    page.play_rate_slider.setValue(150)
    assert second.last("set_ui_variable") == ((.7,), {})
    assert second.last("set_player_variable") == ((), {"play_rate": 1.5, "volume": 0})
    assert len(first.told) == before                             # an earlier one keeps its own settings


def test_a_preset_sets_the_page_up_and_leaves_the_screen_alone(media_page, tmp_path):
    page = media_page("gif")
    page.show_file(_file(tmp_path))
    told = len(page.overlays[0].told)
    page.set_state({"opacity": 90, "speed": 40})
    assert page.opacity_slider.value() == 90 and len(page.overlays[0].told) == told


def test_a_field_of_particles_changes_while_it_runs():
    from PySide6.QtGui import QPixmap
    from frontengine.show.particle.particle_ui import ParticleOpenGLWidget
    field = ParticleOpenGLWidget(QPixmap(), 50, particle_count=20)
    kept = field.particles[:5]
    field.set_particle_variable(size=100, count=5, direction="left", speed=.01)
    assert field.particles == kept and field.draw_scale == 2 and field.particle_direction == "left"
    field.set_particle_variable(size=50, count=40, direction="up", speed=.003)
    assert len(field.particles) == 40 and field.particles[:5] == kept and field.draw_scale == 1
    field.close()


def test_typed_text_shows_as_it_is_typed_and_other_sources_when_done(lifetime_factory, monkeypatch):
    from frontengine.ui.page.text import text_setting_ui as module
    monkeypatch.setattr(module, "TextWidget", Told)
    page = module.TextSettingUI(lifetime=lifetime_factory())
    page.line_edit.setText("Hello")
    page.start()
    shown = page.overlays[0]
    page.line_edit.setText("Hello there")
    assert shown.last("set_text_source")[0][0].text() == "Hello there"
    page.text_source_combobox.setCurrentIndex(page.text_source_combobox.findData(module.SOURCE_COUNTDOWN))
    told = len(shown.told)
    page.line_edit.setText("5")
    assert len(shown.told) == told                               # it would start over at every letter
    page.line_edit.editingFinished.emit()
    assert len(shown.told) == told + 1
    close_all(page.overlays)
    page.close()


# ----- closing what the page opened -------------------------------------------------------------

def test_the_page_closes_its_own_and_says_how_many(media_page, tmp_path):
    page = media_page("sound")
    assert page.on_screen.button.isHidden()
    page.show_file(_file(tmp_path))
    page.start()
    assert not page.on_screen.button.isHidden() and "2" in page.on_screen.button.text()
    assert page.ready_label.text() == translate("sound_status_live")
    page.on_screen.button.click()
    assert page.overlays == [] and page.on_screen.button.isHidden()
    assert page.ready_label.text() == translate("Ready")


def test_an_overlay_closed_elsewhere_leaves_the_count(media_page, tmp_path):
    page = media_page("image")
    page.show_file(_file(tmp_path))
    page.overlays[0].close()
    page.overlays.clear()
    page.on_screen.refresh()
    assert page.on_screen.count == 0 and page.ready_label.text() == translate("Ready")


# ----- where ------------------------------------------------------------------------------------

def test_every_screen_is_one_of_the_answers_and_is_kept_apart_from_the_span():
    combobox = build_target_monitor_combobox(screens=[object(), object()], everywhere=True)
    assert [combobox.itemData(index) for index in range(combobox.count())] == [None, 0, 1, ALL_SCREENS_DATA, "span"]
    assert combobox.itemText(1) == translate("target_monitor_number").format(number=1)
    select_all_screens(combobox, True)
    assert resolve_everywhere(combobox) and utils.resolve_preferred_monitor(combobox) is None
    select_all_screens(combobox, False)
    assert target_monitor_state(combobox) == "here"


@pytest.mark.parametrize("stored, everywhere, target", [
    ({"show_on_all_screen": True, "target_monitor": "0"}, True, "here"),
    ({"show_on_all_screen": True, "target_monitor": "span"}, False, "span"),
    ({"show_on_all_screen": False, "target_monitor": "1"}, False, "1"),
    ({"show_on_all_screen": False}, False, "here")])
def test_presets_from_when_every_screen_was_a_switch_still_mean_the_same(media_page, stored, everywhere, target):
    page = media_page("image")
    page.target_monitor_combobox = build_target_monitor_combobox(screens=[object(), object()], everywhere=True)
    page.set_state(stored)
    state = page.get_state()
    assert (state["show_on_all_screen"], state["target_monitor"]) == (everywhere, target)
    page.set_state(state)
    assert page.get_state() == state


def test_a_preset_for_every_screen_is_kept_on_a_computer_with_one(media_page):
    page = media_page("video")
    page.target_monitor_combobox = build_target_monitor_combobox(screens=[object()], everywhere=True)
    page.set_state({"show_on_all_screen": True})
    assert page.get_state()["show_on_all_screen"] is True


def test_only_the_first_copy_of_a_video_is_heard(media_page, tmp_path, monkeypatch):
    page = media_page("video")
    monkeypatch.setattr(type(page), "everywhere", property(lambda _page: True))

    def on_two_screens(factory, present_on_monitor, **_options):
        for index in range(2):
            present_on_monitor(factory(None), None, index)
    monkeypatch.setattr(overlay_page, "dispatch_to_monitors", on_two_screens)
    page.show_file(_file(tmp_path, "clip.png"))
    first, copy = page.overlays
    assert (first.last("set_player_variable")[1]["volume"], copy.last("set_player_variable")[1]["volume"]) == (1, 0)
    page.volume_slider.setValue(50)
    assert (first.last("set_player_variable")[1]["volume"], copy.last("set_player_variable")[1]["volume"]) == (.5, 0)


# ----- web --------------------------------------------------------------------------------------

@pytest.fixture
def web(lifetime_factory, monkeypatch):
    from frontengine.ui.page.web import web_setting_ui as module
    made = []

    class Page(Told):
        def __init__(self, address, is_file=False):
            super().__init__()
            made.append((address, is_file))
    monkeypatch.setattr(module, "WebWidget", Page)
    page = module.WEBSettingUI(lifetime=lifetime_factory())
    yield page, made
    page.close_overlays()
    page.close()


def test_a_page_file_needs_no_switch_to_say_it_is_one(web, tmp_path):
    page, made = web
    path = tmp_path / "page.html"
    path.write_text("<p>hi</p>", encoding="utf-8")
    page.show_file(str(path))
    page.web_url_input.setText("example.com")
    page.start()
    assert made == [(str(path), True), ("https://example.com", False)]
    assert page.get_state()["open_file"] is False


def test_the_dashboard_asks_for_addresses_and_closes_with_the_page_button(web):
    page, made = web
    page.start_dashboard()
    assert made == [] and page.dashboard_edit.placeholderText() == translate("fill_this_in")
    assert not page.dashboard_next_button.isEnabled()
    page.dashboard_edit.setPlainText("a.example\nb.example")
    page.start_dashboard()
    assert page.dashboard_next_button.isEnabled() and page.on_screen.count == 2
    page.zoom_combobox.setCurrentText("150%")
    assert all(widget.last("set_zoom") == ((1.5,), {}) for widget in page.dashboard_widgets)
    page.on_screen.button.click()
    assert page.overlays == [] and page.dashboard_widgets == [] and not page.dashboard_next_button.isEnabled()


# ----- slideshow --------------------------------------------------------------------------------

def test_the_slideshow_shows_its_settings_only_when_it_is_on(media_page, tmp_path, monkeypatch):
    page, folder = media_page("image"), tmp_path / "pictures"
    folder.mkdir()
    page.show()
    show = page.slideshow
    assert show.interval_combobox.isHidden() and show.folder_button.isHidden()
    show.switch.setChecked(True)
    assert not show.interval_combobox.isHidden() and page.ready_label.text() == translate("slideshow_missing")
    show.folder = str(folder)
    assert show.folder_button.text() == "pictures" and page.missing() is None
    page.start()
    assert page.overlays == [] and page.ready_label.text() == translate("slideshow_empty")
    _file(folder)
    page.start()
    assert len(page.overlays) == 1 and show.timer.isActive()
    show.timer.stop()
