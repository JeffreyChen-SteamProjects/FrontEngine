"""Shared content is data only: no page files, no addresses that lead out of the item."""
import json
import zipfile

import pytest
from PySide6.QtGui import QImage

from frontengine.ui.menu.preset_menu import _install_workshop_items
from frontengine.user_setting.preset_repository import PresetRepository
from frontengine.utils.workshop.workshop_cache import WorkshopCache, validate_installed
from frontengine.utils.workshop.workshop_manifest import FORMAT
from frontengine.utils.workshop.workshop_package import create_snapshot, validate_content
from frontengine.utils.workshop.workshop_safety import check_scene_addresses, is_web_address, shareable_preset

OUTSIDE = ["C:\\Users\\someone\\a.png", "c:/a.png", "\\\\server\\share\\a.png", "//server/share/a.png",
           "/\\server/a.png", " \\\\server\\a.png", "file:///C:/a.png", "FILE://server/a.png", "\\\\?\\C:\\a.png"]


@pytest.fixture
def preview(tmp_path):
    path = tmp_path / "preview.png"
    image = QImage(16, 16, QImage.Format.Format_RGB32)
    image.fill(0xffffd740)
    assert image.save(str(path))
    return path


def _item(folder, kind: str, entry: str, members: dict) -> dict:
    """An item as somebody could craft it, past the checks of the publishing side."""
    (folder / "content").mkdir(parents=True)
    with zipfile.ZipFile(folder / "content" / entry, "w") as archive:
        for name, data in members.items():
            archive.writestr(name, data if isinstance(data, (str, bytes)) else json.dumps(data))
    (folder / "workshop.json").write_text(json.dumps(
        {"format": FORMAT, "version": 1, "kind": kind, "title": "Item", "entry": f"content/{entry}"}), encoding="utf-8")
    return {"id": "456", "path": str(folder), "state": 5}


@pytest.mark.parametrize("path", OUTSIDE)
def test_every_field_loses_a_path_that_leads_out(path) -> None:
    document = {"image": {"image_path": path, "opacity": 20}, "text": {"text_file": path},
                "wallpaper": {"folders": {"0": path}, "quiet_folders": {"1": path}},
                "later_page": {"unknown_field": [path]}}
    assert shareable_preset(document) == {
        "image": {"image_path": "", "opacity": 20}, "text": {"text_file": ""},
        "wallpaper": {"folders": {"0": ""}, "quiet_folders": {"1": ""}}, "later_page": {"unknown_field": [""]}}


def test_a_home_folder_path_of_another_system_goes_too() -> None:
    document = {"video": {"video_path": "/Users/someone/a.mp4"}, "wallpaper": {"folders": {"0": "/home/someone"}}}
    assert shareable_preset(document) == {"video": {"video_path": ""}, "wallpaper": {"folders": {"0": ""}}}


def test_settings_text_and_packed_files_stay(tmp_path) -> None:
    own = tmp_path / "media" / "a.png"
    document = {"image": {"image_path": str(own)}, "gif": {"gif_image_path": "media/a.gif"},
                "text": {"text": "// notes: C:/temp", "font_family": "Arial"}, "on_screen": ["image"], "count": 3}
    assert shareable_preset(document, tmp_path) == document
    assert shareable_preset(document)["image"]["image_path"] == "", "nothing is the item's own before it is unpacked"
    beside = {"image": {"image_path": str(tmp_path / "media" / ".." / ".." / "a.png")}}
    assert shareable_preset(beside, tmp_path)["image"]["image_path"] == ""


def test_a_shared_web_page_comes_from_the_web(tmp_path) -> None:
    kept = {"web": {"url": "https://example.com/a?b=1", "open_file": False, "dashboard": "# mine\nhttp://a.example\n"}}
    assert shareable_preset(kept)["web"] == {**kept["web"], "dashboard": "# mine\nhttp://a.example"}
    typed = {"web": {"url": "example.com/a", "open_file": False, "dashboard": "localhost:3000\nyoutu.be/abc"}}
    assert shareable_preset(typed) == typed
    for url in (*OUTSIDE, "evil.example\\a", str(tmp_path / "page.html"), "media/page.html", "javascript:alert(1)", "data:text/html,x",
                "https://a.example\nfile:///C:/a.html", None):
        web = shareable_preset({"web": {"url": url, "open_file": True, "dashboard": f"https://a.example\n{url}"}}, tmp_path)["web"]
        assert web["url"] == ""
        assert web["open_file"] is False
        assert web["dashboard"].splitlines()[0] == "https://a.example"
        assert "file:" not in web["dashboard"]
    assert not is_web_address("https:\\\\server\\a")
    assert not is_web_address("https://")


@pytest.mark.parametrize("name", ["media/page.html", "media/PAGE.HTM", "media/run.exe", "media/icon.svg", "media/no_suffix",
                                  "media/a.png.lnk"])
def test_an_item_with_another_kind_of_file_is_refused(tmp_path, name) -> None:
    item = _item(tmp_path / "steam" / "456", "preset", "preset.zip", {"preset.json": {"image": {}}, name: "x"})
    cache = WorkshopCache(123, tmp_path / "cache")
    with pytest.raises(ValueError, match="cannot contain"):
        cache.stage(item)


def test_a_page_file_beside_the_package_is_refused(tmp_path) -> None:
    item = _item(tmp_path / "456", "preset", "preset.zip", {"preset.json": {"image": {}}})
    validate_content(tmp_path / "456")
    (tmp_path / "456" / "content" / "page.html").write_text("x", encoding="utf-8")
    with pytest.raises(ValueError, match="page.html"):
        validate_installed(tmp_path / "456")
    assert item["id"] == "456"


@pytest.mark.parametrize("url", ["file:///C:/a.html", "file://server/a.html", "about:blank", "", None])
def test_a_shared_scene_opens_no_page_from_a_file(tmp_path, url) -> None:
    entries = {"page": {"type": "WEB", "url": url}}
    with pytest.raises(ValueError, match="http"):
        check_scene_addresses(entries)
    _item(tmp_path / "456", "scene", "scene.fescene", {"scene.json": entries})
    with pytest.raises(ValueError, match="http"):
        validate_content(tmp_path / "456")


def test_a_shared_scene_may_show_a_web_address(tmp_path) -> None:
    _item(tmp_path / "456", "scene", "scene.fescene", {"scene.json": {"page": {"type": "WEB", "url": "https://a.example/x"}}})
    assert validate_content(tmp_path / "456")["kind"] == "scene"


def test_importing_keeps_the_packed_picture_only(tmp_path, preview) -> None:
    item = _item(tmp_path / "steam" / "456", "preset", "preset.zip", {
        "preset.json": {"__preset_name__": "Theirs", "image": {"image_path": "media/a.png"},
                        "video": {"video_path": "\\\\server\\share\\a.mp4"},
                        "web": {"url": "file:///C:/steam/456/page.html", "open_file": True}},
        "media/a.png": preview.read_bytes()})
    cache, repository = WorkshopCache(123, tmp_path / "cache"), PresetRepository(tmp_path / "presets")
    cache.import_preset(cache.stage(item), "Mine", repository)
    saved = repository.load("Mine")
    assert saved["video"]["video_path"] == ""
    assert saved["web"] == {"url": "", "open_file": False}
    with open(saved["image"]["image_path"], "rb") as picture:
        assert picture.read() == preview.read_bytes()


def test_publishing_leaves_the_authors_folders_out(tmp_path, preview) -> None:
    repository = PresetRepository(tmp_path / "presets")
    repository.save("Test", {"image": {"image_path": str(preview)}, "text": {"text_file": str(tmp_path / "now.txt")},
                             "wallpaper": {"folders": {"0": str(tmp_path)}}})
    package = repository.export_package("Test", tmp_path / "preset.zip")
    create_snapshot("preset", package, "Mine", preview, tmp_path / "snapshot")
    with zipfile.ZipFile(tmp_path / "snapshot" / "content" / "preset.zip") as archive:
        document = json.loads(archive.read("preset.json"))
        assert archive.read("media/preview.png") == preview.read_bytes()
    assert document["image"]["image_path"] == "media/preview.png"
    assert document["__preset_name__"] == "Test"
    assert document["text"]["text_file"] == ""
    assert document["wallpaper"]["folders"] == {"0": ""}


def test_publishing_a_preset_with_a_page_file_says_why(tmp_path, preview) -> None:
    page = tmp_path / "clock.html"
    page.write_text("x", encoding="utf-8")
    repository = PresetRepository(tmp_path / "presets")
    repository.save("Test", {"web": {"url": str(page), "open_file": True}})
    package = repository.export_package("Test", tmp_path / "preset.zip")
    with pytest.raises(ValueError, match="clock.html"):
        create_snapshot("preset", package, "Mine", preview, tmp_path / "snapshot")
    assert not (tmp_path / "snapshot").exists()


def test_the_offline_import_follows_the_same_rules(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    folder = tmp_path / "456"
    folder.mkdir()
    (folder / "look.json").write_text(json.dumps({"__preset_name__": "Look", "image": {"image_path": "\\\\server\\a.png"},
                                                  "web": {"url": "file:///C:/a.html", "open_file": True}}), encoding="utf-8")
    assert _install_workshop_items([{"id": "456", "kind": "preset", "title": "Look", "path": str(folder)}]) == 1
    saved = PresetRepository().load("Look")
    assert saved["image"]["image_path"] == ""
    assert saved["web"] == {"url": "", "open_file": False}
