---
title: "Espaces — chapitre Sound Brush"
lang: fr-FR
---

# La Sound Brush

## Le principe

Une Sound Brush est une matrice de diffusion que l'on peint au pinceau. Ses lignes sont des entrées, ses colonnes des
sorties : la valeur d'une case (de 0 à 1) est le gain de l'entrée de sa ligne vers la sortie de sa colonne. Un pinceau
posé sur la matrice fait monter les cases qu'il couvre ; quand il les quitte, ou quand on le lève, elles redescendent
à 0. La matrice ainsi peinte devient la diffusion d'un projecteur : on fait voyager les sons d'un geste, à la souris ou
le long d'une trajectoire, d'une sortie à l'autre et d'une entrée à l'autre.

La taille. La matrice a de 1 à 128 lignes et de 1 à 128 colonnes. Par défaut (Auto), elle a autant de lignes que
d'entrées utilisées par Espaces et autant de colonnes que de sorties utilisées ; on peut aussi les fixer (cellules
Rows et Cols).

Les permutations. Les lignes ne sont pas forcément dans l'ordre des entrées, ni les colonnes dans celui des sorties :
la permutation A dit quelle entrée correspond à chaque ligne, la permutation B quelle sortie correspond à chaque
colonne. Leurs numéros sont écrits à gauche des lignes (A) et au-dessus des colonnes (B). En réordonnant les sorties,
par exemple dans l'ordre où les haut-parleurs entourent la salle, un pinceau qui se déplace le long d'une ligne fait
tourner le son autour du public.

Le pinceau. Sa taille se compte en cases : une largeur (Width) et une hauteur (Height), multipliées par l'étalement
(Spread). Une largeur 0 ne touche qu'une colonne, une hauteur 0 qu'une ligne ; les deux à 0, une seule case. Il a la
forme d'un cercle, d'un carré ou d'une croix (Shape), un profil d'énergie (Power), un angle, et peut tourner sur
lui-même (Rotation) ou autour du pointeur (Offset). La valeur visée par une case est le profil du pinceau au point de la
case le plus proche de son centre : 1 au centre, 0 au bord.

Les valeurs. Le pinceau posé, les cases qu'il couvre montent vers leur valeur visée, de 0 à 1 en un temps Attack ; les
cases qu'il quitte, ou toutes quand on le lève, descendent de 1 à 0 en un temps Release (0 : aussitôt). Seules les
cases actives sont calculées, à chaque passage de l'affichage, même la fenêtre fermée.

La loi des gains (cellule Law). Raw : le gain d'une case est sa valeur, multipliée par le volume. Power : sur chaque
ligne, les gains sont divisés par la racine de la somme de leurs carrés et multipliés par la plus grande valeur de la
ligne ; chaque entrée garde ainsi sa puissance, quel que soit le nombre de cases que le pinceau couvre sur sa ligne.

Le moteur. Les Sound Brushes utilisent le moteur des MetaSurfaces (voir « Les MetaSurfaces ») : les trajectoires et
leur placement, le glissement, la dynamique, l'enregistrement, la simulation, la pause et les modulateurs fonctionnent
de la même façon, et les lignes 4 à 7 de leur pad sont celles des MetaSurfaces. La différence est la surface : une
matrice de cases au lieu de zones de diffusions.

La bibliothèque garde 32 Sound Brushes, SB1 à SB32, sauvées avec le projet : pour chacune, son nom, sa taille, ses
permutations, les réglages du pinceau, du son et du mouvement, ses trajectoires et ses modulateurs. Les quatre modules
Sound Brush A à Sound Brush D (sous-menu Sound Brush du menu des panneaux) sont des vues : chacune montre une Sound Brush
de la bibliothèque, pilote son projecteur et garde son état de jeu. Plusieurs Sound Brushes peuvent jouer à la fois,
sur des projecteurs différents, et à côté des MetaSurfaces.

## Les deux modes

Une vue est en mode Edit ou en mode Play (cellule 1, ou la touche x).

En Edit, on prépare la matrice : la ligne et la colonne sous la souris sont éclairées, et la ligne de texte sous la
matrice dit quelle entrée et quelle sortie elles relient (avec la valeur de la case). Le pinceau n'est pas dessiné et ne
peint pas ; les valeurs restent où elles sont.

En Play, on joue : le pinceau suit la souris et peint. Quitter le mode Play rend le projecteur (il retrouve sa
configuration) et lève le pinceau. La touche x qui passe d'Edit à Play pose aussitôt le pinceau (sans Attack) : le
son reprend sans interruption.

## La matrice et les permutations

La vue montre la matrice, les numéros de ses lignes à gauche (la permutation A : les entrées) et ceux de ses colonnes
au-dessus (la permutation B : les sorties) ; quand la place manque, un numéro sur plusieurs, et toujours ceux
de la ligne et de la colonne sous la souris. Les cases ont les couleurs de leurs valeurs (orange, de plus en plus
opaque) ; en Play, les cases sous le pinceau sont teintées.

Échanger deux numéros : glisser un numéro de ligne sur un autre (ou un numéro de colonne sur un autre) ; ils sont
échangés au relâchement. La ligne de texte annonce l'échange pendant le glissé.

Le menu d'une permutation : clic droit sur les numéros, ou un clic sur la cellule A (4) ou B (5) :

- Identity : 1, 2, 3… ;
- At random ; Reversed ; Shift left (un cran à gauche : le premier à la fin) ; Shift right (un cran à droite : le dernier au début) ;
- Save as… : la permutation sauvée sous un nom ;
- Saved permutations : une permutation sauvée, reprise ;
- Remove a saved permutation.

Les permutations sauvées (64 au plus) sont communes à toutes les Sound Brushes et sauvées avec le projet ; une
permutation sauvée pour une autre taille de matrice est complétée ou réduite. La cellule montre le nom de la
permutation (identity, random, reversed, shifted left, shifted right, le nom d'une permutation sauvée, ou changed). Quand la taille de la
matrice change, chaque permutation garde, dans leur ordre, ceux de ses numéros qui existent encore, puis ajoute les
autres.

## Le pad

Le pad a huit lignes. Les cellules de valeurs suivent la règle « Std » (voir le manuel général) :

- clic gauche : la valeur suivante d'une liste ; Shift + clic gauche : la précédente ; clic droit : le menu des valeurs ;
- glisser (ou Cmd + glisser) : un potentiomètre, horizontal pour le réglage grossier, vertical pour le réglage fin ;
- Cmd + clic droit : taper une valeur ; Cmd + Shift + clic gauche : la valeur par défaut.

| Cellule | Contenu | Souris |
|------------|----------------------------------|--------------------------|
| 0 | la Sound Brush montrée : SBn et son nom | gauche : la suivante ; Shift + gauche : la précédente ; droit : la bibliothèque ; une autre Sound Brush vide les valeurs de la vue |
| 1 | le mode : Edit ou Play | gauche : l'autre (aussi la touche x) |
| 2 | Rows : le nombre de lignes, « auto » : celui des entrées utilisées | gauche : la taille suivante (Auto, 1, 2, 4, 6, 8, 10, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128) ; Shift + gauche : la précédente ; droit : menu ; glisser : de 1 à 128 ; Cmd + droit : taper (0 : Auto) ; Cmd + Shift + gauche : Auto |
| 3 | Cols : le nombre de colonnes, « auto » : celui des sorties utilisées | comme Rows |
| 4, 5 | A, B : les permutations des lignes et des colonnes | les deux clics : leur menu |
| 6 | Projector n : le projecteur piloté | gauche : le suivant ; Shift + gauche : le précédent ; droit : menu |
| 7 | Actions | les deux clics : Rename…, Duplicate into (une autre Sound Brush, remplacée), Clear (nom, réglages, permutations), Freeze (voir « Le jeu »), Export : SBn, Export : all the Sound Brushes used, Panels Power and Brush |
| 8 | Spread : l'étalement, un facteur de la largeur et de la hauteur (0,1 à 10 ; 1) ; « ~ » : modulé | Std |
| 9 | Power : le profil d'énergie, de −1 (presque uniforme) à 1 (concentré près du centre) ; 0 : un cône | Std |
| 10 | Shape : le contour, du cercle (0) au carré (1) et à la croix (2) | Std |
| 11, 12 | Width, Height : la largeur et la hauteur du pinceau, en cases (0 à 128 ; 3) ; 0 : une colonne, une ligne | Std |
| 13 | Rotation : la rotation du pinceau, en tours par seconde (−4 à 4) ; Off : arrêtée | Std |
| 14 | Angle : en degrés, dans le sens des aiguilles d'une montre ; 0 (up), 90 (right), 180 (down), 270 (left) | Std (sans butée) |
| 15 | Brush : sur la souris (mouse) ou tenu (held) | gauche : l'autre (aussi Alt + clic sur la matrice, la touche h) |
| 16 | Volume (−60 à +12 dB ; 0) | Std |
| 17 | Law : la loi des gains, Raw ou Power | gauche : l'autre |
| 18 | Latency : la durée d'interpolation du projecteur (5 à 2000 ms ; 40) | Std |
| 19, 20 | Attack, Release : les temps de montée et de descente des cases (0 à 60 s ; 0,3 et 1,5 s) ; 0 : at once | Std |
| 21 | l'état du pinceau : Up, Down, Down : rising, Up : falling, et le projecteur piloté | en Play : gauche, poser ou lever avec Attack et Release ; droit, aussitôt |
| 22 | Pause : comme pour les MetaSurfaces (le mouvement et la rotation) | gauche : en pause ou non (aussi la touche p) ; droit : menu |
| 23 | Clear : toutes les valeurs à 0 aussitôt, le pinceau levé | les deux clics |
| 24 à 46 | le mouvement : Brush mouse / path, les trajectoires A à D, Mix, Glide, Dyn, Duration, le mode, Speed, Radius, Simulate, Record, Restart, le compteur, le placement, la couleur du chemin | comme les cellules des MetaSurfaces (voir « Les MetaSurfaces ») |
| 48 à 53 | les modulateurs Rot, Speed et Mix, et leurs profondeurs | comme les MetaSurfaces |
| 54 | Offset : le centre du pinceau éloigné du pointeur, en % de son demi-axe le plus long (0 à 400 % ; 0) ; « ~ » : modulé | Std |
| 56, 58, 60, 62 | les modulateurs de Spread, Power, Volume et Offset : leur courbe et leur cycle | gauche : la courbe suivante qui existe, puis Off ; Shift + gauche : la précédente ; droit : menu |
| 57, 59, 61, 63 | leurs profondeurs (−4 à 4 ; 1) | Std |

## Le jeu

En mode Play, le pinceau suit la souris sur la matrice. Il est dessiné par son contour, jaune quand il est levé, vert
quand il est posé, et par une croix à la place du pointeur (un anneau autour d'elle quand il est tenu) ; avec un Offset,
un point marque son centre, relié à la croix par un trait. La croix peut sortir de la matrice de deux cases : le pinceau
y est encore, mais ne touche plus que les cases au bord.

- Clic gauche sur la matrice : le pinceau se pose (les cases montent en Attack) ; un nouveau clic le lève (elles
  descendent en Release).
- Clic droit : le pinceau se pose ou se lève aussitôt. Shift + clic droit ouvre toujours le menu des panneaux.
- La touche j (la souris sur le module) : le pinceau se pose ou se lève, comme le clic gauche ; sur un chemin, le
  mouvement repart du début du chemin, comme Restart.
- Alt + clic : le pinceau est tenu, détaché de la souris ; glisser sa croix le déplace. Le même Alt + clic le rattache
  à la souris, comme la cellule 15 ou la touche h.
- La molette : Spread ; Shift + molette : Power.
- Rotation Off : l'angle de l'instant devient la valeur de la cellule Angle ; le pinceau ne bouge pas, et l'angle est
  désormais exact : 90 ou 270 rend horizontal le trait entre la croix et le centre du pinceau, 0 ou 180 le rend
  vertical.

Le projecteur. Posé pour la première fois en Play, le pinceau prend le projecteur de la Sound Brush (cellule 6) : son
mode manuel, sans hasard ni Hyper Slider. À chaque passage de l'affichage, les gains des cases (la loi, le volume)
sont composés avec les diffusions d'entrée et de sortie du projecteur et deviennent sa matrice, interpolée en Latency.
Le volume du module Global, Mute et Solo s'appliquent comme d'habitude. Le projecteur est rendu (sa configuration est
rechargée) quand la vue quitte le mode Play ou change de projecteur.

Un projecteur ne peut être piloté que par une vue à la fois. Si une autre vue (une Sound Brush ou une MetaSurface) le
pilote déjà, le pinceau reste levé et une bande, en bas du module, l'annonce en couleur vive : « Sound Brush A : the
projector 1 is driven by MetaSurface A ». Elle disparaît d'un clic sur elle, par la cellule Play / Edit, par la touche
x, ou dès que la vue obtient le projecteur. Les MetaSurfaces ont la même bande.

Figer la matrice. « Actions › Freeze : the matrix as a new configuration » met la matrice telle qu'elle sonne à cet
instant (les valeurs des cases, la loi, le volume et sa modulation, les permutations) dans une configuration nouvelle de
la bibliothèque : le Conf Editor la crée (le plus grand numéro libre au-dessous de « copy », 4094 ; le nom « SB3 nom » ou « SB3 frozen ») et
l'enregistre aussitôt ; elle devient la configuration courante de son anneau. Les diffusions d'entrée et de sortie du
projecteur n'y sont pas : un projecteur qui charge la configuration applique les siennes. Rien ne sonne (aucune case
active) : rien n'est créé, le journal le dit. On garde ainsi un état trouvé au pinceau, pour le rappeler par une banque,
le placer sur une MetaSurface ou le retoucher dans le Conf Editor.

## Les panneaux Power et Brush

À droite de la matrice, quand la vue est assez large, deux panneaux règlent le pinceau à la souris (le curseur prend la
forme de quatre flèches) :

- Power : le profil d'énergie du pinceau, du bord au centre et retour ; un glissé vertical le règle.
- Brush : un carré dont un point donne la largeur (vers la droite) et la hauteur (vers le haut) du pinceau ; un glissé
  les règle. L'échelle est cubique : fine vers les petites tailles ; elle va jusqu'au double du plus grand côté de la
  matrice (128 au plus), et des traits fins marquent 1, 4, 16 et 64 cases. Shift + glissé vertical : l'étalement
  (Spread), avec un curseur haut / bas. Clic droit : des pinceaux tout faits (une case, une colonne, une ligne, 3 × 3,
  5 × 5, 9 × 9, 17 × 17, 9 × 3, 3 × 9 ; Spread 1).

Au-delà de ces bornes, les cellules Width, Height et Spread donnent toutes les valeurs. Les panneaux sont montrés par
défaut ; la dernière entrée du menu Actions, ou la touche d, les cache ou les montre (pour chaque vue, sauvé avec le
projet). Les MetaSurfaces ont les mêmes panneaux, en option : leur carré règle Spread et Stretch.

## Le mouvement et les modulateurs

Le mouvement du pinceau est celui des MetaSurfaces (voir « Les trajectoires » dans « Les MetaSurfaces ») : Brush :
path (cellule 24, ou la touche b) met le pinceau sur un chemin fait de quatre trajectoires, placé sur la matrice. Le
chemin garde sa forme quelle que soit la taille de la matrice. Sur un chemin qui se termine (Once), le pinceau se lève
à la fin. Record (cellule 37, ou la touche e) enregistre le geste de la souris dans la bibliothèque des trajectoires. Le curseur du chemin, sous la vue, montre et règle la place
de la croix (voir « Les trajectoires » dans « Les MetaSurfaces »).

Les Sound Brushes ont sept modulateurs : les trois des MetaSurfaces (Rot, Speed, Mix ; ligne 7), et quatre autres (ligne
8) :

- Spread : l'étalement est multiplié par 1 + profondeur × F ;
- Power : le profil augmente de profondeur × F (borné à [−1, 1]) ;
- Volume : l'amplitude est multipliée par 1 + profondeur × F (jamais au-dessous de 0 : profondeur −1 et F = 1, le
  silence) ;
- Offset : l'Offset augmente de profondeur × F (1 pour 100 %, borné à [0, 4]).

F est la courbe d'un module Curves, au point donné par le cycle du modulateur : Path, la place du pinceau sur le
chemin ; ou une période de 0,5 à 300 s, propre à chaque modulateur. La cellule réglée affiche la valeur modulée après
« ~ ». Le menu de la courbe (clic droit) a, après les courbes, une entrée Curves module : Curves A à D ouvre ce module
dans l'onglet, au bas de la colonne, s'il n'y est pas encore (sans changer la courbe qu'il montre), pour y choisir ou y
dessiner la courbe ; les MetaSurfaces ont la même entrée.

## Le clavier

La souris sur le module :

| Touche | Action |
|------------|------------------------------------------------------|
| x | Play / Edit ; d'Edit à Play, le pinceau posé aussitôt |
| h | le pinceau sur la souris ou tenu |
| b | le pinceau sur la souris ou sur le chemin |
| j | en Play, le pinceau posé ou levé (Attack, Release) ; sur un chemin, depuis son début |
| p | Pause (comme un clic gauche sur la cellule 22) |
| d | les panneaux Power et Brush, montrés ou cachés |
| e | Record : l'enregistrement du geste, départ ou fin |

Les MetaSurfaces ont les mêmes touches ; j y fait partir ou arrêter le son avec un fondu, et x ne relance le son que
s'il ne revient pas de lui-même (voir « Les deux modes » des MetaSurfaces).

## Les settings et les exports

Une Sound Brush se décrit dans les settings mSL par un bloc SoundBrush :

    settings(data(
        SoundBrush 3  name "Ronde"
            rows 8  cols 12  proj 1  law Power
            width 3  height 5  spread 1.5  power 0.25  shape 1  offset 2  rotation 0.25  angle 30
            volume -6  latency 40  attack 0.5  release 2
            inputs 8 7 6 5 4 3 2 1
            outputs 12 11 10 9 8 7 6 5 4 3 2 1
            brush Path  duration 10  mode Loop  speed Path  radius 0.5  color Cyan
            A Circle  place 0 0 0 1  flip None
            chain AB  mix 0.25  glide 5 Off  dyn Linear In
            modrot Off  modspeed Off  modmix Off
            modspr Curve 5  cycle 4  depth 0.5  modvol Off
    ));

SoundBrush n : la Sound Brush SBn de la bibliothèque (1 à 32), puis des clés dans n'importe quel ordre ; les clés
absentes ne changent rien. Le bloc s'arrête au premier mot qui n'est pas une de ses clés.

- Les clés des MetaSurfaces, sauf zone, aspect, surface, band, stretch, rule et edge (erreur 2456) ; spread est ici un
  facteur (0,1 à 10), attack et release vont de 0 à 60 s.
- rows, cols : Auto, ou de 1 à 128 ; law Raw|Power ; width, height : de 0 à 128 cases.
- inputs, outputs : les permutations A et B, des numéros de 1 à 128 tous différents (erreur 2457) ; les numéros
  manquants sont ajoutés à leur suite.
- modspr, modpow, modvol, modoff : les modulateurs de Spread, Power, Volume et Offset, comme modrot : Off ou Curve id,
  puis cycle Path|secondes et depth d.

Comme les blocs MetaSurface, les blocs SoundBrush ne changent rien si l'analyse trouve une erreur, même après eux. Le
journal annonce chaque Sound Brush lue (« Sound Brush SB3 : Ronde : read from settings »). Les erreurs sont 2455 à 2457,
et 2443, 2444, 2447 comme pour les MetaSurfaces.

Exporter. « Actions › Export : SBn » écrit la Sound Brush dans un fichier du sous-dossier Data du dossier du projet,
nom-esp-SB3-AAAA-MM-JJ-HH-MM-SS.mSL (sans nom : SoundBrush-esp-SB3-….mSL) ; « Export : all the Sound Brushes used »
écrit toutes celles qui sont utilisées dans SoundBrushes-esp-library-….mSL. Comme pour les MetaSurfaces, chaque Sound
Brush est précédée de ses courbes, de ses trajectoires de la bibliothèque et des chemins de ses modules Edit. Le script
CMGS-auxiliary.eel doit être lancé ; l'erreur de l'export est 2458.

Importer. Déposé sur une vue Sound Brush, le fichier envoie son premier bloc SoundBrush dans la Sound Brush que montre la
vue ; déposé ailleurs dans la fenêtre, chaque bloc va dans la Sound Brush de son numéro.

# Les codes d'erreur

## La Sound Brush

Ces erreurs sont notées dans le journal comme celles des MetaSurfaces : « ERR: 2455 Espaces settings (word n) : … »
pour les blocs SoundBrush des settings (rien n'est changé), et « ERR: 2458 Sound Brush : export : … » pour les exports.

| Code | Sens |
|------------|------------------------------------------------------|
| 2455 | SoundBrush : un numéro de Sound Brush (1 à 32) est attendu |
| 2456 | SoundBrush : une clé des MetaSurfaces qu'une Sound Brush n'a pas (zone, aspect, surface, band, stretch, rule, edge) |
| 2457 | SoundBrush, inputs, outputs : une permutation est attendue, des numéros de 1 à 128 tous différents |
| 2458 | export des Sound Brushes : aucune Sound Brush utilisée, le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n'a pas pu être écrit |
