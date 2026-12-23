"""Yes and No, OK and the menu of a text field speak the language of the interface."""
from pathlib import Path

import pytest
from PySide6.QtCore import QLibraryInfo
from PySide6.QtWidgets import QLineEdit, QMessageBox

from frontengine.utils.multi_language.language_wrapper import language_wrapper
from frontengine.utils.multi_language.qt_texts import QT_LANGUAGES, QtTexts, qt_texts


@pytest.fixture
def texts():
    before = language_wrapper.language
    language_wrapper.reset_language("English")
    qt_texts.apply()                         # a main window of an earlier test may have left one
    made = QtTexts()
    yield made
    language_wrapper.reset_language("English")
    made.apply()
    language_wrapper.reset_language(before)


def _buttons() -> list:
    choices = QMessageBox.StandardButton
    box = QMessageBox(QMessageBox.Icon.Question, "x", "y", choices.Yes | choices.No | choices.Cancel)
    words = [box.button(choice).text().replace("&", "") for choice in (choices.Yes, choices.No, choices.Cancel)]
    box.deleteLater()
    return words


def test_every_language_but_english_has_one() -> None:
    assert set(QT_LANGUAGES) == set(language_wrapper.choose_language_dict) - {"English"}
    folder = Path(QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath))
    assert [code for code in QT_LANGUAGES.values() if not (folder / f"qtbase_{code}.qm").is_file()] == []


def test_the_buttons_follow_the_language(texts) -> None:
    language_wrapper.reset_language("Deutsch")
    texts.start()
    assert _buttons() == ["Ja", "Nein", "Abbrechen"]
    language_wrapper.reset_language("France")
    texts.apply()
    assert _buttons() == ["Oui", "Non", "Annuler"]
    field = QLineEdit("a")
    assert any("Copier" in action.text().replace("&", "") for action in field.createStandardContextMenu().actions())
    language_wrapper.reset_language("English")
    texts.apply()
    assert _buttons() == ["Yes", "No", "Cancel"]


def test_nothing_changes_inside_another_program(texts) -> None:
    language_wrapper.reset_language("Deutsch")
    texts.apply()
    assert _buttons() == ["Yes", "No", "Cancel"]


def test_a_missing_translation_leaves_english(texts, monkeypatch, tmp_path) -> None:
    monkeypatch.setattr(QLibraryInfo, "path", lambda _place: str(tmp_path))
    language_wrapper.reset_language("Italy")
    texts.start()
    assert _buttons() == ["Yes", "No", "Cancel"]
