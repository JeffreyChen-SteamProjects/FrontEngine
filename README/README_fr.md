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

**Mettez ce que vous voulez par-dessus votre écran, ou derrière tout le reste.**

Une vidéo dans un coin pendant que vous travaillez. Une horloge, un mot, la météo. Une mascotte qui se promène sur la
barre des tâches et qui a sa propre maison. De la neige sur le bureau, un filtre qui repose les yeux, un stylo pour
dessiner à l'écran pendant une présentation. FrontEngine garde tout cela en vue, et vos clics atteignent toujours les
fenêtres du dessous.

[Steam](https://store.steampowered.com/app/2793470/FrontEngine/)
 · [Documentation](https://frontengine.readthedocs.io/en/latest/docs/Fr/fr_index.html)
 · [Voir une démo](https://youtu.be/fewogcb3b8Y)

![La fenêtre de FrontEngine](../image/FrontEngine.png)

## Sommaire

- [Installer](#installer)
- [Vos cinq premières minutes](#vos-cinq-premières-minutes)
- [Ce que vous pouvez faire](#ce-que-vous-pouvez-faire)
- [Raccourcis clavier](#raccourcis-clavier)
- [Préréglages et automatisation](#préréglages-et-automatisation)
- [Vie privée](#vie-privée)
- [Windows, macOS et Linux](#windows-macos-et-linux)
- [Extensions](#extensions)
- [Pour les développeurs](#pour-les-développeurs)

## Installer

| | |
| --- | --- |
| **Steam** | [FrontEngine sur Steam](https://store.steampowered.com/app/2793470/FrontEngine/), avec le Workshop |
| **Windows, sans installation** | Téléchargez `FrontEngine-…-windows-x64.zip` depuis [Releases](https://github.com/JeffreyChen-SteamProjects/FrontEngine/releases), décompressez-le et lancez `FrontEngine.exe` |
| **Python** | `pip install frontengine`, puis `frontengine` |

Il vous faut Windows 10 ou 11, macOS 13 ou plus récent, ou Linux. Windows est la plateforme principale ;
[certaines fonctions n'existent que là](#windows-macos-et-linux).

Avec `pip`, il vous faut Python 3.11 ou plus récent. Python 3.14.0 à 3.14.4 ne convient pas, car Qt peut y planter ; prenez
3.14.5 ou plus récent. `frontengine --preset "Work"` démarre avec un préréglage enregistré.

## Vos cinq premières minutes

1. **Déposez un fichier sur la miniature de votre écran**, au milieu de la fenêtre. Une image, une vidéo ou un GIF apparaît
   aussitôt sur le vrai écran, là où vous relâchez.
2. **Placez-le.** Dans la miniature, faites-le glisser pour le déplacer et tirez un coin pour changer sa taille. L'opacité,
   le volume et la vitesse sont à droite. Le vrai écran suit en même temps.
3. **Videz l'écran.** *Fermer tout* se trouve en haut à droite de la fenêtre. `Ctrl+Maj+F12` fait la même chose de
   n'importe où.

Un calque peut couvrir tout l'écran, fenêtre de FrontEngine comprise. Si vous êtes coincé, **`F12` quitte FrontEngine
immédiatement**, sous Windows et, avec votre autorisation, sous macOS.

Vous cherchez quelque chose ? Appuyez sur `Ctrl+K` et tapez ce que vous voulez faire.

## Ce que vous pouvez faire

### Mettre des choses à l'écran

- **[Vidéos](https://frontengine.readthedocs.io/en/latest/docs/Fr/video.html), [images](https://frontengine.readthedocs.io/en/latest/docs/Fr/image.html) et [GIF](https://frontengine.readthedocs.io/en/latest/docs/Fr/gif_and_webp.html)** à l'opacité de votre choix, sur un écran
  ou sur tous, devant vos fenêtres ou derrière. Un dossier d'images devient un diaporama.
- **[Pages web](https://frontengine.readthedocs.io/en/latest/docs/Fr/web.html)**, comme une discussion ou un direct. Plusieurs adresses peuvent se relayer en tableau de bord.
- **[Texte](https://frontengine.readthedocs.io/en/latest/docs/Fr/text.html)** : un mot, une horloge, un compte à rebours, la météo, ou le contenu d'un fichier qu'un autre
  programme tient à jour.
- **[Son](https://frontengine.readthedocs.io/en/latest/docs/Fr/sound.html)** en arrière-plan, et **[particules](https://frontengine.readthedocs.io/en/latest/docs/Fr/particle.html)** comme la neige ou les feuilles.
- **[Scènes](https://frontengine.readthedocs.io/en/latest/docs/Fr/scene.html)** qui combinent tout cela. Disposez les calques à la souris, animez-les, ajoutez des modèles 3D
  et enregistrez le tout dans un seul fichier.
- **[Fonds d'écran](https://frontengine.readthedocs.io/en/latest/docs/Fr/wallpaper.html)** qui changent tout seuls, avec un dossier par écran, et au rythme de la musique si
  vous le souhaitez.

### Avoir une mascotte

- **[Mascotte de bureau](https://frontengine.readthedocs.io/en/latest/docs/Fr/pet.html)** : choisissez l'un des six personnages. Il se promène sur la barre des tâches, grimpe
  aux bords de l'écran et s'assoit sur vos fenêtres. Nourrissez-le, caressez-le, lancez-lui une balle, habillez-le avec les
  43 pièces de sa garde-robe. Il se souvient de vous et s'attache à vous avec le temps.
- **[Maison des mascottes](https://frontengine.readthedocs.io/en/latest/docs/Fr/pet_home.html)** : une petite maison où vos mascottes vivent leur vie. Elles dorment, mangent,
  cuisinent, jouent, se font des amies et travaillent pour gagner des pièces. Vous meublez et tapissez les pièces, honorez des commandes, les envoyez en voyage,
  recevez des visites et regardez
  passer les saisons. La maison peut aussi s'installer en bas de votre bureau.

### Travailler plus confortablement

- **[Concentration](https://frontengine.readthedocs.io/en/latest/docs/Fr/focus.html)** : assombrir tout sauf la fenêtre utilisée, ou cacher ce qui vous distrait.
- **[Confort visuel](https://frontengine.readthedocs.io/en/latest/docs/Fr/screen_care.html)** : filtres de couleur, règle de lecture, rappels de pause, et aperçu des couleurs
  telles que les voit une personne daltonienne.
- **[Widgets](https://frontengine.readthedocs.io/en/latest/docs/Fr/widgets.html)** : notes adhésives, liste de tâches avec import de calendrier, moniteur système, spectre
  musical et titre en cours.

### Montrer et capturer

- **[Présenter](https://frontengine.readthedocs.io/en/latest/docs/Fr/presentation.html)** : dessiner à l'écran, mettre le pointeur en valeur, montrer les touches pressées,
  agrandir, figer l'image ou ouvrir un tableau blanc sans fin.
- **[Outils](https://frontengine.readthedocs.io/en/latest/docs/Fr/tools.html)** : prélever une couleur, mesurer des pixels et des angles, capturer et annoter une zone, copier
  le texte d'une image, enregistrer un GIF ou une vidéo, garder la fenêtre d'un autre programme au premier plan, ou envoyer
  une partie de l'écran comme webcam.

### Garder la main

Le **[Centre de contrôle](https://frontengine.readthedocs.io/en/latest/docs/Fr/control_center.html)** énumère tout ce qui est à l'écran. Chaque élément peut être estompé, coupé,
masqué ou fermé seul, ou tous ensemble. Un seul interrupteur baisse la qualité de tout quand la batterie compte.

## Raccourcis clavier

Ils marchent partout, quelle que soit la fenêtre au premier plan. Modifiez-les dans
*Réglages → Raccourcis clavier*.

| Raccourci | Effet |
| --- | --- |
| `Ctrl+Maj+F12` | Fermer tous les calques |
| `Ctrl+Maj+F11` / `F10` | Masquer / montrer tous les calques |
| `Ctrl+Maj+F9` | Tout couper |
| `Ctrl+Maj+↑` / `↓` | Rendre les calques plus / moins opaques |
| `Ctrl+Maj+L` | Laisser les calques prendre la souris pour les déplacer ; encore une fois pour cliquer au travers |
| `Ctrl+Maj+→` | Page suivante du tableau de bord web |
| `Ctrl+Maj+F8` | Afficher cette liste à l'écran |
| `Ctrl+Maj+F7` | Figer l'écran, ou le libérer |
| `Ctrl+Maj+F6` / `F5` / `F4` | Musique : lecture ou pause / suivant / précédent |
| `Ctrl+Maj+F3` | Envoyer la fenêtre de devant sur l'écran suivant |
| `F12` | Quitter FrontEngine immédiatement |

Dans la fenêtre de FrontEngine, `Ctrl+K` cherche parmi toutes les pages et commandes, et `Ctrl+B` replie la barre latérale.

Votre téléphone ou un contrôleur MIDI marchent aussi : voir *Réglages → Télécommande*.

## Préréglages et automatisation

Un **préréglage** garde sous un nom la façon dont chaque page est réglée et ce qui est à l'écran. Chargez-le d'un clic, au démarrage ou à une heure
donnée. Exporté avec ses médias, il passe sur un autre ordinateur en un seul fichier.

FrontEngine sait aussi agir seul. Tout cela se trouve sur la page *Réglages* :

- masquer les calques quand un jeu ou un film remplit l'écran, ou sur batterie
- appliquer un préréglage quand un programme passe au premier plan
- suivre vos propres règles, comme « en semaine de 9 h à 17 h, quand le navigateur est devant, charger *Work* »
- montrer un calque comme écran de veille en votre absence
- faire tourner plusieurs préréglages sur un écran toujours allumé
- vous rappeler quelque chose, toutes les quelques minutes ou à une heure donnée

[Tout sur les préréglages et les réglages](https://frontengine.readthedocs.io/en/latest/docs/Fr/presets.html)

## Langues

English, 繁體中文, 简体中文, Deutsch, Русский, Français et Italiano. Changez-la dans
*Réglages → Langue* ; l'effet est immédiat et rien de ce qui est ouvert ne se ferme.

## Vie privée

Tout reste sur votre ordinateur, à quatre exceptions près. Aucune n'agit tant que vous ne vous en servez pas.

| Fonction | Ce qui est envoyé, et où |
| --- | --- |
| **Lire du texte**, seulement pour traduire, poser une question ou quand la lecture sur votre ordinateur échoue | Le texte ou l'image choisis, à Anthropic, après votre accord et avec votre propre clé d'API |
| **Discuter avec la mascotte** | Ce que vous lui écrivez, à Anthropic, avec votre propre clé d'API |
| **Météo** | Le lieu saisi, à Open-Meteo |
| **Télécommande par téléphone** | Rien ne quitte votre réseau. La connexion est chiffrée et le lien change à chaque fois |

- La clé d'API est lue dans la variable d'environnement `ANTHROPIC_API_KEY` et n'est jamais enregistrée.
- Ce qui réagit au son ne lit que le volume. Seul le spectre regarde le son lui-même, en mémoire ; rien n'est enregistré.
- **Vous partagez votre écran ?** FrontEngine peut retirer de lui-même vos calques de l'image que voient les autres, tant
  qu'un programme de réunion est ouvert. Réglez cela dans
  *Réglages → Confidentialité du partage d'écran* (Windows). L'image reste propre ; ce n'est pas une protection contre
  quelqu'un de décidé.

## Windows, macOS et Linux

Ce qui n'est pas dans ce tableau marche sur les trois.

| Fonction | Windows | macOS | Linux |
| --- | :---: | :---: | :---: |
| Réagir au son, spectre, microphone | ✅ | avec le module | avec PulseAudio |
| Déplacer et ranger d'autres fenêtres | ✅ | avec le module | X11 |
| Garder une autre fenêtre devant, changer son opacité | ✅ | — | X11 |
| Copie en direct d'une autre fenêtre | ✅ | avec le module | — |
| Mascotte assise sur d'autres fenêtres | ✅ | avec le module | avec `wmctrl` |
| Touches multimédias, contrôleur MIDI, `F12` pour quitter | ✅ | avec le module | — |
| Titre en cours | ✅ | — | — |
| Cacher les calques pendant un partage d'écran | ✅ | — | — |
| Rester sur un seul bureau virtuel | ✅ | — | — |

- **macOS** : `pip install "frontengine[macos]"` ajoute ces fonctions. macOS demande alors l'autorisation d'enregistrer
  l'écran, d'utiliser le microphone et de contrôler l'ordinateur. Elles n'ont pas encore été essayées sur un Mac.
- **Linux** : le son demande `parec` (paquet `pulseaudio-utils`) et marche aussi avec PipeWire. Sous Wayland, un programme ne
  peut pas déplacer les autres fenêtres ; utilisez pour cela une session X11.
- *Aide → Capacités plateforme* montre ce qui marche sur votre ordinateur, et pourquoi le reste ne marche pas.

## Extensions

- **Steam Workshop** : préréglages, scènes, et meubles, thèmes et plans pour la maison des mascottes. Récupérez-les ou publiez
  les vôtres dans *Préréglages → Gérer le Workshop*.
- Les **packs de meubles** de la maison sont de simples dossiers d'images. [Comment en faire un](https://frontengine.readthedocs.io/en/latest/docs/Fr/pet_home.html)
- Les **greffons** ajoutent leurs propres pages. Un greffon est du code Python avec les mêmes droits que FrontEngine :
  n'installez que ceux en qui vous avez confiance. Leur chargement est désactivé au départ, et vous approuvez chacun une fois.
- Les **mascottes Puppet** (`.puppet`) demandent le moteur Rigora, qui n'est pas encore publié.
  [Formats de fichiers](../docs/formats/interoperability.md)

## Pour les développeurs

```bash
pip install -r dev_requirements.txt
pip install -e .
python -m pytest tests/ -q                       # fonctionne sans écran
python -m pyflakes frontengine/ exe/ tests/      # n'affiche rien quand tout va bien
```

- [Guide de développement](../docs/development.md) : construire le programme Windows, vérifier sur un vrai écran, intégrer
  des pages dans une autre application, publier
- [Architecture](../architecture_explore.md) : chaque module et ses dépendances
- [Contribuer](../CONTRIBUTING.md) : partez de `dev`, une fonction par pull request

Vous avez trouvé un problème de sécurité ? Signalez-le en privé : [SECURITY.md](../SECURITY.md).

## Licence

[MIT](../LICENSE). Lisez aussi le [code de conduite](../Contributor_Covenant_Code_of_Conduct.md).
