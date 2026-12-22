"""A built-in stand-in character is built once per process and shared by every pet that needs it."""
import threading

from frontengine.show.pet_game import resident_art
from frontengine.show.pet_game.resident_art import FALLBACK_PREFIX, _PrepareFallback


class _Owner:
    """Stands in for ResidentArt, which the job holds weakly."""


def _prepare(key, owner):
    job = _PrepareFallback(owner, "b" * 32, key)
    job.run()


def test_the_same_stand_in_is_built_once_and_shared(monkeypatch):
    from frontengine.show.pet.inkside import assemble
    builds, delivered = [], []
    original = assemble.build_character

    def counted(template, folder):
        builds.append(template.ident)
        return original(template, folder)

    monkeypatch.setattr(assemble, "build_character", counted)
    monkeypatch.setattr(resident_art, "_deliver", lambda _ref, _identifier, key, result: delivered.append(result[0]))
    monkeypatch.setattr(resident_art, "_STAND_INS", {})
    owner = _Owner()
    key = FALLBACK_PREFIX + "inkside-pip"
    threads = [threading.Thread(target=_prepare, args=(key, owner)) for _ in range(3)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(120)
    _prepare(key, owner)
    assert builds == ["inkside-pip"]
    assert len(delivered) == 4
    assert delivered[0] is not None
    assert all(renderer is delivered[0] for renderer in delivered)


class _Service:
    sessions: dict = {}

    class profiles:
        @staticmethod
        def look_for(_identifier):
            return None


def test_a_character_built_for_one_pet_is_used_for_the_next_at_once(monkeypatch, lifetime_factory):
    pet = "b" * 32
    renderer = object()
    monkeypatch.setattr(resident_art, "_STAND_INS", {resident_art.fallback_character(pet): renderer})
    art = resident_art.ResidentArt(_Service(), lifetime=lifetime_factory())
    monkeypatch.setattr(art.pool, "start", lambda _job: (_ for _ in ()).throw(AssertionError("nothing to build")))
    assert art.renderer(pet) is renderer
    assert art.renderer(pet) is renderer
    art.shutdown()


def test_every_neighbour_is_a_different_character_and_is_ready_before_it_comes(monkeypatch, lifetime_factory):
    from frontengine.show.pet.inkside.library import builtin_names
    from frontengine.utils.pet_game import merchant, visitors
    from frontengine.utils.pet_game.catalog import builtin_catalog
    from frontengine.utils.pet_game.schedule import DAY_MS
    from frontengine.utils.pet_game.world import World
    looks = {resident_art.fallback_character(visitors.guest_identity(name)) for name in visitors.NEIGHBOURS}
    assert len(looks) == min(len(visitors.NEIGHBOURS), len(builtin_names()))
    world = World(builtin_catalog(), "a" * 32, seed=1)
    art = resident_art.ResidentArt(_Service(), lifetime=lifetime_factory())
    asked = []
    monkeypatch.setattr(art, "renderer", asked.append)
    for day in range(1, 13):
        art.expect_callers(world)
        art.expect_callers(world)                 # asked for once a day
        call = visitors.expected(world.home, day)
        wanted = [visitors.guest_identity(call.neighbour)] if call else []
        assert asked == wanted + ([visitors.guest_identity(merchant.MERCHANT)] if merchant.here(world) else [])
        asked.clear()
        world.time_ms += DAY_MS
    art.shutdown()
