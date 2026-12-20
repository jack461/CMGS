---
title: "CMGS — modules utilisateurs : un premier exemple"
lang: fr-FR
---

## Un premier exemple : le projecteur 1 dans Espaces

*Esquisse du 12 décembre 2026, à la demande de l'auteur, après ses réponses aux questions : un module utilisateur
d'Espaces, aussi simple que possible, qui commande le projecteur 1 et reçoit une diffusion des canaux d'entrée vers les
canaux de sortie. Rien n'est réalisé : c'est la forme proposée, pour juger la description et les réactions sur un cas
concret.*

### Ce que l'on voit

```
┌─ Projecteur 1 ─────────────────────────────────────────────────┐
│ ┌───────────┬───────────┬───────────┬───────────┐              │
│ │ ■ Actif   │   Muet    │   Solo    │   Arrêt   │              │
│ └───────────┴───────────┴───────────┴───────────┘              │
│ Volume     ━━━━━━━━━━━━━━━━━━━━━━━━━━━━●━━━━━━━   -6.0 dB      │
│ Morphing   ━━━━━━●━━━━━━━━━━━━━━━━━━━━━━━━━━━━━    2.00 s      │
│ Diffusion  [ 1 > 1, 3 0.5 ; 2 > 2, 4 ;                    ]    │
│              sortie   1   2   3   4   5   6   7   8            │
│              entrée 1 1   ·  .5   ·   ·   ·   ·   ·            │
│              entrée 2 ·   1   ·   1   ·   ·   ·   ·            │
│ ┌───────────┬───────────┬───────────┬───────────┐              │
│ │  Stéréo   │   Mono    │  Croisé   │  Silence  │              │
│ └───────────┴───────────┴───────────┴───────────┘              │
│ Diffusion appliquée (morphing 2 s)                             │
└────────────────────────────────────────────────────────────────┘
```

De haut en bas :

1. l'état du projecteur : quatre cases, une seule allumée (les rôles Mute rouge et Solo jaune des pads existants) ;
2. son volume et son temps de morphing : deux curseurs ordinaires ;
3. la diffusion : une ligne de texte, dans la notation des fichiers de configuration (`1 > 1, 3 ; 2 > 2, 4`), que l'on
   modifie de deux façons : en l'éditant dans la ligne (un clic y place le curseur), ou en collant un texte (Cmd+V sur
   le module : `1 > 1 ; 2 > 2 ;` remplace la ligne) ; en dessous, la matrice qui en résulte, en lecture seule (sa
   finalité est d'informer) : les gains écrits en nombres (`1`, `.5`, `·` pour 0) ;
4. quatre diffusions toutes faites : un clic remplit la ligne et l'applique ;
5. une ligne d'état.

**Toute modification est interactive** : la ligne est analysée à chaque touche, et dès qu'elle forme une diffusion
correcte, celle-ci est appliquée au projecteur, avec son temps de morphing ; si une lecture est en cours, le changement
s'entend aussitôt. Pendant la frappe, un texte incomplet (`1 > 1, 3 ; 2 >`) s'écrit en rouge et n'est pas appliqué : la
dernière diffusion correcte reste en place, et la matrice continue de la montrer. Entrée n'est donc pas nécessaire ;
Échap rend le texte de la dernière diffusion appliquée. Un collage est appliqué de même, s'il est correct.

### La description

```
settings(data(
UserModule "Projecteur 1"  short "Proj 1"  script "Proj-1.mSL"
    pad    etat     cells "Actif|Muet|Solo|Arrêt"  bind Projector 1 status
    slider volume   bind Projector 1 volume  label "Volume"
    slider morph    bind Projector 1 morph   label "Morphing"
    diffusion diff  bind Projector 1  conf "Proj-1"  init "1 > 1 ; 2 > 2"
    pad    choix    cells "Stéréo|Mono|Croisé|Silence"
    text   msg      ""
End
));
```

| Ligne | Ce qu'elle fait |
|---------|-------------|
| `UserModule "Projecteur 1"` | le module, sous ce nom dans le sous-menu User ; `short` : le nom court des pads (8 caractères) ; `script` : le script associé, lancé avec le module |
| `pad etat … bind Projector 1 status` | une ligne de cases liée à un réglage d'Espaces : la case allumée suit l'état du projecteur, un clic le change ; aucun script n'intervient |
| `slider volume bind Projector 1 volume` | un curseur lié au volume du projecteur (celui du module Global, −120 à 0 dB) : sa plage et son format viennent du réglage |
| `slider morph bind Projector 1 morph` | de même, le temps de morphing (0,01 à 60 s) |
| `diffusion diff … conf "Proj-1"` | la ligne de texte et sa matrice : le texte, analysé comme `conf "Proj-1" : texte`, devient la diffusion nommée Proj-1 (ou numérotée : `conf 900`), chargée dans le projecteur 1 à chaque modification correcte ; le texte de départ est donné par `init` |
| `pad choix cells "…"` | une ligne de cases sans liaison : ses clics vont au script |
| `text msg ""` | une ligne de texte que le script écrit |

Chaque élément a un nom (`etat`, `volume`, `diff`…) : c'est par lui que le script le désigne, et non par son rang ; on
peut ajouter un élément sans changer le script.

Les trois premières lignes et la diffusion fonctionnent **sans script** : la liaison `bind` suffit. Le script n'est là
que pour ce qui n'est pas un réglage : les quatre diffusions toutes faites et le message.

### Le script associé

Il suit la réponse 3 : une fonction générique reçoit toutes les interactions du module ; un élément d'interaction peut
avoir sa propre fonction, qui passe alors avant la générique. Un élément d'interaction, c'est une case (ou un curseur)
**et** un geste : « clic gauche sur Silence » et « Alt + clic gauche sur Silence » sont deux éléments différents.

```
// Proj-1.mSL : le script du module "Projecteur 1"
var M = "Projecteur 1";
var choix = array("1 > 1 ; 2 > 2",          // Stéréo
                 "1 > 1, 2 ; 2 > 1, 2",    // Mono
                 "1 > 2 ; 2 > 1",          // Croisé
                 "1 > 1 0");               // Silence

// une diffusion toute faite : la ligne remplie, puis appliquée
function poser(k) (
    umod(`set, M, `diff, choix[k]);
    umod(`apply, M, `diff);
    umod(`set, M, `msg, sprintf(0, "Diffusion appliquée (morphing %.2f s)",
                                umod(`get, M, `morph)));
);

// la fonction générique : toutes les interactions sans fonction propre
function reagir(ev) (
    (ev[`elem] == `choix) && (ev[`gest] == `left) ? poser(ev[`cell]);
    (ev[`elem] == `diff) && (ev[`err] != 0) ?
        umod(`set, M, `msg, sprintf(0, "Erreur %04d : rien n'a changé", ev[`err]));
);

// une fonction propre : Alt + clic sur Silence, un fondu de 10 secondes
umod(`on, M, `choix, 3, `Alt-left, function (ev) (
    local(m = umod(`get, M, `morph));
    umod(`set, M, `morph, 10);
    poser(3);
    wait(10);
    umod(`set, M, `morph, m);
));

umod(`handler, M, reagir);  // la générique ; puis le script attend les événements
while (1) ( event(`wait); );
```

L'événement `ev` est un bloc de données : le module, l'élément (`elem`), la case (`cell`, 0 … ; la ligne du pad
`line`), le geste (`gest` : `left`, `right`, `Alt-left`, `Shift-left`…), la valeur (`val` : le curseur, l'état choisi,
le texte tapé), l'erreur (`err`, 0 si tout va bien).

Comme le demande la réponse 1, un autre script peut agir sur le même module par les mêmes appels (`` umod(`set) ``,
`` umod(`get) ``, `` umod(`apply) ``), ou prendre sa place : `` umod(`handler, M, autre) `` remplace la fonction
générique sans toucher la description ; si le script associé est corrigé, le relancer remplace ses fonctions, le module
reste tel quel.

### Ce que l'on obtient sans rien écrire

La description seule (sans la ligne `pad choix`, ni `text msg`, ni `script`) donne déjà un module complet : l'état, le
volume, le morphing et une diffusion tapée. C'est la forme la plus simple d'un module utilisateur : une liste de
réglages existants, rangés à sa façon.

### Ce qui manque à Espaces

| # | Manque | Proposition |
|--|---------|-------------|
| 1 | Espaces n'a aucun module utilisateur (`mSL_gui_ops` y est vide) | la bibliothèque commune `mSL_UserModules` (étapes 1 et 5 du projet) |
| 2 | La liaison d'un élément à un réglage (`bind`) n'existe nulle part : les anciens modules ne liaient que des paramètres JSFX, et Espaces n'a plus que les curseurs génériques Ctl 1 … 64 | une table, par application, des réglages liables : leur nom (`Projector p status`, `volume`, `morph`, `mode`…), leur plage, leur format, la fonction qui les lit et celle qui les écrit (les requêtes `prv_Request` d'Espaces le font déjà pour les pads des projecteurs) |
| 3 | Aucun moyen de charger une diffusion par son numéro dans un projecteur : un préset (`prop`) charge une diffusion par sa banque, son groupe et son item (`sgi`) | une clé `conf n` dans les présets (`prop 900 (conf 900)`, puis `pload 1 900`), ou un mot-clé direct `pconf p n` |
| 4 | Pas d'élément « ligne éditable » ni « matrice » dans les modules utilisateurs | l'élément `diffusion` : une ligne éditable en place (curseur, sélection, Cmd+V ; les invites actuelles de `ui-lib` sont des fenêtres de saisie, pas des lignes en place), analysée à chaque touche par l'analyse des configurations (sur une zone de travail : une erreur ne touche pas la diffusion en place), et une matrice en lecture qui écrit les gains en nombres |
| 5 | Les événements n'ont qu'un code et deux paramètres (`event_Notify`) | un bloc de données par événement, gardé jusqu'à ce que la fonction l'ait lu |
| 6 | Les diffusions n'ont qu'un numéro | les diffusions nommées : `conf "Proj-1" : …` (un nom ou un numéro, au choix) ; le nom reçoit un numéro libre, gardé avec le projet |
| 7 | Changer la diffusion d'un projecteur à chaque touche : des morphings qui s'enchaînent | rien à ajouter : à chaque nouvelle diffusion, le moteur calcule l'écart avec la matrice en cours (`prx_cnfupdt`, `Espaces.jsfx-inc`) : un nouveau morphing part de l'état atteint ; à vérifier à l'écoute |

### Les décisions de l'auteur (12 décembre 2026)

1. La liaison `bind` est la forme de base d'un élément.
2. La matrice est en lecture seule, sa finalité est d'informer ; elle écrit les gains en nombres (`1`), non en points.
3. La diffusion du module peut être désignée par un nom aussi bien que par un numéro.
4. La diffusion se modifie en éditant la ligne, ou en collant un texte (`1 > 1 ; 2 > 2 ;`) sur le module.
5. Toute modification est interactive : appliquée aussitôt, audible si une lecture est en cours.

### L'étape 1, réalisée (12 décembre 2026)

La description est lue par Espaces (`settings`), compilée, gardée et sauvée avec le projet ; le module se choisit dans
le sous-menu User du menu Studio. Ses éléments y sont seulement décrits, une ligne chacun : ils deviennent actifs à
l'étape 2. Ce qui a été fixé en l'écrivant :

- la bibliothèque commune `CMGS-libs/mSL_UserModules.jsfx-inc` (préfixe `umd_`), en deux parties ; Espaces l'inclut, les
  autres applications suivront ;
- pas de place réservée ni de clé `slot` (réponse 4) : chaque module est un bloc de la mémoire dynamique, d'une taille
  juste suffisante, tenu par une liste protégée du ramasse-miettes ; un nouveau module prend le premier identifiant libre
  (1 à 255), un module redéfini sous le même nom garde le sien ;
- le numéro de module est 256 + l'identifiant (257 à 511) : stable, il ne dépend plus du rang dans le menu (défaut 6) ;
- un élément : son genre, un nom facultatif (8 caractères au plus, unique dans le module), un texte principal
  facultatif (le texte, les cases, l'étiquette, le texte de départ d'une diffusion), puis ses clés ; le texte de départ
  d'une diffusion est donné par `init` (et non `text`, qui commence un élément) ;
- `bind Objet n [réglage]` : chaque application déclare ses objets et leurs réglages, avec les genres d'éléments
  permis ; Espaces : `Projector n` et `status`, `mode` (pads, valeurs), `volume`, `morph`, `blur`, `delay` (curseurs,
  potentiomètres, valeurs), `config` (valeurs ; une diffusion se lie au projecteur seul) ; un réglage ne porte jamais
  le nom d'une clé d'élément ;
- un bloc se termine par `End`, ou au premier mot qui n'est ni une de ses clés ni un élément ; un nom d'élément n'est
  pris que s'il est suivi d'un texte, d'une clé, d'un élément ou de la fin : un bloc de la configuration qui suit le
  module n'est pas pris pour un nom ;
- `UserModule "nom" remove End` retire un module ; « Remove unused modules » retire des panneaux un module qui n'existe
  plus ;
- erreurs 0882 à 0889 ; test Ex-3020 ;
- le menu Studio est reconstruit à chaque changement : ses chaînes sont désormais réutilisées (chaque reconstruction en
  prenait environ 245 sans les rendre).

### L'étape 2, écrite (12 décembre 2026)

Les éléments liés par `bind` sont actifs : toute modification passe par les requêtes des projecteurs, elle s'entend
aussitôt si une lecture est en cours.

- `pad … bind Projector n status` (ou `mode`) : la case de la valeur courante est allumée, un clic gauche donne la
  sienne au réglage. Les cases suivent l'ordre des choix de l'application : pour l'état, Actif, Muet, Solo, Arrêt
  (comme `"Actif|Muet|Solo|Arrêt"`) ; pour le mode, Manuel, Aléatoire 1, 2, 4, 8, 16, Hyper Slider. Une case de trop est
  grisée. Allumées, les cases Muet et Solo prennent leurs couleurs (rouge, jaune) ; `roles "..."` remplace les rôles ;
- un pad a 64 cases au plus (au-delà : 0887) ; ses colonnes : `lines n`, sinon celles du module (`columns`, 8 par
  défaut) ;
- `slider` : le curseur des modules (clic sur l'étiquette : la valeur tapée ; clic droit : la valeur par défaut) ;
  `dial` : les potentiomètres qui se suivent forment une grille, celle des potentiomètres du module (menu Studio) ;
- leurs bornes sont celles du réglage, que `min`, `max`, `default` peuvent resserrer ; leur format est celui de
  l'application (`%.1f dB`, `%.2f s`, `%.0f %%`), que `fmt` remplace ; l'étiquette : `label`, sinon le nom de l'élément,
  sinon celui du réglage ;
- `value` : « étiquette : valeur » (l'état, le mode, la configuration en clair, les nombres dans leur format) ;
- `separator` : un trait ; `text` : une ligne ;
- un pad sans `bind` reste inerte jusqu'aux scripts (étape 4) ; la diffusion est encore décrite par une ligne (étape 3) ;
- l'application fournit six fonctions (`umd_HostGet`, `umd_HostSet`, `umd_HostRange`, `umd_HostText`,
  `umd_HostChoice`, `umd_HostRole`) : la bibliothèque ne connaît pas les projecteurs ;
- test Ex-3021 (la description de tous ces éléments, les pads de 64 et 65 cases, deux liaisons refusées).

### Le module simplifié (décision de l'auteur, 12 décembre 2026)

L'étape 2 fonctionne, mais le module offrait trop pour sa finalité : rassurer celui qui découvre le logiciel, lui faire
essayer tout de suite une configuration sur sa machine, et lui faire comprendre ce qu'est une configuration. Il ne garde
que le volume, la ligne de la diffusion et la matrice :

```
settings(data(
UserModule "Projecteur 1"
    slider    volume  bind Projector 1 volume  label "Volume"
    diffusion diff    bind Projector 1
End
));
```

- pas de Solo, pas de Muet, pas d'aléatoire : le projecteur est mis en mode Manuel et Actif quand une diffusion est
  donnée ;
- le morphing dure une seconde, fixé, sans réglage, chaque fois qu'une configuration valide est introduite ;
- la matrice a N lignes et N colonnes si la piste a N canaux (les entrées et les sorties utilisées) ; elle affiche les
  poids tels qu'ils ont été tapés, non normalisés ;
- au départ, sans `init`, la matrice identité ;
- aucun texte supplémentaire.

Les pads, les potentiomètres et les valeurs restent dans le langage, pour d'autres modules.

### L'étape 3, écrite (12 décembre 2026)

- La ligne montre le texte de la configuration (« 1 > 1 ; 2 > 2, 3 0.5 » : chaque entrée, ses sorties, leurs poids, 1
  par défaut ; « conf … : » devant est accepté, une même sortie deux fois : la somme) ;
- un clic l'édite sur place ; chaque touche est appliquée dès que le texte est une diffusion des entrées sur les sorties
  de la piste ; sinon le texte passe en rouge et la configuration garde la dernière valide ;
- Entrée, ou un clic ailleurs, quitte la ligne ; Échap rend le texte qu'elle avait au clic et l'applique ;
- Cmd+V colle le presse-papiers : au curseur dans la ligne éditée, ou, la souris sur le module, à la place de la ligne
  (le texte collé y reste visible, rouge s'il n'est pas une diffusion). Le presse-papiers est lu par
  CMGS-auxiliary.eel, comme pour la console mSL (`mcon_PasteOther`) ;
- la matrice, en lecture seule : les numéros des entrées à gauche, des sorties en haut, les cases ayant un poids
  teintées, leur poids écrit quand il tient dans la case ;
- la configuration : `conf n`, ou `conf "nom"` (trouvée par son nom, sinon un nouveau numéro, le plus haut libre sous
  « copy »), sinon le nom du module. Elle est enregistrée dans la bibliothèque des configurations, comme par le Conf
  Editor : ses poids tels qu'ils ont été tapés, ses gains calculés. Elle est sauvée avec le projet ;
- à la définition du module : `init`, sinon l'identité ; erreur 0890 si ce texte n'est pas une diffusion ;
- l'application fournit huit fonctions de plus (`umd_HostDiffIO`, `umd_HostConfNorm`, `umd_HostConfIs`,
  `umd_HostConfNamed`, `umd_HostConfNew`, `umd_HostDiffKey`, `umd_HostDiffGet`, `umd_HostDiffSet`) ;
- test Ex-3022.

Avec cette étape, le module « Global » d'Espaces a deux actions de plus dans sa case Action :

- **Clear All** : chaque projecteur revient à son état de départ, comme dans une nouvelle instance, mais tous sont
  arrêtés, le projecteur 1 aussi (décision de l'auteur, 12 décembre 2026) ; le projecteur 1 reste le projecteur courant. Le morphing, le flou, le délai aléatoire et l'Hyper Slider
  reprennent leurs valeurs par défaut. Le volume revient à 0 dB, sans diffusion d'entrée ni de sortie, sans source. La
  banque, le groupe et l'item reviennent à 1. Avant cela, tout ce qui agit d'autre sur le son est débranché et remis à
  zéro : les threads mSL sont tués ; les MetaSurfaces et les Sound Brushes rendent leurs projecteurs, leur bibliothèque
  est vidée et leurs vues passent en Edit ; les métas et les blocs de modulation sont effacés ; les entrées de
  modulation des projecteurs et des réverbérations sont retirées ; les réverbérations reprennent leurs réglages par
  défaut, arrêtées, envois coupés ; les points d'écoute sont arrêtés ; les VU-mètres et les limiteurs sont arrêtés ; les
  réglages spatiaux et les trajectoires reprennent leurs valeurs par défaut ; les changements repassent en Run. Restent :
  le volume global, Adjust, les configurations, les canaux, les modules affichés ;
- **Remove all modules** : les modules des panneaux de tous les onglets sont retirés, sauf « Global » ; ils restent dans
  le menu Studio.

Après ces deux commandes, dans un ordre quelconque, plus rien ne consomme de CPU ni ne produit de son : tous les
projecteurs sont arrêtés. La première interaction avec le module « Projecteur 1 » rend le son (voir ci-dessous).

Les deux commandes sont aussi dans le menu Studio des cinq applications : « Remove all modules » après « Remove unused
modules » (sous-menu Modules Disposition), « Clear All » en dernière ligne. Espaces et Interstys gardent « Global » ;
Interstys les a aussi dans la case Action de son module « Global ». Ce que fait Clear All dans chaque application :

- **Espaces** : comme ci-dessus ;
- **Interstys** : les threads mSL tués, puis comme `settings(data( Interstys Clear All ))` : lignes, lecteurs, écrivains et
  effets supprimés, instances, modèles, courbes, valeurs des contrôles et liens MIDI effacés ;
- **Game Master** : les threads mSL tués, les lecteurs arrêtés et leur liste vidée, Auto Play arrêté (comme l'action
  « Stop and Clear »), les capteurs relâchés ;
- **FilePlayer** : les threads mSL tués, les VU-mètres et les limiteurs arrêtés, la lecture arrêtée et les événements
  datés oubliés (le Game Master peut relancer un clip) ;
- **ScriptMaster** : les threads mSL tués (il ne produit pas de son).

Au lancement, les cinq applications ont le look de `Std-Clear-GUI.mSL` comme réglage d'usine, ajustements des rôles
compris, et 4 onglets d'un panneau chacun. Les anciens projets ne sont pas migrés.

### La matrice cliquable (décision de l'auteur, 12 décembre 2026)

La matrice en lecture seule tente trop l'utilisateur : il veut cliquer dans ses cases. Elle devient donc un second moyen
d'écrire la diffusion, qui montre le lien entre la description, la matrice et le son perçu :

- un clic gauche dans une case vide y dépose un poids 1 ; dans une case non vide, il la vide (poids 0) ; les autres poids
  restent tels qu'ils étaient tapés ;
- la nouvelle matrice est appliquée aussitôt, comme une ligne tapée : la même configuration, un morphing d'une seconde,
  le mode Manuel, le projecteur actif ;
- la ligne est réécrite à chaque clic pour refléter exactement la matrice (« 1 > 1, 3 ; 2 > 2 ») ; si elle était en
  cours d'édition, le clic dans la matrice la quitte ;
- une matrice vidée de toutes ses cases donne une ligne vide : le projecteur ne diffuse plus rien (le silence).

Réalisation : `umd_DiffToggle(b, p, i, j)` (lit les poids par `umd_HostDiffGet`, bascule la case, applique par
`umd_HostDiffSet`), appelée par `umd_DiffMatrix` sur un clic gauche ; rien de nouveau à fournir par l'application.

### Clear All arrête aussi le projecteur 1 (décision de l'auteur, 12 décembre 2026)

- Clear All met tous les projecteurs à l'arrêt (Off), le projecteur 1 compris ; il reste le projecteur courant ;
- toute interaction avec un module utilisateur rend le projecteur de sa diffusion actif : un curseur, un potentiomètre, un
  pad, un clic dans la ligne, un clic dans la matrice. Le projecteur repasse Active (ni Mute ni Solo) et en mode
  Manuel, avec un morphing d'une seconde, sur la configuration que montre la matrice ;
- réalisation : `umd_Touch(b)` (`mSL_UserModules`), appelée par chaque élément avant `umd_HostSet` (`umd_Set`) et par
  le clic dans la ligne ; une neuvième fonction de l'application, `umd_HostDiffOn(o, n, c)`, que `umd_HostDiffSet`
  appelle aussi après avoir défini la configuration.
- correction après l'essai de l'auteur : la première interaction donnait l'ancienne configuration du projecteur (sa
  banque, son groupe et son item 1) ; Clear All laisse au projecteur le numéro de la configuration du module, mais le fait
  choisir de nouveau. Un projecteur qui n'est pas actif reçoit donc toujours la configuration, même si son numéro n'a pas
  changé, et son état est demandé en dernier. Le menu dit maintenant « Clear All (all the projectors off, nothing else
  acts on the sound) ».
- seconde correction : la cause réelle. Un projecteur qui quitte Off perd son choix (`updpstatus` : `prx_newchoice` à -1) ;
  dans le même `@block`, la boucle des projecteurs prenait alors sa banque, son groupe et son item, et oubliait la
  configuration demandée par `prv_rConf`. Une configuration chargée telle quelle (hors des groupes) marque maintenant le
  choix comme fait (`prv_Apply`, `Espaces-Projectors`). Vérifié par un essai automatique avec un crochet temporaire : avant
  la correction, la configuration 121 (item 1) après l'interaction ; après, celle du module.
- troisième décision (essai de l'auteur) : le module ne rend pas le projecteur actif à sa compilation. Sa définition
  définit seulement la configuration (`init`, sinon l'identité). Le projecteur devient actif sur un geste explicite :
  un clic dans la ligne, un clic dans la matrice, une ligne tapée ou collée. Les curseurs, potentiomètres et pads ne le
  rendent plus actif. `umd_HostDiffSet` ne fait que définir la configuration ; `umd_DiffApply` (hors définition,
  `umd_dInit`) et `umd_DiffToggle` appellent `umd_HostDiffOn`.
- précision de l'auteur : toute interaction avec le module le rend actif, le curseur de volume compris (les curseurs,
  potentiomètres et pads passent par `umd_Set`, qui appelle `umd_Touch` avant `umd_HostSet`) ; seule la compilation (la
  définition) ne le rend pas actif. Un pad lié à l'état du projecteur qui choisit Muet ou Solo l'emporte (demandé après).
- un Espaces vierge commence avec tous les projecteurs arrêtés (décision de l'auteur) : sans changer le code, par le
  fichier de démarrage `CMGS-data/Diffusions/Diffusion-1.mSL` : `prop 9 (Off); pload 1 9;` (les projecteurs 2 à 16 le
  sont déjà ; le projecteur 1 reste le projecteur courant). Un projet sauvé ne relit pas ce fichier : il garde ses états.
  Vérifié par un essai automatique (crochet temporaire, retiré) : le projecteur 1 Off au départ, et encore 3 s après.

### La matrice devient un widget (demande de l'auteur, 12 décembre 2026)

La ligne de commande et la matrice cliquable forment un widget à part, `mSL_ui_Matrix.jsfx-inc` (préfixe `mxw_`), utilisable
hors des modules utilisateurs. Il n'a pas de mémoire : des scalaires et des chaînes ; la matrice appartient à l'appelant
(`MXW_MAX` × `MXW_MAX` poids, 128). Il s'inclut après la partie 2 de `mSL_Console` (le collage) et les bibliothèques
d'interface.

- `mxw_Parse(s, ni, no, mx)` : une ligne (« 1 > 1 2, 2 ; 2 > 2 », préfixe « conf n : » accepté) en poids ; 1, 0 si ce n'est
  pas une diffusion de `ni` entrées sur `no` sorties ; `mxw_Text(mx, s)` : la matrice en ligne ; `mxw_Toggle(mx, i, j)` ;
- `mxw_Line(key, show, ni, no, mx)` : la ligne dessinée et éditée (clé : un nombre qui identifie la ligne chez
  l'appelant) ; rend `MXW_CLICK | MXW_EDIT` ; après une édition, `mxw_ok` (une diffusion valide, déjà dans `mx`) ; la ligne
  en rouge tant que `mxw_bad` ; `mxw_Frame()` une fois par `@gfx` (le collage attendu, la ligne quittée si elle n'est plus
  dessinée) ; `mxw_PasteAsk(key, replace)`, `mxw_Drop(key)` ;
- `mxw_Matrix(cs, mx, ni, no)` dessine ; `mxw_MatrixHit(cs, ni, no)` : 1 et `mxw_ci`, `mxw_cj` sur un clic gauche dans une
  case ; `mxw_Cell(w, no)` : la taille d'une case.

Les modules utilisateurs n'en gardent que l'application à leur projecteur (`umd_DiffApply`, `umd_DiffToggle`,
`umd_DiffShow`) ; leur clé de ligne est `umd_WKey(module, élément)`.

### L'étape 4, écrite (12 décembre 2026) : umod et les scripts

L'opération `umod` (opcode 144 d'Espaces ; `mSL_Evaluator` est maintenant inclus après la partie 2 des modules
utilisateurs, pour lier `mSL_144` à `umd_Op`) :

| Appel | Effet |
|---|---|
| `` umod(`set, M, élément, valeur) `` | un texte : son texte (une chaîne ou un nombre) ; une diffusion : la ligne à appliquer ; un pad, un curseur, un potentiomètre, une valeur : son réglage (`bind`), sinon sa valeur propre (bornée pour un curseur, un potentiomètre) |
| `` umod(`get, M, élément) `` | le texte, le texte de la configuration d'une diffusion, le réglage ou la valeur propre (un pad : la case allumée, -1 aucune) |
| `` umod(`apply, M, élément) `` | une diffusion : la ligne donnée par `` `set `` appliquée (son projecteur actif, morphing 1 s) ; 0, ou 890 |
| `` umod(`on, M, élément [, case [, geste]], f) `` | la fonction de ces interactions (case -1 : toutes ; geste 0 : tous) ; f = 0 la retire ; 32 par module |
| `` umod(`handler, M, f) `` | la fonction générique : les interactions sans fonction propre ; 0 : aucune |
| `` umod(`run, M) `` | le script du module relancé ; 1, 0 s'il n'en a pas |

- `M` : le nom du module (une chaîne), son identifiant (1 … 255) ou son numéro (257 … 511). L'élément : son nom (`` `diff ``).
- La fonction reçoit l'événement `ev`, comme dans l'exemple : un bloc de paires (clé, valeur), lu en table associative :
  `` ev[`mod] `` (l'identifiant du module), `` ev[`elem] ``, `` ev[`cell] ``, `` ev[`gest] ``, `` ev[`val] ``, `` ev[`err] ``.
  Il est fait comme `array(...)` le fait ; le ramasse-miettes le libère après le processus. Une fonction sans paramètre
  ne le reçoit pas.
- Seul écart avec l'exemple, imposé par mSL : un nom après l'apostrophe inverse est un identificateur ; les gestes
  s'écrivent `` `left ``, `` `right ``, `` `Alt_left ``, `` `Shift_left ``, `` `Cmd_left ``, `` `Cmd_Shift_Alt_right `` … ;
  `` `key `` : une ligne tapée ou collée (la valeur : le numéro de la configuration).
- La case d'un pad : 0 …; celle de la matrice : 1000 × (entrée) + sortie (comptées depuis 1), la valeur : son poids.
  La meilleure correspondance l'emporte : case et geste, puis geste, puis case, puis l'élément seul, enfin la générique.
- Chaque fonction s'exécute dans un processus à elle (`mSL_run_fct`) ; elle peut attendre (`wait`) sans bloquer
  l'interface ; les mouvements d'un curseur n'envoient pas plus de dix événements par seconde. Le script n'a pas besoin
  de boucle d'attente : le module garde ses fonctions (à vérifier à l'essai : les variables globales du script
  qu'elles utilisent, après la fin du script).
- Les éléments sans `bind` ont une valeur propre : un curseur, un potentiomètre dans `min` … `max` (0 … 1 par défaut),
  un pad (la case cliquée), une valeur, un texte. Un curseur ou un potentiomètre sans `bind` n'est plus une erreur.
- Le script : `script "fichier"` dans la description ; cherché tel quel s'il contient un « / », sinon dans le dossier
  Data du projet, puis dans REAPER/Data/CMGS ; lancé à la définition du module (pas à une redéfinition qui garde le même
  script : ses fonctions sont alors retirées, et le script relancé seulement s'il change), et au chargement du projet
  (quand le dossier du projet est connu, au plus tard 3 s après).
- Erreurs 0891 … 0899 (`CMGS-Erreurs`) ; test `Ex-3023`.

L'exemple réécrit avec les appels réels :

```
// Proj-1.mSL : le script du module "Projecteur 1"
var M = "Projecteur 1";
var choix = array("1 > 1 ; 2 > 2", "1 > 1, 2 ; 2 > 1, 2", "1 > 2 ; 2 > 1", "1 > 1 0");

function poser(k) (
    umod(`set, M, `diff, choix[k]);
    umod(`apply, M, `diff);
    umod(`set, M, `msg, sprintf(0, "Diffusion appliquée (morphing %.2f s)", umod(`get, M, `morph)));
);
function reagir(ev) (
    ((ev[`elem] == `choix) && (ev[`gest] == `left)) ? poser(ev[`cell]);
    ((ev[`elem] == `diff) && (ev[`err] != 0)) ?
        umod(`set, M, `msg, sprintf(0, "Erreur %04d : rien n'a changé", ev[`err]));
);
umod(`on, M, `choix, 3, `Alt_left, function (ev) local(m) (
    m = umod(`get, M, `morph);
    umod(`set, M, `morph, 10); poser(3); wait(10); umod(`set, M, `morph, m);
));
umod(`handler, M, reagir);
```
