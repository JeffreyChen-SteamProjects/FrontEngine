Scène
-----

.. image:: ../image/scene/scene.png

Une scène réunit plusieurs choses, par exemple une vidéo avec une horloge et une image dans un coin, et les enregistre en un seul
fichier.

Créer une scène
===============

1. Ouvrez *Éditeur visuel* et ajoutez quelque chose sous *Ajouter un calque*. Ou partez de *Modèles de scène*, dans l'onglet
   *Script de scène*.
2. Faites-le glisser à sa place. Tirez le coin inférieur droit pour changer sa taille. Le panneau à côté donne les valeurs exactes.
3. *Commencer la scène* place la scène sur le bureau, *Arrêter la scène* l'enlève.
4. *Enregistrer la scène…* la conserve.

Sous *Modifier*, vous pouvez annuler, copier et supprimer ; ``Ctrl+Z`` et ``Ctrl+Y`` marchent aussi. Les vidéos, pages web et
animaux restent immobiles dans l'éditeur tant que *Activer les aperçus en direct* n'est pas coché ; ils y sont muets.

Enregistrez en ``.fescene`` pour emporter la scène sur un autre ordinateur : images, vidéos et modèles suivent. Un fichier ``.json``
retient seulement où ils sont.

L'animer
========

Dans *Chronologie d’animation*, choisissez un temps, déplacez le calque ou changez son opacité, puis ajoutez une image clé.
FrontEngine remplit ce qui se passe entre deux. *Fondu entrant* et *Glissement entrant* sont prêts à l'emploi.

Travailler en 3D
================

Passez le menu au-dessus de la toile de 2D à 3D. Vous pouvez alors ajouter des modèles (GLB, glTF ou OBJ), des formes simples, des
lumières et une caméra. Images, vidéos et pages web peuvent aussi se tenir dans l'espace.

* **Déplacer un objet** : cliquez dessus, puis tirez une de ses flèches colorées. La barre permet de tourner ou de changer l'échelle.
* **Regarder autour** : faites glisser avec le bouton droit, de côté avec celui du milieu, approchez-vous avec la molette.
* **Ce que verra le public** : *Use view as camera*.

La 3D demande une carte graphique avec OpenGL 3.3. Les ombres et les modèles compressés ne sont pas pris en charge.

L'envoyer dans un appel vidéo
=============================

*Sortie de scène indépendante* montre la scène dans sa propre fenêtre, à une taille fixe, et peut l'envoyer comme une webcam. Elle est
muette, et le reste de votre écran n'a pas d'importance. Il faut le même pilote que pour la caméra virtuelle de :doc:`tools`.

Les :doc:`règles <presets>` peuvent lancer, arrêter et modifier une scène toutes seules.
