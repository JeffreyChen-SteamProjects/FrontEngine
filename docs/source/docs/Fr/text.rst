Texte
-----

.. image:: ../image/text/text.png

Affiche du texte par-dessus tout le reste : un mot pour vous-même, une horloge, la météo, un compte à rebours.

1. Choisissez quoi *Afficher*. Pour *Un texte que je saisis*, saisissez-le et appuyez sur ``Enter``.
2. Réglez la taille, la police et la couleur. Le contour garde le texte lisible sur tout fond.
3. Choisissez sa position, ou activez *Faire défiler sur l'écran*.
4. Cliquez sur *Fermer* quand vous avez fini.

Le texte à l'écran change pendant que vous saisissez et réglez.

Ce qu'il peut montrer
=====================

* *Un texte que je saisis* - exactement ce que vous saisissez.
* *Horloge* et *Date* - un format comme ``%H:%M`` ou ``%d.%m.%Y``, ou rien.
* *Compte à rebours* - des minutes, une heure comme ``18:30``, ou une date complète.
* *Chronomètre* - compte à partir du moment où vous le lancez.
* *État du système* - par exemple ``CPU {cpu}%``. La page énumère les champs possibles.
* *Météo* - saisissez la ville. La page énumère les champs possibles.
* *TXT / JSON / CSV local* - un fichier de cet ordinateur, relu aussi souvent que vous le réglez.

Du texte venant d'un fichier
============================

* Un fichier ``.txt`` est montré en entier.
* Pour un fichier ``.json``, désignez le champ par son chemin, par exemple ``/build/tasks``.
* Pour un fichier ``.csv``, désignez la colonne par son titre.

Le fichier est relu toutes les 1 à 3600 secondes : un autre programme peut donc tenir le texte à jour. Il peut faire
jusqu'à 1 Mo. Si le fichier ou le champ manque, la page dit ce qui ne va pas, et reprend toute seule une fois corrigé.
