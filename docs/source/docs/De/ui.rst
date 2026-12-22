Bedienung
---------

.. image:: ../image/main/FrontEngine.png

.. note::

    Python 3.11+ wird unterstützt, außer 3.14.0 bis 3.14.4. Verwenden Sie für Python 3.14 die Version 3.14.5 oder neuer.

    Ein nativer Qt-Absturz wurde unter Windows mit Python 3.14.4 reproduziert; frühere 3.14-Patchversionen sind vorsorglich ausgeschlossen. Erstellen Sie bestehende virtuelle Umgebungen mit einem kompatiblen Interpreter neu und verwenden Sie ihn auch für den Start aus dem Quellcode. EXE-Dateien mit einer ausgeschlossenen Python-Version müssen mit einem kompatiblen Interpreter neu gebaut werden. Ein Update des FrontEngine-Pakets aktualisiert Python nicht.

FrontEngine legt Dinge über Ihren Bildschirm - ein Video, ein Bild, eine
Webseite, etwas Text, ein Haustier - und lässt sie dort, während Sie
weiterarbeiten. Jedes davon heißt Overlay. Sie können beliebig viele
gleichzeitig laufen lassen, von verschiedenen Seiten und auf
verschiedenen Bildschirmen.

Ihr erstes Overlay
==================

1. Wählen Sie in der Liste links die Seite für das Gewünschte: Video, Bild,
   Webseite, Text
   und so fort.
2. Wählen Sie die Datei oder tippen Sie die Adresse.
3. Drücken Sie auf dieser Seite die Start-Schaltfläche.

Kürzer geht es, wenn Sie die Datei auf die Seite :doc:`start` ziehen.

Es erscheint über allem anderen und bleibt dort, bis Sie es schließen. Nichts,
was Sie sonst tun, räumt es versehentlich weg.

Einstellungen, die jede Seite teilt
===================================

Wählen Sie eine Datei, und sie ist auf dem Bildschirm. Auf die Seite ziehen wirkt genauso, ebenso die Auswahl unter
*Zuletzt verwendet*. Die Starttaste zeigt dieselbe Datei noch einmal; ist noch keine gewählt, öffnet sie die Auswahl.

Die meisten Seiten haben diese Einstellungen gemeinsam, und sie bedeuten überall dasselbe:

* *Deckkraft* - wie viel vom Desktop durchscheint. Overlays sind anfangs recht durchsichtig und liegen über Ihrer Arbeit,
  ohne sie zu verdecken.
* *Anzeigen auf* - welcher Bildschirm. *Dieser Bildschirm (wo FrontEngine ist)* ist schon gewählt, beim Start wird also nie gefragt.
  Bei mehreren Bildschirmen gibt es auch *Jeder Bildschirm, je eine Kopie* und *Ein Bild über alle Bildschirme*.
* *Bildschirm ausfüllen* - ausgeschaltet behält das Overlay seine eigene Größe.
* *Hinter anderen Fenstern* - das Overlay wird zum Hintergrund, statt davor zu liegen.

Deckkraft, Lautstärke, Tempo, Größe und Farbe ändern beim Einstellen sofort, was schon zu sehen ist, und zwar das Overlay,
das Sie auf dieser Seite zuletzt gestartet haben. Der Platz gilt ab dem nächsten Start.

Neben der Starttaste schließt *Schließen*, was diese Seite auf den Bildschirm gebracht hat, und nennt die Anzahl.

Overlays stehen nicht im Weg
============================

Klicks gehen glatt durch ein Overlay auf das, was darunter liegt; das Fenster
darunter funktioniert also weiter wie gewohnt. Zwei Dinge brauchen die Maus und
sind deshalb Ausnahmen: das Haustier und die Zeichenebene auf der Seite
Präsentieren, solange das Zeichnen eingeschaltet ist.

Mehrere auf einmal verwalten
============================

Die Seite **Kontrollzentrum** erreicht jedes Overlay, gleich von
welcher Seite geöffnet. Sie kann alle kurz ausblenden, stummschalten, sperren,
ihre Plätze zurücksetzen oder die Qualität senken, wenn der Akku zählt. Zum
Verschieben zuerst entsperren - wo Sie es ablegen, merkt es sich.

Den Bildschirm frei räumen
==========================

*Alles schließen* im Kontrollzentrum schließt alles auf einmal, und unter
Einstellungen, Tastenkürzel lässt sich dafür ein globales Kürzel hinterlegen.
Falls einmal etwas nicht mehr reagiert, beendet **F12** FrontEngine sofort.

Die Menüleiste
==============

* **Funktionen** - alle Werkzeuge nach Zweck geordnet, mit Suche. Siehe :doc:`menus`.
* **Voreinstellungen** - unter einem Namen sichern, wie alle Seiten eingestellt
  sind, und später zurückholen. Siehe :doc:`menus`.
* **Einstellungen** - zuerst Sprache und Design (hell, dunkel oder wie das System, wahlweise nach
  Tag/Nacht-Zeitplan), dann Tastenkürzel, Autostart, intelligente Pause, App-Profile, Erinnerungen,
  Anzeigetafel-Modus, Handy-Fernbedienung, Datenschutz beim Teilen, Bildschirmzeit und
  Zwischenablage. Auch :doc:`menus`.

  Sieben Sprachen: English, 繁體中文, 简体中文, Deutsch, Русский,
  Français, Italiano. Die Oberfläche wechselt sofort; kein Neustart, und alles
  Geöffnete bleibt geöffnet.

  Beim allerersten Start übernimmt FrontEngine die Sprache von Steam, sofern
  Steam installiert und auf eine dieser sieben eingestellt ist. Das geschieht
  nur einmal: sobald Sie hier eine Sprache wählen, gilt Ihre. Steam wird lokal
  gelesen - kein Konto, kein Netz, nichts wird gesendet.
* **Hilfe** - „Bedienung …“ öffnet eine kurze Anleitung in der Anwendung, dasselbe Gebiet wie
  diese Seite. Von hier öffnet sich auch diese Dokumentation im Browser; dazu der Fehler-Tracker
  und der Hinweis auf F12.

Das rechte Ende der Menüleiste zeigt, wie viele Overlays auf dem Bildschirm sind, mit
Schaltflächen zum Ausblenden, Anzeigen oder Schließen aller.

Die Seiten
==========

Etwas auf den Bildschirm bringen

* :doc:`start` - eine Datei ablegen oder wählen, was Sie tun möchten.
* :doc:`video`, :doc:`image`, :doc:`web`, :doc:`gif_and_webp`, :doc:`sound`,
  :doc:`text` - je eine Art pro Seite.
* :doc:`scene` - mehrere zusammen, als Datei gesichert.
* :doc:`particle` - ein Partikeleffekt über dem Desktop.
* :doc:`pet` - ein Begleiter, der läuft, klettert und reagiert.

Bequemer arbeiten

* :doc:`screen_care` - Bildschirmfilter, Leselineal, Pausen,
  Farbsehen-Simulation.
* :doc:`focus` - den Hintergrund abdunkeln oder Störendes abdecken.
* :doc:`wallpaper` - ein bewegter Hintergrund unter allen Fenstern.

Wenn andere zusehen

* :doc:`presentation` - Annotation, Cursor-Hervorhebung, Tastenanzeige, Lupe,
  Whiteboard.
* :doc:`tools` - Messen, Aufnehmen, Text lesen, Aufzeichnen, virtuelle Kamera,
  Kamera, Fenster anheften.
* :doc:`widgets` - Audio-Spektrum, Systemmonitor, aktuelle Wiedergabe, Notizen.

Und :doc:`control_center`, um alles davon auf einmal zu befehligen.

Beim Wechsel der Oberflächensprache werden die Zielmonitor-Optionen und der Platzhalter für zuletzt verwendete Dateien aktualisiert. Zielmonitore, Dateinamen, Pfade und Auswahlwerte bleiben unverändert. Dies gilt auch nach dem Neuladen der Dateiliste.

Rückmeldungen zu Tierinteraktionen stehen über „Interaktion ausführen“ und damit nahe am Tastaturfokus. In schmalen Fenstern werden Abschnittstitel und Detailschaltflächen umgebrochen. Identitäts- und Interaktionsfelder behalten eine lesbare Mindestbreite und stehen bei Bedarf unter ihren Beschriftungen. Auswahl, Werte und Befehle bleiben erhalten.

Das Fenster lässt sich einklappen. Die Schaltfläche oben in der Seitenleiste oder Strg+B klappt die Seitenleiste zu einer Symbolleiste ein; ein schmales Fenster klappt sie von selbst ein und beim Verbreitern wieder aus. Jeder Abschnitt klappt über seine Überschrift ein, und Seiten mit mehreren Abschnitten haben „Alle einklappen“ / „Alle ausklappen“; beides wird gemerkt. In einem niedrigen Fenster verzichtet der Seitenkopf auf den Untertitel. Das rechte Ende der Menüleiste nennt die Zahl der Overlays auf dem Bildschirm und blendet alle aus, wieder ein oder schließt sie; unter macOS, das die Menüs selbst anzeigt, steht das unter der Seite. Die Zeilen der Seitenleiste teilen sich die Fensterhöhe, sodass außer in einem sehr niedrigen Fenster alle Seiten ohne Scrollen zu sehen sind, und FrontEngine öffnet sich auf der Seite, auf der Sie es verlassen haben. Das Bild hinter dem Fenster ist das Desktopbild, auf diesem Computer gelesen und unscharf gezeichnet; *Einstellungen → Design → Hintergrund vom Desktopbild* schaltet das ab.
