---
title: "CMGS — fragment modules utilisateurs"
lang: fr-FR
---

# Les modules utilisateurs (existant et projet)

*Relevé du 11 décembre 2026, à la demande de l'auteur : décrire la conception actuelle des modules utilisateurs (un
script assemble des curseurs, des textes et des valeurs en un module, que l'on choisit ensuite dans le menu Studio
comme un module ordinaire), vérifier la cohérence de ce qui existe, puis proposer une suite : des modules utilisateurs
communs aux cinq applications, et un module qui permet de les construire à la souris. La première partie décrit le
code tel qu'il est ; la seconde est un projet, rien n'en est encore réalisé.*

## Ce qui existe

La première réalisation date de 2024 (les scripts d'essai `test39.mSL` et `test44.mSL` de `CMGS-Extra/mSL-Scripts/mSL_tests`).
Le Game Master en a le code complet ; Interstys en a une copie, identique ; Espaces, FilePlayer et ScriptMaster ont une
fonction `mSL_gui_ops` vide, qui rend `$undef`. Le manuel du Game Master la présente en quelques lignes (« Création de
blocs affichables : la fonction gui() », marquée « développement récent et non stabilisé »).

Le principe :

1. un script déclare des **curseurs** : ce sont des paramètres de l'application (ceux qu'elle a déjà, ou de nouveaux
   qu'il crée dans la zone des paramètres libres) ;
2. il les range dans des **boîtes** : une boîte de curseurs, une boîte de texte, une boîte d'information ; les boîtes
   se rangent elles-mêmes dans des boîtes horizontales ou verticales ;
3. il assemble ces boîtes en un **module**, qu'il **déclare** sous un nom et un numéro (0 à 31) ;
4. le menu Studio, reconstruit, montre le module parmi les autres ; choisi, il s'affiche dans le panneau ;
5. le module vit tant que le script qui l'a créé tourne ; l'utilisateur agit sur les curseurs, le script lit leurs
   valeurs.

Les opérations passent toutes par la fonction mSL `gui` (opcode 132), dont le premier argument est un mot-clé.

### La fonction gui

| Appel | Rend | Rôle |
|----------------|--------|-----------|
| `` gui(`slider, p) `` | le descripteur du curseur | le curseur du paramètre *p* (numéro ou nom court) |
| `` gui(`slider, p, label, nom, flags, sfmt, mfmt, min, max, déf, pas, …) `` | idem | déclare d'abord le paramètre *p* (11 arguments au moins, comme `parDcl`) |
| `` gui(`update, `params) `` | | reconstruit les blocs de paramètres après des déclarations |
| `` gui(`sbox, c1, c2, …) `` | une boîte `sbox` | une boîte de curseurs (tous des descripteurs `sldr`) |
| `` gui(`tbox, s) `` | une boîte `tbox` | une boîte de texte : la chaîne *s*, relue à chaque affichage |
| `` gui(`ibox, label, v1, …, fmt) `` | une boîte `ibox` | une ligne d'information (`ui_show`) : 2 à 6 éléments |
| `` gui(`hbox, b1, [w1,] b2, [w2,] …) `` | une boîte `hbox` | des boîtes côte à côte ; un nombre < 1024 après une boîte : sa largeur |
| `` gui(`vbox, b1, b2, …) `` | une boîte `vbox` | des boîtes l'une sous l'autre |
| `` gui(`module, b1, b2, …) `` | un module `umod` | le module : ses boîtes, de haut en bas |
| `` gui(`declare, m, "Nom", n) `` | *n* | inscrit le module *m* sous le nom et le numéro *n* |
| `` gui(`update, `modules) `` | | vérifie les modules inscrits et reconstruit le menu Studio |
| `` gui(`delete, `modules) `` | | efface toutes les inscriptions |
| `` gui(`delete, `sliders) `` | | retire tous les paramètres déclarés au-delà des paramètres de l'application |

Une erreur rend `$undef` (`Undef`), sans message.

### Les structures en mémoire

Chaque boîte est un bloc de la mémoire dynamique de mSL (`mSL_Dyn_Alloc`), dont le type est son nom de quatre lettres
(`sbox`, `tbox`, `ibox`, `hbox`, `vbox`, `umod`). Ses 16 premiers mots forment un en-tête commun (`ubx_*`, défini au
début de `GamePlayer.jsfx-inc`) :

| Mot | Nom | Contenu |
|----|--------|--------------|
| 0 | `ubx_ty` | le type de la boîte |
| 1 | `ubx_flgs` | `ubx_final` (0x100) : la boîte contient des éléments finals ; bit 1 : à recalculer |
| 2 | `ubx_mref` | la boîte de référence (le prototype ; une boîte se désigne elle-même) |
| 3 | `ubx_anc` / `ubx_name` | l'ancêtre (relatif), ou le nom |
| 4 | `ubx_lcnt` | le nombre de descendants directs |
| 5 | `ubx_icnt` | le nombre d'éléments (curseurs) |
| 6 | `ubx_1st` | le premier descendant (relatif) |
| 7 | `ubx_tcnt` | le nombre total de descendants |
| 8 à 11 | `ubx_l`, `ubx_t`, `ubx_w`, `ubx_h` | le rectangle (pixels) |
| 12, 13 | `ubx_minw`, `ubx_maxw` | les largeurs minimale et maximale |
| 14, 15 | `ubx_thread`, `ubx_thrdid` | (module) le fil mSL qui l'a créé et son identifiant |

Après l'en-tête viennent les références : les descripteurs des curseurs (`sbox`), la chaîne (`tbox`), le compte puis
les éléments (`ibox`), les boîtes puis leurs largeurs (`hbox`), les boîtes (`vbox`).

Le **module** est une copie aplatie de l'arbre : un en-tête, puis un en-tête de 16 mots par boîte de l'arbre, dans
l'ordre de la largeur (les boîtes du module, puis les enfants de la première, etc.). Chaque copie garde dans `ubx_mref`
l'adresse de la boîte d'origine, dans `ubx_anc` la position de son parent, et le parent note dans `ubx_1st` la position
de son premier enfant. C'est cette copie qui reçoit les rectangles calculés.

### L'inscription et le menu

Le Game Master tient 32 inscriptions (`dcbUModsSiz`) : le nom (`blockUsrNames`), le prototype (`blockUsrRefs`), sa
validité (`blockUsrChecks`, établie par `checkUsrMods`). `mkModuleMenu` place les modules valides à la fin de la liste
des modules, après GUI : ils prennent les numéros de module qui suivent (39 et plus dans le Game Master) ;
`blockUsrNum` passe d'un numéro de module au numéro d'inscription.

Un module peut être montré dans plusieurs panneaux. Chaque panneau a sa propre **instance** : une copie du prototype
(`mSL_bl_Dup`), rangée dans `blockUsrDesc` (64 places) sous le code `0x10000 | (panneau << 8) | numéro`
(`blockUsrCode`), créée au premier affichage.

### L'affichage

`show_UserModule` (appelée par `genericItemsPos` pour les numéros de module des modules utilisateurs) :

1. retrouve ou crée l'instance du panneau ;
2. vérifie que le fil mSL du module vit encore (`ubx_thread`, `ubx_thrdid`) ;
3. si le panneau a changé (taille, place) ou si l'instance le demande, calcule en deux passes : les hauteurs (une pile
   d'états dans la zone de travail `wa256` : vertical, on additionne ; horizontal, on prend le maximum), puis les
   rectangles de chaque boîte ;
4. dessine le cadre et le titre du module (`control_group`), puis chaque boîte finale : une `sbox` appelle `parCtl`
   pour chacun de ses paramètres (des curseurs ordinaires, avec toutes leurs commandes) ; une `tbox` écrit son texte
   (`ui_wraptext`), et demande un nouveau calcul si sa hauteur a changé ; une `ibox` lit ses éléments — un identificateur
   est cherché parmi les variables du fil du module (`mSL_idt_addr`), une chaîne reste telle quelle, un nombre positif
   est lu comme une adresse mémoire, un négatif comme une adresse de `gmem` — et les passe à `ui_show`.

Si le module n'est plus valide (le fil a fini, le prototype a disparu), le panneau montre une ligne « Error: User
Block … » et l'inscription est effacée.

Le drapeau « User Modules » du Processes Manager trace le calcul (valeur 2) ; la création d'une instance est toujours
écrite dans le journal.

### Les interactions

Il n'y a pas de fonction de rappel. Les curseurs étant des paramètres de l'application, le script lit leurs valeurs
(`` get(`pval, n) ``) et agit : `test44.mSL` tourne en boucle tant que le curseur « Run » vaut 1, et recopie à chaque
seconde deux intervalles de curseurs dans les configurations 998 et 999. Une boîte de texte montre une chaîne que le
script réécrit, une boîte d'information une variable du script.

Exemple (d'après `test44.mSL`) :

```
var run = gui(`slider, 204, "Run", "run", 0x2000,
              "%d", "Run: %d", 0, 1, 1, 1, 0);
var gain = gui(`slider, `VolGlob);
gui(`update, `params);
var msg = stralloc(); strcpy(msg, "Mon module");
var m = gui(`module, gui(`tbox, msg),
                    gui(`sbox, gain, run));
gui(`declare, m, "Mon module", 3);
gui(`update, `modules);
while (get(`pval, 204)) (
    wait(1);
    sprintf(msg, "Gain : %.1f", get(`pval, `VolGlob));
);
gui(`delete, `modules);
```

## La cohérence de l'existant

La relecture du code (Game Master et Interstys, 11 décembre 2026) relève les points suivants. Aucun n'a été corrigé :
ils sont à reprendre avec le projet ci-dessous.

| # | Gravité | Constat |
|--|-----|------------------------|
| 1 | bloquant | Les boîtes `hbox` et `vbox` dans un module ne fonctionnent pas. Dans la première passe, l'empilement d'une boîte saute son premier enfant (l'index de l'enfant est avancé à la place de celui du parent), la position d'un enfant ajoute deux fois celle du parent (`ubx_1st` est déjà relatif au module), la hauteur d'une boîte imbriquée n'est jamais rendue à son parent, et au retour le parent reprend la même boîte : la boucle ne finit pas. La seconde passe ne connaît pas `hbox` (erreur 0881). Les largeurs données à `hbox` sont gardées mais jamais lues. Seuls les modules « plats » (une suite de `sbox`, `tbox`, `ibox`) s'affichent ; c'est le cas des deux scripts d'essai, `test39` construisant un module à boîtes imbriquées sans le déclarer. |
| 2 | gênant | Les codes 0870, 0871, 0880, 0881 sont calculés puis oubliés : aucun message, aucune note d'erreur. |
| 3 | gênant | `` gui(`declare) `` accepte le numéro 32 (`n <= dcbUModsSiz`), une place au-delà des tableaux de 32 mots. |
| 4 | gênant | Les instances ne sont jamais rendues : quand un module devient invalide, son code et sa copie restent dans `blockUsrCode` / `blockUsrDesc`. Le code utilise le rang du module dans le menu, qui change quand on déclare ou retire un module : un panneau peut retrouver l'instance d'un autre module, ou d'un module mort, et rejeter alors (fil terminé) un module valide en effaçant son inscription. Les 64 places ne se libèrent qu'avec `` gui(`delete, `modules) ``. |
| 5 | gênant | Le Game Master protège du ramasse-miettes les instances (`mm_usr_prot`), pas les prototypes ; Interstys protège les deux. Dans le Game Master, un prototype n'est gardé que par les variables du script. |
| 6 | gênant | Le module n'est pas sauvé : à la réouverture du projet, il n'existe qu'une fois le script relancé. Les panneaux le désignent par son numéro de module, qui suit GUI : chaque nouveau module des applications (mSL Console, GUI) a décalé ces numéros. |
| 7 | gênant | La hauteur d'une `sbox` est fixée à sa création (`ui_jd_slidh` × nombre de curseurs) : elle ne suit ni la taille d'affichage (50 à 200 %), ni les potentiomètres de la rubrique GUI, ni les hauteurs de modules réglées à la souris. |
| 8 | mineur | Une `ibox` lit un nombre positif comme une adresse : une constante ne s'affiche pas, elle lit la mémoire. Sa largeur maximale est calculée mais pas utilisée. |
| 9 | mineur | Le nom donné à `declare` est une chaîne du script : la libérer (`strfree`) vide l'entrée du menu. |
| 10 | mineur | Les modules utilisateurs sont à la fin de la liste des modules, sans le sous-menu « User » attendu ; `gm_MenuGroup` sait le faire. |
| 11 | mineur | La création d'une instance et chaque calcul d'une `ibox` écrivent dans le journal même sans le drapeau « User Modules ». |
| 12 | mineur | Dans Interstys, `show_UserModule` déclare moins de variables locales que dans le Game Master : une quinzaine (`state`, `stack`, `txt`, `blk`…) y sont globales. |
| 13 | à noter | Le nom « module utilisateur » désigne aussi, dans Espaces, les modules Meta-Set A à D : ce sont des modules du code, sans rapport avec `gui`. |

## Projet : les modules utilisateurs, version 2

### Les buts

- les mêmes modules dans les cinq applications ;
- une description sous forme de données, lisible, exportable et sauvée avec le projet : le module existe sans que le
  script tourne ;
- les éléments actuels de CMGS : les cases de pad (avec leurs rôles et leurs couleurs), les curseurs et les
  potentiomètres de la rubrique GUI, les textes, les valeurs, les séparateurs ;
- des réactions : un clic, un curseur bougé, envoyés à un script, ou une commande mSL d'une ligne ;
- un sous-menu « User » du menu Studio ;
- un module pour les construire à la souris (plus bas).

### La bibliothèque

Une bibliothèque commune, `CMGS-libs/mSL_UserModules.jsfx-inc` (préfixe `umd_`), en deux parties comme `mSL_Settings` :
la partie 1 en `@init` (les données, l'analyse de la description, la sérialisation), la partie 2 en `@gfx` (l'affichage,
la souris, les menus, l'export). Les cinq applications l'incluent ; le code actuel (`ubx_*`, `show_UserModule`, les
opérations `sbox` … `module`) est retiré du Game Master et d'Interstys ; `` gui(`slider) `` reste (Interstys l'utilise pour
lire un paramètre).

### La description

Un module se décrit dans les settings, comme les autres blocs ; la même description sert au script, à l'export, à la
sauvegarde et au module de construction :

```
settings(data(
UserModule "Mixage"  slot 1  columns 8
    text "Les niveaux du mixage"
    pad 1  cells "Play|Stop|Fade|-|Mute A|Mute B|-|Reset"
          roles "aaa-mm-a"
    slider VolGlob
    slider LoopGain  label "Boucles"
    dial 200 "Spread" 0 1 0.5 "%.2f"
    value "Clips joués" count "%.0f"
    separator
    on thread "Mixage"
End
));
```

| Clé | Rôle |
|---------|-------------|
| `UserModule "nom"` | le module (un nom de 8 caractères au plus pour les pads, plus long pour le menu) ; `slot` 1 à 16 : sa place, stable, dans le sous-menu User |
| `columns n` | les colonnes des pads (8 par défaut) |
| `text "…"` | un texte, ou `text var` : une variable de chaîne du script (relue à chaque affichage) |
| `pad n  cells "…"  roles "…"` | *n* lignes de cases ; les rôles de `ui_jpad_roles_set` (action, valeur, menu, Mute, Solo…) |
| `slider p` / `dial p` | le curseur ou le potentiomètre d'un paramètre de l'application, par son nom court ou son numéro ; `label`, `min`, `max`, `fmt` le précisent sans changer le paramètre |
| `slider n "nom" min max déf "fmt"` | un paramètre propre au module (voir plus bas) |
| `value "label" x "fmt"` | une valeur montrée : une variable du script, un paramètre, ou une constante |
| `separator` | un trait |
| `row` … `endrow` | des éléments côte à côte (remplace `hbox`) ; `width f` pour la part de chacun |
| `on thread "nom"` | les événements envoyés au fil mSL de ce nom (voir plus bas) |
| `on cell k "commande"` | une commande mSL d'une ligne exécutée par le clic sur la case *k* |

La description est analysée une fois en une table compacte (la « forme compilée ») : un en-tête par élément, son type,
ses références, sa hauteur en lignes (et non en pixels : la hauteur réelle se calcule à l'affichage, d'après la taille
d'affichage, la rubrique GUI et la hauteur réglée du module). Les rangées ne s'imbriquent pas : une rangée contient des
éléments simples. C'est une limite voulue ; elle supprime l'algorithme à pile, cause des défauts 1 et 7.

### Les paramètres propres

Un module a besoin de valeurs à lui (un gain, une densité) sans prendre un paramètre de l'application. Chaque
application réserve une petite plage de paramètres utilisateur (par exemple 16 par module, dans sa plage de
`mSL_gmem_map`) : ils ont un curseur, sont modulables, sauvés avec le projet et lisibles par `` get(`pval) `` comme les
autres. `slider n "nom" …` en déclare un ; *n* est relatif au module (1 à 16).

### Les réactions

Deux mécanismes, au choix de l'auteur du module :

- **les événements** : chaque action (un clic sur une case, un curseur bougé, une valeur tapée) envoie un message au fil
  nommé par `on thread`, par le mécanisme existant (`event_Notify`, comme les capteurs le font déjà) : nom de
  l'événement `` `umod ``, code = l'élément, *p1* = la valeur, *p2* = le bouton et les touches. Le script attend avec
  `` event(`wait) `` et répond ; il peut changer les étiquettes, les couleurs, les valeurs (`` umod(`set, "Mixage", k, v) ``).
  Si le fil n'existe pas, l'action est ignorée et la case se grise ;
- **les commandes** : une case peut porter une ligne de mSL, exécutée comme dans la console (`mSL_Console`) : pour les
  actions simples, sans script qui tourne.

Les curseurs de paramètres agissent directement, sans script ; le script peut toujours les lire.

### La durée de vie et la sauvegarde

Le module est désormais une donnée de l'application, non d'un script :

- sa description compilée est sauvée avec le projet (un enregistrement `umd1` de `@serialize`, par `mSL_Serialize`) et
  exportée par le module Settings (une partie « User Modules ») ;
- les panneaux le désignent par son numéro de place (`slot`), stable, et non par son rang dans le menu (défauts 4 et 6) ;
- une seule instance par module : les rectangles sont recalculés par panneau à l'affichage, sans copie ;
- un module dont le fil a disparu reste affiché ; seules ses réactions par événements sont grisées ;
- `UserModule "nom" remove` retire un module ; `` umod(`list) `` les énumère.

### Les projecteurs rendus, les modules « morts » (2026-12-14)

Un module qui prend un projecteur (une interaction avec sa diffusion) note d'abord l'état de celui-ci : configuration,
mode, statut, Morph (Espaces : `d3u_tk`, sauvé avec le projet dans l'enregistrement `utk1`). Supprimer le module
(`remove`, ou Studio > Action > « Delete a user module… ») rend cet état au projecteur, sauf s'il a changé de
configuration depuis ou qu'une MetaSurface ou une Sound Brush le pilote ; le module est retiré de tous les onglets.
Le retirer d'un onglet ne change rien ; Clear All oublie ces états.

La partie vivante d'un module (ses valeurs propres, ses fonctions données par `` umod(`on) `` et `` umod(`handler) ``)
n'est pas sauvée : au chargement du projet, c'est son script (`script "fichier"`) qui la redonne. D'où la règle :
**un module qui a des fonctions déclare son script**, et ce script est le code du module (il enregistre les fonctions,
il peut aussi redéfinir le module : le même script n'est pas relancé). Pour ne pas l'oublier :

- un module sans `script` qui reçoit une fonction d'un fil lancé depuis un fichier prend ce fichier comme script (son
  nom seul s'il est dans le dossier Data du projet ou dans REAPER/Data/CMGS, sinon son chemin) ; une ligne du log le dit ;
- un module « mort » le montre sous son titre, en rouge : son script introuvable (0899) ou non compilé (un clic le
  relance), ou des éléments sans `bind` et aucune fonction (il lui faut un script) ;
- une interaction avec un élément sans `bind` et sans fonction écrit une ligne dans le log (une fois par module).

### Le menu

Le menu Studio reçoit un sous-menu « User » : les modules définis, par place ; puis « New user module… » (ouvre le
module de construction sur une place libre) et « Import… » (une description déposée). Un module utilisateur peut être
mis dans n'importe quel panneau, dans plusieurs, et retiré par « Remove unused modules » quand il n'est plus défini.

## Projet : le module User Editor

Un module, « User Editor », construit un module utilisateur à la souris ; le module construit s'affiche à côté et se
met à jour à chaque changement.

### Le pad

| Case | Contenu | Souris |
|--|---------|---------|
| 0 | le module édité : « User 3 : Mixage » | gauche : le suivant ; droit : menu (les modules, New, Duplicate, Remove) |
| 1 | le nom | gauche : le taper |
| 2 | Add | menu : Text, Pad line, Slider, Dial, Value, Separator, Row |
| 3 | l'élément choisi : « 4 / 9 : slider LoopGain » | gauche : le suivant (Shift : le précédent) ; droit : la liste |
| 4 | Up / Down | déplace l'élément |
| 5 | Delete | retire l'élément (Backspace) |
| 6 | Reaction | l'événement ou la commande de l'élément |
| 7 | Action | Export (mSL settings), Settings -> log, Revert, Test (simule un clic) |

En dessous, les propriétés de l'élément choisi, une ligne par propriété (comme le menu Settings des vues Space) :
étiquette, paramètre (menu des paramètres de l'application, par famille), plage, format, rôles et couleurs des cases,
largeur dans une rangée.

### L'édition directe

Dans le module construit, une touche (e) passe en édition : un clic choisit un élément (cadre doré), un glissé le
déplace, Alt + glissé le met dans la rangée voisine, un clic droit ouvre ses propriétés, Backspace le retire. Un dépôt
de fichier mSL sur le module remplace sa description. Les touches suivent le schéma commun (une touche par image,
`GM_key_take`).

### L'export

L'export écrit la description en settings, dans le dossier Data du projet (`Nom-gm-umod-date.mSL`, avec l'étiquette de
l'application) ; le module Settings l'inclut dans ses exports de session. Un script peut donc créer un module
(`settings(data( UserModule … End ))`), puis le faire vivre par ses événements.

## Les étapes proposées

1. **Corriger et isoler l'existant** : les défauts 2, 3, 5, 11 et 12 (des corrections locales), puis la bibliothèque
   `mSL_UserModules` avec les éléments actuels (texte, curseurs, valeurs, sans rangées), dans le Game Master et
   Interstys ; le code `ubx_*` retiré ; `test44` réécrit en test automatique (Ex-0031).
2. **La description en settings**, la forme compilée, la sauvegarde `umd1`, le sous-menu User, les places stables.
3. **Les pads et les potentiomètres**, les rangées, les paramètres propres.
4. **Les réactions** : événements et commandes.
5. **Les trois autres applications** (Espaces, FilePlayer, ScriptMaster) et la partie « User Modules » du module
   Settings.
6. **Le module User Editor**, puis l'édition directe.
7. Le manuel général (un chapitre de la partie mSL) et le manuel du Game Master (la section « gui() » remplacée).

## Les questions pour l'auteur

1. Faut-il garder l'appel `` gui(`sbox …) `` (les scripts existants), ou peut-on le remplacer par la description en
   settings ? Les deux scripts d'essai connus datent de 2024.
2. Les rangées sans imbrication suffisent-elles, ou faut-il des colonnes dans les rangées ?
3. Les réactions : les événements vers un fil, les commandes d'une ligne, ou aussi des fonctions mSL (lambdas) gardées
   avec le module ?
4. Combien de places : 16 modules utilisateurs par application, 16 paramètres propres chacun ?
5. Un module utilisateur doit-il pouvoir piloter une autre application (par `gmem`, comme les surfaces de contrôle) ?
