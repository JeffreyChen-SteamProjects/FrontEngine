"""Open a web page file so that it can reach its own folder and nothing else on the computer.

Loaded as ``file://`` a page may read every file there is, and a WebSocket can carry what it read away.
Qt has no setting in between: without that access a page cannot load its own pictures and scripts, and a
request interceptor does not see what a worker asks for. So page files get an address of their own scheme,
which answers with the files beside the page and has no way to a ``file://`` address.
"""
from __future__ import annotations

import os
import uuid
from pathlib import Path

from PySide6.QtCore import QCoreApplication, QFile, QIODevice, QMimeDatabase, QObject, QUrl
from PySide6.QtWebEngineCore import (
    QWebEngineSettings, QWebEngineUrlRequestJob, QWebEngineUrlScheme, QWebEngineUrlSchemeHandler,
)

from frontengine.utils.logging.loggin_instance import front_engine_logger

SCHEME = b"frontengine-page"
# Chromium runs scripts only from the types it knows; the type database of a system may say otherwise.
_CONTENT_TYPES = {".html": "text/html", ".htm": "text/html", ".css": "text/css", ".js": "text/javascript",
                  ".mjs": "text/javascript", ".json": "application/json", ".wasm": "application/wasm",
                  ".svg": "image/svg+xml"}


def register_scheme() -> None:
    """Tell Qt about the scheme; it only listens before the first web page of the process."""
    if scheme_known():
        return
    scheme = QWebEngineUrlScheme(SCHEME)
    scheme.setSyntax(QWebEngineUrlScheme.Syntax.Host)
    scheme.setFlags(QWebEngineUrlScheme.Flag.CorsEnabled | QWebEngineUrlScheme.Flag.FetchApiAllowed)
    QWebEngineUrlScheme.registerScheme(scheme)


def scheme_known() -> bool:
    """Whether the scheme was registered in time."""
    return bytes(QWebEngineUrlScheme.schemeByName(SCHEME).name()) == SCHEME


register_scheme()


def file_in_folder(folder: Path, name: str) -> Path | None:
    """The file ``name`` means inside the folder, or None; a path that leads out is not even looked at."""
    target = Path(os.path.normpath(folder / name.lstrip("/")))
    try:
        if target.is_relative_to(folder) and target.is_file() and target.resolve().is_relative_to(folder.resolve()):
            return target
    except (OSError, ValueError):               # a name no file can have
        pass
    return None


class LocalPages(QWebEngineUrlSchemeHandler):
    """Gives every folder an address that cannot be guessed, and answers for the files in it."""

    def __init__(self, parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._folders: dict[str, Path] = {}

    def address(self, page: Path) -> QUrl:
        """The address of a page file; the same folder keeps its address, and with it what its pages stored."""
        folder = Path(os.path.normpath(page.absolute().parent))
        host = next((known for known, path in self._folders.items() if path == folder), None) or uuid.uuid4().hex
        self._folders[host] = folder
        url = QUrl()
        url.setScheme(SCHEME.decode())
        url.setHost(host)
        url.setPath("/" + page.name, QUrl.ParsingMode.DecodedMode)
        return url

    def requestStarted(self, job: QWebEngineUrlRequestJob) -> None:  # noqa: N802 - Qt's name
        url = job.requestUrl()
        folder = self._folders.get(url.host())
        path = folder and file_in_folder(folder, url.path(QUrl.ComponentFormattingOption.FullyDecoded))
        if not path or bytes(job.requestMethod()) != b"GET":
            job.fail(QWebEngineUrlRequestJob.Error.UrlNotFound)
            return
        device = QFile(str(path), job)
        if not device.open(QIODevice.OpenModeFlag.ReadOnly):
            job.fail(QWebEngineUrlRequestJob.Error.RequestFailed)
            return
        kind = _CONTENT_TYPES.get(path.suffix.lower()) or QMimeDatabase().mimeTypeForFile(str(path)).name()
        job.reply(kind.encode(), device)


_pages: LocalPages | None = None


def _installed_pages(profile) -> LocalPages:
    global _pages
    if _pages is None:
        _pages = LocalPages(QCoreApplication.instance())
    if profile.urlSchemeHandler(SCHEME) is None:
        profile.installUrlSchemeHandler(SCHEME, _pages)
    return _pages


def load_page(view, url: QUrl) -> None:
    """Load an address in a web view; a page file only gets to see its own folder."""
    if url.isLocalFile():
        if scheme_known():
            opened = _installed_pages(view.page().profile()).address(Path(url.toLocalFile()))
            if url.hasQuery():
                opened.setQuery(url.query())
            if url.hasFragment():
                opened.setFragment(url.fragment())
            url = opened
        else:
            # Another web page was open before this module was imported. The page then loses its own
            # pictures and scripts, which is better than handing it the computer.
            front_engine_logger.warning("[local_page] scheme registered too late: the page opens without its files")
            view.settings().setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessFileUrls, False)
    view.load(url)
