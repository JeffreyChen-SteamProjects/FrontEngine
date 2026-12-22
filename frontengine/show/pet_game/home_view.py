"""Draws one home zone from world state; clicks are reported, never applied here.

The view reads the world and emits what was clicked. It never changes wallets,
tasks or furniture, so the same drawing can serve the overview page and,
later, the transparent desktop strip without either one computing rewards.
"""
from __future__ import annotations

import zlib
from time import monotonic

from PySide6.QtCore import QEvent, QPointF, QRectF, Qt, Signal
from PySide6.QtGui import QColor, QFont, QMouseEvent, QPainter, QPaintEvent, QPen
from PySide6.QtWidgets import QSizePolicy, QWidget

from frontengine.show.pet_game.decor_art import FLOOR_UNIT, paint_pattern, paint_wall, pattern_color
from frontengine.show.pet_game.furniture_art import SURFACES, aspect, item_picture, picture
from frontengine.show.pet_game.themes import floor_color, paint_sky, sky_color
from frontengine.utils.multi_language.retranslate import translate
from frontengine.utils.pet_game import merchant
from frontengine.utils.pet_game.catalog import CELL_PIXELS, NEEDS, art_name
from frontengine.utils.pet_game.resident import Activity, Resident
from frontengine.utils.pet_game.visitors import guest_identity
from frontengine.utils.pet_game.world import World

# Footprint heights in cells, so a bed reads lower than a desk at a glance.
HEIGHTS = {"bed": 1.3, "table": 1.6, "workstation": 1.9, "leisure": 1.4, "decoration": 1.5, "bath": 1.4}
COLORS = {"bed": "#7c9fd6", "table": "#c99a63", "workstation": "#8fb67a", "leisure": "#d58fb8",
          "decoration": "#6fbfb3", "bath": "#8cc8e8"}
FLOOR_HEIGHT = 16
CART_ART = "merchant_cart"
MIN_CELL = 20.0          # below this, furniture labels stop being readable
MAX_CELL = 40.0
EDGE = 2                          # pixels of the view the cells leave free
# A character stands four cells tall: 128 px on the desktop strip at 100 %, the size a desktop
# pet starts at. Furniture keeps its size, so pets read larger than the pieces they use.
SPRITE_CELLS = 4.0
CAPTION_ROOM = 34            # the name plate and a margin above the tallest pet
ZOOMS = (1.0, 1.25, 1.5, 2.0)
TOOL_ICONS = {"writing": "✎", "gardening": "❀", "crafting": "⚒", "cooking": "♨"}
PLATE_CELLS = 1.5            # the dish beside a pet that eats one
DONE_SECONDS = 4.0
AREA_COLORS = {"living": "#B8C7E6", "work": "#C9D9A5", "leisure": "#F2C6A8", "dining": "#F1DD9A",
               "clear": "#D8D2C6"}
GLYPHS = {"sleep": "Zz", "nap": "Zz", "eat": "~", "snack": "~", "work": "✎", "play": "♪",
          "relax": "☕", "wait": "…", "wander": "", "visit": "", "help": "🤝", "come": "", "tag": "🏃", "idle": "", "drag": "✋",
          "wash": "≈", "tidy": "≈", "outing": "↗"}


def resident_color(identifier: str) -> QColor:
    """A stable, readable hue per identity."""
    return QColor.fromHsv(zlib.crc32(identifier.encode("ascii")) % 360, 120, 225)


def at_home(world, zone: str) -> list:
    """The zone's residents that can be seen: everyone who is not away on a trip."""
    return [resident for resident in world.residents.values() if resident.zone == zone and resident.trip is None]


def seen(world, zone: str) -> list:
    """Everyone to draw: the residents at home, and a neighbour who dropped by."""
    guest = world.guest
    return at_home(world, zone) + ([guest] if guest is not None and guest.zone == zone else [])


class HomeView(QWidget):
    """Overview drawing. Subclasses change the backdrop and where residents appear."""

    caption_backdrop = False      # a dark plate behind names, for drawing over any desktop
    art = None                    # ResidentArt; without it residents are drawn as markers
    reduced_motion = False        # no in-between movement and no moving rain
    zoom = 1.0                    # cell size multiplier (ZOOMS); the desktop strip stays at 1
    zoomable = False              # Ctrl+wheel zooms only where the page allows it
    scroll_x = 0.0                # how far the content is shifted left; only a strip larger than its screen scrolls
    zoom_changed = Signal(float)
    _drag_enabled = False
    _area_tool: str | None = None
    edit_cancelled = Signal()
    area_painted = Signal(int, int)
    piece_hovered = Signal(str, int)
    piece_dropped = Signal(str, int)
    resident_selected = Signal(str)
    merchant_selected = Signal()
    furniture_selected = Signal(str)
    cell_clicked = Signal(int)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.world: World | None = None
        self.zone: str | None = None
        self.selected: str | None = None
        self.preview: tuple[str, int, bool, str | None] | None = None
        self._painting: tuple[int, int] | None = None
        self._piece_drag: tuple[str, float] | None = None
        self.badges: dict[str, float] = {}       # piece -> until when its "finished" tick shows
        self.badge_clock = monotonic
        self.setFixedHeight(170)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.setFocusPolicy(Qt.FocusPolicy.ClickFocus)
        self.setAccessibleName(translate("pet_home_view", "Home view"))

    def set_world(self, world: World | None, zone: str | None) -> None:
        """A wide zone keeps readable cells and scrolls instead of shrinking."""
        if world is not self.world or zone != self.zone:
            self.cancel_edit_gesture()
        self.world, self.zone = world, zone
        self._fit_width()
        self.update()

    @property
    def drag_enabled(self) -> bool:
        return self._drag_enabled

    @drag_enabled.setter
    def drag_enabled(self, enabled: bool) -> None:
        if enabled != self._drag_enabled:
            self.cancel_edit_gesture()
            self._drag_enabled = enabled

    @property
    def area_tool(self) -> str | None:
        return self._area_tool

    @area_tool.setter
    def area_tool(self, tool: str | None) -> None:
        if tool != self._area_tool:
            self.cancel_edit_gesture()
            self._area_tool = tool

    def cancel_edit_gesture(self) -> None:
        active = self._piece_drag is not None or self._painting is not None
        self._piece_drag = self._painting = None
        if active:
            self.set_preview(None)
            self.edit_cancelled.emit()

    def event(self, event: QEvent) -> bool:
        if event.type() in (QEvent.Type.Hide, QEvent.Type.UngrabMouse):
            self.cancel_edit_gesture()
        return super().event(event)

    def _fit_width(self) -> None:
        cells = self.world.zones[self.zone].width_cells if self.world is not None and self.zone in self.world.zones else 0
        self.setMinimumWidth(int(cells * MIN_CELL * self.zoom) + 2)

    def set_zoom(self, zoom: float) -> float:
        """Make cells (and everything on them) bigger; the overview then scrolls sideways."""
        self.zoom = min(ZOOMS[-1], max(ZOOMS[0], zoom))
        self._fit_width()
        self.update()
        self.zoom_changed.emit(self.zoom)
        return self.zoom

    def step_zoom(self, steps: int) -> float:
        index = min(range(len(ZOOMS)), key=lambda i: abs(ZOOMS[i] - self.zoom))
        return self.set_zoom(ZOOMS[max(0, min(len(ZOOMS) - 1, index + steps))])

    def wheelEvent(self, event) -> None:
        """Ctrl+wheel zooms; a plain wheel still scrolls the page."""
        if event.modifiers() & Qt.KeyboardModifier.ControlModifier and self.zoomable:
            self.step_zoom(1 if event.angleDelta().y() > 0 else -1)
            event.accept()
            return
        super().wheelEvent(event)

    def set_selected(self, identifier: str | None) -> None:
        self.selected = identifier
        self.update()

    def set_preview(self, preview: tuple[str, int, bool, str | None] | None) -> None:
        """(definition, cell, flipped, problem) of a placement being chosen, or None."""
        self.preview = preview
        self.update()

    def cell_width(self) -> float:
        if self.world is None or self.zone not in self.world.zones:
            return MIN_CELL
        cells = self.world.zones[self.zone].width_cells
        return max(MIN_CELL * self.zoom, min(MAX_CELL * self.zoom, (self.width() - EDGE) / cells))

    def _ground(self, top: float, bottom: float) -> QRectF:
        """The zone from its first cell to its last, and over the pixels left at the edge of the view."""
        cells = self.world.zones[self.zone].width_cells
        return QRectF(self.cell_x(0), top, self.cell_width() * cells + EDGE, bottom - top)

    def _floor_y(self) -> float:
        return self.height() - FLOOR_HEIGHT - 4

    def cell_x(self, cell: float) -> float:
        """Widget x of a (fractional) cell's left edge."""
        return cell * self.cell_width() - self.scroll_x

    def x_cell(self, x: float) -> float:
        """The (fractional) cell under a widget x."""
        return (x + self.scroll_x) / self.cell_width()

    # ----- painting ---------------------------------------------------------------

    def paintEvent(self, _event: QPaintEvent) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        if self.world is None or self.zone not in self.world.zones:
            painter.fillRect(self.rect(), self.palette().base())
            painter.end()
            return
        self.paint_backdrop(painter)
        for piece, definition in self.world.in_zone(self.zone):
            self._paint_piece(painter, piece, definition)
        if self.preview is not None:
            self._paint_preview(painter)
        self._paint_merchant(painter)
        for resident in seen(self.world, self.zone):
            self._paint_resident(painter, resident)
        painter.end()

    def paint_backdrop(self, painter: QPainter) -> None:
        """The overview shows the zone's theme, the time of day and the weather, then the floor."""
        zone = self.world.zones[self.zone]
        paint_sky(painter, QRectF(self.rect()), zone.theme, self.world.home, self.world.time_ms,
                  not self.reduced_motion)
        wall = self._pattern("wall")
        if wall is not None:
            paint_wall(painter, self._ground(0, self._floor_y()), wall, self.cell_width(), self.world.time_ms)
        self._paint_floor(painter)

    def _pattern(self, surface: str):
        """The zone's wallpaper or flooring; None for the theme's own, also while its pack is missing."""
        return self.world.catalog.patterns.get(getattr(self.world.zones[self.zone], surface))

    def _paint_floor(self, painter: QPainter) -> None:
        zone = self.world.zones[self.zone]
        width = self.cell_width()
        floor = self._ground(self._floor_y(), self._floor_y() + FLOOR_HEIGHT)
        flooring = self._pattern("floor")
        if flooring is None:
            painter.fillRect(floor, floor_color(zone.theme))
        else:                                             # down to the edge: no sky below a laid floor
            paint_pattern(painter, floor.adjusted(0, 0, 0, self.height() - floor.bottom()), flooring, FLOOR_UNIT)
        self._paint_areas(painter, floor)
        for cell in zone.restricted:
            painter.fillRect(QRectF(self.cell_x(cell), floor.top(), width, FLOOR_HEIGHT),
                             QColor(200, 70, 70, 120))
        door = QRectF(self.cell_x(zone.entrance), self._floor_y() - width * 2, width, width * 2)
        linked = self.world.crossing(self.zone) is not None
        painter.setPen(QPen(self.ink(), 2 if linked else 1, Qt.PenStyle.SolidLine if linked else Qt.PenStyle.DashLine))
        painter.drawRect(door)
        if linked:                    # a crossing point: pets may walk through to the linked zone
            painter.drawText(door, Qt.AlignmentFlag.AlignCenter, "⇄")
        if self.preview is not None:
            painter.setPen(QPen(self.palette().mid().color(), 1))
            for cell in range(zone.width_cells + 1):
                painter.drawLine(QPointF(self.cell_x(cell), floor.top()), QPointF(self.cell_x(cell), floor.bottom()))

    def _paint_areas(self, painter: QPainter, floor: QRectF) -> None:
        """Labelled stretches of floor: a coloured band with the label, and the one being painted."""
        zone, width = self.world.zones[self.zone], self.cell_width()
        bands = list(zone.areas)
        if self._painting is not None:
            first, last = sorted(self._painting)
            bands.append((first, last, self.area_tool))
        font = QFont(self.font())
        font.setPointSizeF(7.5)
        painter.setFont(font)
        for first, last, tag in bands:
            color = QColor(AREA_COLORS.get(tag, "#9A9284"))
            color.setAlpha(150)
            band = QRectF(self.cell_x(first), floor.top(), (last - first + 1) * width, FLOOR_HEIGHT)
            painter.fillRect(band, color)
            painter.setPen(QColor("#171715"))
            painter.drawText(band, Qt.AlignmentFlag.AlignCenter, translate("pet_home_area_" + tag, tag))

    def _theme(self) -> str:
        return self.world.zones[self.zone].theme

    def piece_rect(self, piece, definition) -> QRectF:
        return self.footprint_rect(piece.cell, definition)

    def footprint_rect(self, cell: int, definition) -> QRectF:
        """The footprint's width; the picture's own height when there is one, else a height per category."""
        width = self.cell_width()
        ratio = aspect(self._theme(), art_name(definition))
        height = definition.width * width * ratio if ratio is not None else HEIGHTS[definition.category] * width
        height = min(self._floor_y() - 24, height)
        return QRectF(self.cell_x(cell), self._floor_y() - height, definition.width * width, height)

    def _paint_piece(self, painter: QPainter, piece, definition) -> None:
        rect = self.piece_rect(piece, definition)
        image = picture(self._theme(), art_name(definition))
        if image is not None:
            painter.save()
            if piece.flipped:                          # mirrored about the piece's own centre
                painter.translate(rect.center().x() * 2, 0)
                painter.scale(-1, 1)
            painter.drawImage(rect, image)
            painter.restore()
        else:
            self._paint_block(painter, rect, definition)
        if piece.identifier == self.selected:
            painter.setPen(QPen(self.palette().highlight().color(), 2, Qt.PenStyle.DashLine))
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.drawRoundedRect(rect.adjusted(-2, -2, 2, 2), 5, 5)
        if image is None or piece.identifier == self.selected or self.preview is not None:
            self._paint_label(painter, rect, definition, below=image is not None)
        if piece.owner is not None and piece.owner in self.world.residents:
            painter.setPen(QPen(QColor("#1d1d1d"), 1))
            painter.setBrush(resident_color(piece.owner))
            painter.drawEllipse(QRectF(rect.right() - 10, rect.top() + 3, 7, 7))
        badge = self.piece_badge(piece, definition)
        if badge:
            self._paint_badge(painter, rect, badge)

    def piece_badge(self, piece, definition) -> str:
        """What a piece shows above it: ✓ just after a job finished there, the trade's tool while
        someone works at it, a dot while it is in use; nothing when it is free."""
        until = self.badges.get(piece.identifier)
        if until is not None and until > self.badge_clock():
            return "✓"
        if not piece.users:
            return ""
        if definition.profession is not None:
            return TOOL_ICONS.get(definition.profession, "•")
        return "•"

    def _paint_badge(self, painter: QPainter, rect: QRectF, text: str) -> None:
        size = max(14.0, self.cell_width() * 0.55)
        circle = QRectF(rect.right() - size, rect.top() - size * 0.6, size, size)
        painter.save()
        painter.setPen(QPen(QColor("#171715"), 1))
        painter.setBrush(QColor("#FFF3D9") if text != "✓" else QColor("#C9E7B0"))
        painter.drawEllipse(circle)
        font = QFont(self.font())
        font.setPointSizeF(max(7.0, size * 0.42))
        painter.setFont(font)
        painter.drawText(circle, Qt.AlignmentFlag.AlignCenter, text)
        painter.restore()

    def note_events(self, events: list) -> None:
        """A finished job ticks its station for a few seconds."""
        world = self.world
        if world is None:
            return
        for event in events:
            if event.get("kind") != "settled":
                continue
            station = event.get("station")
            if station in world.furniture:
                self.badges[station] = self.badge_clock() + DONE_SECONDS
        self.update()

    def _paint_block(self, painter: QPainter, rect: QRectF, definition) -> None:
        """Pieces without a picture: a block in the category's colour."""
        color = QColor(COLORS[definition.category])
        if not definition.solid:
            color.setAlpha(170)
        painter.setPen(QPen(color.darker(140), 1))
        painter.setBrush(color)
        painter.drawRoundedRect(rect, 4, 4)

    def _paint_label(self, painter: QPainter, rect: QRectF, definition, below: bool) -> None:
        font = QFont(self.font())
        font.setPointSizeF(max(7.5, min(10.0, self.cell_width() / 2.5)))
        painter.setFont(font)
        label = painter.fontMetrics().elidedText(translate(definition.label_key, definition.fallback),
                                                 Qt.TextElideMode.ElideRight, int(rect.width()) - 4)
        if below:                                      # on a plate over the picture's lower edge
            plate = QRectF(rect.left(), rect.bottom() - 18, rect.width(), 16)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(255, 255, 255, 200))
            painter.drawRoundedRect(plate, 4, 4)
            painter.setPen(QColor("#1d1d1d"))
            painter.drawText(plate, Qt.AlignmentFlag.AlignCenter, label)
            return
        painter.setPen(QColor("#1d1d1d"))
        painter.drawText(rect.adjusted(2, 2, -2, -2), Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap, label)

    def _paint_preview(self, painter: QPainter) -> None:
        definition_id, cell, _flipped, problem = self.preview
        definition = self.world.catalog.furniture.get(definition_id)
        if definition is None:
            return
        rect = self.footprint_rect(cell, definition)
        color = QColor(70, 170, 90, 110) if problem is None else QColor(210, 60, 60, 120)
        painter.setPen(QPen(color.darker(150), 2, Qt.PenStyle.DashLine))
        painter.setBrush(color)
        painter.drawRect(rect)
        if problem is not None:
            painter.setPen(self.ink())
            painter.drawText(QRectF(rect.left() - 60, 2, rect.width() + 120, 18), Qt.AlignmentFlag.AlignCenter,
                             translate("pet_home_problem_" + problem, problem))

    def resident_x_milli(self, resident) -> float:
        """Where to draw a resident; the desktop strip interpolates between world steps."""
        return resident.x_milli

    def _sprite_size(self, resident) -> tuple[float, float] | None:
        """Width and height of the resident's character on screen, or None when drawn as a marker."""
        renderer = self.art.renderer(resident.identifier) if self.art is not None else None
        if renderer is None:
            return None
        canvas_width, canvas_height = renderer.character.canvas
        height = min(self.cell_width() * SPRITE_CELLS, self.sprite_room())
        return canvas_width * height / canvas_height, height

    def sprite_room(self) -> float:
        """The tallest a pet may be drawn: the room above the floor, less the name plate.

        The overview is a fixed 170 px band whose cells grow with zoom, so a pet four cells tall
        would leave it; there it is capped. The desktop strip is tall enough not to cap."""
        return max(16.0, self._floor_y() - CAPTION_ROOM)

    def resident_box(self, resident) -> QRectF:
        """Where the resident is drawn and clicked: its character standing on the floor, or the marker."""
        width = self.cell_width()
        x = self.cell_x(self.resident_x_milli(resident) / 1000 / CELL_PIXELS)
        size = self._sprite_size(resident)
        if size is not None:
            floor = self._floor_y() - self._rest_height(resident)
            return QRectF(x - size[0] / 2, floor - size[1], size[0], size[1])
        radius = self.resident_radius()
        center_y = self._floor_y() - max(8.0, width * 0.55)
        return QRectF(x - radius, center_y - radius, radius * 2, radius * 2)

    def _rest_height(self, resident) -> float:
        """How far above the floor a resident using a bed or armchair rests (its surface in the picture)."""
        activity = resident.activity
        if activity is None or activity.phase != "using" or activity.furniture is None:
            return 0.0
        piece = self.world.furniture.get(activity.furniture)
        surface = SURFACES.get(piece.definition) if piece is not None else None
        if surface is None or picture(self._theme(), art_name(self.world.definition(piece))) is None:
            return 0.0
        return self.piece_rect(piece, self.world.definition(piece)).height() * surface

    def resident_center(self, resident) -> QPointF:
        return self.resident_box(resident).center()

    def _paint_body(self, painter: QPainter, resident) -> None:
        frame = self.art.frame(resident, still=self.reduced_motion) if self.art is not None else None
        box = self.resident_box(resident)
        if frame is not None and self._sprite_size(resident) is not None:
            painter.setOpacity(0.4 if resident.away or resident.parked else 1.0)
            painter.drawImage(box, frame)
            painter.setOpacity(1.0)
            if resident.identifier == self.selected:
                painter.setPen(QPen(self.palette().highlight().color(), 2, Qt.PenStyle.DashLine))
                painter.setBrush(Qt.BrushStyle.NoBrush)
                painter.drawRoundedRect(box, 6, 6)
            return
        color = resident_color(resident.identifier)
        if resident.away or resident.parked:
            color.setAlpha(90)
        painter.setPen(QPen(self.palette().highlight().color(), 3) if resident.identifier == self.selected
                       else QPen(color.darker(160), 1))
        painter.setBrush(color)
        painter.drawEllipse(box)

    def plate_rect(self, resident) -> QRectF:
        """Where the dish of a pet that eats one is drawn: at its feet, on the side it faces."""
        size = min(self.cell_width() * PLATE_CELLS, self.sprite_room() / 2)
        x = self.resident_box(resident).center().x() + resident.facing * size * 0.9
        return QRectF(x - size / 2, self._floor_y() - size, size, size)

    def _paint_plate(self, painter: QPainter, resident) -> None:
        activity = resident.activity
        if activity is None or activity.dish is None or activity.phase != "using":
            return
        image = item_picture(activity.dish)
        if image is not None:
            painter.drawImage(self.plate_rect(resident), image)

    def cart_rect(self) -> QRectF:
        """Where the travelling merchant's cart stands; empty while it is not in this zone."""
        cell = merchant.stand(self.world, self.zone) if self.world is not None else None
        ratio = aspect(self._theme(), CART_ART) if cell is not None else None
        if ratio is None:
            return QRectF()
        width = merchant.CART_CELLS * self.cell_width()
        height = min(self._floor_y() - 24, width * ratio)
        return QRectF(self.cell_x(cell), self._floor_y() - height, width, height)

    def merchant_pet(self):
        """The merchant beside its cart, drawn like any pet; None while it is away."""
        cell = merchant.stand(self.world, self.zone) if self.world is not None else None
        if cell is None:
            return None
        inwards = cell > self.world.zones[self.zone].entrance          # it stands on the side facing the entrance
        beside = (cell - 1 if inwards else cell + merchant.CART_CELLS + 1) * CELL_PIXELS * 1000
        pet = Resident(guest_identity(merchant.MERCHANT), translate("pet_home_merchant_name", "Merchant"), self.zone,
                       beside, dict.fromkeys(NEEDS, 100), facing=-1 if inwards else 1)
        pet.activity = Activity("idle", "", phase="using")
        return pet

    def _paint_merchant(self, painter: QPainter) -> None:
        pet, image = self.merchant_pet(), picture(self._theme(), CART_ART)
        if pet is None or image is None:
            return
        painter.drawImage(self.cart_rect(), image)
        self._paint_resident(painter, pet)

    def _paint_resident(self, painter: QPainter, resident) -> None:
        self._paint_body(painter, resident)
        self._paint_plate(painter, resident)
        kind = resident.activity.kind if resident.activity is not None else "idle"
        caption = resident.name + (" " + GLYPHS.get(kind, "") if GLYPHS.get(kind) else "")
        box = self.caption_rect(resident)
        caption = painter.fontMetrics().elidedText(caption, Qt.TextElideMode.ElideRight,
                                                   max(0, int(box.width()) - 10))
        if self.caption_backdrop or self._pattern("wall") is not None:      # readable on any wallpaper
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(0, 0, 0, 150))
            plate = painter.fontMetrics().horizontalAdvance(caption) + 10
            painter.drawRoundedRect(QRectF(box.center().x() - plate / 2, box.top(), plate, box.height()), 5, 5)
            painter.setPen(QColor("white"))
        else:
            painter.setPen(self.ink())
        painter.drawText(box, Qt.AlignmentFlag.AlignCenter, caption)

    def ink(self) -> QColor:
        """Text colour that stays readable on the sky, whichever theme the window wears: the sky is
        bright by day in the dark theme too, where the palette's own text is white."""
        if self.world is None or self.zone not in self.world.zones:
            return self.palette().text().color()
        wall = self._pattern("wall")
        sky = sky_color(self.world.zones[self.zone].theme, self.world.time_ms, False) if wall is None \
            else pattern_color(wall)
        light = sum(weight * (channel / 255) ** 2.2 for weight, channel in zip(
            (.2126, .7152, .0722), (sky.red(), sky.green(), sky.blue())))
        return QColor(14, 14, 14) if light > .19 else QColor(255, 255, 255)     # the higher contrast of the two

    def resident_radius(self) -> float:
        return max(7.0, self.cell_width() * 0.5)

    def caption_rect(self, resident) -> QRectF:
        box = self.resident_box(resident)
        caption = QRectF(box.center().x() - 70, box.top() - 20, 140, 18)
        if box.right() < 0 or box.left() > self.width():
            return caption
        caption.setWidth(min(caption.width(), self.width()))
        caption.moveLeft(max(0.0, min(caption.left(), self.width() - caption.width())))
        return caption

    # ----- input -----------------------------------------------------------------------

    def _drag_cell(self, event: QMouseEvent) -> int:
        _identifier, grab = self._piece_drag
        return max(0, int(round(self.x_cell(event.position().x() - grab))))

    def _floor_cell(self, x: float) -> int:
        cells = self.world.zones[self.zone].width_cells
        return max(0, min(cells - 1, int(self.x_cell(x))))

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if self._painting is not None:
            self._painting = (self._painting[0], self._floor_cell(event.position().x()))
            self.update()
            return
        if self._piece_drag is not None:
            self.piece_hovered.emit(self._piece_drag[0], self._drag_cell(event))
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() != Qt.MouseButton.LeftButton:
            super().mouseReleaseEvent(event)
            return
        if self._painting is not None:
            first, last = sorted(self._painting)
            self._painting = None
            self.update()
            self.area_painted.emit(first, last)
            return
        if self._piece_drag is not None:
            identifier, cell = self._piece_drag[0], self._drag_cell(event)
            self._piece_drag = None
            self.piece_dropped.emit(identifier, cell)
            return
        super().mouseReleaseEvent(event)

    def _select_furniture(self, point: QPointF, dragging: bool = False) -> bool:
        for piece, definition in self.world.in_zone(self.zone):
            bounds = self.piece_rect(piece, definition)
            if bounds.contains(point):
                if dragging:
                    self._piece_drag = (piece.identifier, point.x() - bounds.left())
                self.furniture_selected.emit(piece.identifier)
                return True
        return False

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if self.world is None or self.zone not in self.world.zones or event.button() != Qt.MouseButton.LeftButton:
            super().mousePressEvent(event)
            return
        point = event.position()
        self.cancel_edit_gesture()
        if self.area_tool is not None:
            cell = self._floor_cell(point.x())
            self._painting = (cell, cell)
            self.update()
            return
        if self.drag_enabled and self._select_furniture(point, dragging=True):
            return
        for resident in sorted(at_home(self.world, self.zone), key=lambda item: item.identifier):
            if self.resident_box(resident).adjusted(-3, -3, 3, 3).contains(point):
                self.resident_selected.emit(resident.identifier)
                return
        if self.cart_rect().contains(point):
            self.merchant_selected.emit()
            return
        if self.preview is None and self._select_furniture(point):
            return
        cell = int(self.x_cell(point.x()))
        if 0 <= cell < self.world.zones[self.zone].width_cells:
            self.cell_clicked.emit(cell)
