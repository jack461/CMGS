# Courbes, chemins et trajectoires : vers une généralisation (chantier, 16 décembre 2026)

## L'origine : Edit X et Space X

Le 16 décembre 2026, en testant les modules Edit A … D d'Espaces pour les demandes d'un utilisateur, l'auteur les a
rapprochés des vues Space A … D, devenues très utilisables. Les demandes faites ce jour-là sont écrites (non encore
essayées à la main, sauf indication) :

- Les gestes de Space (mode Room) dans Edit :
  - sur le vide, CG ou Cmd-CG fait tourner la vue, Alt-CG la déplace, Shift-CG règle la distance, Shift-Alt-CG la fait
    tourner autour de l'axe de visée ;
  - sur le nom de la vue, en bas à droite : CG = `v`, Shift-CG = `V`, Alt-CG et Shift-Alt-CG = la présentation
    suivante, précédente (aussi dans Space) ;
  - les touches `o` (View), `m` (Move), `p` (Add/Del) et `?` (l'aide, placée sous la vue, ou au-dessus, quand la vue
    est plus haute que large ; aussi dans Space) ;
  - un cadre de la couleur du mode : View noir, Move cyan, Add/Del orange.
- Le plan de référence : Cmd-glissé sur un point le déplace le long de l'axe le plus vertical à l'écran (z en Front,
  Side, 3D et avec le plan jaune ; y en Top ; x en Bottom, vue ajoutée à Edit).
- Snap à trois états : Off, Grid (l'ancien Snap On) et Inter. Avec Inter., le point va à l'intersection visible la plus
  proche à l'écran : les faces vertes, les plans bleus (un peu renforcés), le centre de la pièce. Les présentations Axes
  et Nothing, sans intersection, sont alors sautées.
- La taille de la pièce (Room 1 … 2, comme dans Space). En Add/Del, un clic hors de la pièce agit sur la caméra ; la
  pièce est élargie d'environ 8 % et de 24 pixels, pour que les intersections de ses bords restent dedans.
- Une vue Space peut montrer un ou plusieurs éditeurs (menu de la vue, « Show the editors »), pour l'affichage
  seulement. Ses points y sont dessinés dans leurs couleurs, avec leurs numéros quand « Display Infos » est coché. Les
  noms des éditeurs montrés sont écrits en bas à droite, au-dessus du nom de la vue et de la distance.
- Le menu de la vue d'Edit donne aussi le numéro du point courant (comme la case No. : les autres points sont
  renumérotés) et la couleur des points sélectionnés.
- Les couleurs des points et des haut-parleurs : voir la section suivante.

## Les couleurs des haut-parleurs (décidé et écrit le 16 décembre 2026)

J.-M. Duchenne classe les haut-parleurs de son installation par couleurs. Deux aspects sont séparés : la façon de
décrire la couleur dans un fichier, et sa représentation dans le plugin.

- **Pas de couleur « absolue » dans les fichiers** : une palette de 16 couleurs, et les couleurs désignées par leur
  numéro (1 … 16 ; 0 : aucune, l'aspect habituel). Les couleurs de la palette sont fixées par CMGS (`hp_palD`) ; un
  script mSL peut les lire et les changer, pour la session : ``call(`palette, k [, 0xRRGGBB])``, ``call(`palette)`` (16),
  ``call(`palette, 0)`` (la palette de CMGS de nouveau). Leurs noms (Red, Orange … Grey) ne servent que d'aide dans les
  menus.
- **Dans `hppos`** :
  - `hpcolor k` (une virgule peut suivre) vaut pour les haut-parleurs qui suivent, jusqu'au `hpcolor` suivant :
    `hppos "Acousmonef" hpcolor 8, 1 < 0.1841 1.0000 0.0000, …` ;
  - un nombre après la position (ou après `On`, `Off`, `Sub`) vaut pour ce haut-parleur seul : `3 < 1.0 0.75 0.5 11` ;
  - une mise à jour partielle : un haut-parleur sans couleur, dans un `hppos` sans `hpcolor`, garde sa couleur ; avec
    `hpcolor`, il prend celle-ci ; `clear` enlève les couleurs ;
  - les erreurs : 0266 (`hpcolor` hors de [0, 16]), 0267 (la couleur d'un haut-parleur hors de [0, 16]).
- **En interne** : les structures existantes ne changent pas. Une table `hp_Col` donne la couleur de chaque haut-parleur
  (129 mots, le haut-parleur n au mot n), une table par disposition nommée (`hpl_col`), qui suit `hppos use`. Elles
  sont sauvées avec le projet (enregistrement 15 des configurations ; un projet plus ancien n'en a pas : aucune
  couleur). Un script lit ou change une couleur : ``call(`hpcolor, n [, k])``. Une couleur changée ne fait pas recalculer
  les lois (pas de `hp_Seq`) : seul l'aspect change.
- **Les exports** (module Configurations, settings) écrivent un `hpcolor k` à chaque changement de couleur, de façon
  explicite dès qu'un haut-parleur a une couleur ; sans couleur, rien ne change dans les fichiers.
- **L'affichage** : la bibliothèque 3D (`mSL_ui_Space3D`) reçoit de l'hôte deux tableaux, `s3d_spkC` (le numéro de
  couleur de chaque haut-parleur) et `s3d_spkP` (la palette). Les vues Space et l'écran Live dessinent ainsi les
  haut-parleurs dans leur couleur ; sans couleur, ils restent dorés.
- **Les éditeurs Edit A … D** utilisent la même palette : la case Color, la touche `k`, la couleur exportée en settings
  (`color 8`) et dans le `hppos` d'un export de haut-parleurs (la 4ᵉ composante) ; « charger les haut-parleurs
  d'Espaces » reprend leurs couleurs.
- Test : Ex-3029. Les dispositions nommées et l'affichage sont à essayer à la main.

## Du cube à la salle (décidé et écrit le 16 décembre 2026, non testé)

Depuis le 18 novembre 2026, `hppos frame … size X Y Z` donne les dimensions réelles de la salle : les lois de
spatialisation pèsent les distances par les proportions de la salle (`hp_Weights` : taille / plus grande dimension,
0.71 1 0.36 pour l'Acousmonef de 8,9 × 12,5 × 4,5 m). Les vues 3D, elles, montraient toujours le cube [-1, 1]³ : chaque
axe y est étiré à la même longueur, et la salle paraît cubique. L'auteur a demandé une représentation « Salle » qui
montre ses proportions. Ses décisions :

1. **Tout se fait dans le cube.** Les sources, les trajectoires, les points d'Edit et les lois restent dans [-1, 1]³ ;
   la vue par défaut est le Cube, la Salle est une option de chaque vue.
2. **En vue Salle, une grille en mètres**, au pas de 1 m par défaut ; on peut choisir 2 m, 1 m ou 50 cm.
3. **Les trajectoires restent relatives au cube** : un cercle devient une ellipse dans la salle. C'est ce que font les
   lois : la vue Salle montre le résultat acoustique réel.

Ce qui est écrit :

- **Un seul changement d'échelle** (mSL_ui_Space3D) : `s3d_proj` multiplie x, y, z par `s3d_rkx`, `s3d_rky`,
  `s3d_rkz` (la taille de chaque axe divisée par la plus grande ; 1 1 1 : le cube). Les droites restent droites, les
  cercles deviennent des ellipses. `s3d_projd` projette sans échelle (les étoiles du fond, dans l'espace de la caméra).
  L'hôte règle l'échelle avant de dessiner une vue ou de traiter sa souris, et la remet à 1 après (Espaces :
  `sx_RoomK` ; Edit : `ed_CamSet` / `ed_CamRestore`, qui la sauvent et la restaurent avec la caméra).
- **La souris** : les déplacements calculés depuis l'écran sont dans l'espace de la caméra, et sont divisés par
  l'échelle pour devenir des déplacements dans le cube (`s3d_unk` ; les translations Alt de `s3d_mouse`, `s3d_xmove`
  pour les têtes d'écoute ; dans Space : `sx_MvRay` et les glissements de la source en mode Move ; dans Edit : `ed_Ray`,
  `ed_RayZ`, `ed_InCube` et les glissements des points). Les rotations de la caméra ne changent pas.
- **Les grilles** : avec un pas en mètres (`s3d_mSt` > 0), les faces de la salle, les plans x = 0, y = 0, z = 0 et le
  plan z = val tracent une ligne tous les pas, à partir du côté 0 de la salle, plus la ligne de l'autre côté
  (`s3d_gN`, `s3d_gT`, `s3d_gplane`). La grille polaire ne change pas : ses cercles deviennent des ellipses.
- **Les textes** : les coordonnées de la sélection sont données en mètres depuis le côté 0 de la salle
  (`x : 3.20 m`). Une ligne en bas à gauche de la vue rappelle « Room 8.9 x 12.5 x 4.5 m, grid 1 m ».
- **Le choix par vue** : un sous-menu « Room view » dans le menu de la vue (Space A … D et Edit A … D) : Salle ou
  Cube, puis le pas de la grille (choisir un pas met la vue en Salle). Le sous-menu est grisé sans `size` dans hppos ;
  dans Edit, il est aussi grisé quand l'éditeur est le chemin d'une MetaSurface.
- **La sauvegarde** : pour Space, dans le mot 1 de chaque vue de l'enregistrement `s3dn`, + 256 × (Salle + 2 × pas) ;
  les projets plus anciens lisent 0, donc le Cube. Pour Edit, dans les mots 33 et 34 de l'état (`ed_sRoomV`,
  `ed_sRStep`).
- **L'aimantation d'Edit** (Snap) : en Salle, Grid aimante sur les lignes en mètres de chaque axe (`ed_MSnap`) ;
  Intersection aimante sur les nœuds de la grille en mètres.
- **La taille de la pièce de Space et d'Edit** (Room 1 … 2) s'étire de la même façon.
- **Hors du champ** : la boîte des haut-parleurs de l'écran Live reste en Cube ; les MetaSurfaces et les Sound
  Brushes (en 2D) ne sont pas concernés.

Questions restantes :

1. Une option « isotrope » (un cercle reste un cercle dans la salle) demanderait de diviser les positions par
   l'échelle avant les lois. À étudier plus tard.
2. La boîte des haut-parleurs de l'écran Live en Salle (l'étape 4 prévue).

## Le besoin : un « path » indépendant

Dans Space, le mode Path montre le chemin des barycentres des trajectoires A … H placées. L'idée première était d'en
faire un genre d'Edit, lié à un projecteur. L'auteur préfère une autre conception :

- un path est une courbe dans l'espace, définie par un petit nombre de points (8 au plus) ;
- il est sauvé dans une bibliothèque, comme les trajectoires ;
- il n'a pas, a priori, de relation directe avec un projecteur : c'est un module Space qui y fait référence.

## Le constat : plusieurs familles de courbes

CMGS a aujourd'hui plusieurs sortes de courbes, nées séparément :

| Famille | Où | Ce que c'est |
|---|---|---|
| Curves | mSL_Curves (Interstys, Espaces) | 64 courbes 1D (enveloppes, formes d'onde), éditeurs Curves A … D, `curve(...)` algorithmique, courbes échantillonnées |
| Trajectoires de la bibliothèque | Espaces-Spatial, module Trajectories | T1 … T128, jusqu'à 4096 points, un nom ; fichiers de GRM Spaces, `trajectory n …` |
| Trajectoires A … H d'un projecteur | Espaces-Spatial, vues Space | une trajectoire de Space 3D, de la bibliothèque, ou le chemin d'un Edit (lien vivant) ; chacune son placement ; le mélange le long de la chaîne |
| Path | vues Space, mode Path | le chemin des barycentres de A … H placées (chaîne ouverte, ou boucle A … H A) |
| Chemin d'un Edit | Espaces-Edit | des points et leurs courbures, segments de Bézier, Straight ou Smooth ; aussi Speakers ou Sources |
| Trajectoires des MetaSurfaces et des Sound Brushes | Espaces-MetaSurface, Espaces-SoundBrush | le chemin du pinceau sur la surface, enregistré, transformé ; une MetaSurface peut suivre le chemin d'un Edit |

Des passerelles existent déjà : un Edit vers la bibliothèque (ed_ToLib) et en lien vivant (tr_EdSync) ; un Edit vers une
Curve (la distance à un centre, ed_ToCurve) et une Curve vers un Edit (en coordonnées polaires, ed_FromCurve). Mais
chaque famille a son format, ses bornes et sa manière d'être parcourue.

## Une idée : le path comme trajectoire marquée

Un path de 4 points A, B, C, D peut être vu comme une trajectoire sur laquelle on fixe 4 points. Une manière de
l'éditer :

- en haut, la trajectoire dans une vue 3D habituelle ;
- en dessous, une ligne horizontale qui représente la trajectoire déroulée, de son début (0) à sa fin (1) ;
- sur cette ligne, 4 repères A, B, C, D, que l'on déplace à la souris ;
- chaque repère commande la position du point de même nom sur la trajectoire 3D.

Le path devient alors une trajectoire et des abscisses : les points restent toujours sur la courbe, et changer la
trajectoire déplace les points avec elle.

## Des trajectoires « normalisées »

Pour que les outils se partagent ces courbes, une forme commune pourrait être :

- la courbe dans la pièce [-1, 1]³ (ou dans [-R, R]³ avec sa taille), ouverte ou fermée ;
- paramétrée par son abscisse curviligne normalisée u, de 0 à 1 (une table de longueurs, comme ed_Path échantillonne
  déjà) ;
- avec des repères nommés (A, B, C … à des valeurs de u) ;
- et, en option, une loi de temps : une Curve qui donne u en fonction du temps. Ce serait le lien naturel entre les
  Curves et les trajectoires.

Une telle trajectoire servirait indifféremment dans les vues 3D (Space, Edit), dans les MetaSurfaces et dans les Sound
Brushes (projetée sur leur surface).

## Questions à étudier

1. Quel format garder comme référence : les points avec leurs courbures (Edit), ou la courbe échantillonnée (les 4096
   points de la bibliothèque) ? Les deux, avec une conversion dans chaque sens ?
2. Une seule bibliothèque (trajectoires, paths, chemins des surfaces), ou plusieurs avec un format commun ?
3. Comment un module Space fait-il référence à un path : par son nom, par son numéro, et que se passe-t-il quand on le
   change ou le supprime ?
4. Les repères : sont-ils limités à 8 ? Sont-ils liés aux trajectoires A … H d'un projecteur (le barycentre de A placé
   au repère A) ?
5. Les MetaSurfaces et les Sound Brushes sont en 2D : une trajectoire 3D y est-elle projetée sur un plan, ou ont-elles
   leurs propres trajectoires dans le même format ?
6. Que deviennent les fichiers et les settings existants (`trajectory n …`, `Edit A …`, les exports des surfaces) ?

## Étapes possibles

1. Un inventaire précis des formats et des fonctions de chaque famille (ce chapitre en donne le début).
2. Le format normalisé et ses conversions vers et depuis chaque famille.
3. La bibliothèque des paths (8 points au plus) et le genre Path dans Edit.
4. L'éditeur des repères : la ligne sous la vue 3D.
5. L'usage d'un path dans une vue Space, puis dans les MetaSurfaces et les Sound Brushes.

Rien n'est encore écrit pour ce chantier.
