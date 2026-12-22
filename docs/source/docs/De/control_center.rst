Kontrollzentrum-Seite
---------------------

.. image:: ../image/control_center/control_center.png

Eine Seite, die jedes Overlay erreicht, auch die von den anderen
Seiten geöffneten.

Jetzt auf dem Bildschirm

* Alles, was gerade läuft, je eine Zeile: was es ist, welche Datei, Adresse oder welchen Text es
  zeigt, und bei mehreren Monitoren der Bildschirm.
* Der Regler stellt die Deckkraft dieses einen Overlays ein. Die Schaltflächen schalten es stumm,
  blenden es aus oder ein, öffnen seine Seite und schließen es.
* Eine Funktion mit eigenem Schalter - Bildschirmfilter, Lupe, Zuhause auf dem Desktop - ist eine
  Zeile, gleich wie viele Monitore sie bedeckt; hier geschlossen, ist sie auch auf ihrer Seite aus.
* Ein Ton hat kein Fenster und lässt sich nur stummschalten oder schließen.

Schließen

* Alle Videos / Bilder / GIFs / Webseiten / Töne / Texte schließen - nur diese Art.
* Alles schließen - jedes Overlay auf dem Bildschirm, gleich von welcher Seite.
* Log löschen - den Bereich *Meldungen* leeren.

Alles auf einmal

* Alle ausblenden / anzeigen - kurz wegräumen und zurückholen.
* Alle stummschalten - alles Tönende verstummen lassen.
* Overlays nehmen die Maus an - eingeschaltet lassen sie sich an ihren Platz
  ziehen und merken sich, wo sie abgelegt wurden; ausgeschaltet lassen sie Klicks
  durch. Der Schalter zeigt den tatsächlichen Zustand: Eine laufende Szene
  schaltet ihn selbst ein.
* Grüner Hintergrund für Chroma-Key - den Hintergrund einfarbig einfärben, zum Keyen in OBS und
  Ähnlichem.
* Overlay-Positionen zurücksetzen - alles an den Ausgangsort.
* Energiesparmodus - Bildrate und Auflösung senken, wenn der Akku zählt.
* Qualität - Hoch, Ausgewogen oder Sparsam, dieselbe Idee feiner abgestuft.
* Bei Aufnahme und Bildschirmfreigabe verbergen - die Overlays bleiben auf Ihrem Bildschirm, fehlen
  aber in dem, was eine Bildschirmfreigabe aufzeichnet. Nur unter Windows. Eine
  Abdeckung von der Fokus-Seite bleibt sichtbar, denn etwas zu verdecken ist
  genau ihr Zweck.
* Auf diesem virtuellen Desktop bleiben - die Overlays bleiben auf der virtuellen
  Arbeitsfläche, auf der sie geöffnet wurden. Auf einer anderen treten sie
  beiseite und kehren bei der Rückkehr wieder. Beim Ausschalten kommt alles zurück,
  was weggeräumt wurde. Nur unter Windows.

Kontrollzentrum → Einem Fenster folgen wählt registriertes Top-Level-Overlay und sichtbares Windows-Ziel. Proportionalen Anfangsversatz bei Bewegen/Skalieren halten; Overlay logische Größe, native physische Position ohne Aktivierung/Größenanforderung, im Ziel-Arbeitsbereich geklemmt, 250-ms-Poll. Minimieren verbirgt, Wiederherstellen respektiert manuelles/globales Verbergen, Schließen/Verbergen/Identitätsverlust löst. Einzigartige rücknehmbare Fenstereigenschaft plus PID/Thread verhindert HWND-Wiederverwendung; UIPI/erhöhtes Ziel kann verweigern. Vor neuem Versatz lösen. Maximal 64 temporäre Bindungen ohne Sitzungswiederherstellung; Schließen/Alle schließen/Beenden entfernt Cookies und stoppt Timer. Nur geprüfter Windows-Adapter, andere Plattform mit Grund. Eigene Fenster auf einem 125%-Display geprüft; gemischte DPI über Monitore benötigt zweites Display.

Kontrollzentrum → Monitorprofile speichert/restauriert Hardwarekombinationen (20 Profile/200 Fenster/512 KiB lokale monitor-profiles.json). Proportionale Arbeitsbereichpositionen passen Auflösung/Primärmonitor/DPI an, logische Größen bleiben. Unbekannte Kombinationen holen Fenster auf den Hauptmonitor. Automatik separat opt-in, 500-ms-Bündelung neuer Overlays/Qt-Bildschirmereignisse, keine OS-Anzeigeänderungen. Mehrdeutige Hardware meldet Fehler; gleiche Art/Titel nicht gespeichert, aber rückholbar. Vollbild/Szenen/Zielfolger ausgenommen; keine neuen Overlays/Handle-Vermutung. Nur logische Qt-Koordinaten. Native Wiederherstellung auf einem Windows-125%-Monitor geprüft; reales An-/Abstecken, Primärwechsel und gemischte DPI brauchen weitere Hardware.

Statische Softwarekomposition behält ein Bild bis 16 MP; Inhalt/DPR, Transformation, Deckkraft, Reihenfolge, Clip, Größe/DPI invalidieren. Unveränderte Ebenen ohne Neuzeichnen, Animation/Video aktualisieren, GPU-Readback unverändert. Beenden/Alle schließen teilen registrierte Quellen: einmal schließen, Listen/Wallpaper zurücksetzen, Cleanup vor Szenenassets. Qt bleibt per nicht blockierendem Timer bis abgebrochene lokale Datei/Rasterjobs enden. Manifest-API v1 unterstützt; examples/plugins/clock zeigt QWidget mit overlay_widgets, optional release_overlay_resources/shutdown und get_state/set_state. Geladene Plugin-Presets nutzen plugin:<Seitenname> mit Transaktionsrollback und laden keinen Code. Beispiel nach plugins/ kopieren, aktivieren und Digest genehmigen; keine OS-Sandbox. Benchmark: py -m benchmarks.scene_composition --output build/scene-benchmark.json, optional vertrauenswürdige --baseline-file für exakte Pixel; docs/benchmarks/README.md beschreibt Daten/Ablauf.

Beim Wechsel der Oberflächensprache werden auch die Auswahltexte für Qualität, Messmodus, Texterfassung, Kamerarahmen und Spektrumstil aktualisiert. Die ausgewählten Werte bleiben erhalten; der Sprachwechsel wendet keine andere Werkzeugeinstellung an.
