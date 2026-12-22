"""Every furniture piece, item and job the home lists has a picture."""
import pytest

from frontengine.show.pet_game.furniture_art import ITEM_FOLDER, item_picture
from frontengine.show.pet_game.home_service import HomeService
from frontengine.ui.page.pet_game import home_pending
from frontengine.ui.page.pet_game.home_page import PetHomePage
from frontengine.ui.page.pet_game.home_things import RECIPE_ICONS, ROLE_KEY, ThingGrid, thing_icon, thing_pixmap
from frontengine.user_setting.pet_profiles import PetProfiles
from frontengine.utils.pet_game import simulation
from frontengine.utils.pet_game.catalog import FURNITURE_PREFIX, builtin_catalog

CATALOG = builtin_catalog()


def _painted(pixmap) -> int:
    image = pixmap.toImage()
    return sum(1 for x in range(0, image.width(), 4) for y in range(0, image.height(), 4)
               if image.pixelColor(x, y).alpha() > 0)


def test_every_item_and_job_has_a_picture():
    for identifier in CATALOG.items:
        assert item_picture(identifier) is not None, identifier
        assert _painted(thing_pixmap(identifier)) > 20, identifier
    for recipe in CATALOG.recipes:
        assert recipe in RECIPE_ICONS, recipe
        assert _painted(thing_pixmap("recipe:" + recipe)) > 20, recipe
    for identifier in CATALOG.furniture:
        assert _painted(thing_pixmap(FURNITURE_PREFIX + identifier)) > 20, identifier
    assert item_picture("coin") is not None


def test_item_names_cannot_reach_outside_the_icon_folder():
    assert item_picture("../furniture/warm_home/bed_basic") is None
    assert item_picture("nothing") is None
    assert all(path.parent == ITEM_FOLDER for path in ITEM_FOLDER.glob("*.png"))


def test_grid_keeps_the_selection_when_refilled():
    grid = ThingGrid()
    grid.set_things([("a", thing_icon("wood"), "Wood"), ("b", thing_icon("toy"), "Toy")])
    assert grid.select_key("b")
    grid.set_things([("a", thing_icon("wood"), "Wood × 2"), ("b", thing_icon("toy"), "Toy")])
    assert grid.current_key() == "b"
    assert grid.item(0).text() == "Wood × 2"
    grid.set_things([("c", thing_icon("herb"), "Herbs"), ("b", thing_icon("toy"), "Toy")])
    assert grid.current_key() == "b"
    assert not grid.select_key("missing")


def test_grid_refreshes_icon_and_tooltip_without_losing_selection():
    from PySide6.QtGui import QColor, QIcon, QPixmap

    grid = ThingGrid()
    first, second = QPixmap(8, 8), QPixmap(8, 8)
    first.fill(QColor('red'))
    second.fill(QColor('blue'))
    grid.set_things([('bed', QIcon(first), 'Bed × 1')])
    grid.select_key('bed')
    grid.set_things([('bed', QIcon(second), 'Bed × 2')])
    assert grid.current_key() == 'bed'
    assert grid.item(0).icon().pixmap(8, 8).toImage().pixelColor(4, 4) == QColor('blue')
    assert grid.item(0).toolTip() == 'Bed × 2'


@pytest.mark.parametrize('font_size', [14, 20, 24])
def test_grid_reserves_name_and_caption_space_after_styling(font_size, _qt_application):
    from PySide6.QtCore import QRect, Qt
    from PySide6.QtWidgets import QStyle, QStyleOptionViewItem
    from frontengine.ui.style.app_style import build_stylesheet

    grid = ThingGrid(rows=2)
    grid.resize(450, grid.height())
    things = [('long', thing_icon('wood'), 'A very long furniture name with many words — 120 coins'),
              ('short', thing_icon('toy'), 'Toy')] + [
                  (f'other-{number}', thing_icon('wood'), 'Wood') for number in range(6)]
    grid.set_things(things)
    grid.select_key('long')
    grid.setStyleSheet(build_stylesheet('light') + f'QWidget {{ font-size: {font_size}px; }}')
    grid.show()
    _qt_application.processEvents()
    try:
        for entries in (things, [('long', thing_icon('wood'), things[0][2].replace('120', '90')),
                                *things[1:]], [*things[1:], things[0]]):
            grid.set_things(entries)
            grid.doItemsLayout()
            assert grid.current_key() == 'long'
            index = grid.model().index(grid.currentRow(), 0)
            option = QStyleOptionViewItem()
            grid.initViewItemOption(option)
            grid.itemDelegate().initStyleOption(option, index)
            option.rect = grid.visualRect(index)
            text_rect = grid.style().subElementRect(QStyle.SubElement.SE_ItemViewItemText, option, grid)
            flags = Qt.TextFlag.TextWordWrap if grid.wordWrap() else Qt.TextFlag(0)
            required = option.fontMetrics.boundingRect(
                QRect(0, 0, text_rect.width(), 10000), int(flags), option.text)
            assert text_rect.height() >= required.height(), (text_rect, required, option.text)
            caption = grid.currentItem().text().split('\n')[1]
            assert text_rect.width() >= option.fontMetrics.horizontalAdvance(caption)
            grid.scrollToTop()
            rectangles = [grid.visualRect(grid.model().index(row, 0)) for row in range(grid.count())]
            row_tops = sorted({rectangle.top() for rectangle in rectangles})
            assert len(row_tops) >= 2
            second_row = [rectangle for rectangle in rectangles if rectangle.top() == row_tops[1]]
            assert all(grid.viewport().rect().contains(rectangle) for rectangle in second_row)
    finally:
        grid.close()


@pytest.fixture
def page(tmp_path, monkeypatch, *, home_store_factory, lifetime_factory):
    from frontengine.user_setting.user_setting_file import user_setting_dict
    lifetime_factory()
    monkeypatch.setitem(user_setting_dict, "pet_home_running", False)
    service = HomeService(None, home_store_factory(tmp_path, builtin_catalog()), PetProfiles({}, lambda: None))
    widget = PetHomePage(service, lifetime=lifetime_factory())
    widget.create_home()
    yield widget
    widget.shutdown()
    widget.deleteLater()


def test_shop_backpack_and_storage_are_pictures(page):
    world = page.service.world
    world.ledger.apply("gift", "test", 200, {"herb": 2, "wood": 1})
    page.refresh()
    shop_keys = [page.shop.items.item(row).data(ROLE_KEY) for row in range(page.shop.items.count())]
    assert "wood" in shop_keys
    assert all(key.startswith(FURNITURE_PREFIX) or key in CATALOG.items for key in shop_keys)
    for grid in (page.shop.items, page.storage.list):
        assert grid.count()
        assert all(not grid.item(row).icon().isNull() for row in range(grid.count()))
    bed = next(piece.identifier for piece in world.furniture.values() if piece.definition == "bed_basic")
    page.service.run(lambda w: w.store(bed))
    page.refresh()
    assert page.layout_panel.storage.count() == 1
    assert not page.layout_panel.storage.item(0).icon().isNull()
    page.layout_panel.place()                                   # back into a free spot by itself
    assert world.stored("bed_basic") == 0


def _show(widget, width: int, height: int = 400) -> None:
    from PySide6.QtWidgets import QApplication
    widget.resize(width, height)
    widget.show()
    for _ in range(4):
        QApplication.processEvents()


def test_grid_is_as_high_as_its_rows_and_says_when_it_is_empty(_qt_application):
    from frontengine.ui.page.pet_game.home_things import EMPTY_HEIGHT
    capped, whole = ThingGrid(rows=2, empty=("pet_home_storage_empty", "Nothing")), ThingGrid(rows=None)
    things = [(str(number), thing_icon("wood"), "Wood") for number in range(12)]
    try:
        for grid in (capped, whole):
            assert grid.height() == EMPTY_HEIGHT
            grid.set_things(things[:1])
            _show(grid, 420)
            one_row = grid.height()
            grid.set_things(things)
            assert grid.height() > one_row
        assert whole.height() > capped.height()              # four rows of three against two
        assert whole.verticalScrollBar().maximum() == 0      # nothing is left to scroll inside it
        capped.set_things([])
        assert capped.height() == EMPTY_HEIGHT
    finally:
        for grid in (capped, whole):
            grid.deleteLater()


def test_portraits_leave_out_the_empty_margin_of_the_canvas():
    from PySide6.QtCore import QRect, Qt
    from PySide6.QtGui import QImage, QPainter
    from frontengine.ui.page.pet_game.home_things import drawn_rect, portrait_pixmap
    frame = QImage(200, 100, QImage.Format.Format_ARGB32_Premultiplied)
    frame.fill(Qt.GlobalColor.transparent)
    assert drawn_rect(frame) == frame.rect()                 # nothing drawn: the whole canvas
    painter = QPainter(frame)
    painter.fillRect(QRect(60, 30, 20, 40), Qt.GlobalColor.black)
    painter.end()
    assert drawn_rect(frame) == QRect(60, 30, 20, 40)
    portrait = portrait_pixmap(frame, 40).toImage()
    assert portrait.pixelColor(portrait.width() // 2, 2).alpha() == 255        # it fills the tile's height
    assert portrait_pixmap(None, 40).size() == portrait_pixmap(frame, 40).size()


def test_low_needs_stand_out(_qt_application):
    from frontengine.ui.page.pet_game.home_stage import LOW_NEED, NeedsGrid
    grid = NeedsGrid()
    needs = dict.fromkeys(grid.bars, 80)
    grid.set_needs({**needs, "energy": LOW_NEED})
    assert grid.bars["energy"].property("low") is True
    assert not grid.bars["mood"].property("low")
    grid.set_needs(needs)
    assert grid.bars["energy"].value() == 80
    assert grid.bars["energy"].property("low") is False
    grid.deleteLater()


def test_needs_stand_beside_each_other_as_far_as_the_width_allows(_qt_application):
    from frontengine.ui.page.pet_game.home_stage import NeedsGrid
    grid = NeedsGrid()
    rows = []
    for width in (800, 500, 280):
        _show(grid, width)
        rows.append(len({cell.y() for cell in grid._cells}))
    assert rows == [1, 2, 3]
    grid.deleteLater()


def test_a_waiting_name_with_an_ampersand_is_shown_whole(_qt_application):
    from frontengine.ui.page.pet_game.home_stage import PendingBar
    bar = PendingBar()
    chosen = []
    bar.chosen.connect(chosen.append)
    bar.set_items([("Salt & Pepper has a wish", "pet_home_goals_section")])
    assert bar.buttons[0].text() == "Salt && Pepper has a wish"
    bar.buttons[0].click()
    assert chosen == ["pet_home_goals_section"]
    bar.set_items([])
    assert bar.buttons == []
    assert bar.caption.isHidden()
    bar.deleteLater()


def _kitchen(page, **items: int):
    """The page's home with a stove, one resident and things in storage."""
    world = page.service.world
    world.ledger.apply("kitchen", "test", 500, items)
    assert page.service.run(lambda home: home.buy_and_place("stove", page.zone, "stove-1")) == "accepted"
    page.refresh()
    [resident] = world.residents.values()            # the pet the home was made with
    return world, resident


def test_the_cookbook_lists_every_dish_and_what_it_needs(page):
    from frontengine.utils.pet_game import kitchen
    assert page.cookbook.hint.text().startswith("No kitchen yet")
    world, resident = _kitchen(page, soup=2)
    dishes = page.cookbook.dishes
    assert [dishes.item(row).data(ROLE_KEY) for row in range(dishes.count())] == [
        dish.identifier for dish in kitchen.dishes(world.catalog)]
    texts = {dishes.item(row).data(ROLE_KEY): dishes.item(row).text() for row in range(dishes.count())}
    assert texts["bread"] == "Bread\nnot cooked yet"
    assert texts["pancakes"] == "Pancakes\nhome level 2"
    assert page.cookbook.details.isHidden()
    assert dishes.select_key(kitchen.favourite_dish(world.catalog, resident.identifier))
    assert f"Favourite of: {resident.name}" in page.cookbook.details.text()
    dishes.select_key("soup")
    assert "At a meal: Fullness +10 · Comfort +15" in page.cookbook.details.text()
    assert "2 × Vegetables, 1 × Herbs · Cooking level 2" in page.cookbook.details.text()


def test_asking_for_a_dish_sends_a_cook_or_names_what_is_missing(page):
    world, resident = _kitchen(page)
    page.cookbook.dishes.select_key("bread")
    page.cookbook.cook()
    assert page.message.text() == "Missing materials: 2 × Flour."
    world.ledger.apply("flour", "test", 0, {"flour": 2})
    page.cookbook.cook()
    assert page.message.text().startswith(f"{resident.name} will make 1 × Bread")
    assert [task.recipe for task in world.tasks.values()] == ["bread"]


def test_a_pet_eating_a_dish_shows_it_in_words_and_on_the_floor(page):
    from PySide6.QtGui import QImage
    from frontengine.show.pet_game.captions import activity_text, favourite_text
    from frontengine.utils.pet_game.resident import Activity
    world, resident = _kitchen(page)
    assert favourite_text(world, resident).startswith("Favourite dish: ")
    resident.activity = Activity("eat", "hungry", phase="using", started_ms=world.time_ms)
    without = page.view.grab().toImage().convertToFormat(QImage.Format.Format_RGB32)
    resident.activity.dish = "soup"
    assert activity_text(resident, world).startswith("Eating: Vegetable soup")
    assert page.view.rect().toRectF().contains(page.view.plate_rect(resident).center())
    assert page.view.grab().toImage().convertToFormat(QImage.Format.Format_RGB32) != without


def test_a_pet_goes_on_a_trip_and_leaves_the_floor(page):
    from frontengine.show.pet_game.home_view import at_home
    from frontengine.utils.pet_game.trips import DESTINATIONS
    world, resident = _kitchen(page, soup=1)
    page.select_resident(resident.identifier)
    panel = page.trips
    assert [panel.places.item(row).data(ROLE_KEY) for row in range(panel.places.count())] == list(DESTINATIONS)
    assert panel.places.item(0).text() == "Park\nnot visited yet"
    assert panel.places.item(1).text() == "Beach\nhome level 2"
    assert not panel.send_button.isEnabled()
    panel.places.select_key("park")
    assert "Takes about 15 min · Brings back: Painted pebble" in panel.details.text()
    assert "Packed lunch: Vegetable soup" in panel.details.text()
    panel.send()
    assert page.message.text() == f"{resident.name} is off: Park"
    assert at_home(world, page.zone) == []
    assert "On a trip: Park · about 15 min left" in panel.hint.text()
    assert page.residents.activity.text().startswith("On a trip: Park")
    assert not panel.send_button.isEnabled() and not panel.recall_button.isHidden()
    assert page.photo_of(resident.identifier) is None
    panel.recall()
    assert at_home(world, page.zone) == [resident]
    assert panel.recall_button.isHidden()


def test_a_trip_without_lunch_or_level_says_so(page):
    _world, resident = _kitchen(page)
    page.select_resident(resident.identifier)
    page.trips.places.select_key("park")
    assert "There is no dish to take along." in page.trips.details.text()
    page.trips.send()
    assert page.message.text() == "A trip needs a dish to take along. Cook one first."
    page.trips.places.select_key("mountain")
    page.trips.send()
    assert "home level" in page.message.text()


def test_postcards_fill_the_travel_album_and_the_inbox(page):
    from PySide6.QtCore import Qt
    from frontengine.ui.page.pet_game.inbox_panel import category, line
    world, resident = _kitchen(page, soup=1)
    assert page.collection.postcards.count() == 0
    page.select_resident(resident.identifier)
    page.trips.places.select_key("park")
    page.trips.send()
    resident.trip.back_ms = world.time_ms
    simulation.step(world)
    events = world.drain_events()
    back = next(event for event in events if event["kind"] == "trip_returned")
    assert category(back) == "life"
    assert line({**back, "resident_name": "Mochi"}) == "Mochi is back from a trip (Park) with a souvenir"
    page.refresh()
    card = page.collection.postcards.item(0)
    assert card.data(ROLE_KEY) == "park"
    assert card.text() == f"Park\n× 1 · day 1 · {resident.name}"
    assert not card.data(Qt.ItemDataRole.DecorationRole).isNull()
    assert page.trips.places.item(0).text() == "Park\n× 1"


def test_every_destination_has_its_postcard():
    from frontengine.show.pet_game.furniture_art import postcard_picture
    from frontengine.utils.pet_game.trips import DESTINATIONS
    assert all(postcard_picture(place) is not None for place in DESTINATIONS)
    assert postcard_picture("../items/coin") is None


def test_the_shop_says_when_the_merchant_comes_and_lists_its_pieces_first(page):
    from frontengine.utils.pet_game import merchant
    from frontengine.utils.pet_game.schedule import DAY_MS, game_day
    world = page.service.world
    goods = [FURNITURE_PREFIX + piece.identifier for piece in merchant.goods(world)]
    page.refresh()
    assert str(merchant.next_day(world)) in page.shop.merchant.text()
    assert not any(page.shop.items.select_key(name) for name in goods)
    how = [page.collection.encyclopedia.item(row).text() for row in range(page.collection.encyclopedia.count())]
    assert sum("from the travelling merchant" in text for text in how) == len(goods)
    world.time_ms += (merchant.next_day(world) - game_day(world.time_ms)) * DAY_MS
    page.refresh()
    assert "here today" in page.shop.merchant.text()
    listed = [page.shop.items.item(row).data(ROLE_KEY) for row in range(merchant.STOCK)]
    assert listed == [FURNITURE_PREFIX + name for name in merchant.stock(world)]
    assert ("The travelling merchant is here today", "pet_home_shop_section") in home_pending.pending(world)
    world.ledger.apply("coins", "test", 2000)
    assert page.shop.items.select_key(listed[0])
    page.shop.buy()
    assert merchant.stock(world)[0] in {piece.definition for piece in world.furniture.values()} \
        or world.stored(merchant.stock(world)[0]) == 1
    opened = []
    page.tabs.currentChanged.connect(opened.append)
    page.view.merchant_selected.emit()
    assert len(opened) == 1


def test_a_visit_is_told_in_the_inbox(page):
    page._on_events([{"kind": "guest_left", "resident": "f" * 32, "name": "Pip", "item": "flower", "count": 2,
                      "time": 0}, {"kind": "merchant_arrived", "time": 0}])
    lines = [page.inbox.list.item(row).text() for row in range(page.inbox.list.count())]
    assert "Pip dropped by and left a gift: 2 × Flowers" in lines
    assert "The travelling merchant is here until midnight" in lines
