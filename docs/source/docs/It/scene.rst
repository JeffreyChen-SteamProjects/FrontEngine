Scena
-----

.. image:: ../image/scene/scene.png

Una scena mette insieme più cose, per esempio un video con un orologio e un'immagine nell'angolo, e le salva in un solo file.

Creare una scena
================

1. Aprite *Editor visuale* e aggiungete qualcosa con *Aggiungi livello*. Oppure partite da *Modelli scena*, nella scheda
   *Script della scena*.
2. Trascinatelo al suo posto. Tirate l'angolo in basso a destra per cambiarne la dimensione. Il pannello accanto ha i valori esatti.
3. *Inizia la scena* mette la scena sul desktop, *Ferma scena* la toglie.
4. *Salva la scena…* la conserva.

Con *Modifica* potete annullare, copiare e rimuovere; funzionano anche ``Ctrl+Z`` e ``Ctrl+Y``. Video, pagine web e animali
restano fermi nell'editor finché non spuntate *Abilita anteprime dal vivo*; lì sono muti.

Salvate come ``.fescene`` per portare la scena su un altro computer: immagini, video e modelli la seguono. Un file ``.json`` ricorda
soltanto dove si trovano.

Darle movimento
===============

In *Cronologia animazione* scegliete un tempo, spostate il livello o cambiatene l'opacità e aggiungete un fotogramma chiave. Ciò che
accade fra due di essi lo riempie FrontEngine. *Dissolvenza in entrata* e *Scorrimento in entrata* sono già pronti.

Lavorare in 3D
==============

Passate il menu sopra la tela da 2D a 3D. Potrete aggiungere modelli (GLB, glTF o OBJ), forme semplici, luci e una videocamera. Anche
immagini, video e pagine web possono stare nello spazio.

* **Spostare un oggetto**: fate clic su di esso e tirate una delle frecce colorate. Rotazione e scala si scelgono nella barra.
* **Guardarsi intorno**: trascinate con il tasto destro, di lato con quello centrale, avvicinatevi con la rotella.
* **Che cosa vede il pubblico**: *Use view as camera*.

Il 3D richiede una scheda grafica con OpenGL 3.3. Ombre e modelli compressi non sono supportati.

Inviarla in una videochiamata
=============================

*Uscita scena indipendente* mostra la scena in una finestra propria, a dimensione fissa, e può inviarla come webcam. È muta, e non importa
che cos'altro ci sia sullo schermo. Serve lo stesso driver della videocamera virtuale in :doc:`tools`.

Le :doc:`regole <presets>` possono avviare, fermare e cambiare una scena da sole.
