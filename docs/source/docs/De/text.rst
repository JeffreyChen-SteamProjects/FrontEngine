Text
----

.. image:: ../image/text/text.png

Legt Text über alles andere: eine Notiz an Sie selbst, eine Uhr, das Wetter, einen Countdown.

1. Wählen Sie unter *Anzeigen*, was gezeigt wird. Bei *Eigener Text* tippen Sie ihn ein und drücken ``Enter``.
2. Stellen Sie Größe, Schrift und Farbe ein. Mit Kontur bleibt der Text auf jedem Hintergrund lesbar.
3. Wählen Sie die Position oder schalten Sie *Über den Bildschirm laufen lassen* ein.
4. Klicken Sie auf *Schließen*, wenn Sie fertig sind.

Der Text auf dem Bildschirm ändert sich, während Sie tippen und einstellen.

Was er zeigen kann
==================

* *Eigener Text* - genau das, was Sie eintippen.
* *Uhr* und *Datum* - ein Format wie ``%H:%M`` oder ``%d.%m.%Y``, oder leer lassen.
* *Countdown* - Minuten, eine Uhrzeit wie ``18:30`` oder ein vollständiges Datum.
* *Stoppuhr* - zählt vom Start an aufwärts.
* *Systemwerte* - zum Beispiel ``CPU {cpu}%``. Die Seite nennt die Felder, die es gibt.
* *Wetter* - geben Sie die Stadt ein. Die Seite nennt die Felder, die es gibt.
* *Lokale TXT / JSON / CSV* - eine Datei auf diesem Computer, so oft neu gelesen, wie Sie einstellen.

Text aus einer Datei
====================

* Eine ``.txt``-Datei wird ganz gezeigt.
* Bei einer ``.json``-Datei nennen Sie das Feld mit seinem Pfad, etwa ``/build/tasks``.
* Bei einer ``.csv``-Datei nennen Sie die Spalte mit ihrer Überschrift.

Die Datei wird alle 1 bis 3600 Sekunden neu gelesen, ein anderes Programm kann den Text also aktuell halten. Sie darf bis
zu 1 MB groß sein. Fehlt die Datei oder das Feld, sagt die Seite, was los ist, und macht von selbst weiter, sobald es
behoben ist.
