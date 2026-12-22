Windows, macOS and Linux
------------------------

Everything that is not in this table works on all three. *Platform capabilities* in the *Help* menu checks your own computer, and says
why something does not work.

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Feature
     - Windows
     - macOS
     - Linux
   * - Moving with sound, audio spectrum, microphone
     - yes
     - with addition
     - PulseAudio
   * - Moving and arranging other windows
     - yes
     - with addition
     - X11
   * - Keeping another window in front, changing its opacity
     - yes
     - no
     - X11
   * - Live copy of another window
     - yes
     - with addition
     - no
   * - Pet sitting on other windows
     - yes
     - with addition
     - ``wmctrl``
   * - Media keys, MIDI, ``F12`` to quit
     - yes
     - with addition
     - no
   * - Song now playing
     - yes
     - no
     - no
   * - Hiding overlays while sharing the screen
     - yes
     - no
     - no
   * - Staying on one virtual desktop
     - yes
     - no
     - no

macOS
=====

FrontEngine needs macOS 13 or newer. The features marked *with addition* come with ``pip install "frontengine[macos]"``. macOS then asks for
permission to record the screen, use the microphone and control the computer. You find these later in System Settings, under Privacy &
Security; restart FrontEngine after you change them.

They have not been tried on a real Mac yet. If something does not work, please report it.

Linux
=====

* **Sound** needs ``parec``, from the package ``pulseaudio-utils``. It works with PipeWire too.
* **Other windows** can be moved in an X11 session. Wayland does not allow it.
* **Changing the opacity** of another window needs a desktop with transparency effects.
* **Reading text** needs Tesseract with your language.

Python
======

With ``pip`` you need Python 3.11 or newer, but not 3.14.0 to 3.14.4, where Qt can crash.
