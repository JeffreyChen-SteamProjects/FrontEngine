"""A preset or scene from somebody else asks before it makes this computer sign in to another one."""
import json
import zipfile

import pytest
from PySide6.QtWidgets import QFileDialog, QMessageBox, QWidget

from frontengine.ui.menu import preset_menu
from frontengine.ui.page.scene_setting import scene_manager
from frontengine.user_setting.preset_repository import PresetRepository
from frontengine.utils.workshop.workshop_safety import other_computers


@pytest.mark.parametrize("address, name", [
    (r"\\nas\film\a.mp4", "nas"), ("//nas/film/a.mp4", "nas"), (r" \/nas\film", "nas"), (r"\\?\UNC\nas\film\a.mp4", "nas"),
    (r"\\host@SSL\DavWWWRoot\a.png", "host@SSL"), ("file://nas/film/a.html", "nas"), ("FILE:////nas/film/a.html", "nas"),
    ("https://example.com\n//nas/page.html", "nas"),
    (r"C:\film\a.mp4", None), (r"\\?\C:\film\a.mp4", None), ("/home/me/a.mp4", None), ("media/a.mp4", None), ("", None),
    ("file:///C:/a.html", None), ("file:///home/me/a.html", None), ("file://localhost/C:/a.html", None),
    ("https://example.com//a", None)])
def test_the_computer_is_read_from_every_way_to_write_it(address, name) -> None:
    assert other_computers({"page": {"field": [address]}}) == ([name] if name else [])


def test_names_are_listed_once_and_shown_text_is_not_a_path() -> None:
    document = {"wallpaper": {"folders": {"screen": r"\\b\x"}}, "video": {"video_path": r"\\A\y"}, "image": {"image_path": "//b/z"},
                "text": {"text": r"\\not\a path"}}
    assert other_computers(document) == ["A", "b"]


@pytest.fixture
def answers(monkeypatch, tmp_path):
    """The dialogs without windows: what was asked, and the answer to give."""
    said = {"asked": [], "answer": False, "told": [], "source": ""}

    def answer(box) -> None:
        assert box.defaultButton() == box.escapeButton() != box.buttons()[0]
        said["asked"].append(box.text())
        box.buttons()[0 if said["answer"] else 1].click()
    monkeypatch.setattr(QMessageBox, "exec", answer)
    monkeypatch.setattr(QMessageBox, "information", lambda _parent, _title, text: said["told"].append(text))
    monkeypatch.setattr(QFileDialog, "getOpenFileName", lambda *_args, **_kwargs: (said["source"], ""))
    monkeypatch.setattr(preset_menu, "PresetRepository", lambda: PresetRepository(tmp_path / "presets"))
    return said


def _source(folder, kind: str, video: str):
    preset = json.dumps({"__preset_name__": "Given", "video": {"video_path": video}})
    if kind == "json":
        source = folder / "given.json"
        source.write_text(preset, encoding="utf-8")
    else:
        source = folder / "given.zip"
        with zipfile.ZipFile(source, "w") as archive:
            archive.writestr("preset.json", preset)
    return source


@pytest.mark.parametrize("kind, action", [("json", preset_menu._import_action), ("zip", preset_menu._import_package_action)])
def test_an_import_waits_for_a_yes(kind, action, answers, tmp_path) -> None:
    repository = PresetRepository(tmp_path / "presets")
    answers["source"] = str(_source(tmp_path, kind, r"\\nas\film\a.mp4"))
    action(None)()
    assert "nas" in answers["asked"][0]
    assert repository.list_presets() == []
    assert answers["told"] == []
    assert not (tmp_path / "presets" / "media").exists()
    answers["answer"] = True
    action(None)()
    assert repository.load("Given")["video"]["video_path"] == r"\\nas\film\a.mp4"
    assert len(answers["told"]) == 1


@pytest.mark.parametrize("kind, action", [("json", preset_menu._import_action), ("zip", preset_menu._import_package_action)])
def test_a_preset_of_this_computer_is_not_asked_about(kind, action, answers, tmp_path) -> None:
    answers["source"] = str(_source(tmp_path, kind, r"C:\film\a.mp4"))
    action(None)()
    assert answers["asked"] == []
    assert PresetRepository(tmp_path / "presets").list_presets() == ["Given"]


class _Actions:
    def __init__(self) -> None:
        self.requested = []
        self.finished = self

    def connect(self, _callback) -> None:
        """The answer of the reader is not part of this test."""

    def request(self, value: str, load_only: bool = False) -> "_Actions":
        self.requested.append((json.loads(value)["path"], load_only))
        return self


@pytest.mark.parametrize("path, answer, opened", [
    (r"\\nas\a.png", False, False), (r"\\nas\a.png", True, True),
    ("a.png", None, True)])
def test_a_scene_file_is_read_after_the_answer(path, answer, opened, answers, tmp_path, monkeypatch) -> None:
    source = tmp_path / "scene.json"
    source.write_text(json.dumps({"one": {"type": "IMAGE", "file_path": path}}), encoding="utf-8-sig")
    answers["answer"] = answer
    monkeypatch.setattr(scene_manager, "choose_scene_file", lambda _parent: str(source))
    page = QWidget()
    page.actions = _Actions()
    page._computers_in, page._scene_read = scene_manager.SceneManagerUI._computers_in, None
    scene_manager.SceneManagerUI.update_scene_json(page)
    assert page.actions.requested == ([(str(source), True)] if opened else [])
    assert len(answers["asked"]) == (0 if answer is None else 1)


@pytest.mark.parametrize("content", [b"not json", b"\xff\xfe\x00", b"[" * 200000], ids=["words", "bytes", "nested"])
def test_an_unreadable_scene_file_is_left_to_the_reader(content, tmp_path) -> None:
    source = tmp_path / "scene.json"
    source.write_bytes(content)
    assert scene_manager.SceneManagerUI._computers_in(source) == []
    assert scene_manager.SceneManagerUI._computers_in(tmp_path / "missing.json") == []
