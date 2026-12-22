"""
The desktop wallpaper, read for the stage: the miniature of a screen stands on it.

It is read from this computer only, decoded no larger than the stage needs and kept in
memory. A file on a network drive, or one the cloud would have to download first, is left
alone; the stage then has a plain ground.
"""
from __future__ import annotations

import os
import stat
import sys
from pathlib import Path
from typing import Callable, Optional

from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QImage, QImageReader

from frontengine.utils.logging.loggin_instance import front_engine_logger

LARGEST = QSize(1280, 1280)      # what is kept of the picture
MAX_FILE_BYTES = 64 * 1024 * 1024
_DRIVE_REMOTE = 4
# Offline, or kept in the cloud until read (OneDrive): reading it would wait for a download.
_NOT_HERE = 0x00001000 | 0x00040000 | 0x00400000
_SPI_GETDESKWALLPAPER = 0x0073


def desktop_wallpaper() -> Optional[Path]:
    """The current wallpaper's file; None when there is none or the system is not asked for it."""
    if sys.platform != "win32":
        return None
    try:  # pragma: no cover - Win32 boundary
        import ctypes
        buffer = ctypes.create_unicode_buffer(1024)
        user32 = ctypes.WinDLL("user32")
        if not user32.SystemParametersInfoW(_SPI_GETDESKWALLPAPER, len(buffer), buffer, 0) or not buffer.value:
            return None
        return Path(buffer.value)
    except (OSError, ValueError) as error:  # pragma: no cover
        front_engine_logger.debug(f"[Wallpaper] wallpaper unknown: {error!r}")
        return None


def is_remote(path: Path) -> bool:
    """On a network share or drive, where even asking about the file can wait for seconds."""
    if str(path).startswith(("\\\\", "//")):
        return True
    if sys.platform != "win32" or not path.drive:
        return False
    try:  # pragma: no cover - Win32 boundary
        import ctypes
        return ctypes.WinDLL("kernel32").GetDriveTypeW(path.drive + "\\") == _DRIVE_REMOTE
    except OSError:  # pragma: no cover
        return False


def local_wallpaper(path: Optional[Path]) -> Optional[Path]:
    """The wallpaper where it can be read at once: Windows keeps its own copy of a remote one."""
    if path is None or not is_remote(path):
        return path
    roaming = os.environ.get("APPDATA")
    return Path(roaming) / "Microsoft" / "Windows" / "Themes" / "TranscodedWallpaper" if roaming else None


def _stamp(path: Optional[Path]) -> Optional[tuple]:
    """What identifies this picture, or None when it cannot be used."""
    if path is None:
        return None
    try:
        status = path.stat()
        if not stat.S_ISREG(status.st_mode) or not 0 < status.st_size <= MAX_FILE_BYTES:
            return None
        if getattr(status, "st_file_attributes", 0) & _NOT_HERE:
            return None
    except OSError:
        return None
    return str(path), status.st_mtime_ns, status.st_size


def _read(path: Path) -> QImage:
    reader = QImageReader(str(path))
    reader.setDecideFormatFromContent(True)
    reader.setAutoTransform(True)
    size = reader.size()
    if size.isValid() and (size.width() > LARGEST.width() or size.height() > LARGEST.height()):
        reader.setScaledSize(size.scaled(LARGEST, Qt.AspectRatioMode.KeepAspectRatio))
    return reader.read()


class Wallpaper:
    """The picture behind the desktop, read again only when it changed."""

    def __init__(self, source: Optional[Callable[[], Optional[Path]]] = None) -> None:
        self._source = source or (lambda: desktop_wallpaper())
        self._stamp: Optional[tuple] = None
        self._used = True
        self.image = QImage()

    def refresh(self) -> bool:
        """Look whether the wallpaper changed; True when it has to be drawn again."""
        path = local_wallpaper(self._source()) if self._used else None
        stamp = _stamp(path)
        if stamp == self._stamp:
            return False
        self._stamp = stamp
        self.image = QImage() if stamp is None else _read(path)
        return True

    def set_used(self, used: bool) -> bool:
        """Whether the stage shows it at all."""
        self._used = bool(used)
        return self.refresh()
