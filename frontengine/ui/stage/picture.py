"""A small picture of what an overlay is showing right now.

An overlay is drawn straight into a small image instead of being photographed at full
size and shrunk, so following a layer that covers a 4K screen costs about what the
picture on the stage is worth. What cannot be drawn that way gives its last frame.
"""
from __future__ import annotations

from typing import Optional

from PySide6.QtCore import QPoint, QSize, Qt
from PySide6.QtGui import QImage, QPainter
from PySide6.QtWidgets import QWidget

from frontengine.show.base_widget import BaseWidget
from frontengine.utils.logging.loggin_instance import front_engine_logger


def picture_of(widget: QWidget, size: QSize) -> Optional[QImage]:
    """``widget`` drawn at ``size`` with its own opacity; None when it has nothing to give yet."""
    if size.isEmpty() or widget.width() < 1 or widget.height() < 1:
        return None
    try:
        frame = _last_frame(widget)
        if frame is not None:
            return _framed(frame, size, widget)
        return _drawn(widget, size)
    except Exception as error:  # an overlay's own drawing failed: the stage shows its outline instead
        front_engine_logger.debug(f"[Stage] no picture of {type(widget).__name__}: {error!r}")
        return None


def _last_frame(widget: QWidget) -> Optional[QImage]:
    """The frame of something the graphics card draws; None for a widget that can draw itself."""
    if hasattr(widget, "media_player") and hasattr(widget, "videoSink"):
        return widget.videoSink().videoFrame().toImage()
    if hasattr(widget, "grabFramebuffer"):
        return widget.grabFramebuffer()
    if hasattr(widget, "page") and hasattr(widget, "setHtml"):
        return widget.grab().toImage()
    return None


def _framed(frame: QImage, size: QSize, widget: QWidget) -> Optional[QImage]:
    """The frame as the overlay shows it: in its shape, with black beside it if the window has another."""
    if frame.isNull():
        return None
    shape = widget.aspectRatioMode() if hasattr(widget, "aspectRatioMode") else Qt.AspectRatioMode.IgnoreAspectRatio
    shown = frame.scaled(size, shape, Qt.TransformationMode.SmoothTransformation)
    image, opacity = _blank(size), getattr(widget, "opacity", 1.0)
    painter = QPainter(image)
    painter.setOpacity(max(0.0, min(1.0, float(opacity))) if isinstance(opacity, (int, float)) else 1.0)
    if hasattr(widget, "aspectRatioMode"):
        painter.fillRect(image.rect(), Qt.GlobalColor.black)
    painter.drawImage((size.width() - shown.width()) // 2, (size.height() - shown.height()) // 2, shown)
    painter.end()
    return image


def _blank(size: QSize) -> QImage:
    image = QImage(size, QImage.Format.Format_ARGB32_Premultiplied)
    image.fill(Qt.GlobalColor.transparent)
    return image


def _drawn(widget: QWidget, size: QSize) -> QImage:
    image = _blank(size)
    painter = QPainter(image)
    try:
        painter.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        painter.scale(size.width() / widget.width(), size.height() / widget.height())
        if isinstance(widget, BaseWidget):
            if widget.background_color is not None:
                painter.fillRect(widget.rect(), widget.background_color)
            painter.setOpacity(widget.opacity)
            widget.draw_content(painter)
        else:
            widget.render(painter, QPoint(), renderFlags=QWidget.RenderFlag.DrawChildren)
    finally:
        painter.end()
    return image
