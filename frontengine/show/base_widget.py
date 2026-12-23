from abc import abstractmethod
from typing import Optional

from PySide6.QtCore import QRect, Qt, QTimer
from PySide6.QtGui import QColor, QGuiApplication, QImage, QPainter
from PySide6.QtWidgets import QWidget

from frontengine.show.window_helpers import apply_overlay_window_flags, load_overlay_icon
from frontengine.user_setting.user_setting_file import get_overlay_geometry, save_overlay_geometry, user_setting_dict
from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.screen_privacy import capture_affinity
from frontengine.utils.power_mode.power_mode import DEFAULT_TIER, normalize_tier, tier_render_scale


class BaseWidget(QWidget):
    """
    BaseWidget: 提供共用 UI 屬性與事件處理的基底類別
    BaseWidget: Base class providing shared UI attributes and event handling
    """

    # A layer that covers a whole monitor with a mostly see-through flat fill sets this, and is
    # then always painted by Qt, never through the GPU compositor. On that path the transparency
    # has to survive all the way to the desktop compositor; on some GPUs and drivers it did not,
    # and the see-through pixels came out black - the whole screen went dark. A flat fill gains
    # nothing from the GPU. Eye care and the focus dimmer use it.
    software_only: bool = False

    # A tool the user is working with right now (drawing, measuring, pointing at things) sets this:
    # smart pause then leaves it on screen. Those tools are used over full-screen programs - a slide
    # show above all - so standing down for one took them away mid-use.
    stays_while_paused: bool = False

    def __init__(self, draw_location_x: int = 0, draw_location_y: int = 0):
        super().__init__()
        self.draw_location_x: int = draw_location_x
        self.draw_location_y: int = draw_location_y
        self.opacity: float = 0.2
        # 鎖定＝點擊穿透；解鎖後可用拖曳擺位（見 window_helpers.set_overlay_locked）
        # Locked means click-through; unlocked overlays can be dragged into place.
        self.overlay_locked: bool = True
        self.overlay_lockable: bool = True
        # 自己處理滑鼠的覆蓋層（畫筆、白板、框選、量尺、寵物）要把這個關掉。
        # 不關的話，使用者一在上面拖曳，基底的「拖曳擺位」就把整個視窗一起搬走：
        # 畫布滑出畫面，框選還會擷取到跟選取範圍不同的區域。
        # Overlays that handle the mouse themselves - pen, whiteboard, region
        # select, ruler, pet - switch this off. Otherwise dragging to draw also
        # drags the window: the canvas slides off screen, and region capture
        # grabs an area other than the one that was selected.
        self.overlay_draggable: bool = True
        # 位置記憶是以類別名稱為鍵的，也就是「同一類共用一份」。每個實例位置
        # 各異的（便利貼、寵物）要關掉，否則會全部被拉到同一個位置與大小。
        # The remembered geometry is keyed by class name, i.e. shared by every
        # instance of that kind. Overlays whose instances each have their own
        # place - sticky notes, the pet - switch it off, or they all snap to one
        # position and size.
        self.overlay_remembers_geometry: bool = True
        self.overlay_show_on_bottom: bool = False
        # 綠幕背景色：設了就以不透明色填滿背景，方便 OBS 去背
        # Chroma key colour: fills the background opaquely so OBS can key it out.
        self.background_color: Optional[QColor] = None
        # 畫質檔位：影響更新頻率上限與算圖縮放（見 utils/power_mode）
        # Quality tier: caps the refresh rate and scales rendering (see utils/power_mode).
        self.quality_tier: str = normalize_tier(user_setting_dict.get("quality_tier"))
        # 分享畫面時要不要一起藏起來。遮蔽用的覆蓋層要留在畫面上——
        # 那正是它存在的理由，藏了就等於沒遮。
        # Whether this hides along with the others while sharing. A masking
        # overlay must stay visible in the capture: hiding it would defeat
        # the only thing it is for.
        self.keep_in_capture: bool = False
        self._drag_origin = None
        self._geometry_restored = False
        self._joined = False
        self._compositor = None
        self._compositor_pending = False
        self._render_revision = 0
        self._raster_cache = None
        self._raster_signature = None
        self._requested_render_backend = 'software' if self.software_only \
            else user_setting_dict.get('render_backend', 'auto')

        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        load_overlay_icon(self)

    def set_ui_window_flag(self, show_on_bottom: bool = False) -> None:
        front_engine_logger.info(f"{self.__class__.__name__} set_ui_window_flag | show_on_bottom: {show_on_bottom}")
        apply_overlay_window_flags(self, show_on_bottom=show_on_bottom)

    def set_ui_variable(self, opacity: float = 0.2) -> None:
        front_engine_logger.info(f"{self.__class__.__name__} set_ui_variable | opacity: {opacity}")
        self.opacity = opacity

    def set_quality_tier(self, tier: str) -> None:
        """
        設定畫質檔位。基底類別只記下來並通知子類別，實際怎麼省由子類別決定
        （例如放慢自己的計時器、用較低解析度算圖）。
        Set the quality tier. The base class records it and tells the subclass;
        what to actually give up - timer rate, render resolution - is the
        subclass's call.
        """
        self.quality_tier = normalize_tier(tier)
        front_engine_logger.info(
            f"{self.__class__.__name__} set_quality_tier | tier: {self.quality_tier}")
        self.apply_quality_tier()
        self.update()

    def apply_quality_tier(self) -> None:
        """子類別覆寫這裡，把新的檔位套到自己的計時器／算圖上。"""

    def render_scale(self) -> float:
        """目前檔位的算圖縮放，1.0 表示原生解析度。"""
        return tier_render_scale(self.quality_tier)

    def set_background_color(self, color) -> None:
        """
        設定綠幕背景色（傳 None 取消）。背景以不透明色填滿，內容再依原本的
        不透明度疊上去，這樣 OBS 的 Chroma Key 才能乾淨去背。
        Set the chroma key background colour (None clears it). The background is
        filled opaquely and the content drawn over it at the usual opacity, so
        OBS's chroma key filter can remove it cleanly.
        """
        if color is None:
            self.background_color = None
        else:
            candidate = QColor(color)
            self.background_color = candidate if candidate.isValid() else None
        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground, self.background_color is None)
        if self._requested_render_backend == 'auto' and self.isVisible():
            self.set_render_backend('auto')     # see-through again: leave the GPU (see there)
        self.update()

    # --- drag to position (only while unlocked) --------------------------
    def mousePressEvent(self, event) -> None:
        if self.overlay_draggable and not self.overlay_locked \
                and event.button() == Qt.MouseButton.LeftButton:
            self._drag_origin = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event) -> None:
        if self.overlay_draggable and not self.overlay_locked and self._drag_origin is not None:
            self.move(event.globalPosition().toPoint() - self._drag_origin)
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event) -> None:
        if self._drag_origin is not None:
            self._drag_origin = None
            self.remember_geometry()
        super().mouseReleaseEvent(event)

    def remember_geometry(self) -> None:
        """記住目前位置與大小，之後同類覆蓋層會開在同一處。"""
        # Only a retiring owner blocks the write; overlays outside any lifetime, such as
        # plugin overlays, keep remembering where they were left.
        lifetime = getattr(self, '_frontengine_lifetime', None)
        if lifetime is not None and not lifetime.accepting:
            return
        if not self.overlay_remembers_geometry:
            return
        geometry = self.geometry()
        if any(screen.geometry() == geometry for screen in QGuiApplication.screens()):
            return          # a layer over a whole monitor has no place of its own to remember
        front_engine_logger.info(
            f"{self.__class__.__name__} remember_geometry | {geometry.x()},{geometry.y()} "
            f"{geometry.width()}x{geometry.height()}"
        )
        save_overlay_geometry(
            self.__class__.__name__, geometry.x(), geometry.y(), geometry.width(), geometry.height())

    def showEvent(self, event) -> None:
        super().showEvent(event)
        capture_affinity.follow(self)
        if not self._joined:
            self._joined = True
            self._join()
        if self._compositor is None and self._requested_render_backend in ('auto', 'gpu'):
            self.set_render_backend(self._requested_render_backend)
        if not self._geometry_restored:
            self._geometry_restored = True
            # 顯示流程結束後再套用，避免和 showFullScreen 打架
            # Applied after the show completes so it does not fight showFullScreen.
            QTimer.singleShot(0, self.restore_saved_geometry)

    def _join(self) -> None:
        """Take on the tier and the low power already chosen; the control center told the others."""
        if self.quality_tier != DEFAULT_TIER:
            self.apply_quality_tier()
        if user_setting_dict.get("low_power") and hasattr(self, "set_low_power"):
            self.set_low_power(True)

    def keep_place(self) -> None:
        """Whoever opens it says where it goes: the remembered place is left aside."""
        self._geometry_restored = True

    def restore_saved_geometry(self) -> None:
        """若這類覆蓋層有記住的位置就套用（使用者拖曳過才會有）。"""
        if not self.overlay_remembers_geometry:
            return
        saved = get_overlay_geometry(self.__class__.__name__)
        if not saved:
            return
        try:
            if self.isFullScreen():
                # 使用者這次明講要全螢幕（含「顯示在所有螢幕」），就別拿記住的
                # 位置把它拉回視窗模式——那會讓每台螢幕的覆蓋層全擠到同一格。
                # The caller explicitly asked for fullscreen (this is also how
                # "show on all screens" presents each one). Dragging it back to a
                # remembered rect would pile every screen's overlay onto one spot.
                return
            place = QRect(*saved)
            screens = [screen.geometry() for screen in QGuiApplication.screens()]
            if any(area == self.geometry() or area == place for area in screens):
                return          # covers a whole monitor: which one is the caller's choice
            if not any(area.intersects(place) for area in screens):
                return          # remembered on a monitor that is gone
            self.setGeometry(place)
        except RuntimeError:  # pragma: no cover - widget closed mid-callback
            return

    def paintEvent(self, event) -> None:
        if self._compositor is not None:
            self._queue_compositor()
            return
        front_engine_logger.debug(f"{self.__class__.__name__} paintEvent | event: {event}")
        painter = QPainter(self)
        if self.background_color is not None:
            painter.fillRect(self.rect(), self.background_color)
        painter.save()
        painter.setOpacity(self.opacity)
        try:
            self.draw_content(painter)
        finally:
            painter.restore()

    @abstractmethod
    def draw_content(self, painter: QPainter) -> None:
        """Subclass hook that renders the widget content onto the shared painter."""

    def set_render_backend(self, backend: str = 'auto') -> None:
        """Compose the existing painter content as a texture; rasterization remains CPU work.

        'auto' paints a see-through overlay with plain Qt painting instead. The content is
        rasterized on the CPU into one image either way, so the GPU only uploads and shows that
        image - while in a see-through window the transparency has to survive all the way to the
        desktop compositor, and on some GPUs and drivers it did not: the see-through pixels came
        out black and a full-screen overlay blacked out the screen. Only an explicit 'gpu' (the
        Overlay rendering menu) or an opaque window - a chroma-key background - takes the GPU."""
        from frontengine.show.compositor import CompositorWidget

        if self.software_only:
            self._requested_render_backend = 'software'
            return
        self._requested_render_backend = backend
        self._drop_compositor()
        if backend == 'auto' and self._see_through():
            self.update()
            return
        self._compositor = CompositorWidget(self, backend)
        self._compositor.setGeometry(self.rect())
        self._compositor.show()
        self._update_compositor()
        self.update()

    def _see_through(self) -> bool:
        return self.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

    def _drop_compositor(self) -> None:
        if self._compositor is not None:
            self._compositor.shutdown()
            self._compositor.deleteLater()
            self._compositor = None

    @property
    def render_backend(self) -> str:
        return self._compositor.actual_backend if self._compositor else 'software'

    @property
    def render_failure_reason(self) -> str:
        return self._compositor.failure_reason if self._compositor else ''

    def _raster_content(self) -> QImage:
        ratio = self.devicePixelRatioF()
        background = self.background_color.rgba() if self.background_color is not None else None
        signature = (self._render_revision, self.width(), self.height(), ratio,
                     self.opacity, background, self.quality_tier)
        if self._raster_cache is not None and signature == self._raster_signature:
            return QImage(self._raster_cache)
        image = QImage(max(1, round(self.width() * ratio)), max(1, round(self.height() * ratio)),
                       QImage.Format.Format_RGBA8888_Premultiplied)
        image.setDevicePixelRatio(ratio)
        image.fill(Qt.GlobalColor.transparent)
        painter = QPainter(image)
        if self.background_color is not None:
            painter.fillRect(self.rect(), self.background_color)
        painter.setOpacity(self.opacity)
        try:
            self.draw_content(painter)
        finally:
            painter.end()
        self._raster_cache = image
        self._raster_signature = signature
        return QImage(image)

    def update(self, *args) -> None:
        # QWidget.update is not virtual; Python content setters all call this hook.
        self._render_revision = getattr(self, '_render_revision', 0) + 1
        if getattr(self, '_compositor', None) is not None:
            # Hand new content to the GPU compositor outside the parent's paint pass: layers
            # submitted from inside paintEvent were not presented on screen, so animated
            # content stayed frozen while the window moved.
            self._queue_compositor()
        super().update(*args)

    def _queue_compositor(self) -> None:
        if not self._compositor_pending:
            self._compositor_pending = True
            QTimer.singleShot(0, self, self._flush_compositor)

    def _flush_compositor(self) -> None:
        self._compositor_pending = False
        if self._compositor is not None:
            self._update_compositor()

    def _update_compositor(self) -> None:
        from frontengine.show.compositor import Layer

        self._compositor.setGeometry(self.rect())
        self._compositor.set_layers([Layer('content', self._raster_content())])

    def output_frame(self) -> QImage:
        """Return RGBA output for recording or the virtual camera (GPU output is read back)."""
        if self._compositor is not None:
            self._update_compositor()
            return self._compositor.output_frame()
        return self._raster_content()

    def closeEvent(self, event) -> None:
        if self._compositor is not None:
            self._compositor.shutdown()
        self._raster_cache = None
        super().closeEvent(event)
