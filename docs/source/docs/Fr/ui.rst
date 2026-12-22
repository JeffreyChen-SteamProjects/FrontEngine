Comment l'utiliser
------------------

.. image:: ../image/main/FrontEngine.png

.. note::

    Python 3.11 et les versions ultérieures sont pris en charge, sauf 3.14.0 à 3.14.4. Pour Python 3.14, utilisez 3.14.5 ou une version ultérieure.

    Un plantage natif de Qt a été reproduit sous Windows avec Python 3.14.4 ; les correctifs antérieurs de 3.14 sont exclus par précaution. Recréez les environnements virtuels existants avec un interpréteur compatible et utilisez-le aussi pour exécuter le code source. Les EXE qui intègrent une version exclue doivent être reconstruits avec un interpréteur compatible. Mettre à jour le paquet FrontEngine ne met pas Python à jour.

FrontEngine place des choses par-dessus votre écran - une vidéo, une image, une
page web, du texte, une mascotte - et les y garde pendant que vous continuez à
travailler. Chacune s'appelle un calque. Vous pouvez en faire tourner autant que
vous voulez à la fois, depuis des pages différentes et sur des écrans
différents.

Votre premier calque
====================

1. Dans la liste de gauche, choisissez la page correspondante : Vidéo, Image,
   Web, Texte, et ainsi de suite.
2. Choisissez le fichier ou saisissez l'adresse.
3. Appuyez sur le bouton de démarrage de cette page.

Plus court encore : déposez le fichier sur la page :doc:`start`.

Le calque apparaît par-dessus tout le reste et y demeure jusqu'à ce que vous le
fermiez. Rien de ce que vous faites par ailleurs ne le range par accident.

Les réglages communs à toutes les pages
=======================================

La plupart des pages portent les mêmes quelques commandes, et elles veulent dire
la même chose partout :

* **Opacité** - ce que laisse voir le bureau. Les calques sont assez
  translucides par défaut, pour se poser sur votre travail plutôt que le cacher.
* **Écran cible** - quel écran. *Cet écran* (par défaut) est celui de la fenêtre
  FrontEngine : le démarrage ne s’arrête jamais pour demander.

  Avec plusieurs écrans s'ajoute **Sur tous les écrans** : un seul calque couvrant
  tout le bureau plutôt qu'un par écran.
* **Afficher sur tous les écrans** - une copie par moniteur plutôt qu'une seule.
* **Afficher sous toutes les fenêtres** - glisser le calque sous vos fenêtres :
  il se comporte alors comme un fond plutôt que comme quelque chose devant.
* **Récents** - les fichiers déjà utilisés, pour ne pas les rechercher.

Un fichier choisi s’affiche aussitôt, tout comme un fichier déposé sur la page, et *Démarrer* sans fichier ouvre le sélecteur ; un champ de texte ou d’adresse vide est signalé sur place plutôt que par une boîte d’avertissement, et Entrée dedans démarre.

Les calques ne gênent pas
=========================

Les clics traversent le calque jusqu'à ce qui est dessous, la fenêtre en dessous
continue donc de fonctionner normalement. Deux choses ont besoin de la souris et
font exception : la mascotte, et le calque de dessin de la page Présentation
tant que le dessin est actif.

En gérer plusieurs à la fois
============================

La page **Centre de contrôle** atteint chaque calque, quelle que soit la page
qui l'a ouvert. Il peut tous les masquer un instant, les couper, les
verrouiller, remettre leurs positions, ou baisser la qualité quand la batterie
compte. Déverrouillez d'abord pour en déplacer un : il retient où vous l'avez
déposé.

Dégager l'écran
===============

*Tout fermer* dans le Centre de contrôle ferme tout d'un coup, et un raccourci
global peut y être associé dans Réglages, Raccourcis clavier. Si quelque chose
cesse de répondre, la touche **F12** arrête FrontEngine immédiatement.

La barre de menus
=================

* **Fonctions** - tous les outils classés par usage, avec une recherche. Voir :doc:`menus`.
* **Préréglages** - enregistrer sous un nom la configuration de toutes les
  pages et la retrouver plus tard. Voir :doc:`menus`.
* **Réglages** - d'abord la langue et le thème (clair, sombre ou celui du système, éventuellement
  selon un horaire jour/nuit), puis raccourcis, démarrage automatique, pause intelligente, profils
  d'application, rappels, mode affichage, télécommande, confidentialité du
  partage d'écran, temps d'écran et presse-papiers. Également :doc:`menus`.

  Sept langues : English, 繁體中文, 简体中文, Deutsch, Русский,
  Français, Italiano. L'interface change immédiatement ; aucun redémarrage, et
  tout ce qui est ouvert le reste.

  Au tout premier lancement, si Steam est installé et réglé sur l'une de ces
  sept langues, FrontEngine démarre dans celle-là plutôt qu'en anglais. Cela
  n'arrive qu'une fois : dès que vous choisissez une langue ici, c'est la vôtre
  qui s'applique. Steam est lu localement - aucun compte, aucun réseau, rien
  n'est envoyé.
* **Aide** - « Comment l'utiliser… » ouvre un guide court dans l'application,
  sur le même terrain que cette page. On y ouvre aussi cette documentation dans un navigateur, et on
  y trouve le suivi des problèmes et le rappel de la touche F12.

L'extrémité droite de la barre de menus indique le nombre de calques à l'écran, avec des
boutons pour tous les masquer, les afficher ou les fermer.

Les pages
=========

Mettre quelque chose à l'écran

* :doc:`start` - déposer un fichier ou choisir ce que vous voulez faire.
* :doc:`video`, :doc:`image`, :doc:`web`, :doc:`gif_and_webp`, :doc:`sound`,
  :doc:`text` - une sorte par page.
* :doc:`scene` - plusieurs ensemble, enregistrées dans un fichier.
* :doc:`particle` - un effet de particules sur le bureau.
* :doc:`pet` - un compagnon qui marche, grimpe et réagit.

Travailler plus confortablement

* :doc:`screen_care` - filtre d'écran, règle de lecture, pauses, vision des
  couleurs.
* :doc:`focus` - assombrir l'arrière-plan ou masquer une distraction.
* :doc:`wallpaper` - un fond animé sous toutes les fenêtres.

Quand d'autres regardent votre écran

* :doc:`presentation` - annotation, mise en valeur du curseur, affichage des
  touches, loupe, tableau blanc.
* :doc:`tools` - mesurer, capturer, lire du texte, enregistrer, caméra
  virtuelle, caméra, épinglage de fenêtres.
* :doc:`widgets` - spectre audio, moniteur système, lecture en cours,
  pense-bêtes.

Et :doc:`control_center` pour tout commander d'un coup.

Changer la langue de l’interface actualise les choix d’écran cible et l’indication des fichiers récents. Les écrans cibles, noms et chemins des fichiers et valeurs sélectionnées restent inchangés, y compris après le rechargement de la liste des fichiers récents.

Les messages d’interaction apparaissent au-dessus du bouton d’exécution, près du focus clavier. Dans les fenêtres étroites, les titres de section et les boutons de détails passent à la ligne. Les champs d’identité et d’interaction gardent une largeur minimale lisible et passent sous leur libellé si nécessaire. La sélection, les valeurs et les commandes sont conservées.

La fenêtre se replie. Le bouton en haut de la barre latérale, ou Ctrl+B, la réduit à une colonne d’icônes ; une fenêtre étroite la replie d’elle-même et la rouvre en s’élargissant. Chaque section se replie par son titre, et les pages à plusieurs sections ont un bouton « Tout replier » / « Tout déplier » ; ces choix sont mémorisés. Dans une fenêtre basse, l’en-tête renonce à son sous-titre. L’extrémité droite de la barre de menus indique le nombre de superpositions à l’écran et permet de toutes les masquer, afficher ou fermer ; sur macOS, qui affiche lui-même les menus, elle se place sous la page. Les lignes de la barre latérale se partagent la hauteur de la fenêtre : toutes les pages restent visibles sans défilement, sauf dans une fenêtre très basse, et FrontEngine se rouvre sur la page où vous l’aviez laissé. L’image derrière la fenêtre est votre fond d’écran, lu sur cet ordinateur et flouté ; *Paramètres → Thème → Arrière-plan d’après le fond d’écran* le désactive.
