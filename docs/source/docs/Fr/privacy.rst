Confidentialité
---------------

FrontEngine travaille sur votre ordinateur. Il n'y a pas de compte, et rien ne compte ce que vous faites. Cette page énumère tout ce qui peut
quitter votre ordinateur, et ce qui y est gardé.

Ce qui peut quitter votre ordinateur
====================================

* **Une page web que vous ouvrez** se charge comme dans n'importe quel navigateur.
* **La météo** envoie le lieu saisi à Open-Meteo.
* **Traduire un texte à l'écran ou poser une question dessus** envoie ce texte à Anthropic. Si votre ordinateur n'arrive pas à le lire,
  FrontEngine peut envoyer l'image de la zone à la place. Chacun demande son propre accord, que vous pouvez retirer dans la fenêtre du
  résultat.
* **Parler à l'animal** envoie ce que vous écrivez à Anthropic.
* **La télécommande par téléphone** reste dans votre propre réseau.
* **Publier sur le Workshop Steam** envoie ce que vous avez choisi, d'abord en privé.

Pour Anthropic, il faut votre propre clé d'API dans la variable d'environnement ``ANTHROPIC_API_KEY``. FrontEngine l'y lit et ne l'enregistre
jamais. Sans clé, rien de tout cela n'est envoyé.

Ce qui est gardé sur votre ordinateur
=====================================

Tout cela est désactivé tant que vous ne l'activez pas, et tout peut être effacé.

* **Historique du presse-papiers** garde le texte copié et l'oublie à la fermeture, sauf si vous demandez de le conserver. Le
  presse-papiers contient souvent des mots de passe : réfléchissez avant.
* **Historique d’images du presse-papiers** fait de même pour les images.
* **Historique et recherche de captures** garde vos captures de zone avec leur texte, pour en retrouver une plus tard.
* **Temps d'écran** additionne le temps que chaque programme a passé devant.

*Bibliothèque de ressources* est une liste de fichiers que vous avez ajoutés, avec des étiquettes pour les retrouver. Elle ne copie ni ne supprime les
fichiers. Si vous en avez déplacé un, *Relocaliser/réparer* corrige vos scènes et préréglages.

Le son
======

Les superpositions, fonds d'écran et animaux qui bougent avec le son lisent un seul nombre : le volume. Le spectre audio regarde le son
lui-même, en mémoire. Rien n'est enregistré.

Pendant un partage d'écran
==========================

*Confidentialité du partage d'écran* retire vos superpositions de l'image que voient les autres tant qu'un logiciel de réunion est ouvert.
Ajoutez les noms de vos programmes ; une réunion dans un onglet de navigateur compte aussi. Vous, vous voyez toujours tout. Cela marche sous
Windows.

C'est fait pour garder une image nette. Cela n'arrête pas quelqu'un qui veut vraiment regarder, ni une caméra pointée sur votre écran.
