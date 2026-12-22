Szene
-----

.. image:: ../image/scene/scene.png

Eine Szene fasst mehrere Dinge zusammen, etwa ein Video mit einer Uhr und einem Bild in der Ecke, und speichert sie in einer Datei.

Eine Szene bauen
================

1. Öffnen Sie *Visueller Editor* und fügen Sie unter *Ebene hinzufügen* etwas hinzu. Oder beginnen Sie mit
   *Szenenvorlagen* auf der Registerkarte *Szenen-Skript*.
2. Ziehen Sie es an seinen Platz. An der unteren rechten Ecke ändern Sie die Größe. Im Feld neben der Fläche stehen genaue Werte.
3. *Szene starten* bringt die Szene auf den Desktop, *Szene stoppen* nimmt sie weg.
4. Mit *Szene speichern …* behalten Sie sie.

Unter *Bearbeiten* können Sie rückgängig machen, kopieren und entfernen; ``Strg+Z`` und ``Strg+Y`` gehen auch. Videos, Webseiten
und Haustiere stehen im Editor still, bis Sie *Live-Vorschau aktivieren* anhaken; dort bleiben sie stumm.

Speichern Sie als ``.fescene``, um die Szene auf einen anderen Computer mitzunehmen: Bilder, Videos und Modelle sind dann dabei. Eine
``.json``-Datei merkt sich nur, wo sie liegen.

Bewegung
========

Wählen Sie unter *Animationszeitleiste* eine Zeit, verschieben Sie die Ebene oder ändern Sie ihre Deckkraft und fügen Sie einen
Schlüsselpunkt hinzu. Was dazwischen geschieht, ergänzt FrontEngine. *Einblenden* und *Einschieben* sind fertig.

In 3D arbeiten
==============

Stellen Sie das Feld über der Fläche von 2D auf 3D. Dann können Sie Modelle (GLB, glTF oder OBJ), einfache Formen, Lichter und eine
Kamera hinzufügen. Auch Bilder, Videos und Webseiten können im Raum stehen.

* **Ein Objekt bewegen**: anklicken und an einem der farbigen Pfeile ziehen. Drehen und Skalieren wählen Sie in der Leiste.
* **Umsehen**: mit der rechten Taste ziehen, mit der mittleren seitwärts, mit dem Rad näher heran.
* **Was das Publikum sieht**: *Use view as camera*.

3D braucht eine Grafikkarte mit OpenGL 3.3. Schatten und komprimierte Modelle werden nicht unterstützt.

In einen Videoanruf senden
==========================

*Unabhängige Szenenausgabe* zeigt die Szene in fester Größe in einem eigenen Fenster und kann sie als Webcam senden. Sie ist stumm, und
was sonst auf Ihrem Bildschirm ist, spielt keine Rolle. Nötig ist derselbe Treiber wie für die virtuelle Kamera unter :doc:`tools`.

:doc:`Regeln <presets>` können eine Szene von selbst starten, beenden und ändern.
