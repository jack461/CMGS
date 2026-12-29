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
(`remove`, ou Studio > Action > « Remove a user module… ») rend cet état au projecteur, sauf s'il a changé de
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

### Le menu d'un module : menu Configurations (2026-12-15)

Une ligne de l'en-tête, `menu Configurations`, donne au module un menu du clic droit (sur son titre ou ses diffusions ; pas sur ses pads, curseurs, potentiomètres) : **Load a configuration** (une configuration de la liste : ses poids passent dans la configuration propre de la première diffusion du module liée à un projecteur, que le projecteur reçoit, sauf si le module est Off), **Save as new configuration…** (la matrice du module sous un numéro et / ou un nom demandés : « 120 », « Large », « 120 Large » ; un nom seul prend un numéro libre), **Replace configuration** (une configuration existante prend les poids du module, son nom est gardé).

L'hôte fait tout, sans script : le mot 13 de l'en-tête du module vaut 1 (`umd_hd[13]`), `umd_CfMenu` construit le menu (les configurations par `umd_HostConfItems`, en sous-menus de 100 au-delà de 40), la demande passe par `control.prompt` et `umd_CfPrompted` (appelée par `umd_Frame`) ; la définition passe par `umd_HostDiffSet`. Erreurs 0872 (un autre mot que Configurations, ou pas de diffusion liée), 0873 (la réponse : un numéro hors de 1 à 4094 ou déjà défini, un nom pris), 0874 (plus de numéro libre, plus de mémoire). Test Ex-3028 ; tutoriel `Tuto-01-Projecteur-1.mSL`.

Le mot `show` de l'en-tête ouvre le module dans l'onglet courant quand sa description est déposée ou exécutée (sauf si un panneau de l'onglet le montre déjà) : il est ajouté au panneau affiché le moins rempli ; un onglet « live » ou plein : l'onglet suivant, montré (`umd_ShowK`). Pas au chargement du projet : les panneaux sauvés suffisent. `` umod(`show, "nom") `` fait de même depuis un script. Le tutoriel `Tuto-01-Projecteur-1.mSL` l'utilise.

## Projet : le script attaché au module (2026-12-15)

### Le besoin

Un module utilisateur a deux aspects : sa **structure** (la description `UserModule … End` : les éléments, leurs
liaisons, sa présentation) et son **comportement** (un script : les réactions aux interactions, et les opérations pour
lesquelles il a été écrit). Un module qui ne fait que présenter autrement des réglages existants n'a pas de script : il
est complet tel quel. Pour les autres, le script doit voyager avec le module : dans le projet, dans un préset REAPER
d'Espaces, dans un export. Aujourd'hui seule sa **référence** (`script "fichier"`) est gardée : un préset emporté dans
un autre projet, ou un fichier déplacé, laisse un module « mort ».

### Les décisions de l'auteur

1. **Où vit le script** : un script de l'écosystème CMGS (la bibliothèque distribuée `REAPER/Data/CMGS-data`, avec
   `Scripts` et ses sous-dossiers ; ou `<CMGS>/`, `REAPER/Data/CMGS`, le dossier des profils) est gardé par sa
   référence relative (un préfixe à ajouter pour la bibliothèque, à côté de `<Project>/` et `<CMGS>/`) : une mise à jour de la bibliothèque (ReaPack) profite à tous les projets. **Tout autre script**,
   le dossier `Data` du projet compris, est **copié** dans une structure attachée au module et sauvée avec lui ; cette
   copie fait foi.
2. **Le rechargement** depuis le fichier d'origine est **explicite** : une entrée du menu du module, à la demande de
   l'utilisateur (typiquement en mise au point).
3. **L'indicateur** est donné par Espaces à une **fonction du script**, appelée avec un événement.
4. **L'export** garde aussi le script : une section exportée rechargée met le script du module dans la situation
   « loaded ».

### Le texte du script et son origine

- À la définition du module (sa description déposée ou exécutée, avec `script "fichier"`, ou le fichier qui lui donne ses
  fonctions : `umd_AutoScript`), Espaces lit le fichier une fois : hors de `<CMGS>/`, son texte est copié dans un bloc de
  la mémoire dynamique (type `'umsc'`), avec son **origine** (le chemin complet, ou `<Project>/…`) ; le module garde
  l'adresse de ce bloc.
- Le texte est rangé à raison de 3 octets par mot (exacts en simple précision : la sauvegarde ne les altère pas) ; une
  limite de 64 Ko par script ; au-delà, une erreur, et le module garde sa seule référence (comme aujourd'hui).
- Un script copié doit se suffire à lui-même : ses dépendances (les fichiers qu'il charge à son tour) ne sont pas
  copiées ; elles doivent être sous `<CMGS>/`. Une ligne du log le rappelle quand le script en charge.
- Un script sous `<CMGS>/` n'est pas copié : à l'ouverture du projet, il est relu depuis son fichier ; introuvable, le
  module est « mort » (rouge sous son titre, comme aujourd'hui).

### La compilation depuis la mémoire

Le script copié est compilé depuis son texte, sans fichier : l'hôte compile aujourd'hui un fichier (`doMslCompile`) ;
la console compile déjà des lignes en mémoire et le presse-papier entier (Cmd+E). L'étape 1 généralise ce chemin :
compiler un texte en mémoire comme un fichier (ses messages d'erreur nommés par le module : « Projecteur 1 (script) :
ligne 12 … »). Le fil lancé est celui du module (`umd_sSt`, `umd_LnPoll` : son état connu, « non compilé » montré sous
le titre).

### La fonction de démarrage

Le script déclare sa fonction de démarrage comme les autres réactions du module, sur un pseudo-élément `start` (comme
`power`) :

```
umod(`on, "Projecteur 1", `start, function (ev) (
    (ev[`val] === `new) ? ( ... construire, initialiser l'état ... ) :
    (ev[`val] === `loaded) ? ( ... relire l'état gardé (umod(`kept ...)) ... ) :
    (ev[`val] === `reload) ? ( ... le script a changé : garder ou refaire l'état ... );
));
```

Espaces l'appelle **une fois**, dans un fil à part, **après la fin du code principal du script** (quand ce code a fini
de déclarer ses fonctions), avec `` ev[`val] `` :

| Valeur | Quand |
|---|---|
| `` `new `` | la description déposée ou exécutée : une définition fraîche (première définition, ou redéfinition qui change la description) |
| `` `loaded `` | l'ouverture du projet, un préset REAPER chargé, une section exportée rechargée (`restore`) |
| `` `reload `` | « Reload script from file » (le menu du module) |

Un script sans fonction `start` fonctionne comme aujourd'hui (son code principal s'exécute à chaque lancement).

**Le code principal relancé** : à l'ouverture du projet, le script copié s'exécute de nouveau en entier ; s'il contient
la description du module (`settings(data( UserModule … End ))`, le cas des tutoriels), celle-ci est **identique** à
celle qui est installée : une redéfinition identique ne change rien (ni les valeurs propres ni l'état ne sont effacés,
pas d'événement `` `new ``). Seule une description différente est une redéfinition.

### L'état sauvé

Le tas mSL ne peut pas être sauvé (des adresses, des fonctions, des fils en cours) : l'état qui doit survivre est
**explicite**.

- **Les valeurs propres** des éléments sans `bind` (curseurs, potentiomètres, pads, valeurs : `umd_Own`) sont sauvées
  avec le module ; elles sont rendues avant l'appel de `start`.
- **Un dictionnaire par module** : `` umod(`keep, module, clé, valeur) `` (la clé : un symbole ou une chaîne ; la valeur :
  un nombre ou une chaîne ; 0 sans valeur : la clé retirée), `` umod(`kept, module, clé [, défaut]) ``. Des limites
  (256 clés, des chaînes de 1024 caractères au plus) et une erreur au-delà.
- Les réglages liés à Espaces (projecteurs, configurations, Morph…) sont restaurés par Espaces lui-même.
- La règle pour l'auteur d'un script : **ce qui doit survivre va dans `keep`** ; à `` `loaded ``, il le relit.

### Le menu du module

Le menu du clic droit (sur le titre du module, ses diffusions) existe dès que le module a un script ou
`menu Configurations` ; ses entrées de script :

- **Reload script from file** : le fichier d'origine relu (le chemin gardé ; introuvable : une erreur, la copie reste) ;
  la copie remplacée, le script recompilé, ses fonctions remplacées, `start` appelée avec `` `reload `` (l'état gardé) ;
- **Write script to file…** : la copie écrite dans un fichier (une origine perdue, un projet reçu d'un autre) ;
- une ligne non cliquable : l'origine (« copie de /…/Mon-module.mSL », « <CMGS>/Scripts/… »).

### La sauvegarde dans le projet

L'enregistrement `'umd1'` passe à la version 2 (son mot 2) : après le bloc de chaque module, ses valeurs propres, son
dictionnaire et la copie de son script (0 mot sans copie). Un projet de version 1 se lit comme aujourd'hui. Un préset
REAPER d'Espaces passe par @serialize : il emporte le tout.

### L'export

L'export des réglages (le module Settings, l'export de session) reçoit une partie `umod` : pour chaque module, sa
description, puis

```
UserModule "Projecteur 1"  power Off  menu Configurations  restore
    …ses éléments…
    origin  "/Users/…/Mon-module.mSL"
    source  "…le texte du script, en morceaux…"
    keep    `gain 0.5   keep `nom "Large"
    own     volume 0.8
End
```

- `restore` : la description rechargée est une **restauration** : son script reçoit `` `loaded `` (pas `` `new ``),
  avec l'état écrit dans la description ;
- `source "…"` : le texte du script, en plusieurs chaînes mises bout à bout (une chaîne mSL a une longueur limitée) ;
  à vérifier : l'échappement des guillemets et des fins de ligne dans une chaîne mSL, sinon un codage du texte ;
- un script sous `<CMGS>/` s'exporte par sa référence (`script "<CMGS>/…"`), sans `source`.

### Les étapes proposées

1. La compilation d'un texte en mémoire (le chemin de la console généralisé), ses erreurs nommées par le module.
2. La copie du script à la définition (bloc `'umsc'`, l'origine), la compilation depuis la copie à l'ouverture du
   projet ; `'umd1'` version 2 ; un test de chargement d'un ancien projet.
3. La fonction `start` (`` `new ``, `` `loaded ``) ; la redéfinition identique sans effet.
4. L'état : les valeurs propres sauvées, `` umod(`keep) `` / `` umod(`kept) `` ; un test Ex-30xx.
5. Le menu : Reload script from file (`` `reload ``), Write script to file…, l'origine.
6. L'export (partie `umod`, `restore`, `source`, `keep`, `own`) et son rechargement en `` `loaded ``.
7. Un tutoriel à script (le bouton On/Off et ses messages, retiré des tutoriels le 2026-12-15) récrit avec `start` et `keep` ; les manuels (général FR + EN, AI-Kit) ; les erreurs.

## Projet : modules utilisateurs et méta-algorithmes, une convergence (2026-12-15)

*Réflexion ouverte, à la demande de l'auteur : elle ne fait pas partie de la version 1.0 et sera relue à tête reposée.
Elle part de deux constats : le module utilisateur a besoin d'une sémantique (aujourd'hui confiée au script, § 17.4), et
le méta-algorithme (chapitre « Modulations, méta-algorithmes et réverbération ») en apporte une, avec une interface
figée. Renvois : ce chapitre-là, le chapitre « Du patch au méta : Interstys », et § 17.4 (le script attaché).*

### L'intuition

Le méta et le module utilisateur répondent à la même demande : **donner à l'utilisateur une poignée sur un ensemble de
réglages**, sous un nom et dans une forme qu'il a choisis. Le méta y répond par le **sens** (des paramètres qui pilotent
plusieurs cibles dans des plages choisies, des presets, des blocs qui calculent) avec une **présentation fixe**
(Meta-Set : un pad, un fader par paramètre). Le module utilisateur y répond par la **présentation** (une mise en page
déclarée : pads, curseurs, potentiomètres, diffusions, textes) avec un **sens minimal** (chaque élément lié à un seul
réglage) que le script complète.

D'où la proposition : ne pas voir le méta comme un autre genre de module, mais comme **le kit de la sémantique** des
modules utilisateurs ; et le module utilisateur comme **le kit de la présentation** des métas. Chacun garde son rôle ;
ils se rejoignent sur des notions communes (la cible, le paramètre, le preset) au lieu de les dupliquer.

### Ce qui existe de part et d'autre (au 15 décembre 2026)

**Le méta d'Espaces** (`Espaces-Meta`, `Espaces-Algo`, la lecture dans `Espaces-Set-Table`, erreurs 2429 … 2433) :

- une réserve de 64 blocs (LFO, Random, Math), calculés à chaque bloc audio dans @block (`mb_Block`) ; leurs sorties sont
  des sources de modulation (MetaSurface, Sound Brush, entrées d'autres blocs) ;
- 16 métas ; un méta a des **lignes** : un nom, une cible (un bloc et l'un de ses réglages : `mb_ValK`), un min, un max,
  un défaut ; les lignes **du même nom** forment un **paramètre**, qui a une position u dans [0, 1] (la cible vaut
  min + u (max − min), géométrique pour un réglage logarithmique, arrondie pour un entier : `ma_Val`) ;
- 32 presets (les positions des paramètres), 8 sorties nommées, 4 entrées (une source extérieure branchée sur un bloc) ;
- la forme mSL `Meta "nom" block … link … param "Vitesse" > l1 rate 0.05 2 0.2 … output … preset … End` ;
- l'édition : Meta-Block A … H (un bloc chacun), Meta-Edit A … D (un méta chacun : ses lignes, ses sorties, ses
  entrées, son graphe) ; la commande : Meta-Set A … D (le méta, ses presets, un fader par paramètre) ;
- sauvés avec le projet : `'mbk1'` (les blocs), `'mta1'` (les métas).

Prévu mais pas fait : des cibles hors des blocs (un réglage de projecteur, de réverbération, de Sound Brush…), la
MetaSurface de presets, la couche commune `mSL_Meta` (préfixe `mta_`), le méta d'Interstys (des effets au lieu de
blocs, plusieurs instances).

**Le module utilisateur** (`mSL_UserModules`, les fonctions `umd_Host…` d'Espaces) :

- une description `UserModule "nom" … End` : en-tête (`short`, `script`, `columns`, `power`, `menu Configurations`,
  `show`), puis des éléments (texte, pad, curseur, potentiomètre, valeur, séparateur, diffusion) ;
- `bind` : un objet de l'hôte et l'un de ses réglages (Espaces : `Projector n` et `status`, `mode`, `volume`, `morph`,
  `blur`, `delay`, `config` ; `umd_BindObj`, `umd_BindSet`) ; sans `bind`, une valeur propre ;
- les réactions : `` umod(`on) ``, `` umod(`handler) `` (des fonctions mSL, dans des fils) ; `` umod(`set|`get|`apply) `` ;
- le bouton On/Off, le menu des configurations, l'ouverture au dépôt ; le projet du script attaché (§ 17.4).

### Les recoupements, notion par notion

| Notion | Le méta | Le module utilisateur | Vers une notion commune |
|---|---|---|---|
| La cible | un réglage d'un bloc (`mb_ValK`) | un réglage d'un objet de l'hôte (`umd_BindSet`) | **une table des cibles de l'hôte**, qui contient les deux |
| La valeur | une position u dans [0, 1], projetée sur la plage de chaque cible | la valeur du réglage, dans sa plage propre | le paramètre a une position ; l'élément montre le paramètre |
| Le regroupement | un paramètre = les lignes du même nom (plusieurs cibles) | un élément = une cible | **le paramètre**, qu'un élément montre |
| Les états mémorisés | les presets (positions des paramètres) | les configurations (matrices d'une diffusion), par le menu | une **liste nommée** commune : Load, Save as new, Replace |
| La présentation | Meta-Set, figée | la description, libre | le module utilisateur ; Meta-Set en devient un cas **généré** |
| Le calcul | des blocs dans @block, en continu | aucun ; le script, en mSL dans @gfx | le méta reste le **moteur** ; le script reste la **logique** |
| Les entrées, les sorties | entrées extérieures, sorties nommées (sources de modulation) | aucune | le module montre celles de son méta |
| La forme écrite | `Meta … End` | `UserModule … End` | deux blocs de settings qui se **référencent** |
| L'édition | Meta-Edit, Meta-Block | la description ; plus tard le User Editor | deux éditeurs, l'un du sens, l'autre de la forme |

### Ce qui les distingue : ne pas tout fusionner

- **Le temps.** Un méta calcule en continu, à chaque bloc audio ; un script réagit par événements, dans @gfx, avec la
  latence d'un affichage. Une modulation ne doit pas passer par un script ; une séquence d'opérations (charger, attendre,
  enchaîner) ne doit pas passer par des blocs.
- **La nature.** Un méta est un **processus** (il produit des signaux) ; un module est une **commande** (il montre et
  modifie). Un méta sans module reste utile (piloté par une MetaSurface, par MIDI, par un autre méta) ; un module sans
  méta aussi (le relooking de réglages existants, le cas de « Projecteur 1 »).
- **La multiplicité.** Dans Espaces, un méta est unique ; dans Interstys, un méta aura plusieurs instances. Un module
  utilisateur est unique (un identifiant) mais peut être montré dans plusieurs panneaux. Un module qui référence un méta
  d'Interstys devra donc nommer une **instance**.

La convergence porte donc sur les **notions** (cible, paramètre, preset, liste nommée) et sur la **présentation**, pas
sur les moteurs.

### Le modèle proposé : des couches, toutes facultatives

1. **Les cibles** : ce que l'hôte offre à régler (une table par application).
2. **Les paramètres** : un nom, une plage, une échelle, un défaut, une unité, une ou plusieurs cibles.
3. **Les listes nommées** : les presets des paramètres, les configurations des diffusions.
4. **Le moteur** : un méta (ses blocs, ses connexions, ses entrées, ses sorties).
5. **La présentation** : la description du module (ses éléments, chacun lié à une cible ou à un paramètre).
6. **Le comportement** : le script, pour ce qui n'est pas déclaratif.

Un module utilisateur est une présentation (5) qui s'appuie sur tout ou partie des autres couches. « Projecteur 1 » :
5 sur 1, avec 3 (les configurations). Meta-Set : 5 généré sur 2, 3 et 4. Un module « composé » : 5 sur 2 (ses propres
paramètres, qui pilotent des réglages de plusieurs projecteurs), sans moteur et sans script.

### La table des cibles de l'hôte

La pièce commune, et le premier travail. Chaque application déclare ses objets et leurs réglages ; pour chaque réglage :

- son **nom** (un mot, comme les clés des settings : `volume`, `rate`, `decay`) ;
- sa **plage**, son **échelle** (linéaire, logarithmique, entière, une liste de mots), son **unité** (dB, Hz, ms, %) ;
- sa **lecture** et son **écriture** (des fonctions de l'hôte, appelées dans @gfx comme aujourd'hui `ma_Apply` et les
  liaisons des modules) ;
- ses **éléments permis** (un réglage à états, comme `status`, se montre par un pad ; un réglage continu par un
  curseur), comme le masque de `umd_BindSet` aujourd'hui ;
- s'il peut être **modulé en continu** (une cible de méta qui suit un bloc à chaque bloc audio) ou seulement **posé**
  (une valeur écrite à chaque changement).

Une cible s'écrit `Objet n réglage` (`Projector 1 volume`, `Reverb A decay`, `SoundBrush 2 brush`, `Listener B z`) ;
dans un méta, ses blocs gardent leurs noms locaux (`l1 rate`) ; depuis un module, un bloc d'un méta s'écrit
`Meta "Houle" l1 rate`. `umd_BindObj` / `umd_BindSet` deviennent la déclaration de cette table ; `mb_ValK` devient
l'entrée de l'objet `Block`.

Une difficulté à regarder : les cibles des métas sont écrites dans @gfx et lues par @block ; une cible « modulée en
continu » hors des blocs (le volume d'un projecteur qui suit un LFO) doit être appliquée dans @block, avec un lissage,
comme les modulateurs des MetaSurfaces le font déjà pour leurs propres réglages.

### Le paramètre, notion commune

Un paramètre : un nom (8 caractères au plus), une plage, une échelle, un défaut, une unité, une position u dans
[0, 1], et une ou plusieurs cibles, chacune avec sa propre plage (éventuellement inversée : « Chaleur » qui baisse une
fréquence). La même notion sert :

- **dans un méta**, comme aujourd'hui ;
- **dans un module**, sans méta : la description déclare ses paramètres, et ses éléments s'y lient :

```
UserModule "Ensemble"  menu Presets  show
    param  niveau  range -40 6  unit dB  default 0
                   > Projector 1 volume   > Projector 2 volume -46 0
    param  flou    range 0 1  default 0
                   > Projector 1 blur   > Projector 2 blur 0 0.5
    slider  niveau  bind param niveau
    dial    flou    bind param flou
    value   v       bind param niveau
End
```

- **depuis un module, ceux d'un méta** : `slider v bind Meta "Houle" Vitesse`.

Plusieurs éléments peuvent montrer le même paramètre (un curseur et sa valeur) ; un paramètre bouge par n'importe quelle
source (un élément, un preset, une MetaSurface, MIDI, un script) et tous ses éléments suivent.

**Une syntaxe à aligner.** Il en existe déjà trois : celle qui est écrite
(`param "Vitesse" > l1 rate 0.05 2 0.2`, une ligne par cible, le nom répété), celle du projet d'Espaces
(`param "Vitesse" 0.05 2 log 0.2 > l1 rate`) et celle du projet d'Interstys (la même, avec `list`). La forme à clés
ci-dessus (`range`, `scale`, `default`, `unit`, puis les cibles `>`) les unit ; la forme écrite resterait acceptée.

### Les listes nommées : presets et configurations

Les presets d'un méta (des positions de paramètres) et les configurations d'une diffusion (des matrices) ont la même
vie : une liste numérotée et nommée, Load, Save as new (un numéro et / ou un nom), Replace, Rename, Delete. Le menu
Configurations d'un module utilisateur (« Le menu d'un module », plus haut) en est la première interface ; `menu Presets` serait la seconde, sur la
même mise en œuvre (la demande, les sous-menus par centaines, les erreurs 0873 / 0874 généralisées).

Où vivent les presets : ceux d'un méta lui appartiennent (un module qui le montre montre les siens) ; ceux d'un module à
paramètres propres appartiennent au module. Un preset ne garde que des positions ; il ne dépend donc pas des plages des
cibles, qu'on peut retoucher sans le perdre.

La **MetaSurface de presets** (prévue au chapitre des méta-algorithmes) devient alors générale : elle pilote les
paramètres de n'importe quel module ou méta, en mélangeant ses presets.

### Le moteur : un méta pour un module

Deux degrés :

- **la référence** (d'abord) : l'en-tête du module nomme un méta (`meta "Houle"`) ; le module montre et pilote ses
  paramètres, ses presets, choisit les sources de ses entrées, et peut montrer ses sorties (leur valeur, un petit graphe).
  Le méta reste unique, partageable entre plusieurs modules, et s'édite dans Meta-Edit ;
- **la possession** (plus tard, à discuter) : la description du module contient son méta ; le méta naît et meurt avec
  le module, s'exporte avec lui. Plus simple pour l'utilisateur (un seul objet), plus délicat pour la réserve des blocs
  et les références croisées.

### Meta-Set devient un module généré

Un méta **génère** la description d'un module utilisateur : un pad (le preset courant, le précédent, le suivant, Save,
Save as new), un curseur par paramètre (son nom, son unité), une ligne pour ses entrées. Le module généré est un module
utilisateur ordinaire : l'utilisateur peut l'exporter, le relooker (le réordonner, changer un curseur en potentiomètre,
ajouter un bouton On/Off, une diffusion). Meta-Set A … D resterait quelque temps pour les projets existants, puis serait
retiré. Meta-Edit et Meta-Block restent les outils de construction du moteur, à côté du futur User Editor pour la
présentation.

### Le comportement : ce qui reste au script

Avec les paramètres et les listes nommées, une bonne part de ce qu'on demanderait à un script devient déclarative : un
réglage qui en pilote plusieurs, des plages et des échelles, des presets, des modulations (par les blocs). Il reste au
script ce qui est **séquentiel ou conditionnel** : enchaîner des opérations, attendre, réagir à un événement par une
suite d'actions, construire des réglages par calcul.

Deux conséquences pour le projet du § 17.4 :

- **les événements portent sur les paramètres**, pas sur les éléments : `` umod(`on, M, `param, `niveau, f) `` reçoit
  chaque changement de `niveau`, quelle qu'en soit la source ; le script suit le sens du module, pas ses widgets ;
- **l'état sauvé diminue** : les positions des paramètres et les presets sont sauvés nativement ; `` umod(`keep) `` ne
  garde que l'état propre au script.

### Les autres applications

La table des cibles est la seule partie propre à chaque hôte. Le module utilisateur (`mSL_UserModules`) est déjà
générique, à ses fonctions d'hôte près ; le méta est prévu générique (`mSL_Meta`). Avec la convergence, Interstys aurait
ses modules utilisateurs (ses cibles : les clés des tables de ses effets, readers, writers, lignes ; un méta = une
instance d'`Algorithm` à paramètres déclarés), puis peut-être le Game Master (les réglages envoyés aux lecteurs).

### Les questions ouvertes

1. **Référence ou possession** du méta par le module ? (proposé : la référence d'abord)
2. **Les paramètres propres d'un module** sans méta : sont-ils un « méta sans blocs » (rangé dans la liste des métas,
   édité par Meta-Edit) ou une partie du module ? Le premier unifie davantage ; le second est plus simple à expliquer.
3. **La syntaxe** du paramètre : la forme à clés proposée convient-elle, et faut-il garder la forme écrite aujourd'hui ?
4. **Meta-Set** : le remplacer par des modules générés, et quand ?
5. **Les cibles modulées en continu** hors des blocs : lesquelles en ont besoin (volume, flou, position d'une source) ?
6. **Les noms** : « méta », « méta-algorithme », « module », « module utilisateur », « paramètre », « preset »,
   « configuration » ; un vocabulaire commun aux manuels avant d'écrire le code.
7. **L'ordre** par rapport au § 17.4 : la table des cibles et les paramètres d'abord (ils réduisent ce que le script
   aura à faire), le script attaché ensuite ?

### Pour la version 1.0 : rien à changer, des points de cohérence

Rien de ce projet n'entre dans la 1.0. Pour qu'elle reste cohérente avec cette direction :

- le manuel n'appelle pas Meta-Set un « module utilisateur » (vérifié) ; les commentaires d'`Espaces-Algo` le font
  (« the user modules Meta-Set A … D ») : à renommer en « the command modules » pour éviter la confusion ;
- la syntaxe `param` écrite aujourd'hui reste valide dans toute évolution (compatibilité des fichiers des utilisateurs) ;
- `menu Configurations` est déjà la forme générale (`menu` suivi d'un mot) : `menu Presets` s'y ajoutera sans rien
  casser.

### Un chemin possible (après la 1.0)

1. La table des cibles d'Espaces (projecteurs, réverbérations, Listener, Sound Brush, MetaSurface, blocs), et
   `umd_BindObj` / `umd_BindSet` / `mb_ValK` réécrits par-dessus.
2. Les cibles des métas étendues à toute la table (posées d'abord ; modulées en continu ensuite).
3. Le paramètre dans les modules (`param … > …`, `bind param`), la syntaxe unifiée.
4. Les listes nommées communes, `menu Presets`.
5. `meta "nom"` dans l'en-tête d'un module ; la génération d'un module depuis un méta ; le retrait de Meta-Set.
6. Les événements sur les paramètres ; le script attaché (§ 17.4).
7. La couche commune `mSL_Meta` ; Interstys.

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

## Projet : l'élément matrix et le mode Cible des projecteurs (16 décembre 2026)

La demande de l'auteur : un script affiche dans un module utilisateur une matrice N × P, de taille quelconque, qui suit la
place que le module lui donne ; son contenu est lié par programme à une matrice réelle, celle d'un projecteur ou un bloc
de la mémoire dynamique que le script lit et écrit. Ses précisions :

- pour un projecteur, la matrice montrée est celle des **poids actuels** : les gains (0 … 1) de chaque case de la matrice
  de diffusion, ceux qu'on entend. Le but est d'**expliciter le morphing** en montrant la variation des coefficients ;
- un mode où **le script écrit les valeurs d'une matrice cible**, et où Espaces fait l'interpolation au niveau des
  échantillons : le projecteur ne gère plus qu'un petit nombre de choses, comme le morphing ;
- **pas d'édition à la souris**.

### L'élément matrix

```
UserModule "Matrice P1"  script "Matrice-P1.mSL"
    matrix gains "Projecteur 1"  bind Projector 1
    matrix m2  rows 4 cols 8  min 0 max 1  fmt "%.2f"
End
```

- `rows n`, `cols n` (1 … 128) : sa taille ; lié à un projecteur (`bind Projector n`), la taille est celle de la piste :
  ses entrées × ses sorties. Sans lien et sans taille : erreur 0901.
- `min`, `max` : l'échelle des couleurs (0 et 1 par défaut) ; `fmt` : le format des nombres (`%.2f` par défaut) ;
  `scale dB` : l'échelle des couleurs en dB (min -60, max 0 par défaut), les nombres en dB.
- L'affichage : une case par coefficient, teintée par sa valeur ramenée entre min et max (vide à 0) ; les numéros des
  lignes et des colonnes ; la valeur écrite dans la case quand elle y tient. Les cases remplissent la place que le module
  leur donne : sa largeur, et sa hauteur réglée par la poignée sous le module (`ui_jheight`, comme une diffusion).
  Une ligne sous la matrice dit sa taille et sa source, ou la case sous la souris et sa valeur (« 3 > 5 : 0.42 »).
- La souris ne modifie rien. Un clic gauche dans une case est un événement pour le script (ev[`cell] = 1000 × ligne +
  colonne, ev[`val] la valeur), comme dans une diffusion.
- Le rafraîchissement : à chaque passage de `@gfx`, `umd_Frame` regarde les matrices montrées (une somme de contrôle, 20
  fois par seconde au plus) et redessine quand elles ont changé : le morphing se voit, les écritures du script aussi.

### Ses sources, et l'accès par le script

La matrice montre, dans cet ordre de priorité : la source donnée par `umod(`bind ...)`, sinon celle de sa description
(`bind Projector n`), sinon ses valeurs propres (un bloc alloué pour elle, 0 au départ).

```
umod(`bind, mod, el, m, rows, cols)     le bloc m du script (size(m) >= rows x cols) : m[(i - 1) * cols + j - 1] est la
                                        case de la ligne i, colonne j ; le script l'écrit, l'affichage suit
umod(`bind, mod, el, `Projector, n)     les gains en cours du projecteur n (lecture seule)
umod(`bind, mod, el, 0)                 de nouveau la source de sa description, ou ses valeurs propres
umod(`get, mod, el)                     une copie (un nouveau bloc rows x cols, dans le même ordre)
umod(`get, mod, el, i, j)               la case i, j (à partir de 1, comme les numéros montrés)
umod(`set, mod, el, i, j, v)            écrit une case (valeurs propres, ou le bloc lié ; un projecteur : erreur 0902)
umod(`set, mod, el, m)                  copie le bloc m dans la matrice (ses rows x cols premières valeurs)
umod(`size, mod, el)                    array(rows, cols)
umod(`size, mod, el, rows, cols)        nouvelle taille (valeurs propres : gardées dans la partie commune)
```

Le bloc lié reste référencé par le module (son runtime) : le GC, qui suit les références des blocs, ne le libère pas. Les
liens donnés par un script ne sont pas sauvés : à la réouverture du projet, le script du module les donne de nouveau.

### Le mode Cible d'un projecteur (étape 3, écrite le 16 décembre 2026)

```
call(`target, n, m, rows, cols [, t])   le projecteur n prend la matrice m (rows x cols gains, 0 ... 1) comme cible ;
                                        Espaces y va en t secondes (par défaut son Morph), interpolé à chaque échantillon
call(`target, n, 0)                     le projecteur rendu : sa configuration rechargée, avec son Morph
call(`target, n)                        1 s'il est piloté par un script
```

C'est le mécanisme des MetaSurfaces et des Sound Brushes (`ms_BlockHook`, `sb_BlockHook`) : le projecteur piloté est en
mode manuel et actif ; les chargements de configuration sont ignorés ; le script publie (une copie dans un double tampon,
un numéro de séquence écrit en dernier) ; `@block` copie la cible dans `prx_pcons`, puis `buildiff` lance l'interpolation
existante, échantillon par échantillon, dans le temps demandé. Un projecteur piloté par une MetaSurface ou une Sound Brush
refuse le script (erreur 0903), et réciproquement. Clear All rend tous les projecteurs.

Une matrice liée au projecteur montre alors le chemin de ses poids vers la cible, ce que demandait l'auteur.

### Étapes

1. L'élément `matrix` : description, affichage ajusté, valeurs propres, `bind Projector n` (les poids actuels), `get`,
   `set`, `size`, le rafraîchissement. Test Ex-3030. Écrit le 16 décembre 2026.
2. `umod(`bind ...)` : un bloc du script, un projecteur, 0. Écrit le 16 décembre 2026.
3. Le mode Cible (`call(`target ...)` : `tg_Take`, `tg_Publish`, `tg_BlockHook`, `tg_Release` dans Espaces.jsfx-inc ;
   l'alerte 6 des vues MetaSurface et Sound Brush), test Ex-3031. Écrit le 16 décembre 2026.
4. L'outil `CMGS-data/Scripts/Tools/Espaces/CMGS-Tool-ESP-Morphing.mSL` (le module « Morphing » : un pad de cibles, le temps,
   les poids actuels du projecteur 1 et la cible), l'AI Kit ; le manuel reste à mettre à jour par l'auteur.

Après le premier essai de l'auteur (16 décembre 2026) : des cases de 14 points au plus par défaut (une matrice trop haute
pour le panneau n'était pas montée du tout) ; une rangée trop haute pour la place restante s'y loge, cases plus petites ;
les éléments `matrix` qui se suivent sont côte à côte, en une rangée (`umd_MxRun`, `umd_MxRowH`), qui compte pour une dans
le partage de la hauteur ajoutée ; le message « no function for this interaction » seulement pour un module sans aucune
fonction (un curseur lu par `umod(`get)` n'en demande pas) ; `call(`cpu [, k])`, la charge de l'audio (mesures : 10 x 10,
0,13 à 0,32 cœur pendant un morphing).

Le coût des matrices pleines (essai de l'auteur, Espaces-Test-10, piste de 84 canaux, cible « Tous » : 84 x 84 = 7056
cases, mixées et interpolées à chaque échantillon : son haché, un morphing de 4 s étiré sur des dizaines de secondes).
La liste des cases (`prx_pactl`) saute déjà les cases nulles de la cible et de la matrice ; deux ajouts (décidés par
l'auteur, 16 décembre 2026, testés le même jour sur Espaces-Test-10) :

1. Le mixage saute les entrées silencieuses (sous 10^-9, -180 dB : REAPER ajoute un bruit d'environ 10^-17 contre les
   nombres dénormalisés, une entrée muette n'est jamais exactement 0) : les cases de la liste, rangées par entrée, en
   groupes (`itp_grp` : entrée, début, nombre ; `itp_Groups` après `buildiff` / `upddiff`).
2. L'interpolation adaptative : tous les `itp_K` échantillons (1, 4, 8, 16, 32), les pas de ces échantillons cumulés (la
   durée du morphing gardée) ; `itp_K` monte quand l'audio du dernier bloc a pris plus de la moitié de sa durée (un cran
   par 0,1 s au plus), descend quand la moyenne reste sous le quart pendant 1 s (`itp_Adapt`, `@block`). Le texte CPU du
   module Global l'indique ; `call(`cpu, 5)` le donne. Au départ d'un morphing, le pas est au moins celui qui garde
   environ 250 cases par échantillon (`itp_Start`) : sans cela, les premiers blocs au pas 1 dépassaient 5 fois leur durée ;
   le pas revient à 1 après 1 s sans morphing (la charge de base d'une piste de 84 canaux, environ 0,25, ne passait pas
   sous le seuil bas).

Les crans 64 et 128 en réserve (l'auteur, 16 décembre 2026) : atteints seulement quand la charge reste forte au pas 32
(`ITP_KMAX`, 0,3 s entre ces crans) ; un morphing part au plus à 32 ; le pas ne monte que pendant un morphing (une charge
forte sans morphing ne vient pas des interpolations). Mesure, « Tous » en 84 x 84 : le surcoût du morphing passe de 0,10
cœur (32) à 0,06 (64) et 0,03 (128) ; marches de gain à 750 Hz (64) et 375 Hz (128), à écouter.

Mesures (Espaces-Test-10, 84 x 84, transport arrêté, morphings de 2 s) : « Tous » avant, 1,4 cœur et des morphings étirés ;
après, 0,32 cœur en moyenne, 0,5 au plus, chaque morphing dans sa durée. Une matrice pleine dont toutes les entrées ont du
son reste hors de portée (7056 produits par échantillon : environ 1,4 cœur pour le seul mixage).

Essai de l'auteur (17 décembre 2026, Espaces-Test-10, 84 canaux, lecture d'un fichier stéréo) : le morphing tient, 0 xrun,
le plus long bloc 7,13 ms sur 10,67, la charge d'Espaces sous 4,5 %. La ligne sous le module ne le rendait pas plus bas que
sa hauteur automatique (`ui_jheight(igb, hneed, hneed, ...)`) : son minimum compte désormais les rangées de matrices à
des cases de 2 points (`umd_MxRowMin`), et une hauteur plus petite que l'automatique est donnée au module (ses matrices
s'y logent).

Au passage : un `script "<CMGS>/Scripts/..."` (un chemin abrégé avec un « / ») n'était pas résolu par `umd_ScriptFind` ;
c'est le chemin que `umd_AutoScript` donne au module d'un script déposé depuis un sous-dossier de REAPER/Data/CMGS.

## Les modules utilisateur dans Interstys (23 décembre 2026)

Interstys accepte les mêmes descriptions qu'Espaces : `UserModule ... End` dans ses settings, et `umod(...)`. Un module et des
blocs d'Interstys (`Algorithm`, `Instance`...) peuvent être dans les mêmes settings. Il n'y a pas d'objet à lier : `bind` donne l'erreur
0885, et c'est le script qui relie un élément à un réglage.

### Ce qui a été ajouté

| Ajout | Où | Usage |
|---------------------------|--------------------------------|-----------------------------------------|
| le geste `` `drop `` | `umod`, dans toute application | un fichier son déposé sur un élément : `ev[`val]` est son chemin, `ev[`cell]` la case d'un pad |
| `scale lin` ou `scale log` | `slider` et `dial` sans `bind` | l'échelle d'une fréquence ou d'une durée (0 < min < max, sinon l'erreur 0883) |
| `` call(`param, instance, nom) `` | Interstys | la valeur d'un paramètre d'une instance ; un texte pour une entrée ou une sortie ; `$undef` si elle n'existe pas |
| `` call(`file, instance, ligne) `` | Interstys | le fichier son d'une ligne |
| `Line id file ""` | settings d'Interstys | le fichier retiré : une ligne neuve et muette (1 s par défaut), la mémoire rendue |
| `Line id file "…" maxlen s maxmem p` | settings d'Interstys | le début seulement d'un fichier trop long : *s* secondes au plus, ou ce que *p* % de la mémoire des lignes peut contenir |
| `` call(`chan, instance, ligne) `` | Interstys | le nombre de canaux d'une ligne (ceux de son fichier : 1 pour un son mono) |
| `` call(`freq, instance, effet, canal) `` | Interstys | la fréquence (Hz) mesurée par un fréquencemètre ; canal 1 : le premier ; 0 : pas de hauteur nette |
| `` call(`maxlen, instance, ligne) `` | Interstys | les secondes lues d'un fichier trop long ; 0 s'il est lu en entier |
| `` call(`status, instance, lecteur) `` | Interstys | l'état d'un lecteur : 1 s'il joue, + 2 s'il est Mute, + 4 s'il est Solo |
| `pad … beside` | description, dans toute application | le pad est sur la même ligne que le pad qui le précède ; la largeur est partagée selon le nombre de cases |
| `dial … groups n` | description, dans toute application | ce potentiomètre commence une nouvelle grille, partagée en *n* groupes de même largeur, côte à côte (sous un pad de *n* cases : un groupe par case) ; dans un groupe, une ligne, ou plusieurs lignes égales si la place manque (4 : 2 + 2) |
| `` umod(`dots, module, pad, case, c1 [, c2 [, c3]]) `` | `umod`, dans toute application | des pastilles sur une case (0, 1…) d'un pad sans `bind` : *c1* à gauche, *c2* et *c3* à droite ; une couleur `0xRRGGBB` (0 : un anneau vide), `` `mute ``, `` `solo ``, ou -1 (aucune) ; erreur 0906 |

Le geste `` `drop `` n'appelle qu'une fonction donnée avec ce geste. Ni la fonction générale de l'élément, ni celle du module
(`handler`) ne le reçoivent : elles attendent une valeur, pas un chemin. Sans fonction, le fichier reste à l'application. Un pad d'une
seule case accepte le fichier sur toute sa ligne.

La limite d'un fichier trop long est gardée par ligne (`its_LnMax`, en échantillons), sauvée avec le nom du fichier (record `lfil`)
et écrite par `Dump` et par les exports (`maxlen`). Un fichier déposé à la main sur le module Line est lu en entier. Les pastilles ne
sont pas sauvées : le script du module les redonne, avec ses fonctions.

Quand un fichier remplace celui d'une ligne (`Ln_Rebind`), une boucle réglée sur toute la ligne s'étend à tout le nouveau fichier, et un
lecteur qui lisait tous les canaux lit tous ceux du fichier. Avant, la boucle gardait sa durée (la première seconde, dans le
tutoriel), et un fichier mono était refusé par un lecteur stéréo (erreur 2758).

### Ce que l'hôte fournit

`mSL_UserModules_Host.jsfx-inc` réunit ce qu'il faut à une application sans `mSL_Panes` ni objets. Sa partie 1 donne les numéros et les
noms des modules ; elle est incluse avant `mkModuleMenu`. Sa partie 2 donne les fonctions `umd_Host...` vides. L'hôte écrit
`umd_HostChOk` et `umd_HostDiffIO`, puis appelle :

- `umd_Extract` au début de l'analyse des settings, et `umd_Stage` à la fin ;
- `umd_Frame` à chaque `@gfx`, `umd_Show` à la place du module, `umd_DropFile` pour chaque fichier déposé ;
- `umd_SerMods` dans `@serialize` (Interstys : le record `umd1`, écrit seulement s'il existe un module).

### Le tutoriel

`CMGS-data/Scripts/Tools/Interstys/CMGS-Tool-INT-Averse.mSL` : quatre cases où déposer des sons, quatre lecteurs en grains, un Mixer, quatre
filtres pour trois bandes, 1 à 16 canaux par bande, une Reverb. Les bandes vont dans le bus 48, dont les canaux se suivent
(« Séparées ») ou se superposent (« Ensemble ») ; la Reverb le lit en entier, et l'envoie dans `Out`.

`CMGS-Tool-INT-Galets.mSL` : le même, avec quatre potentiomètres sous chaque case (`groups 4`), propres à chaque lecteur : taille,
densité, vitesse, gain (`vol`). « Niveau » est devenu le gain des quatre entrées du Mixer. Module « Galets », instance `galets`, bus 47 : il
peut servir à côté d'Averse.

Dans les deux (2026-12-28), un effet Scramble, à ses valeurs par défaut, suit le filtre du médium et un autre celui de l'aigu : en
« Ensemble », les trois bandes d'un même canal se recombinaient presque exactement en leur signal d'origine. Le script d'Averse ne
reprend plus les instances de ses versions antérieures.
 Les curseurs portent le nom des paramètres de l'algorithme ; une seule ligne les relie tous. Test
Ex-1071.

`CMGS-Tool-INT-Ressac.mSL` (2026-12-27) : un seul son, lu en allers-retours (type de boucle `bounce`), séparé en quatre bandes
écrites sans fin dans quatre lignes courtes, d'où quatre lecteurs en mode Grains tirent leurs grains. Les réglages de l'écran (moyennes et balances)
sont des paramètres que l'algorithme n'emploie pas : ils sont gardés avec le projet, et le script en déduit les réglages de chaque lecteur.

### Les présets des modules (2026-12-28)

Un module dont un pad porte la clé `presets` a des présets : la dernière case de ce pad devient le menu Action (Save, Save N°, Reload, Load N°,
Set identification), qu'un clic droit sur le titre du module ouvre aussi. Un préset est un fichier du dossier Data du projet,
`CMGS-INT-Averse-Preset-3.mSL` : l'application (INT, ESP, SCM), le module, l'identification (« Preset » par défaut), le numéro (1 à 32). Il est cherché
dans le projet, puis dans `REAPER/Data/CMGS-data/Presets` ; il n'est écrit que dans le projet, par `CMGS-auxiliary.eel`.

```
settings(data(
UserModule "Averse"  preset 3 "Preset"
    taille 150
    place 1
    onLoad  1 "<ProjectDir>/Media/pluie.wav" 1
End
));
```

C'est un script : le déposer dans la fenêtre le charge aussi. Les pads (la case allumée), curseurs, potentiomètres et diffusions qui ont un nom sont
gardés sans aucun script. Au chargement, toutes les valeurs sont d'abord données, puis les fonctions des éléments sont appelées comme si on les avait
bougés (geste `` `left ``, quatre fils à la fois) ; quand toutes ont fini, `onLoad` est appelée. Un élément inconnu est ignoré, une ligne du log le dit.

Les éléments liés (`bind`) à un réglage de l'hôte sont rendus un par un, les diffusions d'abord (`umd_PrBound`, état 6) : on attend que l'hôte ait
pris une valeur (0.25 s au plus) avant de donner la suivante. Espaces n'a en effet qu'une place par type de demande : les Morph de deux
projecteurs, demandés en même temps, se remplaceraient ; et une diffusion qui prend un projecteur met son Morph à 1.

| Appel | Rôle |
|----------------|-----------|
| `` umod(`onSave, M, function () (array(1, …))) `` | rend ce que le script ajoute au préset : nombres, chaînes, symboles, à plat ; commencer par un numéro de version |
| `` umod(`onLoad, M, function (d) (…)) `` | appelée en dernier ; `d` : ces mots, ou `$undef` ; elle peut attendre (`wait`) |
| `` umod(`changed, M [, v]) `` | met l'étoile du titre (`v` 0 : l'enlève) ; les gestes de l'utilisateur la mettent déjà, sauf un clic droit sur un pad |
| `` umod(`action, M, "A|B", f) `` | des entrées du script en tête du menu Action ; `` ev[`val] `` : 1, 2… |
| `` umod(`onRandom, M, function (x) (…)) `` | menu Action, Random, 5 à 95 % : des variations au hasard des réglages, faibles si `x` est petit ; sans cette fonction, l'entrée est inactive ; l'étoile est mise |
| `` umod(`random, M, x) `` | la même chose depuis un script (`x` de 0 à 100) ; rend 1, ou 0 sans fonction |
| `` umod(`reset, M) `` | menu Action, Reset defaults (29 décembre 2026) : les curseurs, les potentiomètres et les pads nommés reprennent leur `default` ; rend 1, ou 0 si un préset est en cours |
| `` umod(`onMemory, M, function (x, total, dyn, libre) (…)) `` | menu Action, Memory use (voir plus bas) ; sans cette fonction, l'entrée est inactive |
| `` umod(`memory, M) `` | `array(x, total, dyn, libre)`, maintenant |
| `` umod(`memory, M, x) `` | le choix `x` (0 à 100), comme dans le menu ; rend 1, ou 0 sans fonction |
| `` umod(`onHelp, M, function () (…)) `` | menu Action, Help (en tête ; inactive sans cette fonction) : la fonction écrit une aide et l'affiche |
| `` umod(`help, M) `` | la même chose depuis un script ; rend 1, ou 0 sans fonction |
| `` umod(`help, M, `clear) `` | une aide nouvelle, hors de l'écran |
| `` umod(`help, M, `title, "x") `` | un titre |
| `` umod(`help, M, "x", "y"…) `` | des lignes (`""` : une demi-ligne vide) ; trop longues, elles sont coupées entre deux mots |
| `` umod(`help, M, `color, 0xRRGGBB) `` | la couleur des textes qui suivent |
| `` umod(`help, M, `back, 0xRRGGBB [, a]) `` | la couleur du fond, son opacité (0.9) |
| `` umod(`help, M, `show) ``, `` `hide `` | l'affiche sur le module, l'enlève |
| `` umod(`onKey, M, function (key, où, a, b, mods) (…)) `` | les touches tapées, la souris sur le module (voir plus bas) ; rend 0 : touche refusée |
| `` umod(`instance, M, `a [, `b…] [, `own]) `` | les instances d'Interstys que le module pilote (4 au plus ; 0 : aucune ; erreur 0916) : le module Patch affiche le nom du module et l'ouvre ; à redonner par le script, non sauvé. `` `own `` : le module les possède, « Remove… » propose de les retirer avec lui ; cela est sauvé, avec l'instance |
| `` umod(`instance, M) `` | la première, ou 0 |
| `` umod(`preset, M) `` | le numéro du préset en cours (0 : aucun) |
| `` umod(`preset, M, `save [, n]) ``, `` `load `` | sauve (sans demander confirmation), charge ; l'opération continue après l'appel |
| `` umod(`preset, M, `busy) `` | 1 tant qu'elle n'est pas finie |
| `` umod(`preset, M, `ident [, "x"]) `` | l'identification (lettres, chiffres, `_`) |

`onSave` rend un `array(...)`, et non un `data(...)` : `data` ne contient que des constantes. Un chemin situé dans le dossier du projet est écrit
relatif (`<ProjectDir>/`). Le numéro, l'identification et l'étoile sont dans le pad (mots 9, 10, 14), donc sauvés avec le projet ; le préset n'est
pas relu à l'ouverture : les valeurs du projet l'emportent.

Le code : `mSL_UserPresets.jsfx-inc`, inclus par la partie 2 de `mSL_UserModules`. L'hôte appelle `umd_PrFrame()` après `umd_Frame()`, `umd_ThrEnd(fil, ok)`
après `mcon_End` (la valeur rendue par `onSave`), et donne son code, `#umd_hostC`. Erreurs 0907 à 0913. Tests Ex-1074 (Interstys), Ex-3047 (Espaces).

Identification ? (étape 3, 28 décembre 2026), la dernière entrée du menu Action : les identifications qui ont des présets, dans le projet et dans
`REAPER/Data/CMGS-data/Presets` (notées « CMGS »). Pour chacune : la prendre (Use it), ou charger un de ses présets. La liste vient de `CMGS-auxiliary.eel` 1.13
(commande 34 : les fichiers d'un dossier d'après le début de leur nom ; `umd_IdAsk`, `umd_IdRead`) ; 32 identifications au plus. Un préset se met dans
le dossier commun en y copiant son fichier ; les sons du projet (`<ProjectDir>/…`) ne le suivent pas.

Une variable dans un `data` (28 décembre 2026) : `£ nom` est remplacé par la valeur de la variable externe `nom` (`ext nom = 48;`), un nombre, une
chaîne ou un symbole, avant l'analyse de `settings` : dans tous les blocs, dans toutes les applications (`mSL_DataExt`, appelée par l'évaluateur). La
valeur est lue à chaque exécution. Erreur 0914. Les variables `ext` sont communes à tous les scripts d'un plugin : un nom propre à chaque module.

Des ressources pour un module (Interstys ; les bus, seul type pour le moment) : `` get(`resource, "Averse", `bus, k) `` réserve, au nom de son
propriétaire, son bus de rang `k` (1, 2… ; 1 par défaut) : un bus dont rien ne se sert, depuis le 64 en descendant ; ensuite, toujours le même.

| L'appel | Ce qu'il fait |
|---|---|
| `` get(`resource, "Averse", `bus, k) `` | le bus de rang `k` ; `$undef` : aucun bus libre |
| `` get(`resource, "Averse", `bus, k, n) `` | le bus `n`, s'il n'est à personne (pour un projet plus ancien) ; 0 : un bus libre |
| `` get(`resource, "Averse", `bus, k, `free) `` | le rend ; son numéro, ou 0 |
| `` get(`resource, "Averse", `free) `` | rend toutes ses ressources ; leur nombre |

Les réservations sont enregistrées avec le projet (bloc `rsv1` : le type, le numéro, le rang, le propriétaire ; un type inconnu est ignoré). Erreur 0915.
Exemples : Averse, Galets et Ressac. Test Ex-1075.

Reset defaults (29 décembre 2026) suit le chemin d'un préset : les valeurs sont données, les fonctions des éléments appelées, puis `onLoad`, avec
`$undef`. Un pad ne bouge que s'il a un `default` (la case, à partir de 0 ; sans `bind`). Ne changent pas : les sons, les diffusions, la part de
mémoire, le numéro du préset ; l'étoile est mise, et Reload redonne le préset. Un outil n'a rien à écrire, si ses fonctions suffisent à un Load.

La mémoire (`onMemory`, 28 décembre 2026) : menu Action, Memory use : Default, 2, 3, 5, 10, 15, 20, 30, 50 % ; le choix en cours est coché, la dernière
ligne dit ce qui est libre. Le plugin ne limite rien lui-même : il garde le choix et appelle la fonction, à qui il revient de relire ses sons, plus courts
ou plus longs. `x` est le choix, en % de la mémoire dynamique (0 : Default, ce que le script prend de lui-même) ; `total`, la mémoire du plugin ; `dyn`, sa
mémoire dynamique ; `libre`, ce qui en reste ; tous trois en mots. Le choix est dans le pad (mot 5), donc sauvé avec le projet et gardé quand le module est
défini de nouveau ; il n'est pas dans les présets. Le script le relit par `` umod(`memory, M) `` à chaque chargement d'un son. Dans Interstys, il devient
le `maxmem` d'un bloc Line (0.1 au moins). Averse, Galets et Ressac : dans les deux premiers, chacun des quatre sons a le quart du choix (20 % sans choix) ; dans Ressac, le
son a le choix moins les quatre lignes, 1 % au moins (40 % sans choix). Erreurs 0893, 0898, 0909. Test Ex-1077.

L'aide a deux tampons de 8192 mots : celui où l'on écrit (`umd_hlB`), copié par `` `show `` dans celui que l'on affiche (`umd_hlS`). Une seule est affichée
à la fois ; le module s'agrandit s'il le faut et si le panneau a la place. Le premier clic, n'importe où, l'enlève et ne fait rien d'autre (`umd_HlFrame`,
avant le dessin des panneaux). Erreur 0913.

Les touches (`onKey`, `umd_KeyGo`) : `key` est le code de `gfx_getchar`, celui de `'x'`, `'left'`, `'f1'` en mSL (Cmd et une lettre : 1 à 26 ; Alt :
256 de plus) ; `mods` : 1 Cmd, 2 Shift, 4 Alt, 8 Ctrl. L'endroit :

| `où` | `a` | `b` |
|---|---|---|
| `` `cell `` | la case du pad (depuis 0) ; matrice, diffusion : 1000 x ligne + colonne (depuis 1) | le nom de l'élément |
| `` `slider ``, `` `dial `` | sa valeur | son nom |
| `` `window `` | x de la souris dans le module (0 à 1, depuis la gauche) | y (0 à 1, depuis le haut) |

La fonction tourne dans un processus : sa réponse arrive après l'image où la touche est tapée. La touche est donc prise tout de suite ; si la fonction
rend 0, elle est tapée de nouveau à l'image suivante (`umd_KeyIn`, environ 30 ms plus tard), sans la fonction, pour les niveaux d'après : le module, le
panneau, l'onglet, le plugin. Elle est perdue si la réponse vient après 1 s (`UMD_KYDT`), si la souris a quitté le module, ou en cas d'erreur ; 16 touches
en attente au plus.

Les exemples : Averse, Galets et Ressac, et Morphing dans Espaces. Trois points à y voir. Un choix dans un menu ouvert par un clic droit ne met pas
l'étoile : le script appelle `` umod(`changed, M) ``. Dans Morphing, un clic sur une case lance une action : pendant un Load, la fonction du pad ne
fait rien (`` umod(`preset, M, `busy) ``), c'est `onLoad` qui lance la cible, une seule fois, quand tout est rendu. `onSave` y rend un bloc de `malloc`,
de la taille voulue (le tirage de « Hasard »). `onRandom` : Averse, Galets et Ressac déplacent les curseurs d'au plus x % de leur course ; Morphing envoie x % des
entrées de la cible sur une autre sortie, à puissance égale.

### Dans ScriptMaster (2026-12-28)

ScriptMaster a les modules utilisateurs, avec leurs présets, l'aide et les touches. Ses onglets sont ceux de `mSL_Panes`, comme dans Espaces ;
il n'a pas d'objets à relier (`bind`), comme Interstys : il inclut `mSL_UserModules_Host` (partie 2 seulement), et ses modules agissent par les
fonctions de leur script. `Set_Table` retire d'abord les blocs `UserModule` (`umd_Extract`), puis donne le reste à Layout, à GUI ou à
`Set_Table_App`. L'évaluateur est inclus après les modules utilisateurs, dont il appelle `mSL_144`. Le record `umd1`, puis `umv1`, sont les derniers de `@serialize`.
Les présets s'appellent `CMGS-SCM-...`.

Tutoriel : `Tuto-04-Pulsation.mSL`. Test : Ex-4002.

### Dans le Game Master (2026-12-28)

Le Game Master a les modules utilisateurs, avec leurs présets (`CMGS-GMS-...`), l'aide et les touches. Il n'a pas les panneaux de `mSL_Panes` :
comme Interstys, il inclut les deux parties de `mSL_UserModules_Host`. Il n'a pas d'objets à relier (`bind`) : les modules agissent par les
fonctions de leur script, avec `play(...)` par exemple.

1. **Les tables des modules** : `dcbNamesCnt` vaut 320, `blockDispInverts` a 512 mots. Le sous-menu « User » est en tête des modules du menu
   Studio ; un article du menu et un numéro de module ne sont donc plus le même nombre (`blockDispIdts`, `blockDispInverts`). Les anciens
   modules, faits par `gui(...)`, gardent leurs numéros.
2. **Les settings** : `Set_Table` retire d'abord les blocs `UserModule` (`umd_Extract`). L'évaluateur est inclus après les modules
   utilisateurs.
3. **Le jeton.** `@block` et `@gfx` partagent les structures de mSL : `umd_Frame` et `umd_PrFrame` sont appelés avec le jeton, juste après
   `rmt_Poll`. L'affichage des modules et `@serialize` l'ont déjà. Un menu ouvert garde le jeton, comme les autres menus du Game Master.
4. **Le dépôt** d'un fichier son : `umd_DropFile`, puis `doneDroppedFile` quand le module l'a pris.
5. **L'enregistrement** : `umd1`, puis `umv1`, les derniers records.
6. **La mémoire** : il restait 13 000 mots de mémoire statique, les modules utilisateurs en demandent 250 000 : `options:maxmem` passe de 40 à
   44 MW. Un tableau refusé a l'adresse 0, et ce qu'on y écrit abîme la mémoire basse : le journal le dit maintenant à la fin de `@init`
   (erreur 0104). Une instance déjà ouverte garde son ancienne taille : fermer, puis rouvrir le projet.

Tutoriel : `Tuto-05-Semis.mSL`, qui sème des clips au hasard. Test : Ex-2001.

### Les valeurs des éléments, enregistrées avec le projet (2026-12-28)

Les valeurs propres des éléments sans `bind` (pads, curseurs, potentiomètres, valeurs, matrices du module) sont enregistrées avec le projet, dans
Interstys, Espaces, ScriptMaster et le Game Master : le record `umv1` (`umd_ValSave`, `umd_ValLoad`), 20 000 mots au plus ; un projet plus ancien n'en a pas. Les textes, et les
noms donnés aux cases par le script, n'y sont pas : le script les redonne.

À l'ouverture, `umd_ValApply` rend ces valeurs aux modules avant que leurs scripts soient lancés. Le script définit alors son module de nouveau :
`umd_ValKeep` garde les valeurs, par le nom et le genre de l'élément, ramenées dans la nouvelle plage. C'est vrai aussi quand le fichier est déposé
de nouveau. Une exception : un élément dont le script a changé le `default` prend ce nouveau défaut. Pour tout remettre aux défauts : menu
Action, Reset defaults.

Un script lit donc l'état où il en était par `` umod(`get, ...) `` ; ce qu'il écrit au démarrage par `` umod(`set, ...) `` l'emporte.
