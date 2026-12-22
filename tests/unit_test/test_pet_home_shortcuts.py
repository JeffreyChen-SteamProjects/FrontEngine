"""Stage shortcuts, the waiting list, zoom, the strip's way out of arranging and the newer-save button."""
import pytest
from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QWheelEvent
from PySide6.QtCore import QPoint

from frontengine.show.pet_game.home_service import HomeService
from frontengine.show.pet_game.home_view import ZOOMS
from frontengine.ui.page.pet_game.home_page import SHORT_STAGE_HEIGHT, STAGE_HEIGHT, UPDATE_URL, PetHomePage
from frontengine.ui.page.pet_game.home_pending import MAX_PENDING, pending
from frontengine.user_setting.pet_profiles import PetProfiles
from frontengine.utils.pet_game.catalog import builtin_catalog
from frontengine.utils.pet_game.world import World


@pytest.fixture(autouse=True)
def _settings(monkeypatch):
    from frontengine.user_setting.user_setting_file import user_setting_dict
    for key, value in (("pet_home_running", False), ("pet_home_on_desktop", True), ("folded_sections", {})):
        monkeypatch.setitem(user_setting_dict, key, value)


@pytest.fixture
def page(tmp_path, *, home_store_factory, lifetime_factory):
    lifetime_factory()
    service = HomeService(None, home_store_factory(tmp_path, builtin_catalog()), PetProfiles({}, lambda: None))
    widget = PetHomePage(service, lifetime=lifetime_factory())
    widget.resize(1200, 900)
    widget.show()
    yield widget
    widget.shutdown()
    widget.deleteLater()


def test_waiting_list_names_what_the_home_cannot_settle(page):
    page.create_home()
    world = page.service.world
    assert len(world.residents) == 1                                          # a first pet came along
    assert not any("move a pet" in text.lower() for text, _key in pending(world))
    empty = World(builtin_catalog(), "c" * 32, seed=1)
    empty.add_zone("s", 0, 0, 20)
    assert any("pet" in text.lower() for text, _key in pending(empty))        # an empty home asks for one
    world.ledger.apply("gift", "test", 500)
    world.buy("armchair", "t1")                                               # left in storage
    keys = [key for _text, key in pending(world, unread=3)]
    assert "pet_home_inbox_section" in keys
    assert "pet_home_layout_section" in keys
    assert len(pending(world, unread=3)) <= MAX_PENDING
    page.refresh()
    page.tabs.select("pet_home_residents_section")
    button, (text, key) = page.pending_bar.buttons[0], page.pending_bar.items[0]
    assert button.text() == text
    button.click()
    assert page.tabs.keys()[page.tabs.currentIndex()] == key
    assert pending(None) == []


def test_the_way_back_to_the_desktop_asks_the_window_to_step_aside(page):
    page.create_home()
    asked = []
    page.desktop_requested.connect(lambda: asked.append(True))
    page.desktop_button.click()
    assert asked


def test_zoom_widens_and_heightens_the_stage_within_its_limits(page):
    page.create_home()
    width = page.view.minimumWidth()
    page.zoom_in.click()
    assert page.view.zoom == ZOOMS[1]
    assert page.view.minimumWidth() > width
    assert page.view.height() == round(STAGE_HEIGHT * ZOOMS[1])
    for _ in range(6):
        page.view.step_zoom(1)
    assert page.view.zoom == ZOOMS[-1]
    assert not page.zoom_in.isEnabled()
    wheel = QWheelEvent(QPointF(50, 50), QPointF(50, 50), QPoint(0, 0), QPoint(0, -120),
                        Qt.MouseButton.NoButton, Qt.KeyboardModifier.ControlModifier, Qt.ScrollPhase.NoScrollPhase, False)
    page.view.wheelEvent(wheel)
    assert page.view.zoom == ZOOMS[-2]
    page.view.set_zoom(0.1)
    assert page.view.zoom == ZOOMS[0]
    assert not page.zoom_out.isEnabled()


def test_the_strip_offers_a_way_out_of_arranging(page):
    page.create_home()
    strip = page.strip_list[0]
    assert strip.done_button.isHidden()
    page.layout_panel.toggle_arrange()
    assert not strip.done_button.isHidden()
    assert strip.done_button.focusPolicy() == Qt.FocusPolicy.NoFocus
    strip.done_button.click()
    assert not page.layout_panel.arranging
    assert strip.done_button.isHidden()


def test_a_newer_save_offers_the_update(tmp_path, *, home_store_factory, lifetime_factory):
    lifetime_factory()
    (tmp_path / "pet-home.json").write_text('{"format": "frontengine.pet-home", "version": 999}', encoding="utf-8")
    service = HomeService(None, home_store_factory(tmp_path, builtin_catalog()), PetProfiles({}, lambda: None))
    page = PetHomePage(service, lifetime=lifetime_factory())
    page.show()
    try:
        assert page.load_result.status == "newer"
        assert not page.update_button.isHidden()
        assert page.create_button.isHidden()
        assert UPDATE_URL.startswith("https://")
    finally:
        page.shutdown()
        page.deleteLater()


def _settle(rounds: int = 6) -> None:
    from PySide6.QtWidgets import QApplication
    for _ in range(rounds):
        QApplication.processEvents()


@pytest.mark.parametrize("route", ["pending", "strip"])
@pytest.mark.parametrize("height", [500, 760, 900])
def test_home_navigation_links_show_their_tab(page, route, height):
    page.create_home()
    page.resize(1000, height)
    page.inbox.add_error("Navigation fixture", page.service.world.time_ms)
    page.refresh()
    _settle()
    for _ in range(2):                         # also when that tab is already the open one
        page._scroll.verticalScrollBar().setValue(0)
        if route == "pending":
            row = [key for _text, key in page.pending_bar.items].index("pet_home_inbox_section")
            page.pending_bar.buttons[row].click()
        else:
            page.strip_list[0].action_requested.emit("tab", "pet_home_inbox_section")
        _settle()
        assert page.tabs.keys()[page.tabs.currentIndex()] == "pet_home_inbox_section"
        assert not page.inbox.list.visibleRegion().isEmpty()
        assert not page.tabs.tabBar().visibleRegion().isEmpty()


@pytest.mark.parametrize("height", [723, 900])
def test_the_home_stays_in_view_whatever_a_tab_holds(page, height):
    page.create_home()
    page.dismiss_intro()
    page.report_text("")
    page.resize(956, height)
    for key in page.tabs.keys():
        page.tabs.select(key)
        _settle()
        assert page._scroll.verticalScrollBar().maximum() == 0, key           # nothing pushes the stage away
        assert page.view.visibleRegion().boundingRect().height() == page.view.height(), key


@pytest.mark.parametrize("key, last", [("pet_home_shop_section", "Buy"), ("pet_home_storage_section", "Sell one")])
def test_a_filling_list_keeps_its_buttons_in_view(page, key, last):
    from PySide6.QtWidgets import QPushButton
    page.create_home()
    page.dismiss_intro()
    page.report_text("")
    page.resize(956, 723)                      # the page at the window's default size
    page.tabs.select(key)
    _settle(12)
    area = page.tabs.currentWidget()
    button = next(button for button in area.findChildren(QPushButton) if button.text() == last)
    assert area.verticalScrollBar().maximum() == 0
    assert button.visibleRegion().boundingRect().height() == button.height()


def test_opening_a_tab_starts_at_its_top(page):
    page.create_home()
    _settle()
    page.tabs.select("pet_home_goals_section")
    _settle()
    area = page.tabs.currentWidget()
    area.verticalScrollBar().setValue(area.verticalScrollBar().maximum())
    page.tabs.select("pet_home_goals_section")
    assert area.verticalScrollBar().value() == 0


def test_the_stage_gives_a_short_window_more_room_below(page):
    page.create_home()
    assert page.view.height() == STAGE_HEIGHT
    page.resize(1000, 600)
    _settle()
    assert page.view.height() == SHORT_STAGE_HEIGHT
    page.resize(1000, 900)
    _settle()
    assert page.view.height() == STAGE_HEIGHT


def test_deferred_home_navigation_is_discarded_during_close_preparation(page):
    page.create_home()
    page.resize(1000, 400)                     # too short for the stage and a tab: the page itself scrolls
    _settle()
    bar = page._scroll.verticalScrollBar()
    bar.setValue(0)
    page._select_home_tab("pet_home_storage_section")
    page.lifetime.begin_prepare()
    try:
        _settle()
        assert bar.value() == 0
    finally:
        page.lifetime.cancel_prepare()
    _settle()
    assert bar.value() == 0
    page._select_home_tab("pet_home_storage_section")
    _settle()
    assert bar.value() > 0


def test_less_used_furniture_settings_are_folded_and_remembered(page):
    from frontengine.ui.page.layout_kit import FOLDED_KEY
    from frontengine.user_setting.user_setting_file import user_setting_dict
    page.create_home()
    panel = page.layout_panel
    assert not panel.layouts_section.expanded
    assert not panel.zones_section.expanded
    panel.layouts_section.toggle_button.click()
    assert panel.layouts_section.expanded
    assert [folded for key, folded in user_setting_dict[FOLDED_KEY].items() if key.endswith("pet_home_layouts_group")] == [False]
