"""Trips under the Residents tab: where the chosen pet can go, what it brings back, and when it is due."""
from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtWidgets import QLabel

from frontengine.show.pet_game.captions import item_label, place_label, trip_text
from frontengine.ui.page.pet_game.home_things import POSTCARD_SMALL, ThingGrid, postcard_icon
from frontengine.ui.page.wrapping_buttons import WrappingPushButton as QPushButton
from frontengine.ui.runtime_lifetime import owned_action
from frontengine.utils.multi_language.retranslate import translate, tr
from frontengine.utils.pet_game import goals, kitchen, trips
from frontengine.utils.pet_game.trips import DESTINATIONS

if TYPE_CHECKING:
    from frontengine.ui.page.pet_game.home_page import PetHomePage


def place_state(world, place) -> str:
    """One short line: locked, how often a pet has been there, or not visited yet."""
    if not goals.unlocked(world, place.unlock_level):
        return translate("pet_home_unlock_level", "home level {level}").format(level=place.unlock_level)
    card = world.progress.postcards.get(place.identifier)
    return f"× {card['count']}" if card else translate("pet_home_trip_new", "not visited yet")


def place_details(world, resident, place) -> str:
    """How long it takes, what it brings, and which dish would go along."""
    lines = [translate("pet_home_trip_details", "Takes about {minutes} min · Brings back: {souvenir}").format(
        minutes=round(place.duration_ms / 60000), souvenir=item_label(world, place.souvenir))]
    if resident is not None and not world.sandbox:
        lunch = kitchen.choose_dish(world, resident)
        lines.append(translate("pet_home_trip_lunch", "Packed lunch: {dish}").format(dish=item_label(world, lunch))
                     if lunch is not None else
                     translate("pet_home_trip_no_lunch", "There is no dish to take along. The Cookbook on the Work tab "
                                                         "shows what the pets can cook."))
    return "\n".join(lines)


class TripPanel:
    def __init__(self, page: PetHomePage) -> None:
        self.page = page
        self.lifetime = page.lifetime
        section = self.section = page.add_tab_group("pet_home_residents_section", "pet_home_trips", "Trips")
        self.hint = QLabel()
        self.hint.setWordWrap(True)
        section.add_widget(self.hint)
        self.places = ThingGrid(rows=None)
        self.places.setIconSize(POSTCARD_SMALL)
        tr(self.places, "pet_home_trips", "Trips", "setAccessibleName")
        self.places.itemSelectionChanged.connect(self.refresh_live)
        self.places.itemDoubleClicked.connect(lambda _item: self.send())
        section.add_widget(self.places)
        self.details = QLabel()
        self.details.setWordWrap(True)
        section.add_widget(self.details)
        self.send_button = tr(QPushButton(), "pet_home_trip_send", "Send on this trip")
        self.send_button.clicked.connect(self.send)
        self.recall_button = tr(QPushButton(), "pet_home_trip_recall", "Call home early")
        self.recall_button.clicked.connect(self.recall)
        section.add_inline(self.send_button, self.recall_button)

    def _resident(self):
        world = self.page.service.world
        return world.residents.get(self.page.selected_resident) if world is not None else None

    def refresh_lists(self) -> None:
        world = self.page.service.world
        if world is None:
            return
        self.places.set_things([
            (place.identifier, postcard_icon(place.identifier, place.identifier not in world.progress.postcards),
             place_label(place.identifier) + " — " + place_state(world, place)) for place in DESTINATIONS.values()])
        self.refresh_live()

    def refresh_live(self) -> None:
        world, resident = self.page.service.world, self._resident()
        if world is None:
            return
        place = DESTINATIONS.get(self.places.current_key())
        travelling = resident is not None and resident.trip is not None
        self.hint.setText(self._hint(world, resident))
        self.details.setVisible(place is not None)
        traveller = None if travelling else resident
        self.details.setText(place_details(world, traveller, place) if place is not None else "")
        self.send_button.setEnabled(place is not None and resident is not None and not travelling)
        self.send_button.setVisible(not travelling)
        self.recall_button.setVisible(travelling)

    @staticmethod
    def _hint(world, resident) -> str:
        if resident is None:
            return translate("pet_home_trip_pick", "Pick a resident to send on a trip.")
        if resident.trip is not None:
            return f"{resident.name}: {trip_text(world, resident)}"
        return translate("pet_home_trip_hint", "{name} takes a dish along and comes back with a souvenir and a postcard. "
                                               "The trip goes on while FrontEngine is closed.").format(name=resident.name)

    @owned_action
    def send(self) -> None:
        """The chosen pet leaves for the chosen place; the message says so, or what it still needs."""
        place, resident = self.places.current_key(), self._resident()
        if place not in DESTINATIONS or resident is None:
            return
        result = self.page.service.send_on_trip(resident.identifier, place)
        if result == "accepted":
            self.page.report_text(translate("pet_home_trip_left", "{name} is off: {place}").format(
                name=resident.name, place=place_label(place)))
        else:
            self.page.report(result)
        self.page.refresh()

    @owned_action
    def recall(self) -> None:
        resident = self._resident()
        if resident is not None:
            self.page.report(self.page.service.run(lambda world: trips.recall(world, resident.identifier)))
            self.page.refresh()
