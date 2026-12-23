"""A web page file sees the files beside it and nothing else on the computer."""
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest
from PySide6.QtCore import QUrl
from PySide6.QtWebEngineCore import QWebEngineSettings, QWebEngineUrlRequestJob

from frontengine.show.web import local_page
from frontengine.show.web.local_page import LocalPages, file_in_folder, load_page, scheme_known

SAVED = "saved for the page"

_PAGE = """<link rel=stylesheet href=look.css><body>x<script src="parts/a.js"></script><script>
var r={script:window.part||'none'};
const xhr=(k,u)=>new Promise(d=>{var x=new XMLHttpRequest();x.onload=()=>{r[k]=x.responseText.slice(0,20);d()};
 x.onerror=()=>{r[k]='refused';d()};try{x.open('GET',u);x.send()}catch(e){r[k]='refused';d()}});
const code="var x=new XMLHttpRequest();x.onload=()=>postMessage(x.responseText);x.onerror=()=>postMessage('refused');"+
 "x.open('GET','SECRET');x.send()";
const worker=()=>new Promise(d=>{var w=new Worker(URL.createObjectURL(new Blob([code])));
 w.onmessage=e=>{r.worker=e.data;d()};w.onerror=()=>{r.worker='refused';d()}});
window.onload=async()=>{r.style=getComputedStyle(document.body).color;await xhr('own','own.txt');
 await xhr('beside','../secret.txt');await xhr('encoded','%2e%2e/secret.txt');await xhr('file','SECRET');
 await worker();document.title=JSON.stringify(r)}</script>"""

_RUN = """
import os, sys
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer
from frontengine.show.web.webview import WebWidget
app = QApplication([])
widgets, told = [WebWidget(sys.argv[1], is_file=True), WebWidget(sys.argv[2])], []
def tell(title):
    if title.startswith("{"):
        told.append(title)
        print(title, flush=True)
    if len(told) == len(widgets):
        os._exit(0)
for widget in widgets:
    widget.titleChanged.connect(tell)
    widget.show()
QTimer.singleShot(100000, lambda: os._exit(3))
app.exec()
"""


class _Job:
    def __init__(self, url: QUrl, method: bytes = b"GET") -> None:
        self.url, self.method, self.failed, self.kind, self.data = url, method, None, None, None

    def requestUrl(self) -> QUrl:
        return self.url

    def requestMethod(self) -> bytes:
        return self.method

    def fail(self, error) -> None:
        self.failed = error

    def reply(self, kind: bytes, device) -> None:
        self.kind, self.data = kind, bytes(device.readAll())
        device.close()


@pytest.fixture
def pages(tmp_path, monkeypatch):
    """The answering side with a fake request: QFile takes no parent that is not a QObject."""
    folder = tmp_path / "page"
    (folder / "parts").mkdir(parents=True)
    (folder / "index.html").write_text("<p>hi</p>", encoding="utf-8")
    (folder / "parts" / "100% a.js").write_text("1", encoding="utf-8")
    (tmp_path / "secret.txt").write_text(SAVED, encoding="utf-8")
    original = local_page.QFile
    monkeypatch.setattr(local_page, "QFile", lambda name, _parent: original(name))
    handler = LocalPages()

    def ask(path: str, method: bytes = b"GET") -> _Job:
        url = handler.address(folder / "index.html")
        url.setPath(path, QUrl.ParsingMode.DecodedMode)
        job = _Job(url, method)
        handler.requestStarted(job)
        return job
    return handler, folder, ask


def test_a_folder_answers_for_its_own_files(pages) -> None:
    _handler, _folder, ask = pages
    assert (ask("/index.html").kind, ask("/index.html").data) == (b"text/html", b"<p>hi</p>")
    assert (ask("/parts/100% a.js").kind, ask("/parts/100% a.js").data) == (b"text/javascript", b"1")


@pytest.mark.parametrize("path", ["/../secret.txt", "/parts/../../secret.txt", "/..\\secret.txt", "/", "/parts",
                                  "/missing.html", "/C:/Windows/win.ini", "/\\\\server\\share\\a", "//server/share/a", "/a\0b"])
def test_anything_else_is_not_found(pages, path) -> None:
    _handler, _folder, ask = pages
    job = ask(path)
    assert job.failed == QWebEngineUrlRequestJob.Error.UrlNotFound
    assert job.data is None


def test_an_unknown_folder_or_another_method_is_refused(pages) -> None:
    handler, folder, ask = pages
    assert ask("/index.html", b"POST").data is None
    url = handler.address(folder / "index.html")
    url.setHost("0" * 32)
    job = _Job(url)
    handler.requestStarted(job)
    assert job.data is None
    assert job.failed is not None


def test_a_link_out_of_the_folder_is_not_followed(tmp_path) -> None:
    folder = tmp_path / "page"
    folder.mkdir()
    (tmp_path / "secret.txt").write_text(SAVED, encoding="utf-8")
    try:
        (folder / "link.txt").symlink_to(tmp_path / "secret.txt")
    except OSError:
        pytest.skip("this account may not create links")
    assert file_in_folder(folder, "link.txt") is None


def test_a_folder_keeps_its_address_and_shares_it_with_no_other(tmp_path) -> None:
    handler = LocalPages()
    first, again, other = (handler.address(path) for path in (tmp_path / "a" / "x.html", tmp_path / "a" / "y z#.html",
                                                               tmp_path / "b" / "x.html"))
    assert first.host() == again.host() != other.host()
    assert len(first.host()) == 32
    assert again.path() == "/y z#.html"
    assert not again.hasFragment()


class _View:
    def __init__(self) -> None:
        self.loaded, self.switched = None, []

    def page(self) -> "_View":
        return self

    def profile(self) -> "_View":
        return self

    def settings(self) -> "_View":
        return self

    def urlSchemeHandler(self, _scheme):
        return None

    def installUrlSchemeHandler(self, scheme, _handler) -> None:
        self.switched.append(scheme)

    def setAttribute(self, attribute, value) -> None:
        self.switched.append((attribute, value))

    def load(self, url: QUrl) -> None:
        self.loaded = url


def test_only_page_files_get_the_other_address(tmp_path) -> None:
    assert scheme_known()
    web = _View()
    load_page(web, QUrl("https://example.com/a?b#c"))
    assert web.loaded.toString() == "https://example.com/a?b#c"
    assert web.switched == []
    page = QUrl.fromLocalFile(str(tmp_path / "x.html"))
    page.setQuery("big=1")
    page.setFragment("top")
    local = _View()
    load_page(local, page)
    assert local.loaded.scheme() == "frontengine-page"
    assert local.loaded.path() == "/x.html"
    assert (local.loaded.query(), local.loaded.fragment()) == ("big=1", "top")
    assert len(local.switched) == 1


def test_without_the_scheme_a_page_loses_its_files_rather_than_seeing_all(tmp_path, monkeypatch) -> None:
    monkeypatch.setattr(local_page, "scheme_known", lambda: False)
    view = _View()
    load_page(view, QUrl.fromLocalFile(str(tmp_path / "x.html")))
    assert view.switched == [(QWebEngineSettings.WebAttribute.LocalContentCanAccessFileUrls, False)]
    assert view.loaded.isLocalFile()


@pytest.mark.skipif(sys.platform != "win32", reason="needs a browser engine that starts without a sandbox set up")
def test_a_real_page_reads_its_folder_and_nothing_else(tmp_path) -> None:
    """Chosen as a file and typed as a file:// address: both open the same way."""
    folder = tmp_path / "page"
    (folder / "parts").mkdir(parents=True)
    secret = tmp_path / "secret.txt"
    secret.write_text(SAVED, encoding="utf-8")
    (folder / "own.txt").write_text("own", encoding="utf-8")
    (folder / "look.css").write_text("body{color:rgb(1,2,3)}", encoding="utf-8")
    (folder / "parts" / "a.js").write_text("window.part='loaded'", encoding="utf-8")
    page = folder / "page.html"
    page.write_text(_PAGE.replace("SECRET", secret.as_uri()), encoding="utf-8")
    environment = {**os.environ, "QT_QPA_PLATFORM": "offscreen", "QTWEBENGINE_CHROMIUM_FLAGS": "--disable-gpu",
                   "PYTHONPATH": str(Path(local_page.__file__).parents[3])}
    ran = subprocess.run([sys.executable, "-c", _RUN, str(page), page.as_uri()], env=environment,
                         cwd=tmp_path, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120, check=False)
    assert ran.returncode == 0, ran.stderr[-600:]
    seen = [json.loads(line) for line in ran.stdout.splitlines() if line.startswith("{")]
    assert seen == 2 * [{"script": "loaded", "style": "rgb(1, 2, 3)", "own": "own", "beside": "refused",
                    "encoded": "refused", "file": "refused", "worker": "refused"}]
