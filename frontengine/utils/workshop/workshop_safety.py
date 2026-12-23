"""What content shared between users may hold: data files, and no address outside the item.

A web page file is a program somebody else wrote, so shared content never brings one along. A path such as
\\\\server\\share makes Windows sign in to that server as soon as it is opened, so a shared preset keeps no
path that leads out of its own files.
"""
from __future__ import annotations

import re
from pathlib import Path, PurePosixPath
from typing import Any, Iterable

from frontengine.utils.web_url import normalize_web_url

DATA_SUFFIXES = frozenset({
    ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".tga", ".tif", ".tiff",
    ".mp4", ".webm", ".avi", ".mov", ".mkv", ".wav", ".mp3", ".ogg", ".m4a", ".flac", ".aac",
    ".glb", ".gltf", ".bin", ".obj", ".mtl", ".puppet", ".json", ".txt", ".csv", ".md", ".log",
})
PACKAGE_SUFFIXES = frozenset({".fescene", ".zip"})
_WEB_ADDRESS = re.compile(r"https?://[^\s\\]+", re.IGNORECASE)
_ANYWHERE_PATH = re.compile(r"\s*(?:[a-z]:[\\/]|[\\/]{2}|file:)", re.IGNORECASE)
_PATH_FIELDS = frozenset({
    "video_path", "image_path", "gif_image_path", "slideshow_folder", "pet_image_path", "puppet_script", "sound",
    "wav_sound_path", "player_sound_path", "text_file",
})
_FREE_TEXT = frozenset({"text"})              # shown as it is, never opened


def is_web_address(value: object) -> bool:
    """Whether this is a plain http or https address."""
    return isinstance(value, str) and _WEB_ADDRESS.fullmatch(value.strip()) is not None


def check_file_names(names: Iterable[str], allowed: frozenset = DATA_SUFFIXES) -> None:
    """Refuse every file whose type is not on the list."""
    for name in names:
        if PurePosixPath(name).suffix.lower() not in allowed:
            raise ValueError(f"Workshop items cannot contain this type of file: {PurePosixPath(name).name}")


def check_scene_addresses(entries: dict) -> None:
    """A shared scene shows web pages from the web only, never from a file."""
    for entry in entries.values():
        if entry.get("type") == "WEB" and not is_web_address(entry.get("url")):
            raise ValueError("A Workshop scene can only show web pages with an http or https address")


def shareable_preset(document: dict, own_files: Path | None = None) -> dict:
    """A copy of the preset without the paths that lead out of ``own_files``."""
    cleaned = {page: _cleaned(page, section, own_files) for page, section in document.items()}
    web = cleaned.get("web")
    if isinstance(web, dict):
        cleaned["web"] = _cleaned_web(web)
    return cleaned


def other_computers(document: Any) -> list[str]:
    """The computers whose files a preset or scene would open; Windows signs in to each with the user's account."""
    found: set[str] = set()
    waiting = [document]
    while waiting:
        value = waiting.pop()
        if isinstance(value, dict):
            waiting.extend(item for name, item in value.items() if name not in _FREE_TEXT)
        elif isinstance(value, list):
            waiting.extend(value)
        elif isinstance(value, str):
            found.update(filter(None, map(_computer_in, value.splitlines())))
    return sorted(found, key=str.casefold)


def _computer_in(address: str) -> str:
    """The name in \\\\name\\share, however it is written; empty for a path on this computer and for the web."""
    text = address.strip().replace("\\", "/")
    if text[:5].lower() == "file:":
        text = text[5:]
        if len(text) - len(text.lstrip("/")) == 3:       # file:///home/me and file:///C:/ are here
            return ""
    if not text.startswith("//"):
        return ""
    parts = [part for part in text.split("/") if part]
    if parts and parts[0] in ("?", "."):                 # \\?\C:\ is here, \\?\UNC\name\share is not
        parts = parts[2:] if len(parts) > 1 and parts[1].lower() == "unc" else []
    name = parts[0] if parts else ""
    return "" if name.lower() == "localhost" or re.fullmatch("[a-z]:", name, re.IGNORECASE) else name


def _cleaned(key: object, value: Any, own_files: Path | None) -> Any:
    if isinstance(value, dict):
        # The wallpaper page keeps {screen: folder}, so the values there are paths as well.
        folders = key in ("folders", "quiet_folders")
        return {name: _cleaned("text_file" if folders else name, item, own_files) for name, item in value.items()}
    if isinstance(value, list):
        return [_cleaned(key, item, own_files) for item in value]
    if isinstance(value, str) and key not in _FREE_TEXT and _leads_out(key, value, own_files):
        return ""
    return value


def _leads_out(key: object, value: str, own_files: Path | None) -> bool:
    if _ANYWHERE_PATH.match(value) is None and not (key in _PATH_FIELDS and value.lstrip().startswith(("/", "\\"))):
        return False
    if own_files is None or value.lstrip().replace("\\", "/").startswith("//"):
        return True                           # a network path is not even looked at
    return not Path(value).resolve().is_relative_to(own_files.resolve())


def _cleaned_web(section: dict) -> dict:
    """Web addresses only, also those typed without https; a shared preset opens no page file."""
    web = {**section, "open_file": False}
    if "url" in web and not is_web_address(normalize_web_url(web["url"])):
        web["url"] = ""
    if isinstance(web.get("dashboard"), str):
        web["dashboard"] = "\n".join(line for line in web["dashboard"].splitlines()
                                     if not line.strip() or line.strip().startswith("#") or is_web_address(normalize_web_url(line)))
    return web
