"""The Collection tab: every piece of furniture and how to get it, what the pets made, and the photo album."""
from __future__ import annotations

from frontengine.ui.page.wrapping_buttons import WrappingPushButton as QPushButton

from pathlib import Path
from typing import TYPE_CHECKING

from frontengine.ui.runtime_lifetime import owned_action

from PySide6.QtCore import QSize, Qt, QUrl
from PySide6.QtGui import QDesktopServices, QIcon, QImage, QPixmap
from PySide6.QtWidgets import QLabel

from frontengine.show.pet_game.captions import place_label
from frontengine.ui.page.pet_game.goals_panel import ALBUM_FOLDER
from frontengine.ui.page.pet_game.home_things import POSTCARD, ThingGrid, postcard_icon, thing_icon
from frontengine.utils.multi_language.retranslate import translate, tr
from frontengine.utils.pet_game import goals, merchant
from frontengine.utils.pet_game.catalog import FURNITURE_PREFIX
from frontengine.utils.pet_game.trips import DESTINATIONS

if TYPE_CHECKING:
    from frontengine.ui.page.pet_game.home_page import PetHomePage

MAX_PHOTOS = 24


def owned_count(world, identifier: str) -> int:
    return world.stored(identifier) + sum(1 for piece in world.furniture.values() if piece.definition == identifier)


def how_to_get(world, definition) -> str:
    """One short line: owned, a starter piece, made at a workstation, locked, or its price."""
    owned = owned_count(world, definition.identifier)
    if owned:
        return translate("pet_home_owned", "owned × {count}").format(count=owned)
    if definition.essential:
        return translate("pet_home_starter_piece", "comes with every home")
    if any(FURNITURE_PREFIX + definition.identifier in recipe.outputs for recipe in world.catalog.recipes.values()):
        return translate("pet_home_made_at_station", "made at a workstation")
    if merchant.refusal(world, definition) is not None:
        return translate("pet_home_from_merchant", "from the travelling merchant")
    if not goals.unlocked(world, definition.unlock_level):
        return translate("pet_home_unlock_level", "home level {level}").format(level=definition.unlock_level)
    return translate("pet_home_price_short", "{price} coins").format(price=world.coin_amount(definition.price))


def creations(world) -> list[tuple[str, int]]:
    """``(recipe id, units finished)`` for every job, from the home's own counters."""
    return [(identifier, world.progress.stats.get("settled:" + identifier, 0))
            for identifier in world.catalog.recipes]


def postcard_line(world, destination: str) -> str:
    """Where it is from, how many times pets went, and who sent the last one."""
    card = world.progress.postcards[destination]
    sender = world.residents.get(card["resident"])
    caption = f"× {card['count']} · " + translate("pet_home_postcard_day", "day {day}").format(day=card["day"])
    return place_label(destination) + " — " + (f"{caption} · {sender.name}" if sender is not None else caption)


def album_photos(folder: Path, limit: int = MAX_PHOTOS) -> list[Path]:
    """The newest photos the home took; nothing outside the album folder is listed."""
    if not folder.is_dir():
        return []
    photos = [path for path in folder.glob("*.png") if path.is_file() and path.parent == folder]
    return sorted(photos, key=lambda path: path.stat().st_mtime, reverse=True)[:limit]


class CollectionPanel:
    def __init__(self, page: PetHomePage) -> None:
        self.page = page
        self.lifetime = page.lifetime
        self._thumbnails: dict[tuple[str, float], QIcon] = {}
        section = self.section = page.add_section("pet_home_collection_section", "Collection")
        self.count = QLabel()
        self.count.setWordWrap(True)
        section.add_widget(self.count)
        self.encyclopedia = ThingGrid(rows=None)
        section.add_widget(self.encyclopedia, "pet_home_encyclopedia", "Furniture guide")
        self.made = ThingGrid(rows=None)
        section.add_widget(self.made, "pet_home_creations", "What the pets made")
        self.postcards = ThingGrid(rows=None, empty=(
            "pet_home_postcards_empty", "No postcards yet. Trips are on the Residents tab."))
        self.postcards.setIconSize(POSTCARD)
        section.add_widget(self.postcards, "pet_home_postcards", "Travel album")
        self.photos = ThingGrid(rows=None, empty=(
            "pet_home_album_empty", "No photos yet. Take one on the Goals tab."))
        self.photos.setIconSize(QSize(96, 64))
        section.add_widget(self.photos, "pet_home_album", "Album")
        self.open_album = tr(QPushButton(), "pet_home_open_album", "Open the album folder")
        self.open_album.clicked.connect(self._open_album)
        section.add_inline(self.open_album)

    def folder(self) -> Path:
        return self.page.lifetime.storage.directory / ALBUM_FOLDER

    def refresh_lists(self) -> None:
        world, zone = self.page.service.world, self.page.zone
        if world is None:
            return
        theme = world.zones[zone].theme if zone else "warm_home"
        definitions = list(world.catalog.furniture.values())
        owned = sum(1 for definition in definitions if owned_count(world, definition.identifier))
        self.count.setText(translate("pet_home_collection", "Furniture collection: {owned} of {total}")
                           .format(owned=owned, total=len(definitions)))
        self.encyclopedia.set_things([
            (definition.identifier, thing_icon(FURNITURE_PREFIX + definition.identifier, theme),
             translate(definition.label_key, definition.fallback) + " — " + how_to_get(world, definition))
            for definition in definitions])
        self.made.set_things([
            (identifier, thing_icon("recipe:" + identifier),
             translate(world.catalog.recipes[identifier].label_key, world.catalog.recipes[identifier].fallback)
             + " — × " + str(count))
            for identifier, count in creations(world)])
        self.postcards.set_things([(place, postcard_icon(place), postcard_line(world, place))
                                   for place in DESTINATIONS if place in world.progress.postcards])
        self.photos.set_things([(str(path), self._thumbnail(path), path.stem) for path in album_photos(self.folder())])

    def _thumbnail(self, path: Path) -> QIcon:
        key = (str(path), path.stat().st_mtime)
        if key not in self._thumbnails:
            image = QImage(str(path))
            pixmap = QPixmap.fromImage(image.scaled(192, 128, Qt.AspectRatioMode.KeepAspectRatio,
                                                    Qt.TransformationMode.SmoothTransformation)) if not image.isNull() else QPixmap()
            self._thumbnails[key] = QIcon(pixmap)
        return self._thumbnails[key]

    @owned_action
    def _open_album(self) -> None:
        folder = self.folder()
        folder.mkdir(exist_ok=True)
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(folder)))
