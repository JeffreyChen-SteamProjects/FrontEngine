"""The Cookbook under the Work tab: every dish, what it takes and does, and asking for one."""
from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QLabel

from frontengine.show.pet_game.captions import dispatch_text, item_label, meal_text
from frontengine.ui.page.pet_game.home_things import ThingGrid, thing_icon
from frontengine.ui.page.wrapping_buttons import WrappingPushButton as QPushButton
from frontengine.ui.runtime_lifetime import owned_action
from frontengine.utils.multi_language.retranslate import translate, tr
from frontengine.utils.pet_game import commission_work, goals, kitchen

if TYPE_CHECKING:
    from frontengine.ui.page.pet_game.home_page import PetHomePage


def dish_recipes(world) -> dict[str, object]:
    """Dish -> the recipe that makes it, in the order of the catalog."""
    names = {item.identifier for item in kitchen.dishes(world.catalog)}
    return {item: recipe for recipe in world.catalog.recipes.values() for item in recipe.outputs if item in names}


def dish_state(world, recipe, dish: str) -> str:
    """One short line: locked, how many are left, or not cooked yet."""
    if not goals.unlocked(world, recipe.unlock_level):
        return translate("pet_home_unlock_level", "home level {level}").format(level=recipe.unlock_level)
    stored = world.ledger.count(dish)
    if stored:
        return f"× {stored}"
    if world.progress.stats.get("settled:" + recipe.identifier, 0):
        return translate("pet_home_dish_none", "none left")
    return translate("pet_home_dish_new", "not cooked yet")


def dish_details(world, recipe, dish: str) -> str:
    """What the dish does, what it takes, and which pets love it."""
    needs = ", ".join(f"{count} × {item_label(world, name)}" for name, count in recipe.inputs.items())
    lines = [translate("pet_home_dish_effects", "At a meal: {effects}").format(effects=meal_text(world, dish)),
             translate("pet_home_dish_needs", "Needs: {items} · Cooking level {level}").format(
                 items=needs, level=recipe.min_level)]
    lovers = sorted(resident.name for resident in world.residents.values()
                    if kitchen.favourite_dish(world.catalog, resident.identifier) == dish)
    if lovers:
        lines.append(translate("pet_home_dish_loved", "Favourite of: {names}").format(names=", ".join(lovers)))
    return "\n".join(lines)


class CookbookPanel:
    def __init__(self, page: PetHomePage) -> None:
        self.page = page
        self.lifetime = page.lifetime
        section = self.section = page.add_tab_group("pet_home_work_section", "pet_home_cookbook", "Cookbook")
        self.hint = QLabel()
        self.hint.setWordWrap(True)
        section.add_widget(self.hint)
        self.dishes = ThingGrid(rows=None)
        tr(self.dishes, "pet_home_cookbook", "Cookbook", "setAccessibleName")
        self.dishes.itemSelectionChanged.connect(self._show_details)
        self.dishes.itemDoubleClicked.connect(lambda _item: self.cook())
        section.add_widget(self.dishes)
        self.details = QLabel()
        self.details.setWordWrap(True)
        section.add_widget(self.details)
        self.cook_button = tr(QPushButton(), "pet_home_cook", "Ask for it")
        self.cook_button.clicked.connect(self.cook)
        section.add_inline(self.cook_button)

    def refresh_lists(self) -> None:
        world = self.page.service.world
        if world is None:
            return
        self.hint.setText(
            translate("pet_home_cookbook_hint", "Pets eat what is cooked at their next meal at a table.")
            if kitchen.has_kitchen(world) else
            translate("pet_home_no_kitchen", "No kitchen yet. A stove from the shop is enough to cook."))
        self.dishes.set_things([
            (dish, thing_icon(dish), item_label(world, dish) + " — " + dish_state(world, recipe, dish))
            for dish, recipe in dish_recipes(world).items()])
        self._show_details()

    def _show_details(self) -> None:
        world, dish = self.page.service.world, self.dishes.current_key()
        recipe = dish_recipes(world).get(dish) if world is not None and dish else None
        self.details.setVisible(recipe is not None)
        self.details.setText(dish_details(world, recipe, dish) if recipe is not None else "")
        self.cook_button.setEnabled(recipe is not None)

    @owned_action
    def cook(self) -> None:
        """Send the best cook to make one; the message says who does it, or what is missing."""
        dish, world = self.dishes.current_key(), self.page.service.world
        recipe = dish_recipes(world).get(dish) if world is not None and dish else None
        if recipe is None:
            return
        sent = self.page.service.run(lambda home: commission_work.order(home, recipe.identifier))
        self.page.report_text(dispatch_text(world, sent, dish))
        self.page.refresh()
