"""Neighbours drop by and leave a gift once a day; the merchant comes on its days with its own furniture."""
import json

import pytest

from frontengine.utils.pet_game import arrangement, merchant, simulation, snapshot, visitors
from frontengine.utils.pet_game.catalog import builtin_catalog
from frontengine.utils.pet_game.schedule import DAY_MS, HOUR_MS, game_day, game_hour
from frontengine.utils.pet_game.world import World, furniture_item

HOME, PET, OTHER = "a" * 32, "b" * 32, "c" * 32
CATALOG = builtin_catalog()
CALL = next(call for day in range(1, 60) if (call := visitors.expected(HOME, day)) is not None)


def _world(mode: str = "manage", cells: int = 40) -> World:
    world = World(CATALOG, HOME, mode, seed=4)
    zone = world.add_zone("screen", 0, 900, cells)
    for identifier in (PET, OTHER):
        world.add_resident({"id": identifier, "name": identifier[:4], "mood": 50, "fullness": 90, "affection": 0,
                            "energy": 95}, zone)
    world.drain_events()
    return world


def _at(world: World, day: int, hour: int) -> World:
    """The clock at this day and hour, on a moment when the door is looked at next."""
    while (game_day(world.time_ms), game_hour(world.time_ms)) != (day, hour):
        world.time_ms += HOUR_MS
    world.time_ms -= world.time_ms % visitors.CHECK_MS + simulation.STEP_MS
    return world


def _run(world: World, milliseconds: int) -> list[dict]:
    events = []
    for _ in range(milliseconds // simulation.STEP_MS):
        simulation.step(world)
        events += world.drain_events()
    return events


def _reload(world: World) -> World:
    return snapshot.from_dict(json.loads(json.dumps(snapshot.to_dict(world))), world.catalog)


def _of(events: list[dict], kind: str) -> list[dict]:
    return [event for event in events if event["kind"] == kind]


def test_the_calendar_is_fixed_by_the_home_and_the_day():
    calls = [visitors.expected(HOME, day) for day in range(1, 101)]
    assert calls == [visitors.expected(HOME, day) for day in range(1, 101)]
    assert calls != [visitors.expected("d" * 32, day) for day in range(1, 101)]
    assert calls[0] is None                                      # the first day is for settling in
    came = [call for call in calls if call is not None]
    assert 40 <= len(came) <= 80
    assert {call.neighbour for call in came} == set(visitors.NEIGHBOURS)
    assert all(10 <= call.hour <= 18 for call in came)


def test_every_gift_is_something_the_home_knows():
    assert all(item in CATALOG.items for item, _count in (*visitors.GIFTS, *visitors.KEEPSAKES))
    fourth = visitors.gift_for(CALL, visitors.KEEPSAKE_EVERY - 1)
    assert fourth in visitors.KEEPSAKES
    assert visitors.gift_for(CALL, 0) in visitors.GIFTS


def test_a_neighbour_comes_in_greets_everyone_and_leaves_a_gift_once():
    world = _at(_world(), CALL.day, CALL.hour)
    item, count = visitors.gift_for(CALL, 0)
    had = world.ledger.count(item)
    mood = {key: pet.needs["social"] for key, pet in world.residents.items()}
    events = _run(world, visitors.VISIT_HOURS * HOUR_MS + 90_000)
    assert [event["name"] for event in _of(events, "guest_arrived")] == [visitors.NEIGHBOURS[CALL.neighbour]]
    assert {event["host"] for event in _of(events, "guest_greeted")} == {PET, OTHER}
    left = _of(events, "guest_left")
    assert [(event["item"], event["count"]) for event in left] == [(item, count)]
    assert world.ledger.applied(f"guest:{CALL.day}")
    assert world.guest is None and world.visit is None
    assert world.progress.guests[CALL.neighbour] == {"count": 1, "day": CALL.day}
    assert any(pet.needs["social"] > mood[key] for key, pet in world.residents.items())
    assert not _of(_run(world, 60_000), "guest_arrived")
    assert world.ledger.count(item) >= had


def test_a_restart_in_the_middle_lets_the_neighbour_in_again_but_pays_once():
    world = _at(_world(), CALL.day, CALL.hour)
    _run(world, 20_000)
    assert world.guest is not None
    again = _reload(world)
    assert again.guest is None and len(again.residents) == 2     # a guest is never a saved resident
    events = _run(again, visitors.VISIT_HOURS * HOUR_MS + 90_000)
    assert len(_of(events, "guest_left")) == 1
    later = _reload(again)
    assert later.progress.guests == again.progress.guests
    assert not _of(_run(later, 60_000), "guest_arrived")


def test_nobody_comes_to_an_empty_home_or_while_the_automation_is_off():
    empty = _at(_world(), CALL.day, CALL.hour)
    for pet in empty.residents.values():
        pet.parked = True
    assert not _of(_run(empty, 20_000), "guest_arrived")
    still = _at(_world(), CALL.day, CALL.hour)
    still.automatic = False
    assert not _of(_run(still, 20_000), "guest_arrived")


def test_a_guest_whose_screen_goes_away_leaves_its_gift():
    world = _at(_world(), CALL.day, CALL.hour)
    _run(world, 20_000)
    world.offline_zones.add(world.guest.zone)
    assert len(_of(_run(world, 1000), "guest_left")) == 1


def test_guests_are_optional_in_a_save_and_checked():
    data = snapshot.to_dict(_world())
    del data["progress"]["guests"]
    assert snapshot.from_dict(data, CATALOG).progress.guests == {}
    for bad in ([], {"pip": {"count": 0, "day": 2}}, {"pip": {"count": 1}}, {"pip": {"count": 1, "day": 2, "x": 1}}):
        data["progress"]["guests"] = bad
        with pytest.raises(ValueError):
            snapshot.from_dict(data, CATALOG)


# ----- the travelling merchant -----

def _merchant_day(world: World, visit: int = 0) -> World:
    """Noon of the merchant's first, second... day."""
    day = merchant.next_day(world) + visit * merchant.EVERY_DAYS
    return _at(world, day, 12)


def test_the_merchant_comes_every_few_days_and_brings_each_piece_in_turn():
    world = _world()
    days, seen = [], []
    for _ in range(12):
        if merchant.here(world):
            days.append(game_day(world.time_ms))
            seen.append(merchant.stock(world))
        else:
            assert merchant.stock(world) == []
            assert merchant.next_day(world) > game_day(world.time_ms)
        world.time_ms += DAY_MS
    assert {later - earlier for earlier, later in zip(days, days[1:])} == {merchant.EVERY_DAYS}
    assert all(len(set(goods)) == merchant.STOCK for goods in seen)
    assert {*seen[0], *seen[1]} == {piece.identifier for piece in merchant.goods(world)}


def test_its_pieces_are_sold_only_from_the_cart():
    world = _world()
    world.ledger.apply("coins", "test", 5000)
    piece = merchant.goods(world)[0].identifier
    assert world.buy(piece, "early") == "merchant_away"
    assert arrangement.plan(world, next(iter(world.zones)), [(piece, 3, False)])[2] == {piece: 1}
    _merchant_day(world)
    on_cart = merchant.stock(world)
    coins = world.ledger.coins
    assert world.buy(on_cart[0], "today") == "accepted"
    assert world.ledger.coins == coins - CATALOG.furniture[on_cart[0]].price
    assert world.ledger.count(furniture_item(on_cart[0])) == 1
    elsewhere = next(item.identifier for item in merchant.goods(world) if item.identifier not in on_cart)
    assert world.buy(elsewhere, "not-today") == "merchant_away"
    assert _world("sandbox").buy(piece, "free") == "accepted"


def test_the_arrival_is_told_once_a_visit():
    world = _merchant_day(_world())
    events = _run(world, 30_000)
    assert len(_of(events, "merchant_arrived")) == 1
    assert not _of(_run(_reload(world), 30_000), "merchant_arrived")


def test_the_cart_stands_on_free_floor_or_not_at_all():
    world = _merchant_day(_world())
    zone = next(iter(world.zones))
    cell = merchant.stand(world, zone)
    assert cell == world.zones[zone].width_cells - merchant.CART_CELLS      # the entrance is on the left
    world.ledger.apply("chest", "test", 0, {furniture_item("table_basic"): 1})
    assert world.place("table_basic", zone, cell - 1)[0] == "accepted"      # it makes room for furniture
    assert merchant.stand(world, zone) < cell - 1
    world.zones[zone].restricted = tuple(range(world.zones[zone].width_cells))
    assert merchant.stand(world, zone) is None
    assert merchant.stock(world)                                            # and still sells
