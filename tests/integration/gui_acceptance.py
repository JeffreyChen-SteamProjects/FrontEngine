"""Drive the real FrontEngine main window on an isolated desktop and record what breaks.

Usage (Windows, from the repository root)::

    py tests/integration/gui_acceptance.py OUTPUT_DIR [PART]

PART is one of pages, media, pets, tools and window; without it every step runs in one window.
The parts do not depend on each other, so they can run at the same time, each into its own folder.

OUTPUT_DIR receives result.json (every step, its return value or traceback, the
windows it opened or closed, and every exception, Qt critical message, logged
warning or auto-dismissed dialog), a screenshot of each page and stderr.txt.

Visits every page, runs each page's main features with fixture files, closes everything
through the Control Center and shuts the window down. Runs in a temporary working
directory, so the user's settings are untouched; modal dialogs are auto-dismissed and
recorded. Features with effects outside the app (registry, clipboard, media keys, real
windows, network, global keystroke capture, manual region selection) are not exercised.
"""
import json
import logging
import os
import sys
import tempfile
import time
import traceback
import wave
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))  # test this checkout, never an installed frontengine
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hidden_desktop import is_child, run_on_hidden_desktop  # noqa: E402

OUTPUT = Path(sys.argv[1]).resolve()
OUTPUT.mkdir(parents=True, exist_ok=True)
if not is_child(OUTPUT):
    raise SystemExit(run_on_hidden_desktop(__file__, str(OUTPUT), *[part for part in sys.argv[2:3]]))
PART = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else ''

WORK = Path(tempfile.mkdtemp(prefix='fe-gui-acceptance-'))
os.chdir(WORK)
from PySide6.QtCore import QEventLoop, QTimer, QtMsgType, qInstallMessageHandler  # noqa: E402
from PySide6.QtGui import QColor, QImage, QSurfaceFormat  # noqa: E402
from PySide6.QtWidgets import QApplication, QDialog, QFileDialog, QMessageBox  # noqa: E402

surface = QSurfaceFormat.defaultFormat()
surface.setSwapInterval(0)
QSurfaceFormat.setDefaultFormat(surface)
app = QApplication(sys.argv)
app.setQuitOnLastWindowClosed(False)

# --- error capture ----------------------------------------------------------
events, current = [], {'step': 'startup'}


def record(kind, text):
    events.append({'step': current['step'], 'kind': kind, 'text': str(text)[:1500]})


sys.excepthook = lambda kind, value, tb: record('exception', ''.join(traceback.format_exception(kind, value, tb)))


def qt_messages(mode, _context, message):
    if mode in (QtMsgType.QtCriticalMsg, QtMsgType.QtFatalMsg):
        record('qt-critical', message)
    elif mode == QtMsgType.QtWarningMsg:
        record('qt-warning', message)


qInstallMessageHandler(qt_messages)


class LogTrap(logging.Handler):
    def emit(self, entry):
        if entry.levelno >= logging.WARNING:
            record('log-' + entry.levelname.lower(), entry.getMessage())


# --- fixtures -----------------------------------------------------------------
fixtures = WORK / 'fixtures'
fixtures.mkdir()
image = QImage(320, 200, QImage.Format.Format_ARGB32)
image.fill(QColor('#3a7bd5'))
image.save(str(fixtures / 'picture.png'))
for index in range(2):
    image.fill(QColor(['#d53a3a', '#3ad57b'][index]))
    (fixtures / 'wallpapers').mkdir(exist_ok=True)
    image.save(str(fixtures / 'wallpapers' / f'wall{index}.png'))
gif_path = fixtures / 'moving.gif'
try:
    from PIL import Image as PILImage
    frames = [PILImage.new('RGB', (120, 80), colour) for colour in ('red', 'green', 'blue')]
    frames[0].save(gif_path, save_all=True, append_images=frames[1:], duration=120, loop=0)
except ImportError:
    gif_path = None
with wave.open(str(fixtures / 'quiet.wav'), 'wb') as sound:
    sound.setnchannels(1)
    sound.setsampwidth(2)
    sound.setframerate(8000)
    sound.writeframes(b'\0\0' * 8000)
(fixtures / 'page.html').write_text('<html><body style="background:#eee"><h1>FrontEngine GUI check</h1></body></html>',
                                    encoding='utf-8')
VIDEO = REPO / 'exe' / 'daisy bell.mp4'

# --- dialogs never block ------------------------------------------------------
QMessageBox.exec = lambda self, *a: record('dialog', f'QMessageBox: {self.text()}') or 0
for name in ('information', 'warning', 'critical', 'question'):
    setattr(QMessageBox, name, staticmethod(lambda *a, _n=name, **k: record('dialog', f'QMessageBox.{_n}: {a[2] if len(a) > 2 else ""}') or QMessageBox.StandardButton.No))
QDialog.exec = lambda self, *a: record('dialog', f'{type(self).__name__}.exec') or 0
QFileDialog.getExistingDirectory = staticmethod(lambda *a, **k: str(fixtures / 'wallpapers'))
QFileDialog.getOpenFileName = staticmethod(lambda *a, **k: ('', ''))

from frontengine.utils.logging.loggin_instance import front_engine_logger  # noqa: E402
front_engine_logger.addHandler(LogTrap())
from frontengine.ui.main_ui import FrontEngineMainUI  # noqa: E402
import frontengine.ui.page.image.image_setting_ui as image_page  # noqa: E402
import frontengine.ui.page.gif.gif_setting_ui as gif_page  # noqa: E402
import frontengine.ui.page.video.video_setting_ui as video_page  # noqa: E402
import frontengine.ui.page.particle.particle_setting_ui as particle_page  # noqa: E402
import frontengine.ui.page.sound_player.sound_player_setting_ui as sound_page  # noqa: E402

image_page.choose_image = lambda *a, **k: str(fixtures / 'picture.png')
particle_page.choose_image = image_page.choose_image
gif_page.choose_gif = lambda *a, **k: str(gif_path) if gif_path else ''
video_page.choose_video = lambda *a, **k: str(VIDEO)
sound_page.choose_player_sound = lambda *a, **k: str(fixtures / 'quiet.wav')

try:
    window = FrontEngineMainUI(main_app=app, debug=False, show_system_tray_ray=False)
except BaseException:
    # The excepthook above only records; without this a startup failure leaves no trace.
    (OUTPUT / 'result.json').write_text(json.dumps({'startup_failed': traceback.format_exc(), 'events': events},
                                                   indent=1, ensure_ascii=False), encoding='utf-8')
    raise
window.startup_setting()          # as a real start does: the stylesheet, the quality tier, the window size
results = []


def overlays():
    # Speech bubbles, home pets out for a walk and the home's weather are windows that come and go
    # by themselves; counting them made unrelated steps flaky.
    return [w for w in app.topLevelWidgets() if w.isVisible() and w is not window
            and type(w).__name__ not in ('SpeechBubble', 'OutingPet', 'StripWeather')]


def screenshot(name):
    window.grab().save(str(OUTPUT / f'{name}.png'))


def page_steps():
    steps = []
    for index in range(window.page_stack.count()):
        def visit(index=index):
            window.sidebar.select_page(index)
            app.processEvents()
            widget = window.page_stack.currentWidget()
            assert window.page_stack.currentIndex() == index, 'page did not switch'
            screenshot(f'page-{index:02d}-{type(widget).__name__}')
            return type(widget).__name__
        steps.append((f'visit page {index}', visit, None))
    return steps


def wait_until(predicate, message, timeout_ms=180000):
    deadline = time.monotonic() + timeout_ms / 1000
    while not predicate():
        if time.monotonic() >= deadline:
            raise AssertionError(message)
        loop = QEventLoop()
        QTimer.singleShot(20, loop.quit)
        loop.exec()


def pet_builtin():
    page = window.pet_setting_ui
    page.use_builtin_character()
    wait_until(lambda: not page._installing, 'built-in character install did not finish')
    assert page._chosen_character == page.builtin_character.currentData(), 'wrong character chosen'
    assert page.ready_to_play, page.profile_controls.status.text()
    page.start_play_pet()
    pet = page.pet_list[-1]
    assert pet.profile_session.appearance_renderer is not None, 'the pet does not wear its character'
    return type(pet).__name__


def pet_moved():
    pet = window.pet_setting_ui.pet_list[-1]
    return {'x': pet.x(), 'mode': pet.motion.mode, 'state': pet.motion.state}


def command_search(text):
    W.open_command_palette()
    palette = W.command_palette
    palette.search_input.setText(text)
    palette.refresh()
    assert palette.results.count() > 0, 'no command matched'
    palette.results.setCurrentRow(0)
    first = palette.results.currentItem().text()
    palette.execute_selected()
    app.processEvents()
    palette.close()
    return {'first_result': first, 'page_now': type(W.page_stack.currentWidget()).__name__}


def presets_round_trip():
    from frontengine.ui.menu.preset_menu import _collect_state, apply_state_transaction
    state = _collect_state(W)
    apply_state_transaction(W, state)
    assert _collect_state(W) == state, 're-applying a preset changed the settings'
    return sorted(state)[:6]


def languages():
    from frontengine.ui.menu.language_menu import set_language
    from frontengine.utils.multi_language.language_wrapper import language_wrapper
    start = language_wrapper.language
    switched = {name: set_language(name, W) for name in language_wrapper.choose_language_dict}
    W.sidebar.select_page_id('tab_pet_text')
    screenshot('pet-page-' + language_wrapper.language)
    set_language(start, W)
    assert all(switched.values()), switched
    return {'switched': len(switched), 'back_to': language_wrapper.language}


def scene_template():
    page = W.scene_setting_ui
    page.open_templates()
    dialog = page.templates_dialog
    dialog.list.setCurrentRow(0)
    dialog.apply_template()
    return {'template': dialog.list.currentItem().text(), 'status': dialog.status.text()[:80]}


def scene_applied():
    dialog = W.scene_setting_ui.templates_dialog
    wait_until(lambda: dialog.pending is None, 'template never finished applying')
    return {'status': dialog.status.text()[:120], 'dialog_hidden': not dialog.isVisible(),
            'scene_windows': [type(w).__name__ for w in overlays()]}


W = window
home_start = {}


def pet_home_setup():
    page = W.pet_home_ui
    W.sidebar.select_page_id('tab_pet_home_text')
    page.create_home()                      # the starter kit is set out by itself
    page.residents.new_pet()                # and the pet takes up work by itself in work hours
    world = page.service.world
    home_start.update(time=world.time_ms, places={key: pet.x_milli for key, pet in world.residents.items()})
    assert page.service.running, 'home did not start'
    return {'furniture': len(world.furniture), 'tasks': len(world.tasks), 'coins': world.ledger.coins}


def pet_home_dressed():
    """Dress the home's resident as the built-in character installed by the pet step."""
    from frontengine.show.pet.asset_library import PetAssetLibrary
    from frontengine.show.pet.wardrobe import WardrobeDraft, asset_reference
    page = W.pet_home_ui
    resident = next(iter(page.service.world.residents.values()))
    catalog, _errors = PetAssetLibrary().scan()
    character = catalog.assets('character')[0]
    draft = WardrobeDraft(page.profiles, resident.identifier, catalog)
    draft.choose_character(asset_reference(character))
    draft.apply()
    W.sidebar.select_page_id('tab_pet_home_text')
    wait_until(lambda: page.art.renderer(resident.identifier) is not None,
               'resident character did not become ready')
    strip = page.strip_list[0]
    assert page.art.frame(resident) is not None, 'no character frame'
    screenshot('pet-home-dressed')
    strip.grab().save(str(OUTPUT / 'pet-home-strip-dressed.png'))
    return {'character': character.identifier, 'strip_box_height': round(strip.resident_box(resident).height(), 1),
            'action': __import__('frontengine.show.pet_game.resident_art', fromlist=['x']).semantic_action(resident)}


def pet_home_running():
    page = W.pet_home_ui
    W.sidebar.select_page_id('tab_pet_home_text')
    app.processEvents()
    screenshot('pet-home-running')
    world = page.service.world
    resident = next(iter(world.residents.values()))
    task = next(iter(world.tasks.values()), None)
    assert world.time_ms > home_start['time'], 'home time did not advance'
    # A pet may rest a while before it first sets off: wait for any of them instead of looking once.
    wait_until(lambda: any(pet.x_milli != home_start['places'].get(key, pet.x_milli)
                           for key, pet in world.residents.items()), 'no resident ever moved', 60000)
    return {'elapsed_ms': world.time_ms - home_start['time'], 'activity': resident.activity and resident.activity.kind,
            'progress_ms': task and task.progress_ms, 'status': page.status.text()}


def pet_home_company():
    """A neighbour and the travelling merchant at once, in a papered room, on the page and on the strip."""
    from frontengine.utils.pet_game import merchant, simulation, visitors
    from frontengine.utils.pet_game.schedule import HOUR_MS, game_day, game_hour
    page = W.pet_home_ui
    world = page.service.world

    def both() -> bool:
        call = visitors.expected(world.home, game_day(world.time_ms))
        return call is not None and merchant.here(world) and game_hour(world.time_ms) == call.hour
    while not both():
        world.time_ms += HOUR_MS
    for surface, pattern in (('wall', 'blue_checks'), ('floor', 'oak_planks')):
        combo = page.layout_panel.patterns[surface]
        combo.setCurrentIndex(combo.findData(pattern))
        combo.activated.emit(combo.currentIndex())
    page.service.run(lambda home: simulation.advance(home, 2 * visitors.CHECK_MS))
    assert world.guest is not None, 'the neighbour did not come in'
    page.tabs.select('pet_home_shop_section')
    page.refresh()
    wait_until(lambda: page.art.renderer(world.guest.identifier) is not None, 'the guest was never drawn')
    screenshot('pet-home-company')
    strip = page.strip_list[0]
    strip.update_mask()
    assert strip.mask().contains(strip.cart_rect().center().toPoint()), 'the cart takes no clicks'
    strip.grab().save(str(OUTPUT / 'pet-home-strip-company.png'))
    return {'guest': world.guest.name, 'on_the_cart': merchant.stock(world), 'decor': world.zones[page.zone].decor()}


def pet_home_trip():
    """Send the resident to the park with a dish, call it home, and get the dish back."""
    from frontengine.utils.pet_game import trips
    page = W.pet_home_ui
    world = page.service.world
    resident = next(iter(world.residents.values()))
    world.ledger.apply('acceptance-soup', 'acceptance', 0, {'soup': 1})
    resident.needs.update(energy=90, fullness=90)
    sent = page.service.send_on_trip(resident.identifier, 'park')
    assert sent == 'accepted', sent
    page.refresh()
    strip = page.strip_list[0]
    strip.update_mask()
    screenshot('pet-home-trip')
    assert page.service.run(lambda home: trips.recall(home, resident.identifier)) == 'accepted'
    return {'home_again': resident.trip is None, 'soup': world.ledger.count('soup')}


def stage_drop():
    """A file let go on the stage opens there, selected, with its settings beside it."""
    W.sidebar.select_page_id('tab_start_text')
    app.processEvents()
    area = W.stage.canvas.screen_shown.availableGeometry()
    W._drop_on_stage(str(fixtures / 'picture.png'), area.center())
    app.processEvents()
    layer = W.stage.selected
    assert layer is not None and (layer.rect.center() - area.center()).manhattanLength() <= 2, 'not where it was dropped'
    assert W.start_page.inspector.isVisible(), 'the inspector did not open'
    return {'rect': layer.rect.getRect()}


def stage_drag():
    """Drag it on the stage by its middle, then pull its lower right corner."""
    from PySide6.QtCore import QPoint, Qt
    from PySide6.QtTest import QTest
    canvas, layer = W.stage.canvas, W.stage.selected
    before = layer.rect
    middle = canvas.to_stage(before).center().toPoint()
    QTest.mousePress(canvas, Qt.MouseButton.LeftButton, pos=middle)
    for step in range(1, 7):
        QTest.mouseMove(canvas, middle + QPoint(-6 * step, -4 * step))
    QTest.mouseRelease(canvas, Qt.MouseButton.LeftButton, pos=middle + QPoint(-36, -24))
    moved = layer.rect
    assert moved.size() == before.size() and moved.x() < before.x() and moved.y() < before.y(), (before, moved)
    corner = canvas.to_stage(moved).bottomRight().toPoint()
    QTest.mousePress(canvas, Qt.MouseButton.LeftButton, pos=corner)
    for step in range(1, 7):
        QTest.mouseMove(canvas, corner + QPoint(5 * step, 3 * step))
    QTest.mouseRelease(canvas, Qt.MouseButton.LeftButton, pos=corner + QPoint(30, 18))
    larger = layer.rect
    assert larger.width() > moved.width() and larger.topLeft() == moved.topLeft(), (moved, larger)
    wait_until(lambda: canvas._pictures.get(id(layer.widget)) is not None, 'no picture on the stage', 5000)
    screenshot('stage-selected')
    return {'before': before.getRect(), 'moved': moved.getRect(), 'larger': larger.getRect()}


def stage_places():
    """The nine places, its own size, the whole screen, behind other windows and back."""
    inspector, layer = W.start_page.inspector, W.stage.selected
    area = layer.screen.availableGeometry()
    inspector.places[(1, 1)].click()
    assert area.contains(layer.rect) and layer.rect.right() > area.center().x(), layer.rect
    inspector.fill_button.click()
    app.processEvents()
    assert layer.fills_screen, layer.rect
    inspector.size_button.click()
    app.processEvents()
    assert not layer.fills_screen and layer.rect.width() == 320, layer.rect
    inspector.behind.click()
    assert layer.behind
    inspector.behind.click()
    assert not layer.behind and layer.widget.isVisible()
    inspector.done_button.click()
    assert W.stage.selected is None
    return {'rect': layer.rect.getRect()}


def stage_steps():
    return [('stage: drop a file', stage_drop, 1), ('stage: drag and resize', stage_drag, 0),
            ('stage: places, size, behind', stage_places, 0)]


def first_monitor(page):
    combo = page.target_monitor_combobox
    combo.setCurrentIndex(combo.findData(0))
    return combo.currentData()


MEDIA = [
    ('image: choose then start', lambda: (W.image_setting_ui.choose_file(),
                                          first_monitor(W.image_setting_ui), W.image_setting_ui.start()), 1),
    ('gif: choose then start', lambda: (W.gif_setting_ui.choose_file(),
                                        first_monitor(W.gif_setting_ui), W.gif_setting_ui.start()), 1),
    ('video (muted): choose then start', lambda: (W.video_setting_ui.volume_slider.setValue(0),
                                                  W.video_setting_ui.choose_file(),
                                                  first_monitor(W.video_setting_ui), W.video_setting_ui.start()), 1),
    ('web: open local page', lambda: (W.web_setting_ui.web_url_input.setText((fixtures / 'page.html').as_uri()),
                                      first_monitor(W.web_setting_ui), W.web_setting_ui.start()), 1),
    ('text: draw on screen', lambda: (W.text_setting_ui.line_edit.setText('FrontEngine GUI check'),
                                      first_monitor(W.text_setting_ui), W.text_setting_ui.start()), 1),
    ('sound (muted): play wav', lambda: (W.sound_player_setting_ui.volume_slider.setValue(0),
                                         W.sound_player_setting_ui.choose_file()), 0),
    ('particle: choose then start', lambda: (W.particle_setting_ui.choose_file(),
                                             first_monitor(W.particle_setting_ui), W.particle_setting_ui.start()), 1),
]
PETS = [
    ('pet home: create (furnishes and works by itself)', pet_home_setup, 0),
    ('pet: built-in character', pet_builtin, 1),
    ('pet: is moving', pet_moved, 0),
    ('pet home: time passes and the resident works', pet_home_running, 0),
    ('pet home: the resident wears the built-in character', pet_home_dressed, 0),
    ('pet home: a trip and back', pet_home_trip, 0),
    ('pet home: a neighbour, the merchant and new wallpaper', pet_home_company, 0),
]
TOOLS = [
    ('wallpaper: choose folder and show', lambda: (W.wallpaper_setting_ui.choose_folder(),
                                                   W.wallpaper_setting_ui.toggle_wallpaper()), 1),
    ('widgets: spectrum', lambda: W.widgets_setting_ui.toggle_spectrum(), 1),
    ('widgets: system monitor', lambda: W.widgets_setting_ui.toggle_monitor(), 1),
    ('widgets: now playing', lambda: W.widgets_setting_ui.toggle_now_playing(), 1),
    ('widgets: today', lambda: W.widgets_setting_ui.show_today(), 1),
    ('focus: dim', lambda: W.focus_setting_ui.toggle_dim(), 1),
    ('focus: mask', lambda: W.focus_setting_ui.toggle_mask(), 1),
    ('screen care: colour filter', lambda: W.screen_care_setting_ui.toggle_filter(), 1),
    ('screen care: reading ruler', lambda: W.screen_care_setting_ui.toggle_ruler(), 1),
    ('screen care: colour vision', lambda: W.screen_care_setting_ui.toggle_color_vision(), 1),
    ('screen care: break reminder', lambda: W.screen_care_setting_ui.toggle_break_reminder(), 0),
    ('presentation: annotation', lambda: W.presentation_setting_ui.toggle_annotation(), 1),
    ('presentation: annotation off', lambda: W.presentation_setting_ui.toggle_annotation(), -1),
    ('presentation: cursor effects', lambda: W.presentation_setting_ui.toggle_cursor_effects(), 0),
    ('presentation: magnifier', lambda: W.presentation_setting_ui.toggle_magnifier(), 1),
    ('presentation: whiteboard', lambda: W.presentation_setting_ui.toggle_whiteboard(), 1),
    ('tools: measure on', lambda: W.tools_setting_ui.toggle_measure(), 1),
    ('tools: measure off', lambda: W.tools_setting_ui.toggle_measure(), -1),
    ('tools: colour palette', lambda: W.tools_setting_ui.open_palette(), 1),
]
WINDOW = [
    ('control center: hide all', lambda: W.control_center_ui.hide_all(), None),
    ('control center: show all', lambda: W.control_center_ui.show_all(), None),
    ('control center: close all', lambda: W.control_center_ui.clear_all(), None),
    ('command search: find and run "pet"', lambda: command_search('pet'), None),
    ('presets: collect and re-apply every page', presets_round_trip, None),
    ('language: switch through all seven and back', languages, None),
    ('scene: apply the first template', scene_template, None),
    ('scene: template applied', scene_applied, None),
    ('control center: close all again', lambda: W.control_center_ui.clear_all(), None),
]
PARTS = {'pages': page_steps(), 'media': stage_steps() + MEDIA, 'pets': PETS, 'tools': TOOLS, 'window': WINDOW}


def run(steps):
    if not steps:
        finish()
        return
    name, action, expected = steps[0]
    current['step'] = name
    before_windows = overlays()
    before = len(before_windows)
    entry = {'step': name}
    try:
        entry['returned'] = repr(action())[:200]
    except Exception:
        entry['raised'] = traceback.format_exc()[-1500:]
    def settle():
        app.processEvents()
        after = overlays()
        entry['new_windows'] = len(after) - before
        entry['open_windows'] = len(after)
        from collections import Counter
        names_before, names_after = Counter(type(w).__name__ for w in before_windows), Counter(type(w).__name__ for w in after)
        entry['added'] = sorted((names_after - names_before).elements())
        entry['removed'] = sorted((names_before - names_after).elements())
        if expected is not None and 'raised' not in entry:
            entry['window_ok'] = (len(after) - before >= expected) if expected >= 0 else (len(after) < before)
        results.append(entry)
        if name.startswith('control center: close all'):
            entry['left_open'] = sorted(type(w).__name__ for w in after)
        run(steps[1:])
    QTimer.singleShot(1500, settle)


def finish():
    current['step'] = 'shutdown'
    screenshot('final')
    report = {'results': results, 'events': events,
              'leftover_before_close': sorted(type(w).__name__ for w in overlays()),
              'pet_home_saved': (WORK / 'pet-home.json').is_file()}
    timeout = QTimer(app)
    timeout.setSingleShot(True)

    def completed():
        if 'status' in report:
            return
        timeout.stop()
        report['window_closed'] = window.lifetime.closed
        report['runtime_state'] = str(window.lifetime.state)
        failures = any('raised' in item or item.get('window_ok') is False for item in results)
        failures |= any(item['kind'] in ('exception', 'qt-critical') for item in events)
        report['status'] = 'failed' if failures or not window.lifetime.closed else 'passed'
        (OUTPUT / 'result.json').write_text(json.dumps(report, indent=1, ensure_ascii=False), encoding='utf-8')
        app.exit(0 if report['status'] == 'passed' else 1)

    window.shutdown_finished.connect(completed)
    timeout.timeout.connect(completed)
    timeout.start(180000)
    window.close()
    if window.lifetime.closed:
        completed()


STEPS = PARTS[PART] if PART else [step for steps in PARTS.values() for step in steps]
QTimer.singleShot(3000, lambda: run(STEPS))
raise SystemExit(app.exec())
