# FrontEngine

<p align="center">
  <strong>English</strong> ·
  <a href="README/README_zh-TW.md">繁體中文</a> ·
  <a href="README/README_zh-CN.md">简体中文</a> ·
  <a href="README/README_ja.md">日本語</a> ·
  <a href="README/README_ko.md">한국어</a> ·
  <a href="README/README_es.md">Español</a> ·
  <a href="README/README_fr.md">Français</a> ·
  <a href="README/README_de.md">Deutsch</a> ·
  <a href="README/README_pt-BR.md">Português (BR)</a> ·
  <a href="README/README_ru.md">Русский</a>
</p>

[![CI](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/frontengine)](https://pypi.org/project/frontengine/)
[![Python](https://img.shields.io/pypi/pyversions/frontengine)](https://pypi.org/project/frontengine/)

**Put anything on top of your screen, or behind everything else.**

A video in the corner while you work. A clock, a note, the weather. A pet that walks along your taskbar and has a
home of its own. Snow over the desktop, a filter that rests your eyes, a pen to draw on the screen while you present.
FrontEngine keeps them all in view, and your clicks still go through to the windows underneath.

[Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [Documentation](https://frontengine.readthedocs.io/en/latest/docs/Eng/eng_index.html)
 · [Watch a demo](https://youtu.be/fewogcb3b8Y)

![The FrontEngine window](image/FrontEngine.png)

## Contents

- [Install](#install)
- [Your first five minutes](#your-first-five-minutes)
- [What you can do](#what-you-can-do)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Presets and automation](#presets-and-automation)
- [Privacy](#privacy)
- [Windows, macOS and Linux](#windows-macos-and-linux)
- [Add-ons](#add-ons)
- [For developers](#for-developers)

## Install

| | |
| --- | --- |
| **Steam** | [FrontEngine on Steam](https://store.steampowered.com/app/2793470/FrontEngine/), with the Workshop |
| **Windows, no installer** | Download `FrontEngine-…-windows-x64.zip` from [Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases), unpack it and start `FrontEngine.exe` |
| **Python** | `pip install frontengine`, then `frontengine` |

You need Windows 10 or 11, macOS 13 or later, or Linux. Windows is the main platform;
[some features need it](#windows-macos-and-linux).

With `pip` you need Python 3.11 or later. Python 3.14.0 to 3.14.4 do not work, because Qt can crash on them; use
3.14.5 or later. `frontengine --preset "Work"` starts with a saved preset.

## Your first five minutes

1. **Drop a file on the miniature of your screen**, in the middle of the window. A picture, a video or a GIF is on the
   real screen at once, where you let go.
2. **Arrange it.** In the miniature, drag it to move it and pull a corner to resize it. Opacity, volume and speed are on
   the right. The real screen follows while you do it.
3. **Clear the screen.** *Close all* is at the top right of the window. `Ctrl+Shift+F12` does the same from
   anywhere.

An overlay can cover the whole screen, FrontEngine's own window included. If you ever get stuck, **`F12` quits
FrontEngine at once**, on Windows and, with permission, on macOS.

Looking for something? Press `Ctrl+K` and type what you want to do.

## What you can do

### Put things on the screen

- **[Video](https://frontengine.readthedocs.io/en/latest/docs/Eng/video.html), [pictures](https://frontengine.readthedocs.io/en/latest/docs/Eng/image.html) and [GIFs](https://frontengine.readthedocs.io/en/latest/docs/Eng/gif_and_webp.html)** at any opacity, on one screen or on
  all of them, in front of your windows or behind them. A folder of pictures becomes a slideshow.
- **[Web pages](https://frontengine.readthedocs.io/en/latest/docs/Eng/web.html)**, such as a chat or a live stream. Several addresses can take turns as a dashboard.
- **[Text](https://frontengine.readthedocs.io/en/latest/docs/Eng/text.html)**: a note, a clock, a countdown, the weather, or the contents of a file that another program keeps
  up to date.
- **[Sound](https://frontengine.readthedocs.io/en/latest/docs/Eng/sound.html)** in the background, and **[particles](https://frontengine.readthedocs.io/en/latest/docs/Eng/particle.html)** such as snow or leaves.
- **[Scenes](https://frontengine.readthedocs.io/en/latest/docs/Eng/scene.html)** that combine all of these. Arrange the layers with the mouse, animate them, add 3D models, and
  save the result as one file.
- **[Wallpapers](https://frontengine.readthedocs.io/en/latest/docs/Eng/wallpaper.html)** that change by themselves, with a folder for each screen, moving to the music if you
  like.

### Keep a pet

- **[Desktop pet](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet.html)**: choose one of six characters and it walks along your taskbar, climbs the edges of the
  screen and sits on your windows. Feed it, pet it, throw it a ball, dress it from a wardrobe of 43 pieces. It
  remembers you, and grows closer to you over time.
- **[Pet home](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet_home.html)**: a small house where your pets live by themselves. They sleep, eat, cook, play, make friends
  and work for coins. You furnish and paper the rooms, fill orders, send them on trips, welcome
  visitors, and watch the seasons pass. The home can also stand along the
  bottom of your desktop.

### Work with more comfort

- **[Focus](https://frontengine.readthedocs.io/en/latest/docs/Eng/focus.html)**: darken everything but the window you are using, or cover what distracts you.
- **[Eye care](https://frontengine.readthedocs.io/en/latest/docs/Eng/screen_care.html)**: colour filters, a reading ruler, reminders to look away, and a preview of how colours
  look with a colour vision deficiency.
- **[Widgets](https://frontengine.readthedocs.io/en/latest/docs/Eng/widgets.html)**: sticky notes, a task list with calendar import, a system monitor, a music spectrum and the
  song that is playing.

### Show and capture

- **[Present](https://frontengine.readthedocs.io/en/latest/docs/Eng/presentation.html)**: draw on the screen, highlight the pointer, show the keys you press, magnify, freeze the
  picture, or open an endless whiteboard.
- **[Tools](https://frontengine.readthedocs.io/en/latest/docs/Eng/tools.html)**: pick a colour, measure pixels and angles, capture and annotate an area, copy the text in a
  picture, record a GIF or a video, keep another program's window on top, or send part of your screen as a webcam.

### Keep it all in hand

The **[Control Center](https://frontengine.readthedocs.io/en/latest/docs/Eng/control_center.html)** lists everything on the screen. Each entry can be made fainter, muted, hidden or
closed by itself, or all of them together. One switch lowers the quality of everything when the battery matters.

## Keyboard shortcuts

They work everywhere, whichever window is in front. Change them under *Settings → Hotkeys*.

| Shortcut | What it does |
| --- | --- |
| `Ctrl+Shift+F12` | Close every overlay |
| `Ctrl+Shift+F11` / `F10` | Hide / show every overlay |
| `Ctrl+Shift+F9` | Mute everything |
| `Ctrl+Shift+↑` / `↓` | Make overlays more / less opaque |
| `Ctrl+Shift+L` | Let overlays take the mouse, so you can drag them; press again to click through |
| `Ctrl+Shift+→` | Next page of the web dashboard |
| `Ctrl+Shift+F8` | Show this list on the screen |
| `Ctrl+Shift+F7` | Freeze the screen, or let it go |
| `Ctrl+Shift+F6` / `F5` / `F4` | Music: play or pause / next / previous |
| `Ctrl+Shift+F3` | Move the window in front to the next monitor |
| `F12` | Quit FrontEngine at once |

Inside the FrontEngine window, `Ctrl+K` searches every page and command, and `Ctrl+B` folds the sidebar.

You can also use your phone or a MIDI controller: see *Settings → Remote control*.

## Presets and automation

A **preset** keeps how every page is set up, and what is on the screen, under a name. Load it with one click, at startup, or at a time of day.
Exported with its media, it moves to another computer as one file.

FrontEngine can also act by itself. All of this is on the *Settings* page:

- hide the overlays while a game or a film fills the screen, or while you are on battery
- apply a preset when a program comes to the front
- run your own rules, such as "weekdays from 9 to 17, when the browser is in front, load *Work*"
- show an overlay as a screensaver when you have been away
- take turns through several presets on a display that is always on
- remind you of something, every so many minutes or at a time of day

[Everything about presets and settings](https://frontengine.readthedocs.io/en/latest/docs/Eng/presets.html)

## Languages

English, 繁體中文, 简体中文, Deutsch, Русский, Français and Italiano. Change it under
*Settings → Language*; it applies at once and nothing you have open is closed.

## Privacy

Everything stays on your computer, except for these four features. Each is off until you use it.

| Feature | What is sent, and where |
| --- | --- |
| **Read text**, only for translating, asking, or when reading on your computer fails | The text or the picture you selected, to Anthropic, after you agree and with your own API key |
| **Chat with the pet** | What you write to it, to Anthropic, with your own API key |
| **Weather** | The place you typed, to Open-Meteo |
| **Phone remote** | Nothing leaves your home network. The connection is encrypted and the link changes every time |

- Your API key is read from the `ANTHROPIC_API_KEY` environment variable and is never saved.
- What reacts to sound reads the volume. Only the spectrum looks at the sound itself, in memory; nothing is recorded.
- **Sharing your screen?** FrontEngine can keep your overlays out of the picture that others see, by itself, whenever a
  meeting program is open. Set it up under *Settings → Screen-sharing privacy* (Windows). This keeps things tidy; it
  is not protection against someone who is determined to look.

## Windows, macOS and Linux

What is not in this table works on all three.

| Feature | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| React to sound, spectrum, microphone | ✅ | with extra | with PulseAudio |
| Move and arrange other windows | ✅ | with extra | X11 |
| Keep another window on top, change its opacity | ✅ | — | X11 |
| Live copy of another window | ✅ | with extra | — |
| Pet sits on other windows | ✅ | with extra | with `wmctrl` |
| Media keys, MIDI controller, `F12` to quit | ✅ | with extra | — |
| Song that is playing | ✅ | — | — |
| Keep overlays out of screen sharing | ✅ | — | — |
| Stay on one virtual desktop | ✅ | — | — |

- **macOS**: `pip install "frontengine[macos]"` adds these features. macOS then asks for permission to record the screen,
  use the microphone and control the computer. They have not been tested on a Mac yet.
- **Linux**: sound needs `parec` (package `pulseaudio-utils`), and works with PipeWire too. On Wayland a program may not
  move other windows; use an X11 session for that.
- *Help → Platform capabilities* shows what works on your computer, and why something does not.

## Add-ons

- **Steam Workshop**: presets, scenes, and furniture, themes and blueprints for the pet home. Get them, or publish your
  own, under *Presets → Manage Workshop*.
- **Furniture packs** for the pet home are plain folders of pictures. [How to make one](https://frontengine.readthedocs.io/en/latest/docs/Eng/pet_home.html)
- **Plugins** add pages of their own. A plugin is Python code with the same rights as FrontEngine, so install only what
  you trust. Loading is off until you turn it on, and you approve each plugin once.
- **Puppet pets** (`.puppet`) need the Rigora runtime, which is not published yet.
  [File formats](docs/formats/interoperability.md)

## For developers

```bash
pip install -r dev_requirements.txt
pip install -e .
python -m pytest tests/ -q                       # runs without a screen
python -m pyflakes frontengine/ exe/ tests/      # prints nothing when all is well
```

- [Development guide](docs/development.md): building the Windows program, checks on a real screen, embedding pages in
  another application, releases
- [Architecture](architecture_explore.md): every module and how they depend on each other
- [Contributing](CONTRIBUTING.md): branch from `dev`, one feature per pull request

Found a security problem? Please report it privately: [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE). Please also read the [Code of Conduct](Contributor_Covenant_Code_of_Conduct.md).
