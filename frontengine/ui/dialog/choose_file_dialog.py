from pathlib import Path
from typing import Optional, List

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMessageBox, QWidget, QFileDialog

from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.language_wrapper import language_wrapper


# 動圖副檔名在多個選擇器裡重複出現
# The animation suffixes repeat across several pickers.
_GIF = ".gif"
_WEBP = ".webp"


def confirm_other_computers(trigger_ui: QWidget, title: str, names: List[str]) -> bool:
    """Ask before a file from somebody else makes this computer sign in to another one; no names, no question."""
    if not names:
        return True
    words = language_wrapper.language_word_dict
    box = QMessageBox(QMessageBox.Icon.Warning, title, words.get("other_computer_ask", "").format(names=", ".join(names)),
                      parent=trigger_ui)
    box.setTextFormat(Qt.TextFormat.PlainText)            # the names come out of somebody else's file
    # Buttons of our own: the standard ones are in English whatever the language.
    accept = box.addButton(words.get("other_computer_open", "Open anyway"), QMessageBox.ButtonRole.AcceptRole)
    cancel = box.addButton(words.get("dialog_cancel", "Cancel"), QMessageBox.ButtonRole.RejectRole)
    box.setDefaultButton(cancel)
    box.setEscapeButton(cancel)
    box.exec()
    accepted = box.clickedButton() == accept
    box.deleteLater()
    front_engine_logger.info(f"[choose_file] other computers accepted={accepted}")
    return accepted


def choose_file(
        trigger_ui: QWidget,
        file_filter: str,
        extensions: List[str],
        warning_message: str
) -> Optional[str]:
    """
    開啟檔案選擇對話框並驗證副檔名
    Open file dialog and validate extension

    :param trigger_ui: 觸發的 UI 元件 / Triggering UI widget
    :param file_filter: 檔案過濾器 / File filter string
    :param extensions: 允許的副檔名清單 / Allowed file extensions
    :param warning_message: 錯誤訊息 / Warning message if invalid
    :return: 檔案路徑或 None / File path or None
    """
    front_engine_logger.info(
        f"[choose_file] filter={file_filter}, extensions={extensions}, warning={warning_message}"
    )

    file_path_str = QFileDialog().getOpenFileName(
        parent=trigger_ui,
        dir=str(Path.cwd()),
        filter=file_filter
    )[0]

    lifetime = getattr(trigger_ui, 'lifetime', None)
    if lifetime is not None and not lifetime.accepting:
        return None

    if not file_path_str:
        # 使用者按了取消。那是刻意的動作，不是選錯檔案，別跳警告框罵人。
        # The user pressed Cancel. That is a deliberate action, not a bad pick,
        # so it does not deserve a warning box.
        front_engine_logger.info("[choose_file] cancelled")
        return None

    file_path = Path(file_path_str)

    if file_path.is_file() and file_path.suffix.lower() in extensions:
        return str(file_path)

    # 顯示錯誤訊息 / Show warning message
    message_box = QMessageBox(trigger_ui)
    # 訊息框的 parent 是主視窗，關掉之後不會自己消失，每選錯一次就多留一個
    # The box is parented to the main window and would otherwise outlive its
    # closing, leaving one behind per bad pick.
    message_box.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
    message_box.setText(warning_message)
    message_box.show()
    return None


def choose_gif(trigger_ui: QWidget) -> Optional[str]:
    """選擇 GIF 或 WebP 檔案 / Choose GIF or WebP file"""
    return choose_file(
        trigger_ui,
        file_filter="GIF WEBP (*.gif *.webp)",
        extensions=[_GIF, _WEBP],
        warning_message=language_wrapper.language_word_dict.get("gif_setting_message_box")
    )


def choose_image(trigger_ui: QWidget) -> Optional[str]:
    """選擇圖片檔案 / Choose image file"""
    return choose_file(
        trigger_ui,
        file_filter="Images (*.png *.jpg *.jpeg *.webp *.bmp)",
        extensions=[".png", ".jpg", ".jpeg", _WEBP, ".bmp"],
        warning_message=language_wrapper.language_word_dict.get("image_setting_message_box")
    )


def choose_wav_sound(trigger_ui: QWidget) -> Optional[str]:
    """選擇 WAV 音效檔案 / Choose WAV sound file"""
    return choose_file(
        trigger_ui,
        file_filter="WAV (*.wav)",
        extensions=[".wav"],
        warning_message=language_wrapper.language_word_dict.get("sound_player_setting_message_box_sound")
    )


def choose_player_sound(trigger_ui: QWidget) -> Optional[str]:
    """選擇音樂檔案 (mp3/mp4/wav) / Choose audio file"""
    return choose_file(
        trigger_ui,
        file_filter="Sound (*.mp4 *.mp3 *.wav)",
        extensions=[".mp3", ".mp4", ".wav"],
        warning_message=language_wrapper.language_word_dict.get("sound_player_setting_message_box_sound")
    )


def choose_pet(trigger_ui: QWidget) -> Optional[str]:
    """選擇 Puppet 模型 / Choose an Rigora Puppet model; other pets are layered characters."""
    return choose_file(
        trigger_ui,
        file_filter="Rigora puppet (*.puppet)",
        extensions=['.puppet'],
        warning_message=language_wrapper.language_word_dict.get("pet_choose_puppet_message")
    )


def choose_video(trigger_ui: QWidget) -> Optional[str]:
    """選擇影片檔案 (mp4) / Choose video file"""
    return choose_file(
        trigger_ui,
        file_filter="Video (*.mp4)",
        extensions=[".mp4"],
        warning_message=language_wrapper.language_word_dict.get("video_setting_message_box")
    )
