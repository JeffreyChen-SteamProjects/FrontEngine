"""The file a page shows: a place to drop one, then its picture, name and facts."""
from __future__ import annotations

from pathlib import Path
from typing import Callable, Iterable, Optional

from PySide6.QtCore import QEvent, QRectF, QSize, Qt, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPainterPath
from PySide6.QtWidgets import QHBoxLayout, QPushButton, QVBoxLayout, QWidget

from frontengine.ui.page.drop_zone import DropZone
from frontengine.ui.page.media_preview import (
    PICTURE_TYPES, PLAYED_TYPES, MediaProbe, length_text, read_picture, size_text,
)
from frontengine.ui.page.overlay_list import ElidedLabel
from frontengine.ui.style.panels import colors_of, paint_panel
from frontengine.ui.style.nav_icons import icon
from frontengine.ui.style.tokens import RADIUS_FIELD, RADIUS_SMALL
from frontengine.utils.multi_language.retranslate import retranslator, tr, translate

THUMBNAIL = QSize(150, 88)


class Thumbnail(QWidget):
    """The picture, whole, in a rounded frame; the page's icon while there is none."""

    def __init__(self, picture: str) -> None:
        super().__init__()
        self._icon, self._image = picture, QImage()
        self.setFixedSize(THUMBNAIL)

    def set_image(self, image: QImage) -> None:
        self._image = image
        self.update()

    @property
    def image(self) -> QImage:
        return self._image

    def paintEvent(self, event) -> None:
        painter, colors = QPainter(self), colors_of(self)
        painter.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        frame = QPainterPath()
        frame.addRoundedRect(QRectF(self.rect()), RADIUS_SMALL, RADIUS_SMALL)
        painter.fillPath(frame, QColor(colors["well"]))
        painter.setClipPath(frame)
        if self._image.isNull():
            size = 28
            picture = icon(self._icon, colors["faint"]).pixmap(size, size)
            painter.drawPixmap((self.width() - size) // 2, (self.height() - size) // 2, picture)
            return
        shown = QRectF(0, 0, 1, 1)
        shown.setSize(self._image.size().scaled(self.size(), Qt.AspectRatioMode.KeepAspectRatio).toSizeF())
        shown.moveCenter(QRectF(self.rect()).center())
        painter.drawImage(shown, self._image)


class FilePanel(QWidget):
    """What was chosen, with a button for another one."""

    choose_requested = Signal()

    def __init__(self, picture: str) -> None:
        super().__init__()
        self._held = False
        row = QHBoxLayout(self)
        row.setContentsMargins(10, 10, 12, 10)
        row.setSpacing(12)
        self.thumbnail = Thumbnail(picture)
        self.name, self.facts, self.folder = ElidedLabel(), ElidedLabel(), ElidedLabel()
        self.name.setObjectName("rowTitle")
        self.facts.setObjectName("rowDetail")
        self.folder.setObjectName("rowDetail")
        texts = QVBoxLayout()
        texts.setSpacing(2)
        texts.addStretch(1)
        for label in (self.name, self.facts, self.folder):
            texts.addWidget(label)
        self.choose_button = tr(QPushButton(), "media_change", "Change...")
        self.choose_button.clicked.connect(self.choose_requested)
        row.addWidget(self.thumbnail)
        texts.addSpacing(6)
        texts.addWidget(self.choose_button, 0, Qt.AlignmentFlag.AlignLeft)
        texts.addStretch(1)
        row.addLayout(texts, 1)

    def set_held(self, held: bool) -> None:
        if held != self._held:
            self._held = held
            self.update()

    def paintEvent(self, event) -> None:
        painter, colors = QPainter(self), colors_of(self)
        paint_panel(painter, QRectF(self.rect()), colors, nested=True, radius=RADIUS_FIELD,
                    fill=colors["hover"] if self._held else None,
                    outline=colors["accent_line"] if self._held else None)


class SourceCard(QWidget):
    """``area`` (usually the whole page) takes the dropped file; the card shows what came of it.

    The file is read only once the card is on screen: a preset fills in every page at once, and most
    of them are not looked at."""

    choose_requested = Signal()
    looked = Signal()                        # ``gone`` is known now

    def __init__(self, key: str, fallback: str, suffixes: Iterable[str], on_file: Callable[[str], object],
                 picture: str, *, area: Optional[QWidget] = None) -> None:
        super().__init__()
        self.setObjectName("inlineActions")
        self.path: Optional[str] = None
        self._probe: Optional[MediaProbe] = None
        self._read = True                    # whether the path on show has been looked at
        self._size, self._length, self._gone = QSize(), 0, False
        column = QVBoxLayout(self)
        column.setContentsMargins(0, 0, 0, 0)
        self.drop_zone = DropZone(key, fallback, suffixes, on_file, area=area or self)
        self.file_panel = FilePanel(picture)
        self.drop_zone.held_changed.connect(self.file_panel.set_held)
        for part in (self.drop_zone, self.file_panel):
            part.choose_requested.connect(self.choose_requested)
            column.addWidget(part)
        self.file_panel.hide()
        retranslator.bind_call(self._write)

    @property
    def gone(self) -> bool:
        """The file had been moved or deleted when the card looked."""
        return self._gone

    def show_file(self, path: Optional[str]) -> None:
        self._stop_probe()
        self.path = path or None
        self._size, self._length, self._gone = QSize(), 0, False
        self.file_panel.thumbnail.set_image(QImage())
        self.drop_zone.setVisible(self.path is None)
        self.file_panel.setVisible(self.path is not None)
        self._read = self.path is None
        self._write()
        if self.isVisible():
            self._look()

    def _look(self) -> None:
        if self._read:
            return
        self._read = True
        self._gone = not Path(self.path).is_file()
        suffix = Path(self.path).suffix.lower()
        if not self._gone and suffix in PICTURE_TYPES:
            image, self._size = read_picture(self.path, THUMBNAIL * 2)
            self.file_panel.thumbnail.set_image(image)
        elif not self._gone and suffix in PLAYED_TYPES:
            self._probe = MediaProbe(self.path, self)
            self._probe.found.connect(self._found)
        self._write()
        self.looked.emit()

    def _found(self, image: QImage, length: int) -> None:
        self._size, self._length = image.size() if not image.isNull() else QSize(), length
        self.file_panel.thumbnail.set_image(image if image.isNull() else image.scaled(
            THUMBNAIL * 2, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
        self._write()
        self._stop_probe()

    def _stop_probe(self) -> None:
        if self._probe is not None:
            self._probe.stop()
            self._probe.deleteLater()
            self._probe = None

    def _write(self) -> None:
        if self.path is None:
            return
        path, panel = Path(self.path), self.file_panel
        panel.name.set_full_text(path.name)
        panel.folder.set_full_text(str(path.parent))
        panel.folder.setToolTip(str(path))
        if self._gone:
            panel.facts.set_full_text(translate("media_gone", "This file is no longer there. Choose another one."))
            return
        size = f"{self._size.width()} × {self._size.height()}" if self._size.isValid() else ""
        length = length_text(self._length) if self._length else ""
        weight = size_text(self.path) if self._read else ""
        panel.facts.set_full_text(" · ".join(part for part in (size, length, weight) if part))

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self._look()

    def event(self, event) -> bool:
        if event.type() == QEvent.Type.DeferredDelete:
            self._stop_probe()
        return super().event(event)
