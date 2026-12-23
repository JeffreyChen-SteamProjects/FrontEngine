r"""
產生 Steam 商店與程式庫需要的全套素材。

跑法（從專案根目錄）::

    .venv\Scripts\python.exe steam_assets/generate.py [輸出資料夾 output folder] [--screenshots]

``--screenshots`` 只重出截圖，不動膠囊與程式庫圖。
``--screenshots`` renews the screenshots alone and leaves the capsules and library art as they are.

介面改過之後重跑一次，商店頁的截圖就不會跟實際程式脫節——這也是這支腳本進版控
的理由：圖可以重出，才不會變成沒人敢動的化石。


尺寸一律照 Steamworks 的規格寫死——差一兩個像素就會被退件，所以這裡不做「等比縮放
就好」那種偷懶。每種比例都是各自排版：橫式膠囊放得下一句副標，小膠囊只放得下名字
（它會被縮到 120×45，副標在那個尺寸只是雜訊）。

截圖是真的把程式渲染出來抓的，不是示意圖。布景和 trailer.py 共用：暫存設定資料夾、
scene.py 畫的桌布與示範檔案、四隻存好的寵物搬進新家、在電影時鐘上過了半天——畫的
是真正的視窗、覆蓋層與家園，不是插圖。
The screenshots are rendered from the real application, staged like the trailer: a
temporary settings folder, the wallpaper and sample files of scene.py, four saved pets
moving into a new home, half a day on the film clock.
"""
import json
import os
import sys

# trailer.py sets up the 1920x1080 offscreen screen and the temporary settings folder on import,
# so it has to come before anything that touches Qt.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import capsules  # noqa: E402
import scene  # noqa: E402
import trailer  # noqa: E402

from PySide6.QtCore import QRect, QSize, Qt  # noqa: E402
from PySide6.QtGui import (  # noqa: E402
    QColor, QFont, QIcon, QImage, QLinearGradient, QPainter,
)
from PySide6.QtWidgets import QApplication  # noqa: E402

from frontengine.ui.style.tokens import DARK as DARK_TOKENS  # noqa: E402

# 相對於這個檔案定位，換一台機器 clone 下來一樣跑得動
# Located relative to this file, so a fresh clone on another machine still runs
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def output_folder(argv: list[str], launch_dir: "os.PathLike[str] | str", default: str) -> str:
    """The folder the assets go to: the first argument, or ``default`` without one.

    A relative argument is read against ``launch_dir``, the folder the script was started in:
    importing trailer has already moved the process into its staging folder, so the current
    directory is the wrong base by now. An absolute argument is kept as given.
    """
    if not argv:
        return default
    return os.path.abspath(os.path.join(os.fspath(launch_dir), argv[0]))


SCREENSHOTS_ONLY = "--screenshots" in sys.argv
if SCREENSHOTS_ONLY:
    sys.argv.remove("--screenshots")
OUT = output_folder(sys.argv[1:], trailer.LAUNCH_DIR, os.path.join(REPO, "steam_assets"))

NAME = "FrontEngine"

# 取自程式自己的暗色主題（ui/style/tokens.py），商店頁和實際程式看起來才是同一個東西
# The application's own dark theme, so the store page and the program look like one thing.
ACCENT = QColor(DARK_TOKENS["accent"])
DARK = QColor("#12303e")
DARKER = QColor("#0a1d27")
SCRIM = (8, 26, 35)             # what is laid over a picture so text reads on it
TEXT = QColor("#ffffff")
MUTED = QColor(255, 255, 255, 215)

# (檔名, 寬, 高) — 全部依 Steamworks 規格
CAPSULES = [
    ("header_capsule_920x430", 920, 430),
    ("small_capsule_462x174", 462, 174),
    ("main_capsule_1232x706", 1232, 706),
    ("vertical_capsule_748x896", 748, 896),
    ("library_capsule_600x900", 600, 900),
    ("library_hero_3840x1240", 3840, 1240),
    ("page_background_1438x810", 1438, 810),
]


def font(size, bold=True, letter_spacing=0.0):
    value = QFont()
    value.setPixelSize(int(size))
    value.setBold(bold)
    if letter_spacing:
        value.setLetterSpacing(QFont.SpacingType.PercentageSpacing, 100 + letter_spacing)
    return value


def fit_font(text, max_width, start_size, bold=True):
    """
    找出「這段字放得進 max_width」的最大字級。

    字級寫死會在最重要的那張圖上出事：小膠囊只有 462px 寬，名字一長就被截掉，
    而它正是會被縮到 120×45、只靠名字辨識的那一張。
    The largest pixel size at which the text still fits. Hard-coding it fails on
    the image that matters most: the small capsule is 462px wide, a long name is
    simply cut off, and that is the one shrunk to 120x45 where the name is all
    there is.
    """
    from PySide6.QtGui import QFontMetrics

    size = int(start_size)
    while size > 8:
        candidate = font(size, bold)
        if QFontMetrics(candidate).horizontalAdvance(text) <= max_width:
            return candidate
        size -= 1
    return font(8, bold)


def backdrop(painter, width, height, shot=None, scrim=0.82):
    """底：深色漸層，有截圖的話墊在後面再壓一層暗罩讓文字讀得出來。"""
    gradient = QLinearGradient(0, 0, width, height)
    gradient.setColorAt(0.0, DARK)
    gradient.setColorAt(1.0, DARKER)
    painter.fillRect(0, 0, width, height, gradient)

    if shot is not None and not shot.isNull():
        # 先大幅縮小再放大 = 便宜的模糊。直接鋪原圖的話，裁切出來的是一塊看得出
        # 是滑桿和下拉選單、卻讀不出意思的碎片，看起來像破圖而不是底紋。
        # Shrink hard then grow back: a cheap blur. Laid in sharp, the crop is a
        # fragment of sliders and dropdowns - recognisable but meaningless, and it
        # reads as a rendering fault rather than as atmosphere.
        tiny = shot.scaled(QSize(max(1, width // 24), max(1, height // 24)),
                           Qt.AspectRatioMode.IgnoreAspectRatio,
                           Qt.TransformationMode.SmoothTransformation)
        scaled = tiny.scaled(QSize(width, height), Qt.AspectRatioMode.KeepAspectRatioByExpanding,
                             Qt.TransformationMode.SmoothTransformation)
        x = (width - scaled.width()) // 2
        y = (height - scaled.height()) // 2
        painter.drawImage(x, y, scaled)
        painter.fillRect(0, 0, width, height, QColor(*SCRIM, int(255 * scrim)))

    # 底部再壓一道，文字落在深色上
    fade = QLinearGradient(0, height * 0.45, 0, height)
    fade.setColorAt(0.0, QColor(*SCRIM, 0))
    fade.setColorAt(1.0, QColor(*SCRIM, 235))
    painter.fillRect(0, int(height * 0.45), width, int(height * 0.55) + 1, fade)


def draw_icon(painter, icon, x, y, size):
    if icon is None:
        return
    pixmap = icon.pixmap(QSize(size, size))
    if not pixmap.isNull():
        painter.drawPixmap(x, y, size, size, pixmap)


def accent_rule(painter, x, y, width, height=4):
    painter.fillRect(QRect(x, y, width, height), ACCENT)


def frame_shot(shot, ground, width=1920, height=1080):
    """把視窗畫面擺在壓暗的桌布中央，四周留白。
    The window in the middle of the darkened wallpaper, with room around it."""
    canvas = ground.scaled(QSize(width, height), Qt.AspectRatioMode.IgnoreAspectRatio,
                           Qt.TransformationMode.SmoothTransformation).convertToFormat(QImage.Format.Format_ARGB32)
    painter = QPainter(canvas)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform, True)
    painter.fillRect(canvas.rect(), QColor(16, 20, 24, 110))
    margin = 44
    scaled = shot.scaled(QSize(width - margin * 2, height - margin * 2),
                         Qt.AspectRatioMode.KeepAspectRatio,
                         Qt.TransformationMode.SmoothTransformation)
    x = (width - scaled.width()) // 2
    y = (height - scaled.height()) // 2
    for reach in range(18, 0, -3):
        painter.fillRect(x - reach, y - reach + 6, scaled.width() + 2 * reach, scaled.height() + 2 * reach,
                         QColor(0, 0, 0, 16))
    painter.drawImage(x, y, scaled)
    painter.end()
    return canvas


PAGES = (
    ("05_video", "tab_video_text"),
    ("06_text", "tab_text_text"),
    ("07_pet", "tab_pet_text"),
    ("08_widgets", "tab_widgets_text"),
    ("09_tools", "tab_tools_text"),
    ("10_presenting", "tab_presentation_text"),
    ("11_eye_care", "tab_screen_care_text"),
    ("12_control_center", "tab_control_center_text"),
)


def dress_the_desktop(application, desk):
    """Sample overlays around the window, which stands on the Desktop page with the video picked."""
    window, media = desk.window, desk.media
    window.setGeometry(620, 150, 1260, 660)
    window.sidebar.select_page_id("tab_start_text")
    desk.show_solid()
    desk.put(media.video, QRect(40, 320, 540, 304))
    desk.put(media.poster, QRect(40, 60, 174, 232))
    desk.put(media.animation, QRect(236, 60, 232, 232))
    desk.write("Deep work until 15:00", QRect(620, 40, 760, 84), 40)
    trailer.settle(application, 2.5)                    # the video has to show its first frames
    window.stage.select(desk.layer_of(media.video.stem))
    desk.refresh()
    application.processEvents()


def screenshots():
    """
    把程式真的渲染出來逐頁抓圖，再合成到 1920×1080 的底板上。

    **語言強制英文**：這台機器的 Steam 設定是繁體中文，程式的首次啟動語言功能會照做，
    而商店的預設語言是英文。舞台上先放好示範檔案，空的舞台看不出它的用途。

    **English on purpose**: this machine's Steam is set to Traditional Chinese and the
    first-launch language feature honours it, but the store's default is English. The
    sample files go on the stage first: an empty one does not show what it is for.
    """
    application = QApplication.instance()
    window, media = trailer.open_window(application)
    desk = scene.Desktop(window, media)

    # The pet home first: staged like the trailer, then half a working day on the film clock.
    home = window.pet_home_ui
    trailer.stage_page(application, home)
    window.page_stack.setCurrentWidget(home)
    window.sidebar.select_page(window.page_stack.indexOf(home))
    home.create_home()
    trailer.wait_for_art(application, home)
    trailer.run_home(application, home, 6)              # on their feet, before any of them takes a seat
    pets = capsules.pet_portraits(home.view)
    presets = home.layout_panel.presets
    presets.setCurrentIndex(presets.findData("cozy"))
    home.layout_panel.apply_layout()
    trailer.decorate(home, "cream_stripes", "oak_planks")
    # Half a day or so, until a clear afternoon: rain streaks read as scratches on a capsule.
    from frontengine.utils.pet_game.environment import weather
    from frontengine.utils.pet_game.schedule import game_hour
    trailer.run_home(application, home, 600)
    for _ in range(2000):
        world = home.service.world
        if weather(world.home, world.time_ms) == "clear" and 10 <= game_hour(world.time_ms) <= 16                 and trailer.settled_at_home(home):
            break
        trailer.run_home(application, home, 10)
    else:
        print("warning: the pets never settled at home on a clear day")
    application.processEvents()

    def save(name, image):
        path = os.path.join(OUT, "screenshots", f"{name}_1920x1080.png")
        image.save(path)
        print(f"  screenshot: {os.path.basename(path)}  {image.width()}x{image.height()}")

    save("02_pet_home_close", trailer.close_up_image(home.view, 3.0, trailer.home_center(home)))
    save("03_pet_home_desktop", trailer.desktop_image(home))
    save("04_pet_home", frame_shot(window.grab().toImage(), desk.wallpaper))
    dress_the_desktop(application, desk)
    save("01_desktop", desk.image())
    window.resize(1360, 900)

    for name, page_id in PAGES:
        window.sidebar.select_page_id(page_id)
        trailer.settle(application, 0.3)
        desk.refresh()
        application.processEvents()
        save(name, frame_shot(window.grab().toImage(), desk.wallpaper))
    return pets


def main():
    # 一定要留著參考：QApplication 被回收的話，後面所有繪圖都會失敗。
    # 用 setApplicationName 而不是 assert 來持有它——assert 在 -O 編譯時會整行
    # 消失，那時候持有的理由也跟著消失了。
    # Keep the reference: garbage-collecting QApplication takes every later paint
    # call with it. Held through setApplicationName rather than an assert, because
    # -O strips asserts entirely and would take the reason for holding it too.
    # English on purpose: the store's default language, and the page is read by everyone. The
    # settings also keep the picture behind the window to the built-in one (see trailer.SETTINGS).
    with open("user_setting.json", "w", encoding="utf-8") as handle:
        json.dump(trailer.SETTINGS, handle)
    application = QApplication([])
    application.setApplicationName(NAME)
    trailer._use_film_clock()
    os.makedirs(os.path.join(OUT, "screenshots"), exist_ok=True)
    icon_path = os.path.join(REPO, "exe", "frontengine.ico")
    icon = QIcon(icon_path) if os.path.exists(icon_path) else None

    print("=== screenshots (rendered from the real application) ===")
    pets = screenshots()
    if SCREENSHOTS_ONLY:
        print(f"\nscreenshots written to: {OUT}")
        return

    print("=== capsules ===")
    kinds = {
        "header_capsule_920x430": "header",
        "small_capsule_462x174": "small",
        "main_capsule_1232x706": "main",
        "vertical_capsule_748x896": "vertical",
        "library_capsule_600x900": "library",
        "library_hero_3840x1240": "hero",
        "page_background_1438x810": "background",
    }
    for name, width, height in CAPSULES:
        image = capsules.compose(kinds[name], width, height, icon, pets)
        path = os.path.join(OUT, f"{name}.png")
        image.save(path)
        print(f"  {name}.png  {image.width()}x{image.height()}")

    logo = capsules.library_logo(icon)
    logo.save(os.path.join(OUT, "library_logo_1280x720.png"))
    print(f"  library_logo_1280x720.png  {logo.width()}x{logo.height()}  (transparent)")

    if icon is not None:
        for size in (32, 184):
            pixmap = icon.pixmap(QSize(size, size))
            pixmap.save(os.path.join(OUT, f"community_icon_{size}x{size}.png"))
            print(f"  community_icon_{size}x{size}.png")

    print(f"\nall assets written to: {OUT}")


if __name__ == "__main__":
    main()
