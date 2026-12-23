from __future__ import annotations

import copy
import json
import os
import re
import shutil
import tempfile
import unicodedata
import zipfile
from os import getcwd
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from frontengine.utils.exception.exceptions import FrontEngineJsonFileException
from frontengine.utils.imervue.puppet_asset import check_archive_budget, checked_members
from frontengine.utils.json.json_repository import JsonRepository
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.user_setting.preset_history import PresetHistory, checked_state

_FILENAME_SAFE = re.compile(r"[^\w\- ]+")        # letters and digits of any language
_DEVICE_NAMES = frozenset({"con", "prn", "aux", "nul"} | {f"{port}{n}" for port in ("com", "lpt") for n in range(1, 10)})
# 打包時媒體檔在 zip 內的資料夾前綴
# In-archive folder prefix for bundled media files.
_MEDIA_PREFIX = "media/"
_PRESET_MEMBER = "preset.json"
# Fields that hold a media file the user picked, per preset page. Only these are
# packed on export and rewritten on import; every other string (overlay text,
# labels, URLs, live data-source files) travels unchanged.
_PORTABLE_MEDIA_FIELDS: Dict[str, Tuple[str, ...]] = {
    "video": ("video_path",),
    "image": ("image_path",),
    "gif": ("gif_image_path",),
    "sound": ("wav_sound_path", "player_sound_path"),
    "particle": ("image_path",),
    "pet": ("pet_image_path", "puppet_script", "sound"),
}


def _portable_fields(page: str, section: Dict[str, Any]) -> Tuple[str, ...]:
    """The media fields of one preset section; the web page's only when it opens a local file."""
    if page == "web":
        return ("url",) if section.get("open_file") is True else ()
    return _PORTABLE_MEDIA_FIELDS.get(page, ())


# The page settings kept on exit for "Restore last session": a preset file, but not one of the user's.
LAST_SESSION_PRESET = "__last_session__"


def _default_dir() -> Path:
    return Path(getcwd()) / "presets"


def _sanitize(name: str) -> str:
    sanitized = _FILENAME_SAFE.sub("_", unicodedata.normalize("NFC", name)).strip().strip("_")
    if not sanitized:
        raise ValueError("Preset name must contain at least one safe character")
    return f"{sanitized}_preset" if sanitized.casefold() in _DEVICE_NAMES else sanitized


class PresetRepository:
    """
    One JSON file per preset under `<cwd>/presets/`. Each document is a
    flat mapping of setting-page key -> page state dict, with the preset
    name itself stored under the reserved "__preset_name__" key.
    """

    def __init__(self, directory: Optional[Path] = None) -> None:
        self._dir: Path = directory or _default_dir()

    @property
    def directory(self) -> Path:
        return self._dir

    def list_presets(self) -> List[str]:
        """The presets the user saved, without the one kept for the last session."""
        if not self._dir.exists():
            return []
        kept_apart = _sanitize(LAST_SESSION_PRESET)
        return sorted(path.stem for path in self._dir.glob("*.json") if path.stem != kept_apart)

    def _path_for(self, name: str) -> Path:
        return self._dir / f"{_sanitize(name)}.json"

    def exists(self, name: str) -> bool:
        """Return True when a preset with this (sanitized) name is stored."""
        return self._path_for(name).exists()

    def save(self, name: str, data: Dict[str, Any]) -> Path:
        data, _digest = checked_state(data)
        self._dir.mkdir(parents=True, exist_ok=True)
        history = self.history(name)
        if self.exists(name):
            try:
                history.snapshot(self.load(name))
            except (FrontEngineJsonFileException, ValueError) as error:
                # Damaged: there is nothing to keep, and refusing would make it impossible to replace.
                front_engine_logger.warning(f"[PresetRepository] old {name!r} not kept: {error}")
        identifier, created = history.snapshot(data)
        payload: Dict[str, Any] = {"__preset_name__": name}
        payload.update(data)
        try:
            result = JsonRepository(self._path_for(name)).save(payload)
        except OSError:
            if created:
                history.discard(identifier)
            raise
        history.prune()
        return result

    def history(self, name: str) -> PresetHistory:
        """Return the bounded settings history for a sanitized preset name."""
        return PresetHistory(self._dir / ".versions" / _sanitize(name))

    def load(self, name: str) -> Dict[str, Any]:
        repo = JsonRepository(self._path_for(name))
        if not repo.exists():
            raise FileNotFoundError(f"Preset not found: {name}")
        data = repo.load()
        if not isinstance(data, dict):
            return {}
        return {key: value for key, value in data.items() if key != "__preset_name__"}

    def delete(self, name: str) -> bool:
        path = self._path_for(name)
        if path.exists():
            path.unlink()
            return True
        return False

    def export_preset(self, name: str, destination: Path) -> Path:
        """
        Copy an existing preset document to an arbitrary location so the
        user can share or back it up. Raises FileNotFoundError when the
        preset does not exist.
        """
        source = self._path_for(name)
        if not source.exists():
            raise FileNotFoundError(f"Preset not found: {name}")
        # `destination` is a location the user picked in a native Save dialog,
        # not remote/untrusted input, so writing there is intended behaviour.
        destination = Path(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        # destination 是使用者在原生「另存新檔」對話框裡挑的位置，不是遠端輸入。
        # destination is where the user pointed a native Save dialog, not remote input.
        destination.write_text(  # NOSONAR
            source.read_text(encoding="utf-8"), encoding="utf-8")
        return destination

    def import_preset(self, source: Path, prepare: Optional[Callable[[Dict[str, Any]], Dict[str, Any]]] = None) -> str:
        """
        Read a preset document from an arbitrary location, validate it is a
        JSON object, and store it under the presets directory. The preset
        name is taken from the reserved "__preset_name__" key when present,
        otherwise from the file stem. Returns the stored preset name: a
        preset of yours by that name is never replaced, the import gets a
        number - unless it is the same preset, imported again. ``prepare`` may
        rewrite the settings first, as is done for a preset somebody shared.
        """
        source = Path(source)
        repo = JsonRepository(source)
        if not repo.exists():
            raise FileNotFoundError(f"File not found: {source}")
        data = repo.load()
        if not isinstance(data, dict):
            raise ValueError("Preset file must contain a JSON object")
        raw_name = data.get("__preset_name__")
        name = raw_name if isinstance(raw_name, str) and raw_name.strip() else source.stem
        payload = {key: value for key, value in data.items() if key != "__preset_name__"}
        payload = prepare(payload) if prepare is not None else payload
        if self._holds(name, payload):
            return _sanitize(name)
        name = self._free_name(name)
        self.save(name, payload)
        return _sanitize(name)

    def _holds(self, name: str, payload: Dict[str, Any]) -> bool:
        """Whether the preset stored under this name already says the same."""
        try:
            return self.exists(name) and self.load(name) == payload
        except (OSError, ValueError):
            return False

    def _free_name(self, name: str) -> str:
        if not self.exists(name):
            return name
        number = 2
        while self.exists(f"{name} {number}"):
            number += 1
        return f"{name} {number}"

    def export_package(self, name: str, destination: Path) -> Path:
        """
        將預設集連同其引用的媒體檔打包成 .zip，方便攜帶分享。
        Bundle a preset and the media files its pages picked into a portable
        .zip. Only the fields in ``_PORTABLE_MEDIA_FIELDS`` are packed, and
        their paths inside the archived preset are rewritten to
        ``media/<filename>``. The package must fit the budget import enforces
        (ArchiveBudgetError otherwise, raised before anything is written); it
        is written beside the target and then replaces it in one step.
        Raises FileNotFoundError when the preset is missing.
        """
        source = self._path_for(name)
        if not source.exists():
            raise FileNotFoundError(f"Preset not found: {name}")
        document = json.loads(source.read_text(encoding="utf-8"))
        if not isinstance(document, dict):
            raise ValueError("Preset file must contain a JSON object")
        rewritten, media_map = _bundle_media(document)
        preset_bytes = json.dumps(rewritten, indent=4).encode("utf-8")
        media_bytes = sum(Path(original).stat().st_size for original in media_map.values())
        check_archive_budget(1 + len(media_map), len(preset_bytes) + media_bytes)
        # destination is where the user pointed a native Save dialog, not remote input.
        destination = Path(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        _write_package(destination, preset_bytes, media_map)
        return destination

    def import_package(self, source: Path, prepare: Optional[Callable[[Dict[str, Any]], Dict[str, Any]]] = None) -> str:
        """
        匯入 export_package 產生的 .zip：解開媒體檔到 presets/media/<名稱>/，
        將預設集內的 media/ 路徑改寫為實際位置後存檔。對 zip-slip 具防護。
        Import a .zip produced by export_package: extract media into
        ``presets/media/<name>/``, rewrite the preset's ``media/`` paths to the
        extracted locations, and store it. Protected against zip-slip. ``prepare``
        sees the settings before anything is written, as in import_preset.
        """
        source = Path(source)
        if not source.exists() or not zipfile.is_zipfile(source):
            raise ValueError(f"Not a valid preset package: {source}")
        with zipfile.ZipFile(source, "r") as archive:
            checked_members(archive)
            media_names = [Path(item.filename).name.casefold() for item in archive.infolist()
                           if item.filename.startswith(_MEDIA_PREFIX) and not item.is_dir()]
            if len(media_names) != len(set(media_names)):
                raise ValueError("Preset package contains colliding media filenames")
            document = _read_package_preset(archive)
            document = prepare(document) if prepare is not None else document
            # A name and a media folder of its own: another preset may be using the files in an old one.
            name = self._free_name(_package_name(document, source))
            media_dir = self._free_media_dir(name)
            media_dir.mkdir(parents=True)
            try:
                _extract_media(archive, media_dir)
                _rewrite_media_paths(document, media_dir)
                payload = {key: value for key, value in document.items() if key != "__preset_name__"}
                self.save(name, payload)
            except BaseException:
                shutil.rmtree(media_dir, ignore_errors=True)
                raise
        return _sanitize(name)

    def _free_media_dir(self, name: str) -> Path:
        base, number = self._dir / "media" / _sanitize(name), 2
        folder = base
        while folder.exists():
            folder = base.with_name(f"{base.name} {number}")
            number += 1
        return folder

    @staticmethod
    def _unique_media_name(filename: str, used: set) -> str:
        """避免 zip 內媒體檔名衝突 / Disambiguate colliding media filenames."""
        taken = {name.casefold() for name in used}         # import compares this way, as Windows does
        if filename.casefold() not in taken:
            return filename
        stem, suffix = Path(filename).stem, Path(filename).suffix
        index = 1
        while f"{stem}_{index}{suffix}".casefold() in taken:
            index += 1
        return f"{stem}_{index}{suffix}"


def _bundle_media(document: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, str]]:
    """Copy the preset with its portable media paths rewritten; map archive name -> original path."""
    rewritten = copy.deepcopy(document)
    media_map: Dict[str, str] = {}
    for page, section in rewritten.items():
        if not isinstance(section, dict):
            continue
        for key in _portable_fields(page, section):
            value = section.get(key)
            if isinstance(value, str) and value and Path(value).is_file():
                archive_name = PresetRepository._unique_media_name(Path(value).name, set(media_map))
                media_map[archive_name] = value
                section[key] = f"{_MEDIA_PREFIX}{archive_name}"
    return rewritten, media_map


def _write_package(destination: Path, preset_bytes: bytes, media_map: Dict[str, str]) -> None:
    """Write the package beside the target, re-check the budget, then atomically replace the target."""
    handle, temporary_name = tempfile.mkstemp(prefix=f".{destination.name}.", suffix=".tmp", dir=destination.parent)
    os.close(handle)
    temporary = Path(temporary_name)
    try:
        with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr(_PRESET_MEMBER, preset_bytes)
            for archive_name, original in media_map.items():
                archive.write(original, f"{_MEDIA_PREFIX}{archive_name}")
        with zipfile.ZipFile(temporary) as archive:
            checked_members(archive)                  # a media file may have grown while it was packed
        os.replace(temporary, destination)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def _read_package_preset(archive: zipfile.ZipFile) -> Dict[str, Any]:
    """讀出封包裡的 preset.json；缺檔或格式不對就擲出 ValueError。"""
    try:
        raw = archive.read(_PRESET_MEMBER)
    except KeyError as error:
        raise ValueError("Package missing preset.json") from error
    document = json.loads(raw.decode("utf-8"))
    if not isinstance(document, dict):
        raise ValueError("Package preset.json must be a JSON object")
    return document


def _package_name(document: Dict[str, Any], source: Path) -> str:
    """封包裡記的名稱；沒記或是空白就用檔名。"""
    raw_name = document.get("__preset_name__")
    return raw_name if isinstance(raw_name, str) and raw_name.strip() else source.stem


def _extract_media(archive: zipfile.ZipFile, media_dir: Path) -> Dict[str, Path]:
    """
    把封包裡的媒體檔解到 media_dir。**只用檔名的最後一段**，這是對 zip-slip
    的防護：封包裡寫成 ../../ 的路徑不會逃出這個資料夾。
    Extract the package's media into media_dir. **Only the flat basename is
    ever used** - that is the zip-slip guard: an entry named ../../ cannot
    escape this directory.
    """
    extracted: Dict[str, Path] = {}
    for member in archive.namelist():
        if not member.startswith(_MEDIA_PREFIX) or member.endswith("/"):
            continue
        target = media_dir / Path(member).name
        with archive.open(member) as source_file, open(target, "wb") as target_file:
            target_file.write(source_file.read())
        extracted[member] = target
    return extracted


def _rewrite_media_paths(document: Dict[str, Any], media_dir: Path) -> None:
    """把預設集裡的 media/ 相對路徑改寫成解開後的實際位置。
    Only the portable media fields are rewritten; text that merely starts with media/ stays as it is."""
    for page, section in document.items():
        if not isinstance(section, dict):
            continue
        for key in _portable_fields(page, section):
            value = section.get(key)
            if isinstance(value, str) and value.startswith(_MEDIA_PREFIX):
                section[key] = str(media_dir / Path(value).name)
