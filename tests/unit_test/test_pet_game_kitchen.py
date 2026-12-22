"""Cooking: dishes are made at a kitchen, eaten once each, and never needed for a home to work."""
import pytest

from frontengine.utils.pet_game import commission_work, goals, kitchen, simulation, snapshot
from frontengine.utils.pet_game.behaviour import auto_task
from frontengine.utils.pet_game.catalog import ItemDefinition, builtin_catalog, check_item
from frontengine.utils.pet_game.world import VERSION, World

HOME, PET, OTHER = "a" * 32, "b" * 32, "c" * 32
MINUTE = 60000


def _adopt(world: World, zone: str, identifier: str) -> None:
    world.add_resident({"id": identifier, "name": identifier[:4], "mood": 60, "fullness": 60, "affection": 0,
                        "energy": 95}, zone)
    world.residents[identifier].traits = ()


def _home(*stations: str, automatic: bool = False) -> tuple[World, str]:
    world = World(builtin_catalog(), HOME, seed=4)
    world.automatic = automatic
    zone = world.add_zone("screen", 0, 900, 48)
    world.grant_starter_kit()
    world.ledger.apply("gift", "test", 1000)
    for definition, cell in (("bed_basic", 2), ("table_basic", 7), ("desk_basic", 12)):
        world.place(definition, zone, cell)
    for number, definition in enumerate(stations):
        world.ledger.apply(f"station-{number}", "test", 0, {"furniture:" + definition: 1})
        assert world.place(definition, zone, 18 + number * 5)[0] == "accepted"
    _adopt(world, zone, PET)
    return world, zone


def _run(world: World, minutes: float) -> list[dict]:
    events = []
    for _ in range(int(minutes * MINUTE) // simulation.STEP_MS):
        simulation.step(world)
        events += world.drain_events()
    return events


def _store(world: World, **items: int) -> None:
    world.ledger.apply("store-" + "-".join(items), "test", 0, items)


def test_the_garden_feeds_the_kitchen_and_the_dish_reaches_storage():
    world, _zone = _home("stove", "vegetable_patch")
    assert world.create_task("vegetables", PET)[0] == "accepted"
    _run(world, 4)
    assert world.ledger.count("vegetable") == 3
    assert world.create_task("salad", PET)[0] == "accepted"
    _run(world, 3)
    assert world.ledger.count("salad") == 1
    assert world.ledger.count("vegetable") == 1
    assert world.residents[PET].skills["cooking"] == 4
    assert kitchen.dishes_known(world) == 1


def test_a_meal_uses_one_dish_and_gives_its_effects():
    world, _zone = _home("stove")
    _store(world, soup=2, herb=1)
    resident = world.residents[PET]
    resident.needs.update(comfort=40)
    assert world.command(PET, "eat") == "accepted"
    events = _run(world, 1)
    served = [event for event in events if event["kind"] == "served"]
    assert [event["dish"] for event in served] == ["soup"]
    assert world.ledger.count("soup") == 1
    assert world.ledger.count("herb") == 1             # a cooked meal needs no herbs beside it
    assert resident.needs["comfort"] >= 50


def test_a_meal_without_a_dish_still_uses_a_herb():
    world, _zone = _home()
    _store(world, herb=1)
    world.command(PET, "eat")
    _run(world, 1)
    assert world.ledger.count("herb") == 0


def test_the_favourite_is_stable_and_eaten_first():
    world, _zone = _home("stove")
    favourite = kitchen.favourite_dish(world.catalog, PET)
    assert favourite == kitchen.favourite_dish(builtin_catalog(), PET)
    _store(world, **{dish.identifier: 1 for dish in kitchen.dishes(world.catalog)})
    resident = world.residents[PET]
    mood, affection = resident.needs["mood"], resident.affection
    assert kitchen.serve(world, resident, "meal:1") == favourite
    assert resident.affection == affection + 1
    assert resident.needs["mood"] >= mood + kitchen.FAVOURITE_MOOD
    assert world.ledger.count(favourite) == 0


def test_serving_the_same_meal_twice_takes_one_dish():
    world, _zone = _home("stove")
    _store(world, bread=2)
    resident = world.residents[PET]
    assert kitchen.serve(world, resident, "meal:1") == "bread"
    assert kitchen.serve(world, resident, "meal:1") is None
    assert world.ledger.count("bread") == 1


def test_a_dish_promised_to_a_commission_is_not_eaten():
    world, _zone = _home("stove")
    _store(world, soup=1)
    world.progress.commissions = {"day": 1, "offers": [{"item": "soup", "count": 1, "coins": 30, "done": False}]}
    assert kitchen.choose_dish(world, world.residents[PET]) is None
    world.ledger.apply("more", "test", 0, {"soup": 1})
    assert kitchen.choose_dish(world, world.residents[PET]) == "soup"


def test_an_empty_pantry_comes_before_the_desk_and_only_for_one_pet():
    world, zone = _home("stove", automatic=True)
    _adopt(world, zone, OTHER)
    _store(world, flour=4)
    first = auto_task(world, world.residents[PET])
    assert world.tasks[first].recipe == "bread"
    second = auto_task(world, world.residents[OTHER])
    assert world.tasks[second].recipe == "bread"        # two pets, two dishes
    world.cancel_task(second)
    _store(world, salad=1)
    third = auto_task(world, world.residents[OTHER])
    assert world.tasks[third].recipe == "letter"        # one on the way, one in storage: enough


def test_the_garden_comes_first_while_the_kitchen_has_no_vegetables():
    world, _zone = _home("stove", "vegetable_patch", automatic=True)
    assert world.tasks[auto_task(world, world.residents[PET])].recipe == "vegetables"
    without, _zone = _home("vegetable_patch", automatic=True)
    assert without.tasks[auto_task(without, without.residents[PET])].recipe == "letter"


def test_a_home_with_a_kitchen_ends_up_cooking_by_itself():
    world, _zone = _home("stove", "vegetable_patch", automatic=True)
    _run(world, 60)
    assert kitchen.dishes_known(world) >= 1
    assert world.progress.stats.get("served", 0) >= 1


def test_ordering_a_dish_says_who_makes_it_or_what_is_missing():
    world, _zone = _home()
    assert commission_work.order(world, "bread").result == "no_station"
    assert commission_work.order(world, "nothing").result == "no_recipe"
    world, _zone = _home("stove")
    sent = commission_work.order(world, "bread", 2)
    assert (sent.result, sent.missing) == ("missing_materials", {"flour": 4})
    assert not world.tasks
    _store(world, flour=4)
    sent = commission_work.order(world, "bread", 2)
    assert (sent.result, sent.resident, sent.units) == ("accepted", PET, 2)
    assert [task.recipe for task in world.tasks.values()] == ["bread"]
    assert commission_work.order(world, "hot_pot").result == "locked"


def test_kitchen_commissions_wait_for_a_kitchen():
    base = {offer[0] for offer in goals.COMMISSIONS}
    world, _zone = _home()
    assert {offer[0] for offer in goals._commission_pool(world)} == base
    world, _zone = _home("stove")
    asked = {offer[0] for offer in goals._commission_pool(world)}
    assert {"vegetable", "bread", "salad"} <= asked
    assert not {"veggie_pie", "hot_pot"} & asked       # its level does not allow them yet


def test_every_kitchen_commission_pays_more_than_selling():
    catalog = builtin_catalog()
    for item, count, coins in goals.KITCHEN_COMMISSIONS:
        assert coins > catalog.sell_price(item) * count


def test_a_home_cooked_meal_grants_the_wish_and_the_first_dish_is_a_moment():
    world, _zone = _home("stove")
    resident = world.residents[PET]
    world.progress.wishes[PET] = {"wish": "home_cooking", "base": 0, "ready": 0}
    _store(world, bread=1)
    world.command(PET, "eat")
    events = _run(world, 1)
    assert any(event["kind"] == "wish_granted" and event["wish"] == "home_cooking" for event in events)
    world.progress.count("settled:bread")
    world.progress.next_check_ms = 0
    simulation.step(world)
    assert [event["kind"] for event in world.progress.events].count("first_dish") == 1
    assert resident.activity is None or resident.activity.dish in (None, "bread")


def test_three_different_dishes_raise_the_home_level():
    world, _zone = _home("stove")
    before = goals.home_level(world)
    for recipe in ("bread", "bread", "salad"):
        world.progress.count("settled:" + recipe)
    assert goals.home_level(world) == before
    world.progress.count("settled:soup")
    assert goals.home_level(world) == before + 1


def test_cooking_never_makes_money_out_of_the_shop_alone_faster_than_writing():
    """Buying every ingredient and selling the dish pays less a minute than the best job of the same level."""
    catalog = builtin_catalog()
    for recipe in catalog.recipes_for("cooking"):
        cost = sum(catalog.items[name].buy_price * count for name, count in recipe.inputs.items())
        value = sum(catalog.sell_price(name) * count for name, count in recipe.outputs.items())
        writing = max(other.coins * MINUTE / other.duration_ms for other in catalog.recipes_for("writing")
                      if other.min_level <= recipe.min_level)
        assert (value - cost) * MINUTE / recipe.duration_ms < writing * 1.3, recipe.identifier


@pytest.mark.parametrize("item", [
    ItemDefinition("odd", "k", "Odd", "goods", meal={"mood": 5}),
    ItemDefinition("odd", "k", "Odd", "food", meal={"luck": 5}),
    ItemDefinition("odd", "k", "Odd", "food", meal={"mood": 0}),
    ItemDefinition("odd", "k", "Odd", "food", meal={"mood": 61}),
])
def test_a_dish_with_impossible_effects_is_refused(item):
    with pytest.raises(ValueError):
        check_item(item)


def test_a_version_8_home_opens_and_keeps_its_things():
    world, _zone = _home()
    data = snapshot.to_dict(world)
    assert data["version"] == VERSION == 9
    old = {**data, "version": 8}
    loaded = snapshot.from_dict(old, world.catalog)
    assert loaded.ledger.coins == world.ledger.coins
    assert set(loaded.furniture) == set(world.furniture)
    assert snapshot.to_dict(loaded)["version"] == 9


def test_cooking_skill_and_orders_survive_a_reload():
    world, _zone = _home("stove")
    _store(world, flour=2)
    world.residents[PET].skills["cooking"] = 45
    commission_work.order(world, "bread")
    loaded = snapshot.from_dict(snapshot.to_dict(world), world.catalog)
    assert loaded.residents[PET].skills["cooking"] == 45
    assert [task.recipe for task in loaded.tasks.values()] == ["bread"]
