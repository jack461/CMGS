---
title: "Espaces — chapitre Modulations et méta-algorithmes"
lang: fr-FR
---

# Les modulations et les méta-algorithmes

## Le principe

Espaces dispose d'une réserve de 64 blocs de modulation, B1 à B64. Un bloc est un LFO, un Random ou un Math (les moteurs
des effets de mêmes noms d'Interstys) ; il est calculé à chaque bloc audio, même la fenêtre fermée, et sa sortie est une
source de modulation pour :

- les modulateurs des MetaSurfaces et des Sound Brushes (leur menu Meta-Blocks, à côté des courbes) ;
- les entrées des autres blocs : un bloc peut moduler un réglage d'un autre bloc, et l'on construit ainsi des réseaux ;
- les entrées de modulation des projecteurs (Volume, Hyper, Ambitus, Blur, Morph) et de leurs sources spatiales
  (Speed, X, Y, Yaw, Size).

Un méta-algorithme (un « méta ») réunit des blocs et leurs connexions, et déclare les réglages que l'utilisateur ajuste
(ses paramètres), ses entrées, ses sorties et ses presets. Il se construit dans les modules Meta-Block et Meta-Edit, se
commande par un module Meta-Set (un curseur par paramètre, les presets) ou par une MetaSurface dont les points sont ses
presets, et s'échange par les settings (Meta "nom" … End). Espaces garde 16 métas, M1 à M16.

Les blocs, les métas et les vues sont sauvés avec le projet. Les modules sont dans le sous-menu Meta du menu des
panneaux : Meta-Block A à H, Meta-Edit A à D, Meta-Set A à D.

## Les modules Meta-Block A à H

Chacun montre un bloc de la réserve : son type, ses réglages, ses entrées, sa sortie. Le pad a trois lignes de 8
cellules ; il se replie sur les lignes suivantes quand le module est étroit.

| Cellule  | Contenu                                                                                         | Souris                                                                      |
|------------|----------------------------------------------------------|----------------------------------------|
| 0        | Bn, le bloc montré                                                                              | gauche : le suivant (Shift : le précédent) ; droit : menu                   |
| 1        | le type : No type, LFO, Random ou Math                                                         | gauche : le suivant (Shift : le précédent) ; droit : menu ; un nouveau type prend ses valeurs par défaut |
| 2 à 6    | les choix du type (voir plus bas)                                                               | gauche : le suivant (Shift : le précédent) ; droit : menu                   |
| 7        | Actions : Graph of the output (le graphe de la sortie, sous le texte), Restart (la phase, l'horloge, les états), Duplicate into (un autre bloc), Clear the block | menu                                                                        |
| 8 à 15   | les réglages de valeur du type                                                                  | la règle Std (voir plus bas)                                                |
| 16 à 23  | les quatre entrées du bloc : pour chacune, une cellule pour le réglage modulé et sa source (« Rate ~ B3 »), une cellule pour sa profondeur | l'entrée : menu (Target, Source, Law) ; la profondeur : gauche +0,25, Shift + gauche −0,25, et la règle Std |

Les choix et les réglages de chaque type :

| Type    | Choix (cellules 2 à 6)                                                                                         | Réglages (cellules 8 à 15)                                                             |
|---------------|----------------------------------------------------------------|--------------------------------------------------|
| LFO     | Shape (Sine, Triangle, Saw up, Saw down, Square, Curve), la courbe d'un module Curves pour la forme Curve        | Rate (0,001 à 20 Hz), Phase, Amp, Offset                                                |
| Random  | Mode (Step, Smooth, Walk), Law (Uniform, Gauss, Binary, Curve), la courbe de la loi Curve, Trig (un bloc qui déclenche les tirages), Detect (wave ou env) | Rate, Jitter, Glide, Steps, Walk, Thresh, Amp, Offset                         |
| Math    | Op (Scale, Mul, Add, Sub, Min, Max, Abs, Env, Gate, Slew, Log, Exp), A (un bloc), B (un bloc, ou la valeur Value)   | Value, Attack, Release, Amp, Offset                                                    |

Ces moteurs sont ceux d'Interstys : leur fonctionnement est décrit dans son manuel (les effets LFO, Random et Math).
La sortie d'un bloc est sa valeur multipliée par Amp, plus Offset.

Les cellules de valeur suivent la règle Std : gauche, un pas (× 1,5 pour une fréquence ou un temps, 1 pour un nombre
entier, sinon un dixième de la plage) ; Shift + gauche, le pas inverse ; droit, un menu (la valeur par défaut, des
valeurs courantes) ; Cmd + glisser, le potentiomètre ; Cmd + clic droit, une fenêtre pour taper la valeur ; Cmd + Shift +
clic, la valeur par défaut.

Les entrées. Le menu d'une entrée choisit le réglage modulé (Target : un des réglages de valeur du type), la source
(Source : un autre bloc) et la loi (Law : Default, Add, Scale, Octaves, Decibels ; Default prend la loi du réglage :
les octaves pour une fréquence, l'addition pour les autres). La profondeur va de −100 à 100. Un bloc peut ainsi faire
varier la vitesse d'un autre, ou la profondeur d'un Math.

Sous le pad, la valeur de la sortie (« B3 : out 0.25 ») ; Graph of the output y ajoute son graphe, ses dernières valeurs.

## Les entrées de modulation des projecteurs

Chaque projecteur a dix entrées de modulation : cinq pour ses réglages, cinq pour sa source spatiale. Une entrée prend
la sortie d'un bloc (une courbe : un LFO de forme Curve), avec une profondeur (−100 à 100) et une loi. Le réglage sauvé
ne change pas : Espaces calcule la valeur modulée là où le réglage agit.

| Entrée  | Ce qu'elle module                                                                                                   | Profondeur (loi Add, sauf mention)                |
|---------------|--------------------------------------------------------------------|----------------------------|
| Volume  | le volume du projecteur, dans la plage des volumes (0 dB au plus) ; −inf reste silencieux                                    | en dB                                        |
| Hyper   | la position du Hyper Slider (mode Hyper Slider), bornée, ou circulaire en mode Circular                                       | en % de la course                            |
| Ambitus | le nombre de diffusions du Hyper Slider                                                                                         | en diffusions                                |
| Blur    | le flou (0 à 100 %)                                                                                                              | en %                                         |
| Morph   | le temps du morphing, pris quand un morphing commence                                                                           | en octaves (loi Octaves)                     |
| Speed   | la vitesse du mouvement de la source                                                                                            | en tours par minute                          |
| X, Y    | un déplacement du groupe de points dans la pièce                                                                                | en % de la demi-pièce                        |
| Yaw     | sa rotation autour de la verticale                                                                                              | en % d'un demi-tour                          |
| Size    | sa taille                                                                                                                        | en octaves (loi Octaves)                     |

Les entrées s'affichent à la demande, sur une ligne de 10 cellules sous le pad : le menu de la cellule 0 des vues
Projector A à H (les entrées Volume à Morph), ou de la cellule du projecteur des vues Space A à D (Speed à Size). Pour
chaque entrée, deux cellules : sa source (« Vol~B2 ») et sa profondeur. La source : gauche, le bloc suivant qui a un type
(Shift : le précédent) ; droit, le menu (la source, la loi : Default, Add, Scale, Octaves, Decibels, et Unipolar : de 0
à la profondeur). La profondeur : la règle Std des cellules de valeur. Les entrées sont sauvées avec le projet.

## Les méta-algorithmes

Un méta réunit :

- des blocs de la réserve (16 au plus), et leurs connexions (les entrées des blocs) ;
- des réglages ajustables : des lignes (16 au plus), chacune un nom, un bloc et un de ses réglages de valeur, un minimum
  et un maximum (l'excursion du réglage), une valeur par défaut. Les lignes de même nom forment un seul paramètre du méta,
  qui pilote tous leurs réglages, chacun dans sa plage : un paramètre a une position de 0 à 1 ; la valeur d'une ligne est
  minimum + position × (maximum − minimum), géométrique pour une fréquence ou un temps, arrondie pour un nombre entier ;
- ses entrées (4 au plus) : ce qu'il reçoit de l'extérieur (la sortie d'un autre bloc), branché sur un réglage d'un de
  ses blocs (ou sur A, B ou le déclenchement), avec une profondeur et une loi ;
- ses sorties (8 au plus) : des sorties de ses blocs, nommées ; elles apparaissent sous leur nom (« Houle.lent ») dans
  les menus des sources (les modulateurs des MetaSurfaces et des Sound Brushes, les entrées des blocs et des projecteurs) ;
- ses presets (32 au plus) : un nom et les positions de ses paramètres.

### Les modules Meta-Edit A à D

Chacun édite un méta. Le pad a une ligne d'en-tête, une ligne par réglage ajustable, une ligne d'entrées et une ligne de
sorties.

| Ligne, cellule                | Contenu                                                                                              | Souris                                                    |
|--------------------------|----------------------------------------------------|------------------------------------------|
| en-tête, 0                    | Mn, le méta édité                                                                                    | gauche : le suivant (Shift : le précédent) ; droit : menu |
| en-tête, 1                    | son nom                                                                                              | une fenêtre pour le taper                                 |
| en-tête, 2                    | le preset courant                                                                                    | gauche : le suivant (Shift : le précédent) ; droit : le menu des presets |
| en-tête, 3, 4, 5              | + Param, + Output, + Input : ajouter une ligne de réglage, une sortie, une entrée                    | clic                                                      |
| en-tête, 6                    | Actions : Graph of the meta, Duplicate into (un autre méta), Export (.mSL), Clear the meta           | menu                                                      |
| en-tête, 7                    | le nombre de paramètres                                                                                  | —                                                         |
| réglage, 0                    | le nom du paramètre                                                                                  | gauche : le renommer ; droit : renommer (toutes ses lignes), The same parameter as (rejoindre un autre paramètre), Move up, Move down, Remove the line |
| réglage, 1                    | le bloc piloté                                                                                       | gauche : le bloc suivant qui a un type (Shift : le précédent) ; droit : menu |
| réglage, 2                    | son réglage                                                                                          | gauche : le suivant du type (Shift : le précédent) ; droit : menu |
| réglage, 3, 4, 5              | le minimum, le maximum, la valeur par défaut                                                        | la règle Std ; droit : menu (toute la plage, le défaut de la ligne, la valeur actuelle du bloc) |
| réglage, 6                    | la valeur actuelle                                                                                   | gauche : le défaut de la ligne ; la règle Std             |
| réglage, 7                    | Remove                                                                                               | menu                                                      |
| entrées                       | deux cellules par entrée : sa définition (son nom, le bloc, le réglage, la profondeur, la loi) et sa source | la définition : menu (Rename, The block driven, The setting driven, Depth, Law, Remove) ; la source : gauche, le bloc suivant ; droit, menu ; Cmd + Shift + clic : aucune |
| sorties                       | une cellule par sortie : son nom et son bloc                                                         | gauche : le bloc suivant qui a un type ; droit : menu (The block, Rename, Remove) |

Graph of the meta dessine, sous le pad, le graphe du méta : ses blocs de gauche à droite (selon la profondeur de leurs
connexions), les liens entre eux, les entrées venues de la gauche et les sorties encadrées en orange. Un clic sur un
bloc l'ouvre dans un module Meta-Block de l'onglet (le premier qui s'y trouve, ou Meta-Block A, ajouté au besoin).

### Les modules Meta-Set A à D

Chacun commande un méta : un pad d'une ligne (deux quand le méta a des entrées), puis un curseur par paramètre, de 0 à
1, dont le libellé donne la valeur de la première ligne du paramètre.

| Cellule | Contenu                                                                                           | Souris                                                    |
|--------------|------------------------------------------------------------|----------------------------------------------|
| 0       | Mn et son nom, le méta commandé                                                                   | gauche : le méta défini suivant (Shift : le précédent) ; droit : menu |
| 1       | le preset courant (Preset : none, s'il n'y en a pas)                                              | gauche : charger le suivant (Shift : le précédent) ; droit : le menu des presets |
| 2       | Save : les positions dans le preset courant (sans preset courant : un nouveau)                    | clic                                                      |
| 3       | Save as new : un nouveau preset                                                                   | clic                                                      |
| 4, 5    | Rename, Delete : le preset courant                                                                | clic                                                      |
| 6       | Edit : le module Meta-Edit de la même lettre montre ce méta                                       | clic                                                      |
| 7       | le nombre de paramètres ; « : MetaSurface A » quand une MetaSurface pilote le méta               | —                                                         |
| 8 à 15  | (le méta a des entrées) les sources de ses entrées                                               | gauche : le bloc suivant ; droit : menu ; Cmd + Shift + clic : aucune |

Les curseurs peuvent être présentés en boutons rotatifs, ordonnés ou masqués comme ceux des autres modules (voir le
manuel général de CMGS : « Les boutons rotatifs »).

### La MetaSurface de presets

Une MetaSurface peut piloter un méta au lieu d'un projecteur : sa cellule Projector (cellule 5) choisit sa cible, un
projecteur P1… ou, dans le sous-menu Meta, un méta défini (clic gauche : la cible suivante du même genre). Les points de
la surface sont alors des presets du méta : le clic droit sur la surface (mode Edit) ajoute un preset de son menu, et le
menu d'un point propose Another preset. Les étiquettes donnent le numéro et le nom du preset (undefined s'il n'existe
pas), et la cellule 2 leur nombre.

En Play, la vue prend le méta à son premier départ, comme elle prend un projecteur (une autre vue qui le pilote déjà est
refusée, avec une alerte). Chaque paramètre du méta reçoit alors la moyenne de ses positions dans les presets des points,
pondérée par leurs parts sous le pinceau (le calcul des MetaSurfaces : la triangulation, la loi du Hyper Slider) ; les
positions sont dans l'échelle du paramètre, géométrique pour une fréquence, arrondie pour un nombre entier. Pendant
l'Attack, les paramètres vont des valeurs qu'ils avaient au départ à celles du pinceau ; pendant le Release et à l'arrêt,
ils restent où ils sont. Le module Meta-Set du méta affiche « : MetaSurface A », et ses curseurs suivent ce que la surface
envoie. Les trajectoires, les modulateurs, Simulate et Record fonctionnent comme d'habitude.

Le menu Actions de la MetaSurface a deux entrées de plus : Save the values of the meta as a new preset (les valeurs
actuelles du méta deviennent un nouveau preset), et Save them as a new preset placed at the brush (le nouveau preset est
aussi placé sur la surface, à l'endroit du pinceau). Dans les settings, la clé meta n ou meta "nom" donne la cible d'une
MetaSurface ; l'export l'écrit avec le nom du méta.

### Les settings et l'export

Un méta s'écrit dans les settings :

```
Meta "Houle"
    block l1 LFO shape Sine rate 0.2 amp 1
    block r1 Random mode Smooth rate 1.5 amp 0.3
    block m1 Math op Add
    link r1 > l1 rate depth 0.5 law Oct
    link l1 > m1 A
    link r1 > m1 B
    param "Vitesse" > l1 rate 0.05 2 0.2
    param "Vitesse" > r1 rate 0.1 4 0.4
    param "Agitation" > r1 amp 0 1 0.3
    input "vent" > l1 phase depth 0.5
    output "lent" l1
    output "mixte" m1
    preset 1 "Calme" 0.1 0.1
    preset 2 "Tempete" 1.5 0.9
End
```

| Clé                                                 | Rôle                                                                                                          |
|----------------------------------------|------------------------------------------------------------------------------------------|
| Meta "nom" … End                                    | le méta : celui de ce nom est remplacé (ses blocs libérés), sinon le premier méta vide le prend ; ses blocs sont pris parmi les blocs libres de la réserve |
| block étiquette type clés                           | un bloc (son étiquette : un mot, pour les déclarations qui suivent) ; LFO : shape Sine, Triangle, SawUp, SawDown, Square ou Curve, curve n ou "nom", rate, phase ; Random : mode Step, Smooth ou Walk, law Uniform, Gauss, Binary ou Curve, curve, rate, jitter, glide, steps, walk, thresh, detect Wave ou Env ; Math : op Scale, Mul, Add, Sub, Min, Max, Abs, Env, Gate, Slew, Log ou Exp, value, attack, release ; tous : amp, offset |
| link a > b réglage [depth d] [law L]                | une entrée du bloc b sur son réglage, venant du bloc a ; L : Default, Add, Scale, Oct ou dB                   |
| link a > b A, link a > b B, link a > b trig         | l'entrée A ou B d'un Math, le déclenchement d'un Random                                                       |
| param "nom" > b réglage min max défaut              | une ligne de réglage ajustable (le même nom : le même paramètre)                                             |
| input "nom" > b réglage [depth d] [law L]           | une entrée du méta (réglage, A, B ou trig) ; sa source se choisit dans Meta-Edit ou Meta-Set                 |
| output "nom" b                                      | une sortie                                                                                                    |
| preset n "nom" v1 v2 …                              | un preset : les valeurs des paramètres, dans leur ordre, dans les unités de la première ligne de chacun        |

Le journal résume le méta lu (« Meta "Houle" : M2, 3 blocks ( B4 B5 B6 ), 2 params, 2 outputs »). Actions ▷ Export
(.mSL) du module Meta-Edit écrit le méta dans le dossier Data du projet (nom-esp-meta-date.mSL), sous cette forme : on le
recharge en déposant le fichier sur Espaces, ou dans un autre projet. Les sources de ses entrées, extérieures au méta, ne
sont pas écrites.
