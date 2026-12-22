# FrontEngine

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README_zh-TW.md">繁體中文</a> ·
  <a href="README_zh-CN.md">简体中文</a> ·
  <a href="README_ja.md">日本語</a> ·
  <a href="README_ko.md">한국어</a> ·
  <a href="README_es.md">Español</a> ·
  <a href="README_fr.md">Français</a> ·
  <strong>Deutsch</strong> ·
  <a href="README_pt-BR.md">Português (BR)</a> ·
  <a href="README_ru.md">Русский</a>
</p>

[![CI](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/frontengine)](https://pypi.org/project/frontengine/)
[![Python](https://img.shields.io/pypi/pyversions/frontengine)](https://pypi.org/project/frontengine/)

**Legen Sie alles über Ihren Bildschirm — oder darunter.**

FrontEngine ist eine Desktop-Overlay-App. Video, Bilder, GIFs, Webseiten, Text,
Partikel, Ton und ein animiertes Haustier können über jedes andere Fenster
gelegt werden (klickdurchlässig, sodass das Darunterliegende weiterhin
funktioniert) oder als lebendiger Hintergrund dahinter. Darum herum gibt es eine
Reihe von Werkzeugen für den Bildschirm selbst: augenschonende Filter,
Präsentationsannotationen, Messen und Erfassen, Fokusmasken und Desktop-Widgets.

[Unterstützen Sie dieses Projekt auf Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [Dokumentation](https://frontengine.readthedocs.io/en/latest/)
 · [Demo ansehen](https://youtu.be/fewogcb3b8Y)

![FrontEngine UI](../image/FrontEngine.png)

---

## Installation

Python 3.11+ wird unterstützt, außer 3.14.0 bis 3.14.4. Verwenden Sie für Python 3.14 die Version 3.14.5 oder neuer. Windows 10/11 ist die primäre Zielplattform; macOS und Linux
führen die App aus, mit den unter [Plattformunterstützung](#plattformunterstützung)
aufgeführten Plattformunterschieden.

Ein nativer Qt-Absturz wurde unter Windows mit Python 3.14.4 reproduziert; frühere 3.14-Patchversionen sind vorsorglich ausgeschlossen. Erstellen Sie bestehende virtuelle Umgebungen mit einem kompatiblen Interpreter neu und verwenden Sie ihn auch für den Start aus dem Quellcode. EXE-Dateien mit einer ausgeschlossenen Python-Version müssen mit einem kompatiblen Interpreter neu gebaut werden. Ein Update des FrontEngine-Pakets aktualisiert Python nicht.

```bash
pip install frontengine

frontengine                    # or: python -m frontengine
frontengine --preset "Work"    # apply a saved preset on launch
```

Vorgefertigte Windows-Binärdateien finden Sie auf der
[Releases-Seite](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases),
und der Steam-Build liefert dieselbe Anwendung mit Workshop-Unterstützung aus.

> **Herauskommen.** Overlays können den gesamten Bildschirm bedecken,
> einschließlich FrontEngines eigenem Fenster, daher gibt es zwei Notausgänge,
> die keine Maus benötigen: `Ctrl+Shift+F12` schließt alle Overlays, und
> **F12 beendet die Anwendung sofort** von überall (Windows; macOS benötigt Bedienungshilfen-Berechtigung — siehe
> *Hilfe → Wie man das Schließen erzwingt*).

---

## Was es auf den Bildschirm bringt

Die Seitenleiste gruppiert die Seiten danach, wofür sie da sind. Dieser
Abschnitt folgt ihr.

Jede Seite hat in der Seitenleiste ein Symbol, und das Suchfeld oben (Strg+K) öffnet die Befehle. Die Menüleiste hat vier Menüs: Funktionen, Voreinstellungen, Einstellungen (die Sprache steht ganz oben) und Hilfe (mit der Online-Dokumentation). Auf einem breiten Fenster bleiben die Karten der Einstellungsseiten in einer zentrierten Spalte; das Haustier-Zuhause und der Szeneneditor nutzen die volle Breite.

**Start**, die oberste Seite der Seitenleiste, ist der schnellste Einstieg: Ziehen Sie ein Bild, Video, GIF, einen Ton oder eine `.puppet`-Datei irgendwo darauf oder drücken Sie *Datei auswählen …*, und es erscheint mit den Einstellungen der zugehörigen Seite auf dem Bildschirm. Acht Schaltflächen führen zur Seite für Text auf dem Bildschirm, eine Webseite, eine Szene, den Hintergrund, Notizen und Anzeigen, geschonte Augen, Konzentration und Präsentieren. Darunter stehen, was gerade auf dem Bildschirm ist, die zuletzt gezeigten Dateien (ein Klick zeigt eine Datei erneut), Ihre Voreinstellungen und was im Haustier-Zuhause wartet.

**Einstellungen** ist auch eine Seite, direkt unter dem Kontrollzentrum: alle Optionen der Anwendung auf einer Seite, gegliedert in Darstellung, Start, Automatik, Tastenkürzel und Fernsteuerung, Privatsphäre und Daten sowie Erweitert, jede mit einer Zeile dazu, was sie tut und ob sie an ist. Das Menü Einstellungen enthält dieselben Einträge in Untermenüs, und die Befehle finden jeden beim Namen; ein Pfad wie *Einstellungen → Regeln* in diesem Dokument meint also diesen Eintrag an beiden Stellen.

### Zuhause

**Haustier-Zuhause** — die Seite, mit der das Fenster beim ersten Mal öffnet. Deine gespeicherten Haustiere ziehen in ein kleines Zuhause, leben dort selbstständig und arbeiten für Münzen.

- *Zuhause anlegen* gibt ein Bett, einen Esstisch, einen Schreibtisch und 10 Münzen. Bevor du das drückst, wird nichts angelegt oder gestartet, und alle anderen Werkzeuge funktionieren auch ohne Zuhause. Bevor das Zuhause entsteht, stehen alle gespeicherten Haustiere unter *Haustiere, die mit einziehen*, alle angekreuzt; wer bleiben soll, wird abgewählt. Die angekreuzten ziehen als sie selbst ein - gleiche Identität, Name, Nähe, Laune, Sättigung, Energie, Aussehen und Garderobe -, nichts wird kopiert oder zurückgesetzt, und ein ausgelassenes Haustier kann später über den Reiter Bewohner einziehen, ohne dass die Startausstattung noch einmal ausgegeben wird. Das Jahr des Zuhauses hat vier Jahreszeiten zu je sieben Spieltagen - Frühling, Sommer, Herbst, Winter -, angezeigt in der Statuszeile und als Blüten, fallendes Laub oder Schnee am Himmel der Übersicht (bei *Bewegung reduzieren* stillstehend); im Winter fällt Regen als Schnee. Jede Jahreszeit bietet ein eigenes Ziel (Blumen ziehen, spielen, Kräuter ernten, entspannen), das einmal bezahlt wird; eine verpasste Jahreszeit kommt im nächsten Jahr wieder. Ohne gespeicherte Haustiere bringt *Zuhause anlegen* auch ein erstes Haustier mit und wählt es aus.
- *Einziehen* lässt ein gespeichertes Haustier einziehen, *Neues Haustier* legt eines an. Ein Haustier lebt entweder im Zuhause oder auf dem Desktop, nie an beiden Orten; Energie, Sättigung, Laune und Zuneigung kommen mit und gehen beim Ausziehen zurück in sein Profil.
- *Einrichten* stellt Möbel aus dem Lager auf den Boden. Eine rote Vorschau sagt, warum ein Platz nicht geht (außerhalb des Zuhauses, dort steht schon etwas, versperrt den Eingang); Esc beendet das Einrichten. *Wegräumen* bringt ein Stück ins Lager zurück, Arbeit daran pausiert und behält ihren Fortschritt. Beim Einrichten lässt sich ein Stück ziehen oder auswählen und mit ← / → zellenweise verschieben; *Rückgängig* und *Wiederholen* (Strg+Z / Strg+Y) gelten für jede Änderung. *Einrichtung kopieren* legt einen Einrichtungscode in die Zwischenablage (nur Möbel und Positionen - keine Haustiere, Münzen oder Persönliches), *Einrichtung einfügen* liest ihn wieder ein; vier fertige Einrichtungen (*Starter-Zuhause*, *Gemütliche Ecke*, *Werkstatt*, *Gartenatelier*) zeigen vor *Einrichtung anwenden*, was noch fehlt und was es kostet, und die vorige Einrichtung ist nur ein *Rückgängig* entfernt. *Bereiche auf den Boden malen* bezeichnet Bodenabschnitte als *Wohnen*, *Arbeit*, *Freizeit* oder *Essen* (oder entfernt eine Bezeichnung); Haustiere bevorzugen Möbel in einem passenden Bereich, verboten wird ihnen nichts. Mit einem zweiten Monitor legt *Bereich auf diesem Bildschirm anlegen* dort einen Bereich mit eigener Desktop-Leiste an, *Diesen Bereich dorthin verschieben* verschiebt einen; ein Haustier wechselt den Bereich nur über *In diesen Bereich ziehen*. Wird ein Monitor abgesteckt, warten die Haustiere seines Bereichs und die Möbel bleiben stehen - nichts wird kopiert - und es geht weiter, sobald der Bildschirm zurück ist. *Kratzbaum* und *Kletterwand* sind erhöht: Ein verspieltes Haustier springt selbst hinauf, alle anderen brauchen eine *Haustiertreppe* daneben, und fehlt beides, zeigt die rote Vorschau *Niemand käme hinauf* - Arbeitsplätze bleiben immer am Boden. *Eingang führt nach* verbindet die Eingänge zweier Bereiche zu einem Übergang: Haustiere schauen in ihrer Freizeit manchmal hinüber und gehen zur Schlafenszeit zurück ins eigene Bett, nie auf einen nicht verbundenen Bildschirm. *Bauplan teilen…* speichert Räume und Möbel des ganzen Zuhauses als JSON-Datei - ohne Haustiere, Namen, Münzen, Ziele, Bildschirmnamen oder Persönliches -, und *Bauplan besuchen…* öffnet so eine Datei schreibgeschützt: Man sieht sich die Räume an, nichts läuft, wird gekauft oder gespeichert, und nichts geht online. Eine Datei, die kein Bauplan ist, wird abgelehnt; Möbel, die dieses FrontEngine nicht kennt, werden aufgelistet statt gezeigt.
- *Arbeit* braucht keine Einstellungen: In ihrer Arbeitszeit nehmen sich Haustiere vor, was ihre Arbeitsplätze erlauben, zuerst ihren eigenen Beruf, und nutzen nur Material, das schon im Rucksack liegt; der Reiter zeigt, was jedes gerade tut, mit einem Bild dessen, was entsteht, und jede Arbeit lässt sich abbrechen. Jede fertige Einheit zahlt genau einmal, eine abgebrochene nichts. Die Startmöbel stellen sich von selbst auf, *Aufstellen* setzt ein Möbelstück aus dem Lager auf den ersten freien Platz (oder *Einrichten* und auf den Boden klicken), im *Laden* gekaufte Möbel kommen direkt ins Zuhause, und fertige Belohnungen der *Erste Schritte* sowie Aufträge, für die die Waren da sind, erledigen sich von selbst. Laden, Rucksack und Lager zeigen jedes Stück als Bild. Namen und Preise stehen in getrennten Zeilen, die Kachelgröße passt sich der Schrift an und lange Namen bleiben vollständig in Tooltips lesbar. Der Reiter *Einstellungen* behält nur das Zuhause auf dem Desktop und weniger Bewegung. Arbeitsplätze lassen sich über ihr Rechtsklickmenü oder den Möbel-Reiter zweimal *verbessern* (Preis nach Möbelstück und Stufe, beim freien Einrichten kostenlos); alle Plätze derselben Art teilen die Stufe, Wegräumen oder Umstellen verliert sie also nie, und jede Stufe arbeitet ein Viertel schneller. Ein Haustier mit freier Zeit hilft manchmal einem arbeitenden - bis zu zwei Helfer, jeder ein Viertel schneller - und lernt dabei etwas von dem Beruf. Automatische Aufträge stellen keine Waren mehr her, sobald das Lager zwanzig davon hat. Möbel zeigen, was an ihnen passiert: einen Punkt, solange sie benutzt werden, das Werkzeug des Berufs (✎ ❀ ⚒), solange dort gearbeitet wird, und ein paar Sekunden ein ✓, wenn ein Auftrag fertig ist. Mit *Haustiere arbeiten in meinen Fokuszeiten mit* stellt der Start des Fokus-Timers der Haustierseite für jedes freie Haustier eine Arbeitsbitte an - nichts Laufendes wird abgebrochen, die Arbeit bringt die üblichen Belohnungen, nichts liest mit, was du tippst, und eine Pause stört niemanden -, und eine Pause oder das Stoppen nimmt nur die Bitten zurück, die das Zuhause selbst gestellt hat. Jeder Beruf hat einen fortgeschrittenen Auftrag für ein Haustier mit Fertigkeitsstufe 4 in einem Zuhause der Stufe 4: *Einen Roman schreiben* (120 Münzen), *Einen Strauß binden* (drei Blumen zu einem Strauß im Wert von 30) und *Eine Spieluhr bauen* (drei Holz und ein Spielzeug zu einer Spieluhr im Wert von 80).
- Der *Laden* verkauft weitere Möbel; beim Verkaufen gibt es höchstens den halben Preis zurück, und Grundbett, Esstisch und Schreibtisch werden nie gehandelt. Das Zuhause hat 45 Möbelstücke, jedes mit eigenem Nutzen oder Aussehen (Betten vom Haustierkissen bis zum Etagenbett, Tische, mehrere Arbeitsplätze je Beruf, Sofa, Sitzsack, Bällebad, Klavier, Teppich, Aquarium und mehr); manche öffnen sich erst mit einer höheren Zuhause-Stufe, die der Laden anzeigt, ebenso Kurzgeschichten, Blumen und Hocker. Der Reiter *Sammlung* enthält den Möbelkatalog (jedes Stück und wie man es bekommt), was die Haustiere gemacht haben, und das Fotoalbum. Das Ziel *Einen Tagesablauf wählen* wurde zu *Eine Dekoration aufstellen*, weil Tagesabläufe automatisch sind; alte Spielstände behalten ihren Stand. Möbelpakete ergänzen Laden und Sammlung: Jedes ist ein Ordner in `pet-home-packs` (*Paketordner öffnen* im Reiter Einstellungen) mit einer `pack.json` - Format `frontengine.home-pack` Version 1, eine feste ID gleich dem Ordnernamen, Name, Quelle und Lizenz sowie bis zu 64 Stücke mit ID, Name, Kategorie, Breite, fest oder nicht, Interaktionspunkten, Zweck, gewünschten Posen, Preis und Komfort - und einem Bild `furniture/warm_home/<art>.png` je Stück (andere Themen optional) sowie `thumbnail.png`. Ein Paket wird ganz abgelehnt, mit dem Grund im Reiter Einstellungen, bei unbekannten Feldern, einem Pfad oder Link nach außen, einem Bild, das kein PNG oder größer als 2 MB ist, einer doppelten ID oder einer Datei, die ausgeführt werden könnte; nichts aus einem Paket wird je ausgeführt. Stücke heißen `<pack>__<id>`, und die Stücke eines entfernten Pakets warten im Spielstand, bis es zurück ist. Die zweite Kollektion bringt Stehlampe, Hängepflanzen, Kleiderschrank, Futon, Kotatsu, Fernseher, Kamin, Schaukelpferd, Teleskop und Dusche. Haustiere benutzen jetzt auch die Staffelei (malen), das Aquarium und die Standuhr (zuschauen) und den Kleiderschrank (sich herausputzen); nur Lampen, Pflanzen, der Teppich und die Haustiertreppe sind reine Dekoration. Die eingebauten Figuren haben eigene Animationen fürs Lesen am Bücherregal, Klavierspielen, Malen, Zuschauen bei Aquarium, Uhr, Fernseher, Kamin und Teleskop, Baden in Wanne oder Dusche und das Bewundern vor dem Kleiderschrank, ob angezogen oder nicht; eine Figur von Drittanbietern ohne eigene Animation dafür nutzt die passendste Pose, die sie hat.
- Ein Paket kann auch Themen mitbringen - einen Namen, das eingebaute Thema, dessen Möbelbilder es verwendet, und Farben für Boden, Tag- und Nachthimmel -, die in der Themenliste des Tabs Möbel erscheinen; ein Paket nur mit Themen ist in Ordnung. Ein Zuhause, dessen Thema aus einem entfernten Paket stammt, behält es und sieht wie das warme Zuhause aus, bis das Paket zurückkommt. Möbelpakete, Themen und Baupläne gibt es auch im Steam Workshop als eigene Arten: abonnierte Pakete und Themen sind beim nächsten Start von FrontEngine im Zuhause, und ein abonnierter Bauplan öffnet sich als schreibgeschützter Besuch. Ein Bauplan nennt die Inhaltspakete, die er braucht, und sowohl die Workshop-Liste als auch der Besuch sagen, welche davon fehlen.
- Die Seite ist wie ein Spielbildschirm aufgebaut: oben das Zuhause, in einer Zeile Tag, Uhrzeit, Wetter, Münzen und *Starten* / *Pausieren*, darunter *Bewohner*, *Arbeit*, *Möbel*, *Laden*, *Rucksack*, *Ziele*, *Eingang*, *Sammlung* und *Einstellungen* als Reiter, sodass das Zuhause beim Benutzen sichtbar bleibt. Solange es kein Zuhause gibt, zeigt der obere Bereich Bett, Tisch und Schreibtisch, mit denen ein neues Zuhause beginnt, neben *Zuhause anlegen*. Unter der Übersicht liegen *Zurück zum Desktop*, *Rucksack*, *Ziele* und der Zoom (− / + oder Strg+Mausrad) sowie die Liste *Wartet auf dich* mit dem, was das Zuhause nicht selbst erledigt (ein Haustier zum Einziehen, neue Einträge, Möbel im Lager, Arbeiten, die auf Material warten, eine bereite Feier, ein Wunsch); ein Klick öffnet den passenden Reiter. Beim Einrichten zeigt die Desktop-Leiste *Einrichten beenden*, weil sie keine Tastatur annimmt. Ein Spielstand einer neueren FrontEngine bietet *Neueste FrontEngine holen* an. *Freies Einrichten* wechselt in ein eigenes Zuhause (``pet-home-sandbox.json``) mit allen Möbeln, ohne Kosten und ohne Münzen; nichts davon erreicht das bewirtschaftete Zuhause, seine Münzen und Ziele oder die Werte der Haustiere. Beim Hin- und Herwechseln wird zuerst gespeichert und begonnene Tätigkeiten werden ohne Belohnung beendet.
- Zeit vergeht nur, solange das Zuhause läuft (*Starten* / *Pausieren*); Zeit, in der FrontEngine geschlossen war oder der Rechner schlief, wird nie nachsimuliert. Gespeichert wird in `pet-home.json` neben deinen Einstellungen, die vorherige gute Kopie bleibt als `pet-home.json.bak`. Ein unlesbarer Spielstand oder einer aus einer neueren Version wird nie überschrieben: Die Seite bietet die Sicherung an oder behält die alte Datei und beginnt ein neues Zuhause. Wenn ein fehlgeschlagener Speichervorgang beim erneuten Versuch gelingt, verschwindet seine aktuelle Fehlermeldung; der Eingang behält den Fehlerverlauf. Können beim Beenden Einstellungen, Haustier- oder Zuhause-Zustand, Notizen, die letzte Sitzung oder Nutzungsdaten nicht gespeichert werden, bleibt FrontEngine geöffnet, damit du das Problem beheben und es erneut versuchen kannst. Frühere erfolgreiche Schreibvorgänge und abgebrochene Aktivitäten werden nicht rückgängig gemacht.

Die barrierefreie Beschriftung der Aufgabenliste folgt der Sprache der Benutzeroberfläche.

Die Aufgabenliste zeigt einen hervorgehobenen Rahmen, sobald sie den Tastaturfokus erhält, auch wenn noch keine Aufgabe ausgewählt ist.

Pro Prozess gibt es ein FrontEngine-Steuerfenster. Sein Einstellungsordner bleibt reserviert, bis die zugehörigen Hintergrundaufgaben und Fenster geschlossen sind; ein anderer Prozess kann denselben Ordner nicht öffnen. JEditor und PyBreeze verwenden das eingebettete Fenster erneut und bleiben bei fehlgeschlagenem Speichern oder laufendem Beenden geöffnet.

In schmalen Fenstern steht der Heimstatus über den Aktionsschaltflächen, die bei Bedarf umbrechen. Nachdem ein GIF-Overlay vollständig geschlossen wurde, kann seine Quelldatei verschoben oder gelöscht werden.

Tiererzeugung, Vorschauen, Standardgarderoben der Desktop-Tiere und Heimbewohner und Heimgrafiken verwenden das Datenverzeichnis der Einstellungsseite, auch wenn der Host sein Arbeitsverzeichnis ändert. Eine ausdrücklich angegebene Tierbibliothek bleibt erhalten. Fotos des Heims, das Album und der lokale Inhaltspaketordner verwenden dasselbe Datenverzeichnis. Neue Fotos erscheinen sofort nach erfolgreichem Speichern im Album, auch wenn das Heim pausiert ist.

Während der Vorbereitung und Durchführung des Schließens werden Aktionen der Heimpanele abgewiesen; Dateidialog-Ergebnisse für Baupläne werden vor der Nutzung erneut geprüft. Nach Abbruch des Schließens sind neue Aktionen möglich, abgewiesene werden nicht wiederholt.

Nach dem Erstellen eines Heims werden Schnellaktionen sowie lange Schaltflächen- und Kontrollkästchentexte in schmalen Fenstern umgebrochen. Die Bedienelemente passen sich dem Panel an; die Heimansicht behält ihre eigene horizontale Bildlaufleiste. Namen und Hinweise zur ausgewählten Einrichtung werden in schmalen Panels umgebrochen, damit der Möbel-Tab die anderen Heim-Tabs nicht verbreitert. Auch der Heimtitel und die Möbelzahlen in Rucksack und Sammlung werden in schmalen Panels umgebrochen.

Heim-Aktionsmeldungen wechseln mit der Sprache und behalten Anzahlen, Dateipfade und ursprüngliche Fehlerdetails. Erfolgreiches Speichern löscht die zugehörige Fehlermeldung, aber keine neueren Rückmeldungen.

Die täglichen Aufträge werden beim Wechsel des Spieltags auf dem Bildschirm aktualisiert, auch wenn kein anderes Lebens- oder Belohnungsereignis eintritt. Doppelklicke einen Auftrag im Reiter *Ziele* oder wähle ihn unter *Aufträge* in der Werkzeugleiste des Desktop-Streifens, um ein Haustier herstellen zu lassen, was noch fehlt: Es geht das Haustier, das dort wohnt, wo ein passender Arbeitsplatz steht, und geübt genug ist (zuerst eines mit der Persönlichkeit für den Beruf, dann das geübteste, dann das mit der wenigsten Arbeit), ohne zu unterbrechen, was es gerade tut. Was Lager und offene Arbeitsaufträge schon abdecken, wird zuerst angerechnet, ein Auftrag, der sich schon erfüllen lässt, wird sofort abgegeben, und wenn niemand gehen kann, wird der Grund angezeigt: kein Arbeitsplatz, zu wenig Fertigkeit, fehlende Materialien oder eine höhere Zuhause-Stufe nötig.

Vorhandene Eingangsmeldungen folgen Sprachwechseln und behalten ihre Wiederholungszahlen, ursprünglichen Tiernamen und Belohnungsbeträge. Neue Meldungen und das Markieren aller Meldungen als gelesen aktualisieren die Aufgabenliste sofort, auch bei pausiertem Heim.

Hosts, die einzelne Einstellungsseiten einbetten, müssen über lifetime= eine explizite DefaultSettingsLifetime übergeben. Speichern und stoppen Sie die Seite vor dem Schließen dieser Lebensdauer und warten Sie vor dem Beenden des Hosts auf ihr finished-Signal. [Runtime lifetime API](../docs/formats/runtime-lifetime.md)
- Haustiere mit einem Schichtcharakter (einem eingebauten INKSIDE-Charakter oder einem aus dem Kleiderschrank) erscheinen im Zuhause als sie selbst: unterwegs laufend, am Schreibtisch oder im Sessel sitzend, im Bett schlafend, am Tisch essend, an der Spielzeugkiste spielend, einander grüßend und in Laufrichtung blickend. *Kleiderschrank …* bei einem Bewohner öffnet den gewohnten Kleiderschrank, und ein neues Outfit erscheint sofort im Zuhause. Charaktere werden im Hintergrund geladen; bis dahin steht eine farbige Markierung an ihrer Stelle. Puppet-Haustiere, die schon auf dem Desktop waren, erscheinen im Zuhause als Standbild aus ihrer eigenen Zeichenfläche: Sie hüpfen beim Laufen, springen beim Spielen und sinken zum Schlafen zusammen. Haustiere, die noch keine Figur haben, erscheinen als eine der eingebauten Figuren, immer dieselbe, und tragen sie fortan, sobald sie auf den Desktop gesetzt werden. Eingebaute Figuren haben eigene Posen, ob bekleidet, umgefärbt oder nicht: Sie schlafen im Bett, sitzen im Sessel, essen, spielen, schreiben am Schreibtisch, gießen den Pflanzkasten und hämmern an der Werkbank, und sie lesen, musizieren, malen, schauen zu, baden und ziehen sich an den passenden Möbeln um (Sitzen, Schlafen, Essen und Spielen auch auf dem Desktop). Ein Haustier, das noch eine ältere Version einer eingebauten Figur trägt, wechselt automatisch zur aktuellen und behält Kleidung und Farben. Öffnet man die Garderobe eines Haustiers, das noch keine Figur hat, ist bereits die eingebaute Figur gewählt, als die es im Zuhause erscheint – man kleidet also genau das angeklickte Haustier ein; gespeichert wird erst mit *Anwenden*, und eine noch nicht installierte Figur wird zuerst gezeichnet.
- Vier *Modi* für das Zuhause: *Normal*; *Fokus*, der den Desktop-Streifen ruhig hält (keine Sprechblasen oder Karten); *Besprechung*, der das Zuhause ausblendet, pausiert und das auch anzeigt; und *Energiesparen*, der den Streifen mit 15 Bildern pro Sekunde zeichnet, ohne das Leben der Haustiere zu verlangsamen. Während der Bildschirmfreigabe gilt der Besprechungsmodus. Der *Eingang* sammelt erledigte Arbeit, Bedürfnisse, Momente und Probleme, fasst Wiederholungen zu einer Zeile zusammen und öffnet nie ein Fenster oder nimmt den Fokus; selbstständiges Essen und Schlafen wird nie aufgeführt.
- Das Zuhause hat Tage, Nächte und Wetter: Der Himmel der Übersicht folgt der Spieluhr von der Dämmerung bis zur Nacht, und klare, bewölkte oder regnerische Phasen wechseln alle sechs Spielstunden, bestimmt vom Zuhause selbst und daher jedes Mal gleich. Wetter ist nur Atmosphäre; es beschädigt nichts und lässt dich nie warten. Drei Themen (*Gemütliches Zuhause*, *Grünes Atelier*, *Nachtatelier*) ändern die Farben, nie die Einrichtung. Möbel erscheinen als in Blender modellierte Cartoonbilder mit Umriss, eingefärbt passend zu jedem Thema; der Name eines Stücks erscheint, solange es ausgewählt ist oder eingerichtet wird. Regen, sternklare Nächte, ein erster enger Freund, Fortschritt im Beruf, ein grünes Zuhause, ein volles Haus, eine erste Kurzgeschichte und eine gute Ernte ergänzen die Momente auf insgesamt zwölf. *Bewegung reduzieren* lässt Haustiere nicht zwischen den Schritten gleiten und hält den Regen still; jedes Ereignis steht auch auf der Karte und in der Momenteliste, und das Zuhause macht keine Geräusche.
- Umgebungsgeräusche sind aus, bis Sie sie im Tab *Einstellungen* einschalten, mit eigener Lautstärke: tagsüber Vogelgesang, nachts Grillen, bei solchem Wetter Regen oder ein leiser Winterwind. Sie schweigen, solange das Zuhause pausiert, in einem Meeting ist oder der Computer gesperrt ist. Auf dem Desktop-Streifen dämpfen Abend und Nacht Möbel und Haustiere sanft ab; die leeren Teile des Streifens bleiben durchsichtig, Klicks gehen weiter an die Fenster dahinter. Bei Regen oder Schnee fallen Tropfen oder Flocken auch über den Streifen, in einer eigenen Ebene, die weder Maus noch Fokus nimmt; im Fokus- und Meeting-Modus setzen sie aus und bei *Bewegung reduzieren* stehen sie still.
- *Ziele* wachsen mit dem Zuhause: eine Zuhause-Stufe, die mit Meilensteinen aus dem Alltag steigt (alle drei Berufe, mehr Bewohner, mehr Möbel, enge Freundschaften), zehn *Erste Schritte* mit kleinen Belohnungen, die sich von selbst abholen (jederzeit überspringbar und weiterhin einsehbar), drei *Aufträge* pro Tag, die Waren gegen Münzen kaufen, ohne Serien oder Strafen für verpasste Tage, ein kleiner Wunsch pro Haustier, der sagt, wie er sich erfüllen lässt, und nie abläuft, Momente wie Geburtstage, das erste selbstgemachte Stück oder ein Essen mit Freunden, und ein einmaliges Hausfest, sobald zwei oder mehr Haustiere zusammenleben und alle drei Berufe ausgeübt wurden. *Foto machen* speichert die Zeichnung des Zuhauses in `pet-album` neben deinen Einstellungen; von deinem Desktop wird nichts aufgenommen. Der Rucksack zeigt, wie viel der Möbelsammlung du besitzt.
- Haustiere brauchen auch Behaglichkeit und Gesellschaft. Betten, Sessel und Dekoration machen ein Zuhause behaglich; wenig Behaglichkeit drückt auf die Laune. Haustiere grüßen einander, genießen gemeinsame Mahlzeiten und Spiele, kommen sich näher und streiten sich hin und wieder um den letzten freien Platz. Jedes Haustier hat eine feste Persönlichkeit (fleißig, verspielt, ruhig, gesellig oder eine Vorliebe fürs Gärtnern, Schreiben oder Basteln), die seine Wahl prägt und beliebte Arbeit etwas schneller macht; keine Persönlichkeit macht ein Haustier für irgendetwas ungeeignet. Die Karte zeigt Persönlichkeit, engste Freunde und wie viele Minuten die aktuelle Tätigkeit noch dauert, und auf dem Desktop sagen kurze Sprechblasen, was ein Haustier gerade beginnt, wen es grüßt und was es verdient. Ältere Spielstände erhalten die neuen Bedürfnisse beim Laden; ein mit dieser Version gespeichertes Zuhause ist vor älteren FrontEngine-Versionen geschützt.
- Haustiere bleiben auch gern sauber: Sauberkeit lässt langsam nach (beim Spielen schneller), und ein schmuddeliges Haustier putzt sich, wo es gerade steht, oder badet in einer Badewanne, was schneller geht; Bürsten hilft auch, und lebt ein schmuddeliges Haustier in einem Zuhause ohne Wanne, schlägt die Liste unter dem Zuhause eine vor.
- Drei Berufe: Schreiben am Schreibtisch, Gärtnern am *Pflanzkasten* (Kräuter machen Mahlzeiten fröhlicher, Blumen lassen sich verkaufen) und Basteln an der *Werkbank* mit Holz aus dem Laden (Spielzeug zum Verkaufen, Hocker landen direkt im Lager). Arbeit läuft in sichtbaren Phasen (Säen, Gießen, Ernte …) und wartet, statt anzufangen, wenn Material fehlt. Der *Rucksack* listet alles, was dem Zuhause gehört, was für Arbeit zurückgelegt ist, und verkauft Waren. Kaufen kostet immer mehr, als Verkaufen bringt, und keine Kette von Aufgaben verwandelt etwas in sich selbst zurück.
- Das Zuhause lebt auch auf dem Desktop: ein durchsichtiger Streifen am unteren Bildschirmrand, der auf der Taskleiste steht. Nur Haustiere, Möbel und der kleine ⌂-Knopf nehmen die Maus an; jeder andere Pixel klickt zu den Fenstern dahinter durch, und der Streifen nimmt nie den Fokus. Ein Klick auf ein Haustier zeigt seine Karte, ein Rechtsklick gibt Befehle, Ziehen verschiebt es; ein Rechtsklick auf Möbel räumt sie weg. *Zuhause auf dem Desktop zeigen* schaltet ihn aus, *Ebene auf dem Desktop* legt ihn über oder unter die Fenster (standardmäßig darüber), Alle ausblenden pausiert das Zuhause, bis es wieder erscheint, und die Qualitätsstufe im Kontrollzentrum wählt 60, 30 oder 15 Bilder pro Sekunde, ohne das Lebenstempo des Zuhauses zu ändern. Der Pfeil neben ⌂ öffnet eine Werkzeugleiste mit *Einrichten*, *Bewohner* und *Arbeit* sowie Münzen, dem zuletzt angeklickten Haustier und den offenen Aufträgen; das ⌂-Menü setzt sie ans andere Ende der Leiste, und ob sie offen ist und wo sie sitzt, wird gemerkt. Das Rechtsklickmenü eines Haustiers beginnt mit *Füttern*, *Streicheln* und *Reden* - ein kleiner Schub für Sättigung, Laune oder Gesellschaft, höchstens alle halbe Minute je Art und nie für ein Haustier, das anderswo ruht -, dann *Bitten zu* (die Befehle), *Garderobe…*, *Arbeit für dieses Haustier…* und *In der Übersicht folgen*, das es bei vergrößerter Übersicht im Blick hält. Das Rechtsklickmenü eines Möbelstücks sagt, wofür es ist und wer es benutzt, und bietet *Verschieben* (direkt auf dem Desktop) und *Wegräumen*. Das Sperren des Computers pausiert das Zuhause genauso, und die Statuszeile sagt es, bis wieder entsperrt wird. Eine Datei auf ein Haustier im Zuhause zu ziehen zählt als Füttern (mit derselben halben Minute Pause); die Datei wird nie geöffnet, verändert oder gelöscht und wird nie zu Material oder Münzen. Das Haustiermenü hat außerdem *Bürsten* und *Mit Spielzeug spielen* (nicht beim Arbeiten, Essen oder Schlafen), *Komm her* (es läuft dorthin, wo du rechts geklickt hast, und wartet dort kurz), *Fangen spielen* (mit dem nächsten freien Haustier; ein beschäftigtes wird nie hineingezogen, und beide haben Spaß) und *Foto machen* (dieses Haustier aus der Übersicht, im Album gespeichert). *Zuhause ausblenden* im ⌂-Menü wirkt wie das Abwählen von *Zuhause auf dem Desktop zeigen*; das Zuhause bleibt verborgen, bis Sie es wieder anhaken. Beim Einrichten lässt sich ein Möbelstück auf der Leiste auch einfach an einen neuen Platz ziehen, mit derselben Vorschau und demselben Rückgängig wie im Hauptfenster. *Arbeit für dieses Haustier…* öffnet den Reiter „Arbeit“ und wählt dort gleich die Aufgabe dieses Haustiers aus.
- Der Streifen lässt sich verkleinern oder vergrößern (75–200 %, Möbel, Haustiere und Höhe zusammen): mit Strg + Mausrad über einem Haustier oder Möbelstück, über ⌂ → *Größe* oder im Tab Einstellungen; die Wahl wird gespeichert. Ist das Zuhause bei dieser Größe breiter als sein Bildschirm, bleibt es auf dem Bildschirm und gleitet mit, damit das zuletzt angeklickte Haustier (oder die Haustiere) sichtbar bleibt. Ein Doppelklick auf ein Haustier im Streifen streichelt es. Bei 100 % ist ein Haustier 128 px groß, so groß wie ein Desktop-Haustier anfangs; Möbel behalten ihre Größe, daher wirken Haustiere größer als die Möbel, die sie benutzen. In ihrer freien Zeit können Haustiere den Streifen auch für ein bis drei Minuten verlassen und wie ein Desktop-Haustier über den ganzen Desktop streifen: am unteren Rand entlang, die Bildschirmränder hinauf und auf Fenstern sitzend; Klick, Doppelklick, Rechtsklick (zuerst *Komm nach Hause*) und Ziehen funktionieren wie auf dem Streifen, und zu Mahlzeiten, Schlaf, Arbeit oder einem Befehl laufen sie nach Hause. *Haustiere dürfen in ihrer freien Zeit den Streifen verlassen und über den Desktop streifen* im Tab Einstellungen schaltet das ab; im Fokus-, Besprechungs- und Energiesparmodus und bei *Bewegung reduzieren* bleibt es ebenfalls aus. Um ein Haustier sofort hinauszuschicken, im Streifen rechtsklicken und *Rausgehen* wählen; geht es nicht (Ausflüge aus, schon draußen oder es muss erst essen oder schlafen), sagt es warum.
- **Funktionen**, das erste Menü, enthält alle Werkzeuge nach Zweck gruppiert (Medien, Szenen und Hintergrund, Widgets, Fokus und Augenschutz, Präsentieren, Aufnahme, Haustiere, Automatisierung, Inhalte und Workshop, Overlay-Steuerung, Einstellungen und Hilfe) sowie *Funktionen suchen* (Strg+K), *Angeheftet* und *Zuletzt verwendet*. Die Einträge öffnen dieselben Seiten und führen dieselben Befehle aus wie bisher, daher funktionieren Tastenkürzel, Voreinstellungen, Regeln, die Handy-Fernbedienung und MIDI weiter; die Menüs Voreinstellungen, Einstellungen, Sprache und Hilfe erscheinen unverändert darin. Gruppen in der Seitenleiste klappen mit einem Klick auf ihre Überschrift zu und bleiben zu. Das Tray-Menü bietet *Haustier-Zuhause öffnen*.

Wenn die Arbeitsliste leer ist, prüfe die Tagesabläufe der Bewohner, die Arbeitsplätze und die Materialien im Rucksack. Wähle einen noch nicht abgeschlossenen Auftrag, um „Aufgabe abbrechen“ zu aktivieren.

Sobald alle Tutorial-Ziele belohnt oder übersprungen wurden, verschwindet die Schaltfläche zum Überspringen; die Liste bleibt zum Nachlesen verfügbar.

### Auf dem Bildschirm

Medien-Overlays. Jedes wählt seinen Monitor (oder erstreckt sich über alle),
merkt sich, wohin Sie es gezogen haben, und hat seine eigene Deckkraft.

Eine gewählte Datei wird sofort gezeigt, ebenso eine auf die Seite gezogene. Die Seite zeigt ein kleines Bild der Datei, und ihre Regler ändern beim Ziehen, was schon auf dem Bildschirm ist. *Anzeigen auf* wählt den Bildschirm: diesen, einen anderen, eine Kopie auf jedem oder ein Bild über alle. *Schließen* neben der Starttaste räumt weg, was diese Seite gezeigt hat.

- **Video** — mit Lautstärke, Wiedergabegeschwindigkeit und Schleife.
- **Bild** — ein einzelnes Bild, ein Ordner als Diashow oder ein
  **Referenzboard**: mehrere Bilder auf einer Leinwand, jedes ziehbar, das ganze
  Board zoom- und verschiebbar.
- **Web** — eine URL oder eine lokale HTML-Datei, optional interaktiv. Der
  **Dashboard-Modus** rotiert durch eine Liste von URLs, sodass ein
  Wandbildschirm Seiten per Hotkey oder Timer durchwechseln kann.
- **GIF / WebP** — Animationen mit einstellbarer Geschwindigkeit.
- **Text** — Schriftart, Farbe, Umriss, Ausrichtung und ein Laufband, das
  entweder einen festen Text oder eine **Live-Quelle** anzeigt: Uhr, Datum,
  Countdown, Stoppuhr, Systemauslastung oder das Wetter. Die Live-Quellen
  verwenden eine `{field}`-Vorlage, und die Seite listet die Felder auf, die
  jede anbietet.
- **Musik** — Musik oder Hintergrundklänge, die sich wiederholen, bis Sie sie stoppen; mehrere können zugleich laufen.
- **Szene** — kombinieren Sie mehrere der oben genannten zu einer Komposition,
  die durch ein JSON-Dokument beschrieben wird, das Sie speichern und teilen
  können.
- **Partikel** — ein OpenGL-Partikeleffekt.

<details>
<summary>Screenshots (GIFs may take a moment to load)</summary>

| GIF | WebP |
| --- | --- |
| ![GIF](../gifs/play_gif.gif) | ![WEBP](../gifs/webp.gif) |

| Video | Website |
| --- | --- |
| ![Video](../gifs/video.gif) | ![Website](../gifs/website.gif) |

</details>

### Desktop

**Desktop-Haustier** — eine animierte Figur, die auf Ihrem Desktop lebt.

Die Seite beginnt mit *Ihr Haustier*: Ein Klick auf eine der eingebauten Figuren bringt sofort ein so gekleidetes Haustier auf den Desktop. Darunter stehen die Haustiere auf dem Desktop mit *Garderobe*, *Tier zurückholen* und *Wegräumen* (Doppelklick holt eines zurück); alle anderen Einstellungen bleiben eingeklappt, bis Sie ihren Abschnitt öffnen. Haustiere kommen von selbst zurück: Die beim Schließen von FrontEngine auf dem Desktop waren, erscheinen beim nächsten Start wieder als sie selbst, und ein weggeräumtes Haustier bleibt weg. *Haustiere beim Start von FrontEngine zurückholen* unter *Verhalten* schaltet das ab. Beim ersten Start, solange es weder Haustier noch Zuhause gibt, öffnet FrontEngine diese Seite. Bei einem Haustier ohne Figur öffnet *Garderobe* gleich mit der eingebauten Figur, als die es auf dem Desktop erscheint, man kleidet also dasselbe Haustier ein; gespeichert wird erst mit *Anwenden*.

- Die Pflege speichert Energie und Spiel-/Arbeits-/Ruhemodus je Identität und erhält UUIDs und Werte aus Version 1. Das Tiermenü ergänzt Begrüßen, Streicheln und Fellpflege. Zeitaktionen belohnen nur den Abschluss; satte Tiere lehnen Futter ab und Wiederholungen benötigen eine Pause. Pflege folgt aktiver Zeit, ohne Nachberechnung bei versteckten Tieren oder Offline-Zeit. Puppet teilt Sitzung und Fütterungsregeln; native Reaktionen hängen von Laufzeit und Modell ab. 

- **Figuren** — jedes Desktop-Haustier ist eine mehrschichtige Figur: eine
  eingebaute INKSIDE-Figur oder eine in der Garderobe installierte, aus
  einzelnen Teilen gezeichnet, sodass Kleidung, Teilevarianten und Farben immer
  passen. Bilder, GIFs und Sprite-Paket-Ordner werden nicht verwendet; ein
  früher daraus gestartetes Haustier kommt als die eingebaute Figur zurück, die
  das Zuhause schon für es zeigt. *Puppet-Modell wählen …* startet stattdessen
  ein Puppet-Haustier (`.puppet`).
- **Verhalten** — auf dem Boden mit Schwerkraft laufen (werfen Sie es, und es
  springt), frei umherwandern oder dem Mauszeiger folgen. Boden-Haustiere
  klettern an Bildschirmrändern hoch und stehen auf der oberen Kante anderer
  Fenster.
- **Leben** — Stimmung, Sättigung und ein Zuneigungslevel, die zwischen den
  Durchläufen erhalten bleiben. Es wächst, wenn es aufsteigt, spricht in
  Sprechblasen, macht ein Nickerchen, während Sie weg sind, und warnt Sie vor
  einem niedrigen Akkustand.
- **Interaktion** — ziehen Sie es, klicken Sie mit der rechten Maustaste, um es
  zu klonen / zu füttern / eine Erinnerung zu setzen, und **legen Sie eine Datei
  darauf ab**, um es zu füttern. Was es isst, ist wichtig — ein Archiv ist ein Festmahl, Musik
  heitert es mehr auf, als es sättigt, ein Dokument ist eine bescheidene
  Mahlzeit, eine Binärdatei ist zu schwer zu kauen.
- **Fangen** — mit zwei oder mehr Haustieren auf dem Bildschirm aktivieren Sie
  *Fangen miteinander spielen*, und eines wird zum "Fänger": Es geht auf seinen
  nächsten Nachbarn zu, während die anderen in die entgegengesetzte Richtung
  laufen, und wer jemanden erwischt, gibt die Fängerrolle weiter.
- **Reagiert auf Ton** — das Haustier pulsiert mit der Ausgabe Ihrer Lautsprecher
  oder mit Ihrem **Mikrofon**, sodass es sich bewegt, während Sie sprechen.
  Beide lesen nur den Ausgabe-*Pegel* — eine Zahl, kein Audio. Spitzen werden
  mit einem RMS-Fenster und einer Hüllkurve mit schnellem Anstieg/langsamem
  Abfall geglättet, sodass der Puls atmet, statt zu flackern. Mit mehreren
  Monitoren folgt jedes Haustier dem Audio-Endpunkt, der zu seinem eigenen
  Bildschirm passt.
- **Fokus-Timer** — ein Pomodoro auf derselben Seite, angekündigt vom Haustier:
  Es sagt Ihnen, wann der Fokus endet und wann die Pause vorbei ist.
- **Chat** — das Haustier kann Ihnen über Claude antworten, wenn
  `ANTHROPIC_API_KEY` gesetzt ist. Aus, sofern Sie es nicht aktivieren; siehe
  [Was die Maschine verlässt](#was-die-maschine-verlässt).

**Hintergrundbild** — spielen Sie einen Ordner mit Bildern und Animationen
*unter* jedem Fenster ab. Jeder Monitor zeigt auf seinen eigenen Ordner mit
seinem eigenen Timer, gemischt oder rekursiv gelesen, und kann mit dem
Lautsprecherpegel pulsieren. Ein zweiter Ordner kann während der Ruhezeiten
übernehmen.

**Widgets** — vier Dinge, die auf dem Desktop sitzen:

- **Audiospektrum** — Balken oder ein Ring, logarithmisch verteilte Bänder,
  geglättet mit einem Folger mit schnellem Anstieg/langsamem Abfall und
  Spitzenmarkierungen, die nach unten driften.
- **Aktuelle Wiedergabe** — der aktuelle Titel aus den Mediensteuerungen von
  Windows, wenn die optionalen `winsdk`-Bindungen installiert sind; andernfalls
  der Name der App, die tatsächlich Ton erzeugt.
- **Systemmonitor** — CPU, Speicher, Datenträger, Akku und Netzwerkdurchsatz als
  kleine Sparklines; haken Sie die Linien an, die Sie möchten. Ein Durchschnitt
  verbirgt ein Stocken; eine Linie nicht. Eine ausgeblendete Linie zeichnet
  weiter auf, sodass ein erneutes Einschalten zeigt, was in der Zwischenzeit
  passiert ist.
- **Haftnotizen** — bearbeitbare Karten über jedem Fenster, die ihren Text, ihre
  Farbe und Position zwischen den Sitzungen behalten.
  Der Text von Haftnotizen bleibt beim Wechsel des globalen Renderers sichtbar und bearbeitbar.

### Arbeit

**Fokus** — zwei Overlays für den Fall, dass der Bildschirm mit Ihrer Arbeit
konkurriert. *Hintergrundfenster abdunkeln* schattiert alles außer dem Fenster,
in dem Sie arbeiten, in einstellbarer Stärke. *Eine Ablenkung abdecken*
maskiert einen Streifen des Bildschirms: die Taskleiste, eine
Benachrichtigungsecke, einen Rand oder alles davon. Beide lassen Klicks
durch, sodass das Abgedeckte weiterhin funktioniert — es zieht nur nicht mehr
Ihren Blick auf sich.

**Bildschirmschonung** — für lange Sitzungen am Bildschirm:

- **Farbfilter** — sieben Tönungen von warm über Bernstein und Rosé bis Grau,
  in einstellbarer Stärke.
- **Leselineal** — dimmt die Seite und lässt ein helles Band, das dem
  Mauszeiger folgt.
- **Pausenerinnerung** — die 20-20-20-Regel, mit einem Ruhe-Overlay, wenn das
  Intervall abgelaufen ist.
- **Farbsehsimulation** — Protanopie, Deuteranopie, Tritanopie und
  Achromatopsie in einstellbarem Schweregrad, unter Verwendung des Modells von
  Machado et al. (2009). Anders als die anderen Overlays ist dieses
  undurchsichtig, denn zu zeigen, was jemand anderes sieht, bedeutet, den
  Bildschirm neu zu zeichnen, statt ihn zu tönen.

**Präsentieren** — für Demos, Lektionen und Aufnahmen:

- **Annotation** — zeichnen Sie über den Bildschirm mit Stift, Textmarker oder
  Radiergummi, mit Rückgängig und Löschen.
- **Cursoreffekte** — ein Ring um den Zeiger, eine Welle beim Klick und ein
  Scheinwerfer, der alles andere abdunkelt.
- **Tastenanzeige** — zeigt, was Sie gerade gedrückt haben und welche Maustaste
  Sie geklickt haben, sodass Zuschauer folgen können; sie verblasst nach ein
  paar Sekunden. Wählen Sie, wo das Panel sitzt und wie groß der Text ist, und
  schalten Sie Mausklicks für sich allein aus.
- **Lupe** — eine vergrößerte Ansicht des Bereichs um den Mauszeiger.
- **Whiteboard** — eine unendliche Leinwand: ziehen zum Verschieben, scrollen
  zum Zoomen, speichern, was Sie gezeichnet haben. Striche leben in
  Leinwandkoordinaten, sodass Verschieben und Zoomen sie dort belässt, wo sie
  hingehören.
- **Einfrieren** — fixieren Sie das aktuelle Bild eines Monitors, sodass Sie
  hinter einem Standbild weiterarbeiten können. `Ctrl+Shift+F7` gibt es frei,
  was wichtig ist, weil das eingefrorene Bild die Schaltfläche verdeckt, die es
  täte.

**Werkzeuge** — Messen, Erfassen und Fensterhandhabung:

- **Farbwähler / Pixellineal / Winkelmesser** — klicken zum Abtasten oder
  Messen; das Ergebnis landet direkt in der Zwischenablage als `#rrggbb`,
  `rgb(...)`, `hsl(...)` oder einer benutzerdefinierten CSS-Eigenschaft.
- **Bereichserfassung** — ziehen Sie einen Bereich auf; er landet in der
  Zwischenablage, kann in eine Datei gespeichert oder als schwebende, zoombare
  Kopie **angeheftet** werden.
- **Bereich aufnehmen** — Aufzeichnung: Wählen Sie einen Bereich und vor dem Start die GIF- oder AVI-Zieldatei. Abbrechen startet keine Aufnahme. Ein Hintergrundthread schreibt Bilder einzeln; die Warteschlange ist auf drei Bilder und 64 MiB begrenzt. Ein zu großes Einzelbild wird abgewiesen. Bei voller Warteschlange werden Aufnahmen ausgelassen, ihre Zeit bleibt in der Wiedergabe erhalten. Bildrate, Dauer, Bildzahlgrenze und Kamerabild in der Ecke bleiben erhalten. Stoppen schließt die Datei asynchron ab; erst bei Erfolg wird das Ziel atomar ersetzt. Abbruch und Schreibfehler entfernen die temporäre Datei und bewahren ein vorhandenes Ziel.
- **Kamera** — Ihre Webcam in einem Kreis, einem abgerundeten Kasten oder einem
  Rechteck, lokal angezeigt und nie aufgezeichnet. Jeder Videoeingang
  funktioniert, einschließlich Capture-Karten, und die Geräteliste
  aktualisiert sich ohne Neustart, da Karten normalerweise eingesteckt werden,
  während die App bereits läuft.
- **Virtuelle Kamera** — senden Sie einen Bereich, samt Overlays, als Webcam,
  die Zoom, Teams oder Discord als ihre Videoquelle auswählen können. Benötigt
  das optionale Paket `pyvirtualcam` und einen virtuellen Kameratreiber (OBS
  installiert einen); ohne eines von beiden sagt es die Schaltfläche, statt
  still zu versagen.
- **Text lesen** — Bildschirmtext: Werkzeuge → Text lesen versucht zuerst lokale OCR: Windows.Media.Ocr unter Windows, Vision unter macOS oder ein installiertes Tesseract mit Sprachdaten. Lokale Erkennung benötigt weder Cloud-Zustimmung noch ANTHROPIC_API_KEY; ein erfolgreiches leeres Ergebnis lädt keinen Screenshot hoch. Übersetzungen und Fragen dürfen erkannten Text nur mit gesonderter Text-Zustimmung und Ihrem Schlüssel an Anthropic senden. Der Screenshot-Ersatz nach lokalem Fehler benötigt eigene Aufnahme-Zustimmung und den Schlüssel. Das Ergebnis zeigt Dienst und Fehler; dort lässt sich die Zustimmung widerrufen.
- **Ein Fenster anheften** — halten Sie das Fenster eines anderen Programms oben
  oder blenden Sie es aus, während Sie dagegen arbeiten. Nur Stapelung und
  Deckkraft werden berührt, nie der Fensterinhalt.
- **Fensterreplik** — eine kleine, immer im Vordergrund befindliche Live-Kopie
  eines anderen Fensters, sodass Sie einen Render oder einen Chat verfolgen
  können, während er verdeckt ist.
- **Fensterlayouts** — speichern Sie, wo jedes Fenster sitzt, und stellen Sie
  sie später wieder her. Fenster werden anhand des Titels zugeordnet; eines, das
  nicht auf dem Bildschirm ist, wird übersprungen statt geraten.

---

## Alles auf einmal steuern

Die **Steuerzentrale**-Seite erreicht jedes Overlay auf jeder Seite, egal
welche Registerkarte es geöffnet hat: ausblenden, einblenden, schließen,
stummschalten, sperren, Positionen zurücksetzen, die Deckkraft in Schritten
ändern und eine **Qualitätsstufe** (hoch / ausgewogen / sparsam) anwenden, die
die Aktualisierungsrate jedes Overlays begrenzt und seine Renderauflösung
absenkt. Sie trägt außerdem einen Chroma-Key-Hintergrund für OBS, eine
Umschaltung *Aus Erfassung ausblenden*, das Protokollpanel und **An diesen
Desktop anheften** — die Overlays treten beiseite, wenn Sie den virtuellen
Desktop wechseln, und kehren zurück, wenn Sie zurückkommen. Das Lösen bringt
alles zurück, was es weggeräumt hatte.

Der erste Abschnitt, **Jetzt auf dem Bildschirm**, listet alles auf, was gerade läuft — mit Datei, Adresse oder Text und bei mehreren Monitoren dem Bildschirm — samt eigenem Deckkraftregler und Schaltflächen zum Stummschalten, Aus- und Einblenden, Öffnen der zugehörigen Seite und Schließen. Eine Funktion mit einem einzigen Schalter, etwa der Bildschirmfilter, ist eine Zeile; wird sie dort geschlossen, ist sie auch auf ihrer Seite aus.

Standardmäßige globale Hotkeys, alle neu belegbar über **Einstellungen →
Hotkeys**:

| Shortcut | Aktion |
| --- | --- |
| `Ctrl+Shift+F12` | Jedes Overlay schließen |
| `Ctrl+Shift+F11` / `F10` | Jedes Overlay aus- / einblenden |
| `Ctrl+Shift+F9` | Alles stummschalten |
| `Ctrl+Shift+↑` / `↓` | Deckkraft hoch / runter |
| `Ctrl+Shift+L` | Sperren oder entsperren (klickdurchlässig vs. ziehbar) |
| `Ctrl+Shift+→` | Nächste Dashboard-Seite |
| `Ctrl+Shift+F8` | Das Shortcut-Blatt auf dem Bildschirm anzeigen |
| `Ctrl+Shift+F7` | Den Bildschirm einfrieren / freigeben |
| `Ctrl+Shift+F6` / `F5` / `F4` | Medien Wiedergabe/Pause, nächster und vorheriger Titel |
| `Ctrl+Shift+F3` | Das Vordergrundfenster auf den nächsten Monitor verschieben |
| `F12` | Sofort beenden (Windows / macOS*) |

Die Medientransportfunktion sendet die System-Medientasten, sodass sie jeden
Player erreicht, der auf sie hört. Das Verschieben eines Fensters behält seine
Proportionen bei, statt es hinüberzuschnappen, was Windows' eigenes
`Win+Shift+Arrow` tut.

Dieselben Aktionen — und nichts darüber hinaus — treiben die Fernsteuerungen an:

- **Ihr Telefon** (Einstellungen → Fernsteuerung) — FrontEngine liefert eine
  kleine Seite in Ihrem lokalen Netzwerk aus; öffnen Sie den Link auf einem
  Telefon, und die Schaltflächen treiben diese Aktionen an.
- **Ein MIDI-Controller** — Learn drücken, einen Regler oder ein Pad bewegen und zuweisen. Windows verwendet integriertes winmm; macOS verwendet CoreMIDI mit dem macos-Extra. Ein Regler löst oben einmal aus, das Loslassen eines Pads zählt nicht als weiterer Druck.

---

## Presets und Automatisierung

**Presets** erfassen die Einstellungen jeder Seite auf einmal. Speichern, laden,
löschen, exportieren und importieren Sie sie über das Menü **Presets**, wenden
Sie eines beim Start an oder stellen Sie die vorherige Sitzung automatisch
wieder her. Ein Preset kann als **Paket** exportiert werden — eine Zip-Datei,
die die referenzierten Medien mitträgt — sodass es sich auf einer Maschine
öffnet, die diese Dateien nicht hat.

Dinge, die dann selbst entscheiden, alle aus dem Menü **Einstellungen**.
Intelligentes Pausieren ist das einzige, das von Anfang an aktiv ist; alles
andere ist aus, bis Sie es einschalten.

| | |
| --- | --- |
| **Regeln** | *"Wenn diese Bedingungen gelten, tue dies."* Kombinieren Sie einen Wochentag, ein Zeitfenster und welche Anwendung den Fokus hat, und wenden Sie dann ein Preset an, blenden Sie die Overlays aus/ein/schließen Sie sie oder setzen Sie die Qualität. Eine leere Bedingung bedeutet "beliebig", und eine Regel läuft **einmal**, wenn ihre Bedingungen zu gelten beginnen, statt wiederholt, solange sie gelten. Dies ist der eine Ort, an dem Bedingungen sich zusammensetzen; die Zeilen darunter kennen jeweils nur eine einzige Art. |
| **Intelligentes Pausieren** | Stellen Sie die Overlays zurück, während eine Vollbild-App läuft, während die Maschine im Akkubetrieb ist oder während eine benannte App den Fokus hat. *(Standardmäßig an, für die Vollbildregel.)* |
| **App-Profile** | Wenden Sie ein Preset an, wenn Sie zu einer bestimmten App wechseln. |
| **Preset-Zeitplan** | Wenden Sie ein Preset an ausgewählten Wochentagen zu einer festgelegten Zeit an. |
| **Design** | Wie das System, oder immer hell oder dunkel (*Einstellungen → Design*). Das Fenster ist geschichtetes Glas: durchscheinende Flächen über einer unscharfen Kopie des Desktopbilds, mit einer warmen Akzentfarbe für die Hauptaktion; die Haustierseiten (Haustier-Zuhause, Haustier sowie deren Garderobe-, Anpassungs- und Fotodialoge) haben einen warmen Ton und die runde Schrift jf open huninn (vereinfachtes Chinesisch behält die Systemschrift). Einstellungen früherer Versionen behalten ihr helles oder dunkles Aussehen. |
| **Themen-Zeitplan** | Wechseln Sie nach der Uhr zwischen einem Tag- und einem Nachtthema. |
| **Beschilderungsmodus** | Rotieren Sie eine Liste von Presets per Timer mit weggeräumtem Hauptfenster, für eine als Anzeige laufengelassene Maschine. |
| **Bildschirmschoner** | Bringen Sie nach einer Leerlaufschwelle das gewählte Video / Bild / GIF / den Partikel / die Webseite auf und nehmen Sie es herunter, wenn Sie zurückkommen. |
| **Erinnerungen** | Alle N Minuten oder einmal am Tag zu einer festgelegten Zeit, angezeigt als Toast, der sich selbst schließt. |
| **Wachhalten** | Verhindern Sie das Schlafen des Displays, während Overlays aktiv sind. |
| **Mit dem System starten** | Beim Anmelden starten. |
| **Bildschirmzeit** | Welche Apps den Fokus hatten und wie lange, mit einer täglichen Aufschlüsselung und einer Sieben-Tage-Zusammenfassung. Es pausiert, während Sie von der Tastatur weg sind, behält höchstens 60 Tage, und das Löschen entfernt die Datei selbst. |
| **Zwischenablageverlauf** | Durchsuchen Sie, was Sie kopiert haben, und heften Sie die Phrasen an, die Sie wiederverwenden. Zwischenablagen enthalten routinemäßig Passwörter, daher wird dies **nur im Speicher** gehalten, es sei denn, Sie haken separat "zwischen Sitzungen behalten" an. |

---

## Sprachen

Sieben: English, 繁體中文, 简体中文, Deutsch, Русский, Français, Italiano.

Wählen Sie eine unter **Einstellungen → Sprache**, und die Oberfläche ändert sich
**sofort** — kein Neustart. Was Sie geöffnet hatten, bleibt geöffnet: Overlays
laufen weiter, und die Einstellungen auf jeder Seite bleiben genau so, wie sie
waren. Bei einer Steam-Installation folgt der erste Start der eigenen Sprache
des Steam-Clients.

---

## Datenschutz- und Plattformhinweise

### Was die Maschine verlässt

Alles in FrontEngine ist lokal, es sei denn, es steht auf dieser Liste. Es gibt
vier Ausnahmen, alle opt-in:

| Funktion | Wohin es geht | Schutz |
| --- | --- | --- |
| **Text lesen** (Werkzeuge) | Anthropic API | Bildschirmtext: Werkzeuge → Text lesen versucht zuerst lokale OCR: Windows.Media.Ocr unter Windows, Vision unter macOS oder ein installiertes Tesseract mit Sprachdaten. Lokale Erkennung benötigt weder Cloud-Zustimmung noch ANTHROPIC_API_KEY; ein erfolgreiches leeres Ergebnis lädt keinen Screenshot hoch. Übersetzungen und Fragen dürfen erkannten Text nur mit gesonderter Text-Zustimmung und Ihrem Schlüssel an Anthropic senden. Der Screenshot-Ersatz nach lokalem Fehler benötigt eigene Aufnahme-Zustimmung und den Schlüssel. Das Ergebnis zeigt Dienst und Fehler; dort lässt sich die Zustimmung widerrufen. |
| **Haustier-Chat** | Ihre Nachricht geht an die API von Anthropic | Gleicher Schlüssel, gleiche Regel; standardmäßig aus. |
| **Wetter** (Textquelle) | Koordinaten gehen an Open-Meteo | Kein Schlüssel, kein Konto, keine identifizierenden Daten; nur das, was Sie als Ort eingegeben haben. |
| **Telefon-Fernsteuerung** | HTTPS | Telefonsteuerung: Einstellungen → Fernsteuerung verwendet ausschließlich HTTPS, ein bei jedem Start neues Token und eine feste Aktionsliste. Das Telefon vertraut dem selbstsignierten Zertifikat nicht automatisch. Exportieren Sie das öffentliche Zertifikat und vergleichen Sie den angezeigten SHA-256-Fingerabdruck, bevor Sie es in den Telefon-/Browsereinstellungen importieren oder ihm vertrauen. Der private Schlüssel bleibt im Benutzerdatenordner. IP-Änderung, Ablauf oder Neuerstellung können ein neues Zertifikat erfordern. Ein TLS-Startfehler führt nicht zu HTTP. |

Die Audiofunktionen lesen nur einen Ausgabe-**Pegel** — eine einzelne Zahl —
außer dem Spektrum, das echte Samples benötigt, um Frequenzen zu berechnen, und
daher den Systemausgabestrom erfasst. Diese Samples werden im Speicher
analysiert, nie auf die Festplatte geschrieben oder irgendwohin gesendet, und
die Erfassung stoppt in dem Moment, in dem Sie das Spektrum stoppen.

Plugins: Aktiviertes Laden ist noch keine Freigabe. plugin.json oder eine Begleitdatei für ein einzelnes Plugin deklariert Version, Identität, Einstiegspunkt und Fähigkeiten. Zustimmung wird vor Python-Import geprüft und an die Inhaltsprüfsumme gebunden. Geänderter Code oder geänderte Deklarationen erfordern neue Zustimmung; alte Plugins benötigen ausdrückliches volles Vertrauen. Einstellungen → Plugin-Freigaben widerrufen löscht gespeicherte Freigaben; laufenden Code entlädt erst ein Neustart. Python-Plugins haben weiterhin alle Anwendungsrechte; Deklaration und Zustimmung sind keine Betriebssystem-Sandbox.

### Datenschutz bei der Bildschirmfreigabe

Ihre Overlays sind für Sie, nicht für die Personen, mit denen Sie teilen. Über
**Einstellungen → Datenschutz bei der Bildschirmfreigabe** kann FrontEngine sie
aus der Erfassung herausnehmen, während eine Meeting-App geöffnet ist:

- **Sie bleiben auf Ihrem eigenen Bildschirm.** Nur die erfasste Kopie ist leer
  — dies verwendet Windows' `WDA_EXCLUDEFROMCAPTURE`, ein Flag auf
  Betriebssystemebene, das Konferenz-Apps und Recorder respektieren.
- **Masken sind die Ausnahme.** Eine Ablenkungsmaske existiert, um etwas zu
  verdecken, daher bleibt sie in der Erfassung absichtlich sichtbar.
- **Der Auslöser ist Ihre Liste.** Windows hat keine zuverlässige "werde ich
  gerade erfasst"-API, daher achtet es auf Fenstertitel, die Sie benennen — was
  auch ein in einem Browser-Tab abgehaltenes Meeting erfasst, bei dem die
  ausführbare Datei nur der Browser ist.

Es gibt auch eine manuelle Schaltfläche *Aus Erfassung ausblenden* in der
Steuerzentrale.

> Dies ist Datenschutz, keine Sicherheit: es überlistet den gewöhnlichen
> Erfassungspfad, und es verbirgt niemals etwas vor der Person, die am
> Schreibtisch sitzt.

### Plattformunterstützung

Alles, was hier nicht aufgeführt ist, funktioniert auf allen drei Plattformen.

| Funktion | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| Gemeinsame Overlays und Oberfläche | ✅ | ✅ | Qt / X11 |
| Systemaudio, Spektrum und Mikrofon | ✅ | backend* | Pulse† |
| Metadaten des laufenden Titels | ✅ | — | — |
| Fenstergeometrie, Anordnung und Monitorwechsel | ✅ | backend* | X11† |
| Live-Fensterduplikat | ✅ | backend* | — |
| Fremde Fenster: Vordergrund / Deckkraft | ✅ | — | X11† |
| Overlays von Aufnahme ausschließen | ✅ | — | — |
| MIDI-Steuerung | ✅ | backend* | — |
| Medientasten | ✅ | backend* | — |
| Virtueller Desktop / Space-Auswahl | ✅ | — | — |
| F12-Notausstieg | ✅ | backend* | — |
| Haustier auf anderen Fenstern | ✅ | backend* | wmctrl |

* macOS-Einträge mit „backend“ benötigen das macos-Extra, macOS 13+ und die jeweiligen Berechtigungen. Sie beschreiben implementierte öffentliche Framework-Pfade, keine native Prüfung auf diesem Windows-Rechner; siehe die Laufzeithinweise unten.

Wo eine Funktion nicht funktionieren kann, sagt es die Schaltfläche, statt still
zu versagen.

---

## Laufzeit, Datenschutz und Interoperabilität

Aufzeichnung: Wählen Sie einen Bereich und vor dem Start die GIF- oder AVI-Zieldatei. Abbrechen startet keine Aufnahme. Ein Hintergrundthread schreibt Bilder einzeln; die Warteschlange ist auf drei Bilder und 64 MiB begrenzt. Ein zu großes Einzelbild wird abgewiesen. Bei voller Warteschlange werden Aufnahmen ausgelassen, ihre Zeit bleibt in der Wiedergabe erhalten. Bildrate, Dauer, Bildzahlgrenze und Kamerabild in der Ecke bleiben erhalten. Stoppen schließt die Datei asynchron ab; erst bei Erfolg wird das Ziel atomar ersetzt. Abbruch und Schreibfehler entfernen die temporäre Datei und bewahren ein vorhandenes Ziel.

Telefonsteuerung: Einstellungen → Fernsteuerung verwendet ausschließlich HTTPS, ein bei jedem Start neues Token und eine feste Aktionsliste. Das Telefon vertraut dem selbstsignierten Zertifikat nicht automatisch. Exportieren Sie das öffentliche Zertifikat und vergleichen Sie den angezeigten SHA-256-Fingerabdruck, bevor Sie es in den Telefon-/Browsereinstellungen importieren oder ihm vertrauen. Der private Schlüssel bleibt im Benutzerdatenordner. IP-Änderung, Ablauf oder Neuerstellung können ein neues Zertifikat erfordern. Ein TLS-Startfehler führt nicht zu HTTP.

Bildschirmtext: Werkzeuge → Text lesen versucht zuerst lokale OCR: Windows.Media.Ocr unter Windows, Vision unter macOS oder ein installiertes Tesseract mit Sprachdaten. Lokale Erkennung benötigt weder Cloud-Zustimmung noch ANTHROPIC_API_KEY; ein erfolgreiches leeres Ergebnis lädt keinen Screenshot hoch. Übersetzungen und Fragen dürfen erkannten Text nur mit gesonderter Text-Zustimmung und Ihrem Schlüssel an Anthropic senden. Der Screenshot-Ersatz nach lokalem Fehler benötigt eigene Aufnahme-Zustimmung und den Schlüssel. Das Ergebnis zeigt Dienst und Fehler; dort lässt sich die Zustimmung widerrufen.

Puppet-Haustiere: Installieren Sie eine verfügbare Rigora-Laufzeit; wählen oder ziehen Sie eine originale Rigora-.puppet-v1-Datei auf die Haustierseite. Puppet-Haustiere verwenden Rigoras Canvas, Bewegungen und Ausdrücke, können dupliziert oder geschlossen werden und folgen Overlay-Steuerung und Voreinstellungen. Eine optionale .petscript.json verwendet Rigoras Skriptengine. Unbekannte Versionen, unsichere Archivpfade und ungültige Medien werden vor dem Laden abgewiesen.

Puppet-Haustiere spazieren auch von selbst: Nach einigen Sekunden Pause gehen sie mit der Gehbewegung ein kurzes Stück nach links oder rechts auf ihrer aktuellen Höhe, bleiben im Arbeitsbereich des Bildschirms und ruhen dann wieder. Ziehen, Streicheln, Komm her und Spielzeug, Ruhe beim Tippen sowie Modi ohne eigenständiges Handeln haben Vorrang.

Die Standardeinstellung im Verhaltensmenü, Alle Aktionen durchlaufen (zufällig), lässt ein freies Tier zufällig aus seinem gesamten Aktionsvorrat wählen; Auf dem Boden laufen beschränkt sich auf Laufen und Stehen. Ein mehrschichtiges Tier wählt zwischen Laufen, Stehen, Sitzen, Spielen, Fellpflege, Klettern an der näheren Wand, Winken, Schlafen, Feiern und dem Vorführen seines Outfits; ein Puppet-Tier zwischen einem Spaziergang und Sitzen, Spielen, Fellpflege, Winken oder Feiern an Ort und Stelle. Ein gerufenes Tier läuft sofort los. Posen werden an Ort und Stelle gehalten, und ein Tier ohne Animation für eine Pose zeigt seine Ruheanimation.

Szenen: Die Szenenseite liest alte JSON-Eintragslisten, versionierte frontengine.scene-Dokumente und portable .fescene-Pakete. PUPPET-Einträge enthalten Position, Größe, Deckkraft, endliche numerische Parameter sowie optionale Bewegung, Ausdruck und Skript. JSON-Pfade beziehen sich auf die Szenendatei. .fescene enthält die referenzierten Medien, die originale .puppet und optionale .petscript.json für andere Rechner. Import prüft Pfade, symbolische Links, Versionen und Entpackgrenzen. Eine FrontEngine-Szene bleibt ein Szenenpaket; .puppet bleibt eine einzelne Rigora-Figur.

macOS: Das optionale macos-Extra zielt auf macOS 13+ und öffentliche PyObjC-Frameworks. Die Backends bieten ScreenCaptureKit für Bildschirm-/Fensteraufnahme und Systemaudio, Mikrofonaufnahme, Quartz-Fenstergeometrie, Accessibility für Fensteranordnung/-bewegung, CoreMIDI, Medientasten und F12 zum Beenden. Bildschirmaufnahme, Bedienungshilfen und Mikrofon haben getrennte Berechtigungen; folgen Sie Systemeinstellungen → Datenschutz & Sicherheit und starten Sie bei Aufforderung neu. Deckkraft/erzwungener Vordergrund fremder Fenster, Space-Auswahl und Aufnahmeausschluss bleiben nicht verfügbar. Native macOS-Berechtigungen, Hardware und Leistung wurden auf diesem Windows-Entwicklungsrechner nicht geprüft. Einstellungen → macOS-Berechtigungen und Fähigkeiten zeigt jede Funktion als verfügbar, nicht verfügbar oder nicht unterstützt, mit Berechtigungs- oder Installationsgrund.

Plugins: Aktiviertes Laden ist noch keine Freigabe. plugin.json oder eine Begleitdatei für ein einzelnes Plugin deklariert Version, Identität, Einstiegspunkt und Fähigkeiten. Zustimmung wird vor Python-Import geprüft und an die Inhaltsprüfsumme gebunden. Geänderter Code oder geänderte Deklarationen erfordern neue Zustimmung; alte Plugins benötigen ausdrückliches volles Vertrauen. Einstellungen → Plugin-Freigaben widerrufen löscht gespeicherte Freigaben; laufenden Code entlädt erst ein Neustart. Python-Plugins haben weiterhin alle Anwendungsrechte; Deklaration und Zustimmung sind keine Betriebssystem-Sandbox.

Darstellung: Einstellungen → Overlay-Darstellung bietet Automatisch, GPU oder Software und zeigt den tatsächlich verwendeten Dienst. Der GPU-Compositor verwendet OpenGL-Texturen, Shader und Framebuffer für Reihenfolge, Transformation, Deckkraft und Ausschnitt; bei Initialisierungsfehler wird mit Begründung auf Software zurückgefallen. QPainter-Inhalte können weiter auf der CPU rasterisiert und hochgeladen werden; Web-/Video-/native Widgets können eigene Fenster verwenden. Aufnahme kann GPU-Bilder zur CPU zurücklesen. Das verspricht weder kopierfreie Aufnahme noch gemessene Leistungsgewinne. Beim Neuzeichnen von Overlays wird der Compositor erst aktualisiert, nachdem das übergeordnete Fenster fertig gezeichnet wurde. Das gilt auch beim Wechsel des Backends oder Monitors. Automatisch zeichnet durchsichtige Overlays mit normalem Qt-Zeichnen: Ihr Inhalt wird ohnehin auf der CPU gerastert, und bei manchen Grafiktreibern wurde der transparente Bereich eines GPU-komponierten Fensters schwarz, sodass der ganze Bildschirm dunkel wurde. Nur GPU oder ein deckender Chroma-Key-Hintergrund nutzt dort den GPU-Compositor; Augenschutz, das Abdunkeln im Fokusmodus, die Präsentationsebenen (Tastenanzeige, Cursoreffekte, Zeichnen) und das Whiteboard zeichnen immer mit Qt. Partikel und 3D-Desktopszenen prüfen, ob ihre OpenGL-Oberfläche die Transparenz behält: Wenn nicht, stoppen die Partikel und die Partikelseite nennt den Grund, und eine 3D-Szene startet nicht und meldet den Grund.

WinRT-Projektionen für Windows-OCR sind in der normalen FrontEngine-Installation unter Windows enthalten; installieren Sie die benötigten Windows-Erkennungssprachen. Tesseract benötigt separat Programm und trainierte Sprachdaten. macos-Extra installiert öffentliche PyObjC-Frameworks für macOS 13+. Verwenden Sie die Befehle unten. docs/formats/ enthält Beispiele für Puppet, Petscript und Szenen.

Rigora ist privat und unveröffentlicht. Installieren Sie die GUI-Laufzeit mit dem folgenden Befehl aus einem autorisierten benachbarten Checkout oder aus einem vertrauenswürdigen lokalen Wheel samt GUI-Abhängigkeiten. Bis zur Veröffentlichung bietet FrontEngine kein Puppet-Extra aus der Paketregistrierung. Vorhandene `.puppet`-, `.petscript.json`-, Haustier- und Szenendateien bleiben kompatibel.

```bash
pip install "../Rigora[gui]"
pip install "frontengine[macos]"
```

[.puppet / .petscript.json / .fescene](../docs/formats/interoperability.md)

---

## Erweitern

- **Steam Workshop** — abonnierte Elemente werden aus Steams eigenem Ordner
  `steamapps/workshop/content` aufgenommen: Presets werden über
  **Presets → Workshop-Inhalte importieren** importiert. Das Veröffentlichen im Workshop benötigt das Steamworks SDK
  und ist nicht eingebaut.
- **Plugins** — ein `plugins/`-Ordner kann eigene Registerkarten hinzufügen,
  entweder über eine `FRONTENGINE_TABS = {"name": WidgetClass}`-Zuordnung oder
  einen `register(registry)`-Hook. Lesen Sie zuerst den Vertrauenshinweis oben.

---

## Entwicklung

```bash
pip install -r dev_requirements.txt
pip install -e .

python -m pytest tests/ -q          # the whole suite, headless (Qt offscreen)
```

Die statische Prüfung verwendet pyflakes (in `dev_requirements.txt`), und ein
sauberer Baum gibt überhaupt nichts aus:

```bash
python -m pyflakes frontengine/ exe/ tests/
```

Die Testsuite läuft vollständig außerhalb des Bildschirms und benötigt kein
Display, keine Soundkarte und keine Kamera; alles, was die Außenwelt berührt,
nimmt eine injizierbare Quelle, sodass es mit einer gefälschten getestet werden
kann.

- **Architektur** — [`architecture_explore.md`](../architecture_explore.md)
  kartiert jedes Modul, die Schichtung, den Overlay-Vertrag und die
  Erweiterungspunkte. Lesen Sie es, bevor Sie eine Seite oder ein Overlay
  hinzufügen: mehrere Dinge (die Registry der Steuerzentrale, sieben
  Sprachwörterbücher, sieben Dokumentationsbäume) müssen zusammen aktualisiert
  werden, und die Tests erzwingen das.
- **Mitwirken** — siehe [`CONTRIBUTING.md`](../CONTRIBUTING.md). Eine Funktion
  pro Pull Request, alle CI-Prüfungen grün.
- **Erstellen der ausführbaren Windows-Datei** — `python exe/build_exe.py`
  (Nuitka; fügen Sie `--onefile` für eine einzelne Datei hinzu).
  Standardmäßig wird auf allen CPU-Kernen kompiliert; `--jobs N` begrenzt die parallelen Jobs (weniger Speicher), `--jobs -N` lässt N Kerne frei. Jedes GitHub-Release enthält diesen Build auch fertig als `FrontEngine-<Version>-windows-x64.zip` (der Standalone-Ordner, ohne `steam_api64.dll`).
- **Dokumentation** — Sphinx-Quellen in `docs/`, veröffentlicht auf
  [Read the Docs](https://frontengine.readthedocs.io/en/latest/) in allen
  sieben Sprachen.

---

## Kontinuierliche Integration und Releases

Die Arbeit fließt `feature → dev → main`, und nur der letzte Schritt
veröffentlicht:

```
feat/xyz  ──PR──►  dev  ──PR──►  main
                    │              │
              CI, no release   CI + release
```

| Workflow | Auslöser | Zweck |
| --- | --- | --- |
| `CI` (`ci.yml`) | Push / PR nach `main` oder `dev`, manueller Dispatch oder aufgerufen von `Nightly` | Kompilieren, die Unit-Tests ausführen, dann ein Wheel aus *diesem Checkout* bauen, es installieren und die App starten — auf Python 3.11 / 3.12, Windows |
| `Nightly` (`nightly.yml`) | Täglicher Cron, manueller Dispatch | Ruft `CI` auf. Der Zeitplan liegt absichtlich hier: GitHub deaktiviert Workflows, die einen Cron enthalten, nach etwa 60 Tagen Inaktivität, und das würde sonst die PR-Prüfungen mit hinunterreißen |
| `Release` (`release.yml`) | Ein Pull Request **von `dev`** wird in `main` gemerged, oder manueller Dispatch | Erhöht die Version, committet sie zurück mit `[skip ci]`, tauscht `stable.toml` → `pyproject.toml`, baut sdist + wheel, lädt zu PyPI als `frontengine` hoch, erstellt ein GitHub-Release getaggt `v<version>` und führt `dev` per Fast-Forward nach |

Die Veröffentlichung geschieht **nur, wenn `dev` in `main` gemerged wird**.
Funktionen landen auf `dev`, ohne eine Version zu prägen, und ein Release ist
ein bewusster `dev → main`-Pull-Request. Ein irrtümlich auf `main` gerichteter
Feature-PR wird trotzdem gemerged, veröffentlicht aber nicht — die
Fehlerrichtung ist ein fehlendes Release, nicht ein ungewolltes.

Das Patch-Segment wird automatisch erhöht; für ein Minor- oder Major-Release
führen Sie *Actions → Release → Run workflow* aus und wählen Sie das Segment.
Dieser Weg führt auch eine fehlgeschlagene Veröffentlichung erneut aus, ohne
einen neuen Merge zu benötigen.

Versionen leben in zwei Dateien: `pyproject.toml` ist das Dev-Paket
(`frontengine_dev`) und `stable.toml` ist das veröffentlichte (`frontengine`).

Ein Repository-Secret ist erforderlich: `PYPI_API_TOKEN`, ein PyPI-Token, das
auf das Projekt `frontengine` beschränkt ist. Der Workflow verwendet `__token__`
als Twine-Benutzernamen, sodass nur das Token selbst gespeichert werden muss.

---

## Sicherheit

Bitte melden Sie Schwachstellen vertraulich. Die Richtlinie, die unterstützten Versionen und die Hinweise für Betreiber stehen in [SECURITY.md](../SECURITY.md).

## Lizenz

Siehe [`LICENSE`](../LICENSE). Community-Erwartungen finden Sie in
[`Contributor_Covenant_Code_of_Conduct.md`](../Contributor_Covenant_Code_of_Conduct.md).

Workshop-Manifeste sind versioniert und werden vor der Verwendung geprüft. Unbekannte Metadaten-JSON-Dateien gelten nicht als Presets. Preset-Pakete weisen unsichere Archivpfade, überschrittene Ressourcenlimits und kollidierende Mediendateinamen zurück.

Preset-Pakete enthalten nur die Medien, die eine Seite tatsächlich gewählt hat: die Video-, Bild-, GIF- und Tondateien, das Partikelbild, Bild, Skript und Ton des Haustiers sowie eine Webseite, die eine lokale Datei öffnet. Texte, Beschriftungen und alle anderen Felder bleiben genau so, wie sie geschrieben wurden, auch wenn sie eine Datei nennen. Ein Paket bleibt innerhalb von 4.096 Dateien und 256 MiB, damit es wieder importiert werden kann; ein größerer Export wird abgelehnt, und eine bereits vorhandene Zieldatei bleibt unverändert. Lädt man ein Preset mit leerem Medienfeld, wird die Datei dieser Seite entfernt. Der Bildschirmschoner startet auch von einer Bildseite, die nur einen Diashow-Ordner mit Bildern hat. Die Besprechungserkennung hebt ein selbst eingeschaltetes „Vor Aufnahme verbergen“ nie auf, und ihre Meldung sagt, wenn einige oder alle Overlays nicht verborgen werden konnten. Das Ausschalten der Zwischenablage-Aufzeichnung oder der Bildschirmzeit beendet das Sammeln sofort; lässt sich die Wahl nicht speichern, sagt eine Meldung, dass der nächste Start die alte Einstellung noch verwenden kann.

Presets → Workshop verwalten öffnet den Steam-Manager; Szene und Tier bieten ebenfalls Zugänge. Windows x64 benötigt einen online angemeldeten Steam-Client für App 2793470 und steam_api64.dll. Gespeicherte .fescene/Szenen-JSON und Preset-ZIP lassen sich mit PNG/JPEG-Vorschau unter 1 MB veröffentlichen. Sprite-Tierpakete werden nicht mehr veröffentlicht oder geladen; abonnierte erscheinen als nicht unterstützt. Neue Elemente sind standardmäßig privat; Updates prüfen den Eigentümer. Uploads zeigen Fortschritt und Vertragsstatus, speichern IDs für Wiederholungen und laufen bei verborgenem Fenster weiter. Unterbrochene Ergebnisse in Steam prüfen. Abonnements werden validiert und in getrennte Versionsordner kopiert; bei lokalen Änderungen kann die neue oder lokale Version gewählt werden. Laden füllt die Funktionsseite; dort die Wiedergabe starten. Presets benötigen einen neuen Namen. Offline-Ordnerimport bleibt verfügbar. Für Steam-Builds exe/build_exe.py mit --steam-runtime DLL_PFAD verwenden; die DLL liegt neben der EXE, auch mit --onefile. SDK und Entwicklungsdatei steam_appid.txt werden nicht mitgeliefert. Möbelpakete und Themen des Haustier-Zuhauses werden aus ihrem Paketordner veröffentlicht (kopiert werden nur `pack.json`, das Vorschaubild und die Möbelbilder), ein Bauplan aus seiner Datei, neu geschrieben aus seinen geprüften Teilen, sodass keine Haustiere, Namen, Münzen, Chats oder Einstellungen mitreisen; die Inhaltspakete, die ein Bauplan nutzt, stehen in seinem Manifest.

Windows-Installationen enthalten jetzt winrt-Windows.Media.Control für Titel und Interpret im Wiedergabe-Widget über SMTC; älteres winsdk bleibt eine Alternative. Ohne Mediensitzung bleibt das Ergebnis leer; die bisherige Anzeige des Audio-App-Namens bleibt erhalten.

EXE-Builds prüfen benötigte Abhängigkeiten und Versionen vor der Kompilierung; zuerst requirements.txt in der Build-Umgebung installieren.

Szene → Visueller Editor bietet Bild/GIF/Text-Ebenenliste und Vorschau, Gruppenziehen, Eckenskalierung, Position/Größe/Skalierung/Drehung/Reihenfolge/Deckkraft, Leinwandausrichtung, Layoutsperre, Sichtbarkeit, Duplizieren und 100 Undo/Redo-Schritte (Ctrl+Z/Ctrl+Y). Portable .fescene direkt exportieren; im Skript-Tab JSON bearbeiten und anwenden. Wiedergabe übernimmt explizite Größe, Skalierung, Drehung und Sichtbarkeit. Externes JSON beginnt eine neue Undo-Historie; vorhandene Felder bleiben erhalten.

Öffnen Sie Befehle über das Suchfeld oben in der Seitenleiste oder drücken Sie in FrontEngine Strg+K / Strg+Umschalt+P. Suchen Sie in der aktuellen Sprache, mit englischen Namen oder festen Befehlsnamen; Pfeiltasten wählen, Enter führt aus. Enthalten sind Seitennavigation, Aufnahme, Notizen, Bildschirmfilter, Workshop und bestehende globale Aktionen. Preset/Qualität akzeptieren einen Wert. Favoriten und die letzten 20 Befehle bleiben erhalten; Parameter und Suchtext werden nicht gespeichert.

Plugin-Namen ersetzen keine Einträge integrierter Seiten.

Geladene Plugin-Seiten erscheinen auch in der Befehlssuche. Ein Suchergebnis öffnet die vorhandene Seite und erhält ihre aktuellen Eingaben.

Ein exakt passender Name in der aktuellen Oberflächensprache steht vor Favoriten und zuletzt verwendeten Befehlen. Eine neue Suchanfrage wählt den besten Treffer. Werden bei unveränderter Anfrage Favoriten oder die Oberflächensprache geändert, bleiben der ausgewählte Befehl und sein Argument erhalten.

Einstellungen sind in Karten gegliedert: häufige Aktionen bleiben sichtbar, weitere Befehle stehen unter Weitere Aktionen. Zusätzliche Werkzeuge und Meldungen öffnen sich mit Details anzeigen. Im Szeneneditor steht die Zeichenfläche neben den Reitern Eigenschaften, Vorschau und Animation. Schmale Fenster umbrechen Felder und Steuerelemente; die untere Aktion bleibt sichtbar. Die Befehlssuche zeigt Favoritenstatus und Tastaturhinweise. Nach einem Fehler bleibt die Eingabe für einen neuen Versuch erhalten; ein Befehlswechsel löscht den vorherigen Parameter.

Text → Lokale TXT / JSON / CSV zeigt UTF-8-Dateien mit Feldwahl und 1–3600 Sekunden Intervall. JSON: /Schlüssel/Index (etwa /build/tasks); CSV: eindeutige Spaltennamen, Spalte zeilenweise. Leer zeigt die ganze Datei. Hintergrundlesen: ein Auftrag je Quelle, maximal 1 MiB und 65.536 Ausgabezeichen. Fehlende Dateien/Felder, Format-, Zugriffs- und Größenfehler werden angezeigt; Korrekturen stellen die Anzeige wieder her. Presets speichern Datei/Feld/Intervall. Portable Szenen kopieren die Datendatei; das Teilen gibt diesen Datenstand weiter.

Werkzeuge → Farbpalette sammelt aufeinanderfolgende Klicks, wenn Farben sammeln aktiv ist. Farben benennen/gruppieren, Hex bearbeiten, suchen, kopieren und entfernen; letzte Proben bleiben nutzbar. Bis zu 512 Farben und 50 verschiedene letzte Proben werden lokal gespeichert. Namen sind je Gruppe ohne Beachtung der Großschreibung eindeutig. CSS/JSON bewahren RGB; CSS-Namenskollisionen erhalten Nummern. Export ersetzt die Datei atomar. Die Befehlspalette öffnet auch die Farbpalette.

Palettenexporte lehnen reservierte Namen für Einstellungen, Zuhause, Sicherungen, temporäre Dateien und Sperrdateien sowie verknüpfte Zieldateien ab.

Vorlagen → Vorlagenversionen bewahrt je Vorlage bis zu 50 verschiedene Einstellungsschnappschüsse über Neustarts hinweg. Beim Speichern werden alte und neue Konfigurationen erfasst; gleiche Inhalte werden nicht doppelt gespeichert. Die Auswahl zeigt Feldänderungen gegenüber den aktuellen Seiteneinstellungen. Die Vorschau wendet diese Konfiguration auf die Steuerelemente an; Abbrechen, Escape oder Schließen stellt die ursprünglichen Einstellungen wieder her. Wiederherstellen wendet die Version an und speichert sie; bei Anwendungs- oder Speicherfehlern werden die Seiteneinstellungen zurückgesetzt. Schnappschüsse enthalten Medienpfade, keine Mediendateien; die Vorschau öffnet keine Overlays. Bestehende JSON-/ZIP-Vorlagen bleiben kompatibel. Der Verlauf liegt unter presets/.versions und bleibt beim Löschen einer Vorlage für die Wiederverwendung ihres Namens erhalten.

Tier → Tieridentitäten speichert für jedes mehrschichtige oder Puppet-Tier eine eigene UUID, einen Namen, Stimmung, Sättigung und Zuneigung. Zum Fortsetzen nach Neustart vor dem Erzeugen eine gespeicherte Identität wählen; Neues Tier beginnt neu. Nur die erste Identität übernimmt einmal die alten gemeinsamen Werte. Klonen kopiert aktuelle Werte in eine neue Identität; Füttern verändert andere Tiere nicht. Einzelne JSON-Spielstände lassen sich umbenennen, aktualisieren, exportieren und importieren; Import erzeugt immer eine neue Identität. Eine Identität darf nur einmal aktiv sein. Spielstände enthalten keine Asset-Dateien, Skripte oder Chatverläufe; portable Vorlagen enthalten keine lokalen IDs. Bis zu 256 Identitäten bleiben in den Benutzereinstellungen; Änderungen am Desktop-Tier werden gebündelt und beim Schließen gespeichert. Puppet-Füttern ändert nur gespeicherte Werte, keine Rigora-Bewegungen oder Größen.

Exportieren Sie Tier-Spielstände unter einem eigenen Dateinamen. Reservierte Namen für Einstellungen, Zuhause, Sicherungen, temporäre Dateien und Sperrdateien sowie verknüpfte Zieldateien werden beim Export abgelehnt.

Bild → Bilder vergleichen zeigt zwei Referenzen in einer gemeinsam zoombaren und verschiebbaren Ansicht: nebeneinander, transparent überlagert, mit verschiebbarer Trennlinie oder als absolute RGB-Differenz. Oben links oder mittig ohne Skalierung ausrichten, oder B proportional in A einpassen. Scrollen zoomt beide; der Regler steuert B-Deckkraft oder Trennlinie. Transparenz und Ränder werden auf Weiß verglichen; Schwarz bedeutet gleiche RGB-Werte. Animationen verwenden nur das erste Bild. Ein Hintergrundauftrag decodiert, richtet aus und berechnet Differenzen; nur die neueste Auswahl wird angewendet. Deckkraft/Trennlinie verwenden vorhandene Pixmaps. Grenzen: 64 MiB je Datei, 8.192 Pixel je Seite und 16.777.216 Pixel je Bild/ausgerichteter Fläche. Fehler erhalten das vorige Paar; Schließen leert Bilder und ignoriert späte Ergebnisse.

Einstellungen → Regeln ergänzt Priorität (-1000…1000), Abklingzeit (0…86400 ganze Sekunden), Bedingungsvorschau und Sitzungsverlauf. Ausgelöste Regeln laufen von niedriger zu höherer Priorität, bei Gleichstand in Tabellenreihenfolge; höhere Werte zuletzt. Eine monotone Uhr steuert die Abklingzeit: blockierte Übergänge werden verbraucht, und Ablauf führt bei weiterhin wahren Bedingungen nichts aus. Vorschau prüft ungespeicherte Zeilen ohne Aktionen oder Zustandsverbrauch. Die letzten 200 Belege enthalten Bedingungen, erfassten Kontext und Versand-/Ausführungs-/Fehler-/Abklingergebnisse nur im Speicher. Ungültige benannte Zeilen verhindern das Speichern. Bis zu 200 Regeln besitzen unabhängige Identitäten, auch bei gleichen Namen; nicht angezeigte Bedingungen bleiben beim Bearbeiten erhalten. Rückgemeldete Aktionsfehler werden protokolliert und stoppen spätere Regeln nicht.

Regeln können Szenen laden, abspielen oder stoppen und benannte Ebenen zeigen, ausblenden, verschieben oder ihre Deckkraft ändern. Zeile auswählen und Szene / Ebene wählen: JSON, .fescene oder .puppet durchsuchen, Hauptbildschirm/alle/Bildschirmindex und Editorebene wählen. Ein leerer Wiedergabepfad nutzt die aktuelle Editorszene. Dateien werden im Hintergrund gelesen; ein fehlgeschlagener Kandidat erhält die laufende Szene. Die letzte Szenenanforderung ersetzt ausstehende Vorgänger; folgende Ebenenaktionen warten darauf und scheitern mit ihr. Gesperrte oder fehlende Ebenen werden abgelehnt. Änderungen sind rückgängig machbar und aktualisieren die Wiedergabe; Deckkraft 0–100, Position ±100000. Stoppen bricht Anforderungen ab und schließt die Wiedergabe; Editorressourcen bleiben bis zum Ersetzen oder Programmende. Der Verlauf erfasst den tatsächlichen asynchronen Abschluss. In der Befehlspalette: Pfad oder {"path":"scene.fescene","screen":"primary"}, Ebenenschlüssel für zeigen/ausblenden, {"layer":"title","opacity":50} oder {"layer":"title","x":20,"y":30}.

Szene → Skript → Szenenvorlagen (auch in der Befehlspalette) bietet Arbeitsdesktop, Unterricht und Fokus mit übersetztem, bearbeitbarem Text. Layout ansehen, Hauptbildschirm oder Bildschirmnummer wählen und Anwenden und abspielen; Proportionen passen in dessen nutzbare logische Größe. Vorlagen enthalten alle Ressourcen. Fehlende Ressourcen werden mit Ebene/Feld/Pfad aufgeführt und verhindern Anwendung. Der Szenentransaktionsablauf ersetzt Editor und Wiedergabe; fehlgeschlagene Vorbereitung erhält die bisherige Szene. Text ändern, Medien ergänzen und als JSON oder portable .fescene exportieren. Schließen der Bibliothek bricht nur ihre ausstehende Anwendung ab. Fokus enthält bearbeitbare Erinnerungstexte; Zeitpläne und Timer bleiben eigene Werkzeuge.

Szene → Visueller Editor ergänzt Video, Web, Puppet und Audio zu Bild/GIF/Text. Live-Vorschau ausdrücklich aktivieren: bis zu acht Quellen, stumm bis zum Anhören, verborgen pausiert, bei Deaktivierung/Schließen freigegeben. Bilder sind auf 1280 Pixel je Seite begrenzt; Fehler werden angezeigt. Benannte Szenen komponieren Videobilder, die eigene Web-Oberfläche und Rigora-Offscreen-Puppet-Bilder mit allen visuellen Ebenen in z-Reihenfolge; Audio ist unsichtbar. Doppelklick bei Wiedergabe oder Interagieren im Editor öffnet dasselbe native Web/Puppet-Eingabefenster. Puppet braucht natives OpenGL und die optionale Laufzeit; Vorschau führt keine Haustierskripte aus, Szenentiere verwenden temporäre Werte. Einzelne Web/Video/Puppet-Fenster bleiben verfügbar. JSON/.fescene erhält alle unterstützten Typen und Medienreferenzen.

Werkzeuge → Bereichsaufzeichnung bietet GIF oder stummes AVI (Motion JPEG), 1–20 fps, Pause/Fortsetzen und Abbrechen. Status zeigt effektive Sekunden, angenommene Bilder und Auslassungen. Pausen zählen weder für Wiedergabe noch Dauergrenze; Stoppen während Pause ist möglich. AVI: bis zu einer Stunde, 72.000 Bilder und 2 GiB; GIF: 120 Sekunden/600 Bilder. Beide nutzen drei Bilder/64 MiB Hintergrundwarteschlange und atomare Ausgabe. AVI hält ein JPEG und schreibt den Index auf Datenträger; ausgelassene Intervalle wiederholen das letzte Bild. Encoder-, Größen- oder Schreibfehler und Abbruch bewahren ein bestehendes Ziel. Kein Audio.

Szene → Visueller Editor → Animationszeitleiste bearbeitet x/y/Deckkraft einer entsperrten Ebene mit Einblend-/Einschubvorlagen. Eindeutige aufsteigende Zeiten: 0–3600 Sekunden, bis 128 Bilder je Ebene; Deckkraft 0–100, Position ±100000, linear oder smooth. Leere Zellen lassen Kanäle unverändert. Anwenden ist rückgängig machbar; JSON/.fescene erhält Spuren. Vorschau scrubben, abspielen, pausieren, fortsetzen und wiederholen ohne temporäre Positionen zu speichern; vor Bearbeitung zurücksetzen. Wiedergabe hat eigene Steuerung und eine gemeinsame monotone Uhr für alle Bildschirme. Verbergen hält die Zeit an; ausdrückliche Pause bleibt bestehen. Medien pausieren mit Animation; Wiederholen steuert Animationsspuren. Szenenaktionen überblenden einen alten Snapshot 0,5 Sekunden, schließen alte Renderer sofort und beginnen die neue Uhr bei null. Alte Szenen bleiben kompatibel.

Szene → Unabhängige Szenenausgabe zeigt die Editorszene in 640×480, 1280×720 oder 1920×1080 Pixeln, unabhängig von Desktopposition, Überdeckung und DPI. Vorschau öffnet keine Kamera; ausdrücklich senden benötigt pyvirtualcam und kompatiblen Treiber. Öffnen/Senden/Schließen erfolgt auf einem Worker mit einem neuesten RGB-Wartebild; langsame Geräte überspringen Zwischenbilder. Ausgabe ohne Audio. IMAGE/GIF/TEXT und natives VIDEO/WEB/PUPPET folgen Ebenenreihenfolge; SOUND unsichtbar. Puppet benötigt optionale Laufzeit und natives OpenGL; Fehler werden angezeigt. Bis 256 Ebenen, acht native Quellen und insgesamt 16 Megapixel Raster. Stoppen, Escape, Dialog-/App-Schließen oder Szenenbearbeitung schließen Renderer und fordern Kameraschluss an; nach Änderungen neu starten. Leser schließen vor Freigabe von Szenenpaketen.

Werkzeuge → Letzte Aufnahme bearbeiten zeigt eine unabhängige Kopie mit Zuschnitt, Pfeilen, Nummern, Textfeldern und deckend schwarzer Schwärzung. Auf skalierter Vorschau ziehen; Koordinaten und Ausgabe bleiben Bildpixel. Rückgängig, Zurücksetzen und schreibgeschütztes Original sind verfügbar. Kopieren/PNG-Speichern/Anheften nutzt stets denselben abgeflachten Ausschnitt, auch bei Originalansicht. Schwärzungen werden zuletzt gezeichnet; PNG enthält keine Originale/versteckten Ebenen. Rohaufnahme bleibt separat im Speicher. Atomare PNG-Speicherung. Grenzen: 16 Megapixel, 1000 Markierungen, 2000 Zeichen/Text, 20 Undo-Zustände. Schließen/Ersetzen gibt das Dokument frei.

Präsentation → Tafel hat unabhängige editierbare Seiten, Zeichen/Auswahlmodus, Shift-Mehrfachauswahl, Strichbewegung/Löschen und insgesamt 20 Undo-Zustände. Mittlere Taste verschiebt, Rad zoomt; Auswahl/Bewegung in Canvas-Koordinaten, eigene Ansicht je Seite. Speichern/Öffnen nutzt versioniertes .fewhiteboard JSON mit Vektorstrichen/Ansichten zum Weiterbearbeiten. Ein Hintergrundworker validiert und liest/schreibt; Fehler erhalten Tafel/Datei. Seiten-PNG zeigt nur die gewählte Seite ohne Bedienelemente/Auswahl/Ansichtstransform, mit vollständigen Stifträndern. Grenzen: 50 Seiten, 2000 Striche/Seite, 100000 Punkte, acht MiB JSON; PNG 8192 Pixel/Seite, 16 Megapixel. Schließen/Escape bricht Schreiben ab und ignoriert späte Lesergebnisse. Beim Wechsel des Renderers bleiben die Whiteboard-Bedienelemente über der Zeichenfläche und gut lesbar.

Einstellungen → Bild-Zwischenablageverlauf ist separat optional und standardmäßig aus; Öffnen startet weder Überwachung noch Lesen. Anwenden aktiviert Aufnahme und optionale lokale SQLite-Sitzungsspeicherung. 10–200 Bilder, 8–128 MiB PNG-Nutzdaten; Favoriten schützen vor Verdrängung, zählen aber zu beiden Grenzen. Volle Favoriten melden Ablehnung. Je Bild 16 MP/acht MiB kodiert. Ein Worker komprimiert, erstellt Miniaturen und schreibt; nur neuestes wartendes Bild und zusammengefasste Ergebnisse, langsame Kompression überspringt Zwischenbilder. Favoriten/Löschen/Leeren, Original kopieren, Desktop anheften und Speicher-Referenztafel. Leeren entfernt auch Favoriten und Datenbankseiten; Speichern abschalten löscht Datenbank, aktuelle Speicherhistorie bleibt. clipboard-images.sqlite3 neben Einstellungen, Datenbank bis 132 MiB plus mögliche temporäre Journale. Kein Upload/automatisches OCR. Beenden trennt Überwachung und fordert asynchrone Bereinigung an.

Werkzeuge → Live-OCR zeigt Text neben einem festen Bereich. Anfangs manuell/lokal; explizite Automatik 5–60 Sekunden, Kopie sichtbarer/älterer Texte, zwanzig eindeutige erfolgreiche Speicherergebnisse. Gleich/leer dupliziert nicht. Vier Fenster, je ein Job, 16 MP/acht MiB kodierte Aufnahme, 20000 Zeichen; langsame Jobs überspringen Anfragen. Lokal ruft Cloud auch mit globaler Zustimmung nie auf. Expliziter Cloud-Fallback nutzt ScreenTextService Screenshot-Zustimmung/Zugangsdaten und separate Erlaubnisprüfung; keine automatischen Zustimmungsdialoge/Übersetzung/Textuploads. Jede Fallback-Aktualisierung kann Bereich senden. Überlappung blockiert Rückkopplung. Windows/X11: screen-lokales Qt; Mac: asynchrone native Einzelaufnahme, Stream danach gestoppt. Verbergen stoppt Capture/Timer; Schließen/Escape gibt Quellen/Verlauf frei und ignoriert späte Ergebnisse ohne Warten. Bereits gesendete API-Anfragen können enden. Batch-Cleanup erfasst Fenster; kein automatischer Capture-Neustart.

Einstellungen → Aufnahmeverlauf und Suche ist separat einzuschalten; Öffnen speichert/erkennt nichts. Nur explizite Bereichsaufnahmen aus Werkzeuge werden lokal im Worker erkannt, ohne Zwischenablage oder Cloud. Suche ohne Groß-/Kleinschreibung; OCR-Fehler behalten das Bild mit Grund im Tooltip. Datum genau YYYY-MM-DD in lokaler Zeitzone, leere Felder zeigen alles. Kopieren, Anheften, Referenztafel, Favoriten und Löschen. Optional capture-history.sqlite3 neben Einstellungen: 10–200 Bilder / 8–128 MiB PNG, 16 MP/acht MiB pro Bild, Datenbank bis 132 MiB plus Journale. Löschen entfernt Text, Leeren auch Favoriten, Speicherung abschalten entfernt Datei. Nur neueste wartende Aufnahme; Schließen verwirft Wartendes/Ergebnisse ohne auf aktive OCR zu warten.

Widgets → Aufgaben und Kalender bietet Häkchen, optionale lokale Fälligkeit und lokalen UTF-8-.ics-Import einzelner VEVENT/VTODO. Heute zeigt unvollständige undatierte/fällige/überfällige Aufgaben und überlappende Ereignisse; ganztägige/Mitternacht-Enden exklusiv. Bekannte IANA-TZID über Qt, UTC lokal angezeigt, flottierende Zeiten lokal, Datum bleibt Datum. DST: erste Wiederholung, Offset vor Lücke; DURATION-Tage bleiben nominal lokal. UID+RECURRENCE-ID aktualisiert, niedrigere SEQUENCE überschreibt nicht, Häkchen bleiben, CANCELLED entfernt. Faltung/TEXT-Escapes; keine Links/Alarme/Anhänge geöffnet. RRULE/RDATE/EXDATE/eigene unbekannte Zonen atomar abgelehnt, einzelne Vorkommen exportieren. tasks.json neben Einstellungen: 500 Einträge/vier MiB, Titel 1000/Beschreibung 2000 Zeichen, atomar mit Erhalt bei Fehlern. Import vier MiB/Zeile 8192 Zeichen, kein Netz/Sync/Alarm. Lazy Worker serialisiert Datei-I/O, Schluss stoppt Timer/späte Ergebnisse. Heute ist in Batch-Schließen/Verbergen registriert und startet nur explizit; Daten bleiben, Widget wird nicht automatisch wiederhergestellt.

Abbruchdatensätze zählen zur 500er-Grenze und verhindern Wiederherstellung durch alte Importe. Alles leeren fragt nach und entfernt Aufgaben, Termine und Abbruchdaten. Heute nutzt normale Qt-Softwarezeichnung, damit der Compositor die Bedienung nicht verdeckt.

Einstellungen → Materialbibliothek: Bilder/GIF, .puppet-Texturen und JSON/.fescene mit statischen Vorschauen, Tags, Suche ohne Groß-/Kleinschreibung und Favoriten. Kein Kopieren/Löschen/Ausführen, Vergessen nur Katalog. asset-library.json neben Einstellungen: 200 Einträge/ein MiB, 32 Tags à 40 Zeichen; Bilder 64 MiB/16 MP, Archive 256 MiB, Szenen 256 Ebenen. Szene statisch mit Medien-Platzhaltern, Puppet erste Textur. Verweise: aktuelle Szene, aktive lokale Presets, registrierte Szene-JSON (200 Presets/16 MiB); fehlende Pfade bleiben. Neu zuordnen prüft gleichen Typ und bestätigt genaue Verweise, aktuelle Szene rückgängig editierbar, lokale schreibbare Workspace-Szenen/Presets/Katalog repariert. Literaltext, unveränderliche Historie, Pakete, externe Szenen/Workshop schreibgeschützt; lokale Importkopien möglich. Geänderte Dateien brechen ab. 50 Dateien/16 MiB mit atomarem .asset-relink.json-Rollbackjournal; Wiederherstellung vor nächstem Job, Konflikte behalten Journal. OS-Sperre .asset-library.lock schützt parallele Instanzen. Lazy Worker dekodiert/scannt/schreibt, Schluss storniert ausstehende Reparatur und stellt unveränderten Szenenedit wieder her, späte Ergebnisse verworfen. Wiedergabe nach Pfadänderung neu starten.

Kontrollzentrum → Einem Fenster folgen wählt registriertes Top-Level-Overlay und sichtbares Windows-Ziel. Proportionalen Anfangsversatz bei Bewegen/Skalieren halten; Overlay logische Größe, native physische Position ohne Aktivierung/Größenanforderung, im Ziel-Arbeitsbereich geklemmt, 250-ms-Poll. Minimieren verbirgt, Wiederherstellen respektiert manuelles/globales Verbergen, Schließen/Verbergen/Identitätsverlust löst. Einzigartige rücknehmbare Fenstereigenschaft plus PID/Thread verhindert HWND-Wiederverwendung; UIPI/erhöhtes Ziel kann verweigern. Vor neuem Versatz lösen. Maximal 64 temporäre Bindungen ohne Sitzungswiederherstellung; Schließen/Alle schließen/Beenden entfernt Cookies und stoppt Timer. Nur geprüfter Windows-Adapter, andere Plattform mit Grund. Eigene Fenster auf einem 125%-Display geprüft; gemischte DPI über Monitore benötigt zweites Display.

Kontrollzentrum → Monitorprofile speichert/restauriert Hardwarekombinationen (20 Profile/200 Fenster/512 KiB lokale monitor-profiles.json). Proportionale Arbeitsbereichpositionen passen Auflösung/Primärmonitor/DPI an, logische Größen bleiben. Unbekannte Kombinationen holen Fenster auf den Hauptmonitor. Automatik separat opt-in, 500-ms-Bündelung neuer Overlays/Qt-Bildschirmereignisse, keine OS-Anzeigeänderungen. Mehrdeutige Hardware meldet Fehler; gleiche Art/Titel nicht gespeichert, aber rückholbar. Vollbild/Szenen/Zielfolger ausgenommen; keine neuen Overlays/Handle-Vermutung. Nur logische Qt-Koordinaten. Native Wiederherstellung auf einem Windows-125%-Monitor geprüft; reales An-/Abstecken, Primärwechsel und gemischte DPI brauchen weitere Hardware.

Statische Softwarekomposition behält ein Bild bis 16 MP; Inhalt/DPR, Transformation, Deckkraft, Reihenfolge, Clip, Größe/DPI invalidieren. Unveränderte Ebenen ohne Neuzeichnen, Animation/Video aktualisieren, GPU-Readback unverändert. Beenden/Alle schließen teilen registrierte Quellen: einmal schließen, Listen/Wallpaper zurücksetzen, Cleanup vor Szenenassets. Qt bleibt per nicht blockierendem Timer bis abgebrochene lokale Datei/Rasterjobs enden. Manifest-API v1 unterstützt; examples/plugins/clock zeigt QWidget mit overlay_widgets, optional release_overlay_resources/shutdown und get_state/set_state. Geladene Plugin-Presets nutzen plugin:<Seitenname> mit Transaktionsrollback und laden keinen Code. Beispiel nach plugins/ kopieren, aktivieren und Digest genehmigen; keine OS-Sandbox. Benchmark: py -m benchmarks.scene_composition --output build/scene-benchmark.json, optional vertrauenswürdige --baseline-file für exakte Pixel; docs/benchmarks/README.md beschreibt Daten/Ablauf.

Hilfe → Plattformfähigkeiten zeigt Voraussetzungen/letzte Fehler ohne Capture/Listener. Linux: pulseaudio-utils (parec) und PulseAudio/PipeWire-Pulse; Standard-Ausgabemonitor für Spektrum/Reaktion, Standardmikrofon für Lippensync. Anders als Windows-Peakmeter liest Linux echte Samples; erst aktivierte Abfrage startet eigenen Worker/Prozess, 2048 bereinigte Float-Samples im RAM, veraltete verworfen, keine Speicherung/Übertragung. Stop/Schließen/Exit beendet nur eigene Kinder ohne GUI-Join, Geräte/Server/Rechtefehler sichtbar. Linux-Fenstergeometrie/Layout/Topmost/Monitorwechsel via python-xlib (Linux installiert), EWMH/physischem XRandR; Deckkraft braucht Compositor. X11-pynput braucht DISPLAY/Zugriff. Native Wayland-Positionierung/fremde Fenster und desktopweite pynput-Eingabe fehlen auch mit Xwayland; UI erklärt, Profilbewegung verweigert. Keine globale Beobachtungsbehauptung für andere Wayland-Apps. Protokollabnahme nutzt isolierte X11/Wayland-Server/virtuelle Pulse-Geräte; physische Linux-Audio/Mehrmonitor- und Mac-Abnahme offen.

Ein Pegelmesser beendet seine eigene Aufnahme innerhalb von 1,25 Sekunden nach Ende der reaktiven Abfragen; eine neue aktivierte Abfrage kann sie neu starten.

Windows-Builds teilen --preset und --debug mit der Python-CLI. Für native Paketprüfung Rigora im Build-Umfeld installieren; Pillow-Decoder und installierte Rigora-Paketdaten werden aufgenommen. Lokale synthetische Fixtures: `py tests/integration/scene_build_fixtures.py FIXTURES --puppet SAMPLE.puppet` (PyAV zur Videoerzeugung). Auf nativem Desktop `FrontEngine.exe --verify-scene-build FIXTURES REPORT` mit neuem Berichtordner starten. Fester Test isoliert Einstellungen temporär, hält Vorschauen stumm und öffnet nur eigene Szenen-/Editorfenster. Prüft sieben Typen, altes/versioniertes JSON, Export/Neuladen, GIF-Animation, Webinteraktion, Undo/Redo, Pause/Fortsetzen und Freigabe; schreibt result.json und Vorschau-PNGs und beendet sich. Keine übergebenen Python-Skripte werden ausgeführt. Bericht und Exit-Code prüfen; fehlende Laufzeit/native Darstellung schlägt ausdrücklich fehl.

Wähle eine Identität auf der Haustierseite und öffne „Haustier anpassen“ oder nutze das Menü des Haustiers. Jede Identität speichert Größe (16–512), Tempo (1–20), Boden-/Wander-/Verfolgungsverhalten, Wandklettern, Sitzen auf Fenstern, Sprechblasen, Lautstärke (0–100), Ruhe beim Tippen, automatisches Ausruhen sowie Wurf- und Sozialverhalten separat. „Seitenvorgaben verwenden“ übernimmt die Darstellungs- und Verhaltenseinstellungen der Seite; Klonen und Import behalten individuelle Einstellungen. „Anwenden“ speichert atomar vor der Aktualisierung des aktiven Haustiers. „Abbrechen“ ändert nichts; wiederhergestellte Vorgaben gelten erst nach „Anwenden“. Bei Speicherfehlern oder Bearbeitungskonflikten bleibt der Entwurf erhalten. Puppet deaktiviert nicht unterstützte Steuerelemente und übernimmt bei Darstellung und Verhalten nur Größe, Sprechblasen und Ruhe beim Tippen. Native Garderobensteuerung und geschichtete Grafiken sind noch nicht fertig.

Tieridentitäten → Garderobe öffnet eine eigene animierte Vorschau installierter Figuren. Asset-Ordner installieren prüft layered-pet.json und kopiert Ressourcen nach pet-assets neben den lokalen Einstellungen. Kopf, Hals, Körper und Rücken, Aktionen und Blickrichtung sind wählbar; jede Identität speichert bis zu 20 Outfits. Ein angelegtes Teil ersetzt, was dieselben Plätze belegt, und nennt es; Abbrechen stellt es wieder her. Nur Teile für den aktuellen Körperbau werden angeboten, Teile ohne alle Animationen erscheinen deaktiviert. Anprobieren zeigt eine kurze Präsentation, und „Zum Vergleich anheften“ zeigt den aktuellen Look neben dem Entwurf. Ein Tier, das gezogen wird oder gerade interagiert, wechselt die Kleidung erst danach. Ein Tier, das noch keine Figur hat, wird gebeten, zuerst eine zu wählen. Anwenden speichert und aktualisiert das Tier auf dem Desktop; Abbrechen verwirft Änderungen seit dem letzten Anwenden. Fehlende Ressourcen bleiben referenziert und können nach Reparatur neu eingelesen werden. Puppet-Modelle nehmen keine mehrschichtige Kleidung an. Integrierte Figur hinzufügen zeichnet eine von sechs INKSIDE-Figuren (MOCHI, MOSS, PIP, BOLT, INK oder GILL) samt dreißig passenden Kleidungsstücken aus vierzehn Outfits und installiert sie im Hintergrund mit derselben Prüfung; Schließen der Garderobe bricht ab. Jede Figur bietet Augen-, Mund- und drei Körperteil-Varianten sowie umfärbbare Bereiche, und jedes Teil folgt allen Animationen. Teil- und Kleidungsnamen folgen der Oberflächensprache. Die eingebaute Garderobe hat neunzehn Outfits aus 43 Teilen, darunter Winterspaziergang, Küche, Party, Schultag und Strandtag; jedes Teil passt jedem eingebauten Körper. Wird die Garderobe für ein Haustier mit eingebauter Figur geöffnet, kommen die Kleider einer neueren FrontEngine-Version von selbst hinzu.

Eingebaute Figuren laufen, klettern und nehmen jede Pose aus ihren Ebenen ein, sodass Kleidung, geänderte Teile und Farben immer passen.

Desktop-Tiere zeichnen unabhängig von der Overlay-Darstellung immer über das normale Qt-Zeichnen: Ein Tier bewegt sein Fenster bei jedem Takt, und auf dem GPU-Pfad wechselten seine Animationsbilder während der Bewegung nicht mehr.

Tiere nehmen passende Haltungen ein: Im Arbeitsmodus sitzen sie, beim Wechsel in Ruhe läuft ein kurzer Einschlafclip, beim Verlassen ein Aufwachclip. Spielen, Ball, Apportieren und Fangen kosten etwas Energie; unter 20 Energie setzt sich ein untätiges Tier auch ohne automatische Ruhe, gehorcht aber weiter jedem Befehl. Landung nach Ablegen oder Werfen, das Fangen eines geworfenen Balls und Begegnungen mit anderen Tieren zeigen kurze Lande-, Fang- und Winkreaktionen, ohne Bewegung, Spielzeug oder Befehle zu unterbrechen. Figuren von Drittanbietern ohne diese Clips nutzen ihre Ruhe- oder Schlafanimation. Nach der Fellpflege streckt sich das Tier, und Tiere, die sich ständig begegnen, winken einander höchstens einmal pro Minute.

Beziehungen wachsen mit der Zuneigung in vier Stufen: Gerade kennengelernt, Vertraut (20), Eng verbunden (100) und Im Einklang (250). Die Stufe erscheint im Status. Jede Stufe hat eine eigene Begrüßung, eng verbundene Tiere winken, Tiere im Einklang springen vor Freude, und eine neue Stufe wird einmal gefeiert; nichts wird gesperrt oder geht verloren. Ein gespeichertes Tier begrüßt dich beim erneuten Aufrufen, und Schließen über sein eigenes Menü winkt zum Abschied, bevor das Fenster schließt. Puppet-Tiere unterscheiden Klick und Ziehen jetzt wie mehrschichtige Tiere: Ein Klick grüßt beim Loslassen, erst Bewegung über die Systemziehdistanz verschiebt das Fenster, ohne Belohnung.

Tier anpassen stellt außerdem Plaudern (Aus, Selten, Normal, Oft) für Sätze, die das Tier von selbst beginnt, und die Animationsstärke (Ruhig, Normal, Lebhaft) für Audiopuls und kurze Lande- und Fangreaktionen ein, getrennt von Sprechblasen und Lautstärke. Antworten auf deine Aktionen erscheinen auch bei ausgeschaltetem Plaudern. Puppet-Tiere wenden Plaudern auf geplante Skriptsätze an. Früher gespeicherte Darstellungen bleiben gültig und nutzen für beides Normal.

Die Interaktionsliste der Tierverwaltung bietet außerdem die Menübefehle des gewählten aktiven Tiers an: Foto, Status, Erinnerung, Chat bei angebundenem Chatdienst, Klonen und Schließen sowie jede Bewegung und jeden Ausdruck eines Puppet-Modells. Alles aus dem Rechtsklickmenü ist damit auch per Tastatur erreichbar.

Integrierte Figur verwenden auf der Tierseite installiert die gewählte INKSIDE-Figur samt Garderobe im Hintergrund und wählt sie als Quelle. Start erzeugt dann ein Haustier in dieser Figur: Es lässt sich in der Garderobe einkleiden und behält sein Outfit, wenn es die Figur schon trägt. Integriertes Puppet-Modell verwenden daneben erzeugt weiterhin die Rigora-Puppet-Version. Die Figur selbst wird zuerst installiert, sodass ein Haustier von einer Figurenkarte nach ein, zwei Sekunden erscheint; die Kleidung wird im Hintergrund fertig installiert, und der Kleiderschrank ergänzt beim Öffnen, was noch fehlt.

Integriertes Puppet-Modell verwenden auf der Tierseite zeichnet die gewählte INKSIDE-Figur im Hintergrund als Rigora-.puppet-Modell: geriggter Kopf, Arme, Schwanz und Körper, zehn Bewegungen, drei Ausdrücke und ein Tierskript, das Begleitaktionen darauf abbildet. Es wird unter pet-assets/puppets gespeichert und mit seinem Skript als Quelle gewählt, sodass Start es als Puppet-Tier erzeugt.

Bei mehreren Monitoren mit unterschiedlicher Skalierung behält ein Tier, das auf einen anderen Monitor gezogen oder dorthin zurückgeholt wird, seine Größe, bleibt in dessen Arbeitsbereich und läuft dort weiter. Fensterkanten auf skalierten Monitoren werden in denselben Koordinaten wie das Tier gemessen, sodass es genau auf Fenstern sitzt.

Die Garderobe zeigt Farbbereiche an, die Figur oder Kleidung deklarieren. Wähle einen Bereich und eine Farbe oder stelle die Originalfarbe wieder her. Nur markierte Maskenebenen werden eingefärbt; Konturen und andere Details bleiben erhalten. Farben werden vor dem Anwenden angezeigt und je Identität und Outfit gespeichert, auch beim Export/Import. Ohne deklarierte Bereiche bleiben Farbregler deaktiviert.

Scheitert das Speichern beim Schließen, bleiben Tier, aktueller Zustand und Wiederholungs-Timer erhalten. Alle schließen behält Tiere, die nicht geschlossen werden konnten; vor dem Beenden müssen ihre Daten gespeichert sein. Zuneigung steigt nicht über die unterstützte Speichergrenze, damit weitere Belohnungen das Profil nicht ungültig machen.

Begrüßungen und Fangspiel erfordern zwei sichtbare Tiere im Spielmodus, ohne laufende Interaktion, mit erlaubtem Sozialverhalten und ohne Tragen oder Tipppause. Nicht verfügbare Tiere werden aus Zielen und Rollen entfernt. Unter zwei geeigneten Tieren pausiert das Spiel und wird später fortgesetzt. Deaktivierte Sprechblasen unterdrücken nur den Text, nicht die sozialen Belohnungen.

Beim Start des Fokus-Timers wechseln sichtbare Tiere ohne laufende Interaktion in Arbeit, in Pausen in Ruhe. Stop stellt frühere Modi wieder her, sofern sie nicht manuell geändert wurden. Jede abgeschlossene Runde gibt geeigneten sichtbaren Begleitern einmal 3 Zuneigung und 5 Stimmung; vorzeitiger Stop oder Verbergen gibt keine Abschlussbelohnung. Arbeit/Ruhe unterdrückt spontane Gespräche. Der Timer nutzt monotone verstrichene Zeit statt Änderungen der Systemuhr.

Beim Fokusstart werden Tiere bei ausreichend Platz unten rechts im Arbeitsbereich ihres Bildschirms angeordnet. Beim Stop wird die alte Position nur ohne manuelle Bewegung oder Modusänderung wiederhergestellt.

Mehrschichtige Charaktere können Gesichts- und Körpervarianten anbieten. Die Garderobe zeigt eine Vorschau pro Tier; Anwenden speichert sie, Outfits behalten Charakter und Teile. Jede Variante muss alle Animationsbilder abdecken. Die fertigen Grafiken der sechs Charaktere fehlen noch.

Das Menü mehrschichtiger Tiere bietet Tierfoto: aktuelle Ansicht einfrieren oder eine vorhandene Ebenenpose wählen und als transparentes PNG speichern. Desktop und Sprechblasen werden nicht aufgenommen. Puppet-Fotos nutzen einen kompatiblen initialisierten Rigora-Renderer für transparente Standbilder ohne Desktop-Aufnahme. Die native GL-Abnahme steht noch aus.

Bei mehrschichtigen Tieren Sanft streicheln wählen und den Zeiger hin und her bewegen. Drei deutliche Streichelbewegungen starten eine Reaktion; Zittern zählt nicht. Ziehen und Sozialspiel pausieren. Wegbewegen, Verbergen, Moduswechsel oder Interaktion beenden bricht unfertiges Streicheln ab. Belohnungen erfordern Abschluss und Abklingzeit.

Mehrschichtige Tiere können einen Ball werfen und wegräumen. Ziehen und loslassen wirft erneut, Rechtsklick entfernt ihn. Das Tier holt den begrenzten Ball zum Start zurück; Abschluss gibt 1 Zuneigung mit 30 Sekunden aktiver Abklingzeit. Arbeit/Ruhe, andere Interaktionen, Verbergen, Tippruhe oder Zeitlimit brechen ohne Belohnung ab. Puppet-Tiere holen den Ball ebenfalls (siehe unten).

Bodentiere verlassen Fensterkanten zum Ballholen. Fensterplätze pausieren während des Spiels und werden danach wieder genutzt; die Rückkehr erfolgt am Boden nahe der ursprünglichen horizontalen Position.

Der Lichtpunkt ist ein kleiner ziehbarer Zielpunkt in begrenzter Nähe des Tiers. Bodentiere folgen am Boden. Nach Loslassen und Erreichen beginnt eine kurze Spielreaktion, belohnt erst nach Abschluss mit der bestehenden Abklingzeit. Rechtsklick oder Spielzeug weglegen beendet sie. Pro Tier ist nur ein Ball oder Lichtpunkt aktiv.

Klonen nutzt Figur/Modell, Aussehen, Einstellungen und Asset-Bibliothek des ursprünglichen Tiers, auch nach anderer Auswahl auf der Einstellungsseite. Der Klon erhält eine neue Identität; spätere Kleidungs- oder Teileänderungen betreffen das Original nicht. Puppet-Klone behalten Skript, Parameterwerte und aktive Ausdrücke.

Ein geeigneter Fokusabschluss fordert kurz celebrate an, danach folgt Ruhe. Geänderte Garderoben fordern outfit_show an. Die Reaktionen dauern zwei aktive Sekunden, geben keine Zusatzbelohnung und werden nicht gespeichert; manuelle Aktionen oder Modi unterbrechen sie. Fehlende Animationen nutzen idle. Fertige Grafiken und Puppet-Zuordnung stehen aus.

Aktive Identität wählen und Tier zurückholen bringt sie in den Arbeitsbereich des Zielbildschirms. Verborgene Tiere werden sichtbar, offene Interaktionen und Spielzeuge enden, die Physikgrenzen mehrschichtiger Tiere folgen dem Bildschirm. Aussehen und Pflegewerte bleiben erhalten. Inaktive Tiere zuerst starten, zu große zuerst verkleinern.

Puppet-Skripte können mit frontengine_actions Zustände auf vorhandene Bewegungen und Ausdrücke abbilden. Namen werden vor dem Start geprüft; fehlende Bindungen raten keine Animation. Abschluss gibt reaktionseigene Effekte frei und erhält manuelle Auswahl. Format: docs/formats/puppet-companion-actions.md. Native Sichtprüfung steht aus.

Nach der Wahl von Streicheln startet Puppet die Interaktion erst bei Hin-und-her-Bewegungen des Zeigers. Verlassen, Esc, Ausblenden, Moduswechsel oder Ruhe brechen sie ab. Ziehen ist dabei gesperrt. Die native Gestenprüfung steht aus.

Die Garderobe bietet sechs Stilfarben für den gewählten Farbbereich des Assets. Erst Vorschau, dann Anwenden; Abbrechen erhält das gespeicherte Aussehen. Freie Farbwahl und Zurücksetzen bleiben verfügbar.

Menüs mehrschichtiger und Puppet-Tiere bieten vier fiktive Leckerbissen ohne Dateiablage. Abschluss, Sättigungsgrenze und Wartezeit bleiben gemeinsam. Füttern beendet Streicheln ohne Belohnung für unvollständige Gesten; Spielzeug mehrschichtiger Tiere wird weggeräumt.

Jedes Tier kann einen beliebten und einen anderen unbeliebten Leckerbissen speichern. Nur die Stimmung nach dem Fressen ändert sich; Sättigung, Zuneigung und Wartezeit bleiben gleich. Änderungen gelten ab der nächsten Mahlzeit. Alte Profile sind neutral. food_like und food_dislike sind optionale Reaktionen; fertige Animationen stehen aus.

Mehrschichtige Tiere können mit Komm her einer nahen verschiebbaren Markierung folgen. Bodenmodus bleibt am Boden; freie Modi bewegen sich zweidimensional. Ankunft startet einen kurzen Gruß mit normaler Wartezeit. Rechtsklick oder Interaktion beenden bricht ab, ebenso Arbeit/Ruhe, Ausblenden, Füttern oder ein neues Spielzeug.

Der Identitätsbereich bietet eine Interaktionsauswahl und Ausführen für das gewählte aktive Tier. Per Tastatur sind Gruß, kurzes Streicheln, Pflege, Leckerbissen, Spiel/Arbeit/Ruhe und Abbruch möglich. Streicheln nutzt die gemeinsame Zeitregel ohne Zeigergesten. Verborgene oder inaktive Tiere werden nicht gestartet.

Beim Sprachwechsel in der geöffneten Garderobe werden die Optionen für keine Auswahl, fehlende Ressourcen und Standardwerte aktualisiert. Entwürfe für Farben, Teile und Outfitnamen sowie die Vorschauposition bleiben erhalten. Ressourcennamen bleiben im Original.

Für ein Tastaturziel wählen Sie Komm her in der Tierverwaltung und geben horizontale/vertikale Verschiebungen in logischen Pixeln ein. Negative Werte bedeuten links/oben. Das Ziel bleibt im nahen Arbeitsbereich; der Bodenmodus ignoriert vertikale Werte. Ausführen startet, Interaktion beenden bricht ab. Beschäftigte oder nicht unterstützte Tiere behalten ihre aktuelle Interaktion.

Puppet unterstützt Komm her über Menü oder Tastaturversatz im Manager. Das gesamte Tierfenster und die Markierung bleiben im Arbeitsbereich. Erreicht die Fenstermitte das Ziel für eine halbe Sekunde, startet der gemeinsame Gruß. Ziehen, Pflege, Moduswechsel, Ausblenden, Größen- oder Arbeitsbereichsänderungen und manuelle Modellbefehle brechen ab. Eine deklarierte walk-Reaktion wird verwendet; sonst bleibt die native Darstellung erhalten. Der Bewegungstimer läuft nur während des Rufs. Native GL-/Fokusprüfung steht aus.

Puppet kann über sein Menü einem ziehbaren Lichtpunkt folgen. Im Manager bieten mehrschichtige und Puppet-Tiere Lichtspiel mit Tastaturversatz. Nach einer halben Sekunde losgelassen in der Nähe beginnt das gemeinsame dreisekündige Spiel; Zuneigung gibt es erst nach Abschluss mit normaler Wartezeit. Ruf und Licht teilen ein Ziel. Spielzeug weglegen, Interaktion beenden, Pflege, Ziehen, Moduswechsel oder Ausblenden brechen ab.

Puppet-Tiere bieten Ball werfen ebenfalls im Menü an, und die Manager für mehrschichtige und Puppet-Tiere können für die gewählte Identität werfen. Ballphysik, erneutes Werfen per Ziehen, Entfernen per Rechtsklick, 1 Zuneigung und 30 Sekunden Abklingzeit sind mit mehrschichtigen Tieren gemeinsam; das Puppet-Fenster jagt den Ball, hebt ihn auf und trägt ihn zur ursprünglichen Mitte zurück, stets im Arbeitsbereich. Jeder neue Wurf startet ein neues Zeitlimit. Ball, Licht und Komm her teilen ein Ziel; ein neues ersetzt das alte. Pflege, Ziehen, Moduswechsel oder Ausblenden brechen ohne Belohnung ab. Eigene Apportier-Animation steht aus.

Die Modusauswahl in den Hauseinstellungen bleibt verfügbar, wenn der manuell gewählte Besprechungsmodus die Desktop-Leiste ausblendet. Rückgängig und Wiederholen haben für jeden Raum einen eigenen Verlauf. Fehlen Möbel oder passen sie nicht mehr, bleiben Anordnung und Verlauf für einen neuen Versuch erhalten. Esc beendet das Einrichten und das Zeichnen von Bereichen. Aufeinanderfolgende Fotos werden in getrennten Dateien gespeichert. Einmalige Lebensereignisse bleiben nach dem Verlassen des jüngsten Verlaufs vermerkt; bezahlte Arbeitsplatz-Upgrades bleiben bei vorübergehend fehlenden Möbelpaketen erhalten. Alte Spielstände können nur noch vorhandene Ereigniseinträge wiederherstellen.

Wenn selbstständige Arbeit wegen fehlender Materialien, eines fehlenden oder eines belegten Arbeitsplatzes nicht beginnen kann, zeigt die Bewohnerkarte den Grund auch während der stattdessen gewählten Freizeitaktivität. Sobald die Arbeit wieder beginnt, verschwindet der alte Grund.

Wird ein eingereihter Befehl bei der Ausführung wegen veränderter Bedingungen abgelehnt, zeigt die Bewohnerkarte den Grund während der Ersatzaktivität weiterhin an. Die nächste akzeptierte Aktivität entfernt ihn.

Ein eingereihter manueller Arbeitsauftrag meldet beim Start auch fehlende Materialien sowie fehlende oder belegte Arbeitsplätze. Der Grund erscheint auf der Bewohnerkarte. Nach Beheben des Problems kann der Auftrag erneut erteilt werden.

Wenn sich die Höhe der Liste ausstehender Aufgaben ändert, bleiben die Hausszene und ihre Werkzeugleiste in getrennten Zeilen.

Abgeschlossene Arbeit zeigt kurz ein Häkchen an der Arbeitsstation, auch nach der letzten Einheit eines Auftrags. Eine vor der Ereignisanzeige eingelagerte Station erhält keine Markierung.

Rucksack, Ziele, Links zu wartenden Aufgaben und die Navigation der Desktop-Leiste scrollen den gewählten Zuhause-Tab ins Blickfeld, auch wenn er bereits ausgewählt war. Auch unmittelbar nach dem ersten Öffnen der Heimseite wird der gewählte Inhalt durch die Navigation sichtbar.

Spielwünsche erfüllen sich nur, wenn das betreffende Haustier sein Spiel beendet. Ein Essenswunsch gilt nur für Tiere, die am selben Tisch essen, nicht für Zuschauer oder gemeinsame Spiele. Unterbrochenes Spielen gibt keine Wunschbelohnung; gespeicherte Wünsche und Wartezeiten bleiben erhalten.

Das verwaltete Zuhause und das Zuhause zum freien Einrichten behalten während der Sitzung getrennte Posteingänge und Ungelesen-Zähler. Beim Zurückwechseln werden die Nachrichten und ihr Lesestatus wiederhergestellt; ein fehlgeschlagener Wechsel behält den aktuellen Posteingang. Ein neues Zuhause beginnt mit einem leeren Verlauf.

Freies Einrichten behält Aktivitäten, Gegenstände und lokalen Fortschritt, ohne Münzen zu verdienen oder auszugeben. Preise, Belohnungen und Abschlussmeldungen berücksichtigen dies. Beim Laden älterer Spielstände für freies Einrichten wird der Münzstand auf null gesetzt; Gegenstände und Transaktionsverlauf bleiben erhalten. Verwaltete Zuhause behalten ihren Münzstand.

Der Geburtstag jedes Bewohners wird alle sieben Spieltage seit dem Einzug einmal gefeiert. Ein Tageswechsel oder das erneute Öffnen des Spielstands wiederholt weder die Stimmungsbelohnung noch die Postfachnachricht für denselben Jahrestag.

Die Namen sichtbarer Bewohner bleiben an beiden Rändern der Hausansicht und des Desktopstreifens innerhalb der Anzeige. Lange Namen werden mit Auslassungspunkten gekürzt; der Namenshintergrund folgt dem angezeigten Text.

Aktivitätsblasen bleiben an beiden Rändern innerhalb des Desktopstreifens; zu breiter Text wird mit Auslassungspunkten gekürzt. Blasen außerhalb des sichtbaren Bereichs werden verborgen. Fokus- und Besprechungsmodus blenden auch bereits sichtbare Blasen sofort aus.

Ein Schlafbefehl führt nach der Rückkehr in den Bereich mit dem eigenen Bett zum Ausruhen, auch bei noch hoher Energie. Stopp oder ein neuer Befehl bricht den Weg ab. Wird das Bett unterwegs eingelagert, ruht sich das Tier nach der Ankunft auf dem Boden aus.

Die Auswahl eines Bewohners in einem anderen Bereich wechselt die Hausübersicht zu dessen Bereich. Bei der Auswahl im aktuellen Bereich oder beim Aufheben der Auswahl bleibt die aktuelle Einrichtungsansicht erhalten.

Wenn das Speichern des Tierprofils beim Auszug fehlschlägt, bleibt der Bewohner ausgewählt. Sobald das Schreiben wieder möglich ist, können Sie den Auszug erneut versuchen. Wird der Einzug eines gespeicherten oder neuen Tiers abgelehnt, bleibt ebenfalls der bisherige Bewohner ausgewählt. Erst nach erfolgreichem Einzug wechselt die Auswahl zum neuen Bewohner.

Kann ein neues Tierprofil nicht gespeichert werden, zeigt das Zuhause einen Fehler an und fügt keinen Bewohner hinzu. Stellen Sie den Schreibzugriff wieder her und versuchen Sie es mit „Neues Tier“ erneut. Beim ersten Erstellen bleibt das leere Zuhause nutzbar; ein erneuter Versuch vergibt das Starterpaket nicht noch einmal.

Beim Wechsel der Oberflächensprache werden auch die Auswahltexte für Qualität, Messmodus, Texterfassung, Kamerarahmen und Spektrumstil aktualisiert. Die ausgewählten Werte bleiben erhalten; der Sprachwechsel wendet keine andere Werkzeugeinstellung an.

Beim Wechsel der Oberflächensprache werden auch die Optionen für Transformationswerkzeug, Achse, Koordinatenraum, Projektion und Lichttyp im 3D-Editor aktualisiert. Auswahlwerte, Szeneninhalt und Rückgängig-Verlauf bleiben unverändert.

Auch die Beschriftungen der Unterregister für Szenenskript und Medien folgen der Oberflächensprache. Das ausgewählte Register und seine Seite bleiben erhalten, ebenso Szeneninhalt und Rückgängig-Verlauf.

Beim Wechsel der Oberflächensprache werden die Zielmonitor-Optionen und der Platzhalter für zuletzt verwendete Dateien aktualisiert. Zielmonitore, Dateinamen, Pfade und Auswahlwerte bleiben unverändert. Dies gilt auch nach dem Neuladen der Dateiliste.

Die Beschriftungen für automatische Dauer und fehlendes übergeordnetes Objekt im 3D-Editor folgen der Oberflächensprache. Dauerwerte und Eltern-Kind-Beziehungen bleiben unverändert, auch nach dem Wechsel zu einem anderen Objekt und zurück.

Beim Hinzufügen einer integrierten Figur zeigt ein Fortschrittsbalken die Erstellung und geprüfte Installation der Figur und ihrer Kleidung an. Der Prozentsatz zählt abgeschlossene Schritte und schätzt keine Restzeit. Nach Erfolg oder Fehler wird der Balken ausgeblendet. Das Schließen der Garderobe bricht ausstehende Arbeit ab.

Rückmeldungen zu Tierinteraktionen stehen über „Interaktion ausführen“ und damit nahe am Tastaturfokus. In schmalen Fenstern werden Abschnittstitel und Detailschaltflächen umgebrochen. Identitäts- und Interaktionsfelder behalten eine lesbare Mindestbreite und stehen bei Bedarf unter ihren Beschriftungen. Auswahl, Werte und Befehle bleiben erhalten.

Die Felder zur Haustieranpassung stellen ihre sichtbaren Beschriftungen über die Qt-Barrierefreiheit bereit. Die Namen für bevorzugte und ungeliebte Leckerlis, Größe, Geschwindigkeit, Lautstärke, Verhalten, Gesprächigkeit und Animationsumfang folgen der Sprache der Oberfläche.

Die Felder für Garderobe und Haustierfotos stellen ihre sichtbaren Beschriftungen über die Qt-Barrierefreiheit bereit, einschließlich Kleidungsplätzen, gespeicherten Outfits, Pose und Posenzeit. Die Namen folgen der Oberflächensprache, ohne Entwurf oder Foto zu ändern.

Die Option „Aufgenommene Pose“ für Haustierfotos folgt der Oberflächensprache. Ausgewählte Pose, Posenzeit und Foto bleiben erhalten.

Wird das Fotofenster während der Wahl des Speicherorts geschlossen, wird der zurückgegebene Pfad ignoriert. Es wird kein neues Foto geschrieben und keine vorhandene Datei überschrieben. Geschlossene Fotofenster lehnen auch spätere Speicheranfragen ab.

Wird die Garderobe während der Ordner- oder Farbauswahl geschlossen, wird die zurückgegebene Auswahl verworfen. Es startet keine Installation und keine Farbe wird geändert. Weitere Auswahlaufrufe der geschlossenen Garderobe werden ebenfalls ignoriert.

Wird der Aufnahmeeditor während der Auswahl eines Speicherorts geschlossen, verwirft er den Pfad, ohne eine Datei zu erstellen oder zu überschreiben. Beim Schließen während der Texteingabe wird der zurückgegebene Text verworfen. Wird nur der Speicher- oder Textdialog abgebrochen, bleibt der Editor für einen weiteren Versuch verfügbar.

Wird die Medienbibliothek während der Datei- oder Ordnerauswahl geschlossen, verwirft sie die zurückgegebene Auswahl. Wird sie während der Bestätigung einer Neuverknüpfung geschlossen, übernimmt diese Bestätigung keine Änderungen. Wird nur die Auswahl oder Bestätigung abgebrochen, bleibt die Bibliothek für einen weiteren Versuch verfügbar.

Wird der Aufgabeneditor während der Kalenderauswahl oder der Bestätigung zum Leeren geschlossen, verwirft er die zurückgegebene Auswahl und behält gespeicherte Aufgaben bei. Wird nur die Auswahl oder Bestätigung abgebrochen, ist ein weiterer Versuch möglich. Nach dem erneuten Öffnen bleibt der Editor mit der gemeinsamen Aufgabenliste verbunden.

In der Farbpalette wechseln Tab und Umschalt+Tab zwischen der Tabelle und anderen Steuerelementen; Pfeiltasten wechseln zwischen Zellen. Wird die Palette während der Auswahl eines CSS- oder JSON-Exportpfads geschlossen, wird der Pfad verworfen, ohne Dateien zu erstellen oder zu überschreiben. Wird nur der Auswahldialog abgebrochen, ist ein weiterer Versuch möglich, auch nach erneutem Öffnen der Palette.

Werden die Fernsteuerungseinstellungen während der Auswahl eines Exportpfads für das öffentliche Zertifikat geschlossen, wird der Pfad verworfen. Dieser Export erstellt weder ein Zertifikat noch eine Ausgabedatei und überschreibt keine vorhandene Datei. Wird nur die Dateiauswahl abgebrochen, ist im geöffneten Einstellungsdialog ein weiterer Versuch möglich.

Im Workshop-Manager wechseln Tab und Umschalt+Tab zwischen den Feldern, auch im Beschreibungsfeld; Enter fügt dort einen Zeilenumbruch ein. Wird der Manager während der Auswahl einer Quelle oder eines Vorschaubilds geschlossen, wird die Auswahl verworfen. Wird er während der Eingabe eines Preset-Namens geschlossen, startet der Import nicht. Nach dem Abbrechen oder erneuten Öffnen können Sie es erneut versuchen. Bereits laufende Uploads werden nach dem Schließen fortgesetzt.

Wird die Szenenausgabe während der Auswahl einer Kamerahintergrundfarbe geschlossen, wird die Auswahl verworfen und die Vorschau gestoppt. Wird nur die Farbauswahl abgebrochen, bleiben die aktuelle Farbe und die laufende Vorschau erhalten. Öffnen Sie die Szenenausgabe erneut, um eine andere Farbe auszuwählen. Die Vorschau öffnet keine Kamera.

Wird der Bildvergleich während der Dateiauswahl geschlossen, wird die Auswahl verworfen. Beim erneuten Öffnen über die Bildseite entsteht ein neues Vergleichsfenster. Wird nur die Dateiauswahl abgebrochen, bleiben die aktuellen Bilder erhalten. Ein neues Bildpaar ersetzt sie erst nach erfolgreicher Dekodierung.

In Regeln wechselt Tab von der Tabelle zu den anderen Bedienelementen; Pfeiltasten wechseln zwischen Zellen. Wird der Szenenaktionseditor während der Dateiauswahl geschlossen, wird der Pfad verworfen. Wird das Regelfenster bei geöffnetem Zieleditor geschlossen, ändert dessen Ergebnis die Regel nicht. Abbrechen behält den bisherigen Wert; erneutes Öffnen erlaubt einen weiteren Versuch. Das Bestätigen des Ziels ändert den Entwurf. Erst das Bestätigen des Regelfensters speichert ihn.

Die Zustimmung zur Cloud-Verarbeitung von erkanntem Text und Screenshots bleibt getrennt. Wird das Quellfenster während der Rückfrage geschlossen, wird die Antwort verworfen: Es erfolgt weder eine Zustimmung noch ein erneuter Versuch. Wird dabei die Werkzeugseite geschlossen, bleibt der vorherige Text erhalten und kein Ergebnisfenster öffnet sich. Bei geöffneter Seite zeigt Nein das ursprüngliche Ergebnis; Ja wiederholt die ursprüngliche Anfrage einmal.

Im Bildschirmtext-Editor und in der Signage-Preset-Liste wechselt Tab zum nächsten Bedienelement und Umschalt+Tab zurück, ohne den Text zu ändern. Enter fügt weiterhin einen Zeilenumbruch ein. Kopieren, Wechselintervall, Schließen und Abbrechen sind per Tastatur erreichbar. Das Abbrechen der Signage-Einstellungen lässt die gespeicherten Werte unverändert.

Wenn die Signage-Einstellungen nicht gespeichert werden können, zeigt der Dialog den Fehler und behält Ihre Eingaben. Die bisherigen Einstellungen bleiben aktiv. Beheben Sie das Problem und bestätigen Sie erneut, oder brechen Sie ab, um die Änderungen zu verwerfen.

Das Ereignis „Abendessen mit Freunden“ tritt auf, wenn mindestens drei Bewohner im selben Bereich essen. Mahlzeiten in getrennten Bereichen zählen nicht als gemeinsames Treffen. Das Ereignis wird höchstens einmal pro Heimtag erfasst, auch nach dem Speichern und erneuten Öffnen.

Die Signage-Preset-Liste und das Wechselintervall verwenden ihre sichtbaren Beschriftungen als barrierefreie Namen. Diese folgen dem Sprachwechsel, ohne Ihre Einstellungen zu ändern.

Geplante Presets zeigen getrennte Beschriftungen für Stunde und Minute. Preset, Stunde, Minute sowie Leerlaufdauer und Quelle des Bildschirmschoners verwenden ihre sichtbaren Beschriftungen als barrierefreie Namen. Diese folgen dem Sprachwechsel, ohne die ausgewählten Werte zu ändern.

Schlägt das Speichern der Einstellungen für Bildschirmschoner oder geplante Presets fehl, zeigt der Dialog den Fehler an und behält Ihre Auswahl. Die bisherigen Einstellungen bleiben aktiv. Beheben Sie das Problem und bestätigen Sie erneut, um es noch einmal zu versuchen, oder brechen Sie ab, um die Änderungen zu verwerfen. Die Quellennamen des Bildschirmschoners folgen außerdem dem Sprachwechsel, ohne die gewählte Quelle zu ändern.

Beim Zeichnen auf dem Bildschirm bietet eine Leiste auf der Zeichnung selbst Stift, Textmarker, Radierer, Farben, Rückgängig, Löschen und Fertig; am linken Rand lässt sie sich verschieben. Auch Esc beendet, Strg+Z macht rückgängig. Die intelligente Pause hält FrontEngines eigene Vollbildebenen nicht mehr für ein Vollbildprogramm und lässt die gerade benutzten Werkzeuge stehen (Zeichnen, Whiteboard, Cursoreffekte, Tastenanzeige, Lupe, eingefrorener Bildschirm, Messen, Bereichsauswahl und Simulation des Farbensehens), sodass eine Zeichnung nicht mehr mittendrin verschwindet.

Die Simulation des Farbensehens flackert nicht mehr, und ihre Farben verschieben sich nicht. Unter Windows ist die Ebene von der Bildschirmaufnahme ausgenommen und folgt dem Bildschirm aus einem Hintergrundthread, wobei nur Geändertes neu gezeichnet wird; Bildschirmfotos und Freigaben zeigen sie daher nicht. Wo das nicht geht, ist sie ein Standbild vom Start oder von der letzten Änderung einer Einstellung.

Jeder Abschnitt der Werkzeugseite beginnt damit, wozu das Werkzeug dient. Messen, Text lesen und Bereichsaufzeichnung erklären zudem jeden Schritt, passend zu Modus, Aktion oder Format. Die Vollbildebene, die sie öffnen, sagt, was zu tun ist; Esc verlässt sie. Messen empfängt unter Windows nun seine Klicks, das Lineal zählt bei jeder Anzeigeskalierung echte Bildschirmpixel, und „Text lesen“ merkt sich Zielsprache und Frage getrennt.

Die Szenenseite hat unten auf jedem Reiter „Szene starten“ und „Szene stoppen“. Im 3D-Editor steht die Ansicht auf dunklem Grund mit Raster, sodass eine leere Szene und die Blickrichtung erkennbar sind; auf dem Desktop und in der Ausgabe erscheint das Raster nie. Eine leere Szene weist darauf hin, ein 3D-Objekt hinzuzufügen.

Das Fenster lässt sich einklappen. Die Schaltfläche oben in der Seitenleiste oder Strg+B klappt die Seitenleiste zu einer Symbolleiste ein; ein schmales Fenster klappt sie von selbst ein und beim Verbreitern wieder aus. Jeder Abschnitt klappt über seine Überschrift ein, und Seiten mit mehreren Abschnitten haben „Alle einklappen“ / „Alle ausklappen“; beides wird gemerkt. In einem niedrigen Fenster verzichtet der Seitenkopf auf den Untertitel. Das rechte Ende der Menüleiste nennt die Zahl der Overlays auf dem Bildschirm und blendet alle aus, wieder ein oder schließt sie; unter macOS, das die Menüs selbst anzeigt, steht das unter der Seite. Die Zeilen der Seitenleiste teilen sich die Fensterhöhe, sodass außer in einem sehr niedrigen Fenster alle Seiten ohne Scrollen zu sehen sind, und FrontEngine öffnet sich auf der Seite, auf der Sie es verlassen haben. Das Bild hinter dem Fenster ist das Desktopbild, auf diesem Computer gelesen und unscharf gezeichnet; *Einstellungen → Design → Hintergrund vom Desktopbild* schaltet das ab.

Haustier-Identitäten → Identität löschen entfernt ein gespeichertes Haustier nach Rückfrage endgültig; eines auf dem Bildschirm oder im Zuhause muss vorher weggeräumt werden oder ausziehen. Vom Desktop kommt ein Haustier mit der dort erworbenen Zuneigung ins Zuhause zurück. „Beim Tippen still halten“ gehört zu den Voreinstellungen, und eine für ein Haustier gewählte Figur kleidet kein anderes mehr ein.

Hintergrundordner dürfen Bilder, animierte GIF- oder WebP-Dateien und Videos (MP4, WebM, AVI) enthalten: Videos laufen ohne Ton in Schleife, pausieren, solange sie ausgeblendet sind, und was sich nicht anzeigen lässt, wird übersprungen.

Kamera → Aktualisieren listet Kameras auf, die seit dem Öffnen der Seite angeschlossen wurden. Lineal und Winkelmesser bleiben in Aufnahmen und Freigaben sichtbar; nur die Farbpipette ist davon ausgenommen.

Eine beschädigte user_setting.json verhindert den Start nicht mehr: FrontEngine läuft mit den Vorgaben und behält die alte Datei daneben als user_setting.damaged-<Zeit>.json. Exportierte Einstellungen enthalten keinen Zwischenablageverlauf, und importierte Notizen, Desktop-Haustiere und die Fensterposition überstehen den nötigen Neustart. Importierte Voreinstellungen ersetzen nie eine eigene, sie erhalten eine Nummer. Namen dürfen jede Sprache verwenden.
