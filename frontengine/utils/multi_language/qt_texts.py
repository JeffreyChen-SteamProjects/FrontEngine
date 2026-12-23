"""Qt's own words in the language of the interface: Yes and No, OK, the file dialogs, the menu of a text field.

Qt brings these translations along. Without them a German question still ends in *Yes* and *No*.
"""
from __future__ import annotations

from PySide6.QtCore import QCoreApplication, QLibraryInfo, QTranslator
from shiboken6 import isValid

from frontengine.utils.logging.loggin_instance import front_engine_logger
from frontengine.utils.multi_language.language_wrapper import language_wrapper

# English is what Qt says by itself.
QT_LANGUAGES = {"Traditional_Chinese": "zh_TW", "Simplified_Chinese": "zh_CN", "Deutsch": "de", "Russian": "ru",
                "France": "fr", "Italy": "it"}


class QtTexts:
    """The one Qt translation in use. A program that embeds the main window never starts it: its buttons are its own."""

    def __init__(self) -> None:
        self.started = False
        self._translator: QTranslator | None = None

    def start(self) -> None:
        """Follow the language from now on."""
        self.started = True
        self.apply()

    def apply(self) -> None:
        """Take the current language; does nothing before ``start``."""
        application = QCoreApplication.instance()
        if not self.started or application is None:
            return
        if self._translator is not None and isValid(self._translator):
            application.removeTranslator(self._translator)
        self._translator = None
        code = QT_LANGUAGES.get(language_wrapper.language)
        if code is None:
            return
        translator = QTranslator(application)
        if translator.load(f"qtbase_{code}", QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)):
            application.installTranslator(translator)
            self._translator = translator
        else:
            front_engine_logger.warning(f"[QtTexts] no Qt translation for {language_wrapper.language}")


qt_texts = QtTexts()
