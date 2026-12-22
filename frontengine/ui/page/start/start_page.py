"""The Start page: put something on screen, see what is there, and go back to what was used last.

It knows no other page. The main window hands it ``StartSources``, so the page can be built and
tested with plain functions.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from PySide6.QtWidgets import QFileDialog, QLabel, QPushButton

from frontengine.ui.page.control_center.overlay_entries import OverlayEntry
from frontengine.ui.page.drop_zone import DropZone
from frontengine.ui.page.layout_kit import SettingPage
from frontengine.ui.page.overlay_list import OverlayList
from frontengine.ui.page.tiles import Tile, TileGrid
from frontengine.ui.runtime_lifetime import owned_action
from frontengine.utils.multi_language.retranslate import retranslator, tr, translate

RECENT_SHOWN = 6
PRESETS_SHOWN = 8
# (picture, page, title key, English): what someone comes for, not what the page is called.
ERRANDS = (
    ("text", "tab_text_text", "start_text", "Write on the screen"),
    ("web", "tab_web_text", "start_web", "Show a web page"),
    ("scene", "tab_scene_text", "start_scene", "Compose a scene"),
    ("wallpaper", "tab_wallpaper_text", "start_wallpaper", "Change the wallpaper"),
    ("widgets", "tab_widgets_text", "start_widgets", "Notes, clock and meters"),
    ("eye", "tab_screen_care_text", "start_eyes", "Rest my eyes"),
    ("focus", "tab_focus_text", "start_focus", "Concentrate"),
    ("present", "tab_presentation_text", "start_present", "Present something"),
)


@dataclass(frozen=True)
class RecentFile:
    icon: str
    kind: str                                     # translated name of its page
    path: str
    category: str


@dataclass(frozen=True)
class HomeSummary:
    exists: bool
    status: str
    waiting: tuple[str, ...] = ()


@dataclass(frozen=True)
class StartSources:
    overlays: Callable[[], list[OverlayEntry]]
    open_page: Callable[[str], object]
    file_types: tuple[str, ...]
    show_file: Callable[[str, "str | None"], bool]
    recent: Callable[[int], list[RecentFile]]
    presets: Callable[[], list[str]]
    apply_preset: Callable[[str], bool]
    save_preset: Callable[[], object]
    home: Callable[[], HomeSummary]


class StartPage(SettingPage):
    def __init__(self, sources: StartSources, *, lifetime) -> None:
        super().__init__("tab_start_text", "page_start_subtitle", "Start",
                         "Put something on the screen, or pick up where you left off.", lifetime=lifetime)
        self.sources = sources
        self._preset_said = ""
        self._files: list[RecentFile] | None = None
        self._names: list[str] | None = None
        self._build_errands()
        on_screen = self.add_content_section("section_on_screen_now", "On screen now")
        self.overlays = on_screen.add_widget(OverlayList(sources.overlays))
        self.lifetime.connect_owned(self.overlays.page_requested, sources.open_page)
        self._build_again()
        self._build_home()
        self.finish_body()
        retranslator.bind_call(self.refresh)
        self.refresh()

    def _build_errands(self) -> None:
        section = self.add_content_section("start_section_new", "What would you like to do?")
        section.set_foldable(False)
        self.drop_zone = section.add_widget(DropZone(
            "start_drop", "Drop a picture, video, GIF or sound here and it goes on the screen.",
            self.sources.file_types, self.show_dropped, area=self))
        self.lifetime.connect_owned(self.drop_zone.choose_requested, self.choose_file)
        self.message = QLabel()                    # hidden while there is nothing to say
        self.message.setObjectName("sectionNote")
        self.message.setWordWrap(True)
        self.message.hide()
        section.add_widget(self.message)
        tiles = []
        for picture, page, key, fallback in ERRANDS:
            tile = Tile.translated(picture, key, fallback)
            self.lifetime.connect_owned(tile.clicked, lambda _checked=False, page=page: self.sources.open_page(page))
            tiles.append(tile)
        self.errands = section.add_widget(TileGrid(tuple(tiles)))

    def _build_again(self) -> None:
        """Files and presets used before; each part shows only once it has something."""
        self.recent_section = self.add_content_section("start_section_recent", "Show again")
        self.recent = self.recent_section.add_widget(TileGrid(least=240))
        section = self.add_content_section("menu_bar_presets", "Presets")
        self.preset_note = section.add_widget(QLabel())
        self.preset_note.setObjectName("sectionNote")
        self.preset_note.setWordWrap(True)
        self.presets = section.add_widget(TileGrid())
        self.save_button = tr(QPushButton(), "preset_menu_save", "Save preset...")
        self.lifetime.connect_owned(self.save_button.clicked, self.save_preset)
        section.add_inline(self.save_button)

    def _build_home(self) -> None:
        section = self.add_content_section("tab_pet_home_text", "Pet home")
        self.home_status = section.add_widget(QLabel())
        self.home_waiting = section.add_widget(QLabel())
        self.home_waiting.setObjectName("sectionNote")
        for label in (self.home_status, self.home_waiting):
            label.setWordWrap(True)
        button = tr(QPushButton(), "pet_home_open", "Open Pet home")
        self.lifetime.connect_owned(button.clicked, lambda _checked=False: self.sources.open_page("tab_pet_home_text"))
        section.add_inline(button)
        self.home_button = button

    # ----- what it does ------------------------------------------------------------------

    @owned_action
    def choose_file(self) -> None:
        patterns = " ".join(f"*{suffix}" for suffix in self.sources.file_types)
        path, _filter = self.lifetime.after_dialog(QFileDialog.getOpenFileName(
            self, translate("drop_zone_choose", "Choose a file..."), str(Path.home()),
            f"{translate('start_files', 'Pictures, videos, GIFs, sounds and puppets')} ({patterns})"))
        if path:
            self.show_dropped(path)

    @owned_action
    def show_dropped(self, path: str, category: str | None = None) -> None:
        if self.sources.show_file(path, category):
            self._say("")
        else:
            self._say(translate("start_file_failed", "{name} could not be shown.").format(name=Path(path).name))
        self.refresh()

    @owned_action
    def apply_preset(self, name: str) -> None:
        text = translate("start_preset_applied", "{name} is set: every page now has its settings.") \
            if self.sources.apply_preset(name) else translate("start_preset_failed", "{name} could not be read.")
        self._preset_said = text.format(name=name)
        self._refresh_presets()

    @owned_action
    def save_preset(self) -> None:
        self.sources.save_preset()
        self._preset_said = ""
        self._refresh_presets()

    def _say(self, text: str) -> None:
        self.message.setText(text)
        self.message.setVisible(bool(text))

    # ----- what it shows -----------------------------------------------------------------

    def refresh(self) -> None:
        self.overlays.refresh()
        self._refresh_recent()
        self._refresh_presets()
        self._refresh_home()

    def _refresh_recent(self) -> None:
        files = self.sources.recent(RECENT_SHOWN)
        if files == self._files:
            return
        self._files = files
        self.recent_section.setVisible(bool(files))
        tiles = []
        for file in files:
            tile = Tile(file.icon, Path(file.path).name, file.kind)
            tile.setToolTip(file.path)
            tile.clicked.connect(lambda _checked=False, file=file: self.show_dropped(file.path, file.category))
            tiles.append(tile)
        self.recent.set_tiles(tiles)

    def _refresh_presets(self) -> None:
        names = self.sources.presets()
        note = self._preset_said
        if not names:
            note = translate("start_presets_empty", "A preset keeps the settings of every page under one name. "
                                                    "Save one and it can be applied from here.")
        self.preset_note.setText(note)
        self.preset_note.setVisible(bool(note))
        if names == self._names:
            return
        self._names = names
        tiles = []
        for name in names[:PRESETS_SHOWN]:
            tile = Tile("panel", name)
            tile.clicked.connect(lambda _checked=False, name=name: self.apply_preset(name))
            tiles.append(tile)
        self.presets.set_tiles(tiles)
        self.presets.setVisible(bool(tiles))

    def _refresh_home(self) -> None:
        home = self.sources.home()
        name = "rowTitle" if home.exists else "sectionNote"
        if self.home_status.objectName() != name:
            self.home_status.setObjectName(name)
            self.home_status.style().unpolish(self.home_status)
            self.home_status.style().polish(self.home_status)
        self.home_status.setText(home.status)
        self.home_waiting.setText(" · ".join(home.waiting))
        self.home_waiting.setVisible(bool(home.waiting))

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self.refresh()
