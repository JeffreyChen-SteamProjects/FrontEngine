Settings and shortcuts
----------------------

.. image:: ../image/settings/settings.png

The *Settings* page holds every setting, with a line about what each one does. The *Settings* menu has the same
ones. To find one quickly, press ``Ctrl+K`` in FrontEngine and type a word.

Look and language
=================

* **Language**: seven languages. The change is immediate and closes nothing.
* **Theme**: light, dark, or the same as your computer. *Scheduled day/night theme* switches between the two by
  itself.
* **Show my wallpaper on the stage** puts your wallpaper on the miniature of your screen. Switched off, it has a plain ground.

Startup
=======

* **Start with the system** opens FrontEngine when you sign in.
* **Restore last session** gives every page the settings you left it with. It does not start overlays; a startup preset does.
  See :doc:`presets`.

Hotkeys
=======

They work whatever window is in front. Each can have another combination, or none.

.. list-table::
   :widths: 35 65

   * - ``Ctrl+Shift+F12``
     - Close every overlay
   * - ``Ctrl+Shift+F11`` / ``F10``
     - Hide / show every overlay
   * - ``Ctrl+Shift+F9``
     - Mute everything
   * - ``Ctrl+Shift+Up`` / ``Down``
     - Make overlays more / less opaque
   * - ``Ctrl+Shift+L``
     - Overlays take the mouse, or let clicks through
   * - ``Ctrl+Shift+Right``
     - Next page of the web dashboard
   * - ``Ctrl+Shift+F8``
     - Show the list of shortcuts on the screen
   * - ``Ctrl+Shift+F7``
     - Freeze the screen, or release it
   * - ``Ctrl+Shift+F6`` / ``F5`` / ``F4``
     - Music: play or pause / next / previous
   * - ``Ctrl+Shift+F3``
     - Move the front window to the next monitor
   * - ``F12``
     - Quit FrontEngine at once

``F12`` cannot be changed. In the FrontEngine window, ``Ctrl+B`` folds the sidebar.

Your phone and MIDI
===================

1. Open *Remote control* and tick *Let my phone control FrontEngine*.
2. Open the link on a phone in the same network. The link changes each time FrontEngine starts.
3. The phone warns you that it does not know the certificate. Compare the SHA-256 number it shows with the one in the FrontEngine
   window. If they are the same, go on.

For a MIDI controller, choose an action, press *Learn* and move the knob or key.

When something looks wrong
==========================

* **An overlay is black or flickers**: try another choice under *Overlay rendering*. *Auto* suits most computers.
* **Something is missing**: *Platform capabilities* in the *Help* menu says what works on your computer.
* **Start again elsewhere**: *Export settings* writes all settings to a file, *Import settings* reads them.
