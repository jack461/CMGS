---
title: "Espaces — chapitre L'API mSL d'Espaces"
lang: fr-FR
---

# L'API mSL d'Espaces

Un script mSL peut construire et conduire presque tout ce que contient Espaces : il déclare les configurations, les
banques, les présets, les haut-parleurs et les sources ; il règle les projecteurs spatiaux, les réverbérations, les
points d'écoute et le gestionnaire de graves ; il dispose les onglets ; il crée des courbes et des trajectoires ; il
conduit la matrice d'un projecteur vers une cible qu'il calcule ; il construit des modules à sa mesure et réagit à leurs
gestes. Ce chapitre rassemble ces opérations, propres à Espaces. Le langage lui-même (variables, fonctions, blocs,
chaînes, processus, messages) est décrit dans le manuel général de CMGS (« Le langage en détail », « Exécution des
scripts »), qui donne aussi la liste de tous les codes d'erreur.

## Vue d'ensemble

| Opération                                   | Rôle                                                                                                                    | Voir                                                       |
|------------------------------------------|--------------------------------------------------------------------|----------------------------------------|
| ``settings(…)``                             | tout ce qui se décrit : configurations, banques, présets, haut-parleurs, sources, trajectoires, blocs Space, Reverb, Listener, Bass, Edit, Curve, MetaSurface, SoundBrush, Meta, UserModule, rubriques Layout et GUI ; ``D3_config`` et ``table`` en sont d'anciens noms | « settings : décrire et régler »                           |
| ``call(`target, …)``                        | conduire la matrice d'un projecteur vers une cible calculée par le script                                               | « Le mode Target d'un projecteur »                         |
| ``trajectory(…)``                           | une trajectoire de la bibliothèque, faite de points calculés                                                            | « L'opération trajectory »                                 |
| ``curve(…)``                                | une courbe de la bibliothèque, faite de valeurs ou de points calculés                                                   | manuel général, « Les courbes : l'opération curve »        |
| ``umod(…)``                                 | lire et conduire un module utilisateur, réagir à ses gestes                                                             | « Les modules utilisateurs »                               |
| ``call(`cpu …)``, ``call(`palette …)``, ``call(`hpcolor …)`` | la charge du calcul audio, la palette des haut-parleurs, la couleur de chacun                          | « Les autres opérations »                                  |
| ``call(`errLock …)``                        | après une erreur, arrêter son seul processus ou tous                                                                     | manuel général, « Les erreurs d'un processus »             |
| ``part("Nom")``                             | une partie d'un fichier exporté par le module Settings                                                                  | manuel général, « Settings »                               |
| ``print(…)``, ``GM_Log(…)``                 | une ligne dans le System Log                                                                                            | manuel général                                             |
| ``get(`pval, n)``                           | lire un paramètre d'un autre plugin (Espaces n'a pas de paramètre à lui)                                                | manuel général, « Les fonctions prédéfinies »              |
| ``thread``, ``wait``, ``yield``, ``event``  | les processus d'Espaces et les messages qu'ils s'échangent                                                              | manuel général, « Exécution des scripts »                  |

``action(…)`` n'a pas d'effet dans Espaces : ses opérations internes passent par les paquets d'actions de la
configuration, dont l'opération 12 appelle une fonction d'un script (voir « Les paquets d'actions et les scripts »).

## Où s'exécute un script

Un script est un fichier .mSL déposé n'importe où dans la fenêtre d'Espaces, une ligne tapée dans le module mSL Console,
ou un fichier lancé par Espaces lui-même :

- Diffusion-1.mSL, lu au lancement d'un projet qui n'a pas de configuration sauvée (voir « Où placer les fichiers ») ;
- le profil d'Espaces, exécuté à chaque ouverture (module Settings, voir le manuel général) ;
- le script d'un module utilisateur (clé ``script``), relancé à la réouverture du projet (voir « Les modules
  utilisateurs ») ;
- un script déposé sur le module Settings, gardé dans l'une de ses cases et relancé d'un clic.

Les scripts tournent dans la partie graphique d'Espaces, par petites tranches, et non dans la partie audio : un script,
même long, ne casse pas le son. Ils continuent quand la fenêtre est fermée. Dans la console, une ligne qui commence par
``<`` est le contenu d'un ``settings(data( … ))`` : ``< hppos 3 Off`` équivaut à ``settings(data( hppos 3 Off ));``.

## settings : décrire et régler

``settings`` lit une suite de mots : des mots-clés, des nombres, des noms entre guillemets et la ponctuation de la
configuration (« : », « ; », « > », « < », « , »). Tout ce que les chapitres précédents décrivent sous la forme
``settings(data( … ))`` passe par elle. Elle rend 0 quand tous les mots ont été lus, sinon le code de la première erreur.

### Deux écritures

La première écriture donne les mots dans un bloc ``data``. C'est celle des fichiers de configuration et des exports :
elle ne contient que des constantes.

```
settings(data(
conf 21 "face" : 1 > 1 ; 2 > 2 ;
prop 21 (Active Manual sgi 1 1 1)
pload 1 21 ;
));
```

La seconde donne les mots comme arguments de ``settings`` : les valeurs peuvent alors être calculées par le script. Un
mot-clé s'écrit comme un symbole (``` `pload ```, ``` `Space ```), un nom comme une chaîne, et la ponctuation par une
apostrophe inversée suivie du signe : ``` `: ```, ``` `; ```, ``` `> ```, ``` `< ```, ``` `, ```.

```
var p = 1 + irand(4);
settings(`pload, p, 12);          // le préset 12
var x = 0.25;
settings(`source, 253, `:, 1, `<, x, x * 2, 0, `;);
settings(`hppos, 4, `Off);
settings(`hppos, `use, "Studio");
settings(`MetaSurface, 32, `mix, 0.5);
```

Les deux écritures donnent la même suite de mots, lue de la même façon. La seconde a deux limites : 1024 mots au plus
par appel (au-delà, l'erreur 1633), et pas de parenthèses (``` `( ``` commence un bloc ``data``) : un préset ``prop n
( … )`` s'écrit dans un bloc ``data``, et un script le charge ensuite par ``settings(`pload, p, n)``. Un nombre de
mots variable (une source dont le nombre de points est calculé) demande autant d'appels : par exemple un appel par
haut-parleur pour ``hppos``, dont les déclarations s'ajoutent.

### Le résultat et les erreurs

La première erreur arrête la lecture : le journal donne son code, le mot fautif et son rang (« ERR: 0298 Espaces
settings (word 12) : … »), et ``settings`` rend ce code. Ce qui a été lu avant elle n'est pas traité de la même façon
selon sa nature :

- les blocs (Space, Reverb, Listener, Bass, Edit, Curve, MetaSurface, SoundBrush, Meta, UserModule) ne sont appliqués
  que si tout l'appel a été lu sans erreur ;
- les déclarations de la configuration (``conf``, ``bank``, ``group``, ``prop``, ``pload``, ``hppos``, ``source``,
  ``trajectory``, ``vol`` …) sont faites au fil de la lecture, et restent faites ; seule la règle ``redefine Cancel``
  rétablit la configuration d'avant l'appel (voir « Les mots-clés »).

Les rubriques Layout et GUI s'arrêtent aussi à la première erreur, et gardent ce qu'elles ont réglé avant elle.

Les blocs sont appliqués par l'affichage, dans la fraction de seconde qui suit l'appel. Un script qui se sert aussitôt
de ce qu'il vient de décrire (un module utilisateur, une MetaSurface) attend un peu :

```
settings(data( UserModule "Essai" text t "Bonjour" End ));
wait(0.5);              // Espaces installe le module
umod(`show, "Essai");
```

Chaque bloc lu est annoncé dans le journal (« Space : projector 3 : 2 settings read »). Un script qui appellerait
``settings`` des dizaines de fois par seconde pour faire bouger une source remplirait donc le journal : un mouvement
continu se confie plutôt aux trajectoires et à l'animation d'un projecteur spatial, à une MetaSurface, ou au mode Target
(voir plus bas).

### Les mots-clés et les blocs

| Mot-clé ou bloc                                                          | Rôle                                                                     | Voir                                              |
|-----------------------------------------|---------------------------------------------------|-------------------------------|
| ``conf``, ``diff``, ``bank``, ``group``, ``clear``, ``remove``, ``redefine``, ``defaultconf``, ``pad``, ``bgcolor`` | les configurations, les banques, les règles de redéfinition | « Les fichiers de configuration », « Les mots-clés » |
| ``vol``, ``vadj``, ``morpht``, ``opmod``, ``rdelay``                    | les réglages initiaux des projecteurs                                    | « Les mots-clés »                                 |
| ``prop n "nom" ( … )``, ``pload p n``                                   | un préset de projecteur ; le charger dans le projecteur p                | « Les présets de projecteurs »                    |
| ``psave p n "nom"``                                                     | les réglages du projecteur p gardés comme préset n (ou sous ce nom seul)  | ci-dessous                                        |
| ``csave p n "nom"``                                                     | la matrice du projecteur p, telle qu'on l'entend, gardée comme configuration (la touche #) | ci-dessous                        |
| ``pfreeze p On``, ``pfreeze p Off``                                     | le projecteur p gelé ou rendu (la touche @)                              | ci-dessous                                        |
| ``actions n : … ;``                                                     | un paquet d'actions                                                      | « Les paquets d'actions »                         |
| ``hppos …``                                                             | les haut-parleurs, les dispositions nommées                              | « Les mots-clés »                                 |
| ``source n …``                                                          | une source de projecteur spatial                                         | « Les sources »                                   |
| ``trajectory n …``                                                      | une trajectoire de la bibliothèque                                       | « Le module Trajectories », « L'opération trajectory » |
| ``Space n … End``                                                       | les réglages spatiaux du projecteur n                                    | « Les projecteurs spatiaux »                      |
| ``Edit A … End``                                                        | une configuration des modules Edit                                       | « Le format settings »                            |
| ``Curve …``                                                             | une courbe                                                               | « Les modules Curves A à D »                      |
| ``MetaSurface n …``, ``SoundBrush n …``                                 | les MetaSurfaces et les Sound Brushes                                    | « Les MetaSurfaces », « La Sound Brush »          |
| ``Meta …``                                                              | un méta-algorithme                                                       | « Les modulations et les méta-algorithmes »       |
| ``Reverb X … End``, ``Listener X … End``, ``Bass … End``                | les réverbérations, les points d'écoute, le gestionnaire de graves       | leurs chapitres, sections « Les settings et l'export » |
| ``UserModule "nom" … End``                                              | un module utilisateur                                                    | « Les modules utilisateurs »                      |
| ``Layout …``                                                            | les onglets, leurs panneaux et leurs modules                             | ci-dessous                                        |
| ``GUI …``                                                               | l'aspect des modules                                                     | manuel général, « GUI »                           |

``psave``, ``csave`` et ``pfreeze`` sont les équivalents, pour un script, des cellules et des touches des vues
Projector :

- ``psave p n "nom"`` garde les réglages du projecteur p dans le préset n (0 à 511) et lui donne ce nom ; avec un nom
  seul, le préset de ce nom, sinon le premier préset libre. ``pload p "nom"`` le recharge par son nom ;
- ``csave p n "nom"`` garde la matrice que le projecteur p fait entendre à cet instant (au milieu d'un morphing, ou
  conduite par une Sound Brush) comme configuration n, avec ce nom ; avec un nom seul, la configuration de ce nom,
  sinon un numéro libre ;
- ``pfreeze p On`` gèle le projecteur p, ``pfreeze p Off`` le rend (``On`` peut s'omettre).

La rubrique Layout dispose les onglets ; elle doit être seule dans son appel :

```
settings(data(
Layout
  Tab 1  name "Diffusion"  panes 2
         pane1 "Projector A" "Space A"
         pane2 "System Log"
  Tab 2  name "Scripts"  panes 1  pane1 "mSL Console"
  Current 1
));
```

| Clé                                                  | Effet                                                                                       |
|-----------------------------------|------------------------------------------------------------------|
| ``Clear``                                            | tous les onglets vidés (aucun module, un panneau, pas de nom)                               |
| ``Tabs n``                                           | le nombre d'onglets (1 à 16 ; moins d'onglets : seuls les onglets vides sont retirés)       |
| ``Tab n`` …                                          | un onglet : ``name "x"``, ``panes p`` (1 à 4), ``widths a b c d``, ``live On`` ou ``live Off`` (l'écran Live), ``pane1`` … ``pane4`` suivis des noms des modules, de haut en bas (une clé ``pane`` remplace tous les panneaux de l'onglet) |
| ``Height "Module" h``                                | la hauteur d'un module (0 : automatique)                                                    |
| ``Current n``                                        | l'onglet montré                                                                             |
| ``Dump``                                             | la disposition actuelle, écrite dans le journal sous cette forme                            |

Les modules sont désignés par leurs noms, tels que les montre le menu des panneaux (« Projector A », « Space B »,
« Reverb A », un module utilisateur par son nom). Un nom inconnu est signalé dans le journal et ignoré.

### Lire l'état d'Espaces

``settings`` écrit, mais ne lit pas. Un script lit l'état d'Espaces par d'autres voies :

- un élément d'un module utilisateur lié à un réglage d'un projecteur (``bind Projector n status``, ``mode``,
  ``volume``, ``morph``, ``blur``, ``delay``, ``config``) : ``umod(`get, module, élément)`` en rend la valeur ; une
  matrice liée au projecteur (``umod(`bind …, `Projector, n)``) en rend les poids actuels, une matrice liée à une
  configuration (``umod(`bind …, `config, c)``) ses gains (voir « Les modules utilisateurs ») ;
- ``call(`target, n)`` dit si un script conduit le projecteur n ;
- ``call(`cpu …)``, ``call(`palette …)`` et ``call(`hpcolor …)`` rendent la charge et les couleurs.

``Layout Dump`` et les commandes « Settings -> log » des modules écrivent l'état dans le journal, pour le lecteur, non
pour le script.

## Le mode Target d'un projecteur

Un script peut donner à un projecteur une matrice cible qu'il calcule : Espaces y conduit le projecteur échantillon par
échantillon, comme un morphing entre deux configurations, en un temps donné.

| Appel                                               | Effet                                                                                                          |
|----------------------------------|--------------------------------------------------------------------------------|
| ``call(`target, n, m, lignes, colonnes [, t])``    | le projecteur n va vers les gains du bloc m en t secondes (par défaut son Morph ; 0 : aussitôt) ; rend 0        |
| ``call(`target, n, 0)``                             | le projecteur est rendu : il retrouve sa configuration, avec son Morph                                          |
| ``call(`target, n)``                                | 1 si le projecteur est conduit (par un script ou par la Scène), sinon 0                                         |

Le bloc m (créé par ``malloc``, ``array`` ou ``data``) contient au moins lignes × colonnes valeurs :
``m[(i - 1) * colonnes + j - 1]`` est le gain de l'entrée i vers la sortie j (de 1 à 128 lignes et colonnes ; les
gains sont ramenés entre 0 et 1 ; les lignes au-delà des entrées utilisées, les colonnes au-delà des sorties, sont
ignorées). Espaces copie les valeurs : le bloc peut être modifié ou rendu aussitôt après.

Tant qu'un script le conduit, le projecteur est actif (un projecteur à l'arrêt est mis en route), en mode Manual (un
mode Random ou Hyper Slider est suspendu, puis rendu), et il ignore les chargements de configuration. Le journal le
dit : « Projector 2 : driven by a script (call(`target ...)) », puis « Projector 2 : released by the script, its configuration again ».
Un projecteur conduit par une vue de MetaSurface ou de Sound Brush refuse la cible (erreur 0903, comme pour des
arguments faux).

```
// le projecteur 2 : l'entrée 1 passe de la sortie 1
// à la sortie 2 en 3 s, puis il est rendu
var m = array(0, 1,      // entrée 1 : sortie 2
              0, 1);     // entrée 2 : sortie 2
call(`target, 2, m, 2, 2, 3);
wait(10);
call(`target, 2, 0);
```

Un élément ``matrix`` d'un module utilisateur, lié au projecteur, en montre les poids qui glissent vers la cible. L'outil
CMGS-data/Scripts/Tools/Espaces/CMGS-Tool-ESP-Morphing.mSL en est un exemple complet (des cibles calculées, une
configuration choisie dans un menu, la taille qui suit la piste).

## L'opération trajectory

``trajectory`` crée une trajectoire de la bibliothèque (le module Trajectories), ou en remplace une, à partir de points
calculés :

```
trajectory(`xyz, t, a [, `closed|`open])
trajectory(`xy, t, a [, `closed|`open])
```

| Argument                         | Rôle                                                                                                       |
|-------------------------|------------------------------------------------------------------------|
| ``` `xyz ``` ou ``` `xy ```      | trois nombres par point (x y z), ou deux (x y ; z vaut 0)                                                  |
| t                                | la trajectoire : un numéro, de 1 à 128, ou un nom entre guillemets ; un nom désigne la trajectoire qui le porte, sinon la première trajectoire vide, qui prend ce nom (31 caractères au plus, sans guillemet) |
| a                                | un bloc (``malloc``, ``array``, ``data``) : de 1 à 4096 points, les coordonnées de −10 à 10                 |
| ``` `closed ```, ``` `open ```   | fermée (le dernier point rejoint le premier) ou ouverte (par défaut)                                       |

``trajectory`` rend le numéro de la trajectoire. Elle est aussitôt dans la bibliothèque, comme une trajectoire du
fichier de configuration : le module Trajectories la montre, les menus A à H des vues Space et des MetaSurfaces la
proposent, et un bloc Space la donne à un projecteur (``A T5``). Le journal l'annonce : « Trajectories : T5 "Spirale" :
200 points, open ».

```
// une spirale montante de 200 points
var n = 200, a = malloc(3 * n), i = 0, u;
loop(n,
  u = i / (n - 1);
  a[3 * i] = u * cos(6 * $pi * u);
  a[3 * i + 1] = u * sin(6 * $pi * u);
  a[3 * i + 2] = u;
  i += 1;
);
var t = trajectory(`xyz, "Spirale", a);
mfree(a);
print(sprintf(0, "Spirale : T%d", t));
```

Les erreurs arrêtent le processus et ne changent aucune trajectoire : 2452 les arguments (leur nombre, le mode, le
numéro ou le nom), 2453 le bloc (pas un bloc, un nombre de valeurs qui n'est pas un multiple de 3 ou de 2, une
coordonnée hors de −10 à 10), 2454 un nom nouveau alors que les 128 trajectoires sont occupées.

## Les modules utilisateurs

Un module utilisateur est un module construit par un script : des textes, des pads, des curseurs, des potentiomètres,
des valeurs, des lignes de diffusion et des matrices, de haut en bas. On le choisit ensuite dans le sous-menu User du
menu des panneaux, comme un module d'Espaces ; il est sauvé avec le projet. Ses éléments peuvent être liés aux réglages
d'un projecteur (ils les montrent et les changent sans script), ou conduits par les fonctions d'un script, appelées à
chaque geste. Le module Scène (CMGS-data/Scripts/Tools/Espaces/, CMGS-Tool-ESP-Scene.mSL et CMGS-Tool-ESP-Scene-2.0.mSL) et les tutoriels de CMGS-data/Scripts/Tutorials en sont des
exemples.

### La description

```
settings(data(
UserModule "Essai"  show  script "Essai.mSL"
  text   info  "Choisissez une diffusion"
  pad    etat  cells "Actif|Muet|Solo|Arrêt"
               bind Projector 1 status
  slider vol   label "Volume"  bind Projector 1 volume
  pad    choix cells "Face|Tour|Tutti"
  matrix poids "Poids" bind Projector 1
End
));
```

Les clés de l'en-tête, après le nom du module :

| Clé                                  | Rôle                                                                                                      |
|-----------------------|-------------------------------------------------------------------|
| ``short "texte"``                    | un nom court (8 caractères), pour les menus                                                               |
| ``script "fichier.mSL"``             | le script du module : lancé avec lui, relancé à la réouverture du projet                                  |
| ``columns n``                        | le nombre de colonnes des pads (1 à 16)                                                                   |
| ``power On``, ``power Off``, ``own`` | un bouton On/Off avant le titre : Off arrête les projecteurs du module, On leur rend leur état ; avec ``own``, le bouton ne touche à aucun projecteur, et le script fait le travail (l'événement ``power``) |
| ``menu Configurations``              | le clic droit sur le module ouvre un menu : charger une configuration dans la matrice de la première diffusion liée à un projecteur, la sauver comme configuration nouvelle, remplacer une configuration |
| ``show``                             | le module s'ouvre dans l'onglet courant quand la description est lue                                     |
| ``remove``                           | le module est supprimé ; ses projecteurs retrouvent l'état qu'ils avaient avant lui                      |

Les éléments, chacun ``genre nom ["texte"] clés`` ; un nom a 8 caractères au plus, et il est unique dans le module :

| Élément                         | Clés                                                                                                            |
|------------------------|------------------------------------------------------------------------|
| ``text nom "texte"``            | une ligne de texte                                                                                              |
| ``pad nom``                     | ``cells "…"`` (les noms des cellules, séparés par des barres verticales ; 64 cellules au plus), ``roles "…"``, ``lines n`` |
| ``slider nom``, ``dial nom``    | un curseur, un potentiomètre : ``label "…"``, ``fmt "…"``, ``min``, ``max``, ``default``                       |
| ``value nom "libellé"``         | une valeur affichée : ``label``, ``fmt``, ``min``, ``max``, ``default``                                         |
| ``separator``                   | un trait                                                                                                        |
| ``diffusion nom``               | une ligne où l'on tape une diffusion (« 1 > 1 ; 2 > 2 »), et sa matrice : ``init "texte"``, ``conf n`` ou ``conf "nom"`` |
| ``matrix nom "titre"``          | une matrice de valeurs : ``rows n``, ``cols n`` (1 à 128), ``min``, ``max`` (l'échelle des couleurs), ``fmt``, ``scale dB`` ; des matrices qui se suivent sont côte à côte |
| ``plan nom``                    | le plan de la Scène (un seul par Espaces) ; ``levels`` : celui de la Scène 2.0 (la hauteur, ses touches)          |

``bind Projector n réglage`` lie l'élément au projecteur n : ``status`` (un pad ou une valeur ; les cellules dans
l'ordre Active, Mute, Solo, Off), ``mode`` (Manual, Random 1 à 16, Hyper Slider), ``volume``, ``morph``, ``blur``,
``delay`` (un curseur, un potentiomètre ou une valeur), ``config`` (une valeur, une diffusion). Une diffusion liée au
projecteur sans réglage lui donne la ligne tapée ; une matrice liée au projecteur en montre les poids actuels. ``bind
Sound n réglage`` lie l'élément à un son de la Scène (n de 1 à 16 ; 0 : le son choisi sur le plan) : ``level``,
``width``, ``reverb``, ``height`` (0 à 100 %), ``dome`` (0 ou 1, pour toute la scène), ``decay``, ``pass``, ``inleft``, ``inright``, et les pads ``list``, ``options``, ``tools``,
``snaps`` (voir les scripts CMGS-Tool-ESP-Scene.mSL et CMGS-Tool-ESP-Scene-2.0.mSL).

Un geste sur un élément lié agit sans script. Tout geste sur un module (un curseur aussi) met le projecteur de sa
diffusion en route, en mode Manual ; la définition du module, elle, ne change rien.

### L'opération umod

| Appel                                                   | Effet                                                                                     |
|-----------------------------------|-----------------------------------------------------------------|
| ``umod(`set, M, e, v)``                                 | la valeur de l'élément e : un nombre (la cellule allumée d'un pad, −1 : aucune), un texte, une ligne de diffusion |
| ``umod(`set, M, e, "noms")``                            | un pad : ses cellules renommées (les noms séparés par des barres verticales ; ``""`` : ceux de sa description) |
| ``umod(`get, M, e)``                                    | sa valeur ; un texte est rendu dans une chaîne temporaire                                 |
| ``umod(`apply, M, e)``                                  | une diffusion : la ligne donnée par ``` `set ``` appliquée                                |
| ``umod(`on, M, e [, cellule [, geste]], f)``            | la fonction f, appelée à chaque geste sur l'élément (sur cette cellule, −1 : toutes ; ce geste, 0 : tous) ; f = 0 la retire |
| ``umod(`on, M, `power, f)``, ``umod(`on, M, `channels, f)`` | f appelée par le bouton On/Off, ou quand le nombre de canaux de la piste change           |
| ``umod(`handler, M, f)``                                | la fonction des gestes qui n'en ont pas d'autre                                           |
| ``umod(`power, M [, on])``                              | l'état du bouton (1 On, 0 Off) ; on donné : il change, comme par un clic                  |
| ``umod(`show, M)``                                      | le module ouvert dans l'onglet courant (1 ; 0 : pas de place)                             |
| ``umod(`run, M)``                                       | son script relancé                                                                        |
| ``umod(`menu, M, "articles" [, `config [, c]])``        | un menu à la souris (les articles séparés par des barres verticales, comme dans les menus de REAPER : « # » grisé, « ! » coché, « > » et « < » un sous-menu, un article vide un trait) ; rend l'article choisi (1 …, 0 : aucun) ; avec ``` `config ```, les configurations d'Espaces suivent les articles : une configuration choisie rend son numéro, l'article i rend −i |
| ``umod(`get, M, mat [, i, j])``                         | une matrice : une copie de ses valeurs (un bloc nouveau), ou la case i, j (à partir de 1) |
| ``umod(`set, M, mat, i, j, v)``, ``umod(`set, M, mat, b)`` | une case écrite, ou le bloc b copié dans la matrice                                     |
| ``umod(`size, M, mat [, lignes, colonnes])``            | sa taille (``array(lignes, colonnes)``), ou une taille nouvelle                           |
| ``umod(`bind, M, mat, b, lignes, colonnes)``            | la matrice montre le bloc b du script : le script écrit b, l'affichage suit               |
| ``umod(`bind, M, mat, `Projector, n [, `config])``      | les poids actuels du projecteur n ; avec ``` `config ```, les gains de la configuration qu'il utilise |
| ``umod(`bind, M, mat, `config, c)``                     | les gains de la configuration c, tels que les projecteurs les entendent                   |
| ``umod(`bind, M, mat, 0)``                              | sa source propre de nouveau                                                               |

M est le module : son nom (une chaîne), son identifiant (1 à 255) ou son numéro (257 à 511) ; e est le nom d'un élément
(un symbole : ``` `vol ```). Les matrices liées à un projecteur ou à une configuration se lisent, mais ne s'écrivent pas.

Une fonction donnée par ``` `on ``` ou ``` `handler ``` reçoit un paramètre, l'événement ev, une table associative :
``ev[`mod]`` (l'identifiant du module), ``ev[`elem]``, ``ev[`cell]`` (à partir de 0), ``ev[`gest]``, ``ev[`val]``,
``ev[`err]``. Les gestes : ``` `left ```, ``` `right ```, ``` `Alt_left ```, ``` `Shift_left ```, ``` `Cmd_left ``` … ,
jusqu'à ``` `Cmd_Shift_Alt_right ```, et ``` `key ``` (une ligne tapée). La fonction s'exécute dans un processus à elle,
lancé à chaque geste.

```
// la suite de la description ci-dessus (Essai.mSL)
var M = "Essai";
var pre = array(21, 22, 23);   // trois présets
function choix(ev) (
  settings(`pload, 1, pre[ev[`cell]]);
  umod(`set, M, `info, "chargé");
);
wait(0.5);
umod(`on, M, `choix, -1, `left, choix);
```

Une règle : un module dont les gestes sont confiés à des fonctions nomme son script (clé ``script``). La description
est sauvée avec le projet, mais pas les fonctions : à la réouverture, Espaces relance le script, qui les redonne. Un
module sans clé ``script``, qui reçoit une fonction d'un fichier, prend ce fichier pour script (une ligne du journal le
dit) ; un module dont le script est introuvable ou ne compile pas le montre sous son titre, en rouge (un clic le
relance).

Les erreurs (0882 à 0904) sont expliquées dans la « Liste des erreurs » du manuel général : 0882 à 0889 la description, 0891 à 0897,
0900 et 0902 l'opération ``umod``, 0898 une fonction qui n'a pas pu être lancée, 0899 un script introuvable.

## Les autres opérations

| Appel                                         | Effet                                                                                                     |
|------------------------------|-------------------------------------------------------------------|
| ``call(`cpu)``                                | la charge du calcul audio d'Espaces, en part d'un cœur (sa moyenne sur environ 0,3 s)                    |
| ``call(`cpu, k)``                             | une part de cette charge : 0 les entrées, 1 les projecteurs, 2 les réverbérations, 3 les sorties, 4 la section @block ; −1 le pic de la dernière seconde ; 5 le pas des interpolations (1, ou 4 à 128 échantillons quand le calcul est chargé) |
| ``call(`palette)``                            | le nombre de couleurs de la palette des haut-parleurs (16)                                                |
| ``call(`palette, k [, 0xRRGGBB])``            | la couleur k (1 à 16) ; avec une couleur, elle change, et l'appel rend la précédente                     |
| ``call(`palette, 0)``                         | la palette de CMGS de nouveau                                                                             |
| ``call(`hpcolor, n [, k])``                   | le numéro de couleur du haut-parleur n (1 à 128 ; 0 : aucune) ; avec k, il change, et l'appel rend le précédent |
| ``call(`errLock [, v])``                      | commun aux plugins : voir le manuel général                                                               |

Un argument faux rend une valeur indéfinie (``$undef``), sans arrêter le processus.

## Les paquets d'actions et les scripts

L'opération 12 d'un paquet d'actions (voir « Les paquets d'actions ») appelle une fonction mSL, avec les opérandes qui
la suivent : une touche de l'APCmini lance ainsi un script. La fonction doit être une variable externe (``ext``),
définie auparavant par un script :

```
// un script préparatoire (le profil, par exemple)
function bonjour(n) (
  print(sprintf(0, "action %d", n));
);
ext salut = bonjour;
```

```
settings(data( actions 5 : 12 salut 7 ; ));
```

La touche du paquet 5 appelle alors ``salut(7)``. Une variable externe subsiste pendant toute la session de REAPER (voir
le manuel général, « Déclarations ») : le script préparatoire se place dans le profil d'Espaces.

## Les limites actuelles

Certaines choses ne sont pas encore possibles depuis un script : lire la position, le niveau ou le mode d'une source
spatiale autrement que par un module utilisateur ; lire ou écrire les curseurs génériques Ctl 1 à 64 ; placer un son de
la Scène sur son plan ; connaître la position de lecture de REAPER ; recevoir un message quand un morphing s'achève ou
qu'un projecteur change d'état. Ces manques, et ce qu'il faudrait ajouter, sont étudiés dans la documentation interne de
CMGS (CMGS-Internals).
