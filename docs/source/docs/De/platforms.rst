Windows, macOS und Linux
------------------------

Was nicht in dieser Tabelle steht, geht auf allen dreien. *Plattformfähigkeiten* im Menü *Hilfe* prüft Ihren eigenen Computer und sagt,
warum etwas nicht geht.

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Funktion
     - Windows
     - macOS
     - Linux
   * - Bewegung zum Ton, Audio-Spektrum, Mikrofon
     - ja
     - mit Zusatz
     - PulseAudio
   * - Andere Fenster verschieben und anordnen
     - ja
     - mit Zusatz
     - X11
   * - Anderes Fenster vorn halten, Deckkraft ändern
     - ja
     - nein
     - X11
   * - Live-Kopie eines anderen Fensters
     - ja
     - mit Zusatz
     - nein
   * - Haustier sitzt auf anderen Fenstern
     - ja
     - mit Zusatz
     - ``wmctrl``
   * - Medientasten, MIDI, Beenden mit ``F12``
     - ja
     - mit Zusatz
     - nein
   * - Laufender Musiktitel
     - ja
     - nein
     - nein
   * - Overlays beim Teilen verbergen
     - ja
     - nein
     - nein
   * - Auf einem virtuellen Desktop bleiben
     - ja
     - nein
     - nein

macOS
=====

FrontEngine braucht macOS 13 oder neuer. Was mit *mit Zusatz* markiert ist, bringt ``pip install "frontengine[macos]"``. macOS fragt dann, ob es
den Bildschirm aufnehmen, das Mikrofon benutzen und den Computer steuern darf. Später finden Sie das in den Systemeinstellungen unter
„Datenschutz & Sicherheit“; starten Sie FrontEngine nach einer Änderung neu.

Auf einem echten Mac wurde das noch nicht erprobt. Wenn etwas nicht geht, melden Sie es bitte.

Linux
=====

* **Ton** braucht ``parec`` aus dem Paket ``pulseaudio-utils``. Mit PipeWire geht es auch.
* **Andere Fenster** lassen sich in einer X11-Sitzung verschieben. Wayland erlaubt es nicht.
* **Die Deckkraft** eines anderen Fensters zu ändern braucht einen Desktop mit Transparenzeffekten.
* **Text lesen** braucht Tesseract mit Ihrer Sprache.

Python
======

Mit ``pip`` brauchen Sie Python 3.11 oder neuer, aber nicht 3.14.0 bis 3.14.4; dort kann Qt abstürzen.
