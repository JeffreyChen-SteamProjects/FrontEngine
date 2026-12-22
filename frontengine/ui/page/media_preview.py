"""A small picture of a media file and the facts beside it, read without showing or playing it."""
from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QObject, QSize, Qt, QTimer, QUrl, Signal, Slot
from PySide6.QtGui import QImage, QImageReader
from PySide6.QtMultimedia import QMediaPlayer, QVideoFrame, QVideoSink

PICTURE_TYPES = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif")
PLAYED_TYPES = (".mp4", ".mp3", ".wav")
WAIT_MS = 6000                # a file no codec here can open is given up on
SKIP_MS = 3000                # videos often open on black, so the picture is taken a little further in


def read_picture(path: str, room: QSize) -> tuple[QImage, QSize]:
    """The picture (an animation's first frame) no larger than ``room``, and its real size."""
    reader = QImageReader(path)
    reader.setDecideFormatFromContent(True)
    reader.setAutoTransform(True)
    size = reader.size()
    if size.isValid() and (size.width() > room.width() or size.height() > room.height()):
        reader.setScaledSize(size.scaled(room, Qt.AspectRatioMode.KeepAspectRatio))
    return reader.read(), size


def size_text(path: str) -> str:
    try:
        size = Path(path).stat().st_size
    except OSError:
        return ""
    if size < 1024 * 1024:
        return f"{max(1, round(size / 1024))} KB"
    return f"{size / 1024 / 1024:.1f} MB"


def length_text(milliseconds: int) -> str:
    seconds = round(milliseconds / 1000)
    hours, minutes, seconds = seconds // 3600, seconds // 60 % 60, seconds % 60
    return f"{hours}:{minutes:02}:{seconds:02}" if hours else f"{minutes}:{seconds:02}"


class MediaProbe(QObject):
    """One picture and the length of a video, or the length of a sound.

    It has no audio output, so nothing is heard and no playback device is taken. The file is let go
    as soon as the answer is known; ``found`` is emitted once, with a null image when there is none.

    Every signal is queued: stopping the player inside one of its own signals, or running Python on
    its rendering thread while this one waits for it, brings the process down."""

    found = Signal(QImage, int)

    def __init__(self, path: str, parent: QObject) -> None:
        super().__init__(parent)
        self._done = self._started = False
        self._frame = QImage()
        self._from = 0
        self._player = QMediaPlayer(self)
        self._sink = QVideoSink(self)
        self._player.setVideoSink(self._sink)
        queued = Qt.ConnectionType.QueuedConnection
        self._sink.videoFrameChanged.connect(self._saw, queued)
        self._player.mediaStatusChanged.connect(self._status, queued)
        self._player.errorOccurred.connect(self._finish, queued)
        QTimer.singleShot(WAIT_MS, self, self._finish)
        self._player.setSource(QUrl.fromLocalFile(path))

    @Slot(QMediaPlayer.MediaStatus)
    def _status(self, status) -> None:
        if self._done:
            return
        if status == QMediaPlayer.MediaStatus.InvalidMedia:
            self._finish()
        elif status == QMediaPlayer.MediaStatus.LoadedMedia and not self._started:     # said again after a seek
            self._started = True
            if not self._player.hasVideo():
                self._finish()
                return
            self._from = min(self._player.duration() // 10, SKIP_MS)
            self._player.play()
            self._player.setPosition(self._from)
        elif status == QMediaPlayer.MediaStatus.EndOfMedia:
            self._finish()

    @Slot(QVideoFrame)
    def _saw(self, frame) -> None:
        if self._done or not frame.isValid():
            return
        self._frame = frame.toImage()
        if self._player.position() >= self._from:
            self._finish()

    @Slot()
    def _finish(self) -> None:
        if self._done:
            return
        self._done = True
        length = max(0, self._player.duration())
        self.stop()
        self.found.emit(self._frame, length)

    def stop(self) -> None:
        """Let go of the file; nothing is reported after this."""
        self._done = True
        self._player.stop()
        self._player.setSource(QUrl())
