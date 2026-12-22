"""Trips: a packed lunch goes out, a souvenir and a postcard come back, once, whatever the clocks do."""
import json

import pytest

from frontengine.utils.pet_game import commission_work, goals, simulation, snapshot, trips
from frontengine.utils.pet_game.catalog import builtin_catalog
from frontengine.utils.pet_game.trips import DESTINATIONS
from frontengine.utils.pet_game.world import World

HOME, PET, OTHER = "a" * 32, "b" * 32, "c" * 32
PARK = DESTINATIONS["park"]
NOW = 1_800_000_000


def _adopt(world: World, zone: str, identifier: str) -> None:
    world.add_resident({"id": identifier, "name": identifier[:4], "mood": 50, "fullness": 60, "affection": 0,
                        "energy": 95}, zone)


def _home(mode: str = "manage", **items: int) -> World:
    world = World(builtin_catalog(), HOME, mode, seed=4)
    world.automatic = False
    zone = world.add_zone("screen", 0, 900, 40)
    _adopt(world, zone, PET)
    if items:
        world.ledger.apply("gift", "test", 0, items)
    world.drain_events()
    return world


def _wait(world: World, milliseconds: int) -> list[dict]:
    events = []
    for _ in range(milliseconds // simulation.STEP_MS):
        simulation.step(world)
        events += world.drain_events()
    return events


def _reload(world: World) -> World:
    return snapshot.from_dict(json.loads(json.dumps(snapshot.to_dict(world))), world.catalog)


def test_every_destination_has_a_souvenir_and_a_material_the_home_knows():
    items = builtin_catalog().items
    assert all(place.souvenir in items and place.material in items for place in DESTINATIONS.values())
    assert [place.unlock_level for place in DESTINATIONS.values()] == sorted(
        place.unlock_level for place in DESTINATIONS.values())
    assert PARK.unlock_level == 1
    assert max(place.unlock_level for place in DESTINATIONS.values()) <= len(goals.MILESTONES) + 1


def test_a_trip_takes_a_dish_and_brings_a_souvenir_and_a_postcard():
    world = _home(soup=1)
    pet = world.residents[PET]
    assert trips.depart(world, PET, "park") == "accepted"
    assert world.ledger.count("soup") == 0
    before = dict(pet.needs)
    events = _wait(world, PARK.duration_ms - 1000)
    assert pet.trip is not None and pet.activity is None and pet.needs == before       # needs stand still
    assert [event["kind"] for event in events if event.get("resident") == PET] == ["trip_started"]
    events = _wait(world, 2000)
    back = next(event for event in events if event["kind"] == "trip_returned")
    assert (back["destination"], back["souvenir"]) == ("park", "pebble")
    assert pet.trip is None
    assert world.ledger.count("pebble") == 1
    assert 0 <= world.ledger.count("flower") <= trips.FINDS
    assert pet.needs["mood"] >= before["mood"] + 19
    assert pet.needs["energy"] < before["energy"]
    assert pet.affection == 1
    assert world.progress.postcards["park"]["count"] == 1
    assert world.progress.postcards["park"]["resident"] == PET


def test_coming_home_never_leaves_a_pet_worn_out():
    world = _home(soup=1)
    pet = world.residents[PET]
    pet.needs.update(energy=42, hygiene=20)
    trips.depart(world, PET, "park")
    _wait(world, PARK.duration_ms + 400)
    assert pet.needs["energy"] == trips.TIRED_FLOOR
    assert pet.needs["hygiene"] == 20


@pytest.mark.parametrize("destination, change, reason", [
    ("nowhere", {}, "unknown"), ("old_town", {}, "locked"), ("park", {"parked": True}, "parked"),
    ("park", {"away": True}, "parked"), ("park", {"needs": {"energy": 5}}, "needs_care"),
])
def test_a_refusal_says_why_and_takes_nothing(destination, change, reason):
    world = _home(soup=1)
    pet = world.residents[PET]
    pet.needs.update(change.get("needs", {}))
    for name in ("parked", "away"):
        setattr(pet, name, change.get(name, False))
    assert trips.depart(world, PET, destination) == reason
    assert pet.trip is None
    assert world.ledger.count("soup") == 1


def test_no_lunch_no_trip_except_when_arranging_freely():
    assert trips.depart(_home(), PET, "park") == "no_lunch"
    promised = _home(soup=1)
    promised.progress.commissions["offers"] = [{"item": "soup", "count": 1, "coins": 30, "done": False}]
    assert trips.depart(promised, PET, "park") == "no_lunch"          # that one is for the commission
    free = _home("sandbox")
    assert trips.depart(free, PET, "old_town") == "accepted"
    assert free.residents[PET].trip.lunch is None


def test_a_pet_on_a_trip_answers_nothing_and_meets_nobody():
    world = _home(soup=1)
    _adopt(world, next(iter(world.zones)), OTHER)
    trips.depart(world, PET, "park")
    refused = [world.command(PET, "sleep"), world.interact(PET, "pat"), world.call(PET, 0), world.play_tag(PET),
               world.go_out(PET), world.drag(PET, None), trips.depart(world, PET, "park")]
    assert refused == ["on_trip"] * len(refused)
    assert world.play_tag(OTHER) == "no_partner"
    world.create_task("letter", PET)
    sent = commission_work.order(world, "letter")
    assert sent.resident != PET


def test_calling_it_home_returns_the_lunch_and_brings_no_souvenir():
    world = _home(soup=1)
    trips.depart(world, PET, "park")
    _wait(world, 60_000)
    assert trips.recall(world, PET) == "accepted"
    assert trips.recall(world, PET) == "not_on_trip"
    assert world.ledger.count("soup") == 1
    assert not world.progress.postcards
    assert trips.depart(world, PET, "park") == "accepted"              # the same moment, a new trip
    assert world.ledger.count("soup") == 0


def test_moving_out_during_a_trip_unpacks_the_lunch():
    world = _home(soup=1)
    trips.depart(world, PET, "park")
    assert world.remove_resident(PET) == "accepted"
    assert world.ledger.count("soup") == 1


def test_a_trip_survives_a_restart_and_is_paid_once():
    world = _home(soup=1)
    trips.depart(world, PET, "park", NOW)
    again = _reload(world)
    assert again.residents[PET].trip == world.residents[PET].trip
    trips.catch_up(again, NOW + PARK.duration_ms // 1000 + 5)          # the player was gone long enough
    _wait(again, 400)
    assert again.ledger.count("pebble") == 1
    once_more = _reload(again)
    trips.catch_up(once_more, NOW + 10 ** 6)
    _wait(once_more, 400)
    assert once_more.ledger.count("pebble") == 1
    assert once_more.progress.postcards["park"]["count"] == 1


def test_the_players_clock_shortens_a_trip_and_never_lengthens_it():
    world = _home(soup=1)
    trips.depart(world, PET, "park", NOW)
    trip, whole = world.residents[PET].trip, PARK.duration_ms
    trips.catch_up(world, NOW + 300)
    assert trip.back_ms - world.time_ms == whole - 300_000
    trips.catch_up(world, NOW - 10 ** 6)                               # a clock set back changes nothing
    assert trip.back_ms - world.time_ms == whole - 300_000
    unknown = _home(soup=1)
    trips.depart(unknown, PET, "park")                                 # nobody said what time it was
    trips.catch_up(unknown, NOW)
    assert unknown.residents[PET].trip.back_ms - unknown.time_ms == whole


def test_a_removed_destination_or_an_endless_trip_is_put_right_on_load():
    world = _home(soup=1)
    trips.depart(world, PET, "park", NOW)
    data = snapshot.to_dict(world)
    data["residents"][0]["trip"]["back"] = 10 ** 12
    assert snapshot.from_dict(data, world.catalog).residents[PET].trip.back_ms == world.time_ms + PARK.duration_ms
    data["residents"][0]["trip"]["destination"] = "moon"
    assert snapshot.from_dict(data, world.catalog).residents[PET].trip is None


@pytest.mark.parametrize("change", [
    {"destination": None}, {"destination": "../park"}, {"back": -1}, {"back": 1.5}, {"back_at": True},
    {"lunch": "Soup!"}, {"id": "f1"}, {"id": "j99999"}, {"extra": 1},
])
def test_a_malformed_trip_rejects_the_save(change):
    world = _home(soup=1)
    trips.depart(world, PET, "park", NOW)
    data = snapshot.to_dict(world)
    data["residents"][0]["trip"].update(change)
    with pytest.raises(ValueError):
        snapshot.from_dict(data, world.catalog)


@pytest.mark.parametrize("cards", [
    [], {"park": {"count": 0, "day": 1, "resident": PET}}, {"park": {"count": 1, "day": 1, "resident": "me"}},
    {"park": {"count": 1, "day": 1}},
])
def test_malformed_postcards_reject_the_save(cards):
    data = snapshot.to_dict(_home())
    data["progress"]["postcards"] = cards
    with pytest.raises(ValueError):
        snapshot.from_dict(data, builtin_catalog())


def test_a_home_saved_before_trips_loads_without_any():
    data = snapshot.to_dict(_home())
    del data["progress"]["postcards"]
    assert "trip" not in data["residents"][0]
    world = snapshot.from_dict(data, builtin_catalog())
    assert world.residents[PET].trip is None and world.progress.postcards == {}


def test_three_places_raise_the_home_level_and_the_first_is_remembered():
    world = _home()
    level = goals.home_level(world)
    for place in ("park", "beach"):
        world.progress.record_postcard(place, PET, 1)
    assert goals.home_level(world) == level
    world.progress.record_postcard("forest", PET, 2)
    assert goals.home_level(world) == level + 1
    goals.update(world)
    assert "first_trip" in [event["kind"] for event in world.progress.events]


def test_a_disconnected_screen_does_not_lose_a_trip():
    world = _home(soup=1)
    trips.depart(world, PET, "park")
    world.set_offline(set(world.zones))
    _wait(world, PARK.duration_ms + 400)
    pet = world.residents[PET]
    assert pet.trip is None and pet.parked
    assert world.ledger.count("pebble") == 1
    world.set_offline(set())
    assert pet.present
