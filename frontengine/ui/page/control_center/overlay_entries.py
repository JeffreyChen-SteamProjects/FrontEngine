"""
What the live list shows: one entry for each thing on screen.

A media page keeps one overlay per file and monitor, so each is an entry of its own.
A feature such as the screen filter opens the same layer on several monitors and has a
start / stop button of its own; its source names that ``stop``, the whole list becomes one
entry, and closing it goes through the page so the button there says the right thing.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional
from urllib.parse import urlsplit

from PySide6.QtGui import QGuiApplication
from shiboken6 import isValid

from frontengine.utils.multi_language.retranslate import translate

DETAIL_LIMIT = 80
_PATHS = ("video_path", "image_path", "gif_path", "sound_path")


@dataclass(frozen=True)
class OverlayKind:
    """Which feature a list of overlays belongs to."""

    key: str = "overlay_other"
    fallback: str = "Overlay"
    icon: str = "widgets"
    page: str = ""                                   # the page that opened it, by its stable ID
    stop: Optional[Callable[[], None]] = None        # set: the whole list is one entry, closed by this


@dataclass(frozen=True)
class OverlayEntry:
    """One row: the overlays it stands for and what can be done with them."""

    kind: OverlayKind
    widgets: tuple
    source: list = field(repr=False, compare=False, default_factory=list)

    @property
    def identity(self) -> tuple:
        return tuple(id(widget) for widget in self.widgets)

    @property
    def label(self) -> str:
        return translate(self.kind.key, self.kind.fallback)

    @property
    def detail(self) -> str:
        """Its file, address or text, and the screen when there is more than one."""
        parts = [describe(self.widgets[0])]
        screens = QGuiApplication.screens()
        if len(self.widgets) == 1 and len(screens) > 1 and self.has_window:
            screen = self.widgets[0].screen()
            if screen in screens:
                parts.append(translate("overlay_on_screen", "screen {number}").format(
                    number=screens.index(screen) + 1))
        return " · ".join(part for part in parts if part)

    @property
    def title(self) -> str:
        """Its file, address or text if it has one, else what kind of thing it is."""
        return describe(self.widgets[0]) or self.label

    @property
    def has_window(self) -> bool:
        return not all(getattr(widget, "windowless", False) for widget in self.widgets)

    @property
    def visible(self) -> bool:
        return any(widget.isVisible() for widget in self.widgets)

    def set_visible(self, visible: bool) -> None:
        for widget in self.widgets:
            if not visible:
                widget.hide()
            elif not getattr(widget, "held_back", False) and not getattr(widget, "windowless", False):
                widget.show()

    @property
    def opacity(self) -> Optional[int]:
        """In percent; None for something that has no opacity to set."""
        value = getattr(self.widgets[0], "opacity", None)
        if not self.has_window or not hasattr(self.widgets[0], "set_ui_variable") \
                or not isinstance(value, (int, float)):
            return None
        return round(max(0.0, min(1.0, float(value))) * 100)

    def set_opacity(self, percent: int) -> None:
        for widget in self.widgets:
            setter = getattr(widget, "set_ui_variable", None)
            if setter is not None:
                setter(percent / 100)
                widget.update()

    @property
    def can_mute(self) -> bool:
        return any(hasattr(widget, "set_muted") for widget in self.widgets)

    @property
    def muted(self) -> bool:
        return any(getattr(widget, "muted", False) is True for widget in self.widgets)

    def set_muted(self, muted: bool) -> None:
        for widget in self.widgets:
            if hasattr(widget, "set_muted"):
                widget.set_muted(muted)

    def close(self) -> None:
        """Really close it: that stops its timers and media. The page's own list forgets it."""
        if self.kind.stop is not None:
            self.kind.stop()
            return
        for widget in self.widgets:
            if isValid(widget) and widget.close() is False:
                continue
            if widget in self.source:
                self.source.remove(widget)


def describe(widget) -> str:
    """What this overlay is showing, in a few words; empty when its kind says enough."""
    for name in _PATHS:
        path = getattr(widget, name, None)
        if isinstance(path, Path):
            return path.name
    address = getattr(widget, "url", None)
    if callable(address):
        parts = urlsplit(address().toString())
        return shorten(parts.netloc + parts.path.rstrip("/") if parts.netloc else Path(parts.path).name)
    text = getattr(widget, "text", None)
    return shorten(text) if isinstance(text, str) else ""


def shorten(text: str) -> str:
    text = " ".join(text.split())
    return text if len(text) <= DETAIL_LIMIT else text[:DETAIL_LIMIT - 1] + "…"


def entries_of(widgets: list, kind: OverlayKind) -> list[OverlayEntry]:
    """The entries of one source; overlays Qt already deleted are left out."""
    alive = [widget for widget in widgets if isValid(widget)]
    if not alive:
        return []
    if kind.stop is not None:
        return [OverlayEntry(kind, tuple(alive), widgets)]
    return [OverlayEntry(kind, (widget,), widgets) for widget in alive]
