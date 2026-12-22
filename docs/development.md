# Development guide

For people who change FrontEngine itself. How to use it is in the [README](../README.md) and the
[documentation](https://frontengine.readthedocs.io/en/latest/).

- [Set up](#set-up)
- [Tests](#tests)
- [Checks on a real screen](#checks-on-a-real-screen)
- [Build the Windows program](#build-the-windows-program)
- [Documentation](#documentation)
- [Plugins](#plugins)
- [Embed pages in another application](#embed-pages-in-another-application)
- [How overlays are drawn](#how-overlays-are-drawn)
- [Branches, CI and releases](#branches-ci-and-releases)

## Set up

```bash
git clone https://github.com/JeffreyChen-SteamProjects/FrontEngine.git
cd FrontEngine
pip install -r dev_requirements.txt
pip install -e .
python -m frontengine
```

Python 3.11 or later, but not 3.14.0 to 3.14.4: a native Qt crash was reproduced on Windows with 3.14.4. A virtual
environment made with one of those has to be made again, and an executable that contains one has to be built again.

Read [`architecture_explore.md`](../architecture_explore.md) before you add a page or an overlay. Some things change
together (the Control Center registry, seven language dictionaries, seven documentation trees), and the tests check it.

Puppet pets need Rigora, which is private. Install it from an authorised checkout beside this one:
`pip install "../Rigora[gui]"`.

## Tests

```bash
python -m pytest tests/ -q                       # everything
python -m pytest tests/unit_test/test_media_pages.py -q
python -m pyflakes frontengine/ exe/ tests/      # a clean tree prints nothing
```

The suite runs with Qt's offscreen platform and needs no display, sound card or camera. Anything that touches the outside
world takes an injectable source, so a test can pass a fake one. A test must never have a real effect: no media keys, no
clipboard, no windows of other programs.

## Checks on a real screen

Offscreen tests cannot see window handles, DPI, sound, cameras or virtual desktops. These scripts can. They open only
their own windows, and give their results as files.

| Command | What it checks |
| --- | --- |
| `py tests/integration/gui_acceptance.py OUTPUT_DIR` | Opens every page on a hidden desktop, runs its main features, and saves a picture of each |
| `py tests/integration/entry_inventory.py docs/design/entry-inventory.md` | Lists every page, menu entry and command, and runs each one. Run it again whenever one of them changes |
| `python -m tests.integration.scene3d_gl_smoke --report REPORT` | 3D scenes: transparency, animation, transitions, the editor and the independent output |
| `bash tests/integration/linux_scene3d_acceptance.sh` | The suite and a software OpenGL check in a disposable Linux container |
| `py -m benchmarks.scene_composition --output build/scene-benchmark.json` | How long composing a scene takes; see [the benchmarks](benchmarks/README.md) |

`scene3d_gl_smoke` takes more switches: `--media-fixtures FIXTURES` for the files below, `--camera` for a real virtual camera
(needs PyAV, pyvirtualcam and its driver) and `--stress-vertices 250000`. A missing device fails the check you asked for;
what you leave out is reported as `not_run`.

## Build the Windows program

```bash
pip install -r requirements.txt
python exe/build_exe.py                  # a folder; keep all of it together
python exe/build_exe.py --onefile        # a single file
```

- `--jobs N` limits the parallel compile jobs, and with them the memory; `--jobs -2` leaves two cores free.
- `--steam-runtime PATH_TO_steam_api64.dll` puts the Steam library beside the program. The SDK and `steam_appid.txt` are
  never included.
- Python 3.14 needs Nuitka 4.3.1 or later. Qt must be 6.11.2 or later, below 6.13.
- Install Rigora first if the build should contain Puppet pets.

Every GitHub release has this build ready, as `FrontEngine-<version>-windows-x64.zip`, without `steam_api64.dll`.

To check a finished build, run it on a real desktop with new folders for the reports:

```bash
py tests/integration/scene_build_fixtures.py FIXTURES --puppet SAMPLE.puppet
FrontEngine.exe --verify-scene-build FIXTURES REPORT
FrontEngine.exe --verify-3d-scene-build REPORT --require-compiled
```

The program then tests itself with temporary settings and muted previews, writes `result.json` and pictures, and exits.
Look at both the report and the exit code.

## Documentation

Three things describe FrontEngine to its users, and a change they can see updates all three in the same commit:

- `README.md` and its nine translations in `README/`, which have the same sections in the same order
- the seven trees in `docs/source/docs/`, which have the same pages (`test_documentation.py` checks this)
- the guide inside the application (*Help → How to use...*), whose text is in the language dictionaries

Write for someone who wants to get something done. Name buttons exactly as the screen does. Say what happens, and leave
out how it works inside; that belongs here or in `architecture_explore.md`.

```bash
py -m sphinx -b html docs/source OUTPUT_DIR      # must finish without a warning
```

## Plugins

A plugin is a folder in `plugins/`, or a single Python file, that adds its own pages. It either names them in
`FRONTENGINE_TABS = {"name": WidgetClass}` or registers them in `register(registry)`.
[`examples/plugins/clock`](../examples/plugins/clock) is a complete one. The manifest version is 1.

Your own launcher can add a page without a plugin:

```python
from PySide6.QtWidgets import QLabel
from frontengine import FrontEngine_EXTEND_TAB, start_front_engine


class HelloPage(QLabel):
    def __init__(self):
        super().__init__("Hello")


FrontEngine_EXTEND_TAB.update({"Hello": HelloPage})
start_front_engine()
```

For a plugin:

- `plugin.json` (or a sidecar of a single file) declares the version, identity, entry point and capabilities.
- The user approves the exact content of a plugin before its code is imported. Changed code asks again.
- A page can offer `overlay_widgets` for the Control Center, `get_state` and `set_state` for presets, and
  `release_overlay_resources` and `shutdown` for closing.
- A preset never loads code.
- Declarations and approval are not a sandbox. A plugin has the same rights as FrontEngine.

The files other people can make are described in [`docs/formats`](formats): scenes, pet characters, Puppet scripts and
[furniture packs](formats/home-pack-v1.md).

## Embed pages in another application

JEditor and PyBreeze embed the FrontEngine window. The rules are in
[the runtime lifetime guide](formats/runtime-lifetime.md). In short:

- One process has one FrontEngine window, and one settings folder has one process.
- A single settings page needs an explicit `DefaultSettingsLifetime`, passed as `lifetime=`. Save and stop the page first,
  then close the lifetime, and wait for its `finished` signal before the host exits.
- Closing can be refused when something could not be saved. The host then keeps the window open.
- Pet characters, home pictures, photos and furniture packs are read from the settings folder the page was given, whatever
  the host's working directory is.

What other projects rely on is listed in [`architecture.md`](../architecture.md), section 6.

## How overlays are drawn

*Settings → Advanced → Overlay rendering* offers three choices, and *Rendering status...* shows which one is in use.

- **Auto** paints see-through overlays with ordinary Qt painting. Their content is drawn by the processor either way, and
  with some graphics drivers the see-through part of an OpenGL window turned black and hid the whole screen.
- **GPU** composes images, GIFs and text with OpenGL, and falls back to software, with the reason, if it cannot start.
  With a solid background for keying, *Auto* does this too.
- **Software** never uses OpenGL for this.

Eye care, focus, everything on the Presenting page and the desktop pets always use Qt painting. Particles and 3D scenes need
OpenGL; they check first that their window really is see-through, and say so if it is not. A video, a web page and a
Puppet pet have windows of their own.

An overlay that has not changed is not drawn again: one finished frame (up to 16 megapixels) is kept until its content,
size, opacity, order or DPI changes.

## Branches, CI and releases

```
feat/xyz  --PR-->  dev  --PR-->  main
                    |              |
              CI, no release   CI + release
```

Branch from `dev` and open the pull request against `dev`, one feature each. Merging `dev` into `main` publishes a new
version, and nothing else does.

| Workflow | When | What |
| --- | --- | --- |
| `ci.yml` | Push or pull request to `main` or `dev`, by hand, and every night | Tests on Windows with every supported Python, builds a wheel from the checkout, installs and starts it; the suite on macOS |
| `nightly.yml` | Every day | Calls `ci.yml`. The schedule is kept apart because GitHub switches off workflows with a schedule after 60 quiet days |
| `release.yml` | A pull request from `dev` is merged into `main`, or by hand | New version, PyPI, GitHub release, `dev` moved forward to the released commit |
| `windows-exe.yml` | Called by `release.yml`, or by hand | Builds the Windows program and adds it to the release |

- The last number of the version goes up by itself. For a bigger step, or to repeat a publish that failed, run
  *Actions → Release → Run workflow* and choose the part to raise.
- `pyproject.toml` is the development package (`frontengine_dev`), `stable.toml` the published one (`frontengine`). Do not
  edit the versions by hand.
- Commits marked to skip CI, such as the version bump, leave no CI result. Run *Actions → CI → Run workflow* to check a
  branch.
- The only secret is `PYPI_API_TOKEN`, a PyPI token for the `frontengine` project.
