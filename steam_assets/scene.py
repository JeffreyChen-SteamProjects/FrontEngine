"""
The desktop the store pictures and the trailer are taken on.

A painted wallpaper, a few sample files made on the spot and the overlays FrontEngine really
opens for them. Nothing of the machine that renders is in the picture: not its wallpaper, its
files or its screen names. The overlays are composed at their own places over the wallpaper,
because offscreen windows never share one screen buffer.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from pathlib import Path

from PySide6.QtCore import QEvent, QMimeData, QPoint, QPointF, QRect, QRectF, QSize, Qt, QUrl
from PySide6.QtGui import (QColor, QDragEnterEvent, QDragMoveEvent, QDropEvent, QFont, QImage, QLinearGradient,
                           QMouseEvent, QPainter, QPen, QPolygonF)
from PySide6.QtWidgets import QApplication, QWidget

SCREEN = QSize(1920, 1080)
TASK_BAR = 48
VIDEO_SECONDS = 8.0
VIDEO_SIZE = QSize(512, 288)      # small enough to open beside the window at its own size
VIDEO, POSTER, ANIMATION = "Harbour at dusk.mp4", "Desert poster.png", "Carousel.gif"
CAROUSEL_FRAMES = 24
_CAROUSEL_SIDE = 260


# ----- pictures painted here --------------------------------------------------------------------

def _ridge(painter: QPainter, width: int, base: float, swing: float, phase: float, color: str, floor: float) -> None:
    """One line of hills across the picture, filled down to ``floor``."""
    points = [QPointF(x, base - swing * sum(math.sin(x / width * math.tau * wave + phase * (index + 1)) / (index + 1.4)
                                            for index, wave in enumerate((1.1, 2.7, 5.3))))
              for x in range(0, width + 8, 8)]
    painter.setBrush(QColor(color))
    painter.drawPolygon(QPolygonF([*points, QPointF(width, floor), QPointF(0, floor)]))


def _canvas(width: int, height: int, top: str, bottom: str) -> tuple[QImage, QPainter]:
    image = QImage(width, height, QImage.Format.Format_ARGB32)
    painter = QPainter(image)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    sky = QLinearGradient(0, 0, 0, height)
    sky.setColorAt(0, QColor(top))
    sky.setColorAt(1, QColor(bottom))
    painter.fillRect(image.rect(), sky)
    painter.setPen(Qt.PenStyle.NoPen)
    return image, painter


def wallpaper(scale: float = 1.0) -> QImage:
    """The desktop picture, painted at ``scale`` times the size of the screen."""
    width, height = SCREEN.width(), SCREEN.height()
    image, painter = _canvas(math.ceil(width * scale), math.ceil(height * scale), "#263E54", "#C4B09E")
    painter.scale(scale, scale)
    for base, swing, phase, color in ((700, 60, .4, "#70828E"), (800, 70, 1.9, "#4A6270"),
                                      (920, 60, 3.1, "#2C424E"), (1010, 40, 4.4, "#1A2A34")):
        _ridge(painter, width, base, swing, phase, color, height)
    painter.end()
    return image


def harbour(seconds: float, width: int = 1280, height: int = 720) -> QImage:
    """The sample video at one moment: a sun over water that comes round to where it began."""
    image, painter = _canvas(width, height, "#1C204A", "#F48C5C")
    turn = math.tau * seconds / VIDEO_SECONDS
    x, y, size = width * (.5 + .2 * math.sin(turn)), height * (.34 + .05 * math.cos(turn)), width * .048
    painter.setBrush(QColor("#FFE2A0"))
    painter.drawEllipse(QPointF(x, y), size, size)
    horizon = height * .68
    painter.setBrush(QColor("#2E2C60"))
    painter.drawRect(QRectF(0, horizon, width, height - horizon))
    painter.setBrush(QColor("#FFC48C"))
    for row in range(9):
        half = width * (.04 + .014 * row + .01 * math.sin(2 * turn + row * 2.1))
        painter.drawRoundedRect(QRectF(x - half, height * (.7 + .032 * row), 2 * half, height * .009), 3, 3)
    _ridge(painter, width, height * .655, height * .03, 2.2, "#18183A", horizon + 2)
    painter.end()
    return image


def poster() -> QImage:
    width, height = 900, 1200
    image, painter = _canvas(width, height, "#FAD678", "#F6B05C")
    painter.setBrush(QColor("#FFF6D6"))
    painter.drawEllipse(QRectF(520, 150, 220, 220))
    for base, swing, phase, color in ((720, 60, .8, "#D87846"), (860, 70, 2.4, "#A04A3E"), (1010, 50, 4.0, "#5C2C3A")):
        _ridge(painter, width, base, swing, phase, color, height)
    painter.end()
    return image.scaled(300, 400, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)


def _write_animation(path: Path) -> None:
    from PIL import Image, ImageDraw
    frames, middle = [], _CAROUSEL_SIDE / 2
    for number in range(CAROUSEL_FRAMES):
        frame = Image.new("RGB", (_CAROUSEL_SIDE, _CAROUSEL_SIDE), "#1E6860")
        draw = ImageDraw.Draw(frame)
        for seat in range(6):
            angle = math.tau * (number / CAROUSEL_FRAMES / 3 + seat / 6)      # every second seat is alike
            x, y, r = middle + 74 * math.cos(angle), middle + 74 * math.sin(angle), 17 + 4 * (seat % 2)
            draw.ellipse((x - r, y - r, x + r, y + r), fill="#EEF4D6" if seat % 2 else "#FAB262")
        frames.append(frame)
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=60, loop=0)


@dataclass(frozen=True)
class Media:
    """Paths relative to the staging folder, so no page shows where that folder is."""
    video: Path
    poster: Path
    animation: Path
    wallpaper: Path


def write_media(folder: Path, record_video) -> Media:
    """Make the sample files; ``record_video(path, picture, seconds)`` writes the film among them."""
    folder.mkdir(parents=True, exist_ok=True)
    media = Media(folder / VIDEO, folder / POSTER, folder / ANIMATION, folder / "wallpaper.png")
    wallpaper().save(str(media.wallpaper))
    poster().save(str(media.poster))
    _write_animation(media.animation)
    record_video(media.video, harbour, VIDEO_SECONDS)
    return media


# ----- the desktop ------------------------------------------------------------------------------

@dataclass
class Camera:
    """What part of the desktop is in the picture: 1.0 is all of it."""
    zoom: float = 1.0
    x: float = SCREEN.width() / 2
    y: float = SCREEN.height() / 2

    def corner(self) -> QPointF:
        width, height = SCREEN.width() / self.zoom, SCREEN.height() / self.zoom
        return QPointF(max(0.0, min(SCREEN.width() - width, self.x - width / 2)),
                       max(0.0, min(SCREEN.height() - height, self.y - height / 2)))


class Desktop:
    """FrontEngine's real main window and real overlays, seen together on the painted wallpaper."""

    def __init__(self, window, media: Media, film_time=None) -> None:
        """``film_time`` gives the seconds the moving overlays are to show; without it they play by themselves."""
        self.window, self.media, self.film_time = window, media, film_time
        self.wallpaper = QImage(str(media.wallpaper))
        self.canvas = window.stage.canvas
        self.canvas.set_wallpaper(self.wallpaper)
        if film_time is not None:
            self._play_videos_on_film_time()

    def _play_videos_on_film_time(self) -> None:
        """A decoder runs by the wall clock, which a film frame does not: ask the painted film instead."""
        from frontengine.ui.stage import picture
        played = picture._last_frame

        def last_frame(widget: QWidget):
            return harbour(self.film_time()) if hasattr(widget, "videoSink") else played(widget)
        picture._last_frame = last_frame

    def layers(self) -> list:
        """The overlays that are on the screen, the lowest first."""
        return [layer for layer in self.window.stage._sorted_layers() if layer.alive and layer.widget.isVisible()]

    def layer_of(self, name: str):
        return next(layer for layer in self.layers() if name in layer.entry.title)

    def refresh(self) -> None:
        """Bring the moving overlays to film time and the miniature up to date."""
        if self.film_time is not None:
            for layer in self.layers():
                movie = getattr(layer.widget, "movie", None)
                if movie is not None:
                    movie.setPaused(True)
                    movie.jumpToFrame(int(self.film_time() * 16) % CAROUSEL_FRAMES)
        self.window.stage.refresh()

    # --- the picture
    def image(self, camera: Camera | None = None, show_window: bool = True) -> QImage:
        from frontengine.ui.stage.picture import picture_of
        camera = camera or Camera()
        image = QImage(SCREEN, QImage.Format.Format_ARGB32)
        painter = QPainter(image)
        painter.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform
                               | QPainter.RenderHint.TextAntialiasing)
        painter.scale(camera.zoom, camera.zoom)
        painter.translate(-camera.corner())
        painter.drawImage(QRect(QPoint(), SCREEN), self.wallpaper)
        painter.fillRect(0, SCREEN.height() - TASK_BAR, SCREEN.width(), TASK_BAR, QColor(24, 26, 30, 235))
        if show_window:
            self._draw_window(painter)
        for layer in self.layers():                      # overlays stay above other windows
            shown = picture_of(layer.widget, layer.rect.size() * camera.zoom)
            if shown is not None:
                painter.drawImage(QRectF(layer.rect), shown)
        painter.end()
        return image

    def _draw_window(self, painter: QPainter) -> None:
        frame = self.window.geometry()
        painter.setPen(Qt.PenStyle.NoPen)
        for reach in range(18, 0, -3):
            painter.setBrush(QColor(0, 0, 0, 14))
            painter.drawRoundedRect(QRectF(frame).adjusted(-reach, -reach + 6, reach, reach + 6), 10, 10)
        painter.save()
        painter.translate(frame.topLeft())
        self.window.render(painter, QPoint(0, 0))
        painter.restore()
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(QColor(0, 0, 0, 150), 1))
        painter.drawRect(QRectF(frame))

    def show_solid(self) -> None:
        """The media pages start at 20 % opacity, which says little in a picture: set theirs to 100 %."""
        for page in (self.window.video_setting_ui, self.window.image_setting_ui, self.window.gif_setting_ui):
            page.opacity_slider.setValue(100)

    # --- the hand on the miniature
    def on_stage(self, desktop_point: QPoint) -> QPointF:
        """Where a place on the real screen is inside the canvas."""
        return self.canvas.to_stage(QRect(desktop_point, QSize(1, 1))).topLeft()

    def on_screen(self, widget: QWidget, local: QPointF) -> QPointF:
        """Where a point of a widget is on the real screen."""
        return QPointF(self.window.pos()) + QPointF(widget.mapTo(self.window, QPoint(0, 0))) + local

    def drag_file(self, path: Path, point: QPointF, stage: str) -> None:
        """One step of a file being dragged over the miniature: ``enter``, ``move`` or ``drop``."""
        data = QMimeData()
        data.setUrls([QUrl.fromLocalFile(str(path))])
        actions, button, keys = Qt.DropAction.CopyAction, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier
        if stage == "drop":
            event = QDropEvent(point, actions, data, button, keys)
        else:
            kind = QDragEnterEvent if stage == "enter" else QDragMoveEvent
            event = kind(point.toPoint(), actions, data, button, keys)
        QApplication.sendEvent(self.canvas, event)

    def mouse(self, kind: QEvent.Type, point: QPointF) -> None:
        released = kind == QEvent.Type.MouseButtonRelease
        event = QMouseEvent(kind, point, QPointF(self.canvas.mapToGlobal(point.toPoint())),
                            Qt.MouseButton.NoButton if kind == QEvent.Type.MouseMove else Qt.MouseButton.LeftButton,
                            Qt.MouseButton.NoButton if released else Qt.MouseButton.LeftButton,
                            Qt.KeyboardModifier.NoModifier)
        QApplication.sendEvent(self.canvas, event)

    def put(self, path: Path, rect: QRect, opacity: int = 100) -> None:
        """Without filming it: drop a file on the miniature and give it this place."""
        self.window._drop_on_stage(str(path), rect.center())
        layer = self.layer_of(path.stem)
        layer.put(rect)
        layer.entry.set_opacity(opacity)

    def write(self, text: str, rect: QRect, points: int = 40) -> None:
        """A line of outlined white text on the desktop, through the Text page."""
        from frontengine.ui.page.utils import select_item_id
        page = self.window.text_setting_ui
        page.font_family_combobox.setCurrentFont(QFont("Segoe UI"))
        select_item_id(page.text_color_combobox, "White")
        page.outline_checkbox.setChecked(True)
        select_item_id(page.outline_color_combobox, "Black")
        page.line_edit.setText(text)
        page.font_size_slider.setValue(points)
        page.opacity_slider.setValue(100)
        page.start()
        self.layers()[-1].put(rect)
