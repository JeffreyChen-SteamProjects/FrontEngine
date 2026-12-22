"""Panels, sections that fold, the overlay status and a navigation that folds away."""
import pytest
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QResizeEvent
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QLabel, QLineEdit, QSpinBox, QWidget

from frontengine.ui.nav.shell import (
    NARROW_WINDOW, PANEL_WIDTH, RAIL_PANEL_WIDTH, NavigationPanel, OverlayStatusBar,
)
from frontengine.ui.nav.sidebar import KIND_PAGE, RAIL_WIDTH, ROLE_KIND, SIDEBAR_WIDTH, NavigationSidebar
from frontengine.ui.page.layout_kit import FOLDED_KEY, SHORT_PAGE, SettingPage
from frontengine.ui.style.app_style import apply_app_style
from frontengine.ui.style.panels import tone_of
from frontengine.ui.style.tokens import DARK, LIGHT
from frontengine.user_setting.user_setting_file import user_setting_dict


def _settle():
    for _ in range(4):
        QApplication.processEvents()


@pytest.fixture(autouse=True)
def _own_fold_settings():
    kept = {key: user_setting_dict.get(key) for key in (FOLDED_KEY, "sidebar_compact")}
    user_setting_dict.pop(FOLDED_KEY, None)
    yield
    for key, value in kept.items():
        if value is None:
            user_setting_dict.pop(key, None)
        else:
            user_setting_dict[key] = value


def _page(lifetime_factory, sections=3):
    page = SettingPage("tab_video_text", "page_subtitle_video", "Video", "Play", lifetime=lifetime_factory())
    made = []
    for index in range(sections):
        section = page.add_section(QLabel(f"Section {index}"))
        section.add_row("section_where", QLineEdit(str(index)), "Where")
        made.append(section)
    page.finish_body()
    return page, made


def test_the_tone_comes_from_the_window_not_from_a_panel_inside_it():
    window = QWidget()
    inner = QWidget(window)
    inner.setStyleSheet("background-color: #000000;")
    apply_app_style(window, "light")
    assert tone_of(inner) == "light"
    apply_app_style(window, "dark")
    assert tone_of(inner) == "dark"
    window.close()


def test_a_section_is_a_panel_lighter_than_the_dark_window(*, lifetime_factory):
    page, (section, *_rest) = _page(lifetime_factory)
    apply_app_style(page, "dark")
    page.resize(900, 700)
    page.show()
    _settle()
    image = page.grab().toImage()
    ratio = image.devicePixelRatio()
    spot = section.mapTo(page, section.rect().center())
    inside = image.pixelColor(round((section.mapTo(page, section.rect().topLeft()).x() + 8) * ratio),
                              round(spot.y() * ratio))
    assert inside.lightness() > QColor(DARK["window"]).lightness()
    page.close()


def _status(overlays):
    bar = OverlayStatusBar(lambda: overlays)
    bar.refresh()
    return bar


def test_the_status_bar_counts_what_is_on_screen_and_offers_the_right_action():
    shown, hidden = QWidget(), QWidget()
    shown.show()
    overlays = [shown, hidden, shown]                # listed twice by two pages: one overlay
    bar = _status(overlays)
    asked, closed = [], []
    bar.toggle_requested.connect(asked.append)
    bar.close_requested.connect(lambda: closed.append(True))
    assert (bar.visible_count, bar.hidden_count) == (1, 1)
    assert "1" in bar.text.text()
    bar.toggle_button.click()
    shown.hide()
    bar.refresh()
    hide_text = bar.toggle_button.text()
    bar.toggle_button.click()
    bar.close_button.click()
    assert asked == [True, False]
    assert closed == [True]
    overlays.clear()
    bar.refresh()
    assert not bar.toggle_button.isEnabled()
    assert not bar.close_button.isEnabled()
    assert bar.toggle_button.text() != hide_text
    for widget in (shown, hidden, bar):
        widget.close()


def test_the_status_bar_survives_a_deleted_overlay_and_only_polls_while_shown():
    from shiboken6 import delete
    gone = QWidget()
    bar = _status([gone])
    delete(gone)
    bar.refresh()
    assert (bar.visible_count, bar.hidden_count) == (0, 0)
    assert not bar._timer.isActive()
    bar.show()
    assert bar._timer.isActive()
    bar.hide()
    assert not bar._timer.isActive()
    bar.close()


def test_the_status_bar_acts_on_the_control_center(make_main_window):
    window = make_main_window({"language": "English", "theme": "light"})
    window.resize(1200, 800)
    window.show()
    _settle()
    overlay = QWidget()
    overlay.show()
    window.image_setting_ui.image_widget_list.append(overlay)
    bar = window.overlay_status
    try:
        bar.refresh()
        assert bar.visible_count == 1
        bar.toggle_button.click()
        assert not overlay.isVisible()
        assert bar.hidden_count == 1
        bar.toggle_button.click()
        assert overlay.isVisible()
        bar.close_button.click()
        assert window.image_setting_ui.image_widget_list == []
        assert bar.visible_count == 0
    finally:
        overlay.close()
    window.resize(1200, 500)
    _settle()
    assert bar.isVisible()                           # beside the menus it takes no height from the page


def test_every_section_folds_from_its_heading_and_is_remembered(*, lifetime_factory):
    page, sections = _page(lifetime_factory)
    page.resize(900, 700)
    page.show()
    _settle()
    first = sections[0]
    tall = first.height()
    QTest.mouseClick(first.title_label, Qt.MouseButton.LeftButton)
    _settle()
    assert not first.expanded
    assert not first.content.isVisible()
    assert first.height() < tall
    assert user_setting_dict[FOLDED_KEY] == {"SettingPage/tab_video_text:0": True}
    page.close()
    again, reopened = _page(lifetime_factory)
    assert [section.expanded for section in reopened] == [False, True, True]
    QTest.mouseClick(reopened[0].toggle_button, Qt.MouseButton.LeftButton)
    assert user_setting_dict[FOLDED_KEY] == {"SettingPage/tab_video_text:0": False}
    again.close()


def test_a_section_folded_by_default_stays_open_once_opened(*, lifetime_factory):
    page = SettingPage("tab_video_text", lifetime=lifetime_factory())
    page.add_section("section_options", "More", collapsed=True).toggle_button.click()
    page.close()
    again = SettingPage("tab_video_text", lifetime=lifetime_factory())
    assert again.add_section("section_options", "More", collapsed=True).expanded
    again.close()


def test_folding_a_section_leaves_other_plain_pages_alone(*, lifetime_factory):
    page, sections = _page(lifetime_factory)
    sections[0].toggle_button.click()
    page.close()
    other = SettingPage("workshop_manage", lifetime=lifetime_factory())
    assert other.add_section("section_options", "More").expanded
    other.close()


def test_the_tools_pages_less_used_sections_stay_open_once_opened(make_main_window):
    page = make_main_window().tools_setting_ui
    closed = [section for section in page._sections if not section.expanded]
    assert len(closed) == 3
    page.set_all_folded(False)
    stored = dict(user_setting_dict[FOLDED_KEY])
    again = make_main_window({FOLDED_KEY: stored}).tools_setting_ui
    assert all(section.expanded for section in again._sections)


def test_fold_all_leaves_an_always_open_section_alone(*, lifetime_factory):
    page, sections = _page(lifetime_factory, sections=4)
    sections[0].set_foldable(False)
    page.show()
    assert sections[0].toggle_button.isHidden()
    QTest.mouseClick(sections[0].title_label, Qt.MouseButton.LeftButton)
    assert sections[0].expanded
    page.fold_all_button.click()
    assert [section.expanded for section in sections] == [True, False, False, False]
    folded_text = page.fold_all_button.text()
    page.fold_all_button.click()
    assert all(section.expanded for section in sections)
    assert page.fold_all_button.text() != folded_text
    page.close()


def test_a_small_page_has_no_fold_all_and_damaged_settings_are_ignored(*, lifetime_factory):
    user_setting_dict[FOLDED_KEY] = ["not", "a", "mapping"]
    page, sections = _page(lifetime_factory, sections=2)
    assert page.fold_all_button is None
    assert all(section.expanded for section in sections)
    sections[1].toggle_button.click()
    assert user_setting_dict[FOLDED_KEY] == {"SettingPage/tab_video_text:1": True}
    page.close()


def test_a_short_page_gives_its_height_to_the_controls(*, lifetime_factory):
    page, _sections = _page(lifetime_factory)
    page.resize(800, SHORT_PAGE + 80)
    page.show()
    _settle()
    assert page.subtitle_label.isVisible()
    tall = page.banner.height()
    page.resize(800, SHORT_PAGE - 80)
    _settle()
    assert not page.subtitle_label.isVisible()
    assert page.banner.height() < tall
    page.resize(800, SHORT_PAGE + 80)
    _settle()
    assert page.subtitle_label.isVisible()
    page.close()


def test_a_page_may_call_one_of_its_fields_height(*, lifetime_factory):
    """The scene's puppet page does; resizing it must not call the field."""
    page, _sections = _page(lifetime_factory)
    page.width, page.height = QSpinBox(page), QSpinBox(page)
    page.show()
    page.resize(700, 300)
    _settle()
    assert not page.subtitle_label.isVisible()
    page.close()


def _panel():
    sidebar = NavigationSidebar()
    sidebar.add_group("nav_group_home", "Home")
    sidebar.add_page("tab_video_text", 0, "Video", icon_name="video")
    sidebar.add_page("tab_image_text", 1, "Image", icon_name="image")
    return NavigationPanel(sidebar)


def test_a_narrow_header_leaves_the_name_and_the_words_out(make_main_window):
    window = make_main_window({"language": "English", "theme": "light"})
    window.resize(1360, 760)
    window.show()
    _settle()
    assert window.brand.name.isVisible()
    assert window.command_search_button.caption.isVisible()
    window.resize(820, 600)
    _settle()
    assert not window.brand.name.isVisible()
    assert not window.command_search_button.caption.isVisible()


def test_the_sidebar_folds_to_a_rail_of_icons_with_names_as_tool_tips():
    panel = _panel()
    chosen = []
    panel.compact_changed.connect(chosen.append)
    apply_app_style(panel, "light")
    panel.resize(PANEL_WIDTH, 500)
    panel.show()
    panel.fold_button.click()
    _settle()
    assert panel.compact
    assert panel.sidebar.width() == RAIL_WIDTH
    assert panel.maximumWidth() == RAIL_PANEL_WIDTH
    for row in range(panel.sidebar.count()):
        item = panel.sidebar.item(row)
        if item.data(ROLE_KIND) == KIND_PAGE:
            assert item.toolTip() == item.text() != ""
    requested = []
    panel.sidebar.page_requested.connect(requested.append)
    panel.sidebar.select_page(1)
    assert requested == [1]
    panel.fold_button.click()
    _settle()
    assert not panel.compact
    assert panel.sidebar.width() == SIDEBAR_WIDTH
    assert chosen == [True, False]
    panel.close()


def test_the_rail_shows_every_page_and_never_folds_a_group():
    sidebar = NavigationSidebar()
    sidebar.add_group("nav_group_home", "Home")
    sidebar.add_page("tab_video_text", 0, "Video", icon_name="video")
    group = sidebar.add_group("nav_group_work", "Work")
    page = sidebar.add_page("tab_image_text", 1, "Image", icon_name="image")
    changed = []
    sidebar.collapsed_changed.connect(changed.append)
    sidebar.set_group_collapsed("nav_group_work", True)
    assert page.isHidden()
    sidebar.set_compact(True)
    assert not page.isHidden()
    sidebar.itemClicked.emit(group)
    assert not page.isHidden()
    assert changed == []
    sidebar.set_compact(False)
    assert page.isHidden()
    assert sidebar.collapsed_groups() == ["nav_group_work"]
    sidebar.set_compact(True)
    sidebar.setCurrentItem(page)                     # picked on the rail: not hidden away on opening
    sidebar.set_compact(False)
    assert not page.isHidden()
    sidebar.close()


def test_a_playing_sound_is_neither_shown_nor_hidden(make_main_window):
    from frontengine.show.sound_player.sound_player import SoundPlayer
    assert SoundPlayer.windowless
    window = make_main_window()
    sound = QWidget()
    sound.windowless = True
    window.sound_player_setting_ui.sound_widget_list.append(sound)
    bar = window.overlay_status
    bar.refresh()
    try:
        assert (bar.visible_count, bar.hidden_count) == (0, 0)
        assert not bar.toggle_button.isEnabled()
        assert bar.close_button.isEnabled()
    finally:
        sound.close()
        window.sound_player_setting_ui.sound_widget_list.clear()


def test_a_narrow_window_folds_the_sidebar_by_itself_and_gives_it_back():
    panel = _panel()
    chosen = []
    panel.compact_changed.connect(chosen.append)
    panel.set_window_width(NARROW_WINDOW - 1)
    assert panel.compact
    panel.toggle()                                   # opened by hand in a narrow window
    assert not panel.compact
    panel.set_window_width(NARROW_WINDOW - 50)       # still narrow: the hand wins
    assert not panel.compact
    panel.set_window_width(NARROW_WINDOW + 100)
    assert not panel.compact
    panel.set_window_width(NARROW_WINDOW - 1)
    assert panel.compact
    panel.set_window_width(NARROW_WINDOW + 100)
    assert not panel.compact        # none of it is the stored choice
    assert chosen == []
    panel.close()


def test_a_late_event_with_the_old_size_does_not_fold_a_wide_window(make_main_window):
    """Shown maximised, Windows sends one resize event that still carries the size from before."""
    window = make_main_window({"language": "English", "theme": "light"})
    window.resize(1200, 700)
    window.show()
    _settle()
    QApplication.sendEvent(window, QResizeEvent(QSize(NARROW_WINDOW - 60, 553), QSize(640, 480)))
    assert not window.navigation.compact


def test_the_window_remembers_the_fold_and_shrinks_past_the_open_sidebar(make_main_window):
    window = make_main_window({"language": "English", "theme": "light"})
    window.resize(1200, 700)
    window.show()
    _settle()
    assert not window.navigation.compact
    window.navigation.fold_button.click()
    assert window.navigation.compact
    assert user_setting_dict["sidebar_compact"] is True
    window.navigation.fold_button.click()
    assert user_setting_dict["sidebar_compact"] is False
    window.resize(536, 500)
    _settle()
    assert window.width() == 536
    assert window.navigation.compact
    assert user_setting_dict["sidebar_compact"] is False
    window.resize(1200, 700)
    _settle()
    assert not window.navigation.compact


def test_a_stored_fold_is_applied_at_startup(make_main_window):
    window = make_main_window({"language": "English", "theme": "light", "sidebar_compact": True})
    window.resize(1200, 700)
    window.show()
    _settle()
    assert window.navigation.compact


def test_the_selected_page_is_a_solid_block():
    panel = _panel()
    apply_app_style(panel, "light")
    panel.resize(PANEL_WIDTH, 500)
    panel.show()
    panel.sidebar.select_page(0)
    _settle()
    sidebar = panel.sidebar
    item = next(sidebar.item(row) for row in range(sidebar.count()) if sidebar.item(row).data(ROLE_KIND) == KIND_PAGE)
    rect = sidebar.visualItemRect(item)
    image = sidebar.viewport().grab().toImage()
    ratio = image.devicePixelRatio()
    pixel = image.pixelColor(round((rect.right() - 20) * ratio), round(rect.center().y() * ratio))
    assert pixel.name() == QColor(LIGHT["selected"]).name()
    panel.close()


def test_the_heading_chevron_sits_at_the_right_edge(*, lifetime_factory):
    page, (section, *_rest) = _page(lifetime_factory)
    page.resize(900, 700)
    page.show()
    _settle()
    right = section.toggle_button.geometry().right()
    assert section.width() - right <= 30
    assert section.toggle_button.y() == section.title_label.y()
    page.close()
