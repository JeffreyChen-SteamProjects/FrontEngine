"""The footer button that closes what its own page put on the screen."""
from __future__ import annotations

from typing import Callable

from PySide6.QtCore import QTimer, Signal
from PySide6.QtWidgets import QHBoxLayout, QPushButton, QWidget
from shiboken6 import isValid

from frontengine.utils.multi_language.retranslate import retranslator, tr, translate

REFRESH_MS = 500             # overlays also go away by hotkey, from the Control Center or by themselves


def alive(overlays) -> list[QWidget]:
    """Those of a page's list that Qt has not deleted yet."""
    return [widget for widget in list(overlays) if isValid(widget)]


def close_all(overlays: list) -> None:
    """Really close them, which stops their timers and media; one that refuses stays in the list."""
    for widget in list(overlays):
        if isValid(widget) and widget.close() is False:
            continue
        if widget in overlays:
            overlays.remove(widget)


class PageOverlays(QWidget):
    """Holds the button, which shows only while there is something to close."""

    changed = Signal(int)

    def __init__(self, count: Callable[[], int], close: Callable[[], object], key: str = "page_close_own",
                 fallback: str = "Close ({count})") -> None:
        super().__init__()
        self.setObjectName("inlineActions")
        self._ask, self._text = count, (key, fallback)
        self.count = 0
        row = QHBoxLayout(self)
        row.setContentsMargins(0, 0, 0, 0)
        self.button = tr(QPushButton(), "page_close_own_hint", "Closes what this page put on the screen.",
                         "setToolTip")
        self.button.clicked.connect(lambda _checked=False: (close(), self.refresh()))
        self.button.hide()
        row.addWidget(self.button)
        self._timer = QTimer(self)
        self._timer.setInterval(REFRESH_MS)
        self._timer.timeout.connect(self.refresh)
        retranslator.bind_call(self._write)

    def refresh(self) -> None:
        count = self._ask()
        if count == self.count:
            return
        self.count = count
        self._write()
        self.button.setVisible(count > 0)
        self.changed.emit(count)

    def _write(self) -> None:
        self.button.setText(translate(*self._text).format(count=self.count))

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self.refresh()
        self._timer.start()

    def hideEvent(self, event) -> None:
        self._timer.stop()
        super().hideEvent(event)
