"""The window frame: four menus, the overlay status beside them, a sidebar that fits, and the last page."""
import json

import pytest
from PySide6.QtCore import QCoreApplication, Qt
from PySide6.QtWidgets import QMenuBar, QWidget

from frontengine.ui.nav.shell import OverlayStatusBar
from frontengine.ui.nav.sidebar import (KIND_DIVIDER, KIND_PAGE, ROLE_KIND, ROW_HEIGHT, ROW_HEIGHT_MIN,
                                        NavigationSidebar)
from frontengine.ui.style.app_style import apply_app_style
from frontengine.user_setting.user_setting_file import user_setting_dict


def _settle():
    for _ in range(5):
        QCoreApplication.processEvents()


def _shown(make_main_window, settings=None, size=(1280, 800)):
    window = make_main_window({"language": "English", "theme": "light", **(settings or {})})
    apply_app_style(window, "light")
    window.resize(*size)
    window.show()
    _settle()
    return window


def test_language_lives_in_settings_and_the_manual_in_help(make_main_window):
    window = make_main_window({"language": "English"})
    assert window.settings_menu.actions()[0].menu() is window.language_menu
    assert "Online documentation" in [action.text() for action in window.help_menu.actions()]


def test_the_current_language_carries_the_tick(make_main_window):
    window = make_main_window({"language": "English"})

    def ticked():
        return [code for code, action in window.language_actions.items() if action.isChecked()]

    assert ticked() == ["English"]
    window.language_actions["Italy"].trigger()
    try:
        assert ticked() == ["Italy"]
    finally:
        window.language_actions["English"].trigger()


def test_the_command_palette_shortcut_needs_no_menu_entry(make_main_window):
    window = make_main_window({"language": "English"})
    assert window.command_palette_action in window.actions()
    assert window.command_palette_action not in window.menu_bar.actions()
    window.command_palette_action.trigger()
    assert window.command_palette.isVisible()


def test_the_overlay_status_sits_beside_the_menus(make_main_window):
    window = _shown(make_main_window)
    bar = window.overlay_status
    assert window.menu_bar.cornerWidget(Qt.Corner.TopRightCorner).isAncestorOf(bar)
    assert not bar.toggle_button.isVisible() and not bar.close_button.isVisible()    # nothing to act on
    height = window.menu_bar.height()
    overlay = QWidget()
    overlay.show()
    window.image_setting_ui.image_widget_list.append(overlay)
    try:
        bar.refresh()
        _settle()
        assert bar.close_button.isVisible() and window.menu_bar.height() == height
        assert bar.width() >= bar.sizeHint().width()         # given the room its longer text needs
    finally:
        overlay.close()
        window.image_setting_ui.image_widget_list.clear()


def test_a_system_menu_bar_leaves_the_header_a_row_of_its_own(make_main_window, monkeypatch):
    monkeypatch.setattr(QMenuBar, "isNativeMenuBar", lambda _self: True)
    window = _shown(make_main_window)
    bar = window.overlay_status
    assert window.menu_bar.cornerWidget(Qt.Corner.TopRightCorner) is None
    for part in (bar, window.brand, window.command_search_button, window.navigation.fold_button):
        assert part.isVisible()
        assert part.mapTo(window, part.rect().bottomLeft()).y() < window.page_stack.mapTo(
            window, window.page_stack.rect().topLeft()).y()


def test_a_narrow_window_shows_the_status_as_icons_that_still_have_names():
    overlay = QWidget()
    overlay.show()
    bar = OverlayStatusBar(lambda: [overlay])
    bar.refresh()
    words = bar.toggle_button.text()
    bar.set_compact(True)
    assert bar.text.text() == "1" and bar.toolTip()
    for button in (bar.toggle_button, bar.close_button):
        assert button.text() == "" and not button.icon().isNull()
        assert button.accessibleName() and button.toolTip() == button.accessibleName()
    bar.set_compact(False)
    assert bar.toggle_button.text() == words and bar.toggle_button.icon().isNull()
    overlay.close()


@pytest.mark.parametrize("size", [(1280, 800), (1280, 720), (1600, 1000)])
def test_every_page_is_in_sight_without_scrolling(make_main_window, size):
    window = _shown(make_main_window, size=size)
    assert window.sidebar.verticalScrollBar().maximum() == 0


def _long_sidebar(pages=10):
    sidebar = NavigationSidebar()
    sidebar.add_divided_group("first")
    for index in range(pages):
        sidebar.add_page(f"page_{index}", index, f"Page {index}")
    return sidebar


def test_page_rows_share_the_height_between_their_limits():
    sidebar = _long_sidebar()
    sidebar.show()

    def row_height(height):
        sidebar.resize(sidebar.width(), height)
        _settle()
        return sidebar.item(0).sizeHint().height()

    assert row_height(900) == ROW_HEIGHT
    assert ROW_HEIGHT_MIN < row_height(320) < ROW_HEIGHT
    assert row_height(100) == ROW_HEIGHT_MIN
    sidebar.close()


def test_an_unnamed_group_is_a_line_that_cannot_be_chosen_or_folded():
    sidebar = _long_sidebar(2)
    assert sidebar.item(0).data(ROLE_KIND) == KIND_PAGE           # nothing above the first group
    divider = sidebar.add_divided_group("last")
    page = sidebar.add_page("page_last", 2, "Last")
    assert divider.data(ROLE_KIND) == KIND_DIVIDER and not divider.flags() & Qt.ItemFlag.ItemIsSelectable
    sidebar.itemClicked.emit(divider)
    assert not page.isHidden() and not sidebar.has_group("last")


def test_a_group_that_no_longer_exists_is_forgotten(make_main_window):
    window = make_main_window({"language": "English", "sidebar_collapsed_groups": ["nav_group_desktop", "nav_group_work"]})
    assert window.sidebar.collapsed_groups() == ["nav_group_work"]


def test_the_window_reopens_on_the_page_it_was_left_on(make_main_window, tmp_path):
    window = make_main_window({"language": "English"})
    window.sidebar.select_page_id("tab_tools_text")
    assert user_setting_dict["last_page"] == "tab_tools_text"
    window.close()
    saved = json.loads((tmp_path / "user_setting.json").read_text(encoding="utf-8"))
    again = make_main_window(saved)
    _settle()
    assert again.page_stack.currentWidget() is again.tools_setting_ui


@pytest.mark.parametrize("stored", ["plugin:gone", 7, None, ""])
def test_a_page_that_is_gone_falls_back_to_the_usual_start(make_main_window, stored):
    window = make_main_window({"language": "English", "last_page": stored})
    _settle()
    assert window.page_stack.currentWidget() is window.pet_setting_ui
