"""Visual scene layers with local image/GIF/text preview and undoable transforms."""
from __future__ import annotations
from frontengine.ui.runtime_lifetime import owned_action

import copy
from pathlib import Path

from PySide6.QtCore import Qt, QRectF, QTimer, QSize
from PySide6.QtGui import QColor, QImageReader, QMovie, QPen, QFont, QShortcut, QKeySequence
from PySide6.QtWidgets import (
    QCheckBox, QDoubleSpinBox, QFileDialog, QGraphicsItem, QGraphicsObject,
    QGraphicsScene, QGraphicsView, QInputDialog, QListWidget, QStackedWidget, QComboBox,
    QListWidgetItem, QMessageBox, QPushButton, QSizePolicy, QSplitter, QLabel, QTabWidget,
)

from frontengine.ui.page.layout_kit import SettingPage
from frontengine.ui.page.action_menu import ActionMenu
from frontengine.ui.style.panels import colors_of
from frontengine.user_setting.scene_setting import write_scene_file
from frontengine.utils.multi_language.retranslate import tr, translate, retranslator
from frontengine.utils.scene_format.scene_editor_document import SceneEditorDocument
from frontengine.ui.page.scene_setting.scene_media_preview import SceneMediaPreview
from frontengine.show.scene.timeline import SceneTimeline
from frontengine.utils.scene_format.scene_3d_document import SceneDocument, make_3d_scene, MEDIA_TYPES
from frontengine.user_setting.scene_setting import current_scene_document, adopt_scene_document


class SceneCanvas(QGraphicsView):
    """Zoom around the pointer with Ctrl+wheel; retain ordinary scrolling."""

    def wheelEvent(self, event) -> None:
        if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            factor = 1.2 if event.angleDelta().y() > 0 else 1 / 1.2
            if 0.03 <= self.transform().m11() * factor <= 8:
                self.setTransformationAnchor(QGraphicsView.ViewportAnchor.AnchorUnderMouse)
                self.scale(factor, factor)
            event.accept()
        else:
            super().wheelEvent(event)


class SceneLayerItem(QGraphicsObject):
    def __init__(self, editor, key: str, entry: dict) -> None:
        super().__init__()
        self.editor, self.key, self.entry = editor, key, entry
        size = entry.get('size', (320, 480)) if entry.get('type') == 'PUPPET' else (320, 180)
        self.width, self.height = float(entry.get("width", size[0])), float(entry.get("height", size[1]))
        self.shown_size = (self.width, self.height)          # an entry without one plays at its own size
        self.image = None
        self.movie = None
        self.resizing = False
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsSelectable)
        self.setFlag(QGraphicsItem.GraphicsItemFlag.ItemIsMovable, not entry.get("locked", False))
        self.setPos(entry.get("x", 0), entry.get("y", 0))
        self.setZValue(entry.get("z", 0))
        self.setScale(entry.get("scale", 1))
        self.setRotation(entry.get("rotation", 0))
        self.setOpacity(entry.get("opacity", 100) / 100 if entry.get("visible", True) else 0.15)
        self._load_preview()

    def _load_preview(self) -> None:
        if self.entry.get("type") not in ("IMAGE", "GIF"):
            return
        path = self.entry.get("file_path", "")
        reader = QImageReader(path)
        size = reader.size()
        if not reader.canRead() or not 0 < size.width() * size.height() <= 16_777_216:
            return
        if self.entry.get("type") == "GIF":
            self.movie = QMovie(path, parent=self)
            self.movie.setScaledSize(size.scaled(QSize(640, 640), Qt.AspectRatioMode.KeepAspectRatio))
            self.movie.frameChanged.connect(lambda _frame: self.update())
            if self.editor.isVisible():
                self.movie.start()
        else:
            reader.setScaledSize(size.scaled(QSize(640, 640), Qt.AspectRatioMode.KeepAspectRatio))
            self.image = reader.read()

    def boundingRect(self) -> QRectF:
        return QRectF(0, 0, self.width, self.height)

    def paint(self, painter, option, widget=None) -> None:
        rect, colors = self.boundingRect(), colors_of(self.editor)
        painter.fillRect(rect, QColor(colors["bezel"]))
        image = self.movie.currentImage() if self.movie else self.image
        preview = getattr(self.editor, 'media_preview', None)
        if preview is not None and self.entry.get('type') in ('VIDEO', 'WEB', 'PUPPET', 'SOUND'):
            image = preview.image(self.key)
        if image is not None and not image.isNull():
            painter.drawImage(rect, image)
        else:
            painter.setPen(QColor(colors["stage_line"]))
            try:
                font_size = max(6, min(200, int(self.entry.get("font_size", 32))))
            except (TypeError, ValueError, OverflowError):
                font_size = 32
            painter.setFont(QFont(painter.font().family(), font_size))
            text = self.entry.get("text", "") if self.entry.get("type") == "TEXT" else self.entry.get("type", "?")
            painter.drawText(rect.adjusted(8, 8, -8, -8), Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap, str(text))
        if self.isSelected():
            for ink, width in (("bezel", 5), ("stage_line", 2)):          # as on the stage: seen on any picture
                painter.setPen(QPen(QColor(colors[ink]), width))
                painter.drawRect(rect.adjusted(1, 1, -1, -1))
            painter.fillRect(QRectF(self.width - 12, self.height - 12, 12, 12), QColor(colors["stage_line"]))

    def mousePressEvent(self, event) -> None:
        self.resizing = (not self.entry.get("locked") and event.button() == Qt.MouseButton.LeftButton and
                         event.pos().x() >= self.width - 16 and event.pos().y() >= self.height - 16)
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event) -> None:
        if self.resizing:
            self.prepareGeometryChange()
            self.width = max(16, min(8192, event.pos().x()))
            self.height = max(16, min(8192, event.pos().y()))
            self.update()
        else:
            super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event) -> None:
        super().mouseReleaseEvent(event)
        if not self.entry.get("locked"):
            editor = self.editor
            # Rebuilding the scene must happen after this item's event returns.
            QTimer.singleShot(0, editor, editor.commit_canvas)
        self.resizing = False


class SceneVisualEditor(SettingPage):
    def __init__(self, manager, parent=None, *, lifetime) -> None:
        super().__init__("scene_visual_editor", "scene_visual_hint", compact=True, lifetime=lifetime)
        self.setParent(parent)
        self.manager = manager
        self.document = SceneEditorDocument(self)
        QShortcut(QKeySequence.StandardKey.Undo, self, activated=self.document.undo.undo)
        QShortcut(QKeySequence.StandardKey.Redo, self, activated=self.document.undo.redo)
        self.syncing = False
        self.media_preview = SceneMediaPreview(self)
        self.timeline = SceneTimeline(self, self._apply_animation_preview)
        self.animation_dialog = None
        self.canvas = QGraphicsScene(self)
        self.canvas.setSceneRect(0, 0, 1920, 1080)
        self.view = SceneCanvas(self.canvas)
        from frontengine.ui.page.scene_setting.scene_3d_editor import Scene3DEditor
        self.editor3d = Scene3DEditor(self)
        self.viewport_stack = QStackedWidget()
        self.viewport_stack.addWidget(self.view)
        self.viewport_stack.addWidget(self.editor3d)
        self.viewport_stack.currentChanged.connect(self._size_by_visible_viewport)
        self._size_by_visible_viewport()
        retranslator.bind(self.view, "scene_visual_hint", setter="setToolTip")
        self.view.setMinimumSize(280, 320)
        self.layers = QListWidget()
        self.layers.setMinimumWidth(100)
        self.layers.setMaximumWidth(180)
        self.layers.setSelectionMode(QListWidget.SelectionMode.ExtendedSelection)
        split = QSplitter()
        split.addWidget(self.layers)
        split.addWidget(self.viewport_stack)
        split.setStretchFactor(0, 0)
        split.setStretchFactor(1, 1)
        # The layer list stops at 180 px; any more left an empty gap beside it, taken from the canvas.
        split.setSizes([150, 600])
        self._build_actions()
        self._build_workspace(split)
        self.three_d_page = SettingPage('scene3d_title', 'scene3d_hint', compact=True, lifetime=self.lifetime)
        self.editor3d.build_inspector(self.three_d_page)
        self.three_d_page.finish_body()
        index = self.inspector_tabs.addTab(self.three_d_page, '3D')
        retranslator.bind(self.inspector_tabs, 'scene3d_title', '3D', 'setTabText', index)
        self.editor3d.selection_changed.connect(self._select_3d_keys)
        self._build_media_actions()
        self._build_properties()
        self._build_animation_actions()
        for page in (self.properties_page, self.preview_page, self.animation_page):
            page.finish_body()
        self.document.changed.connect(self._changed)
        manager.entries_changed.connect(self.load_entries)
        manager.document_changed.connect(self.load_document)
        self.layers.itemSelectionChanged.connect(self._list_selected)
        self.canvas.selectionChanged.connect(self._canvas_selected)
        self.load_document(current_scene_document())
        self._show_properties()

    def _size_by_visible_viewport(self, *_args) -> None:
        """A stacked widget asks for the widest of all its pages, hidden ones included, so the
        3D editor's controls made the 2D canvas need 1126 px and the page scroll sideways."""
        if not hasattr(self, "_viewport_policies"):
            self._viewport_policies = [self.viewport_stack.widget(index).sizePolicy()
                                       for index in range(self.viewport_stack.count())]
        current = self.viewport_stack.currentIndex()
        for index, original in enumerate(self._viewport_policies):
            page = self.viewport_stack.widget(index)
            if index == current:
                page.setSizePolicy(original)
            else:
                page.setSizePolicy(QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)
        self.viewport_stack.updateGeometry()

    def _build_workspace(self, canvas: QSplitter) -> None:
        """Keep the canvas alongside one inspector instead of stacked toolbars."""
        self.inspector_tabs = QTabWidget()
        self.inspector_tabs.setObjectName("sceneInspector")
        self.inspector_tabs.setMinimumWidth(320)
        self.properties_page = SettingPage("scene_layer_properties", compact=True, lifetime=self.lifetime)
        self.preview_page = SettingPage("scene_media_preview_title", compact=True, lifetime=self.lifetime)
        self.animation_page = SettingPage("scene_animation_title", compact=True, lifetime=self.lifetime)
        for page, key in ((self.properties_page, "ui_properties"),
                          (self.preview_page, "ui_preview"),
                          (self.animation_page, "ui_animation")):
            index = self.inspector_tabs.addTab(page, "")
            retranslator.bind(self.inspector_tabs, key, "", "setTabText", index)
        workspace = QSplitter()
        workspace.addWidget(canvas)
        workspace.addWidget(self.inspector_tabs)
        workspace.setStretchFactor(0, 1)
        workspace.setSizes([760, 340])
        self.add_body_widget(workspace, 1)

    def _button(self, key: str, callback) -> QPushButton:
        button = tr(QPushButton(), key)
        button.clicked.connect(callback)
        return button

    def _build_actions(self) -> None:
        section = self.add_section("section_actions")
        self.scene_mode = QComboBox()
        self.scene_mode.addItem('2D', '2d')
        self.scene_mode.addItem('3D', '3d')
        self.scene_mode.currentIndexChanged.connect(self._change_mode)
        media = (self._button("scene_add_image", lambda: self._add_media("IMAGE")),
                 self._button("scene_add_gif", lambda: self._add_media("GIF")),
                 self._button("scene_add_text", self._add_text))
        native = tuple(self._button('scene_add_' + kind.lower(),
            lambda checked=False, value=kind: self._add_native_media(value))
            for kind in ('VIDEO', 'WEB', 'PUPPET', 'SOUND'))
        editing = (self._button("scene_undo", self.document.undo.undo),
                   self._button("scene_redo", self.document.undo.redo),
                   self._button("scene_duplicate", self._duplicate),
                   self._button("scene_remove_layer", self._remove),
                   self._button("scene_fit_canvas", self._fit),
                   self._button("scene_output", lambda: write_scene_file(self)))
        alignment = tuple(self._button("scene_align_" + direction,
            lambda checked=False, value=direction: self._align(value))
            for direction in ("left", "center", "right", "top", "middle", "bottom"))
        buttons = []
        for kind in ('MODEL', 'PLANE', 'CUBE', 'SPHERE', 'CAMERA', 'LIGHT', 'GROUP'):
            button = tr(QPushButton(), 'scene3d_add_'+kind.lower(), 'Add '+kind.title())
            button.clicked.connect(lambda checked=False, value=kind: self.editor3d.add_object(value))
            buttons.append(button)
        self.add_3d_menu = ActionMenu(tuple(buttons), 'scene3d_add')
        self.add_3d_menu.setVisible(False)
        # One wrapping row: three stacked rows pushed the viewport below the visible part of the page.
        section.add_inline(self.scene_mode, self.add_3d_menu, ActionMenu(media + native, "ui_add_layer"),
                           ActionMenu(editing, "ui_edit_layers"),
                           ActionMenu(alignment, "ui_align_layers"))

    def _build_properties(self) -> None:
        section = self.properties_page.add_section("scene_layer_properties")
        section.set_stacked()
        self.fields = {}
        for name, minimum, maximum in (("x", -100000, 100000), ("y", -100000, 100000),
                                       ("width", 16, 8192), ("height", 16, 8192), ("scale", 0.01, 100),
                                       ("rotation", -360, 360), ("z", -10000, 10000), ("opacity", 0, 100)):
            field = QDoubleSpinBox()
            field.setRange(minimum, maximum)
            field.setDecimals(2)
            field.editingFinished.connect(self._apply_properties)
            self.fields[name] = field
            section.add_row("scene_property_" + name, field)
        self.locked = tr(QCheckBox(), "scene_layer_locked")
        self.visible = tr(QCheckBox(), "scene_layer_visible")
        self.locked.clicked.connect(self._apply_properties)
        self.visible.clicked.connect(self._apply_properties)
        section.add_inline(self.locked, self.visible)

    def _build_media_actions(self) -> None:
        section = self.preview_page.add_section('scene_media_preview_title')
        self.media_enabled = tr(QCheckBox(), 'scene_media_preview_enable')
        self.media_enabled.toggled.connect(self.media_preview.set_enabled)
        self.media_enabled.toggled.connect(lambda _enabled: self.editor3d.load(self.document.scene, force=True)
                                          if self.document.scene.mode == '3d' else None)
        section.add_inline(self.media_enabled,
            self._button('scene_media_interact', self._interact_media),
            self._button('scene_media_audition', self._audition_media))
        self.media_status = tr(QLabel(), 'scene_media_preview_hint')
        self.media_status.setWordWrap(True)
        section.add_widget(self.media_status)
        live_hint = tr(QLabel(), 'scene3d_live_hint')
        live_hint.setWordWrap(True)
        section.add_widget(live_hint)
        self.media_preview.changed.connect(self._media_changed)
        self.media_preview.failed.connect(self._media_failed)

    def _media_failed(self, message: str) -> None:
        retranslator.forget(self.media_status)
        self.media_status.setText(message)

    def _build_animation_actions(self) -> None:
        section = self.animation_page.add_section('scene_animation_title')
        self.timeline_position = QDoubleSpinBox()
        self.timeline_position.setDecimals(2)
        self.timeline_position.setRange(0, 3600)
        self.timeline_position.editingFinished.connect(lambda: self._preview_timeline().seek(self.timeline_position.value()))
        section.add_row('scene_animation_time', self.timeline_position)
        section.add_actions(self._button('scene_animation_edit', self._edit_animation),
            self._button('scene_animation_play', lambda: self._preview_timeline().play()),
            self._button('scene_animation_pause', lambda: self._preview_timeline().pause()),
            self._button('scene_animation_replay', lambda: self._preview_timeline().play(restart=True)),
            self._button('scene_animation_reset', lambda: self._preview_timeline().reset()))
        section.add_actions(self._button('scene_animation_playback_pause', lambda: self._playback_animation('pause')),
            self._button('scene_animation_playback_resume', lambda: self._playback_animation('play')),
            self._button('scene_animation_playback_replay', lambda: self._playback_animation('replay')))
        hint = tr(QLabel(), 'scene_animation_hint')
        hint.setWordWrap(True)
        section.add_widget(hint)
        self.timeline.changed.connect(self._animation_position)
        self.timeline.state_changed.connect(self._animation_state)

    def _animation_position(self, seconds: float) -> None:
        self.timeline_position.setValue(seconds)

    def _preview_timeline(self):
        return self.editor3d.runtime.timeline if self.document.scene.mode == '3d' and self.editor3d.runtime else self.timeline

    def _animation_state(self, state: str) -> None:
        self.view.setInteractive(not self.timeline.previewing)
        self._show_properties()
        for item in self.canvas.items():
            if item.movie is not None:
                item.movie.setPaused(state in ('paused', 'finished'))
        if state in ('paused', 'finished'):
            self.media_preview.suspend()
        elif self.isVisible():
            self.media_preview.resume()

    def _apply_animation_preview(self, values: dict) -> None:
        for item in self.canvas.items():
            if item.key in values:
                value = values[item.key]
                item.setPos(value['x'], value['y'])
                item.setOpacity(value['opacity'] / 100 if item.entry.get('visible', True) else .15)

    @owned_action
    def _edit_animation(self) -> None:
        keys = self._selected_keys()
        if len(keys) != 1 or self.document.entries[keys[0]].get('locked'):
            return
        if self.animation_dialog is not None:
            self.animation_dialog.raise_()
            return
        entry = self.document.entries[keys[0]]
        world = entry.get('space', 'screen' if entry['type'] in MEDIA_TYPES else 'world') == 'world'
        if self.document.scene.mode == '3d' and world:
            from frontengine.ui.dialog.scene_3d_animation_dialog import Scene3DAnimationDialog
            dialog = Scene3DAnimationDialog(self.document, keys[0], self)
        else:
            from frontengine.ui.dialog.scene_animation_dialog import SceneAnimationDialog
            dialog = SceneAnimationDialog(self.document, keys[0], self)
        self.animation_dialog = dialog
        dialog.finished.connect(self._animation_dialog_closed)
        dialog.show()

    def _animation_dialog_closed(self, _result: int) -> None:
        dialog, self.animation_dialog = self.animation_dialog, None
        dialog.deleteLater()

    @owned_action
    def _playback_animation(self, operation: str) -> None:
        seen = set()
        from shiboken6 import isValid
        for view in self.manager.scene.view_list:
            if not isValid(view):
                continue
            timeline = getattr(view, 'timeline', None)
            if timeline is None or id(timeline) in seen:
                continue
            seen.add(id(timeline))
            if operation == 'replay':
                timeline.play(restart=True)
            else:
                getattr(timeline, operation)()

    def _media_changed(self, key: str) -> None:
        for item in self.canvas.items():
            if item.key == key:
                item.update()

    @owned_action
    def _interact_media(self) -> None:
        for key in self._selected_keys():
            source = self.editor3d.runtime.sources.get(key) if self.document.scene.mode == '3d' and self.editor3d.runtime else None
            if source and source.widget and hasattr(source.widget, 'interact'):
                source.widget.interact()
            else:
                self.media_preview.interact(key)

    @owned_action
    def _audition_media(self) -> None:
        for key in self._selected_keys():
            source = self.editor3d.runtime.sources.get(key) if self.document.scene.mode == '3d' and self.editor3d.runtime else None
            if source:
                source.audition = True
                self.editor3d.runtime._time_changed(self.editor3d.runtime.timeline.position)
            else:
                self.media_preview.audition(key)

    def load_entries(self, entries: dict) -> None:
        if not self.syncing and entries != self.document.entries:
            try:
                self.document.reset(entries)
            except ValueError as error:
                QMessageBox.warning(self, translate("scene_visual_editor"), str(error))

    def load_document(self, document) -> None:
        if not self.syncing and document != self.document.scene:
            try:
                self.document.reset(document)
            except ValueError as error:
                QMessageBox.warning(self, translate('scene_visual_editor'), str(error))

    @owned_action
    def _change_mode(self):
        if self.syncing:
            return
        mode = self.scene_mode.currentData()
        if mode == self.document.scene.mode:
            return
        if mode == '3d':
            self.document.replace_document(make_3d_scene(self.document.entries), 'Enable 3D scene')
        else:
            entries = {key: copy.deepcopy(entry) for key, entry in self.document.entries.items() if entry['type'] in MEDIA_TYPES}
            for entry in entries.values():
                for name in ('transform', 'tracks', 'space', 'parent'):
                    entry.pop(name, None)
            self.document.replace_document(SceneDocument(entries), 'Convert scene to 2D')

    def _select_3d_keys(self, keys):
        self.layers.blockSignals(True)
        for index in range(self.layers.count()):
            row = self.layers.item(index)
            row.setSelected(row.data(Qt.ItemDataRole.UserRole) in keys)
        self.layers.blockSignals(False)
        self._list_selected()

    def _changed(self, entries: dict) -> None:
        self.media_preview.sync(entries if self.document.scene.mode == '2d' else {})
        selected = self._selected_keys()
        self.syncing = True
        try:
            adopt_scene_document(self.document.scene)
            self.scene_mode.setCurrentIndex(1 if self.document.scene.mode == '3d' else 0)
            self.add_3d_menu.setVisible(self.document.scene.mode == '3d')
            self.viewport_stack.setCurrentIndex(1 if self.document.scene.mode == '3d' else 0)
            self.manager.renew_json_plain_text()
            self.layers.blockSignals(True)
            self.canvas.blockSignals(True)
            self.layers.clear()
            self.canvas.clear()
            for key, entry in sorted(entries.items(), key=lambda pair: pair[1].get("z", 0), reverse=True):
                row = QListWidgetItem(f'{key} · {entry.get("type", "?")}')
                row.setData(Qt.ItemDataRole.UserRole, key)
                self.layers.addItem(row)
                item = SceneLayerItem(self, key, entry)
                self.canvas.addItem(item)
                row.setSelected(key in selected)
                item.setSelected(key in selected)
        finally:
            self.layers.blockSignals(False)
            self.canvas.blockSignals(False)
            self.syncing = False
        self._show_properties()
        self.timeline.configure(entries, reset=True)
        self.editor3d.load(self.document.scene)

    def _selected_keys(self) -> list[str]:
        return [item.data(Qt.ItemDataRole.UserRole) for item in self.layers.selectedItems()]

    def _list_selected(self) -> None:
        keys = self._selected_keys()
        self.canvas.blockSignals(True)
        for item in self.canvas.items():
            item.setSelected(item.key in keys)
        self.canvas.blockSignals(False)
        self._show_properties()

    def _canvas_selected(self) -> None:
        keys = {item.key for item in self.canvas.selectedItems()}
        self.layers.blockSignals(True)
        for index in range(self.layers.count()):
            row = self.layers.item(index)
            row.setSelected(row.data(Qt.ItemDataRole.UserRole) in keys)
        self.layers.blockSignals(False)
        self._show_properties()

    def _show_properties(self) -> None:
        keys = self._selected_keys()
        entry = self.document.entries[keys[0]] if len(keys) == 1 else None
        defaults = {"width": 320, "height": 180, "scale": 1, "opacity": 100}
        for name, field in self.fields.items():
            field.setEnabled(entry is not None and not entry.get("locked", False) and not self.timeline.previewing)
            field.setValue(entry.get(name, defaults.get(name, 0)) if entry else defaults.get(name, 0))
        for checkbox, key, default in ((self.locked, "locked", False), (self.visible, "visible", True)):
            checkbox.setEnabled(entry is not None and not self.timeline.previewing)
            checkbox.setChecked(entry.get(key, default) if entry else default)
        self._shown_properties = self._property_values()
        self.editor3d.select(keys)

    def _property_values(self) -> dict:
        return {**{name: field.value() for name, field in self.fields.items()},
                "locked": self.locked.isChecked(), "visible": self.visible.isChecked()}

    @owned_action
    def _apply_properties(self) -> None:
        if self.timeline.previewing:
            return
        keys = self._selected_keys()
        if len(keys) == 1:
            # Only what was changed: the rest shows defaults the layer may not have.
            changes = {name: value for name, value in self._property_values().items()
                       if value != self._shown_properties.get(name)}
            if changes:
                self._shown_properties.update(changes)
                self.document.update(keys[0], changes)

    @owned_action
    def commit_canvas(self) -> None:
        if self.timeline.previewing:
            return
        after = copy.deepcopy(self.document.entries)
        for item in self.canvas.items():
            if item.isSelected() and not item.entry.get("locked"):
                if (item.pos().x(), item.pos().y()) != (item.entry.get("x", 0), item.entry.get("y", 0)):
                    after[item.key].update(x=item.pos().x(), y=item.pos().y())
                if (item.width, item.height) != item.shown_size:
                    after[item.key].update(width=item.width, height=item.height)
        self.document.replace(after, "Move / resize layers")

    @owned_action
    def _add_media(self, kind: str) -> None:
        file_filter = "GIF (*.gif *.webp)" if kind == "GIF" else "Image (*.png *.jpg *.jpeg *.webp *.bmp)"
        path, _ = self.lifetime.after_dialog(QFileDialog.getOpenFileName(self, translate("scene_add_" + kind.lower()), "", file_filter))
        if path:
            if not QImageReader(path).canRead():
                self.lifetime.after_dialog(QMessageBox.warning(self, translate("scene_visual_editor"), translate("scene_invalid_media")))
                return
            self._select_layer(self.document.add({"type": kind, "file_path": path}))

    @owned_action
    def _add_text(self) -> None:
        text, ok = QInputDialog.getMultiLineText(self, translate("scene_add_text"), translate("scene_text"))
        if ok and text:
            self._select_layer(self.document.add({"type": "TEXT", "text": text, "font_size": 32}))

    @owned_action
    def _add_native_media(self, kind: str) -> None:
        if kind == 'WEB':
            url, accepted = self.lifetime.after_dialog(QInputDialog.getText(self, translate('scene_add_web'), translate('web_url')))
            if accepted and url.strip():
                self._select_layer(self.document.add({'type': 'WEB', 'url': url.strip()}))
            return
        filters = {'VIDEO': 'Video (*.mp4 *.webm *.avi *.mov *.mkv)',
                   'SOUND': 'Audio (*.wav *.mp3 *.ogg *.flac *.m4a)', 'PUPPET': 'Puppet (*.puppet)'}
        path, _filter = self.lifetime.after_dialog(QFileDialog.getOpenFileName(self, translate('scene_add_' + kind.lower()), '', filters[kind]))
        if not path:
            return
        try:
            if not Path(path).is_file():
                raise ValueError(translate('scene_invalid_media'))
            if kind == 'PUPPET':
                from frontengine.utils.imervue.puppet_asset import validate_puppet
                validate_puppet(path)
            self._select_layer(self.document.add({'type': kind, 'file_path': path}))
        except (OSError, ValueError) as error:
            self.lifetime.after_dialog(QMessageBox.warning(self, translate('scene_visual_editor'), str(error)))

    def _select_layer(self, key: str) -> None:
        self.layers.clearSelection()
        for index in range(self.layers.count()):
            row = self.layers.item(index)
            if row.data(Qt.ItemDataRole.UserRole) == key:
                row.setSelected(True)
                self.layers.scrollToItem(row)
                break

    @owned_action
    def _duplicate(self) -> None:
        for key in self._selected_keys():
            self.document.duplicate(key)

    @owned_action
    def _remove(self) -> None:
        for key in self._selected_keys():
            if key not in self.document.entries:
                continue
            try:
                self.document.remove(key)
            except ValueError as error:
                self.lifetime.after_dialog(QMessageBox.warning(self, translate('scene_visual_editor'), str(error)))

    @owned_action
    def _align(self, direction: str) -> None:
        self.document.align(self._selected_keys(), direction)

    @owned_action
    def _fit(self) -> None:
        if self.document.scene.mode == '3d':
            self.editor3d.focus()
            return
        self.view.fitInView(self.canvas.sceneRect(), Qt.AspectRatioMode.KeepAspectRatio)

    def showEvent(self, event) -> None:
        self.timeline.set_active(True)
        self.media_preview.resume()
        self._fit()
        for item in self.canvas.items():
            if item.movie:
                item.movie.start()
        super().showEvent(event)

    def hideEvent(self, event) -> None:
        self.timeline.set_active(False)
        self.media_preview.suspend()
        for item in self.canvas.items():
            if item.movie:
                item.movie.stop()
        super().hideEvent(event)

    def closeEvent(self, event) -> None:
        self.editor3d.shutdown()
        self.timeline.shutdown()
        self.media_preview.shutdown()
        self.canvas.clear()
        super().closeEvent(event)
