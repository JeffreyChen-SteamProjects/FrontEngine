"""A page that shows one file: video, picture, animation, sound, or a picture for particles."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from frontengine.ui.page.layout_kit import Section
from frontengine.ui.page.overlay_page import OverlayPage, Text
from frontengine.ui.page.source_card import SourceCard
from frontengine.ui.page.utils import build_recent_combobox, preset_media_path, reload_recent_combobox
from frontengine.ui.runtime_lifetime import owned_action
from frontengine.user_setting.user_setting_file import add_recent_file
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.retranslate import retranslator


@dataclass(frozen=True)
class SourceKind:
    category: str                    # what its recent files are remembered under
    suffixes: tuple[str, ...]
    picture: str                     # nav_icons name, until the file has a picture of its own
    drop: Text                       # what to drop here
    choose: Text                     # the button that asks for one
    missing: Text                    # the status line while there is none


def source_alias() -> property:
    """The page's own name for its file (``video_path``), which presets and older code use."""
    return property(lambda page: page.source_path, lambda page, path: setattr(page, "source_path", path))


class MediaPage(OverlayPage):
    """Choosing, dropping or reusing a file shows it at once: there is no second click."""

    source_kind: SourceKind
    state_key: str                   # the file's field in a preset

    def __init__(self, title_key: str, subtitle_key: str, title: str, subtitle: str, *, lifetime) -> None:
        super().__init__(title_key, subtitle_key, title, subtitle, lifetime=lifetime)
        self.source_path: Optional[str] = None

    def add_source(self) -> Section:
        kind = self.source_kind
        section = self.source_section = self.add_section("section_source", "Source")
        section.set_foldable(False)
        self.source_card = section.add_widget(SourceCard(
            *kind.drop, kind.suffixes, self.show_file, kind.picture, area=self))
        self.source_card.choose_requested.connect(self.choose_file)
        self.source_card.looked.connect(self.refresh_status)
        self.choose_file_button = self.source_card.drop_zone.choose_button
        retranslator.set_text(self.choose_file_button, *kind.choose)
        self.recent_files_combobox = build_recent_combobox(kind.category, self.accepts)
        self.recent_files_combobox.activated.connect(self._apply_recent_file)
        section.add_row("recent_files_label", self.recent_files_combobox, "Recent")
        self._show_recent()
        return section

    def accepts(self, path: str) -> bool:
        return Path(path).suffix.lower() in self.source_kind.suffixes

    # ----- the file ------------------------------------------------------------------------

    def ask_for_file(self) -> Optional[str]:
        """The file dialog; None when it was cancelled."""
        raise NotImplementedError

    def set_source(self, path: Optional[str]) -> None:
        """Point the page at a file without showing it on screen, or at none."""
        self.source_path = path or None
        self.source_card.show_file(self.source_path)
        self.refresh_status()

    @owned_action
    def choose_file(self) -> None:
        path = self.lifetime.after_dialog(self.ask_for_file())
        if path:                             # cancelling keeps the file there was
            self.show_file(path)

    @owned_action
    def show_file(self, path: str) -> None:
        """Put a file on screen with this page's settings, and remember it."""
        front_engine_logger.info(f"[{type(self).__name__}] show_file | path={path}")
        self.set_source(path)
        add_recent_file(self.source_kind.category, path)
        self._show_recent()
        self.show_source()

    @owned_action
    def _apply_recent_file(self, _index: int = 0) -> None:
        path = self.recent_files_combobox.currentData()
        self.recent_files_combobox.setCurrentIndex(0)
        if path:
            self.show_file(path)

    def _show_recent(self) -> None:
        reload_recent_combobox(self.recent_files_combobox, self.source_kind.category, self.accepts)
        self.source_section.set_row_visible(self.recent_files_combobox, self.recent_files_combobox.count() > 1)

    # ----- on screen -----------------------------------------------------------------------

    @owned_action
    def start(self) -> None:
        if self.has_playable_source():
            self.show_source()
        else:
            self.choose_file()                # nothing chosen yet, or it is gone: choosing one shows it

    def show_source(self) -> None:
        """Put ``source_path`` on screen."""
        raise NotImplementedError

    def missing(self) -> Optional[Text]:
        return None if self.source_path and not self.source_card.gone else self.source_kind.missing

    def has_playable_source(self) -> bool:
        return bool(self.source_path) and Path(self.source_path).is_file()

    # ----- presets -------------------------------------------------------------------------

    def apply_source_state(self, state: dict) -> None:
        present, path = preset_media_path(state, self.state_key)
        if present:
            self.set_source(path)
