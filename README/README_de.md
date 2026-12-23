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

**Legen Sie alles über Ihren Bildschirm, oder hinter alles andere.**

Ein Video in der Ecke, während Sie arbeiten. Eine Uhr, eine Notiz, das Wetter. Ein Haustier, das über Ihre Taskleiste
läuft und ein eigenes Zuhause hat. Schnee über dem Desktop, ein Filter, der die Augen schont, ein Stift, mit dem Sie beim
Präsentieren auf den Bildschirm zeichnen. FrontEngine behält alles im Blick, und Ihre Klicks erreichen weiterhin die
Fenster darunter.

[Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [Anleitung](https://frontengine.readthedocs.io/en/latest/docs/De/de_index.html)
 · [Video ansehen](https://youtu.be/fewogcb3b8Y)

![Das Fenster von FrontEngine](../image/FrontEngine.png)

## Inhalt

- [Installieren](#installieren)
- [Die ersten fünf Minuten](#die-ersten-fünf-minuten)
- [Was Sie damit tun können](#was-sie-damit-tun-können)
- [Tastenkürzel](#tastenkürzel)
- [Voreinstellungen und Automatik](#voreinstellungen-und-automatik)
- [Datenschutz](#datenschutz)
- [Windows, macOS und Linux](#windows-macos-und-linux)
- [Erweiterungen](#erweiterungen)
- [Für Entwickler](#für-entwickler)

## Installieren

| | |
| --- | --- |
| **Steam** | [FrontEngine auf Steam](https://store.steampowered.com/app/2793470/FrontEngine/), mit Workshop |
| **Windows, ohne Installation** | `FrontEngine-…-windows-x64.zip` von [Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases) laden, entpacken und `FrontEngine.exe` starten |
| **Python** | `pip install frontengine`, dann `frontengine` |

Sie brauchen Windows 10 oder 11, macOS ab 13 oder Linux. Windows ist die Hauptplattform;
[einige Funktionen gibt es nur dort](#windows-macos-und-linux).

Mit `pip` brauchen Sie Python ab 3.11. Python 3.14.0 bis 3.14.4 funktioniert nicht, weil Qt darauf abstürzen kann; nehmen
Sie 3.14.5 oder neuer. `frontengine --preset "Work"` startet mit einer gespeicherten Voreinstellung.

## Die ersten fünf Minuten

1. **Ziehen Sie eine Datei auf den kleinen Bildschirm** in der Mitte des Fensters. Ein Bild, ein Video oder ein GIF ist
   sofort auf dem echten Bildschirm, dort, wo Sie loslassen.
2. **Ordnen Sie es an.** Auf dem kleinen Bildschirm verschieben Sie es durch Ziehen und ändern an einer Ecke die Größe.
   Deckkraft, Lautstärke und Tempo stehen rechts. Der echte Bildschirm macht alles sofort mit.
3. **Räumen Sie auf.** *Alles schließen* steht oben rechts im Fenster. `Strg+Umschalt+F12` tut dasselbe von überall.

Ein Overlay kann den ganzen Bildschirm bedecken, auch das Fenster von FrontEngine. Wenn gar nichts mehr geht, **beendet
`F12` FrontEngine sofort**, unter Windows und, mit Ihrer Erlaubnis, auch unter macOS.

Sie suchen etwas? Drücken Sie `Strg+K` und tippen Sie ein, was Sie tun möchten.

## Was Sie damit tun können

### Etwas auf den Bildschirm bringen

- **[Videos](https://frontengine.readthedocs.io/en/latest/docs/De/video.html), [Bilder](https://frontengine.readthedocs.io/en/latest/docs/De/image.html) und [GIFs](https://frontengine.readthedocs.io/en/latest/docs/De/gif_and_webp.html)** mit beliebiger Deckkraft, auf einem
  Bildschirm oder auf allen, vor Ihren Fenstern oder dahinter. Ein Ordner voller Bilder wird zur Diashow.
- **[Webseiten](https://frontengine.readthedocs.io/en/latest/docs/De/web.html)**, etwa ein Chat oder ein Livestream. Mehrere Adressen können sich als Dashboard abwechseln.
- **[Text](https://frontengine.readthedocs.io/en/latest/docs/De/text.html)**: eine Notiz, eine Uhr, ein Countdown, das Wetter oder der Inhalt einer Datei, die ein anderes
  Programm aktuell hält.
- **[Klang](https://frontengine.readthedocs.io/en/latest/docs/De/sound.html)** im Hintergrund und **[Partikel](https://frontengine.readthedocs.io/en/latest/docs/De/particle.html)** wie Schnee oder Laub.
- **[Szenen](https://frontengine.readthedocs.io/en/latest/docs/De/scene.html)**, die all das verbinden. Ordnen Sie die Ebenen mit der Maus an, animieren Sie sie, fügen Sie
  3D-Modelle hinzu und speichern Sie das Ergebnis in einer Datei.
- **[Hintergrundbilder](https://frontengine.readthedocs.io/en/latest/docs/De/wallpaper.html)**, die von selbst wechseln, mit einem Ordner je Bildschirm, auf Wunsch im Takt
  der Musik.

### Ein Haustier halten

- **[Haustier auf dem Desktop](https://frontengine.readthedocs.io/en/latest/docs/De/pet.html)**: Wählen Sie eine von sechs Figuren. Sie läuft über die Taskleiste, klettert am
  Bildschirmrand hoch und setzt sich auf Ihre Fenster. Füttern und streicheln Sie sie, werfen Sie ihr einen Ball, ziehen
  Sie sie aus einem Schrank mit 43 Teilen an. Sie erinnert sich an Sie und wächst Ihnen mit der Zeit ans Herz.
- **[Haustier-Zuhause](https://frontengine.readthedocs.io/en/latest/docs/De/pet_home.html)**: ein kleines Haus, in dem Ihre Haustiere für sich leben. Sie schlafen, essen,
  kochen, spielen, schließen Freundschaften und arbeiten für Münzen. Sie richten die Zimmer ein, tapezieren sie, erfüllen Aufträge, schicken sie auf Reisen,
  empfangen Besuch und sehen die
  Jahreszeiten vorbeiziehen. Das Zuhause kann auch am unteren Rand Ihres Desktops stehen.

### Angenehmer arbeiten

- **[Fokus](https://frontengine.readthedocs.io/en/latest/docs/De/focus.html)**: alles außer dem benutzten Fenster abdunkeln oder verdecken, was ablenkt.
- **[Augenschonung](https://frontengine.readthedocs.io/en/latest/docs/De/screen_care.html)**: Farbfilter, ein Leselineal, Pausenerinnerungen und eine Vorschau, wie Farben bei
  einer Farbsehschwäche aussehen.
- **[Widgets](https://frontengine.readthedocs.io/en/latest/docs/De/widgets.html)**: Haftnotizen, eine Aufgabenliste mit Kalenderimport, ein Systemmonitor, ein Musikspektrum
  und der laufende Titel.

### Zeigen und aufnehmen

- **[Präsentieren](https://frontengine.readthedocs.io/en/latest/docs/De/presentation.html)**: auf den Bildschirm zeichnen, den Mauszeiger hervorheben, gedrückte Tasten zeigen,
  vergrößern, das Bild einfrieren oder ein endloses Whiteboard öffnen.
- **[Werkzeuge](https://frontengine.readthedocs.io/en/latest/docs/De/tools.html)**: Farben aufnehmen, Pixel und Winkel messen, Bereiche aufnehmen und beschriften, Text aus
  einem Bild kopieren, GIFs oder Videos aufzeichnen, ein anderes Fenster im Vordergrund halten oder einen Teil des
  Bildschirms als Webcam senden.

### Alles im Griff

Das **[Kontrollzentrum](https://frontengine.readthedocs.io/en/latest/docs/De/control_center.html)** listet alles auf, was auf dem Bildschirm ist. Jeder Eintrag lässt sich für
sich abschwächen, stummschalten, ausblenden oder schließen, oder alle zusammen. Ein Schalter senkt die Qualität von allem,
wenn es auf den Akku ankommt.

## Tastenkürzel

Sie wirken überall, egal welches Fenster vorn ist. Ändern können Sie sie unter
*Einstellungen → Tastenkürzel*.

| Tastenkürzel | Wirkung |
| --- | --- |
| `Strg+Umschalt+F12` | Alle Overlays schließen |
| `Strg+Umschalt+F11` / `F10` | Alle Overlays ausblenden / zeigen |
| `Strg+Umschalt+F9` | Alles stummschalten |
| `Strg+Umschalt+↑` / `↓` | Overlays deckender / durchsichtiger |
| `Strg+Umschalt+L` | Overlays nehmen die Maus an und lassen sich ziehen; nochmals drücken, um hindurchzuklicken |
| `Strg+Umschalt+→` | Nächste Seite des Web-Dashboards |
| `Strg+Umschalt+F8` | Diese Liste auf dem Bildschirm zeigen |
| `Strg+Umschalt+F7` | Bildschirm einfrieren oder freigeben |
| `Strg+Umschalt+F6` / `F5` / `F4` | Musik: Wiedergabe oder Pause / weiter / zurück |
| `Strg+Umschalt+F3` | Das vordere Fenster auf den nächsten Monitor schieben |
| `F12` | FrontEngine sofort beenden |

Im Fenster von FrontEngine durchsucht `Strg+K` alle Seiten und Befehle, `Strg+B` klappt die Seitenleiste ein.

Auch Ihr Telefon oder ein MIDI-Controller geht: siehe *Einstellungen → Fernsteuerung*.

## Voreinstellungen und Automatik

Eine **Voreinstellung** merkt sich unter einem Namen, wie jede Seite eingestellt ist und was auf dem Bildschirm ist. Laden Sie sie mit einem Klick, beim
Start oder zu einer Uhrzeit. Mit ihren Medien exportiert, zieht sie als eine Datei auf einen anderen Computer um.

FrontEngine kann auch von selbst handeln. All das steht auf der Seite *Einstellungen*:

- Overlays ausblenden, solange ein Spiel oder ein Film den Bildschirm füllt oder der Akku läuft
- eine Voreinstellung anwenden, wenn ein Programm nach vorn kommt
- eigene Regeln ausführen, etwa „werktags von 9 bis 17 Uhr, wenn der Browser vorn ist, *Work* laden“
- ein Overlay als Bildschirmschoner zeigen, wenn Sie weg sind
- auf einem dauerhaft laufenden Bildschirm mehrere Voreinstellungen abwechseln
- Sie an etwas erinnern, alle paar Minuten oder zu einer Uhrzeit

[Alles über Voreinstellungen und Einstellungen](https://frontengine.readthedocs.io/en/latest/docs/De/presets.html)

## Sprachen

English, 繁體中文, 简体中文, Deutsch, Русский, Français und Italiano. Umschalten unter
*Einstellungen → Sprache*; es wirkt sofort, und nichts Geöffnetes wird geschlossen.

## Datenschutz

Alles bleibt auf Ihrem Computer, mit vier Ausnahmen. Jede ist aus, bis Sie sie benutzen.

| Funktion | Was wohin geht |
| --- | --- |
| **Text lesen**, nur beim Übersetzen, Fragen oder wenn die Erkennung auf Ihrem Computer scheitert | Der gewählte Text oder das Bild, an Anthropic, nach Ihrer Zustimmung und mit Ihrem eigenen API-Schlüssel |
| **Mit dem Haustier plaudern** | Was Sie ihm schreiben, an Anthropic, mit Ihrem eigenen API-Schlüssel |
| **Wetter** | Der eingetippte Ort, an Open-Meteo |
| **Fernbedienung per Telefon** | Nichts verlässt Ihr Heimnetz. Die Verbindung ist verschlüsselt, der Link jedes Mal ein anderer |

- Der API-Schlüssel wird aus der Umgebungsvariable `ANTHROPIC_API_KEY` gelesen und nie gespeichert.
- Was auf Klang reagiert, liest nur die Lautstärke. Nur das Spektrum sieht den Klang selbst, im Arbeitsspeicher;
  aufgezeichnet wird nichts.
- **Sie teilen Ihren Bildschirm?** FrontEngine kann Ihre Overlays von selbst aus dem Bild heraushalten, das andere sehen,
  solange ein Besprechungsprogramm offen ist. Einrichten unter
  *Einstellungen → Privatsphäre beim Bildschirmteilen* (Windows). Das hält das Bild aufgeräumt; gegen jemanden, der es darauf
  anlegt, schützt es nicht.

## Windows, macOS und Linux

Was hier nicht steht, funktioniert auf allen dreien.

| Funktion | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| Auf Klang reagieren, Spektrum, Mikrofon | ✅ | mit Zusatz | mit PulseAudio |
| Andere Fenster verschieben und anordnen | ✅ | mit Zusatz | X11 |
| Ein anderes Fenster vorn halten, seine Deckkraft ändern | ✅ | — | X11 |
| Lebende Kopie eines anderen Fensters | ✅ | mit Zusatz | — |
| Haustier sitzt auf anderen Fenstern | ✅ | mit Zusatz | mit `wmctrl` |
| Medientasten, MIDI-Controller, `F12` zum Beenden | ✅ | mit Zusatz | — |
| Laufender Titel | ✅ | — | — |
| Overlays beim Bildschirmteilen verbergen | ✅ | — | — |
| Auf einem virtuellen Desktop bleiben | ✅ | — | — |

- **macOS**: `pip install "frontengine[macos]"` ergänzt diese Funktionen. macOS fragt dann, ob Bildschirmaufnahme, Mikrofon
  und Steuerung des Computers erlaubt sind. Auf einem Mac wurden sie noch nicht getestet.
- **Linux**: Klang braucht `parec` (Paket `pulseaudio-utils`) und läuft auch mit PipeWire. Unter Wayland darf ein Programm
  keine fremden Fenster verschieben; nehmen Sie dafür eine X11-Sitzung.
- *Hilfe → Plattformfähigkeiten* zeigt, was auf Ihrem Computer geht und warum etwas nicht geht.

## Erweiterungen

- **Steam Workshop**: Voreinstellungen, Szenen sowie Möbel, Themen und Baupläne für das Haustier-Zuhause. Holen oder selbst
  veröffentlichen unter *Voreinstellungen → Workshop verwalten*.
- **Möbelpakete** für das Haustier-Zuhause sind einfache Ordner mit Bildern. [So entsteht eines](https://frontengine.readthedocs.io/en/latest/docs/De/pet_home.html)
- **Plugins** bringen eigene Seiten mit. Ein Plugin ist Python-Code mit denselben Rechten wie FrontEngine; installieren Sie
  nur, was Sie für vertrauenswürdig halten. Das Laden ist aus, bis Sie es einschalten, und jedes Plugin geben Sie einmal
  frei.
- **Puppet-Haustiere** (`.puppet`) brauchen die Rigora-Laufzeit, die noch nicht veröffentlicht ist.
  [Dateiformate](../docs/formats/interoperability.md)

## Für Entwickler

```bash
pip install -r dev_requirements.txt
pip install -e .
python -m pytest tests/ -q                       # läuft ohne Bildschirm
python -m pyflakes frontengine/ exe/ tests/      # gibt nichts aus, wenn alles stimmt
```

- [Entwicklungsleitfaden](../docs/development.md): das Windows-Programm bauen, Prüfungen an einem echten Bildschirm,
  Seiten in andere Anwendungen einbetten, Veröffentlichungen
- [Architektur](../architecture_explore.md): jedes Modul und was wovon abhängt
- [Mitmachen](../CONTRIBUTING.md): von `dev` abzweigen, eine Funktion je Pull Request

Sie haben ein Sicherheitsproblem gefunden? Bitte melden Sie es vertraulich: [SECURITY.md](../SECURITY.md).

## Lizenz

[MIT](../LICENSE). Bitte lesen Sie auch den [Verhaltenskodex](../Contributor_Covenant_Code_of_Conduct.md).
