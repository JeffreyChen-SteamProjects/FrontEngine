Windows, macOS e Linux
----------------------

Ciò che non è in questa tabella funziona su tutti e tre. *Capacità piattaforma*, nel menu *Aiuto*, controlla il vostro computer e dice
perché qualcosa non funziona.

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Funzione
     - Windows
     - macOS
     - Linux
   * - Muoversi con l'audio, spettro, microfono
     - sì
     - con aggiunta
     - PulseAudio
   * - Spostare e disporre altre finestre
     - sì
     - con aggiunta
     - X11
   * - Tenere davanti un'altra finestra, cambiarne l'opacità
     - sì
     - no
     - X11
   * - Copia dal vivo di un'altra finestra
     - sì
     - con aggiunta
     - no
   * - Animale seduto su altre finestre
     - sì
     - con aggiunta
     - ``wmctrl``
   * - Tasti multimediali, MIDI, ``F12`` per uscire
     - sì
     - con aggiunta
     - no
   * - Brano in riproduzione
     - sì
     - no
     - no
   * - Nascondere le sovrapposizioni durante la condivisione
     - sì
     - no
     - no
   * - Restare su un solo desktop virtuale
     - sì
     - no
     - no

macOS
=====

Serve macOS 13 o successivo. Ciò che è segnato *con aggiunta* arriva con ``pip install "frontengine[macos]"``. macOS chiede allora il permesso di
registrare lo schermo, usare il microfono e controllare il computer. Li ritrovate in Impostazioni di Sistema, sotto «Privacy e sicurezza»;
riavviate FrontEngine dopo una modifica.

Non è ancora stato provato su un vero Mac. Se qualcosa non funziona, segnalatelo.

Linux
=====

* **L'audio** richiede ``parec``, del pacchetto ``pulseaudio-utils``. Va bene anche PipeWire.
* **Le altre finestre** si possono spostare in una sessione X11. Wayland non lo permette.
* **Cambiare l'opacità** di un'altra finestra richiede un desktop con effetti di trasparenza.
* **Leggere il testo** richiede Tesseract con la vostra lingua.

Python
======

Con ``pip`` serve Python 3.11 o successivo, ma non da 3.14.0 a 3.14.4, dove Qt può bloccarsi.
