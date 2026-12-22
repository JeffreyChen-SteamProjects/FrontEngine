"""Layout kit after the redesign: one centred column, header actions, even controls, calm headings."""
import re

import pytest
from PySide6.QtCore import QCoreApplication, QRect
from PySide6.QtGui import QGuiApplication, QPalette
from PySide6.QtWidgets import QApplication, QComboBox, QPushButton

from frontengine.ui.page.action_menu import ActionMenu
from frontengine.ui.page.layout_kit import CONTENT_MAX_WIDTH, SettingPage
from frontengine.ui.style.app_style import apply_app_style, build_palette
from frontengine.ui.style.tokens import DARK, LIGHT
from frontengine.utils.multi_language.english import english_word_dict
from frontengine.utils.multi_language.france import french_word_dict
from frontengine.utils.multi_language.germany import germany_word_dict
from frontengine.utils.multi_language.italy import italian_word_dict
from frontengine.utils.multi_language.russian import russian_word_dict


def _page(wide=False, *, lifetime_factory):
    lifetime_factory()
    page = SettingPage("tab_video_text", "page_subtitle_video", "Video", "", wide=wide, lifetime=lifetime_factory())
    section = page.add_section("section_source", "Source")
    section.add_row("section_where", QComboBox(), "Where")
    page.finish_body()
    apply_app_style(page, "light")
    page.resize(1600, 700)
    page.show()
    QCoreApplication.processEvents()
    return page, section


def test_sections_stay_in_one_centred_column_on_a_wide_window(*, lifetime_factory):
    lifetime_factory()
    page, section = _page(lifetime_factory=lifetime_factory)
    assert section.width() <= CONTENT_MAX_WIDTH
    left = section.mapTo(page, section.rect().topLeft()).x()
    right = page.width() - (left + section.width())
    assert abs(left - right) <= 16                     # centred (the scroll bar may take a few pixels)
    title = page.title_label.mapTo(page, page.title_label.rect().topLeft()).x()
    assert abs(title - left) <= 2                      # the title lines up with the cards
    page.close()


def test_wide_pages_use_the_whole_width(*, lifetime_factory):
    lifetime_factory()
    page, section = _page(wide=True, lifetime_factory=lifetime_factory)
    assert section.width() > CONTENT_MAX_WIDTH
    page.close()


def test_header_actions_sit_beside_the_title(*, lifetime_factory):
    lifetime_factory()
    page = SettingPage("tab_video_text", "page_subtitle_video", "Video", lifetime=lifetime_factory())
    button = page.add_header_action(QPushButton("Help"))
    page.resize(1200, 500)
    page.show()
    QCoreApplication.processEvents()
    assert button.isVisible()
    assert button.mapTo(page, button.rect().topLeft()).x() > page.title_label.mapTo(page, page.title_label.rect().topLeft()).x() + 200
    page.close()


def test_menu_buttons_are_as_tall_as_ordinary_buttons(*, lifetime_factory):
    lifetime_factory()
    page, section = _page(lifetime_factory=lifetime_factory)
    plain, extra = QPushButton("Choose"), QPushButton("Other")
    holder = section.add_actions(plain, extra)
    QCoreApplication.processEvents()
    menu = holder.findChild(ActionMenu)
    assert abs(menu.height() - plain.height()) <= 1
    page.close()


@pytest.mark.parametrize("words", [english_word_dict, germany_word_dict, russian_word_dict, french_word_dict,
                                   italian_word_dict])
def test_section_headings_are_not_shouted(words):
    loud = [key for key, value in words.items()
            if re.fullmatch(r"section_[a-z_]+", key) and len(value) > 2 and value.isupper()]
    assert not loud


def test_the_main_window_theme_reaches_self_painted_widgets():
    before = QGuiApplication.palette()
    try:
        from PySide6.QtWidgets import QWidget
        window = QWidget()
        apply_app_style(window, "dark", application=True)
        assert QApplication.palette().color(QPalette.ColorRole.Base).name().lower() == DARK["input"].lower()
        apply_app_style(window, "light", application=True)
        assert QApplication.palette().color(QPalette.ColorRole.Base).name().lower() == LIGHT["input"].lower()
        assert build_palette("light").color(QPalette.ColorRole.Mid).name().lower() == LIGHT["border"].lower()
    finally:
        QGuiApplication.setPalette(before)


_OWN_LIGHTS = {DARK[name].lower() for name in DARK if name.startswith("kind_") or name in ("selected", "accent")}


def _is_bright(color):
    """As a platform background is. The light colours this design fills buttons and tabs with do not count."""
    return color.lightness() > 200 and color.name() not in _OWN_LIGHTS


def _solid_bright_share(image):
    """How much of the image is filled with bright colour, in 8 x 8 blocks.

    Single pixels on a grid counted the pet pages' 2 px paper-coloured outlines: whether a row of
    samples happened to land on one moved the same page between 1 % and 8 %. A background fills
    whole blocks; a line or a letter does not."""
    blocks = [(x, y) for y in range(0, image.height() - 8, 8) for x in range(0, image.width() - 8, 8)]
    solid = sum(1 for x, y in blocks
                if all(_is_bright(image.pixelColor(x + across, y + down))
                       for across in (0, 3, 7) for down in (0, 3, 7)))
    return solid / len(blocks)


def test_a_white_background_is_told_from_outlines():
    from PySide6.QtGui import QColor, QImage, QPainter
    image = QImage(400, 400, QImage.Format.Format_RGB32)
    image.fill(QColor(DARK["window"]))
    painter = QPainter(image)
    for y in range(0, 400, 16):                        # outlines on every second sampled row
        painter.fillRect(0, y, 400, 2, QColor("white"))
    assert _solid_bright_share(image) == 0
    painter.fillRect(0, 0, 400, 20, QColor("white"))   # a 20 px strip of platform white
    painter.end()
    assert _solid_bright_share(image) > 0.005


def test_no_page_paints_a_white_platform_background_in_the_dark_theme(make_main_window):
    """Every page drawn in the dark theme stays dark apart from its text and art (R5 sweep)."""
    before = QGuiApplication.palette()
    window = make_main_window({"language": "English", "theme": "dark"})
    window.startup_setting()
    window.showNormal()
    window.resize(1280, 800)
    try:
        for index in range(window.page_stack.count()):
            window.sidebar.select_page(index)
            QCoreApplication.processEvents()
            # The page alone is see-through, so it is cut out of the whole window: the panel under it
            # counts, the sidebar's bright selection does not.
            corner = window.page_stack.mapTo(window, window.page_stack.rect().topLeft())
            image = window.grab(QRect(corner, window.page_stack.size())).toImage()
            bright = _solid_bright_share(image)
            assert bright < 0.005, (type(window.page_stack.widget(index)).__name__, bright)
    finally:
        QGuiApplication.setPalette(before)
