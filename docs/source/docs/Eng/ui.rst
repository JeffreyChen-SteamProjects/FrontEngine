How to use
----------

.. image:: ../image/main/FrontEngine.png

.. note::

    Python 3.11+ is supported, except 3.14.0 through 3.14.4. For Python 3.14, use 3.14.5 or later.

    A native Qt crash was reproduced on Windows with Python 3.14.4; earlier 3.14 patches are excluded as a precaution. Recreate existing virtual environments with a compatible interpreter, and use that interpreter for source runs. EXEs that embed an excluded version need a rebuild with a compatible interpreter. Updating the FrontEngine package does not upgrade Python.

FrontEngine puts things on top of your screen - a video, an image, a web page,
some text, a desktop pet - and keeps them there while you carry on working.
Each of those is called an overlay. You can run as many as you like at once,
from different pages, on different monitors.

Your first overlay
==================

1. In the list on the left, pick the page for the kind of thing you want:
   Video, Image, Web, Text and so on. The list is grouped by what each page is
   for, so related pages sit together.
2. Choose the file or type the address.
3. Press the start button at the bottom of that page.

Or go the short way: drop the file on the :doc:`start` page.

It appears above everything else and stays there until you close it. Nothing
else you do puts it away by accident.

Settings every page shares
==========================

Choose a file, and it is on the screen. Dropping it on the page does the same, and so does picking it from
*Recent*. The start button shows the same file once more, and opens the chooser when there is no file yet.

Most pages share these settings, and they mean the same everywhere:

* *Opacity* - how much of the desktop shows through. Overlays start out quite see-through, so they lie over your
  work without hiding it.
* *Show on* - which screen. *This screen (where FrontEngine is)* is already chosen, so starting never stops to ask.
  With more than one screen you can also choose *Every screen, a copy on each* or *One picture across all screens*.
* *Fill the screen* - off keeps the overlay at its own size.
* *Behind other windows* - the overlay becomes a backdrop instead of lying in front.

Opacity, volume, speed, size and colour change what is already on the screen while you adjust them. They apply to the
overlay you started last on that page. Where it sits applies the next time you start.

Beside the start button, *Close* closes what this page has put on the screen, and shows how many there are.

Overlays do not get in the way
==============================

Clicks pass straight through an overlay to whatever is underneath, so the
window below keeps working normally. Two things need the mouse and so are
exceptions: the pet, and the drawing layer on the Presenting page while drawing
is switched on.

Managing several at once
========================

The **Control Center** page reaches every overlay, whichever page opened it. It
can hide them all for a moment, mute them, lock them, reset where they sit, or
drop the quality when the battery matters. Unlock them first if you want to
drag one somewhere else - it remembers where you dropped it.

Clearing the screen
===================

*Close all* in the Control Center closes everything at once, and a global
shortcut can be bound to it under Settings, Hotkeys. If anything ever stops
responding, pressing **F12** shuts FrontEngine down immediately.

The menu bar
============

* **Features** - every tool grouped by purpose, with a search. See :doc:`menus`.
* **Presets** - save how every page is set up under a name and bring it back
  later. See :doc:`menus`.
* **Settings** - the interface language and the theme come first (light, dark or following the system,
  optionally on a day/night schedule), then hotkeys, autostart, smart pause, app profiles, reminders,
  signage mode, phone remote, screen-sharing privacy, screen time and clipboard
  history. Also :doc:`menus`.

  There are seven languages: English, 繁體中文, 简体中文, Deutsch,
  Русский, Français, Italiano. The interface changes immediately; no restart,
  and whatever you have open stays open.

  On the very first launch, if Steam is installed and set to one of those
  seven, FrontEngine starts in that language instead of English. It only
  happens once: after you pick a language here, yours is the one that is
  used. Steam is read locally - no account, no network, nothing is sent.
* **Help** - *How to use...* opens a short guide inside the application, the
  same ground this page covers. It also opens this documentation in a browser and
  holds the issue tracker and a reminder of the F12 shortcut.

The right end of the menu bar shows how many overlays are on screen, with buttons to
hide, show or close them all.

The pages
=========

Putting something on screen

* :doc:`start` - drop a file, or pick what you want to do.
* :doc:`video`, :doc:`image`, :doc:`web`, :doc:`gif_and_webp`, :doc:`sound`,
  :doc:`text` - one kind of thing each.
* :doc:`scene` - several of them together, saved as a file.
* :doc:`particle` - a particle effect over the desktop.
* :doc:`pet` - a companion that walks, climbs and reacts to you.

Working more comfortably

* :doc:`screen_care` - screen filter, reading ruler, break reminders,
  colour-vision simulation.
* :doc:`focus` - dim the background or cover something distracting.
* :doc:`wallpaper` - an animated wallpaper below every window.

Showing your screen to other people

* :doc:`presentation` - annotation, cursor emphasis, keystroke display,
  magnifier, whiteboard.
* :doc:`tools` - measure, capture, read text, record, virtual camera, camera,
  window pinning.
* :doc:`widgets` - audio spectrum, system monitor, now playing, sticky notes.

And :doc:`control_center` to command all of them at once.

Target-monitor choices and the Recent placeholder update when you change the interface language. Monitor targets, recent file names and paths, and selected values stay unchanged. Recent lists retain this behavior after reloading.

Pet interaction feedback appears above Perform interaction so it remains near the keyboard focus. In narrow windows, section headings and their details buttons wrap; pet identity and interaction fields keep a readable minimum width and move below their labels when needed. Selected pets, field values and commands are preserved.

The window folds. The button at the top of the sidebar, or Ctrl+B, folds the sidebar to a rail of icons; a narrow window folds it by itself and opens it again when it widens. Every section folds from its heading, and pages with several sections have a Fold all / Open all button; both choices are remembered. On a short window the page header gives up its subtitle. The right end of the menu bar says how many overlays are on screen and hides, shows or closes them all; on macOS, which shows the menus itself, this sits under the page. The sidebar rows share the window's height, so every page is in sight without scrolling except in a very short window, and FrontEngine reopens on the page you left it on. The picture behind the window is your desktop wallpaper, read on this computer and blurred; *Settings → Theme → Background from the desktop wallpaper* turns that off.
