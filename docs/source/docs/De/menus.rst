Voreinstellungen und Einstellungen
----------------------------------

Menü Funktionen

**Funktionen**, das erste Menü, enthält alle Werkzeuge nach Zweck gruppiert (Medien, Szenen und Hintergrund, Widgets, Fokus und Augenschutz, Präsentieren, Aufnahme, Haustiere, Automatisierung, Inhalte und Workshop, Overlay-Steuerung, Einstellungen und Hilfe) sowie *Funktionen suchen* (Strg+K), *Angeheftet* und *Zuletzt verwendet*. Die Einträge öffnen dieselben Seiten und führen dieselben Befehle aus wie bisher, daher funktionieren Tastenkürzel, Voreinstellungen, Regeln, die Handy-Fernbedienung und MIDI weiter; die Menüs Voreinstellungen, Einstellungen, Sprache und Hilfe erscheinen unverändert darin. Gruppen in der Seitenleiste klappen mit einem Klick auf ihre Überschrift zu und bleiben zu. Das Tray-Menü bietet *Haustier-Zuhause öffnen*. Jede Seite hat in der Seitenleiste ein Symbol; das Suchfeld oben (Strg+K) öffnet die Befehle. Die Menüleiste hat vier Menüs: Funktionen, Voreinstellungen, Einstellungen (die Sprache steht ganz oben) und Hilfe (mit der Online-Dokumentation). Auf einem breiten Fenster bleiben die Karten der Einstellungsseiten in einer zentrierten Spalte; das Haustier-Zuhause und der Szeneneditor nutzen die volle Breite.

Menü „Voreinstellungen“

* Voreinstellung speichern… - alle Seiteneinstellungen unter einem Namen.
* Voreinstellung laden… - zurückholen.
* Voreinstellung löschen…
* Exportieren… / Importieren… - als json-Datei zwischen Rechnern bewegen.
* Paket exportieren (+Medien) / importieren (+Medien) - dasselbe, aber mit den
  Bildern, Videos und Tönen darin, als zip.
* Als Start-Voreinstellung festlegen… - beim Start von FrontEngine anwenden.
* Workshop-Inhalte importieren… - auf Steam abonnierte Voreinstellungen installieren.

Menü „Einstellungen“

Jede Einstellung steht auch auf der Seite **Einstellungen** in der Seitenleiste, direkt unter dem
Kontrollzentrum: dieselben Einträge in denselben Gruppen - Darstellung, Start, Automatik,
Tastenkürzel und Fernsteuerung, Privatsphäre und Daten, Erweitert -, jeder mit einer Zeile dazu, was
er tut und ob er an ist. *Alle Einstellungen …* im Menü öffnet sie, und die Befehle (Strg+K) finden
jede Einstellung beim Namen. Im Menü sind die Gruppen Untermenüs, Sprache und Design stehen darüber.

* Sprache - der erste Eintrag: sieben Sprachen, sofort gewechselt; die aktuelle trägt den Haken.
* Tastenkürzel… - global für alle ausblenden, anzeigen, schließen,
  stummschalten, Deckkraft hoch und runter, nächste Dashboard-Seite, sperren,
  Bildschirm einfrieren, die Kürzelliste sowie Medien abspielen/pausieren,
  nächster und vorheriger Titel sowie das Verschieben des Vordergrundfensters
  auf den nächsten Bildschirm unter Beibehaltung seiner Proportionen.
* Design - wie das System, hell oder dunkel. Das Fenster ist geschichtetes Glas über einer unscharfen Kopie des Desktopbilds oder, wenn „Hintergrund vom Desktopbild“ im selben Menü aus ist, über einem eingebauten Bild; die Haustierseiten und ihre Dialoge haben einen warmen Ton und die runde Schrift jf open huninn (vereinfachtes Chinesisch behält die Systemschrift).
* Tag-/Nacht-Design nach Zeitplan - tagsüber hell, nachts dunkel.
* Mit dem System starten - FrontEngine bei der Anmeldung starten.
* Letzte Sitzung wiederherstellen - jede Seite behält ihre letzten Einstellungen; Overlays werden nicht neu gestartet.
* Plugins laden (fortgeschritten) - Plugins sind Python und laufen mit
  denselben Rechten wie FrontEngine; installieren Sie nur, was Sie kennen.
* Intelligente Pause… - Overlays wegräumen, solange eine Vollbild-Anwendung
  läuft, im Akkubetrieb, oder wenn genannte Anwendungen im Vordergrund sind.
* Bildschirm wach halten - verhindert, dass der Bildschirm schlafen geht, solange
  etwas zu sehen ist. Wird beim Ausschalten und beim Beenden freigegeben, sodass
  wieder die eigenen Energieeinstellungen gelten.
* App-Profile… - eine Voreinstellung anwenden, sobald eine bestimmte Anwendung
  nach vorn kommt.
* Erinnerungen… - eine Meldung alle so viele Minuten oder zu einer Uhrzeit.
* Regeln… - „wenn diese Bedingungen gelten, tu das“. Wochentag, Zeitfenster und
  das Programm im Vordergrund lassen sich kombinieren; als Aktion eine
  Voreinstellung anwenden, die Overlays aus- oder einblenden, schließen oder die
  Qualität setzen. Eine leere Bedingung heißt „beliebig“, und eine Regel läuft
  einmal, wenn ihre Bedingungen zu gelten beginnen, nicht laufend.
* Bildschirmschoner… - nach so vielen Minuten ohne Maus und Tastatur das Overlay
  einer gewählten Seite anzeigen; eine Mausbewegung nimmt es wieder weg. Es nutzt
  die Seite so, wie sie eingerichtet ist, und schließt nur, was es selbst geöffnet
  hat - was Sie laufen ließen, ist bei Ihrer Rückkehr noch da.
* Geplante Voreinstellung… - eine Voreinstellung zu einer Uhrzeit an den gewählten
  Tagen anwenden. Ohne angehakten Tag täglich. Sie löst beim Überschreiten der
  Uhrzeit aus; ein späterer Start holt sie nicht nach.
* Anzeigetafel-Modus… - eine Liste von Voreinstellungen auf Zeit durchwechseln,
  für einen Rechner, der als Anzeige läuft. Das Hauptfenster kann dabei in die
  Taskleiste - aber nur, wenn es eine gibt, die es zurückholen kann.
* Telefonsteuerung: Einstellungen → Fernsteuerung verwendet ausschließlich HTTPS, ein bei jedem Start neues Token und eine feste Aktionsliste. Das Telefon vertraut dem selbstsignierten Zertifikat nicht automatisch. Exportieren Sie das öffentliche Zertifikat und vergleichen Sie den angezeigten SHA-256-Fingerabdruck, bevor Sie es in den Telefon-/Browsereinstellungen importieren oder ihm vertrauen. Der private Schlüssel bleibt im Benutzerdatenordner. IP-Änderung, Ablauf oder Neuerstellung können ein neues Zertifikat erfordern. Ein TLS-Startfehler führt nicht zu HTTP.
* Privatsphäre beim Bildschirmteilen… - Overlays vor einer Bildschirmaufnahme
  verbergen, solange eine Meeting-Anwendung offen ist. Verglichen wird mit
  Fenstertiteln, damit auch ein Meeting im Browser-Tab erkannt wird. Nur unter
  Windows.
* Bildschirmzeit… - wie lange Sie in welcher Anwendung sind. Bleibt auf diesem
  Rechner und wird nirgendwohin gesendet.
* Verlauf der Zwischenablage… - was zuletzt kopiert wurde, durchsuchbar, mit
  Anheften. Bleibt nur im Arbeitsspeicher, sofern Sie nichts anderes verlangen,
  denn in Zwischenablagen stehen oft Passwörter.
* Einstellungen exportieren… / importieren…

Menü „Hilfe“

* **Bedienung …** - eine kurze Anleitung in der Anwendung: Ihr erstes Overlay,
  die Einstellungen, die jede Seite teilt, und wie der Bildschirm wieder frei wird.
* **Tastenkürzel-Liste…** - die globalen Tastenkürzel so, wie sie tatsächlich
  belegt sind, über dem Bildschirm. Neu belegen ändert auch diese Liste. Erneut
  das Kürzel drücken oder Escape blendet sie aus.
* **Online-Dokumentation** - öffnet diese Seiten im Browser.
* Fehler-Tracker, und der Hinweis, dass F12 FrontEngine sofort beendet.

Plugins: Aktiviertes Laden ist noch keine Freigabe. plugin.json oder eine Begleitdatei für ein einzelnes Plugin deklariert Version, Identität, Einstiegspunkt und Fähigkeiten. Zustimmung wird vor Python-Import geprüft und an die Inhaltsprüfsumme gebunden. Geänderter Code oder geänderte Deklarationen erfordern neue Zustimmung; alte Plugins benötigen ausdrückliches volles Vertrauen. Einstellungen → Plugin-Freigaben widerrufen löscht gespeicherte Freigaben; laufenden Code entlädt erst ein Neustart. Python-Plugins haben weiterhin alle Anwendungsrechte; Deklaration und Zustimmung sind keine Betriebssystem-Sandbox.

Darstellung: Einstellungen → Overlay-Darstellung bietet Automatisch, GPU oder Software und zeigt den tatsächlich verwendeten Dienst. Der GPU-Compositor verwendet OpenGL-Texturen, Shader und Framebuffer für Reihenfolge, Transformation, Deckkraft und Ausschnitt; bei Initialisierungsfehler wird mit Begründung auf Software zurückgefallen. QPainter-Inhalte können weiter auf der CPU rasterisiert und hochgeladen werden; Web-/Video-/native Widgets können eigene Fenster verwenden. Aufnahme kann GPU-Bilder zur CPU zurücklesen. Das verspricht weder kopierfreie Aufnahme noch gemessene Leistungsgewinne. GPU-Szenenkomposition umfasst derzeit IMAGE, GIF und TEXT; Puppet-Darstellung verwendet ein eigenes Rigora-Fenster. Beim Neuzeichnen von Overlays wird der Compositor erst aktualisiert, nachdem das übergeordnete Fenster fertig gezeichnet wurde. Das gilt auch beim Wechsel des Backends oder Monitors. Automatisch zeichnet durchsichtige Overlays mit normalem Qt-Zeichnen: Ihr Inhalt wird ohnehin auf der CPU gerastert, und bei manchen Grafiktreibern wurde der transparente Bereich eines GPU-komponierten Fensters schwarz, sodass der ganze Bildschirm dunkel wurde. Nur GPU oder ein deckender Chroma-Key-Hintergrund nutzt dort den GPU-Compositor; Augenschutz, das Abdunkeln im Fokusmodus, die Präsentationsebenen (Tastenanzeige, Cursoreffekte, Zeichnen) und das Whiteboard zeichnen immer mit Qt. Partikel und 3D-Desktopszenen prüfen, ob ihre OpenGL-Oberfläche die Transparenz behält: Wenn nicht, stoppen die Partikel und die Partikelseite nennt den Grund, und eine 3D-Szene startet nicht und meldet den Grund.

:doc:`runtime_interoperability`

Einstellungen → macOS-Berechtigungen und Fähigkeiten zeigt jede Funktion als verfügbar, nicht verfügbar oder nicht unterstützt, mit Berechtigungs- oder Installationsgrund.

Öffnen Sie Befehle über das Suchfeld oben in der Seitenleiste oder drücken Sie in FrontEngine Strg+K / Strg+Umschalt+P. Suchen Sie in der aktuellen Sprache, mit englischen Namen oder festen Befehlsnamen; Pfeiltasten wählen, Enter führt aus. Enthalten sind Seitennavigation, Aufnahme, Notizen, Bildschirmfilter, Workshop und bestehende globale Aktionen. Preset/Qualität akzeptieren einen Wert. Favoriten und die letzten 20 Befehle bleiben erhalten; Parameter und Suchtext werden nicht gespeichert.

Plugin-Namen ersetzen keine Einträge integrierter Seiten.

Geladene Plugin-Seiten erscheinen auch in der Befehlssuche. Ein Suchergebnis öffnet die vorhandene Seite und erhält ihre aktuellen Eingaben.

Ein exakt passender Name in der aktuellen Oberflächensprache steht vor Favoriten und zuletzt verwendeten Befehlen. Eine neue Suchanfrage wählt den besten Treffer. Werden bei unveränderter Anfrage Favoriten oder die Oberflächensprache geändert, bleiben der ausgewählte Befehl und sein Argument erhalten.

Einstellungen sind in Karten gegliedert: häufige Aktionen bleiben sichtbar, weitere Befehle stehen unter Weitere Aktionen. Zusätzliche Werkzeuge und Meldungen öffnen sich mit Details anzeigen. Im Szeneneditor steht die Zeichenfläche neben den Reitern Eigenschaften, Vorschau und Animation. Schmale Fenster umbrechen Felder und Steuerelemente; die untere Aktion bleibt sichtbar. Die Befehlssuche zeigt Favoritenstatus und Tastaturhinweise. Nach einem Fehler bleibt die Eingabe für einen neuen Versuch erhalten; ein Befehlswechsel löscht den vorherigen Parameter.

Vorlagen → Vorlagenversionen bewahrt je Vorlage bis zu 50 verschiedene Einstellungsschnappschüsse über Neustarts hinweg. Beim Speichern werden alte und neue Konfigurationen erfasst; gleiche Inhalte werden nicht doppelt gespeichert. Die Auswahl zeigt Feldänderungen gegenüber den aktuellen Seiteneinstellungen. Die Vorschau wendet diese Konfiguration auf die Steuerelemente an; Abbrechen, Escape oder Schließen stellt die ursprünglichen Einstellungen wieder her. Wiederherstellen wendet die Version an und speichert sie; bei Anwendungs- oder Speicherfehlern werden die Seiteneinstellungen zurückgesetzt. Schnappschüsse enthalten Medienpfade, keine Mediendateien; die Vorschau öffnet keine Overlays. Bestehende JSON-/ZIP-Vorlagen bleiben kompatibel. Der Verlauf liegt unter presets/.versions und bleibt beim Löschen einer Vorlage für die Wiederverwendung ihres Namens erhalten.

Einstellungen → Regeln ergänzt Priorität (-1000…1000), Abklingzeit (0…86400 ganze Sekunden), Bedingungsvorschau und Sitzungsverlauf. Ausgelöste Regeln laufen von niedriger zu höherer Priorität, bei Gleichstand in Tabellenreihenfolge; höhere Werte zuletzt. Eine monotone Uhr steuert die Abklingzeit: blockierte Übergänge werden verbraucht, und Ablauf führt bei weiterhin wahren Bedingungen nichts aus. Vorschau prüft ungespeicherte Zeilen ohne Aktionen oder Zustandsverbrauch. Die letzten 200 Belege enthalten Bedingungen, erfassten Kontext und Versand-/Ausführungs-/Fehler-/Abklingergebnisse nur im Speicher. Ungültige benannte Zeilen verhindern das Speichern. Bis zu 200 Regeln besitzen unabhängige Identitäten, auch bei gleichen Namen; nicht angezeigte Bedingungen bleiben beim Bearbeiten erhalten. Rückgemeldete Aktionsfehler werden protokolliert und stoppen spätere Regeln nicht.

Regeln können Szenen laden, abspielen oder stoppen und benannte Ebenen zeigen, ausblenden, verschieben oder ihre Deckkraft ändern. Zeile auswählen und Szene / Ebene wählen: JSON, .fescene oder .puppet durchsuchen, Hauptbildschirm/alle/Bildschirmindex und Editorebene wählen. Ein leerer Wiedergabepfad nutzt die aktuelle Editorszene. Dateien werden im Hintergrund gelesen; ein fehlgeschlagener Kandidat erhält die laufende Szene. Die letzte Szenenanforderung ersetzt ausstehende Vorgänger; folgende Ebenenaktionen warten darauf und scheitern mit ihr. Gesperrte oder fehlende Ebenen werden abgelehnt. Änderungen sind rückgängig machbar und aktualisieren die Wiedergabe; Deckkraft 0–100, Position ±100000. Stoppen bricht Anforderungen ab und schließt die Wiedergabe; Editorressourcen bleiben bis zum Ersetzen oder Programmende. Der Verlauf erfasst den tatsächlichen asynchronen Abschluss. In der Befehlspalette: Pfad oder {"path":"scene.fescene","screen":"primary"}, Ebenenschlüssel für zeigen/ausblenden, {"layer":"title","opacity":50} oder {"layer":"title","x":20,"y":30}.

Einstellungen → Bild-Zwischenablageverlauf ist separat optional und standardmäßig aus; Öffnen startet weder Überwachung noch Lesen. Anwenden aktiviert Aufnahme und optionale lokale SQLite-Sitzungsspeicherung. 10–200 Bilder, 8–128 MiB PNG-Nutzdaten; Favoriten schützen vor Verdrängung, zählen aber zu beiden Grenzen. Volle Favoriten melden Ablehnung. Je Bild 16 MP/acht MiB kodiert. Ein Worker komprimiert, erstellt Miniaturen und schreibt; nur neuestes wartendes Bild und zusammengefasste Ergebnisse, langsame Kompression überspringt Zwischenbilder. Favoriten/Löschen/Leeren, Original kopieren, Desktop anheften und Speicher-Referenztafel. Leeren entfernt auch Favoriten und Datenbankseiten; Speichern abschalten löscht Datenbank, aktuelle Speicherhistorie bleibt. clipboard-images.sqlite3 neben Einstellungen, Datenbank bis 132 MiB plus mögliche temporäre Journale. Kein Upload/automatisches OCR. Beenden trennt Überwachung und fordert asynchrone Bereinigung an.

Einstellungen → Aufnahmeverlauf und Suche ist separat einzuschalten; Öffnen speichert/erkennt nichts. Nur explizite Bereichsaufnahmen aus Werkzeuge werden lokal im Worker erkannt, ohne Zwischenablage oder Cloud. Suche ohne Groß-/Kleinschreibung; OCR-Fehler behalten das Bild mit Grund im Tooltip. Datum genau YYYY-MM-DD in lokaler Zeitzone, leere Felder zeigen alles. Kopieren, Anheften, Referenztafel, Favoriten und Löschen. Optional capture-history.sqlite3 neben Einstellungen: 10–200 Bilder / 8–128 MiB PNG, 16 MP/acht MiB pro Bild, Datenbank bis 132 MiB plus Journale. Löschen entfernt Text, Leeren auch Favoriten, Speicherung abschalten entfernt Datei. Nur neueste wartende Aufnahme; Schließen verwirft Wartendes/Ergebnisse ohne auf aktive OCR zu warten.

Einstellungen → Materialbibliothek: Bilder/GIF, .puppet-Texturen und JSON/.fescene mit statischen Vorschauen, Tags, Suche ohne Groß-/Kleinschreibung und Favoriten. Kein Kopieren/Löschen/Ausführen, Vergessen nur Katalog. asset-library.json neben Einstellungen: 200 Einträge/ein MiB, 32 Tags à 40 Zeichen; Bilder 64 MiB/16 MP, Archive 256 MiB, Szenen 256 Ebenen. Szene statisch mit Medien-Platzhaltern, Puppet erste Textur. Verweise: aktuelle Szene, aktive lokale Presets, registrierte Szene-JSON (200 Presets/16 MiB); fehlende Pfade bleiben. Neu zuordnen prüft gleichen Typ und bestätigt genaue Verweise, aktuelle Szene rückgängig editierbar, lokale schreibbare Workspace-Szenen/Presets/Katalog repariert. Literaltext, unveränderliche Historie, Pakete, externe Szenen/Workshop schreibgeschützt; lokale Importkopien möglich. Geänderte Dateien brechen ab. 50 Dateien/16 MiB mit atomarem .asset-relink.json-Rollbackjournal; Wiederherstellung vor nächstem Job, Konflikte behalten Journal. OS-Sperre .asset-library.lock schützt parallele Instanzen. Lazy Worker dekodiert/scannt/schreibt, Schluss storniert ausstehende Reparatur und stellt unveränderten Szenenedit wieder her, späte Ergebnisse verworfen. Wiedergabe nach Pfadänderung neu starten.

Hilfe → Plattformfähigkeiten zeigt Voraussetzungen/letzte Fehler ohne Capture/Listener. Linux: pulseaudio-utils (parec) und PulseAudio/PipeWire-Pulse; Standard-Ausgabemonitor für Spektrum/Reaktion, Standardmikrofon für Lippensync. Anders als Windows-Peakmeter liest Linux echte Samples; erst aktivierte Abfrage startet eigenen Worker/Prozess, 2048 bereinigte Float-Samples im RAM, veraltete verworfen, keine Speicherung/Übertragung. Stop/Schließen/Exit beendet nur eigene Kinder ohne GUI-Join, Geräte/Server/Rechtefehler sichtbar. Linux-Fenstergeometrie/Layout/Topmost/Monitorwechsel via python-xlib (Linux installiert), EWMH/physischem XRandR; Deckkraft braucht Compositor. X11-pynput braucht DISPLAY/Zugriff. Native Wayland-Positionierung/fremde Fenster und desktopweite pynput-Eingabe fehlen auch mit Xwayland; UI erklärt, Profilbewegung verweigert. Keine globale Beobachtungsbehauptung für andere Wayland-Apps. Protokollabnahme nutzt isolierte X11/Wayland-Server/virtuelle Pulse-Geräte; physische Linux-Audio/Mehrmonitor- und Mac-Abnahme offen.

Ein Pegelmesser beendet seine eigene Aufnahme innerhalb von 1,25 Sekunden nach Ende der reaktiven Abfragen; eine neue aktivierte Abfrage kann sie neu starten.

Werden die Fernsteuerungseinstellungen während der Auswahl eines Exportpfads für das öffentliche Zertifikat geschlossen, wird der Pfad verworfen. Dieser Export erstellt weder ein Zertifikat noch eine Ausgabedatei und überschreibt keine vorhandene Datei. Wird nur die Dateiauswahl abgebrochen, ist im geöffneten Einstellungsdialog ein weiterer Versuch möglich.

In Regeln wechselt Tab von der Tabelle zu den anderen Bedienelementen; Pfeiltasten wechseln zwischen Zellen. Wird der Szenenaktionseditor während der Dateiauswahl geschlossen, wird der Pfad verworfen. Wird das Regelfenster bei geöffnetem Zieleditor geschlossen, ändert dessen Ergebnis die Regel nicht. Abbrechen behält den bisherigen Wert; erneutes Öffnen erlaubt einen weiteren Versuch. Das Bestätigen des Ziels ändert den Entwurf. Erst das Bestätigen des Regelfensters speichert ihn.

Im Bildschirmtext-Editor und in der Signage-Preset-Liste wechselt Tab zum nächsten Bedienelement und Umschalt+Tab zurück, ohne den Text zu ändern. Enter fügt weiterhin einen Zeilenumbruch ein. Kopieren, Wechselintervall, Schließen und Abbrechen sind per Tastatur erreichbar. Das Abbrechen der Signage-Einstellungen lässt die gespeicherten Werte unverändert.

Wenn die Signage-Einstellungen nicht gespeichert werden können, zeigt der Dialog den Fehler und behält Ihre Eingaben. Die bisherigen Einstellungen bleiben aktiv. Beheben Sie das Problem und bestätigen Sie erneut, oder brechen Sie ab, um die Änderungen zu verwerfen.

Die Signage-Preset-Liste und das Wechselintervall verwenden ihre sichtbaren Beschriftungen als barrierefreie Namen. Diese folgen dem Sprachwechsel, ohne Ihre Einstellungen zu ändern.

Geplante Presets zeigen getrennte Beschriftungen für Stunde und Minute. Preset, Stunde, Minute sowie Leerlaufdauer und Quelle des Bildschirmschoners verwenden ihre sichtbaren Beschriftungen als barrierefreie Namen. Diese folgen dem Sprachwechsel, ohne die ausgewählten Werte zu ändern.

Schlägt das Speichern der Einstellungen für Bildschirmschoner oder geplante Presets fehl, zeigt der Dialog den Fehler an und behält Ihre Auswahl. Die bisherigen Einstellungen bleiben aktiv. Beheben Sie das Problem und bestätigen Sie erneut, um es noch einmal zu versuchen, oder brechen Sie ab, um die Änderungen zu verwerfen. Die Quellennamen des Bildschirmschoners folgen außerdem dem Sprachwechsel, ohne die gewählte Quelle zu ändern.

Eine beschädigte user_setting.json verhindert den Start nicht mehr: FrontEngine läuft mit den Vorgaben und behält die alte Datei daneben als user_setting.damaged-<Zeit>.json. Exportierte Einstellungen enthalten keinen Zwischenablageverlauf, und importierte Notizen, Desktop-Haustiere und die Fensterposition überstehen den nötigen Neustart. Importierte Voreinstellungen ersetzen nie eine eigene, sie erhalten eine Nummer. Namen dürfen jede Sprache verwenden.

Preset-Pakete enthalten nur die Medien, die eine Seite tatsächlich gewählt hat: die Video-, Bild-, GIF- und Tondateien, das Partikelbild, Bild, Skript und Ton des Haustiers sowie eine Webseite, die eine lokale Datei öffnet. Texte, Beschriftungen und alle anderen Felder bleiben genau so, wie sie geschrieben wurden, auch wenn sie eine Datei nennen. Ein Paket bleibt innerhalb von 4.096 Dateien und 256 MiB, damit es wieder importiert werden kann; ein größerer Export wird abgelehnt, und eine bereits vorhandene Zieldatei bleibt unverändert. Lädt man ein Preset mit leerem Medienfeld, wird die Datei dieser Seite entfernt. Der Bildschirmschoner startet auch von einer Bildseite, die nur einen Diashow-Ordner mit Bildern hat. Die Besprechungserkennung hebt ein selbst eingeschaltetes „Vor Aufnahme verbergen“ nie auf, und ihre Meldung sagt, wenn einige oder alle Overlays nicht verborgen werden konnten. Das Ausschalten der Zwischenablage-Aufzeichnung oder der Bildschirmzeit beendet das Sammeln sofort; lässt sich die Wahl nicht speichern, sagt eine Meldung, dass der nächste Start die alte Einstellung noch verwenden kann.
