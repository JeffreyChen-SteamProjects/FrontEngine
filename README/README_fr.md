# FrontEngine

<p align="center">
  <a href="../README.md">English</a> ·
  <a href="README_zh-TW.md">繁體中文</a> ·
  <a href="README_zh-CN.md">简体中文</a> ·
  <a href="README_ja.md">日本語</a> ·
  <a href="README_ko.md">한국어</a> ·
  <a href="README_es.md">Español</a> ·
  <strong>Français</strong> ·
  <a href="README_de.md">Deutsch</a> ·
  <a href="README_pt-BR.md">Português (BR)</a> ·
  <a href="README_ru.md">Русский</a>
</p>

[![CI](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml/badge.svg)](https://github.com/JeffreyChen-SteamProjects/FrontEngine/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/frontengine)](https://pypi.org/project/frontengine/)
[![Python](https://img.shields.io/pypi/pyversions/frontengine)](https://pypi.org/project/frontengine/)

**Placez n'importe quoi par-dessus votre écran — ou en dessous.**

FrontEngine est une application de superposition (overlay) pour le bureau. Vidéos, images, GIF, pages web, texte,
particules, son et un animal de compagnie animé peuvent être placés au-dessus de toutes les autres fenêtres
(traversés par les clics, si bien que ce qui se trouve dessous continue de fonctionner), ou derrière elles comme un
fond d'écran animé. Autour de cela se trouve un ensemble d'outils pour l'écran lui-même : filtres de confort visuel,
annotation de présentation, mesure et capture, masques de concentration et widgets de bureau.

[Soutenez ce projet sur Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [Documentation](https://frontengine.readthedocs.io/en/latest/)
 · [Regarder une démo](https://youtu.be/fewogcb3b8Y)

![FrontEngine UI](../image/FrontEngine.png)

---

## Installation

Python 3.11 et les versions ultérieures sont pris en charge, sauf 3.14.0 à 3.14.4. Pour Python 3.14, utilisez 3.14.5 ou une version ultérieure. Windows 10/11 est la cible principale ; macOS et Linux exécutent
l'application, avec les différences de plateforme listées sous [Prise en charge des plateformes](#prise-en-charge-des-plateformes).

Un plantage natif de Qt a été reproduit sous Windows avec Python 3.14.4 ; les correctifs antérieurs de 3.14 sont exclus par précaution. Recréez les environnements virtuels existants avec un interpréteur compatible et utilisez-le aussi pour exécuter le code source. Les EXE qui intègrent une version exclue doivent être reconstruits avec un interpréteur compatible. Mettre à jour le paquet FrontEngine ne met pas Python à jour.

```bash
pip install frontengine

frontengine                    # or: python -m frontengine
frontengine --preset "Work"    # apply a saved preset on launch
```

Des binaires Windows précompilés sont disponibles sur la
[page des versions](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases),
et la version Steam livre la même application avec la prise en charge du Workshop.

> **Comment sortir.** Les superpositions peuvent couvrir tout l'écran, y compris la
> propre fenêtre de FrontEngine, il existe donc deux issues de secours qui ne nécessitent pas la souris :
> `Ctrl+Shift+F12` ferme toutes les superpositions, et **F12 quitte l'application
> purement et simplement** depuis n'importe où (Windows ; macOS nécessite l’autorisation Accessibilité — voir *Aide → Comment forcer la fermeture*).

---

## Ce qu'il affiche à l'écran

La barre latérale regroupe les pages selon leur usage. Cette section suit ce classement.

Chaque page a une icône dans la barre latérale, et le champ de recherche en haut (Ctrl+K) ouvre les commandes. La barre de menus compte quatre menus : Fonctions, Préréglages, Réglages (la langue en est la première entrée) et Aide (avec la documentation en ligne). Sur une fenêtre large, les cartes des pages de réglages restent dans une colonne centrée ; la maison des mascottes et l'éditeur de scène utilisent toute la largeur.

**Accueil**, la page tout en haut de la barre latérale, est l'entrée la plus rapide : déposez-y n'importe où une image, une vidéo, un GIF, un son ou un fichier `.puppet`, ou cliquez sur *Choisir un fichier…*, et il s'affiche à l'écran avec les réglages de sa propre page. Huit boutons mènent à la page pour écrire à l'écran, afficher une page web, composer une scène, changer le fond d'écran, les notes et jauges, reposer les yeux, se concentrer et présenter. En dessous se trouvent ce qui est à l'écran, les derniers fichiers affichés (un clic en affiche un à nouveau), vos préréglages et ce qui attend dans la maison des mascottes.

**Réglages** est aussi une page, juste sous le Centre de contrôle : toutes les options de l'application sur une seule page, groupées en Apparence, Démarrage, Automatisation, Raccourcis et télécommande, Confidentialité et données, et Avancé, chacune avec une ligne disant ce qu'elle fait et si elle est active. Le menu Réglages contient les mêmes entrées dans des sous-menus et les commandes trouvent chacune par son nom ; un chemin comme *Réglages → Règles* dans ce document désigne donc cette entrée aux deux endroits.

### Maison

**Maison des mascottes** — la page sur laquelle la fenêtre s'ouvre la première fois. Vos mascottes enregistrées emménagent dans une petite maison, y vivent seules et travaillent pour gagner des pièces.

- *Créer une maison* donne un lit, une table à manger, un bureau et 10 pièces. Rien n’est créé ni démarré avant ce clic, et tous les autres outils fonctionnent sans maison. Avant la création de la maison, chaque mascotte enregistrée figure sous *Mascottes qui emménagent avec vous*, toutes cochées ; décochez celles qui restent où elles sont. Les mascottes cochées emménagent telles quelles - même identité, nom, proximité, humeur, satiété, énergie, apparence et garde-robe -, rien n'est copié ni remis à zéro, et une mascotte laissée de côté peut emménager plus tard depuis l'onglet Habitants sans que le kit de départ soit redonné. L'année de la maison compte quatre saisons de sept jours de jeu - printemps, été, automne, hiver -, affichées dans la ligne d'état et en pétales, feuilles qui tombent ou neige dans le ciel de la vue d'ensemble (immobiles avec *Réduire les animations*) ; en hiver la pluie tombe en neige. Chaque saison propose un objectif à elle (faire pousser des fleurs, jouer, récolter des herbes, se détendre) récompensé une fois ; une saison manquée revient l'année suivante. Sans mascotte enregistrée, *Créer une maison* en amène aussi une première et la sélectionne.
- *Emménager* installe une mascotte enregistrée, *Nouvelle mascotte* en crée une. Une mascotte vit soit dans la maison, soit sur le bureau, jamais les deux à la fois ; son énergie, sa satiété, son humeur et son affection la suivent et retournent dans son profil quand elle déménage.
- *Aménager* pose des meubles de la réserve sur le sol. Un aperçu rouge explique pourquoi un emplacement ne convient pas (hors de la maison, il y a déjà quelque chose, bloque l’entrée) ; Échap termine l’aménagement. *Ranger* remet un meuble en réserve, et le travail qui s’y faisait est mis en pause sans perdre sa progression. Pendant l'aménagement, faites glisser un meuble ou sélectionnez-le et appuyez sur ← / → pour le décaler d'une case ; *Annuler* et *Rétablir* (Ctrl+Z / Ctrl+Y) couvrent chaque changement. *Copier l'aménagement* met un code d'aménagement dans le presse-papiers (seulement les meubles et leurs places - ni mascottes, ni pièces, rien de personnel) et *Coller l'aménagement* le relit ; quatre aménagements tout prêts (*Maison de départ*, *Coin douillet*, *Atelier*, *Atelier jardin*) indiquent ce qu'il manque et son prix avant qu'*Appliquer l'aménagement* l'achète et installe tout, et l'aménagement précédent reste à un *Annuler*. *Peindre des zones au sol* étiquette des portions de sol en *Vie*, *Travail*, *Loisirs* ou *Repas* (ou efface l'étiquette) ; les mascottes préfèrent les meubles d'une zone prévue pour ce qu'elles font, sans que rien d'autre leur soit interdit. Avec un second écran, *Ajouter une zone sur cet écran* donne à la maison une zone là-bas avec sa propre bande et *Déplacer cette zone là-bas* en déplace une ; une mascotte ne change de zone que par *Déménager dans cette zone*. Quand un écran est débranché, les mascottes de sa zone attendent et ses meubles restent en place - rien n'est copié - et tout reprend au retour de l'écran. L'*Arbre à chat* et le *Mur d'escalade* sont surélevés : une mascotte joueuse y saute seule, les autres ont besoin d'un *Escalier pour animal* à côté, et sinon l'aperçu rouge indique *Personne ne pourrait y monter* - les postes de travail restent toujours au sol. *L'entrée mène à* relie les entrées de deux zones en un passage : les mascottes y passent parfois pendant leur temps libre et rentrent à leur lit à l'heure du coucher, jamais vers un écran non connecté. *Partager le plan…* enregistre les pièces et les meubles de toute la maison dans un fichier JSON - sans mascottes, noms, pièces, objectifs, noms d'écran ni rien de personnel - et *Visiter un plan…* ouvre un tel fichier en lecture seule : on parcourt ses pièces, rien ne tourne, ne s'achète ni ne s'enregistre, et rien ne passe par Internet. Un fichier qui n'est pas un plan est refusé ; les meubles que ce FrontEngine n'a pas sont listés au lieu d'être affichés.
- Le *Travail* ne demande aucun réglage : pendant leurs heures de travail, les mascottes prennent ce que leurs postes permettent, leur propre métier d'abord, avec seulement le matériel déjà dans le sac ; l'onglet montre ce que fait chacune avec une image de ce qu'elle fabrique, et toute tâche peut être annulée. Chaque unité terminée paie une seule fois, une unité annulée ne paie rien. Les meubles de départ s'installent d'eux-mêmes, *Placer* met un meuble de la réserve sur la première place libre (ou *Aménager* et cliquer sur le sol), les meubles achetés à la *Boutique* vont directement dans la maison, et les récompenses *Premiers pas* terminées ainsi que les commandes dont vous avez les marchandises se règlent toutes seules. La boutique, le sac et la réserve montrent chaque objet en image. Les noms et les prix occupent des lignes distinctes, la taille des cases suit la police et les noms longs restent lisibles en entier dans les infobulles. L'onglet *Paramètres* ne garde que l'affichage sur le bureau et la réduction des animations. Les postes de travail s'*améliorent* deux fois depuis leur menu clic droit ou l'onglet Meubles (prix selon le meuble et le niveau, gratuit en aménagement libre) ; tous les postes du même type partagent le niveau, le ranger ou réaménager ne le fait donc jamais perdre, et chaque niveau travaille un quart plus vite. Une mascotte libre peut aller donner un coup de main à une autre au travail - jusqu'à deux aides, chacune ajoutant un quart de vitesse - et apprend un peu de ce métier. Les tâches automatiques cessent de produire un bien dès que la réserve en compte vingt. Les meubles montrent ce qui s'y passe : un point quand ils sont utilisés, l'outil du métier (✎ ❀ ⚒) quand une mascotte y travaille, et un ✓ quelques secondes après une tâche terminée. Avec *Les mascottes travaillent pendant mes sessions de concentration*, lancer le minuteur de la page Mascotte met une demande de travail en file pour chaque mascotte libre - rien de ce qu'elle fait n'est interrompu, le travail rapporte les récompenses habituelles, rien ne lit ce que vous tapez ni ne vous reproche une pause - et une pause ou l'arrêt du minuteur ne retire que les demandes ajoutées par la maison. Chaque métier a une tâche avancée pour une mascotte de niveau 4 dans une maison de niveau 4 : *Écrire un roman* (120 pièces), *Composer un bouquet* (trois fleurs en un bouquet valant 30) et *Fabriquer une boîte à musique* (trois bois et un jouet en une boîte à musique valant 80).
- La *Boutique* vend d’autres meubles ; la revente rend au plus la moitié du prix, et le lit, la table et le bureau de base ne se vendent jamais. La maison compte 45 meubles, chacun avec son usage ou son style (des lits du coussin au lit superposé, des tables, plusieurs postes par métier, un canapé, un pouf, une piscine à balles, un piano, un tapis, un aquarium et plus) ; certains s'ouvrent à un niveau de maison plus élevé, indiqué dans la boutique, tout comme les nouvelles, les fleurs et les tabourets. L'onglet *Collection* réunit le guide des meubles (chaque meuble et comment l'obtenir), ce que les mascottes ont fait et l'album photo. L'objectif *Choisir une routine* est devenu *Placer une décoration*, car les routines sont automatiques ; une ancienne sauvegarde garde son état. Les packs de meubles ajoutent des meubles à la boutique et à la collection : chacun est un dossier dans `pet-home-packs` (*Ouvrir le dossier des packs* dans l'onglet Réglages) avec un `pack.json` - format `frontengine.home-pack` version 1, un identifiant stable égal au nom du dossier, un nom, la source et la licence, et jusqu'à 64 meubles avec identifiant, nom, catégorie, largeur, plein ou non, points d'interaction, usage, poses voulues, prix et confort - plus une image `furniture/warm_home/<art>.png` par meuble (autres thèmes facultatifs) et un `thumbnail.png`. Un pack est refusé en entier, avec la raison dans l'onglet Réglages, pour des champs inconnus, un chemin ou lien menant dehors, une image qui n'est pas un PNG ou dépasse 2 Mo, un identifiant en double ou tout fichier exécutable ; rien d'un pack n'est jamais exécuté. Les meubles deviennent `<pack>__<id>`, et ceux d'un pack retiré attendent dans la sauvegarde qu'il revienne. La deuxième collection ajoute un lampadaire, des plantes suspendues, une armoire, un futon, un kotatsu, un téléviseur, une cheminée, un cheval à bascule, un télescope et une douche. Les animaux utilisent aussi le chevalet (peindre), l'aquarium et l'horloge comtoise (regarder) et l'armoire (se faire beau) ; seuls les lampes, les plantes, le tapis et l'escalier pour animaux sont décoratifs. Les personnages intégrés ont leur propre animation pour lire à la bibliothèque, jouer du piano, peindre, regarder l'aquarium, l'horloge, la télévision, la cheminée et le télescope, se laver dans la baignoire ou la douche et s'admirer devant l'armoire, habillés ou non ; un personnage tiers qui n'en a pas prend la pose la plus proche dont il dispose.
- Un pack peut aussi apporter des thèmes - un nom, le thème intégré dont il reprend les images de meubles, et des couleurs pour le sol et le ciel de jour et de nuit -, qui rejoignent la liste des thèmes de l’onglet Meubles ; un pack ne contenant que des thèmes convient. Une maison qui utilise un thème dont le pack a disparu le garde et ressemble à la maison chaleureuse jusqu’au retour du pack. Les packs de meubles, les thèmes et les plans sont aussi sur le Steam Workshop comme types à part : les packs et thèmes abonnés sont dans la maison au prochain démarrage de FrontEngine, et un plan abonné s’ouvre en visite en lecture seule. Un plan indique les packs de contenu dont il a besoin, et la liste du Workshop comme la visite disent lesquels manquent.
- La page est disposée comme un écran de jeu : la maison en haut, avec sur une ligne le jour, l'heure, la météo, les pièces et *Démarrer* / *Pause*, et en dessous les onglets *Habitants*, *Travail*, *Meubles*, *Boutique*, *Sac à dos*, *Objectifs*, *Boîte de réception*, *Collection* et *Paramètres*, si bien que la maison reste visible pendant que vous les utilisez. Tant qu'il n'y a pas de maison, le haut montre le lit, la table et le bureau d'une nouvelle maison à côté de *Créer une maison*. Sous la vue d'ensemble se trouvent *Retour au bureau*, *Sac à dos*, *Objectifs* et le zoom (− / + ou Ctrl+molette), ainsi qu'une liste *En attente de vous* de ce que la maison ne règle pas seule (une mascotte à installer, des notes non lues, des meubles en réserve, des tâches en attente de matériel, une fête prête, un souhait) ; un clic ouvre l'onglet concerné. Pendant l'aménagement, la bande du bureau affiche *Terminer l’aménagement*, car elle ne prend jamais le clavier. Une sauvegarde d'un FrontEngine plus récent propose *Obtenir le dernier FrontEngine*. *Aménagement libre* bascule vers une maison à part (``pet-home-sandbox.json``) avec tous les meubles, sans frais ni pièces ; rien de ce qui s'y fait n'atteint la maison gérée, ses pièces et objectifs, ni les valeurs des mascottes. Changer de l'une à l'autre enregistre d'abord et arrête ce que faisaient les mascottes, sans récompense.
- Le temps ne passe que lorsque la maison est en cours (*Démarrer* / *Pause*) ; le temps où FrontEngine était fermé ou l’ordinateur en veille n’est jamais rattrapé. La maison est enregistrée dans `pet-home.json` à côté de vos réglages, la précédente copie valide restant sous `pet-home.json.bak`. Une sauvegarde illisible ou issue d’une version plus récente n’est jamais écrasée : la page propose la sauvegarde de secours, ou garde l’ancien fichier et crée une nouvelle maison. Lorsqu'une sauvegarde échouée réussit après une nouvelle tentative, son message d'erreur actuel disparaît ; la Boîte de réception conserve l'historique des erreurs. Si la fermeture ne peut pas enregistrer les réglages, l'état des animaux ou de la maison, les notes, la dernière session ou l'historique d'utilisation, FrontEngine reste ouvert pour vous permettre de corriger le problème et de réessayer. Les écritures déjà réussies et les activités annulées ne sont pas rétablies.

Le libellé d’accessibilité de la liste des tâches suit la langue de l’interface.

La liste des tâches affiche une bordure accentuée lorsqu’elle reçoit le focus clavier, même avant la sélection d’une tâche.

Chaque processus possède une seule fenêtre de contrôle FrontEngine. Son dossier de réglages reste réservé jusqu’à la fin de ses tâches en arrière-plan et à la fermeture de ses fenêtres ; un autre processus ne peut pas ouvrir ce dossier. JEditor et PyBreeze réutilisent la fenêtre intégrée et restent ouverts si l’enregistrement échoue ou si la fermeture est encore en cours.

Dans une fenêtre étroite, le texte d’état du foyer apparaît au-dessus des boutons d’action, qui passent à la ligne si nécessaire. Une fois la fermeture d’une superposition GIF terminée, son fichier source peut être déplacé ou supprimé.

La génération des mascottes, les aperçus, les garde-robes par défaut des mascottes du bureau et des résidents du foyer et les images du foyer utilisent le répertoire de données détenu par la page de paramètres, même si l’hôte change de répertoire de travail. Toute bibliothèque de mascottes fournie explicitement est conservée. Les photos du foyer, l’album et le dossier des packs de contenu locaux utilisent ce même répertoire de données. Les nouvelles photos apparaissent dans l’album dès leur enregistrement réussi, même lorsque le foyer est en pause.

Les actions des panneaux du foyer sont refusées pendant la préparation et l’exécution de la fermeture ; les résultats du sélecteur de plans sont revérifiés avant utilisation. Annuler la fermeture autorise de nouvelles actions sans rejouer celles refusées.

Après la création du foyer, les raccourcis et les longs textes des boutons et cases à cocher passent à la ligne dans les fenêtres étroites. Les commandes s’adaptent au panneau ; le dessin du foyer garde son propre défilement horizontal. Les noms et les indications du meuble sélectionné passent à la ligne dans les panneaux étroits pour que l’onglet Meubles n’élargisse pas les autres onglets du foyer. Le titre du foyer et les nombres de meubles dans Sac à dos et Collection passent aussi à la ligne dans les panneaux étroits.

Les messages d’action du foyer suivent les changements de langue en conservant quantités, chemins de fichiers et détails des erreurs d’origine. Une sauvegarde réussie efface son avis d’échec sans effacer les messages plus récents.

Les commandes quotidiennes se mettent à jour à l’écran au changement de journée du jeu, même sans autre événement de vie ou de récompense. Double-cliquez sur une commande dans l’onglet *Objectifs*, ou choisissez-la sous *Commandes* dans la barre d’outils de la bande du bureau, pour envoyer une mascotte fabriquer ce qui manque encore : y va la mascotte qui vit là où se trouve un poste de travail adapté et qui a le niveau suffisant (d’abord celle qui a la personnalité du métier, puis la plus expérimentée, puis celle qui a le moins de travail), sans interrompre ce qu’elle fait. Ce que la réserve et les tâches en cours couvrent déjà est compté d’abord, une commande déjà réalisable est livrée aussitôt et, quand personne ne peut y aller, le motif s’affiche : pas de poste de travail, niveau insuffisant, matériel manquant ou niveau de maison plus élevé requis.

Les événements déjà reçus suivent les changements de langue et conservent leur nombre de répétitions, les noms d’origine des animaux et les montants des récompenses. Les nouvelles notes et le marquage de tous les messages comme lus mettent aussi à jour immédiatement la liste des éléments à traiter, même lorsque le foyer est en pause.

Les hôtes qui intègrent des pages de réglages individuelles doivent transmettre une DefaultSettingsLifetime explicite via lifetime=. Enregistrez et arrêtez la page avant de fermer ce cycle de vie, puis attendez son signal finished avant de quitter l’hôte. [Runtime lifetime API](../docs/formats/runtime-lifetime.md)
- Les mascottes habillées d’un personnage en calques (un personnage INKSIDE intégré ou un de la garde-robe) apparaissent dans la maison telles qu’elles sont : elles marchent en chemin, s’assoient au bureau ou dans le fauteuil, dorment au lit, mangent à table, jouent au coffre à jouets, se saluent et regardent dans le sens de la marche. *Garde-robe…* sur un habitant ouvre la garde-robe habituelle, et une nouvelle tenue apparaît aussitôt dans la maison. Les personnages se chargent en arrière-plan ; en attendant, un repère coloré les remplace. Les mascottes Puppet déjà passées sur le bureau apparaissent dans la maison sous la forme d'une image fixe tirée de leur propre zone de dessin : elles rebondissent en marchant, sautillent en jouant et se pelotonnent pour dormir. Les mascottes qui n'ont pas encore de personnage apparaissent sous l'un des personnages intégrés, toujours le même, et le portent ensuite dès qu'elles sont mises sur le bureau. Les personnages intégrés ont leurs propres poses, habillés, recolorés ou non : ils dorment sur le lit, s’assoient dans le fauteuil, mangent, jouent, écrivent au bureau, arrosent la jardinière et martèlent à l’établi, et lisent, font de la musique, peignent, regardent, se baignent et s’habillent aux meubles prévus pour cela (s’asseoir, dormir, manger et jouer aussi sur le bureau de l’ordinateur). Une mascotte qui porte encore une ancienne version d’un personnage intégré passe automatiquement à la version actuelle, en gardant sa tenue et ses couleurs. En ouvrant la garde-robe d'une mascotte qui n'a pas encore de personnage, le personnage intégré sous lequel elle apparaît dans la maison est déjà choisi : vous habillez donc bien la mascotte sur laquelle vous avez cliqué ; rien n'est enregistré avant *Appliquer*, et un personnage pas encore installé est d'abord dessiné.
- Quatre *modes* pour la maison : *Normal* ; *Concentration*, qui garde la bande du bureau silencieuse (ni bulles ni fiches) ; *Réunion*, qui masque la maison, la met en pause et l’indique ; et *Économie d’énergie*, qui dessine la bande à 15 images par seconde sans ralentir la vie des mascottes. Le partage d’écran passe en mode réunion le temps qu’il dure. La *Boîte de réception* rassemble travail terminé, besoins, moments de vie et problèmes, regroupe les répétitions en une ligne et ne surgit jamais ni ne prend le focus ; les repas et siestes que les mascottes prennent seules n’y figurent jamais.
- La maison a des jours, des nuits et une météo : le ciel de la vue d’ensemble suit l’horloge du jeu de l’aube à la nuit, et les périodes dégagées, nuageuses ou pluvieuses changent toutes les six heures de jeu, choisies par la maison elle-même, donc toujours identiques. La météo n’est qu’une ambiance ; elle n’abîme rien et ne vous fait jamais attendre. Trois thèmes (*Maison chaleureuse*, *Atelier verdoyant*, *Atelier de nuit*) changent les couleurs, jamais l’aménagement. Les meubles sont dessinés comme des images de dessin animé cernées, modélisées dans Blender et colorées selon chaque thème ; le nom d’un meuble s’affiche quand il est sélectionné ou pendant l’aménagement. La pluie, les nuits étoilées, un premier ami proche, le progrès dans un métier, une maison verdoyante, une maison pleine, une première nouvelle et une bonne récolte rejoignent les moments, douze en tout. *Réduire les animations* empêche les mascottes de glisser entre deux pas et fige la pluie ; chaque événement est aussi écrit dans la fiche et la liste des moments, et la maison ne fait aucun son.
- L’ambiance sonore est coupée tant que vous ne l’activez pas dans l’onglet *Paramètres*, avec son propre volume : oiseaux le jour, grillons la nuit, pluie ou doux vent d’hiver par ce temps. Elle se tait quand la maison est en pause, en réunion ou que l’ordinateur est verrouillé. Sur la bande du bureau, le soir et la nuit assombrissent doucement meubles et mascottes ; les parties vides de la bande restent transparentes, les clics passent toujours aux fenêtres derrière. Quand il pleut ou neige, gouttes ou flocons tombent aussi sur la bande, dans une couche à part qui ne prend jamais la souris ni le focus ; ils s’arrêtent en mode concentration et réunion et restent immobiles avec *Réduire les animations*.
- Les *Objectifs* grandissent avec la maison : un niveau qui monte avec les étapes atteintes en vivant (les trois métiers, plus d’habitants, plus de meubles, de belles amitiés), dix objectifs *Premiers pas* avec de petites récompenses récupérées toutes seules (à passer quand vous voulez, toujours consultables), trois *commandes* par jour qui achètent des marchandises contre des pièces, sans séries ni pénalité pour un jour manqué, un petit souhait par mascotte qui dit comment l’exaucer et ne s’écoule jamais, des moments comme les anniversaires, une première création faite main ou un dîner entre amis, et une fête de la maison unique dès que deux mascottes ou plus vivent ensemble et que les trois métiers ont été pratiqués. *Prendre une photo* enregistre le dessin de la maison dans `pet-album` à côté de vos réglages ; rien de votre bureau n’est capturé. Le sac à dos indique la part de la collection de meubles que vous possédez.
- Les mascottes ont aussi besoin de confort et de compagnie. Lits, fauteuils et décorations rendent la maison confortable ; un confort trop bas pèse sur l’humeur. Les mascottes se disent bonjour, partagent repas et jeux, se rapprochent, et se chamaillent parfois pour la dernière place libre. Chacune a une personnalité durable (travailleuse, joueuse, calme, sociable, ou qui aime jardiner, écrire ou bricoler) qui oriente ses choix et accélère un peu le travail qu’elle aime ; aucune personnalité ne rend une mascotte inapte à quoi que ce soit. La fiche indique la personnalité, les meilleurs amis et combien de minutes il reste à l’activité en cours, et sur le bureau de courtes bulles disent ce qu’une mascotte vient de commencer, qui elle a salué et ce qu’elle a gagné. Les anciennes sauvegardes reçoivent les nouveaux besoins au chargement ; une maison enregistrée par cette version est protégée des anciennes versions de FrontEngine.
- Les mascottes aiment aussi rester propres : la propreté baisse lentement (plus vite en jouant), et une mascotte sale fait sa toilette sur place ou prend un bain dans une baignoire, plus rapide ; le brossage aide aussi, et quand une mascotte sale vit dans un foyer sans baignoire, la liste sous le foyer en suggère une.
- Trois métiers : l’écriture au bureau, le jardinage à la *Jardinière* (les herbes égaient les repas, les fleurs se vendent) et l’artisanat à l’*Établi* avec du bois de la boutique (des jouets à vendre, des tabourets qui vont directement en réserve). Le travail avance en phases visibles (semis, arrosage, récolte…) et attend au lieu de commencer s’il manque des matériaux. Le *Sac à dos* liste tout ce que possède la maison, ce qui est réservé au travail, et vend les marchandises. Acheter coûte toujours plus que ce que rapporte la vente, et aucune chaîne de tâches ne retransforme un objet en lui-même.
- La maison vit aussi sur le bureau : une bande transparente le long du bas de l’écran, posée sur la barre des tâches. Seuls les mascottes, les meubles et le petit bouton ⌂ reçoivent la souris ; tous les autres pixels laissent passer les clics vers les fenêtres derrière, et la bande ne prend jamais le focus. Cliquez sur une mascotte pour voir sa fiche, faites un clic droit pour lui donner un ordre, faites-la glisser pour la déplacer ; un clic droit sur un meuble le range. *Afficher la maison sur le bureau* la désactive, *Plan sur le bureau* la place au-dessus ou sous les fenêtres (au-dessus par défaut), Tout masquer met la maison en pause jusqu’à ce qu’elle réapparaisse, et le niveau de qualité du Centre de contrôle choisit 60, 30 ou 15 images par seconde sans changer le rythme de vie de la maison. La flèche à côté de ⌂ ouvre une barre d'outils avec *Aménager*, *Habitants* et *Travail*, plus les pièces, la dernière mascotte cliquée et les tâches en cours ; le menu ⌂ la place à l'autre bout de la bande, et son ouverture et sa position sont mémorisées. Le menu clic droit d'une mascotte commence par *Nourrir*, *Caresser* et *Parler* - un petit coup de pouce à la satiété, l'humeur ou la compagnie, au plus une fois par demi-minute et par type, jamais pour une mascotte qui se repose ailleurs - puis *Demander de* (les commandes), *Garde-robe…*, *Travail pour cette mascotte…* et *Suivre dans la vue d'ensemble*, qui la garde à l'écran quand la vue est agrandie. Le menu clic droit d'un meuble indique à quoi il sert et qui l'utilise, et propose *Déplacer* (directement sur le bureau) et *Ranger*. Verrouiller l'ordinateur met la maison en pause de la même façon, et la ligne d'état l'indique jusqu'au déverrouillage. Déposer un fichier sur une mascotte de la maison compte comme la nourrir (avec le même délai d'une demi-minute) ; le fichier n'est jamais ouvert, modifié ni supprimé et ne devient jamais matériau ni pièces. Le menu de la mascotte propose aussi *Toiletter* et *Jouer avec un jouet* (pas pendant le travail, le repas ou le sommeil), *Viens ici* (elle marche jusqu'à l'endroit du clic droit et y attend un peu), *Jouer à chat* (avec la mascotte libre la plus proche ; une mascotte occupée n'est jamais entraînée, et les deux s'amusent) et *Prendre une photo* (cette mascotte depuis la vue d'ensemble, dans l'album). *Masquer la maison* dans le menu ⌂ revient à décocher *Afficher la maison sur le bureau* : la maison reste masquée jusqu'à ce que vous la recochiez. Pendant l'aménagement, un meuble de la bande peut aussi être simplement glissé vers un nouvel endroit, avec le même aperçu et la même annulation que dans la fenêtre principale. *Travail pour cette mascotte…* ouvre l'onglet Travail avec la tâche de cette mascotte déjà sélectionnée dans la liste.
- La bande peut être réduite ou agrandie (75–200 %, meubles, mascottes et hauteur ensemble) avec Ctrl + molette sur une mascotte ou un meuble, depuis ⌂ → *Taille* ou dans l’onglet Paramètres ; le choix est mémorisé. Une maison plus large que son écran à cette taille reste sur l’écran et glisse pour garder en vue la dernière mascotte cliquée (ou les mascottes). Double-cliquez sur une mascotte de la bande pour la caresser. À 100 %, une mascotte mesure 128 px de haut, la taille de départ d’une mascotte de bureau ; les meubles gardent leur taille, si bien que les mascottes paraissent plus grandes que les meubles qu’elles utilisent. Pendant leur temps libre, les mascottes peuvent aussi quitter la bande une à trois minutes et parcourir tout le bureau comme une mascotte de bureau : elles longent le bas, grimpent aux bords de l’écran et s’assoient sur les fenêtres ; clic, double-clic, clic droit (d’abord *Rentre à la maison*) et glisser fonctionnent comme sur la bande, et elles rentrent à pied pour manger, dormir, travailler ou suivre un ordre. *Les mascottes peuvent quitter la bande et se promener sur le bureau pendant leur temps libre*, dans l’onglet Paramètres, le désactive ; elles ne sortent pas non plus en modes concentration, réunion et économie d’énergie ni avec *Réduire les animations*. Pour en faire sortir une tout de suite, faites un clic droit dessus dans la bande et choisissez *Sortir* ; si elle ne peut pas (sorties désactivées, déjà dehors, ou elle doit d’abord manger ou dormir), elle dit pourquoi.
- **Fonctions**, le premier menu, regroupe tous les outils par usage (médias, scènes et fond d’écran, widgets, concentration et confort visuel, présentation, capture, mascottes, automatisation, contenu et Workshop, contrôle des superpositions, réglages et aide), avec *Rechercher une fonction* (Ctrl+K), *Épinglées* et *Récentes*. Les entrées ouvrent les mêmes pages et lancent les mêmes commandes qu’avant : raccourcis, préréglages, règles, télécommande sur téléphone et MIDI continuent de fonctionner ; les menus Préréglages, Réglages, Langue et Aide y figurent tels quels. Les groupes de la barre latérale se replient d’un clic sur leur titre et le restent. Le menu de la zone de notification propose *Ouvrir la maison des mascottes*.

Si la liste des travaux est vide, vérifiez les routines des habitants, les postes de travail et les matériaux du sac. Sélectionnez un travail inachevé pour activer son annulation.

Une fois toutes les récompenses du tutoriel récupérées ou les objectifs ignorés, le bouton permettant de passer le tutoriel disparaît ; la liste reste consultable.

### À l'écran

Superpositions média. Chacune choisit son moniteur (ou s'étend sur tous), retient
l'endroit où vous l'avez glissée, et possède sa propre opacité.

Un fichier choisi s'affiche aussitôt, tout comme un fichier déposé sur la page. La page montre une petite image du fichier, et ses curseurs modifient ce qui est déjà à l'écran pendant que vous les déplacez. *Afficher sur* choisit l'écran : celui-ci, un autre, une copie sur chacun, ou une seule image sur tous. *Fermer*, à côté du bouton de démarrage, retire ce que cette page a affiché.

- **Vidéo** — avec volume, vitesse de lecture et lecture en boucle.
- **Image** — une seule image, un dossier en diaporama, ou un **tableau de
  référence** : plusieurs images sur une même toile, chacune déplaçable, l'ensemble du tableau
  étant zoomable et déplaçable.
- **Web** — une URL ou un fichier HTML local, éventuellement interactif. Le **mode tableau de bord**
  fait défiler une liste d'URL, de sorte qu'un mur d'affichage peut faire tourner les pages avec un
  raccourci ou une minuterie.
- **GIF / WebP** — des animations à une vitesse ajustable.
- **Texte** — police, couleur, contour, alignement et un défilement (marquee), affichant soit
  une chaîne fixe, soit une **source dynamique** : horloge, date, compte à rebours, chronomètre, charge
  système, ou la météo. Les sources dynamiques prennent un gabarit `{field}`, et la page
  liste les champs offerts par chacune.
- **Musique** — musique ou sons d'ambiance qui se répètent jusqu'à ce que vous les arrêtiez ; plusieurs peuvent jouer ensemble.
- **Scène** — combinez plusieurs des éléments ci-dessus en une seule composition décrite par un
  document JSON que vous pouvez enregistrer et partager.
- **Particule** — un effet de particules OpenGL.

<details>
<summary>Captures d'écran (le chargement des GIF peut prendre un moment)</summary>

| GIF | WebP |
| --- | --- |
| ![GIF](../gifs/play_gif.gif) | ![WEBP](../gifs/webp.gif) |

| Video | Website |
| --- | --- |
| ![Video](../gifs/video.gif) | ![Website](../gifs/website.gif) |

</details>

### Bureau

**Animal de compagnie de bureau** — un personnage animé qui vit sur votre bureau.

La page s’ouvre sur *Votre mascotte* : cliquez sur un des personnages intégrés et une mascotte habillée comme lui apparaît aussitôt sur le bureau. En dessous, les mascottes du bureau sont listées avec *Garde-robe*, *Ramener l’animal* et *Ranger* (un double-clic en ramène une) ; tous les autres réglages restent repliés jusqu’à ce que vous ouvriez leur section. Les animaux reviennent d'eux-mêmes : ceux qui étaient sur le bureau à la fermeture de FrontEngine reviennent, tels quels, au démarrage suivant, et un animal rangé reste rangé. *Faire revenir les animaux au démarrage de FrontEngine* dans *Comportement* désactive cela. Au premier démarrage, sans animal ni maison, FrontEngine s'ouvre sur cette page. Pour une mascotte sans personnage, *Garde-robe* s’ouvre déjà sur le personnage intégré sous lequel elle apparaît sur le bureau : vous habillez donc la même mascotte ; rien n’est enregistré avant *Appliquer*.

- Les soins enregistrent l’énergie et les modes jeu/travail/repos par identité, en conservant UUID et statistiques de version 1. Le menu de l'animal ajoute salutations, caresses et brossage. Les actions minutées récompensent uniquement leur achèvement ; les animaux rassasiés refusent la nourriture et les répétitions nécessitent une pause. Les soins suivent le temps actif, sans rattrapage masqué ou hors ligne. Puppet partage la session et les règles d’alimentation ; les réactions natives dépendent du moteur et du modèle. 

- **Personnages** — chaque mascotte de bureau est un personnage en calques : un personnage
  INKSIDE intégré ou un personnage installé dans la garde-robe, dessiné à partir de parties
  séparées pour que vêtements, choix de parties et couleurs s'ajustent toujours. Les images,
  les GIF et les dossiers de packs de sprites ne sont pas utilisés ; une mascotte lancée ainsi
  auparavant revient sous le personnage intégré que la maison montre déjà pour elle.
  *Choisir un modèle Puppet…* lance plutôt une mascotte Puppet (`.puppet`).
- **Comportement** — marcher sur le sol avec la gravité (lancez-le et il rebondit),
  errer librement, ou poursuivre le curseur. Les animaux au sol grimpent aux bords de l'écran et se tiennent sur
  le bord supérieur des autres fenêtres.
- **Vie** — humeur, satiété et un niveau d'affection qui persistent entre les sessions.
  Il grandit à mesure qu'il monte de niveau, parle dans des bulles, fait la sieste quand vous êtes absent et
  vous avertit d'une batterie faible.
- **Interaction** — glissez-le, faites un clic droit pour le cloner / le nourrir / définir un rappel, et
  **déposez un fichier dessus** pour le nourrir. Ce qu'il mange compte — une archive est un festin, la musique le réjouit
  plus qu'elle ne le rassasie, un document est un repas modeste, un binaire est trop dur à
  mâcher.
- **Chat (jeu du loup)** — avec deux animaux ou plus à l'écran, cochez *Jouer au chat les uns avec les autres* et
  l'un devient « le loup » : il marche vers son plus proche voisin tandis que les autres s'enfuient
  dans l'autre sens, et attraper quelqu'un lui passe le rôle.
- **Réagit au son** — l'animal palpite au rythme de la sortie de vos haut-parleurs, ou de votre
  **microphone** afin qu'il bouge pendant que vous parlez. Les deux ne lisent que le *vumètre* de sortie —
  un nombre, pas de l'audio. Les pics sont lissés par une fenêtre RMS et une
  enveloppe à attaque rapide / déclin lent afin que la pulsation respire au lieu de scintiller.
  Avec plusieurs moniteurs, chaque animal suit le point de sortie audio correspondant à son propre
  écran.
- **Minuteur de concentration** — un pomodoro sur la même page, annoncé par l'animal : il vous indique
  quand la concentration se termine et quand la pause est finie.
- **Chat (conversation)** — l'animal peut vous répondre via Claude lorsque `ANTHROPIC_API_KEY` est
  défini. Désactivé sauf si vous l'activez ; voir [Ce qui quitte la machine](#ce-qui-quitte-la-machine).

**Fond d'écran** — diffusez un dossier d'images et d'animations *sous* toutes les fenêtres.
Chaque moniteur pointe vers son propre dossier avec sa propre minuterie, mélangé ou lu
récursivement, et peut palpiter avec le niveau des haut-parleurs. Un second dossier peut prendre le relais
pendant les heures calmes.

**Widgets** — quatre éléments qui se posent sur le bureau :

- **Spectre audio** — des barres ou un anneau, des bandes espacées logarithmiquement, lissées par un
  suiveur à attaque rapide / déclin lent et des marqueurs de pic qui redescendent.
- **Lecture en cours** — la piste actuelle depuis les contrôles multimédias de Windows lorsque les
  liaisons optionnelles `winsdk` sont installées ; sinon le nom de l'application qui
  produit réellement du son.
- **Moniteur système** — CPU, mémoire, disque, batterie et débit réseau sous forme de
  petites sparklines ; cochez les lignes que vous voulez. Une moyenne masque un décrochage ; une ligne
  non. Une ligne masquée continue d'enregistrer, donc la réactiver montre ce qui
  s'est passé entre-temps.
- **Notes autocollantes** — des cartes modifiables au-dessus de toutes les fenêtres, conservant leur texte,
  leur couleur et leur position entre les sessions.
  Le texte des notes autocollantes reste visible et modifiable lors du changement du moteur de rendu global.

### Travail

**Concentration** — deux superpositions pour quand l'écran rivalise avec votre travail. *Assombrir
les fenêtres d'arrière-plan* ombre tout sauf la fenêtre dans laquelle vous travaillez, à
une intensité ajustable. *Couvrir une distraction* masque une bande de l'écran : la
barre des tâches, un coin de notification, un bord, ou tout l'écran. Les deux laissent passer les clics,
si bien que ce qu'elles couvrent continue de fonctionner — cela cesse simplement d'attirer votre regard.

**Soin des yeux** — pour les longues sessions devant l'écran :

- **Filtre de couleur** — sept teintes, du chaud à l'ambre et au rose jusqu'au gris, à
  une intensité ajustable.
- **Règle de lecture** — assombrit la page et laisse une bande lumineuse qui suit le
  curseur.
- **Rappel de pause** — la règle 20-20-20, avec une superposition de repos lorsque l'intervalle
  est écoulé.
- **Simulation de la vision des couleurs** — protanopie, deutéranopie, tritanopie et
  achromatopsie à une sévérité ajustable, à l'aide du modèle de Machado et al. (2009).
  Contrairement aux autres superpositions, celle-ci est opaque, car montrer ce que
  voit quelqu'un d'autre signifie repeindre l'écran plutôt que de le teinter.

**Présentation** — pour les démos, les cours et les enregistrements :

- **Annotation** — dessinez sur l'écran avec un stylo, un surligneur ou une gomme, avec
  annulation et effacement.
- **Effets de curseur** — un anneau autour du pointeur, une ondulation au clic, et un
  projecteur qui assombrit tout le reste.
- **Affichage des frappes** — montre ce que vous venez d'appuyer, et quel bouton de souris
  vous avez cliqué, pour que les spectateurs puissent suivre ; cela s'estompe après quelques secondes.
  Choisissez où se place le panneau et la taille du texte, et désactivez les clics de souris
  à part.
- **Loupe** — une vue agrandie de la zone autour du curseur.
- **Tableau blanc** — une toile infinie : glissez pour vous déplacer, faites défiler pour zoomer, enregistrez ce que
  vous avez dessiné. Les traits vivent en coordonnées de toile, donc se déplacer et zoomer les laisse
  là où ils appartiennent.
- **Figer** — épinglez l'image actuelle d'un moniteur pour pouvoir continuer à travailler
  derrière une image fixe. `Ctrl+Shift+F7` la libère, ce qui importe parce que l'image
  figée couvre le bouton qui le ferait.

**Outils** — mesure, capture et gestion des fenêtres :

- **Pipette à couleur / règle de pixels / rapporteur** — cliquez pour échantillonner ou mesurer ; le
  résultat va directement dans le presse-papiers sous `#rrggbb`, `rgb(...)`, `hsl(...)` ou
  une propriété CSS personnalisée.
- **Capture de région** — tracez une zone ; elle atterrit dans le presse-papiers, peut être enregistrée
  dans un fichier, ou **épinglée** au-dessus comme une copie flottante et zoomable.
- **Enregistrer une zone** — Enregistrement : sélectionnez une zone puis le GIF ou AVI de destination avant le début de la capture. Annuler ne lance pas l’enregistrement. Les images sont écrites progressivement en arrière-plan ; la file est limitée à trois images et 64 MiB. Une image trop grande est refusée. Une file pleine ignore des captures tout en conservant le temps de lecture écoulé. Cadence, limites de durée et de nombre d’images et incrustation de caméra sont conservées. L’arrêt finalise de façon asynchrone ; le fichier remplace atomiquement la destination seulement après réussite. Annulation et erreurs suppriment le temporaire et préservent la destination existante.
- **Caméra** — votre webcam dans un cercle, une boîte arrondie ou un rectangle, affichée localement
  et jamais enregistrée. Toute entrée vidéo fonctionne, y compris les cartes d'acquisition, et la
  liste des périphériques se rafraîchit sans redémarrer puisque les cartes sont généralement branchées
  alors que l'application tourne déjà.
- **Caméra virtuelle** — envoyez une région, superpositions comprises, comme une webcam que Zoom,
  Teams ou Discord peuvent sélectionner comme source vidéo. Nécessite le paquet optionnel
  `pyvirtualcam` et un pilote de caméra virtuelle (OBS en installe un) ; sans
  l'un ou l'autre, le bouton l'indique plutôt que d'échouer en silence.
- **Lire le texte** — Texte à l’écran : Outils → Lire du texte utilise d’abord l’OCR locale : Windows.Media.Ocr sous Windows, Vision sous macOS, ou Tesseract installé avec ses données linguistiques. L’extraction locale ne demande ni consentement cloud ni ANTHROPIC_API_KEY ; un résultat vide réussi n’envoie pas de capture. Traductions et questions peuvent envoyer le texte reconnu à Anthropic seulement avec votre clé et un consentement distinct pour le texte. Le recours aux captures après un échec local demande son propre consentement et la clé. Le résultat indique le moteur et les erreurs ; le consentement peut y être retiré.
- **Épingler une fenêtre** — gardez la fenêtre d'un autre programme au-dessus, ou estompez-la, pendant que vous
  travaillez en la regardant. Seuls l'empilement et l'opacité sont touchés, jamais le contenu de la fenêtre.
- **Réplique de fenêtre** — une petite copie en direct, toujours au premier plan, d'une autre fenêtre, afin que
  vous puissiez surveiller un rendu ou une discussion pendant qu'elle est enfouie.
- **Dispositions de fenêtres** — enregistrez où se trouve chaque fenêtre et remettez-les en place plus tard.
  Les fenêtres sont appariées par titre ; celle qui n'est pas à l'écran est ignorée plutôt que
  devinée.

---

## Tout contrôler à la fois

La page **Centre de contrôle** atteint chaque superposition de chaque page, quel que soit l'onglet
qui l'a ouverte : masquer, afficher, fermer, mettre en sourdine, verrouiller, réinitialiser les positions, ajuster l'opacité par paliers, et
appliquer un **niveau de qualité** (élevé / équilibré / économie) qui plafonne la
fréquence de rafraîchissement de chaque superposition et abaisse sa résolution de rendu. Il porte aussi un fond en incrustation
chroma (chroma-key) pour OBS, un basculement *Masquer de la capture*, le panneau de journal, et **Épingler à
ce bureau** — les superpositions s'écartent lorsque vous changez de bureau virtuel et
reviennent lorsque vous revenez. Le désépinglage ramène tout ce qu'il avait rangé.

Sa première section, **À l'écran en ce moment**, énumère tout ce qui est affiché — avec le fichier, l'adresse ou le texte montré, et l'écran s'il y en a plusieurs — avec son propre curseur d'opacité et des boutons pour couper le son, masquer ou afficher, ouvrir la page d'origine ou fermer. Une fonction à interrupteur unique, comme le filtre d'écran, occupe une seule ligne, et la fermer là l'éteint aussi sur sa page.

Raccourcis globaux par défaut, tous réassignables depuis **Paramètres → Raccourcis** :

| Shortcut | Action |
| --- | --- |
| `Ctrl+Shift+F12` | Fermer toutes les superpositions |
| `Ctrl+Shift+F11` / `F10` | Masquer / afficher toutes les superpositions |
| `Ctrl+Shift+F9` | Tout mettre en sourdine |
| `Ctrl+Shift+↑` / `↓` | Opacité haut / bas |
| `Ctrl+Shift+L` | Verrouiller ou déverrouiller (traversé par les clics / déplaçable) |
| `Ctrl+Shift+→` | Page suivante du tableau de bord |
| `Ctrl+Shift+F8` | Afficher la fiche des raccourcis à l'écran |
| `Ctrl+Shift+F7` | Figer / défiger l'écran |
| `Ctrl+Shift+F6` / `F5` / `F4` | Lecture/pause média, piste suivante et précédente |
| `Ctrl+Shift+F3` | Déplacer la fenêtre de premier plan vers le moniteur suivant |
| `F12` | Quitter immédiatement (Windows / macOS*) |

Le transport média envoie les touches multimédias du système, il atteint donc tout lecteur qui
les écoute. Déplacer une fenêtre conserve ses proportions au lieu de la faire claquer
d'un côté à l'autre, ce que fait le propre `Win+Shift+Arrow` de Windows.

Les mêmes actions — et rien de plus — sont ce que pilotent les télécommandes :

- **Votre téléphone** (Paramètres → Télécommande) — FrontEngine sert une petite page sur
  votre réseau local ; ouvrez le lien sur un téléphone et les boutons pilotent ces
  actions.
- **Un contrôleur MIDI** — Appuyez sur Learn, actionnez un potentiomètre ou un pad et associez une action. Windows utilise winmm intégré ; macOS utilise CoreMIDI avec l’option macos. Le potentiomètre déclenche une fois en haut ; relâcher un pad ne compte pas comme un nouvel appui.

---

## Préréglages et automatisation

Les **Préréglages** capturent les réglages de chaque page d'un seul coup. Enregistrez, chargez, supprimez,
exportez et importez-les depuis le menu **Préréglages**, appliquez-en un au lancement, ou
restaurez automatiquement la session précédente. Un préréglage peut être exporté comme un
Plugins : activer leur chargement ne les autorise pas. plugin.json ou le fichier associé à un plugin unique déclare version, identité, point d’entrée et capacités ; l’accord est vérifié avant l’import Python et lié à l’empreinte du contenu. Code ou déclaration modifiés demandent un nouvel accord ; les anciens plugins exigent une confiance totale explicite. Paramètres → Révoquer les autorisations des plugins efface les accords stockés ; redémarrez pour décharger le code en cours. Les plugins Python gardent tous les privilèges de l’application : déclaration et consentement ne sont pas un bac à sable système.

Des choses qui décident ensuite d'elles-mêmes, toutes depuis le menu **Paramètres**. La pause
intelligente est la seule qui démarre activée ; tout le reste est désactivé jusqu'à ce que vous
l'activiez.

| | |
| --- | --- |
| **Règles** | *« Quand ces conditions sont réunies, fais ceci. »* Combinez un jour de la semaine, une plage horaire et l'application qui a le focus, puis appliquez un préréglage, masquez/affichez/fermez les superpositions, ou réglez la qualité. Une condition vide signifie « n'importe », et une règle s'exécute **une fois** lorsque ses conditions commencent à être réunies plutôt que de façon répétée tant qu'elles le sont. C'est le seul endroit où les conditions se composent ; les lignes ci-dessous ne connaissent chacune qu'un seul type. |
| **Pause intelligente** | Mettez les superpositions au repos pendant qu'une application plein écran tourne, pendant que la machine est sur batterie, ou pendant qu'une application nommée a le focus. *(Activée par défaut, pour la règle plein écran.)* |
| **Profils d'application** | Appliquer un préréglage lorsque vous passez à une application donnée. |
| **Planification de préréglages** | Appliquer un préréglage certains jours de la semaine à une heure définie. |
| **Thème** | Suivre le système, ou toujours clair ou sombre (*Paramètres → Thème*). La fenêtre est faite de verre superposé : des panneaux translucides sur une copie floue du fond d'écran, avec un seul accent chaud pour l'action principale ; les pages des mascottes (Maison des mascottes, Mascotte et leurs fenêtres de garde-robe, de personnalisation et de photo) ont une teinte chaude et la police arrondie jf open huninn (le chinois simplifié garde la police système). Les paramètres des versions précédentes gardent leur aspect clair ou sombre. |
| **Planification de thème** | Basculer entre un thème de jour et un thème de nuit selon l'horloge. |
| **Mode affichage** | Faire tourner une liste de préréglages sur une minuterie avec la fenêtre principale rangée, pour une machine laissée en marche comme écran d'affichage. |
| **Écran de veille** | Après un seuil d'inactivité, faire apparaître la vidéo / l'image / le GIF / les particules / la page web que vous avez choisie, et la retirer quand vous revenez. |
| **Rappels** | Toutes les N minutes, ou une fois par jour à une heure définie, affichés comme une notification qui se ferme d'elle-même. |
| **Garder éveillé** | Empêcher l'écran de se mettre en veille tant que des superpositions sont actives. |
| **Démarrer avec le système** | Lancer à la connexion. |
| **Temps d'écran** | Quelles applications ont eu le focus et pour combien de temps, avec une ventilation quotidienne et un récapitulatif sur sept jours. Cela se met en pause quand vous êtes éloigné du clavier, conserve 60 jours au maximum, et l'effacement supprime le fichier lui-même. |
| **Historique du presse-papiers** | Recherchez ce que vous avez copié et épinglez les phrases que vous réutilisez. Les presse-papiers contiennent régulièrement des mots de passe, donc ceci est gardé **en mémoire uniquement** sauf si vous cochez séparément « conserver entre les sessions ». |

---

## Langues

Sept : English, 繁體中文, 简体中文, Deutsch, Русский, Français, Italiano.

Choisissez-en une dans **Réglages → Langue** et l'interface change **immédiatement** —
sans redémarrage. Tout ce que vous aviez ouvert reste ouvert : les superpositions continuent de tourner, et les
réglages de chaque page restent exactement tels qu'ils étaient. Sur une installation Steam, le
premier lancement suit la langue propre du client Steam.

---

## Notes sur la confidentialité et les plateformes

### Ce qui quitte la machine

Tout dans FrontEngine est local sauf si c'est dans cette liste. Il y a quatre
exceptions, toutes optionnelles (opt-in) :

| Feature | Where it goes | Guard |
| --- | --- | --- |
| **Lire le texte** (Outils) | Anthropic API | Texte à l’écran : Outils → Lire du texte utilise d’abord l’OCR locale : Windows.Media.Ocr sous Windows, Vision sous macOS, ou Tesseract installé avec ses données linguistiques. L’extraction locale ne demande ni consentement cloud ni ANTHROPIC_API_KEY ; un résultat vide réussi n’envoie pas de capture. Traductions et questions peuvent envoyer le texte reconnu à Anthropic seulement avec votre clé et un consentement distinct pour le texte. Le recours aux captures après un échec local demande son propre consentement et la clé. Le résultat indique le moteur et les erreurs ; le consentement peut y être retiré. |
| **Chat de l'animal** | Votre message va à l'API d'Anthropic | Même clé, même règle ; désactivé par défaut. |
| **Météo** (source de texte) | Les coordonnées vont à Open-Meteo | Pas de clé, pas de compte, aucune donnée identifiante ; seulement ce que vous avez saisi comme lieu. |
| **Télécommande téléphone** | HTTPS | Commande par téléphone : Paramètres → Commande à distance propose uniquement HTTPS, un jeton renouvelé à chaque démarrage et une liste fixe d’actions. Le téléphone ne fait pas automatiquement confiance au certificat autosigné. Exportez le certificat public et comparez l’empreinte SHA-256 affichée avant l’importation ou l’approbation dans les réglages du téléphone/navigateur. La clé privée reste dans le dossier de données utilisateur. Un changement d’IP, l’expiration ou une régénération peuvent nécessiter une nouvelle approbation. Un échec de TLS ne revient jamais à HTTP. |

Les fonctions audio ne lisent qu'un **vumètre** de sortie — un seul nombre — sauf le
spectre, qui a besoin d'échantillons réels pour calculer les fréquences et capture donc le
flux de sortie du système. Ces échantillons sont analysés en mémoire, jamais écrits sur le
disque ni envoyés où que ce soit, et la capture s'arrête à l'instant où vous arrêtez le spectre.

Les **Plugins** sont du Python et s'exécutent avec les mêmes privilèges que FrontEngine — ils
ne peuvent pas être mis en bac à sable (sandbox). Le chargement est désactivé par défaut (Paramètres → Charger les plugins), chaque
chargement est journalisé, et un plugin défectueux est ignoré plutôt que d'arrêter l'application.
N'installez que des plugins auxquels vous faites confiance.

### Confidentialité du partage d'écran

Vos superpositions sont pour vous, pas pour les personnes avec qui vous partagez. Depuis
**Paramètres → Confidentialité du partage d'écran**, FrontEngine peut les retirer de la
capture pendant qu'une application de réunion est ouverte :

- **Elles restent sur votre propre écran.** Seule la copie capturée est vide — cela utilise
  le `WDA_EXCLUDEFROMCAPTURE` de Windows, un indicateur au niveau du système d'exploitation que les applications de conférence et
  les enregistreurs respectent.
- **Les masques sont l'exception.** Un masque de distraction existe pour couvrir quelque chose, il
  reste donc délibérément visible dans la capture.
- **Le déclencheur est votre liste.** Windows n'a pas d'API fiable pour savoir « suis-je en train d'être capturé »,
  il surveille donc les titres de fenêtres que vous nommez — ce qui attrape aussi une réunion
  tenue dans un onglet de navigateur, où l'exécutable n'est que le navigateur.

Il y a aussi un bouton manuel *Masquer de la capture* dans le centre de contrôle.

> Ceci est de la confidentialité, pas de la sécurité : cela déjoue le chemin de capture ordinaire, et cela
> ne cache jamais rien à la personne assise au bureau.

### Prise en charge des plateformes

Tout ce qui n'est pas listé ici fonctionne sur les trois plateformes.

| Feature | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| Superpositions et interface communes | ✅ | ✅ | Qt / X11 |
| Audio système, spectre et microphone | ✅ | backend* | Pulse† |
| Métadonnées de lecture en cours | ✅ | — | — |
| Géométrie, disposition et déplacement entre écrans | ✅ | backend* | X11† |
| Copie de fenêtre en direct | ✅ | backend* | — |
| Fenêtres tierces : premier plan / opacité | ✅ | — | X11† |
| Exclure les superpositions des captures | ✅ | — | — |
| Commande MIDI | ✅ | backend* | — |
| Touches multimédias | ✅ | backend* | — |
| Bureau virtuel / choix du Space | ✅ | — | — |
| Sortie d’urgence F12 | ✅ | backend* | — |
| Animal sur les autres fenêtres | ✅ | backend* | wmctrl |

* Les entrées macOS « backend » nécessitent l’option macos, macOS 13+ et les autorisations correspondantes. Elles décrivent des frameworks publics implémentés, pas une validation native depuis ce poste Windows ; voir les notes ci-dessous.

Là où une fonction ne peut pas fonctionner, le bouton l'indique plutôt que d'échouer en silence.

---

## Exécution, confidentialité et interopérabilité

Enregistrement : sélectionnez une zone puis le GIF ou AVI de destination avant le début de la capture. Annuler ne lance pas l’enregistrement. Les images sont écrites progressivement en arrière-plan ; la file est limitée à trois images et 64 MiB. Une image trop grande est refusée. Une file pleine ignore des captures tout en conservant le temps de lecture écoulé. Cadence, limites de durée et de nombre d’images et incrustation de caméra sont conservées. L’arrêt finalise de façon asynchrone ; le fichier remplace atomiquement la destination seulement après réussite. Annulation et erreurs suppriment le temporaire et préservent la destination existante.

Commande par téléphone : Paramètres → Commande à distance propose uniquement HTTPS, un jeton renouvelé à chaque démarrage et une liste fixe d’actions. Le téléphone ne fait pas automatiquement confiance au certificat autosigné. Exportez le certificat public et comparez l’empreinte SHA-256 affichée avant l’importation ou l’approbation dans les réglages du téléphone/navigateur. La clé privée reste dans le dossier de données utilisateur. Un changement d’IP, l’expiration ou une régénération peuvent nécessiter une nouvelle approbation. Un échec de TLS ne revient jamais à HTTP.

Texte à l’écran : Outils → Lire du texte utilise d’abord l’OCR locale : Windows.Media.Ocr sous Windows, Vision sous macOS, ou Tesseract installé avec ses données linguistiques. L’extraction locale ne demande ni consentement cloud ni ANTHROPIC_API_KEY ; un résultat vide réussi n’envoie pas de capture. Traductions et questions peuvent envoyer le texte reconnu à Anthropic seulement avec votre clé et un consentement distinct pour le texte. Le recours aux captures après un échec local demande son propre consentement et la clé. Le résultat indique le moteur et les erreurs ; le consentement peut y être retiré.

Animaux puppet : installez un moteur Rigora disponible, puis choisissez ou déposez un fichier original Rigora .puppet v1 sur la page Animal. Les puppets utilisent le canevas, les animations et les expressions de Rigora, peuvent être clonés ou fermés et suivent les contrôles de superposition et préréglages. Un .petscript.json facultatif utilise le moteur de script existant de Rigora. Versions inconnues, chemins dangereux et ressources invalides sont refusés avant le chargement du moteur.

Les animaux Puppet se promènent aussi d'eux-mêmes : après quelques secondes de repos, ils marchent un peu vers la gauche ou la droite à leur hauteur actuelle avec le mouvement de marche, restent dans la zone de travail de l'écran, puis se reposent de nouveau. Le glisser, les caresses, Viens ici et les jouets, le calme pendant la frappe et les modes qui n'autorisent pas à agir seul passent avant la promenade.

Le choix par défaut du menu Comportement, Enchaîner toutes les actions (au hasard), fait choisir au hasard à un animal libre sa prochaine action parmi toutes ses actions ; Marcher au sol se limite à marcher et attendre. Un animal en calques choisit entre marcher, attendre, s'asseoir, jouer, faire sa toilette, grimper au mur le plus proche, saluer, dormir, fêter et montrer sa tenue ; un animal Puppet choisit entre une promenade et s'asseoir, jouer, faire sa toilette, saluer ou fêter sur place. Un animal invoqué se met aussitôt à marcher. Les poses sont tenues sur place, et un animal sans animation pour une pose affiche son animation d'attente.

Scènes : la page Scène accepte l’ancien JSON de correspondance des entrées, un document versionné frontengine.scene et les paquets portables .fescene. Une entrée PUPPET contient position, taille, opacité, paramètres numériques finis et animation, expression ou script facultatifs. Les chemins JSON sont relatifs au fichier de scène. .fescene inclut les médias référencés, le .puppet original et le .petscript.json facultatif pour changer d’ordinateur. L’importation vérifie chemins, liens symboliques, versions et limites d’extraction. Une scène FrontEngine reste un paquet de scène ; .puppet reste un personnage Rigora.

macOS : l’option macos vise macOS 13+ et les frameworks publics PyObjC. Les moteurs proposent ScreenCaptureKit pour l’écran/fenêtre et l’audio système, le microphone, la géométrie Quartz, le déplacement/disposition des fenêtres via Accessibilité, CoreMIDI, les touches média et la sortie F12. Enregistrement de l’écran, Accessibilité et Microphone sont vérifiés séparément ; suivez Réglages Système → Confidentialité et sécurité et redémarrez si demandé. Opacité/premier plan forcé des fenêtres d’autres apps, choix des Spaces et exclusion des captures d’autres apps restent indisponibles. Les autorisations natives, le matériel et les performances macOS n’ont pas été vérifiés depuis ce poste Windows. Paramètres → Autorisations et capacités macOS indique pour chaque fonction disponible, indisponible ou non prise en charge, avec la raison liée à l’autorisation ou à l’installation.

Plugins : activer leur chargement ne les autorise pas. plugin.json ou le fichier associé à un plugin unique déclare version, identité, point d’entrée et capacités ; l’accord est vérifié avant l’import Python et lié à l’empreinte du contenu. Code ou déclaration modifiés demandent un nouvel accord ; les anciens plugins exigent une confiance totale explicite. Paramètres → Révoquer les autorisations des plugins efface les accords stockés ; redémarrez pour décharger le code en cours. Les plugins Python gardent tous les privilèges de l’application : déclaration et consentement ne sont pas un bac à sable système.

Rendu : Paramètres → Rendu des superpositions propose Automatique, GPU ou Logiciel et affiche le moteur réellement utilisé. Le compositeur GPU utilise textures OpenGL, shaders et framebuffers pour l’ordre, les transformations, l’opacité et le découpage ; un échec d’initialisation revient au logiciel avec une raison. Le contenu QPainter peut encore être rasterisé sur CPU avant l’envoi ; les widgets web/vidéo/natifs peuvent utiliser des fenêtres séparées. La capture et l’enregistrement peuvent relire les images GPU vers le CPU. Cela ne promet ni capture sans copie ni accélération mesurée. Lors du rafraîchissement des superpositions, la mise à jour du compositeur attend la fin du dessin de la fenêtre parente, y compris lors du changement de moteur de rendu ou de moniteur. Automatique dessine les superpositions transparentes avec le dessin Qt ordinaire : leur contenu est de toute façon rastérisé sur le CPU, et avec certains pilotes graphiques la zone transparente d’une fenêtre composée par le GPU devenait noire, assombrissant tout l’écran. Seul GPU, ou un arrière-plan d’incrustation opaque, utilise alors le compositeur GPU ; le confort visuel, l’assombrissement du mode concentration, les calques de présentation (touches, effets du curseur, dessin) et le tableau blanc dessinent toujours avec Qt. Les particules et les scènes 3D de bureau vérifient que leur surface OpenGL conserve la transparence : sinon, les particules s’arrêtent et la page Particules en indique la raison, et une scène 3D ne démarre pas et signale la raison.

Les projections WinRT de l’OCR sont incluses dans l’installation normale de FrontEngine sous Windows ; installez les langues de reconnaissance Windows nécessaires. Tesseract demande un exécutable et des données linguistiques installés séparément. macos installe les frameworks publics PyObjC pour macOS 13+. Utilisez les commandes ci-dessous. docs/formats/ contient les exemples puppet, petscript et scènes.

Rigora est privé et non publié. Installez son moteur graphique depuis un checkout voisin autorisé avec la commande ci-dessous, ou depuis un wheel local de confiance avec ses dépendances graphiques. FrontEngine ne propose aucun extra Puppet du registre avant la publication de Rigora. Les fichiers `.puppet`, `.petscript.json`, les animaux enregistrés et les scènes restent compatibles.

```bash
pip install "../Rigora[gui]"
pip install "frontengine[macos]"
```

[.puppet / .petscript.json / .fescene](../docs/formats/interoperability.md)

---

## Extension

- **Steam Workshop** — les éléments auxquels vous êtes abonné sont récupérés depuis le propre dossier
  `steamapps/workshop/content` de Steam : les préréglages sont importés depuis
  **Préréglages → Importer du contenu Workshop**.
  La publication sur le Workshop nécessite le SDK Steamworks et n'est pas intégrée.
- **Plugins** — un dossier `plugins/` peut ajouter ses propres onglets, soit via un
  mappage `FRONTENGINE_TABS = {"name": WidgetClass}`, soit un point d'ancrage `register(registry)`.
  Lisez d'abord la note de confiance ci-dessus.

---

## Développement

```bash
pip install -r dev_requirements.txt
pip install -e .

python -m pytest tests/ -q          # the whole suite, headless (Qt offscreen)
```

La vérification statique utilise pyflakes (dans `dev_requirements.txt`), et un arbre propre n'affiche
rien du tout :

```bash
python -m pyflakes frontengine/ exe/ tests/
```

La suite de tests s'exécute entièrement hors écran et n'a besoin d'aucun affichage, carte son ni
caméra ; tout ce qui touche au monde extérieur prend une source injectable afin
qu'on puisse le tester avec une fausse.

- **Architecture** — [`architecture_explore.md`](../architecture_explore.md) cartographie
  chaque module, les couches, le contrat de superposition et les points d'extension.
  Lisez-le avant d'ajouter une page ou une superposition : plusieurs choses (le registre du
  centre de contrôle, sept dictionnaires de langue, sept arbres de documentation) doivent
  être mises à jour ensemble, et les tests l'imposent.
- **Contribuer** — voir [`CONTRIBUTING.md`](../CONTRIBUTING.md). Une fonctionnalité par
  pull request, tous les contrôles CI au vert.
- **Compiler l'exécutable Windows** — `python exe/build_exe.py`
  (Nuitka ; ajoutez `--onefile` pour un fichier unique).
  Par défaut, la compilation utilise tous les cœurs du processeur ; `--jobs N` limite les tâches parallèles (moins de mémoire), `--jobs -N` laisse N cœurs libres. Chaque release GitHub contient aussi cette compilation toute prête, `FrontEngine-<version>-windows-x64.zip` (le dossier standalone, sans `steam_api64.dll`).
- **Documentation** — les sources Sphinx dans `docs/`, publiées sur
  [Read the Docs](https://frontengine.readthedocs.io/en/latest/) dans les sept
  langues.

---

## Intégration continue et versions

Le travail suit `feature → dev → main`, et seule la dernière étape publie :

```
feat/xyz  ──PR──►  dev  ──PR──►  main
                    │              │
              CI, no release   CI + release
```

| Workflow | Trigger | Purpose |
| --- | --- | --- |
| `CI` (`ci.yml`) | Push / PR vers `main` ou `dev`, déclenchement manuel, ou appelé par `Nightly` | Compile, exécute les tests unitaires, puis construit un wheel à partir de *cette checkout*, l'installe et démarre l'application — sur Python 3.11 / 3.12, Windows |
| `Nightly` (`nightly.yml`) | Cron quotidien, déclenchement manuel | Appelle `CI`. La planification vit ici à dessein : GitHub désactive les workflows contenant un cron après ~60 jours d'inactivité, et cela emporterait sinon les contrôles de PR avec elle |
| `Release` (`release.yml`) | Une pull request **depuis `dev`** est fusionnée dans `main`, ou déclenchement manuel | Incrémente la version, la recommite avec `[skip ci]`, échange `stable.toml` → `pyproject.toml`, construit sdist + wheel, téléverse sur PyPI sous le nom `frontengine`, crée une version GitHub taguée `v<version>`, et avance `dev` en fast-forward |

La publication n'a lieu **que lorsque `dev` fusionne dans `main`**. Les fonctionnalités atterrissent sur `dev`
sans frapper de version, et une release est une pull request `dev → main` délibérée.
Une PR de fonctionnalité visant `main` par erreur fusionne quand même mais ne
publie pas — la direction de l'échec est une release manquante, pas une release non voulue.

Le segment de correctif (patch) s'incrémente automatiquement ; pour une version mineure ou majeure, exécutez
*Actions → Release → Run workflow* et choisissez le segment. Ce chemin réexécute aussi
une publication échouée sans nécessiter une nouvelle fusion.

Les versions vivent dans deux fichiers : `pyproject.toml` est le paquet de dev
(`frontengine_dev`) et `stable.toml` est le paquet publié (`frontengine`).

Un secret de dépôt est requis : `PYPI_API_TOKEN`, un jeton PyPI limité au
projet `frontengine`. Le workflow utilise `__token__` comme nom d'utilisateur twine, si bien que
seul le jeton lui-même a besoin d'être stocké.

---

## Sécurité

Signalez les vulnérabilités en privé. La politique, les versions prises en charge et les notes destinées aux opérateurs se trouvent dans [SECURITY.md](../SECURITY.md).

## Licence

Voir [`LICENSE`](../LICENSE). Les attentes de la communauté sont dans
[`Contributor_Covenant_Code_of_Conduct.md`](../Contributor_Covenant_Code_of_Conduct.md).

Les manifestes Workshop sont versionnés et validés avant utilisation. Les fichiers JSON de métadonnées inconnues ne sont pas considérés comme des préréglages. Les paquets refusent les chemins dangereux, le dépassement des limites de ressources et les collisions de noms de médias.

Les paquets de préréglages ne contiennent que les médias qu'une page a réellement choisis : les fichiers vidéo, image, GIF et son, l'image des particules, l'image, le script et le son de l'animal, et une page web qui ouvre un fichier local. Les textes, les libellés et tous les autres champs restent tels qu'ils ont été écrits, même s'ils nomment un fichier. Un paquet reste dans la limite de 4 096 fichiers et 256 Mio pour pouvoir être réimporté ; un export plus gros est refusé et un fichier déjà présent à la destination reste inchangé. Charger un préréglage dont le champ média est vide retire le fichier de cette page. L'écran de veille démarre aussi depuis une page image qui n'a qu'un dossier de diaporama contenant des images. La détection de réunion ne lève jamais un « Masquer de la capture » que vous avez activé vous-même, et sa notification indique quand certaines ou toutes les surcouches n'ont pas pu être masquées. Désactiver l'enregistrement du presse-papiers ou le temps d'écran arrête aussitôt la collecte ; si le choix ne peut pas être enregistré, une notification indique que le prochain lancement peut encore utiliser l'ancien réglage.

Préréglages → Gérer le Workshop ouvre le gestionnaire Steam ; Scène et Animal offrent aussi un accès. Windows x64 nécessite un client Steam connecté pour App 2793470 et steam_api64.dll. Publiez des scènes .fescene/JSON ou des ZIP de préréglages avec un aperçu PNG/JPEG de moins de 1 Mo. Les packs d’animaux en sprites ne sont plus publiés ni chargés ; ceux auxquels vous êtes abonné apparaissent comme non pris en charge. Les nouveaux éléments sont privés ; les mises à jour vérifient le propriétaire. Les envois affichent progression et accord, conservent les ID pour réessayer et continuent si la fenêtre est masquée. Vérifiez dans Steam tout résultat interrompu. Les abonnements sont validés et copiés dans des dossiers de versions séparés ; un conflit local permet de choisir la version téléchargée ou locale. Le chargement remplit la page correspondante ; lancez la lecture depuis celle-ci. Les préréglages nécessitent un nouveau nom. L’import hors ligne reste disponible. Pour Steam, ajoutez --steam-runtime CHEMIN_DLL à exe/build_exe.py ; la DLL accompagne l’exécutable, même avec --onefile. Le SDK et le fichier de développement steam_appid.txt sont exclus. Les packs de meubles et les thèmes de la maison des mascottes sont publiés depuis leur dossier de pack (seuls `pack.json`, la miniature et les images de meubles sont copiés) et un plan depuis son fichier, réécrit à partir de ses parties vérifiées pour qu’aucune mascotte, aucun nom, aucune pièce, aucun chat ni réglage ne l’accompagne ; les packs de contenu utilisés par un plan figurent dans son manifeste.

Windows inclut désormais winrt-Windows.Media.Control pour afficher titre et artiste via SMTC dans le widget de lecture ; l’ancien winsdk reste une alternative. Sans session multimédia, le résultat est vide ; le nom de l’application audio reste disponible en secours.

La construction de l’exécutable vérifie dépendances et versions avant compilation ; installez d’abord requirements.txt dans cet environnement.

Scène → Éditeur visuel propose liste et aperçu des calques image/GIF/texte, déplacement groupé, redimensionnement par le coin, position/taille/échelle/rotation/ordre/opacité, alignement, verrouillage, visibilité, duplication et 100 annulations/rétablissements (Ctrl+Z/Ctrl+Y). Exportez directement .fescene ; l’onglet Script permet aussi de modifier et appliquer le JSON. La lecture restitue taille, échelle, rotation et visibilité explicites. Le JSON externe ouvre un nouvel historique ; les champs existants restent intacts.

Ouvrez Commandes avec le champ de recherche de la barre latérale ou utilisez Ctrl+K / Ctrl+Maj+P dans FrontEngine. Recherchez dans la langue actuelle, les libellés anglais ou les noms stables ; les flèches sélectionnent et Entrée exécute. Navigation, capture, notes, filtre, Workshop et actions globales sont disponibles. Les actions préréglage/qualité acceptent une valeur. Favoris et 20 dernières commandes persistent ; paramètres et recherche ne sont pas enregistrés.

Les noms des extensions ne remplacent pas les entrées des pages intégrées.

Les pages des extensions chargées apparaissent aussi dans la recherche de commandes. Ouvrir un résultat revient à la page existante et conserve les données saisies.

Un nom exact dans la langue actuelle apparaît avant les favoris et les commandes récentes. Modifier la recherche sélectionne le meilleur résultat. Changer les favoris ou la langue sans modifier la recherche conserve la commande sélectionnée et son argument.

Les réglages sont regroupés en cartes : les actions courantes restent visibles et les commandes secondaires sont dans Autres actions. Afficher les réglages ouvre les outils avancés et les messages. Dans l’éditeur de scène, le canevas côtoie les onglets Propriétés, Aperçu et Animation. Les champs passent à la ligne dans une fenêtre étroite ; l’action du bas reste visible. La recherche affiche les favoris et les raccourcis. Après un échec, la saisie reste disponible pour réessayer ; changer de commande efface le paramètre précédent.

Texte → TXT / JSON / CSV local affiche un fichier UTF-8 avec champ et intervalle de 1–3600 secondes. JSON : /clé/index (ex. /build/tasks) ; CSV : en-têtes uniques, colonne affichée par lignes. Champ vide : fichier entier. Lecture en arrière-plan, une tâche par source, limite 1 MiB et 65 536 caractères. Les erreurs de fichier/champ, format, accès et taille sont explicites ; la correction rétablit automatiquement le résultat. Les préréglages gardent fichier/champ/intervalle. Une scène portable copie le fichier : partager le paquet partage cet instantané.

Outils → Palette de couleurs collecte les clics si la collecte est activée. Nommez/groupez, modifiez les hex exacts, recherchez, copiez et supprimez ; les échantillons récents sont réutilisables. Jusqu’à 512 couleurs et 50 échantillons distincts sont sauvegardés localement. Les noms sont uniques par groupe, sans distinction de casse ; les doublons sont refusés. CSS/JSON conservent RGB ; les collisions CSS reçoivent un numéro. Export atomique. Commandes ouvre aussi la palette.

L’export de palettes refuse les noms réservés aux réglages, au foyer, aux sauvegardes, aux fichiers temporaires et de verrouillage, ainsi que les fichiers de destination liés.

Préréglages → Versions des préréglages conserve jusqu’à 50 instantanés de réglages distincts par préréglage après redémarrage. L’enregistrement conserve les configurations précédente et nouvelle, sans doublons. La sélection affiche les différences de champs avec les réglages actuels des pages. L’aperçu applique exactement cette configuration aux contrôles ; Annuler, Échap ou fermer rétablit les réglages initiaux. Restaurer applique et enregistre la version ; les réglages des pages sont rétablis si l’application ou l’enregistrement échoue. Les instantanés contiennent les chemins des médias, sans copier les fichiers ; l’aperçu n’ouvre pas de superpositions. Les préréglages JSON/ZIP existants restent compatibles. L’historique, sous presets/.versions, est conservé après suppression pour réutiliser le même nom.

Compagnon → Identités enregistre une UUID, un nom, l’humeur, la satiété et l’affection propres à chaque animal en calques ou Puppet. Choisissez une identité enregistrée avant de le créer pour reprendre après redémarrage ; Nouveau compagnon recommence. Seule la première identité migre une fois les anciennes valeurs communes. Cloner copie les valeurs actuelles vers une nouvelle identité ; nourrir ne change pas les autres compagnons. Renommez, actualisez, exportez ou importez des sauvegardes JSON individuelles ; l’import crée toujours une nouvelle identité. Une identité ne peut être active qu’une fois. Les sauvegardes ne contiennent ni fichiers de ressources, scripts, ni historique de discussion ; les préréglages portables excluent les IDs locaux. Jusqu’à 256 identités sont conservées dans les réglages ; les changements de l’animal de bureau sont enregistrés après un bref délai et à la fermeture. Nourrir un puppet ne modifie que les valeurs sauvegardées, pas les mouvements ni la taille Rigora.

Exportez les sauvegardes des compagnons sous un autre nom de fichier. L’export refuse les noms réservés aux réglages, au foyer, aux sauvegardes, aux fichiers temporaires et de verrouillage, ainsi que les fichiers de destination liés.

Image → Comparer les images montre deux références dans une vue commune avec zoom et déplacement : côte à côte, superposition transparente, séparateur coulissant ou différence absolue RVB. Alignez en haut à gauche ou au centre sans redimensionner, ou ajustez B dans A en conservant les proportions. La molette zoome les deux ; le curseur règle l’opacité de B ou le séparateur. Transparence et marges sont comparées sur blanc ; noir signifie RVB identique. Seule la première image animée est utilisée. Décodage, alignement et calcul travaillent en arrière-plan, avec une seule demande en cours et uniquement la dernière sélection appliquée ; opacité/séparateur réutilisent les images. Limites : 64 MiB par fichier, 8 192 pixels par dimension et 16 777 216 pixels par image/canevas. Un échec conserve la paire précédente ; fermer libère les images et ignore les résultats tardifs.

Réglages → Règles ajoute priorité (-1000…1000), délai (0…86400 secondes entières), aperçu des conditions et historique de session. Les règles déclenchées vont de la priorité faible à forte, dans l’ordre du tableau à égalité ; les valeurs fortes passent en dernier. Le délai utilise une horloge monotone : une transition bloquée est consommée, et son expiration ne lance rien tant que les conditions restent vraies. L’aperçu vérifie les lignes non enregistrées sans action ni transition consommée. Les 200 derniers rapports gardent conditions, contexte et résultats envoyé/exécuté/échec/délai uniquement en mémoire. Les lignes nommées invalides empêchent l’enregistrement. Jusqu’à 200 règles ont des identités distinctes même avec le même nom ; les conditions non affichées survivent aux modifications. Les échecs déclarés sont enregistrés sans arrêter les règles suivantes.

Les règles chargent, lisent ou arrêtent une scène et affichent, masquent, déplacent ou changent l’opacité d’un calque nommé. Sélectionnez la ligne puis Choisir une scène / un calque pour parcourir JSON, .fescene ou .puppet et choisir l’écran principal/tous/un indice et un calque de l’éditeur. Un chemin vide lit la scène actuelle. Les fichiers sont lus en arrière-plan ; un candidat échoué préserve la lecture existante. La dernière demande remplace celles en attente ; les actions de calque suivantes attendent et échouent avec elle. Les calques verrouillés ou absents sont refusés. Les modifications sont annulables et actualisent la lecture ; opacité 0–100, position ±100000. Arrêter annule les demandes et ferme la lecture ; les ressources de l’éditeur restent jusqu’au remplacement ou à la fermeture. L’historique reflète le résultat asynchrone réel. Palette de commandes : chemin ou {"path":"scene.fescene","screen":"primary"}, clé du calque pour afficher/masquer, {"layer":"title","opacity":50} ou {"layer":"title","x":20,"y":30}.

Scène → Script → Modèles de scène (aussi dans la palette de commandes) propose Bureau de travail, Enseignement et Concentration avec texte traduit et modifiable. Prévisualisez, choisissez l’écran principal ou son numéro puis Appliquer et lire ; les proportions s’adaptent à la taille logique disponible. Les modèles incluent leurs ressources. Les ressources absentes sont indiquées par calque/champ/chemin et bloquent l’application. La transaction de scène remplace éditeur et lecture ; une préparation échouée préserve la scène précédente. Modifiez le texte, ajoutez des médias et exportez en JSON ou .fescene portable. Fermer la bibliothèque annule seulement sa propre application en attente. Concentration propose des rappels modifiables ; planification et minuteries restent des outils distincts.

Scène → Éditeur visuel ajoute vidéo, web, Puppet et audio aux images/GIF/textes. Activez explicitement les aperçus : huit sources maximum, muettes avant Écouter, suspendues si masquées, libérées en désactivant ou fermant. Images limitées à 1280 pixels par côté ; les erreurs sont affichées. La lecture des scènes nommées compose vidéos, surface propre du moteur web et images Puppet hors écran Rigora avec tous les calques visuels dans l’ordre z ; l’audio reste invisible. Double-cliquez un calque web/Puppet en lecture ou choisissez Interagir dans l’éditeur pour ouvrir la même fenêtre native. Puppet exige OpenGL natif et le moteur optionnel ; les aperçus n’exécutent pas de scripts et les animaux de scène utilisent un état temporaire. Les fenêtres web/vidéo/Puppet indépendantes restent disponibles. JSON/.fescene conserve tous les types et références pris en charge.

Outils → Enregistrement de zone propose GIF ou AVI muet (Motion JPEG), 1–20 ips, Pause/Reprendre et Annuler. Le statut affiche secondes effectives, images acceptées et ignorées. Les pauses ne comptent ni dans la lecture ni dans la durée ; arrêt possible en pause. AVI : une heure, 72 000 images et 2 GiB maximum ; GIF : 120 secondes/600 images. Les deux utilisent une file de trois images/64 MiB et une sortie atomique. AVI garde un JPEG et écrit l’index sur disque ; les intervalles ignorés répètent la dernière image. Erreurs de codage, taille ou disque et annulation préservent la destination existante. Pas d’audio.

Scène → Éditeur visuel → Chronologie édite x/y/opacité d’un calque déverrouillé, avec modèles de fondu et glissement. Temps uniques croissants : 0–3600 secondes, 128 images clés par calque ; opacité 0–100, position ±100000, linear ou smooth. Cellules vides : canal inchangé. Application annulable ; JSON/.fescene conserve les pistes. Parcourez, lisez, suspendez, reprenez ou relisez l’aperçu sans enregistrer les positions temporaires ; réinitialisez avant modification. Lecture : commandes propres et horloge monotone commune aux écrans. Masquage suspend le temps ; pause explicite conservée après affichage. Les médias suivent la pause ; relire concerne les pistes. Les actions de scène dissolvent un ancien instantané pendant 0,5 seconde, libèrent les moteurs et démarrent à zéro. Anciennes scènes compatibles.

Scène → Sortie indépendante affiche la scène de l’éditeur en 640×480, 1280×720 ou 1920×1080 pixels, indépendamment de position, masquage et DPI du bureau. Aperçu sans caméra ; envoi explicite avec pyvirtualcam et pilote compatible. Ouverture/envoi/fermeture sur un seul worker avec la dernière image RGB en attente ; appareil lent ignore les intermédiaires. Sans audio. IMAGE/GIF/TEXT et VIDEO/WEB/PUPPET natifs respectent l’ordre des calques ; SOUND invisible. Puppet exige moteur optionnel et OpenGL natif ; erreurs affichées. Jusqu’à 256 calques, huit sources natives et 16 mégapixels de raster total. Arrêt, Escape, fermeture ou modification libèrent moteurs et demandent fermeture caméra ; redémarrez après modification. Lecteurs fermés avant libération des paquets.

Outils → Modifier la dernière capture ouvre une copie indépendante avec recadrage, flèches, numéros, texte et masquage noir opaque. Glissez sur l’aperçu redimensionné ; coordonnées et sortie restent en pixels physiques. Annulation, réinitialisation et original en lecture seule. Copier/enregistrer PNG/épingler utilise toujours le même résultat aplati, même en vue originale. Masquage peint en dernier ; PNG sans original ni couches cachées. Capture brute séparée en mémoire. Sauvegarde PNG atomique. Limites : 16 mégapixels, 1000 marques, 2000 caractères/texte, 20 états d’annulation. Fermeture/remplacement libère le document.

Présentation → Tableau possède des pages éditables indépendantes, modes dessin/sélection, multiséléction Maj, déplacement/suppression de traits et 20 états d’annulation au total. Bouton central déplace, molette zoome ; sélection/mouvement en coordonnées de toile, vue propre à chaque page. Sauver/ouvrir .fewhiteboard JSON versionné conserve traits vectoriels/vues pour poursuivre les éditions. Un travailleur valide et lit/écrit ; erreurs préservent tableau/fichier. PNG de page exclut contrôles/sélection/transformation, avec marges de plume complètes. Limites : 50 pages, 2000 traits/page, 100000 points, huit MiB JSON ; PNG 8192 pixels/côté et 16 mégapixels. Fermer/Escape annule les écritures et ignore les lectures tardives. Les commandes du tableau blanc restent au-dessus de la toile et lisibles lors du changement du moteur de rendu.

Réglages → Historique d’images est facultatif séparément et désactivé ; ouvrir ne surveille ni ne lit le presse-papiers. Appliquer active capture et stockage SQLite local optionnel. 10–200 images, 8–128 MiB de PNG ; favoris protégés mais comptés dans les limites, nouveaux éléments refusés si favoris pleins. Chaque image : 16 MP/huit MiB encodée. Un travailleur compresse, crée miniatures et écrit ; dernière image en attente, résultats regroupés, intermédiaires ignorés si lent. Favoris/suppression/effacement, copie originale, épinglage et tableau en mémoire. Effacer inclut favoris et libère pages ; désactiver stockage supprime base, historique courant en mémoire conservé. clipboard-images.sqlite3 près des réglages, base jusqu’à 132 MiB plus journaux temporaires possibles. Aucun envoi/OCR automatique. Quitter déconnecte et demande nettoyage asynchrone.

Outils → OCR en direct affiche le texte près d’une zone fixe. Initialement manuel/local ; auto explicite 5–60 secondes, copie texte actuel/historique, vingt résultats uniques en mémoire. Identique/vide non dupliqué. Quatre fenêtres, un job chacune, capture 16 MP/huit MiB encodée, 20000 caractères ; tâches lentes sautent demandes. Local n’appelle jamais cloud même avec consentement global. Repli cloud explicite utilise consentement capture/identifiants ScreenTextService et vérification séparée ; aucun dialogue automatique/traduction/envoi de texte. Chaque actualisation cloud peut envoyer la zone. Chevauchement refusé contre rétroaction. Windows/X11 : Qt local écran ; Mac : capture native asynchrone unique, flux arrêté après image. Masquer arrête capture/minuteurs ; fermer/Escape libère sources/historique, ignore résultats tardifs sans attendre. Requête API déjà envoyée peut finir. Nettoyage collectif inclut fenêtres ; pas de reprise capture automatique.

Paramètres → Historique et recherche de captures nécessite une activation séparée ; ouvrir ne conserve/reconnaît rien. Seulement les captures de zone explicites des Outils, OCR locale en worker sans presse-papiers ni cloud. Recherche sans casse ; échec OCR conserve l’image avec motif en infobulle. Date locale exacte YYYY-MM-DD, champs vides pour tout. Copie, épinglage, tableau de références, favoris et suppression. Option capture-history.sqlite3 près des paramètres : 10–200 captures / 8–128 MiB PNG, 16 MP/huit MiB par image, base 132 MiB maximum plus journaux. Supprimer retire le texte, vider inclut favoris, arrêter conservation supprime la base. Dernière capture en attente uniquement ; fermer abandonne attente/résultats sans attendre l’OCR active.

Widgets → Tâches et calendrier propose coches, échéance locale facultative et import UTF-8 .ics local de VEVENT/VTODO individuels. Aujourd’hui montre tâches inachevées sans date/du jour/en retard et événements chevauchants ; fins de journée entière/minuit exclusives. IANA TZID connue via Qt, UTC affiché localement, flottant local et date inchangée. DST : première occurrence répétée, décalage avant trou ; jours DURATION nominaux locaux. UID+RECURRENCE-ID met à jour, SEQUENCE inférieure ignorée, coches conservées, CANCELLED supprime. Repli/TEXT pris en charge ; liens/alarmes/pièces jointes jamais ouverts. RRULE/RDATE/EXDATE/zones inconnues refusés atomiquement, exporter occurrences seules. tasks.json près paramètres : 500 éléments/quatre MiB, titre 1000/description 2000 caractères, écriture atomique conserve ancien en cas d’erreur. Import quatre MiB/ligne 8192 caractères, sans réseau/sync/alarmes. Worker différé sérialise fichiers, fermer arrête timers/résultats tardifs. Aujourd’hui enregistré dans fermeture/masquage global, ouverture explicite sans restauration automatique ; données durables.

Traces d’annulation comptent dans les 500 et empêchent les anciens imports de ressusciter les événements. Effacer tout confirme puis retire tâches, événements et annulations. Aujourd’hui utilise le dessin logiciel Qt ordinaire pour ne pas couvrir ses commandes.

Paramètres → Bibliothèque de ressources : images/GIF, textures .puppet, scènes JSON/.fescene avec miniatures statiques, tags, recherche sans casse et favoris. Aucun copier/supprimer/exécuter ; oublier retire catalogue. asset-library.json près paramètres : 200 éléments/un MiB, 32 tags de 40 caractères ; image 64 MiB/16 MP, archives 256 MiB, scènes 256 couches. Scène statique avec substituts média, Puppet première texture. Références : scène actuelle, presets locaux actifs, JSON enregistrés (200 presets/16 MiB), chemins manquants conservés. Relocaliser vérifie même type puis confirme références précises, édition annulable de scène actuelle et réparation JSON/presets modifiables dans espace local et catalogue. Texte littéral, historique immuable, paquets, scènes externes/Workshop restent protégés ; copies importées locales possibles. Modifications concurrentes arrêtent. 50 fichiers/16 MiB protégés par journal atomique .asset-relink.json ; récupération avant prochain job, conflits conservent journal. Verrou OS .asset-library.lock protège autres instances. Worker différé décode/lit/écrit ; fermer annule écritures en attente et restaure édition actuelle non modifiée, ignore résultats tardifs. Relancer lecture après changement de chemin.

Centre de contrôle → Suivre une fenêtre choisit overlay enregistré de premier niveau et cible Windows visible. Décalage initial proportionnel suit déplacement/taille ; taille logique overlay, position physique sans activation/redimensionnement, bornée au moniteur, vérifiée 250 ms. Minimiser masque ; retour respecte masquage manuel/global ; fermer/masquer/perdre identité détache. Propriété unique réversible + PID/thread bloque réutilisation HWND ; UIPI/cible élevée peut refuser. Détacher avant nouveau décalage. 64 liaisons temporaires sans restauration ; fermer/tout fermer/quitter retire cookies/arrête timer. Adaptateur Windows vérifié uniquement, autre plateforme indique raison. Fenêtres propres sur écran 125% vérifiées ; DPI mixtes multi-écran nécessitent second écran.

Centre de contrôle → Profils de moniteurs sauvegarde/restaure combinaisons matérielles (20 profils/200 fenêtres/512 KiB, monitor-profiles.json local). Positions proportionnelles suivent résolution/principal/DPI, tailles logiques conservées ; combinaison inconnue ramène fenêtres au principal. Automatique opt-in séparé, regroupement 500 ms des overlays/événements Qt, aucun réglage système modifié. Matériel ambigu signalé ; mêmes type/nom exclus mais ramenables. Plein écran/scènes/suivi exclus ; aucun overlay créé ni handle deviné. Coordonnées Qt logiques uniquement. Vérifié nativement sur un écran Windows 125% ; branchement/débranchement, principal et DPI mixtes nécessitent matériel supplémentaire.

Composition logicielle statique garde une image ≤16 MP ; contenu/DPR, transformation, opacité, ordre, clip, taille/DPI invalident. Pas de repaint si inchangé, animation/vidéo restent actives ; GPU readback inchangé. Quitter/Tout fermer partagent sources : fermer une fois avant vider, réinitialiser fonds, cleanup avant assets. Timer non bloquant conserve Qt pendant fin des jobs locaux annulés. Manifest API v1 ; examples/plugins/clock montre QWidget avec overlay_widgets, release_overlay_resources/shutdown facultatifs, get_state/set_state. Préréglages des plugins chargés sous plugin:<nom page>, rollback transactionnel, sans charger code. Copier exemple dans plugins/, activer et approuver digest ; pas de sandbox OS. Benchmark : py -m benchmarks.scene_composition --output build/scene-benchmark.json, --baseline-file fiable optionnel compare pixels ; procédure/données docs/benchmarks/README.md.

Aide → Capacités plateforme lit prérequis/derniers échecs sans capture/écoute. Linux : pulseaudio-utils (parec), PulseAudio/PipeWire-Pulse ; moniteur sortie défaut pour spectre/réaction, micro défaut pour lèvres. Contrairement au peak Windows, vrais samples Linux ; première requête activée démarre worker/enfant propre, 2048 float nettoyés en RAM, périmés jetés, sans fichier/transfert. Stop/fermer/quitter termine enfants propres sans join GUI ; erreurs appareil/serveur/droits visibles. Géométrie/layout/topmost/moniteur Linux via python-xlib installé Linux, EWMH/XRandR physique, opacité exige compositor. X11 pynput exige DISPLAY/accès ; fenêtres natives Wayland positionnement/arbitraire et entrée desktop-wide impossibles même Xwayland, UI explique/refuse restauration. Autres apps Wayland non globalement surveillées. Validation protocole sur serveurs X11/Wayland isolés et Pulse virtuel ; audio physique/multimoniteur Linux et Mac restent en attente.

Le compteur arrête sa capture dans les 1,25 seconde suivant la fin des lectures réactives ; une nouvelle lecture activée peut la relancer.

Les builds Windows partagent --preset et --debug avec la CLI Python. Pour vérifier le paquet natif, installer Rigora dans l’environnement de build ; décodeurs Pillow et données Rigora installées sont inclus. Générer les entrées locales : `py tests/integration/scene_build_fixtures.py FIXTURES --puppet SAMPLE.puppet` (PyAV pour la vidéo). Sur bureau natif, lancer `FrontEngine.exe --verify-scene-build FIXTURES REPORT` avec un nouveau dossier rapport. Le test fixe isole les paramètres temporairement, garde les aperçus muets et ouvre seulement ses fenêtres scène/éditeur. Il vérifie sept types, JSON ancien/versionné, export/rechargement, GIF animé, interaction web, annuler/rétablir, pause/reprise et libération ; écrit result.json et PNG puis quitte. Aucun script Python fourni n’est exécuté. Vérifier rapport et code de sortie ; runtime/rendu natif absent échoue explicitement.

Sélectionnez une identité sur la page Animal et ouvrez « Personnaliser l’animal », également accessible depuis son menu. Chaque identité conserve sa taille (16–512), sa vitesse (1–20), son comportement au sol/en promenade/en poursuite, l’escalade des murs, la position sur les fenêtres, les bulles, le volume (0–100), le calme pendant la saisie, le repos automatique, les lancers et les interactions sociales. « Utiliser les réglages de la page » hérite des réglages de présentation de la page ; le clonage et l’importation conservent les réglages individuels. « Appliquer » enregistre atomiquement avant de mettre à jour l’animal actif. « Annuler » ne change rien ; le rétablissement des réglages attend « Appliquer ». Un échec ou conflit conserve le brouillon. Puppet désactive les commandes non prises en charge et n’applique que la taille, les bulles et le calme pendant la saisie parmi les réglages de présentation. La garde-robe native et les illustrations en couches restent à réaliser.

Identités des animaux → Garde-robe ouvre un aperçu animé distinct des personnages installés. Installer un dossier vérifie layered-pet.json et copie les ressources dans pet-assets près des paramètres locaux. Choisissez les éléments de tête, cou, corps et dos, les actions et la direction, puis enregistrez jusqu’à 20 tenues par identité. Équiper un élément remplace ce qui occupe les mêmes emplacements et le nomme ; Annuler le rétablit. Seules les pièces adaptées à la morphologie actuelle sont proposées ; celles sans toutes les animations apparaissent désactivées. Essayer une pièce joue une courte présentation, et Épingler pour comparer garde l’apparence actuelle à côté du brouillon. Un animal déplacé ou en pleine interaction change de tenue une fois terminé. Un animal qui n’a pas encore de personnage est invité à en choisir un d’abord. Appliquer enregistre et actualise l’animal sur le bureau ; Annuler abandonne les modifications depuis la dernière application. Les ressources manquantes restent référencées ; réparez-les puis actualisez. Puppet ne prend pas en charge ces vêtements en calques. Ajouter le personnage intégré dessine l’un des six personnages INKSIDE (MOCHI, MOSS, PIP, BOLT, INK ou GILL) avec trente pièces de garde-robe issues de quatorze tenues, ajustées à sa morphologie, puis les installe en arrière-plan avec la même validation ; fermer la garde-robe annule. Chaque personnage propose des variantes d’yeux, de bouche et de trois parties du corps ainsi que des zones recolorables, et chaque pièce suit toutes ses animations. Les noms des parties et des vêtements suivent la langue de l’interface. La garde-robe intégrée compte dix-neuf tenues en 43 pièces, dont Balade d’hiver, Cuisine, Fête, Jour d’école et Jour de plage ; chaque pièce va à tous les corps intégrés. Ouvrir la garde-robe d’une mascotte portant un personnage intégré ajoute de lui-même les vêtements d’un FrontEngine plus récent.

Les personnages intégrés marchent, grimpent et prennent chaque pose à partir de leurs calques, si bien que vêtements, pièces modifiées et couleurs restent toujours ajustés.

Les animaux de bureau passent toujours par le dessin Qt ordinaire, quel que soit le rendu des superpositions : un animal déplace sa fenêtre à chaque pas, et sur le chemin GPU ses images d’animation cessaient de changer pendant le déplacement.

Les animaux prennent des poses adaptées : le mode Travail les fait s’asseoir, passer en Repos joue un court endormissement et en sortir un réveil. Jouer, la balle, le rapport et le chat coûtent un peu d’énergie ; sous 20, un animal inactif s’assoit même sans repos automatique et obéit toujours à chaque commande. L’atterrissage après un dépôt ou un lancer, la saisie d’une balle lancée et la rencontre d’un autre animal affichent de brèves réactions d’atterrissage, d’attrape et de salut sans interrompre le déplacement, les jouets ni vos commandes. Les personnages tiers sans ces clips utilisent leur animation d’attente ou de sommeil. La toilette se termine par un étirement, et des animaux qui se croisent sans cesse se saluent au plus une fois par minute.

La relation grandit avec l’affection en quatre étapes : Nouvelle rencontre, Familier (20), Proche (100) et En harmonie (250). L’étape apparaît dans l’état. Chaque étape a sa salutation, les animaux proches font signe et ceux en harmonie sautent de joie ; atteindre une étape la fête une seule fois, et rien n’est verrouillé ni perdu. Un animal enregistré rappelé dit bon retour, et Fermer depuis son propre menu fait un signe d’adieu avant de fermer la fenêtre. Les Puppet distinguent maintenant clic et glisser comme les animaux en calques : un clic salue au relâchement et seul un déplacement au-delà de la distance système déplace la fenêtre, sans récompense.

Personnaliser l’animal règle aussi le Bavardage (Désactivé, Rarement, Normal, Souvent) pour les phrases que l’animal lance seul et l’Amplitude des animations (Calme, Normal, Vif) pour la pulsation audio et les courtes réactions d’atterrissage et d’attrape, indépendamment des bulles et du volume. Les réponses à vos actions restent affichées sans bavardage. Les Puppet appliquent le Bavardage aux répliques programmées du script. Les présentations enregistrées avant restent valides et utilisent Normal pour les deux.

La liste d’interactions du gestionnaire propose aussi les commandes de menu de l’animal actif choisi : photo, état, rappel, discussion si un service est connecté, cloner et fermer, ainsi que chaque mouvement et expression d’un modèle Puppet. Tout le menu contextuel est donc accessible au clavier.

Utiliser le personnage intégré, sur la page Animal, installe en arrière-plan le personnage INKSIDE choisi avec sa garde-robe et le sélectionne comme source. Démarrer crée alors un animal portant ce personnage : il peut être habillé dans la garde-robe et garde sa tenue s'il porte déjà ce personnage. Utiliser le modèle Puppet intégré, juste à côté, produit toujours la version Rigora Puppet. Le personnage lui-même est installé en premier : un animal lancé depuis une carte apparaît en une ou deux secondes ; ses vêtements finissent de s'installer en arrière-plan, et la garde-robe ajoute à l'ouverture ceux qui manquent encore.

Utiliser le modèle Puppet intégré, sur la page Animal, dessine en arrière-plan le personnage INKSIDE choisi comme modèle Rigora .puppet : tête, bras, queue et corps riggés, dix mouvements, trois expressions et un script qui y associe les actions du compagnon. Il est enregistré dans pet-assets/puppets et choisi comme source avec son script ; Démarrer le lance comme animal Puppet.

Avec plusieurs écrans à des échelles différentes, un animal déplacé ou ramené sur un autre écran garde sa taille, reste dans la zone de travail de cet écran et s’y promène. Les bords de fenêtre des écrans mis à l’échelle sont mesurés dans les mêmes coordonnées que l’animal, qui se pose donc exactement sur les fenêtres.

La garde-robe propose les zones de couleur déclarées par le personnage ou le vêtement. Choisissez une zone et une couleur, ou rétablissez la couleur originale. Seuls les calques de masque désignés sont colorés ; les contours et autres détails sont conservés. Les couleurs sont prévisualisées avant application et sauvegardées par identité et tenue, y compris à l’export/import. Sans zones déclarées, ces commandes restent désactivées.

Si l’enregistrement échoue à la fermeture, l’animal reste ouvert avec son état et le minuteur de nouvelle tentative. Tout fermer conserve les animaux non fermés ; quitter attend la réussite de leurs enregistrements avant de libérer les ressources. L’affection est plafonnée à la limite du format pour que les récompenses suivantes ne rendent pas le profil impossible à enregistrer.

Salutations et poursuites exigent deux animaux visibles en mode jeu, sans interaction en cours, avec les échanges autorisés, sans transport ni pause de saisie. Les animaux indisponibles quittent les cibles et rôles. Le jeu se suspend sous deux participants admissibles et reprend à leur retour. Désactiver les bulles masque le texte, sans supprimer les récompenses sociales.

Le minuteur de concentration place les animaux visibles sans interaction en mode Travail, puis Repos pendant les pauses. Arrêter rétablit les modes précédents sauf modification manuelle. Chaque tour terminé donne une seule fois 3 points d’affection et 5 d’humeur aux compagnons visibles admissibles ; arrêt anticipé ou masquage ne donne aucune récompense. Travail/Repos supprime les bavardages spontanés. Le minuteur utilise un temps écoulé monotone, indépendant de l’horloge système.

Au début de la concentration, les compagnons sont placés en bas à droite de leur écran si la place suffit. L’arrêt restaure leur position précédente seulement sans déplacement ni changement de mode manuel.

Les personnages en calques peuvent proposer des variantes de visage et de corps. La garde-robe les prévisualise par animal ; Appliquer les enregistre, et les tenues conservent personnage et éléments. Chaque variante doit couvrir toutes les images d’animation. Les graphismes définitifs des six personnages restent à produire.

Le menu des animaux en calques propose une photo : figer l’apparence actuelle ou choisir une pose en calques, puis enregistrer un PNG transparent. Aucun pixel du bureau ni bulle de dialogue n’est inclus. Les photos Puppet utilisent un moteur Rigora compatible et initialisé pour une image transparente figée, sans capture du bureau. La validation GL native reste à faire.

Pour les animaux en calques, choisissez Caresser puis déplacez le pointeur en aller-retour. Trois mouvements nets déclenchent une réaction ; les petits tremblements ne comptent pas. Déplacement et jeu social sont suspendus. Quitter, masquer, changer de mode ou terminer annule la caresse inachevée. Les récompenses exigent achèvement et délai de récupération.

Les animaux en calques peuvent lancer et ranger une balle. Glissez puis relâchez pour relancer, clic droit pour ranger. L’animal la rapporte près du départ ; le retour donne 1 affection avec 30 secondes actives de récupération. Travail/repos, autres interactions, masquage, calme pendant la saisie ou délai dépassé annulent sans récompense. Les Puppet rapportent aussi la balle (voir plus bas).

Les animaux au sol quittent les rebords pour chercher la balle. Les perchoirs de fenêtre sont suspendus pendant le jeu puis réactivés ; le retour se fait au sol près de la position horizontale initiale.

Le point lumineux est une petite cible déplaçable à portée limitée. Les animaux au sol suivent au sol. Relâchez la cible et laissez l’animal l’atteindre pour lancer une courte réaction de jeu, récompensée après achèvement selon le délai existant. Clic droit ou Ranger termine. Une seule balle ou lumière par animal.

Le clonage utilise le personnage/modèle, l’apparence, les préférences et la bibliothèque de l’animal source, même après un autre choix dans les réglages. Le clone reçoit une nouvelle identité ; ses modifications ne changent pas l’original. Les clones Puppet gardent script, paramètres et expressions actives.

Une concentration terminée admissible déclenche brièvement celebrate puis Repos. Une tenue modifiée déclenche outfit_show. Ces réactions durent deux secondes actives, sans récompense supplémentaire ni sauvegarde ; actions ou modes manuels les interrompent. Les animations absentes utilisent idle. Les graphismes finaux et la correspondance Puppet restent à faire.

Sélectionnez une identité active puis Ramener l’animal pour le placer dans la zone utile de l’écran choisi. Les animaux cachés réapparaissent, interactions inachevées et jouets s’arrêtent, les limites physiques des animaux en calques suivent l’écran. Apparence et valeurs restent intactes. Démarrez les inactifs et réduisez les trop grands.

Les scripts Puppet peuvent utiliser frontengine_actions pour relier les états aux mouvements et expressions existants. Les noms sont validés avant démarrage ; aucune animation n’est devinée. La fin libère les effets de réaction en gardant les choix manuels. Format : docs/formats/puppet-companion-actions.md. Validation visuelle native en attente.

Après le choix de caresser, Puppet attend des allers-retours du pointeur. Sortir, Échap, masquer, changer de mode ou immobiliser annule la caresse inachevée. Le déplacement de la fenêtre est bloqué pendant la caresse. Validation native des gestes en attente.

La garde-robe propose six couleurs rapides pour la zone déclarée sélectionnée. Prévisualisez puis appliquez ; Annuler conserve l’apparence enregistrée. Le choix libre et la couleur par défaut restent disponibles.

Les menus des animaux en calques et Puppet proposent quatre friandises fictives sans déposer de fichier. Fin du repas, satiété et délai restent communs. Nourrir termine la caresse sans récompense si elle est inachevée ; l’animal en calques range son jouet.

Chaque animal peut enregistrer deux friandises différentes, préférée et moins aimée. Seule l’humeur après le repas change ; satiété, affection et délai restent identiques. Les modifications en cours de repas prennent effet au suivant. Les anciens profils sont neutres. food_like et food_dislike sont optionnels ; animations finales en attente.

Les animaux en calques suivent un repère proche déplaçable avec Viens ici. Le mode sol reste au sol ; les modes libres se déplacent sur deux axes. L’arrivée déclenche une salutation avec son délai habituel. Clic droit ou Fin de l’interaction annule, comme travail/repos, masquage, repas ou nouveau jouet.

La zone des identités propose une liste d’interactions et un bouton pour l’animal actif sélectionné. Le clavier permet salut, courte caresse, toilettage, friandises, jeu/travail/repos ou annulation. La caresse utilise les règles temporisées sans geste du pointeur. Un animal masqué ou inactif n’est pas lancé.

Changer la langue avec la garde-robe ouverte actualise les choix Aucun, Manquant et Valeurs par défaut. Les couleurs, pièces, noms de tenues non appliqués et la position de l’aperçu sont conservés. Les noms fournis par les auteurs restent inchangés.

Pour définir une destination au clavier, choisissez Viens ici dans la gestion des animaux et saisissez les décalages horizontal/vertical en pixels logiques. Les valeurs négatives signifient gauche/haut. La destination reste proche ; le mode sol ignore le décalage vertical. Exécuter lance l’appel, terminer l’interaction l’annule. Les animaux occupés ou non compatibles gardent leur interaction.

Puppet accepte aussi Viens ici depuis son menu ou les décalages clavier du gestionnaire. La fenêtre entière et le repère restent dans la zone de travail. Le centre atteint la cible pendant une demi-seconde avant la salutation commune. Déplacement manuel, soins, modes, masquage, changement de taille ou de zone et commandes du modèle annulent l’appel. Une réaction walk déclarée est utilisée, sinon l’apparence native reste intacte. Le minuteur ne tourne que pendant l’appel. Validation GL/focus native en attente.

Puppet peut poursuivre un point lumineux déplaçable depuis son menu. Le gestionnaire permet aux animaux en calques et Puppet de placer ce point au clavier. Relâché près de l’animal pendant une demi-seconde, il lance le jeu commun de trois secondes ; l’affection arrive seulement à la fin, avec le délai normal. Appel et lumière partagent une cible. Ranger, terminer, soigner, déplacer manuellement, changer de mode ou masquer annule.

Le menu Puppet propose aussi Lancer une balle, et les gestionnaires des animaux en calques et Puppet peuvent la lancer pour l’identité choisie. Physique, relance par glisser, rangement par clic droit, 1 affection et 30 secondes de récupération sont partagés avec les animaux en calques ; la fenêtre Puppet poursuit la balle, la ramasse et la rapporte à son centre d’origine, sans quitter la zone de travail. Chaque relance redémarre le délai. Balle, lumière et Viens ici partagent une cible : en lancer un remplace l’autre. Soins, déplacement manuel, changement de mode ou masquage annulent sans récompense. L’animation de rapport dédiée reste à faire.

Le sélecteur de mode des réglages du foyer reste disponible lorsque le mode Réunion sélectionné manuellement masque la bande du bureau. Annuler et rétablir disposent d’un historique par pièce. Si des meubles sont indisponibles ou ne tiennent plus, la disposition et l’historique sont conservés pour réessayer. Échap annule l’aménagement et le dessin des zones. Les photos successives sont enregistrées dans des fichiers distincts. Les événements uniques restent mémorisés après leur sortie de l’historique récent, et les améliorations payées des postes sont conservées si un pack de meubles manque temporairement. Les anciennes sauvegardes ne peuvent récupérer que les événements qu’elles contiennent encore.

Si le travail autonome ne peut pas commencer faute de matériaux, faute de poste de travail ou parce que celui-ci est occupé, la fiche du résident conserve le motif pendant l’activité de loisir choisie à la place. La reprise du travail efface le motif précédent.

Si une commande en attente est refusée à son exécution parce que les conditions ont changé, la fiche du résident conserve le motif pendant l’activité de remplacement. La prochaine activité acceptée l’efface.

Une commande manuelle de travail en attente signale aussi, au démarrage, les matériaux manquants et les postes absents ou occupés. Le motif apparaît sur la fiche du résident. Après résolution du problème, la commande peut être réessayée.

La scène du foyer et sa barre d’outils restent sur des lignes distinctes lorsque la hauteur de la liste des éléments en attente change.

Un travail terminé affiche brièvement une coche sur le poste, y compris après la dernière unité de la tâche. Un poste rangé avant l’affichage de l’événement ne reçoit aucune marque.

Sac à dos, Objectifs, les liens des éléments en attente et la navigation de la barre du bureau font défiler l’onglet choisi du foyer pour le rendre visible, même s’il était déjà sélectionné. La navigation rend aussi le contenu choisi visible lorsqu’elle est utilisée dès l’ouverture de la page du foyer.

Le souhait de jouer se réalise seulement quand cet animal termine son jeu. Le souhait de partager un repas concerne les animaux qui mangent à la même table, pas les spectateurs ni les jeux communs. Un jeu interrompu ne donne pas de récompense ; les souhaits et délais enregistrés sont conservés.

Le foyer géré et le foyer en aménagement libre conservent des historiques et des compteurs de messages non lus distincts pendant la session. Revenir à un foyer restaure ses messages et leur état de lecture ; un changement échoué conserve la boîte actuelle. Un nouveau foyer commence avec un historique vide.

L’aménagement libre conserve les activités, les objets et la progression locale sans gagner ni dépenser de pièces. Les prix, récompenses et notifications en tiennent compte. Charger une ancienne sauvegarde de ce mode remet le solde à zéro en conservant les objets et l’historique des transactions ; le solde des foyers gérés reste inchangé.

L’anniversaire de chaque résident est célébré une seule fois tous les sept jours de jeu depuis son arrivée. Le passage à minuit ou la réouverture de la sauvegarde ne répète ni le bonus d’humeur ni le message pour le même anniversaire.

Les noms des résidents visibles restent dans la vue du foyer et la bande du bureau, même sur les bords. Les noms longs sont abrégés avec des points de suspension et leur fond suit le texte affiché.

Les bulles d’activité restent dans la bande du bureau sur les deux bords ; les textes trop larges sont abrégés. Les bulles des résidents hors de la zone visible sont masquées. Les modes Concentration et Réunion masquent immédiatement les bulles déjà affichées.

La consigne de dormir se poursuit par du repos après le retour dans la zone du lit attitré, même si l’énergie reste élevée. Arrêter ou donner une autre consigne annule le trajet. Si le lit est rangé pendant le trajet, l’animal fait une sieste au sol à son arrivée.

Sélectionner un résident d’une autre zone affiche cette zone dans la vue d’ensemble du foyer. Sélectionner un résident de la zone actuelle ou annuler la sélection conserve la vue d’aménagement actuelle.

Si l’enregistrement du profil échoue lors du départ, le résident reste sélectionné pour permettre une nouvelle tentative une fois l’accès en écriture rétabli. Si l’arrivée d’un animal enregistré ou nouveau est refusée, la sélection actuelle est également conservée ; le nouvel arrivant n’est sélectionné qu’après une installation réussie.

Si le profil d’un nouvel animal ne peut pas être enregistré, un message d’erreur apparaît et aucun résident n’est ajouté. Rétablissez l’accès en écriture puis réessayez avec Nouvel animal. Lors de la création du premier foyer, le foyer vide reste utilisable et une nouvelle tentative ne redonne pas le kit de départ.

Le changement de langue actualise aussi les choix de qualité, de mode de mesure, de lecture de texte, de forme du cadre de caméra et de style du spectre. Les valeurs sélectionnées restent inchangées ; changer de langue n’applique aucun autre réglage aux outils.

Changer la langue de l’interface met aussi à jour les choix d’outil de transformation, d’axe, d’espace de coordonnées, de projection et de type de lumière dans l’éditeur 3D. Les valeurs sélectionnées, le contenu de la scène et l’historique d’annulation restent inchangés.

Les libellés des sous-onglets de script de scène et de médias suivent aussi la langue de l’interface, sans changer l’onglet sélectionné ni recréer sa page. Le contenu de la scène et l’historique d’annulation sont conservés.

Changer la langue de l’interface actualise les choix d’écran cible et l’indication des fichiers récents. Les écrans cibles, noms et chemins des fichiers et valeurs sélectionnées restent inchangés, y compris après le rechargement de la liste des fichiers récents.

Les indications de durée automatique et d’absence de parent dans l’éditeur 3D suivent la langue de l’interface. La durée et les relations parent-enfant restent inchangées, même après avoir sélectionné un autre objet puis être revenu.

L’ajout d’un personnage intégré affiche la progression de la création et de l’installation validée du personnage et de ses vêtements. Le pourcentage indique les étapes terminées, pas le temps restant. La barre disparaît après réussite ou échec. Fermer la garde-robe annule le travail restant.

Les messages d’interaction apparaissent au-dessus du bouton d’exécution, près du focus clavier. Dans les fenêtres étroites, les titres de section et les boutons de détails passent à la ligne. Les champs d’identité et d’interaction gardent une largeur minimale lisible et passent sous leur libellé si nécessaire. La sélection, les valeurs et les commandes sont conservées.

Les champs de personnalisation exposent leurs libellés visibles via l’accessibilité Qt. Les noms des friandises préférées ou détestées, de la taille, de la vitesse, du volume, du comportement, du bavardage et de l’amplitude des animations suivent la langue de l’interface.

Les champs de garde-robe et de photo exposent leurs libellés visibles via l’accessibilité Qt, notamment les emplacements de vêtements, les tenues enregistrées, la pose et son instant. Ces noms suivent la langue de l’interface sans modifier le brouillon ni la photo.

L’option « Pose capturée » suit la langue de l’interface sans changer la pose sélectionnée, son instant ni la photo.

Si la fenêtre photo se ferme pendant le choix de l’emplacement, le chemin retourné est ignoré. Aucune nouvelle photo n’est écrite et les fichiers existants restent inchangés. Une fenêtre photo fermée refuse aussi les demandes ultérieures d’enregistrement.

Fermer la garde-robe pendant le choix d’un dossier ou d’une couleur annule le résultat retourné. Aucune installation ne démarre et aucune couleur ne change. Les demandes ultérieures de sélection de cette garde-robe fermée sont aussi ignorées.

Si l’éditeur de capture se ferme pendant le choix de l’emplacement d’enregistrement, la destination est ignorée sans créer ni écraser de fichier. Le fermer pendant la saisie de texte ignore aussi le texte renvoyé. Annuler uniquement la boîte de dialogue d’enregistrement ou de texte permet de réessayer dans l’éditeur.

Si la bibliothèque de ressources se ferme pendant le choix d’un fichier ou d’un dossier, le choix renvoyé est ignoré. La fermer pendant la confirmation d’une nouvelle liaison empêche aussi cette confirmation de soumettre des modifications. Annuler uniquement le sélecteur ou la confirmation permet de réessayer dans la bibliothèque.

Si l’éditeur de tâches se ferme pendant le choix d’un calendrier ou la confirmation de suppression de toutes les tâches, le choix renvoyé est ignoré et les tâches enregistrées sont conservées. Annuler uniquement le sélecteur ou la confirmation permet de réessayer. Après sa réouverture, l’éditeur reste synchronisé avec la liste partagée.

Dans la palette de couleurs, Tab et Maj+Tab déplacent le focus entre le tableau et les autres commandes ; les flèches changent de cellule. Fermer la palette pendant le choix du chemin d’exportation CSS ou JSON ignore la destination sans créer ni écraser de fichier. Annuler uniquement le sélecteur permet de réessayer, y compris après la réouverture de la palette.

Si les paramètres de télécommande se ferment pendant le choix du chemin d’exportation du certificat public, la destination est ignorée. Cet export ne crée ni certificat ni fichier de sortie et n’écrase aucun fichier existant. Annuler uniquement le sélecteur de fichiers permet de réessayer dans la fenêtre de paramètres restée ouverte.

Dans le gestionnaire Workshop, Tab et Maj+Tab passent entre les champs, y compris la description ; Entrée y ajoute une nouvelle ligne. Fermer le gestionnaire pendant le choix de la source ou de l’aperçu ignore ce choix. Le fermer pendant la saisie du nom d’un préréglage empêche cet import. Après une annulation ou une réouverture, vous pouvez réessayer. Les envois déjà en cours continuent après la fermeture du gestionnaire.

Fermer la sortie de scène pendant le choix de la couleur de fond de la caméra ignore cette couleur et arrête l’aperçu. Annuler uniquement le sélecteur de couleur conserve la couleur actuelle et laisse l’aperçu actif. Rouvrez la sortie de scène pour choisir une autre couleur. L’aperçu n’ouvre pas de caméra.

Fermer la comparaison d’images pendant le choix des fichiers ignore la sélection. La rouvrir depuis la page Image crée une nouvelle fenêtre de comparaison. Annuler uniquement le choix des fichiers conserve les images actuelles ; une nouvelle paire les remplace une fois le décodage réussi.

Dans Règles, Tab quitte le tableau pour les autres commandes ; les flèches passent entre les cellules. Fermer l’éditeur d’action de scène pendant le choix du fichier ignore le chemin. Fermer Règles lorsque l’éditeur de cible est ouvert empêche son résultat de modifier la règle. Annuler conserve la valeur précédente ; rouvrez l’éditeur pour réessayer. Confirmer la cible modifie le brouillon. Confirmez Règles pour l’enregistrer.

Les autorisations cloud pour le texte reconnu et les captures restent distinctes. Fermer la fenêtre source pendant la demande ignore la réponse, sans accorder d’autorisation ni relancer la requête. Fermer la page Outils à ce moment conserve le texte précédent sans ouvrir de résultat. Si la page reste ouverte, Non affiche le résultat initial et Oui relance une fois la requête initiale.

Dans l’éditeur de texte reconnu et la liste des préréglages d’affichage, Tab passe à la commande suivante et Maj+Tab revient sans modifier le texte. Entrée ajoute toujours une nouvelle ligne. Le clavier permet d’atteindre Copier ou l’intervalle de rotation, puis de fermer ou d’annuler. Annuler les réglages d’affichage conserve les valeurs enregistrées.

Si l’enregistrement des réglages d’affichage échoue, la boîte de dialogue affiche l’erreur et conserve vos modifications. Les réglages précédents restent actifs. Corrigez le problème puis confirmez à nouveau, ou annulez pour abandonner vos modifications.

Le dîner entre amis se déclenche lorsque trois habitants au moins mangent dans la même zone. Des repas dans des zones séparées ne constituent pas une même réunion. Cet événement est enregistré au plus une fois par jour du foyer, même après sauvegarde et réouverture.

La liste des préréglages d’affichage et l’intervalle de rotation utilisent leurs libellés visibles comme noms accessibles. Ces noms suivent les changements de langue sans modifier vos réglages.

Les préréglages planifiés affichent des libellés distincts pour l’heure et les minutes. Le préréglage, l’heure, les minutes, la durée d’inactivité et la source de l’économiseur d’écran utilisent leurs libellés visibles comme noms accessibles. Ces noms suivent la langue sans changer les valeurs sélectionnées.

Si l’enregistrement des réglages de l’économiseur d’écran ou des préréglages planifiés échoue, la fenêtre affiche l’erreur et conserve vos choix. Les réglages précédents restent actifs. Corrigez le problème puis confirmez à nouveau pour réessayer, ou annulez pour abandonner les modifications. Les noms des sources de l’économiseur d’écran suivent aussi la langue sans changer la source sélectionnée.

Pendant le dessin à l’écran, une barre posée sur le dessin propose stylo, surligneur, gomme, couleurs, annulation, effacement et fin ; on la déplace par son bord gauche. Échap termine aussi et Ctrl+Z annule. La pause intelligente ne prend plus les calques plein écran de FrontEngine pour un programme plein écran et laisse en place les outils utilisés (dessin, tableau blanc, effets de curseur, affichage des touches, loupe, écran figé, mesure, sélection de zone et simulation de vision des couleurs) : un dessin ne disparaît plus en cours de route.

La simulation de vision des couleurs ne scintille plus et ses couleurs ne dérivent plus. Sous Windows, le calque est exclu de la capture d’écran et suit l’écran depuis un fil d’arrière-plan, en ne redessinant que ce qui a changé ; les captures et le partage d’écran ne le montrent donc pas. Ailleurs, c’est une image fixe, prise au démarrage et à chaque changement de réglage.

Chaque section de la page Outils commence par dire à quoi sert l’outil. Mesurer, Lire du texte et Enregistrement de zone expliquent en plus chaque étape, selon le mode, l’action ou le format choisi. Le calque plein écran qu’ils ouvrent dit quoi faire et Échap le quitte. La mesure reçoit désormais ses clics sous Windows, la règle compte de vrais pixels quelle que soit la mise à l’échelle, et Lire du texte garde séparément la langue de traduction et votre question.

La page Scène propose de démarrer et d’arrêter la scène en bas de chaque onglet. Dans l’éditeur 3D, la vue repose sur un fond sombre avec une grille : une scène vide et la direction du regard restent visibles ; la grille n’apparaît ni sur le bureau ni dans la sortie. Une scène vide invite à ajouter un objet 3D.

La fenêtre se replie. Le bouton en haut de la barre latérale, ou Ctrl+B, la réduit à une colonne d’icônes ; une fenêtre étroite la replie d’elle-même et la rouvre en s’élargissant. Chaque section se replie par son titre, et les pages à plusieurs sections ont un bouton « Tout replier » / « Tout déplier » ; ces choix sont mémorisés. Dans une fenêtre basse, l’en-tête renonce à son sous-titre. L’extrémité droite de la barre de menus indique le nombre de superpositions à l’écran et permet de toutes les masquer, afficher ou fermer ; sur macOS, qui affiche lui-même les menus, elle se place sous la page. Les lignes de la barre latérale se partagent la hauteur de la fenêtre : toutes les pages restent visibles sans défilement, sauf dans une fenêtre très basse, et FrontEngine se rouvre sur la page où vous l’aviez laissé. L’image derrière la fenêtre est votre fond d’écran, lu sur cet ordinateur et flouté ; *Paramètres → Thème → Arrière-plan d’après le fond d’écran* le désactive.

Identités → Supprimer l’identité retire définitivement un animal enregistré, après confirmation ; s’il est à l’écran ou dans la maison, il faut d’abord le ranger ou le faire déménager. Un animal revient du bureau à la maison avec l’affection qu’il y a gagnée. « Rester tranquille pendant la frappe » fait partie des préréglages, et un personnage intégré choisi pour un animal n’en habille plus un autre.

Un dossier de fond d’écran peut contenir des images, des GIF ou WebP animés et des vidéos (MP4, WebM, AVI) : les vidéos tournent en boucle sans son, se mettent en pause une fois masquées, et un fichier impossible à afficher est passé.

Caméra → Actualiser liste les caméras branchées depuis l’ouverture de la page. La règle et le rapporteur restent dans les enregistrements et le partage d’écran ; seule la pipette quitte la capture.

Un user_setting.json abîmé n’empêche plus le démarrage : FrontEngine utilise les valeurs par défaut et garde l’ancien fichier à côté, sous user_setting.damaged-<heure>.json. Les réglages exportés omettent l’historique du presse-papiers, et les notes, animaux de bureau et position de fenêtre importés survivent au redémarrage demandé. Un préréglage importé ne remplace jamais l’un des vôtres, il reçoit un numéro ; les noms acceptent toutes les langues.
