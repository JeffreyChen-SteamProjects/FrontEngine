Windows, macOS et Linux
-----------------------

Ce qui n'est pas dans ce tableau marche sur les trois. *Capacités plateforme*, dans le menu *Aide*, examine votre propre ordinateur et dit
pourquoi quelque chose ne marche pas.

.. list-table::
   :header-rows: 1
   :widths: 46 18 18 18

   * - Fonction
     - Windows
     - macOS
     - Linux
   * - Bouger avec le son, spectre audio, microphone
     - oui
     - avec complément
     - PulseAudio
   * - Déplacer et ranger d'autres fenêtres
     - oui
     - avec complément
     - X11
   * - Garder une autre fenêtre devant, changer son opacité
     - oui
     - non
     - X11
   * - Copie en direct d'une autre fenêtre
     - oui
     - avec complément
     - non
   * - Animal assis sur d'autres fenêtres
     - oui
     - avec complément
     - ``wmctrl``
   * - Touches multimédias, MIDI, ``F12`` pour quitter
     - oui
     - avec complément
     - non
   * - Morceau en cours
     - oui
     - non
     - non
   * - Masquer les superpositions pendant un partage
     - oui
     - non
     - non
   * - Rester sur un seul bureau virtuel
     - oui
     - non
     - non

macOS
=====

Il faut macOS 13 ou plus récent. Ce qui est marqué *avec complément* vient avec ``pip install "frontengine[macos]"``. macOS demande alors la
permission d'enregistrer l'écran, d'utiliser le microphone et de contrôler l'ordinateur. Vous les retrouverez dans Réglages Système, sous
« Confidentialité et sécurité » ; redémarrez FrontEngine après un changement.

Cela n'a pas encore été essayé sur un vrai Mac. Si quelque chose ne marche pas, signalez-le.

Linux
=====

* **Le son** demande ``parec``, du paquet ``pulseaudio-utils``. PipeWire convient aussi.
* **Les autres fenêtres** peuvent être déplacées dans une session X11. Wayland ne le permet pas.
* **Changer l'opacité** d'une autre fenêtre demande un bureau avec effets de transparence.
* **Lire du texte** demande Tesseract avec votre langue.

Python
======

Avec ``pip``, il faut Python 3.11 ou plus récent, mais pas 3.14.0 à 3.14.4, où Qt peut planter.
