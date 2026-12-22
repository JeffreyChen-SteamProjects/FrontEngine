"""The Settings page and the Settings menu: one set of settings, two places to change them."""
import pytest
from PySide6.QtCore import QEvent, QPointF, Qt
from PySide6.QtGui import QMouseEvent
from PySide6.QtWidgets import QApplication

from frontengine.ui.menu import settings_actions
from frontengine.ui.menu.settings_entries import GROUPS, shown
from frontengine.user_setting.preset_repository import LAST_SESSION_PRESET, PresetRepository
from frontengine.user_setting.user_setting_file import user_setting_dict


@pytest.fixture
def window(make_main_window):
    return make_main_window({"language": "English", "theme": "light"})


def _click(row):
    point = QPointF(20, 10)
    QApplication.sendEvent(row, QMouseEvent(QEvent.Type.MouseButtonRelease, point, row.mapToGlobal(point),
                                            Qt.MouseButton.LeftButton, Qt.MouseButton.NoButton,
                                            Qt.KeyboardModifier.NoModifier))


def test_the_page_lists_every_setting_with_a_note(window):
    expected = {entry.name for group in GROUPS for entry in group.entries if shown(entry)}
    rows = window.settings_page.rows
    assert set(rows) == expected
    for name, row in rows.items():
        assert row.title.text() and row.note.text(), name
        assert not row.title.text().endswith((".", "…")), name        # "Rules...": the dots are the menu's
        assert row.control.accessibleName() == row.title.text()


def test_every_setting_in_the_menu_is_the_one_on_the_page(window):
    rows = window.settings_page.rows
    for name, action in window.settings_actions.items():
        assert rows[name].action is action
        assert getattr(window, f"{name}_action") is action


def test_a_switch_turned_on_either_side_is_turned_on_the_other(window):
    page, action = window.settings_page, window.restore_session_action
    row = page.rows["restore_session"]
    row.switch.click()
    assert action.isChecked() and user_setting_dict["restore_last_session"] is True
    action.trigger()
    page.refresh()
    assert not row.switch.isChecked() and user_setting_dict["restore_last_session"] is False


def test_a_change_from_the_menu_reaches_the_page_by_itself(window):
    window.settings_page.show()
    window.theme_schedule_action.trigger()
    QApplication.processEvents()
    try:
        assert window.settings_page.rows["theme_schedule"].switch.isChecked()
    finally:
        window.theme_schedule_action.trigger()


def test_a_click_anywhere_on_a_row_turns_its_switch(window):
    row = window.settings_page.rows["restore_session"]
    _click(row)
    assert row.action.isChecked()
    _click(row)
    assert not row.action.isChecked()


def test_the_theme_and_the_language_are_chosen_here_too(window):
    theme = window.settings_page.rows["theme"].choice
    theme.setCurrentIndex(theme.findData("dark"))
    theme.activated.emit(theme.currentIndex())
    assert window.theme_actions["dark"].isChecked() and user_setting_dict["theme"] == "dark"
    language = window.settings_page.rows["language"].choice
    language.activated.emit(language.findData("Italy"))
    QApplication.processEvents()
    try:
        assert window.settings_page.rows["theme"].title.text() == "Tema"
        assert "Scuro" in [theme.itemText(index) for index in range(theme.count())]
        assert language.currentData() == "Italy"
    finally:
        window.language_actions["English"].trigger()


def test_an_entry_with_a_window_opens_it_and_shows_the_new_state(window, monkeypatch):
    opened = []

    def open_dialog(_ui, dialog):
        opened.append(dialog.__name__)
        user_setting_dict["app_profiles"] = {"code.exe": "Work"}

    monkeypatch.setattr(settings_actions, "open_dialog", open_dialog)
    row = window.settings_page.rows["app_profile"]
    assert row.state.text() == "None yet"
    row.open_button.click()
    QApplication.processEvents()
    assert opened == ["AppProfileDialog"]
    assert row.state.text() == "1 set up"


def test_the_startup_preset_is_picked_from_the_saved_ones(window):
    repository = PresetRepository()
    repository.save("Work", {})
    repository.save(LAST_SESSION_PRESET, {})
    page = window.settings_page
    page.refresh()
    choice = page.rows["startup_preset"].choice
    assert [choice.itemData(index) for index in range(choice.count())] == ["", "Work"]
    choice.activated.emit(1)
    assert user_setting_dict["startup_preset"] == "Work"
    repository.delete("Work")
    page.refresh()
    assert choice.currentData() == "Work"                 # still what is set, though its file is gone
    choice.activated.emit(0)
    assert user_setting_dict["startup_preset"] == ""


def test_the_file_kept_for_the_last_session_is_not_one_of_the_presets(tmp_path):
    repository = PresetRepository(tmp_path)
    repository.save(LAST_SESSION_PRESET, {"video": {}})
    repository.save("Work", {})
    assert repository.list_presets() == ["Work"]
    assert repository.load(LAST_SESSION_PRESET) == {"video": {}}


def test_a_setting_is_found_by_name_in_the_command_palette(window):
    action = window.action_registry.actions["setting.restore_session"]
    assert action.fallback == "Restore last session"
    window.action_registry.execute("setting.restore_session")
    assert window.restore_session_action.isChecked()
    window.action_registry.execute("setting.restore_session")


def test_the_settings_menu_stays_short(window):
    top = [action.text() for action in window.settings_menu.actions() if not action.isSeparator()]
    assert top == ["Language", "Theme", "All settings...", "Startup", "Automation", "Hotkeys and remote",
                   "Privacy and data", "Advanced"]
    window.all_settings_action.trigger()
    assert window.page_stack.currentWidget() is window.settings_page


def test_what_this_computer_cannot_do_says_so(window):
    row = window.settings_page.rows["keep_awake"]
    row.action.setEnabled(False)
    row.refresh()
    assert not row.switch.isEnabled() and row.state.text() == "Not available here"
    before = row.action.isChecked()
    _click(row)
    assert row.action.isChecked() is before
