Préréglages et réglages
-----------------------

Menu Fonctions

**Fonctions**, le premier menu, regroupe tous les outils par usage (médias, scènes et fond d’écran, widgets, concentration et confort visuel, présentation, capture, mascottes, automatisation, contenu et Workshop, contrôle des superpositions, réglages et aide), avec *Rechercher une fonction* (Ctrl+K), *Épinglées* et *Récentes*. Les entrées ouvrent les mêmes pages et lancent les mêmes commandes qu’avant : raccourcis, préréglages, règles, télécommande sur téléphone et MIDI continuent de fonctionner ; les menus Préréglages, Réglages, Langue et Aide y figurent tels quels. Les groupes de la barre latérale se replient d’un clic sur leur titre et le restent. Le menu de la zone de notification propose *Ouvrir la maison des mascottes*. Chaque page a une icône dans la barre latérale ; le champ de recherche en haut (Ctrl+K) ouvre les commandes. La barre de menus compte quatre menus : Fonctions, Préréglages, Réglages (la langue en est la première entrée) et Aide (avec la documentation en ligne). Sur une fenêtre large, les cartes des pages de réglages restent dans une colonne centrée ; la maison des mascottes et l'éditeur de scène utilisent toute la largeur.

Menu Préréglages

* Enregistrer un préréglage… - les réglages de toutes les pages, sous un nom.
* Charger un préréglage… - le retrouver.
* Supprimer un préréglage…
* Exporter… / Importer… - déplacer d'une machine à l'autre en json.
* Exporter un paquet (+médias) / Importer un paquet (+médias) - la même chose,
  mais avec les images, vidéos et sons utilisés, en zip.
* Définir comme préréglage de démarrage… - l'appliquer au lancement.
* Importer du contenu Workshop… - installer les préréglages auxquels vous êtes
  abonné sur Steam.

Menu Réglages

Tous les réglages figurent aussi sur la page **Réglages** de la barre latérale, juste sous le Centre
de contrôle : les mêmes entrées dans les mêmes groupes - Apparence, Démarrage, Automatisation,
Raccourcis et télécommande, Confidentialité et données, Avancé -, chacune avec une ligne disant ce
qu'elle fait et si elle est active. *Tous les réglages…* l'ouvre depuis le menu, et les commandes
(Ctrl+K) trouvent chaque réglage par son nom. Dans le menu, les groupes sont des sous-menus, sous la
langue et le thème.

* Langue - la première entrée : sept langues, changées aussitôt ; celle en cours est cochée.
* Raccourcis clavier… - raccourcis globaux pour tout masquer, tout afficher,
  tout fermer, tout couper, l'opacité, la page suivante du tableau de bord, le
  verrouillage, le gel de l'écran, la liste des raccourcis, ainsi que
  lecture/pause, piste suivante et précédente, et le déplacement de la fenêtre
  active vers l'écran suivant en conservant ses proportions.
* Thème - suivre le système, clair ou sombre. La fenêtre est faite de verre superposé sur une copie floue du fond d'écran, ou sur une image intégrée si « Arrière-plan d’après le fond d’écran » est désactivé dans le même menu ; les pages des mascottes et leurs fenêtres ont une teinte chaude et la police arrondie jf open huninn (le chinois simplifié garde la police système).
* Thème jour/nuit programmé - clair le jour, sombre la nuit.
* Lancer au démarrage du système - ouvrir FrontEngine à l'ouverture de session.
* Restaurer la dernière session - chaque page garde les réglages où vous l'avez laissée ; les calques ne sont pas relancés.
* Charger des extensions (avancé) - les extensions sont du Python et tournent
  avec les mêmes droits que FrontEngine ; n'installez que ce en quoi vous avez
  confiance.
* Pause intelligente… - ranger les calques pendant qu'une application est en
  plein écran, sur batterie, ou quand des applications nommées sont au premier
  plan.
* Garder l'écran allumé - empêche l'écran de s'éteindre tant que quelque chose est
  affiché. Relâché quand vous désactivez l'option et quand FrontEngine se ferme :
  les réglages d'alimentation habituels reprennent.
* Profils d'application… - appliquer un préréglage dès qu'une application donnée
  passe devant.
* Rappels… - un message toutes les tant de minutes, ou à une heure donnée.
* Règles… - « quand ces conditions sont réunies, fais ceci ». Un jour de la
  semaine, une plage horaire et l'application au premier plan se combinent ;
  l'action applique un préréglage, masque, affiche ou ferme les calques, ou
  définit la qualité. Une condition vide signifie « indifférent », et une règle
  s'exécute une fois quand ses conditions deviennent vraies, pas en continu.
* Économiseur d'écran… - après tant de minutes sans souris ni clavier, afficher le
  calque d'une page choisie ; un mouvement de souris le retire. Il utilise la page
  telle que vous l'avez réglée et ne ferme que ce qu'il a ouvert : ce que vous
  aviez laissé tourner est toujours là à votre retour.
* Préréglage programmé… - appliquer un préréglage à une heure, les jours choisis.
  Sans jour coché, tous les jours. Il se déclenche au passage de l'heure : démarrer
  plus tard ne le rattrape pas.
* Mode affichage… - faire défiler une liste de préréglages sur minuterie, pour
  une machine laissée en vitrine. La fenêtre principale peut alors partir dans
  la zone de notification - mais seulement s'il y en a une pour la ramener.
* Commande par téléphone : Paramètres → Commande à distance propose uniquement HTTPS, un jeton renouvelé à chaque démarrage et une liste fixe d’actions. Le téléphone ne fait pas automatiquement confiance au certificat autosigné. Exportez le certificat public et comparez l’empreinte SHA-256 affichée avant l’importation ou l’approbation dans les réglages du téléphone/navigateur. La clé privée reste dans le dossier de données utilisateur. Un changement d’IP, l’expiration ou une régénération peuvent nécessiter une nouvelle approbation. Un échec de TLS ne revient jamais à HTTP.
* Confidentialité du partage d'écran… - masquer les calques d'une capture tant
  qu'une application de réunion est ouverte. La comparaison porte sur les titres
  de fenêtres, ce qui attrape aussi une réunion dans un onglet. Windows
  uniquement.
* Temps d'écran… - le temps passé dans chaque application. Reste sur cette
  machine et n'est envoyé nulle part.
* Historique du presse-papiers… - ce que vous avez copié récemment, avec
  recherche et épinglage. Gardé en mémoire seulement sauf demande contraire, car
  les presse-papiers contiennent souvent des mots de passe.
* Exporter les réglages… / Importer les réglages…

Menu Aide

* **Comment l'utiliser…** - un guide court dans l'application : votre premier
  calque, les réglages communs à toutes les pages, et comment dégager l'écran.
* **Liste des raccourcis…** - les raccourcis globaux tels qu'ils sont réellement
  attribués, affichés par-dessus l'écran. Les réattribuer met aussi cette liste à
  jour. Appuyez de nouveau sur le raccourci, ou sur Échap, pour la retirer.
* **Documentation en ligne** - ouvre ces pages dans un navigateur.
* Le suivi des problèmes, et le rappel que F12 ferme FrontEngine aussitôt.

Plugins : activer leur chargement ne les autorise pas. plugin.json ou le fichier associé à un plugin unique déclare version, identité, point d’entrée et capacités ; l’accord est vérifié avant l’import Python et lié à l’empreinte du contenu. Code ou déclaration modifiés demandent un nouvel accord ; les anciens plugins exigent une confiance totale explicite. Paramètres → Révoquer les autorisations des plugins efface les accords stockés ; redémarrez pour décharger le code en cours. Les plugins Python gardent tous les privilèges de l’application : déclaration et consentement ne sont pas un bac à sable système.

Rendu : Paramètres → Rendu des superpositions propose Automatique, GPU ou Logiciel et affiche le moteur réellement utilisé. Le compositeur GPU utilise textures OpenGL, shaders et framebuffers pour l’ordre, les transformations, l’opacité et le découpage ; un échec d’initialisation revient au logiciel avec une raison. Le contenu QPainter peut encore être rasterisé sur CPU avant l’envoi ; les widgets web/vidéo/natifs peuvent utiliser des fenêtres séparées. La capture et l’enregistrement peuvent relire les images GPU vers le CPU. Cela ne promet ni capture sans copie ni accélération mesurée. La composition GPU des scènes couvre actuellement IMAGE, GIF et TEXT ; les puppets utilisent leur propre fenêtre Rigora. Lors du rafraîchissement des superpositions, la mise à jour du compositeur attend la fin du dessin de la fenêtre parente, y compris lors du changement de moteur de rendu ou de moniteur. Automatique dessine les superpositions transparentes avec le dessin Qt ordinaire : leur contenu est de toute façon rastérisé sur le CPU, et avec certains pilotes graphiques la zone transparente d’une fenêtre composée par le GPU devenait noire, assombrissant tout l’écran. Seul GPU, ou un arrière-plan d’incrustation opaque, utilise alors le compositeur GPU ; le confort visuel, l’assombrissement du mode concentration, les calques de présentation (touches, effets du curseur, dessin) et le tableau blanc dessinent toujours avec Qt. Les particules et les scènes 3D de bureau vérifient que leur surface OpenGL conserve la transparence : sinon, les particules s’arrêtent et la page Particules en indique la raison, et une scène 3D ne démarre pas et signale la raison.

:doc:`runtime_interoperability`

Paramètres → Autorisations et capacités macOS indique pour chaque fonction disponible, indisponible ou non prise en charge, avec la raison liée à l’autorisation ou à l’installation.

Ouvrez Commandes avec le champ de recherche de la barre latérale ou utilisez Ctrl+K / Ctrl+Maj+P dans FrontEngine. Recherchez dans la langue actuelle, les libellés anglais ou les noms stables ; les flèches sélectionnent et Entrée exécute. Navigation, capture, notes, filtre, Workshop et actions globales sont disponibles. Les actions préréglage/qualité acceptent une valeur. Favoris et 20 dernières commandes persistent ; paramètres et recherche ne sont pas enregistrés.

Les noms des extensions ne remplacent pas les entrées des pages intégrées.

Les pages des extensions chargées apparaissent aussi dans la recherche de commandes. Ouvrir un résultat revient à la page existante et conserve les données saisies.

Un nom exact dans la langue actuelle apparaît avant les favoris et les commandes récentes. Modifier la recherche sélectionne le meilleur résultat. Changer les favoris ou la langue sans modifier la recherche conserve la commande sélectionnée et son argument.

Les réglages sont regroupés en cartes : les actions courantes restent visibles et les commandes secondaires sont dans Autres actions. Afficher les réglages ouvre les outils avancés et les messages. Dans l’éditeur de scène, le canevas côtoie les onglets Propriétés, Aperçu et Animation. Les champs passent à la ligne dans une fenêtre étroite ; l’action du bas reste visible. La recherche affiche les favoris et les raccourcis. Après un échec, la saisie reste disponible pour réessayer ; changer de commande efface le paramètre précédent.

Préréglages → Versions des préréglages conserve jusqu’à 50 instantanés de réglages distincts par préréglage après redémarrage. L’enregistrement conserve les configurations précédente et nouvelle, sans doublons. La sélection affiche les différences de champs avec les réglages actuels des pages. L’aperçu applique exactement cette configuration aux contrôles ; Annuler, Échap ou fermer rétablit les réglages initiaux. Restaurer applique et enregistre la version ; les réglages des pages sont rétablis si l’application ou l’enregistrement échoue. Les instantanés contiennent les chemins des médias, sans copier les fichiers ; l’aperçu n’ouvre pas de superpositions. Les préréglages JSON/ZIP existants restent compatibles. L’historique, sous presets/.versions, est conservé après suppression pour réutiliser le même nom.

Réglages → Règles ajoute priorité (-1000…1000), délai (0…86400 secondes entières), aperçu des conditions et historique de session. Les règles déclenchées vont de la priorité faible à forte, dans l’ordre du tableau à égalité ; les valeurs fortes passent en dernier. Le délai utilise une horloge monotone : une transition bloquée est consommée, et son expiration ne lance rien tant que les conditions restent vraies. L’aperçu vérifie les lignes non enregistrées sans action ni transition consommée. Les 200 derniers rapports gardent conditions, contexte et résultats envoyé/exécuté/échec/délai uniquement en mémoire. Les lignes nommées invalides empêchent l’enregistrement. Jusqu’à 200 règles ont des identités distinctes même avec le même nom ; les conditions non affichées survivent aux modifications. Les échecs déclarés sont enregistrés sans arrêter les règles suivantes.

Les règles chargent, lisent ou arrêtent une scène et affichent, masquent, déplacent ou changent l’opacité d’un calque nommé. Sélectionnez la ligne puis Choisir une scène / un calque pour parcourir JSON, .fescene ou .puppet et choisir l’écran principal/tous/un indice et un calque de l’éditeur. Un chemin vide lit la scène actuelle. Les fichiers sont lus en arrière-plan ; un candidat échoué préserve la lecture existante. La dernière demande remplace celles en attente ; les actions de calque suivantes attendent et échouent avec elle. Les calques verrouillés ou absents sont refusés. Les modifications sont annulables et actualisent la lecture ; opacité 0–100, position ±100000. Arrêter annule les demandes et ferme la lecture ; les ressources de l’éditeur restent jusqu’au remplacement ou à la fermeture. L’historique reflète le résultat asynchrone réel. Palette de commandes : chemin ou {"path":"scene.fescene","screen":"primary"}, clé du calque pour afficher/masquer, {"layer":"title","opacity":50} ou {"layer":"title","x":20,"y":30}.

Réglages → Historique d’images est facultatif séparément et désactivé ; ouvrir ne surveille ni ne lit le presse-papiers. Appliquer active capture et stockage SQLite local optionnel. 10–200 images, 8–128 MiB de PNG ; favoris protégés mais comptés dans les limites, nouveaux éléments refusés si favoris pleins. Chaque image : 16 MP/huit MiB encodée. Un travailleur compresse, crée miniatures et écrit ; dernière image en attente, résultats regroupés, intermédiaires ignorés si lent. Favoris/suppression/effacement, copie originale, épinglage et tableau en mémoire. Effacer inclut favoris et libère pages ; désactiver stockage supprime base, historique courant en mémoire conservé. clipboard-images.sqlite3 près des réglages, base jusqu’à 132 MiB plus journaux temporaires possibles. Aucun envoi/OCR automatique. Quitter déconnecte et demande nettoyage asynchrone.

Paramètres → Historique et recherche de captures nécessite une activation séparée ; ouvrir ne conserve/reconnaît rien. Seulement les captures de zone explicites des Outils, OCR locale en worker sans presse-papiers ni cloud. Recherche sans casse ; échec OCR conserve l’image avec motif en infobulle. Date locale exacte YYYY-MM-DD, champs vides pour tout. Copie, épinglage, tableau de références, favoris et suppression. Option capture-history.sqlite3 près des paramètres : 10–200 captures / 8–128 MiB PNG, 16 MP/huit MiB par image, base 132 MiB maximum plus journaux. Supprimer retire le texte, vider inclut favoris, arrêter conservation supprime la base. Dernière capture en attente uniquement ; fermer abandonne attente/résultats sans attendre l’OCR active.

Paramètres → Bibliothèque de ressources : images/GIF, textures .puppet, scènes JSON/.fescene avec miniatures statiques, tags, recherche sans casse et favoris. Aucun copier/supprimer/exécuter ; oublier retire catalogue. asset-library.json près paramètres : 200 éléments/un MiB, 32 tags de 40 caractères ; image 64 MiB/16 MP, archives 256 MiB, scènes 256 couches. Scène statique avec substituts média, Puppet première texture. Références : scène actuelle, presets locaux actifs, JSON enregistrés (200 presets/16 MiB), chemins manquants conservés. Relocaliser vérifie même type puis confirme références précises, édition annulable de scène actuelle et réparation JSON/presets modifiables dans espace local et catalogue. Texte littéral, historique immuable, paquets, scènes externes/Workshop restent protégés ; copies importées locales possibles. Modifications concurrentes arrêtent. 50 fichiers/16 MiB protégés par journal atomique .asset-relink.json ; récupération avant prochain job, conflits conservent journal. Verrou OS .asset-library.lock protège autres instances. Worker différé décode/lit/écrit ; fermer annule écritures en attente et restaure édition actuelle non modifiée, ignore résultats tardifs. Relancer lecture après changement de chemin.

Aide → Capacités plateforme lit prérequis/derniers échecs sans capture/écoute. Linux : pulseaudio-utils (parec), PulseAudio/PipeWire-Pulse ; moniteur sortie défaut pour spectre/réaction, micro défaut pour lèvres. Contrairement au peak Windows, vrais samples Linux ; première requête activée démarre worker/enfant propre, 2048 float nettoyés en RAM, périmés jetés, sans fichier/transfert. Stop/fermer/quitter termine enfants propres sans join GUI ; erreurs appareil/serveur/droits visibles. Géométrie/layout/topmost/moniteur Linux via python-xlib installé Linux, EWMH/XRandR physique, opacité exige compositor. X11 pynput exige DISPLAY/accès ; fenêtres natives Wayland positionnement/arbitraire et entrée desktop-wide impossibles même Xwayland, UI explique/refuse restauration. Autres apps Wayland non globalement surveillées. Validation protocole sur serveurs X11/Wayland isolés et Pulse virtuel ; audio physique/multimoniteur Linux et Mac restent en attente.

Le compteur arrête sa capture dans les 1,25 seconde suivant la fin des lectures réactives ; une nouvelle lecture activée peut la relancer.

Si les paramètres de télécommande se ferment pendant le choix du chemin d’exportation du certificat public, la destination est ignorée. Cet export ne crée ni certificat ni fichier de sortie et n’écrase aucun fichier existant. Annuler uniquement le sélecteur de fichiers permet de réessayer dans la fenêtre de paramètres restée ouverte.

Dans Règles, Tab quitte le tableau pour les autres commandes ; les flèches passent entre les cellules. Fermer l’éditeur d’action de scène pendant le choix du fichier ignore le chemin. Fermer Règles lorsque l’éditeur de cible est ouvert empêche son résultat de modifier la règle. Annuler conserve la valeur précédente ; rouvrez l’éditeur pour réessayer. Confirmer la cible modifie le brouillon. Confirmez Règles pour l’enregistrer.

Dans l’éditeur de texte reconnu et la liste des préréglages d’affichage, Tab passe à la commande suivante et Maj+Tab revient sans modifier le texte. Entrée ajoute toujours une nouvelle ligne. Le clavier permet d’atteindre Copier ou l’intervalle de rotation, puis de fermer ou d’annuler. Annuler les réglages d’affichage conserve les valeurs enregistrées.

Si l’enregistrement des réglages d’affichage échoue, la boîte de dialogue affiche l’erreur et conserve vos modifications. Les réglages précédents restent actifs. Corrigez le problème puis confirmez à nouveau, ou annulez pour abandonner vos modifications.

La liste des préréglages d’affichage et l’intervalle de rotation utilisent leurs libellés visibles comme noms accessibles. Ces noms suivent les changements de langue sans modifier vos réglages.

Les préréglages planifiés affichent des libellés distincts pour l’heure et les minutes. Le préréglage, l’heure, les minutes, la durée d’inactivité et la source de l’économiseur d’écran utilisent leurs libellés visibles comme noms accessibles. Ces noms suivent la langue sans changer les valeurs sélectionnées.

Si l’enregistrement des réglages de l’économiseur d’écran ou des préréglages planifiés échoue, la fenêtre affiche l’erreur et conserve vos choix. Les réglages précédents restent actifs. Corrigez le problème puis confirmez à nouveau pour réessayer, ou annulez pour abandonner les modifications. Les noms des sources de l’économiseur d’écran suivent aussi la langue sans changer la source sélectionnée.

Un user_setting.json abîmé n’empêche plus le démarrage : FrontEngine utilise les valeurs par défaut et garde l’ancien fichier à côté, sous user_setting.damaged-<heure>.json. Les réglages exportés omettent l’historique du presse-papiers, et les notes, animaux de bureau et position de fenêtre importés survivent au redémarrage demandé. Un préréglage importé ne remplace jamais l’un des vôtres, il reçoit un numéro ; les noms acceptent toutes les langues.

Les paquets de préréglages ne contiennent que les médias qu'une page a réellement choisis : les fichiers vidéo, image, GIF et son, l'image des particules, l'image, le script et le son de l'animal, et une page web qui ouvre un fichier local. Les textes, les libellés et tous les autres champs restent tels qu'ils ont été écrits, même s'ils nomment un fichier. Un paquet reste dans la limite de 4 096 fichiers et 256 Mio pour pouvoir être réimporté ; un export plus gros est refusé et un fichier déjà présent à la destination reste inchangé. Charger un préréglage dont le champ média est vide retire le fichier de cette page. L'écran de veille démarre aussi depuis une page image qui n'a qu'un dossier de diaporama contenant des images. La détection de réunion ne lève jamais un « Masquer de la capture » que vous avez activé vous-même, et sa notification indique quand certaines ou toutes les surcouches n'ont pas pu être masquées. Désactiver l'enregistrement du presse-papiers ou le temps d'écran arrête aussitôt la collecte ; si le choix ne peut pas être enregistré, une notification indique que le prochain lancement peut encore utiliser l'ancien réglage.
