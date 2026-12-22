from copy import deepcopy
from math import isfinite
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from frontengine.utils.exception.exceptions import FrontEngineJsonFileException
from frontengine.utils.json.json_repository import JsonRepository
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.preset_schedule.preset_schedule_service import DEFAULT_PRESET_SCHEDULE
from frontengine.utils.theme_schedule.theme_schedule_service import DEFAULT_THEME_SCHEDULE

# 預設全域快速鍵：動作名稱 -> pynput 組合字串
# Default global hotkeys: action name -> pynput combo string
default_hotkeys: Dict[str, str] = {
    "close_all": "<ctrl>+<shift>+<f12>",
    "hide_all": "<ctrl>+<shift>+<f11>",
    "show_all": "<ctrl>+<shift>+<f10>",
    "mute_all": "<ctrl>+<shift>+<f9>",
    "opacity_up": "<ctrl>+<shift>+<up>",
    "opacity_down": "<ctrl>+<shift>+<down>",
    "dashboard_next": "<ctrl>+<shift>+<right>",
    "toggle_lock": "<ctrl>+<shift>+l",
    "show_shortcuts": "<ctrl>+<shift>+<f8>",
    "toggle_freeze": "<ctrl>+<shift>+<f7>",
    # 媒體控制。鍵盤上本來就有媒體鍵的人不需要這些，但綁定存在才輪得到
    # 手機遙控與 MIDI 用同一組動作名稱。
    # Media transport. Anyone with media keys on their keyboard does not need
    # these, but the bindings have to exist for the phone remote and MIDI to
    # reach the same action names.
    "media_play_pause": "<ctrl>+<shift>+<f6>",
    "media_next": "<ctrl>+<shift>+<f5>",
    "media_previous": "<ctrl>+<shift>+<f4>",
    # 把前景視窗搬到下一個螢幕。Windows 內建的 Win+Shift+方向鍵只會整個貼過去，
    # 這個保留視窗原本的相對位置與大小。
    # Move the foreground window to the next screen. Windows' own
    # Win+Shift+Arrow snaps it across; this keeps its proportions.
    "move_window_next_monitor": "<ctrl>+<shift>+<f3>",
}

_DEFAULT_SETTINGS: Dict[str, Any] = {
    "language": "English",
    "theme": "system",
    "hotkeys": dict(default_hotkeys),
    # 啟動時自動套用的預設集名稱（空字串表示停用）
    # Preset auto-applied on launch (empty string disables it)
    "startup_preset": "",
    "last_page": "",
    # [category, path] of the files shown last, newest first, for the Start page
    "recent_media": [],
    "command_palette": {"favorites": [], "recent": []},
    # 偵測到全螢幕程式時自動隱藏覆蓋層
    # Auto-hide overlays while a fullscreen app is running
    "smart_pause": True,
    # 依時間自動切換日/夜主題
    # Auto-switch day/night theme by time of day
    "theme_schedule": dict(DEFAULT_THEME_SCHEDULE),
    # 每天在指定時間自動套用預設集
    # Auto-apply a preset at a configured time each day
    "preset_schedule": dict(DEFAULT_PRESET_SCHEDULE),
    # 使用者拖曳過的覆蓋層位置：類別名稱 -> [x, y, 寬, 高]
    # Overlay positions the user dragged into place: class name -> [x, y, w, h]
    "overlay_geometry": {},
    "monitor_profiles_auto": False,
    # 啟動時還原上次的頁面設定
    # Restore the previous session's page settings on launch
    "restore_last_session": False,
    # 智慧暫停規則：{"fullscreen": bool, "battery": bool, "apps": [程式名稱]}
    # Smart-pause rules: which conditions stand the overlays down.
    "smart_pause_rules": {"fullscreen": True, "battery": False, "apps": []},
    # 前景程式對應的預設集：{程式名稱: 預設集名稱}
    # Per-app profiles: {app name: preset name}
    "app_profiles": {},
    # 自訂提醒：[{"label", "kind": "every"/"at", "minutes"/"at", "enabled"}]
    # Custom reminders, shown as a toast when they come due.
    "reminders": [],
    # 條件式規則：[{"label", "enabled", "when": {...}, "action", "value"}]
    # 「當 <條件> 成立時，做 <動作>」，補既有四套排程之間的組合。
    # Conditional rules: "when <conditions> hold, do <action>", filling the gaps
    # between the four single-condition schedulers.
    "overlay_rules": [],
    # 便利貼內容與位置，以及要不要在啟動時開回來
    # Sticky note contents and positions, and whether to reopen them on launch.
    "sticky_notes": [],
    "sticky_notes_restore": False,
    # 看板模式：依序輪播預設集（預設關閉）
    # Signage mode: rotate through presets; off by default.
    "signage": {"enabled": False, "presets": [], "interval_minutes": 5, "hide_window": True},
    # 手機遙控（會開一個本機網路埠，預設關閉）與 MIDI 綁定
    # The phone remote opens a local network port and is off by default;
    # plus the MIDI control bindings.
    "phone_remote": {"enabled": False},
    "midi_bindings": {},
    "midi_device": 0,
    # 分享畫面時自動把覆蓋層藏出擷取結果（預設關閉）
    # Hide overlays from the capture while sharing; off by default.
    "screen_share_privacy": {"enabled": False, "apps": []},
    # 使用時間統計（只寫本機檔案、預設關閉）
    # Usage tracking: local file only, off by default.
    "usage_tracking": False,
    # 剪貼簿歷史（預設關閉；未開啟保存時只留在記憶體）
    # Clipboard history: off by default, memory only unless saving is on.
    "clipboard_history": False,
    "clipboard_persist": False,
    "clipboard_entries": [],
    "clipboard_limit": 50,
    "image_clipboard_history": {"enabled": False, "persistent": False, "limit": 50, "capacity_mib": 64},
    "capture_history": {"enabled": False, "persistent": False, "limit": 50, "capacity_mib": 64},
    # 已儲存的視窗版面：名稱 -> [{title, x, y, width, height}]
    # Saved window layouts: name -> [{title, x, y, width, height}]
    "window_layouts": {},
    # 是否同意把擷取畫面送到 Anthropic 讀取文字（預設不同意）
    # Consent to send captures to Anthropic for reading text (off by default).
    "screen_text_consent": False,
    # 覆蓋層畫質檔位：high / balanced / saver
    # Overlay quality tier: high / balanced / saver.
    "quality_tier": "high",
    "low_power": False,
    # 是否載入 plugins/ 資料夾裡的外掛（外掛與本程式同權限，預設關閉）
    # Load plugins from plugins/? They run with our privileges, so: off by default.
    "load_plugins": False,
    # 桌面寵物心情值（0~100），跨工作階段保存
    # Desktop pet mood (0..100), persisted across sessions
    "pet_mood": 60,
    # 桌面寵物飽足值（0~100）
    # Desktop pet fullness (0..100)
    "pet_hunger": 70,
    # 桌面寵物親密度（累積互動）
    # Desktop pet affection (accumulated interactions)
    "pet_affection": 0,
    # 桌面寵物場景時間軸：[{"at": 秒, "say"/"sleep"/"feed"/"behaviour": ...}, ...]
    # Desktop pet scene timeline of scheduled actions
    "pet_timeline": [],
    # Whether the pet home was running when FrontEngine last closed
    "pet_home_running": False,
    # Desktop pets come back on the next start (see user_setting/desktop_pets.py)
    "pet_desktop_return": True,
    "pet_desktop_pets": [],
}


def default_settings() -> Dict[str, Any]:
    """Return independent defaults without copying another live session's edits."""
    return deepcopy(_DEFAULT_SETTINGS)


user_setting_dict: Dict[str, Any] = default_settings()


def write_user_setting() -> Path:
    from frontengine.user_setting.default_storage import default_storage
    return default_storage().save_settings()


_ABSENT = object()
# Grants are tied to this machine; clipboard history is whatever was copied, passwords included.
_NOT_SHARED = frozenset({"plugin_grants", "clipboard_entries"})


def replace_setting(settings: Dict[str, Any], key: str, value: Any,
                    write: Callable[[], Any]) -> None:
    """Store one entry and save it; if saving fails, put back the previous entry.

    Services read the live dictionary, so leaving the new value in place after a
    failed write would apply settings that are not on disk. A missing entry is
    removed again rather than restored as None. The write error is re-raised.
    """
    previous = settings.get(key, _ABSENT)
    settings[key] = value
    try:
        write()
    except BaseException:
        if previous is _ABSENT:
            settings.pop(key, None)
        else:
            settings[key] = previous
        raise


def read_user_setting() -> Path:
    """Return the owned initial load without rebinding a live settings dictionary."""
    from frontengine.user_setting.default_storage import default_storage
    from frontengine.user_setting.storage_session import SETTINGS_NAME
    storage = default_storage()
    with storage._operation():
        return storage._checked_path(SETTINGS_NAME)


def is_stored(key: str) -> bool:
    """Check whether the key exists on disk under the current directory owner."""
    from frontengine.user_setting.default_storage import default_storage
    from frontengine.user_setting.storage_session import SETTINGS_NAME
    storage = default_storage()
    with storage._settings_transaction():
        try:
            data = JsonRepository(storage._checked_path(SETTINGS_NAME)).load()
        except FrontEngineJsonFileException:
            return False               # damaged: the app runs on the defaults
        return isinstance(data, dict) and key in data


def checked_settings(data: Dict[str, Any]) -> Dict[str, Any]:
    """The entries of a settings document that have the type their setting has.

    A hand-edited or foreign file must not stop the app from starting; entries this version does not
    know are kept, since a newer one may."""
    checked = {}
    for key, value in data.items():
        if key in _DEFAULT_SETTINGS and not _same_kind(value, _DEFAULT_SETTINGS[key]):
            front_engine_logger.warning(f"[UserSetting] ignored {key}: {type(value).__name__}")
            continue
        checked[key] = value
    return checked


def _same_kind(value: Any, default: Any) -> bool:
    if default is None:
        return True
    if isinstance(default, bool):
        return isinstance(value, bool)
    if isinstance(default, (int, float)):
        return isinstance(value, (int, float)) and not isinstance(value, bool) and isfinite(value)
    return isinstance(value, type(default))


def export_user_setting(destination: Path) -> Path:
    """Export current settings without credentials, copied text or managed-file collisions."""
    from frontengine.user_setting.default_storage import default_storage
    from frontengine.user_setting.storage_session import checked_export_destination
    storage = default_storage()
    with storage._settings_transaction():
        destination = checked_export_destination(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        data = {key: value for key, value in storage.settings.items() if key not in _NOT_SHARED}
        return JsonRepository(destination).save(data)


def import_user_setting(source: Path) -> None:
    """Merge an imported object atomically, retaining memory on save failure."""
    from frontengine.user_setting.default_storage import default_storage
    storage = default_storage()
    with storage._settings_transaction():
        repo = JsonRepository(Path(source))
        if not repo.exists():
            raise FileNotFoundError(f"File not found: {source}")
        data = repo.load()
        if not isinstance(data, dict):
            raise ValueError("Settings file must contain a JSON object")
        previous = dict(storage.settings)
        imported = {key: value for key, value in checked_settings(data).items() if key not in _NOT_SHARED}
        storage.settings.update(imported)
        try:
            storage.save_settings()
        except Exception:
            storage.settings.clear()
            storage.settings.update(previous)
            raise
        storage.imported_keys.update(imported)


def import_waits_for_restart(key: str) -> bool:
    """Whether this entry was imported and the pages still show what was there before.

    Closing writes what is on screen back; doing that now would undo the import the user was told
    to restart for."""
    from frontengine.user_setting.default_storage import default_storage
    return key in default_storage().imported_keys


def save_overlay_geometry(kind: str, x: int, y: int, width: int, height: int) -> None:
    """記住某類覆蓋層被拖曳到的位置與大小 / Remember where an overlay was dragged."""
    geometry = user_setting_dict.get("overlay_geometry")
    if not isinstance(geometry, dict):
        geometry = {}
        user_setting_dict["overlay_geometry"] = geometry
    geometry[str(kind)] = [int(x), int(y), int(width), int(height)]


def get_overlay_geometry(kind: str) -> Optional[List[int]]:
    """回傳該類覆蓋層記住的 [x, y, 寬, 高]；沒有或格式錯誤回傳 None。"""
    geometry = user_setting_dict.get("overlay_geometry")
    if not isinstance(geometry, dict):
        return None
    values = geometry.get(str(kind))
    if not isinstance(values, (list, tuple)) or len(values) != 4:
        return None
    try:
        return [int(value) for value in values]
    except (TypeError, ValueError):
        return None


def clear_overlay_geometry() -> None:
    """忘掉所有記住的覆蓋層位置，讓它們回到各自預設的顯示方式。"""
    user_setting_dict["overlay_geometry"] = {}


def get_hotkey_bindings() -> Dict[str, str]:
    """
    回傳「pynput 組合字串 -> 動作名稱」的對應，供 HotkeyService 使用。
    合併內建預設與使用者設定，並忽略型別錯誤的項目，避免手動編輯過的
    user_setting.json 造成崩潰。
    Return a ``combo -> action`` mapping for HotkeyService. Merges built-in
    defaults with user settings and skips malformed entries so a hand-edited
    user_setting.json cannot crash startup.
    """
    # Invert to combo -> action (HotkeyService keys on the combo).
    bindings: Dict[str, str] = {}
    for action, combo in get_hotkey_action_map().items():
        bindings[combo] = action
    return bindings


def get_hotkey_action_map() -> Dict[str, str]:
    """
    回傳「動作名稱 -> 組合鍵」對應，合併內建預設與使用者設定（忽略型別錯誤）。
    Return an ``action -> combo`` map, merging built-in defaults with user
    settings (skipping malformed entries).
    """
    merged: Dict[str, str] = dict(default_hotkeys)
    user_hotkeys = user_setting_dict.get("hotkeys")
    if isinstance(user_hotkeys, dict):
        for action, combo in user_hotkeys.items():
            if not isinstance(action, str) or not isinstance(combo, str):
                continue
            if combo.strip():
                merged[action] = combo.strip()
            else:
                # 明確存成空字串＝使用者把那個欄位清空，也就是要解除綁定。
                # 當成「沒設定」而沿用內建預設，等於那個快速鍵永遠拿不掉。
                # An explicit empty string means the user cleared that field, i.e.
                # unbind. Reading it as "unset" and falling back to the built-in
                # default made the shortcut impossible to get rid of.
                merged.pop(action, None)
    return merged


def get_recent_files(category: str) -> List[str]:
    """回傳某分類最近使用的檔案路徑（最新在前）。型別錯誤的項目會被略過。"""
    recents = user_setting_dict.get("recent_files")
    if not isinstance(recents, dict):
        return []
    entries = recents.get(category)
    if not isinstance(entries, list):
        return []
    return [path for path in entries if isinstance(path, str) and path]


def add_recent_file(category: str, path: str, limit: int = 10) -> None:
    """
    將 path 記錄到某分類最近使用清單的最前面（去重、截斷至 limit）。
    Record `path` at the front of a category's recent list (deduped, capped).
    """
    if not isinstance(path, str) or not path:
        return
    recents = user_setting_dict.get("recent_files")
    if not isinstance(recents, dict):
        recents = {}
        user_setting_dict["recent_files"] = recents
    entries = [p for p in get_recent_files(category) if p != path]
    entries.insert(0, path)
    recents[category] = entries[: max(1, int(limit))]
    latest = [entry for entry in get_recent_media() if entry != (category, path)]
    user_setting_dict["recent_media"] = [[category, path]] + [list(entry) for entry in latest[:RECENT_MEDIA_KEPT - 1]]


RECENT_MEDIA_KEPT = 20


def get_recent_media() -> List[Tuple[str, str]]:
    """``(category, path)`` across every category, newest first; malformed entries are skipped.

    Files remembered before this list existed follow, each category's newest first."""
    stored = user_setting_dict.get("recent_media")
    found = [(entry[0], entry[1]) for entry in (stored if isinstance(stored, list) else [])
             if isinstance(entry, (list, tuple)) and len(entry) == 2
             and all(isinstance(part, str) and part for part in entry)]
    recents = user_setting_dict.get("recent_files")
    for category in recents if isinstance(recents, dict) else ():
        found += [(category, path) for path in get_recent_files(category) if (category, path) not in found]
    return found
