"""FrontEngine's own design system: light / dark tokens, a complete stylesheet and the theme choice."""
import os
import re

import pytest
from PySide6.QtGui import QPalette
from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import (
    QApplication, QLineEdit, QListView, QListWidget, QTableView, QTableWidget,
    QTreeView, QTreeWidget, QVBoxLayout, QWidget,
)

from frontengine.ui.style import app_style
from frontengine.ui.style.tokens import DARK, KINDS, LIGHT, THEMES, normalise_theme, resolve_theme
from frontengine.utils.theme_schedule.theme_schedule_service import ThemeScheduleService


@pytest.mark.parametrize('theme', ['light', 'dark'])
@pytest.mark.parametrize('view_type', [QListView, QListWidget, QTreeView, QTreeWidget, QTableView, QTableWidget])
def test_item_view_focus_is_visible_without_selection_or_resizing(theme, view_type):
    host = QWidget()
    layout = QVBoxLayout(host)
    entry, view = QLineEdit(), view_type()
    layout.addWidget(entry)
    layout.addWidget(view)
    app_style.apply_app_style(host, theme)
    host.resize(360, 240)
    host.show()
    try:
        entry.setFocus()
        QApplication.processEvents()
        before = view.grab().toImage()
        geometry = view.geometry()
        QTest.keyClick(entry, Qt.Key.Key_Tab)
        QApplication.processEvents()
        assert view.hasFocus()
        after = view.grab().toImage()
        assert view.geometry() == geometry
        assert before.copy(0, 0, before.width(), 1) != after.copy(0, 0, after.width(), 1), (
            f'{view_type.__name__} {theme}: border does not change when keyboard focus enters')
    finally:
        host.close()


@pytest.mark.parametrize("stored, light, dark", [
    ("light", "light", "light"), ("dark", "dark", "dark"), ("system", "light", "dark"), (None, "light", "dark"),
    ("dark_amber.xml", "dark", "dark"), ("light_blue.xml", "light", "light"), ("nonsense", "light", "dark"),
])
def test_stored_names_resolve_to_light_or_dark(stored, light, dark):
    assert resolve_theme(stored, system_dark=False) == light
    assert resolve_theme(stored, system_dark=True) == dark


def test_legacy_qt_material_names_are_normalised():
    assert normalise_theme("dark_teal.xml") == "dark"
    assert normalise_theme("light_cyan_500.xml") == "light"
    assert normalise_theme("LIGHT") == "light"
    assert normalise_theme(42) == "system"
    assert set(THEMES) == {"system", "light", "dark"}


def test_both_palettes_define_the_same_tokens_and_ink_reads_on_the_accent():
    assert set(LIGHT) == set(DARK)
    for colors in (LIGHT, DARK):
        assert app_style.contrast_ratio(colors["accent"], colors["on_accent"]) >= 4.5
        assert app_style.contrast_ratio(colors["window"], colors["text"]) >= 7
        assert app_style.contrast_ratio(colors["surface"], colors["muted"]) >= 4.5
        assert app_style.contrast_ratio(colors["tooltip"], colors["on_tooltip"]) >= 7
        assert app_style.contrast_ratio(colors["selected"], colors["on_selected"]) >= 7     # the selected page
        for ground in ("header", "window", "panel", "panel_nested", "surface", "hover", "button", "button_hover", "accent_soft",
                       "input", "well"):
            assert app_style.contrast_ratio(colors[ground], colors["text"]) >= 4.5, ground
        for ground in ("header", "window", "panel", "panel_nested", "surface", "well"):
            assert app_style.contrast_ratio(colors[ground], colors["muted"]) >= 4.5, ground
        for kind in KINDS:                                    # dark words and pictures on each kind's colour
            assert app_style.contrast_ratio(colors[f"kind_{kind}"], colors["on_kind"]) >= 4.5, kind
            assert app_style.contrast_ratio(colors[f"kind_{kind}_hover"], colors["on_kind"]) >= 4.5, kind
        assert app_style.contrast_ratio(colors["bezel"], colors["stage_line"]) >= 7         # words on the stage
        assert app_style.contrast_ratio(colors["surface"], colors["accent_line"]) >= 3      # focus shows


def test_the_rounded_typeface_ships_and_is_left_out_for_simplified_chinese():
    from frontengine.ui.style.tokens import INK_FONT
    from frontengine.utils.multi_language.language_wrapper import language_wrapper
    fonts = sorted(app_style.FONTS.glob("*.ttf"))
    assert fonts and sorted(app_style.FONTS.glob("LICENSE*.txt"))
    app_style.load_brand_fonts()
    from PySide6.QtGui import QFontDatabase
    assert INK_FONT in QFontDatabase.families()
    from frontengine.utils.multi_language.retranslate import retranslator
    previous = language_wrapper.language
    page = QWidget()
    child = QLineEdit(page)
    try:
        language_wrapper.reset_language("Traditional_Chinese")
        app_style.mark_ink(page)
        assert page.font().families()[0] == INK_FONT
        assert child.font().families()[0] == INK_FONT                  # children inherit it
        language_wrapper.reset_language("Simplified_Chinese")
        retranslator.apply()                                          # what a language switch runs
        assert INK_FONT not in page.font().families()                 # it lacks much of that script
        language_wrapper.reset_language("Traditional_Chinese")
        retranslator.apply()
        assert page.font().families()[0] == INK_FONT
        assert INK_FONT not in app_style.build_stylesheet("light")    # the stylesheet never names it
    finally:
        language_wrapper.reset_language(previous)
        page.close()


def test_no_font_is_removed_while_the_process_runs():
    """Removing a loaded font pulls it out from under every widget still drawing with it - under
    offscreen on Windows it was the only family there was (progress.md #120). Fonts stay loaded."""
    from pathlib import Path
    root = Path(__file__).resolve().parents[2]
    offenders = [str(path.relative_to(root)) for folder in ("frontengine", "tests", "exe")
                 for path in (root / folder).rglob("*.py")
                 if re.search(r"remove(All)?ApplicationFonts?\b",
                              path.read_text(encoding="utf-8", errors="replace"))
                 and path.resolve() != Path(__file__).resolve()]
    assert not offenders


def test_pet_pages_and_dialogs_wear_the_ink_look_and_tools_do_not(make_main_window):
    from frontengine.ui.dialog.pet_photo import PetPhotoDialog
    window = make_main_window()
    for page in (window.pet_home_ui, window.pet_setting_ui):
        assert page.property("inkStyle") is True
        assert page.testAttribute(Qt.WidgetAttribute.WA_StyledBackground)
    for page in (window.tools_setting_ui, window.video_setting_ui, window.control_center_ui):
        assert page.property("inkStyle") is not True
    assert PetPhotoDialog.__init__.__code__.co_names.count("mark_ink") == 1
    from frontengine.ui.dialog import pet_customization, pet_wardrobe
    for module, name in ((pet_customization, "PetCustomizationDialog"), (pet_wardrobe, "PetWardrobeDialog")):
        assert "mark_ink" in getattr(module, name).__init__.__code__.co_names


@pytest.mark.parametrize("theme", ["light", "dark"])
def test_stylesheet_styles_every_control_from_the_tokens_only(theme):
    sheet = app_style.build_stylesheet(theme)
    for selector in ("QPushButton", "QLineEdit", "QComboBox", "QSpinBox", "QCheckBox::indicator",
                     "QRadioButton::indicator", "QSlider::handle", "QProgressBar", "QTabBar::tab", "QListView",
                     "QHeaderView::section", "QMenuBar", "QMenu::item", "QToolTip", "QScrollBar",
                     "QPushButton#primaryAction", "QListWidget#navSidebar", "QWidget#settingSection"):
        assert selector in sheet, selector
    tokens = {value.lower() for value in (LIGHT if theme == "light" else DARK).values()}
    literals = {color.lower() for color in re.findall(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6})\b", sheet)}
    assert literals <= tokens, literals - tokens
    other = DARK if theme == "light" else LIGHT
    assert other["window"].lower() not in literals


@pytest.mark.parametrize("theme", ["light", "dark"])
def test_every_referenced_icon_ships(theme):
    sheet = app_style.build_stylesheet(theme)
    urls = re.findall(r"url\(([^)]+)\)", sheet)
    assert urls
    for url in urls:
        assert os.path.isfile(url), url


def test_applying_sets_the_palette_and_replaces_the_stylesheet():
    widget = QWidget()
    widget.setStyleSheet("QLabel { color: red; }")
    app_style.apply_app_style(widget, "dark")
    assert "color: red" not in widget.styleSheet()
    assert widget.palette().color(QPalette.ColorRole.Window).name().lower() == DARK["window"].lower()
    assert widget.palette().color(QPalette.ColorRole.Highlight).name().lower() == DARK["accent"].lower()
    app_style.apply_app_style(widget, "light")
    assert widget.palette().color(QPalette.ColorRole.Window).name().lower() == LIGHT["window"].lower()


def test_schedule_defaults_to_light_and_dark_and_refresh_reemits():
    hours = iter([12, 12, 12])
    config = {"enabled": True}
    service = ThemeScheduleService(lambda: config, hour_provider=lambda: next(hours))
    seen = []
    service.theme_changed.connect(seen.append)
    service.poll_once()
    service.poll_once()                     # same theme: nothing new
    service.refresh()                       # re-enabling applies it again
    assert seen == ["light", "light"]


@pytest.fixture
def window(make_main_window):
    return make_main_window({"language": "English", "theme": "dark_amber.xml"})


def test_startup_turns_a_legacy_theme_into_dark_and_the_menu_switches_it(window):
    from frontengine.user_setting.user_setting_file import user_setting_dict
    window.startup_setting()
    assert user_setting_dict["theme"] == "dark"
    assert window.theme_actions["dark"].isChecked()
    window.theme_actions["light"].trigger()
    assert user_setting_dict["theme"] == "light"
    assert window.palette().color(QPalette.ColorRole.Window).name().lower() == LIGHT["window"].lower()


def test_a_scheduled_theme_shows_without_replacing_the_users_choice(window):
    from frontengine.user_setting.user_setting_file import user_setting_dict
    window._apply_theme("light")
    window._apply_scheduled_theme("dark")
    assert user_setting_dict["theme"] == "light"
    assert window.active_theme() == "dark"
    assert window.palette().color(QPalette.ColorRole.Window).name().lower() == DARK["window"].lower()
    window._apply_theme("system")
    assert window.active_theme() == "system"


def test_the_ink_font_keeps_its_descenders():
    """The bundled font draws "g" and "y" lower than the height it reports; labels leave room for them."""
    from PySide6.QtGui import QColor, QPainter, QPixmap
    from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget
    page = QWidget()
    app_style.mark_ink(page)
    column = QVBoxLayout(page)
    label = QLabel("gypqj")
    label.setWordWrap(True)
    column.addWidget(label)
    column.addStretch()
    page.setStyleSheet(app_style.build_stylesheet("light"))
    page.resize(300, 200)
    page.show()
    try:
        whole = QPixmap(300, 80)
        whole.fill(QColor("white"))
        painter = QPainter(whole)
        painter.setFont(label.font())
        painter.drawText(4, 40, label.text())
        painter.end()

        def inked(pixmap) -> int:
            image = pixmap.toImage()
            return sum(any(image.pixelColor(x, y).lightness() < 128 for x in range(image.width()))
                       for y in range(image.height()))
        assert inked(label.grab()) >= inked(whole)
        assert label.indent() == 0                  # and the text still starts at the label's edge
    finally:
        page.close()
        page.deleteLater()


def test_floating_controls_use_the_dark_themes_colours_and_a_shipped_arrow():
    """They repeat the colours because overlays do not import the interface; this keeps the two in step."""
    from frontengine.show import floating_style as floating
    assert floating.ARROW.is_file()
    assert (floating.TEXT, floating.EDGE, floating.HOVER) == (DARK["text"], DARK["well_edge"], DARK["hover"])
    assert (floating.CHOSEN, floating.ON_CHOSEN) == (DARK["selected"], DARK["on_selected"])
    assert floating.SHEET[-6:] == DARK["header"].lstrip("#")
    plain, hover = KINDS["pet"]
    assert floating.ACCENT == plain
    assert floating.ACCENT_HOVER == hover
    for ground in (floating.SHEET[-6:], floating.HOVER.lstrip("#")):
        assert app_style.contrast_ratio(floating.TEXT, "#" + ground) >= 4.5
    assert app_style.contrast_ratio(floating.ON_CHOSEN, floating.ACCENT) >= 4.5
