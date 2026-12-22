"""Wallpaper and flooring: chosen per zone apart from the theme, saved, shared, brought by packs, drawn."""
import json

import pytest
from PySide6.QtCore import QRectF
from PySide6.QtGui import QColor, QPainter, QPixmap

from frontengine.show.pet_game.decor_art import FLOOR_UNIT, WALL_UNIT, paint_pattern, paint_wall, swatch, tile, windows
from frontengine.show.pet_game.home_service import HomeService
from frontengine.show.pet_game.home_view import HomeView
from frontengine.ui.page.pet_game.blueprint_dialog import missing_packs
from frontengine.ui.page.pet_game.home_page import PetHomePage
from frontengine.user_setting.pet_profiles import PetProfiles
from frontengine.utils.pet_game import blueprint, content_pack, snapshot
from frontengine.utils.pet_game.catalog import Catalog, builtin_catalog
from frontengine.utils.pet_game.decor import BUILTIN_PATTERNS, STYLES, SURFACES, PatternDefinition, known_pattern
from frontengine.utils.pet_game.world import World

CATALOG = builtin_catalog()
PACK = {"format": "frontengine.home-pack", "version": 1, "id": "cosy", "name": "Cosy", "source": "test",
        "license": "CC0", "furniture": [],
        "patterns": [{"id": "tartan", "name": "Tartan", "surface": "wall", "style": "checks",
                      "color": [120, 40, 40], "accent": [40, 90, 60]}]}


def _world():
    world = World(CATALOG, "a" * 32, seed=1)
    return world, world.add_zone("screen", 0, 0, 30)


def _pack(folder, **changes):
    root = folder / "cosy"
    root.mkdir(exist_ok=True)
    (root / "pack.json").write_text(json.dumps({**PACK, **changes}), encoding="utf-8")
    return content_pack.load_pack(root)


def test_every_pattern_draws_both_of_its_colours(_qt_application):
    assert {pattern.surface for pattern in BUILTIN_PATTERNS} == set(SURFACES)
    for style in STYLES:
        pattern = PatternDefinition("demo__" + style, "", style, "wall", style, (250, 250, 250), (20, 20, 20))
        for unit in (FLOOR_UNIT, WALL_UNIT):
            image = tile(pattern, unit).toImage()
            shades = {image.pixelColor(x, y).lightness() for x in range(image.width()) for y in range(image.height())}
            assert max(shades) == 250
            assert (min(shades) < 60) == (style != "plain"), (style, unit)
    assert all(not swatch(pattern).isNull() for pattern in BUILTIN_PATTERNS)


def test_a_zone_keeps_its_wallpaper_and_floor_apart_from_its_theme():
    world, zone = _world()
    assert "wall" not in snapshot.to_dict(world)["zones"][0]           # an untouched home saves as before
    assert world.set_pattern(zone, "wall", "blue_checks") == "accepted"
    assert world.set_pattern(zone, "floor", "oak_planks") == "accepted"
    assert world.set_theme(zone, "night_studio") == "accepted"
    again = snapshot.from_dict(json.loads(json.dumps(snapshot.to_dict(world))), CATALOG).zones[zone]
    assert (again.wall, again.floor, again.theme) == ("blue_checks", "oak_planks", "night_studio")
    assert world.set_pattern(zone, "wall", None) == "accepted"
    assert world.zones[zone].decor() == {"floor": "oak_planks"}


@pytest.mark.parametrize("surface, pattern", [("wall", "oak_planks"), ("floor", "blue_checks"), ("wall", "nothing"),
                                              ("theme", "blue_checks"), ("wall", "cosy__tartan")])
def test_only_a_pattern_made_for_the_surface_is_taken(surface, pattern):
    world, zone = _world()
    assert world.set_pattern(zone, surface, pattern) == "unknown"
    assert world.set_pattern("z9", "wall", "blue_checks") == "unknown"
    assert world.zones[zone].decor() == {}


@pytest.mark.parametrize("bad", [None, 3, "oak_planks", "../wall", "", ["blue_checks"]])
def test_a_save_with_a_strange_wallpaper_is_refused(bad):
    data = snapshot.to_dict(_world()[0])
    data["zones"][0]["wall"] = bad
    with pytest.raises(ValueError):
        snapshot.from_dict(data, CATALOG)


def test_a_blueprint_carries_the_look_and_names_the_pack_it_needs():
    world, zone = _world()
    world.zones[zone].wall, world.zones[zone].floor = "cosy__tartan", "red_carpet"
    text = blueprint.canonical_blueprint(blueprint.export_blueprint(world))
    assert blueprint.required_packs(text) == ["cosy"]
    visited, missing = blueprint.visit_blueprint(text, CATALOG)
    assert next(iter(visited.zones.values())).decor() == {"wall": "cosy__tartan", "floor": "red_carpet"}
    assert missing_packs(visited, missing) == ["cosy"]
    data = json.loads(text)
    data["zones"][0]["ceiling"] = "red_carpet"
    with pytest.raises(ValueError):
        blueprint.parse_blueprint(json.dumps(data))


def test_a_pack_brings_wallpaper_without_any_picture(tmp_path):
    pack = _pack(tmp_path)
    assert [pattern.identifier for pattern in pack.patterns] == ["cosy__tartan"]
    catalog = content_pack.catalog_with_packs([pack])
    assert set(catalog.patterns) == {pattern.identifier for pattern in BUILTIN_PATTERNS} | {"cosy__tartan"}
    world = World(catalog, "a" * 32, seed=1)
    zone = world.add_zone("screen", 0, 0, 30)
    assert world.set_pattern(zone, "wall", "cosy__tartan") == "accepted"
    without = snapshot.from_dict(json.loads(json.dumps(snapshot.to_dict(world))), CATALOG)
    assert without.zones[zone].wall == "cosy__tartan"                   # kept until the pack is back


@pytest.mark.parametrize("change", [{"surface": "ceiling"}, {"style": "lava"}, {"color": [1, 2]}, {"accent": [1, 2, 999]},
                                    {"id": "../x"}, {"name": ""}, {"script": "x"}])
def test_a_pack_with_a_bad_pattern_is_refused(tmp_path, change):
    with pytest.raises(ValueError):
        _pack(tmp_path, patterns=[{**PACK["patterns"][0], **change}])


def test_a_pack_may_not_repeat_or_overfill_patterns(tmp_path):
    raw = PACK["patterns"][0]
    for patterns in ([raw, raw], [{**raw, "id": f"p{index}"} for index in range(17)], "tartan", []):
        with pytest.raises(ValueError):
            _pack(tmp_path, patterns=patterns)
    with pytest.raises(ValueError):
        Catalog([], [], patterns=[*BUILTIN_PATTERNS, BUILTIN_PATTERNS[0]])
    assert not known_pattern("cosy_tartan", "wall")


def _view(world, zone) -> HomeView:
    view = HomeView()
    view.set_world(world, zone)
    view.resize(900, 200)
    return view


def test_the_wall_covers_the_sky_except_in_its_windows(_qt_application):
    pattern = PatternDefinition("demo__plain", "", "Plain", "wall", "plain", (200, 30, 30), (90, 10, 10))
    pixmap = QPixmap(600, 160)
    pixmap.fill(QColor(0, 0, 255))
    painter = QPainter(pixmap)
    noon = 4 * 60 * 60 * 1000 // 24
    paint_wall(painter, QRectF(0, 0, 600, 160), pattern, 20, noon)
    painter.end()
    image = pixmap.toImage()
    openings = windows(QRectF(0, 0, 600, 160), 20)
    assert len(openings) == 3
    for opening in openings:
        assert image.pixelColor(int(opening.left()) + 10, int(opening.top()) + 10) == QColor(0, 0, 255)
        assert image.pixelColor(int(opening.right()) + 20, int(opening.center().y())).red() > 150


def test_the_overview_shows_the_chosen_wall_and_floor(_qt_application):
    world, zone = _world()
    view = _view(world, zone)
    x, floor_y = int(view.cell_x(2)), int(view._floor_y())
    before = view.grab().toImage()
    world.set_pattern(zone, "wall", "night_stars")
    world.set_pattern(zone, "floor", "red_carpet")
    after = view.grab().toImage()
    assert before.pixelColor(x, 100) != after.pixelColor(x, 100)
    assert before.pixelColor(x, floor_y + 5) != after.pixelColor(x, floor_y + 5)
    assert view.ink().lightness() > 200                                  # light letters on a dark wall
    for y in (100, floor_y + 5):                                         # no strip of sky at the right edge
        assert before.pixelColor(view.width() - 1, y) != after.pixelColor(view.width() - 1, y)
    world.zones[zone].wall = "gone__paper"                               # its pack is missing: the theme shows
    assert view.grab().toImage().pixelColor(x, 100) == before.pixelColor(x, 100)
    view.deleteLater()


def test_paint_pattern_leaves_the_painter_as_it_was(_qt_application):
    pixmap = QPixmap(40, 40)
    painter = QPainter(pixmap)
    origin = painter.brushOrigin()
    paint_pattern(painter, QRectF(3, 5, 30, 30), BUILTIN_PATTERNS[0], 8)
    assert painter.brushOrigin() == origin
    painter.end()


def test_the_furniture_tab_offers_both_beside_the_theme(tmp_path, home_store_factory, lifetime_factory):
    lifetime_factory()
    service = HomeService(None, home_store_factory(tmp_path, CATALOG), PetProfiles({}, lambda: None))
    page = PetHomePage(service, lifetime=lifetime_factory())
    try:
        page.create_home()
        for surface in SURFACES:
            combo = page.layout_panel.patterns[surface]
            offered = [combo.itemData(row) for row in range(combo.count())]
            assert offered == [None] + [item.identifier for item in BUILTIN_PATTERNS if item.surface == surface]
            assert combo.currentData() is None
            combo.setCurrentIndex(2)
            combo.activated.emit(2)
            assert getattr(service.world.zones[page.zone], surface) == offered[2]
            assert combo.currentData() == offered[2]
            combo.setCurrentIndex(0)
            combo.activated.emit(0)
            assert getattr(service.world.zones[page.zone], surface) is None
    finally:
        page.shutdown()
        page.deleteLater()
