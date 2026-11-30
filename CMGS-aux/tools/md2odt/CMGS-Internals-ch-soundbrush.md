---
title: "CMGS — fragment Sound Brush"
lang: fr-FR
---

# La Sound Brush d'Espaces (projet)

*Conception du 30 novembre 2026, d'après le dessin de J.-J. Girardot (`JJG-SoundBrush.png`) et sa description ; les
choix ont été validés le même jour. L'étape 1 est en cours.*

## Principe

Une Sound Brush est une matrice de diffusion (N entrées × P sorties, jusqu'à 128 × 128) que l'on peint. Un pinceau se
déplace au-dessus de ses cases ; chaque case qu'il couvre reçoit une valeur, qui retombe à 0 dès qu'il ne la couvre
plus. La valeur de la case (i, j) est le gain de l'entrée i vers la sortie j. La matrice ainsi peinte devient, comme
celle d'une MetaSurface, la consigne d'un projecteur : la Sound Brush se branche sur un projecteur de la même façon.

Le pinceau est celui de la MetaSurface : il suit la souris ou une trajectoire (A … D, mix, glide, dynamique, placement),
il peut être tenu, enregistré, simulé, mis en pause ; sa rotation et la vitesse de son mouvement peuvent être modulées
par des courbes. Seuls changent ce qu'il couvre (des cases et non des zones de configurations) et ce qu'il produit (des
gains case par case et non des parts de configurations).

## Le dessin

| Repère | Rôle |
|---|---|
| C | La matrice : les entrées en lignes, les sorties en colonnes ; chaque case montre sa valeur en couleur ; le pinceau en halo, comme sur une MetaSurface. |
| A | La permutation des entrées : les numéros des lignes, à gauche, dans l'ordre de A (F, B, D, A … sur le dessin). |
| B | La permutation des sorties : les numéros des colonnes, en haut, dans l'ordre de B (7, 2, 6, 11 … sur le dessin). |
| D | Power et Spread : une petite surface XY à droite de la matrice (X la largeur du pinceau, Y sa hauteur ; avec Shift, les deux ensemble, le Spread), avec au-dessus la courbe du profil selon le Power. |
| E | Attack, Release, Volume : la montée et la descente de chaque case, le volume de l'ensemble. |
| F | Shape et Speed : la forme (barre verticale, cercle, barre horizontale : le rapport de la largeur et de la hauteur ; ellipse ou rectangle ; un point sous une case dans les deux sens) et la vitesse de rotation du pinceau. |

## La matrice

Ses dimensions (Rows : les entrées ; Cols : les sorties) valent par défaut les nombres d'entrées et de sorties utilisés
par Espaces (`channelsinp`, `channelsout`, le module Global) ; on peut les fixer de 1 à 128. Les cases sont carrées
quand la place le permet.

La case de la ligne r et de la colonne c relie l'entrée A[r] à la sortie B[c] : A et B sont deux permutations de
(1, 2, 3, …), propres à chaque Sound Brush. Le menu de chacune propose : l'identité (1, 2, 3, …), une permutation au
hasard, l'inversion, l'enregistrement sous un nom, une permutation enregistrée. Les permutations nommées forment une
bibliothèque commune à toutes les Sound Brush, conservée avec le projet et exportée avec elles. Un numéro de ligne ou de
colonne glissé sur un autre les échange (comme les numéros du Conf Editor).

## Le pinceau

La géométrie se compte en cases. Le pinceau a un centre (bx, by), une largeur W et une hauteur H (0 … 128 cases), un
Spread s (0,1 … 10, qui multiplie les deux), une forme S (cercle 0, carré 1, croix 2, et les formes intermédiaires,
comme la MetaSurface : `ms_Rho`), un angle et une vitesse de rotation (tours par seconde). Ses demi-axes sont
hx = s · W / 2 et hy = s · H / 2.

Pour une case, on prend le point de la case le plus proche du centre du pinceau, dans le repère tourné du pinceau, et sa
distance au centre rapportée au contour de la forme : r. Un demi-axe nul ne laisse passer que la colonne (ou la ligne) qui
contient le centre : W = 0 donne une barre verticale d'une colonne, H = 0 une barre horizontale d'une ligne, W = H = 0 une
seule case. Le profil est celui de la MetaSurface : p(r) = (1 − r)^γ, γ = 8^P, P ∈ [−1, 1] (le Power).

Seules sont calculées les cases du rectangle qui contient le pinceau, et celles dont la valeur n'est pas encore
retombée à 0 (une liste des cases actives) : le coût ne dépend pas de la taille de la matrice.

## Les cases

Quand le pinceau est posé, la cible de chaque case est c = p(r) ; sinon elle est nulle. La valeur a de la case va vers sa
cible : elle monte de 0 à 1 en Attack secondes, descend de 1 à 0 en Release secondes (linéairement). Le pinceau se pose
et se lève par un clic gauche sur la matrice (avec Attack et Release) ou droit (immédiatement), ou par le départ et la fin
d'une trajectoire. Il n'y a pas de fondu global : l'apparition du pinceau fait monter les cases, sa disparition les fait
retomber.

## Les gains

Deux lois, au choix (Law) :

- brute (par défaut) : g = V · a, avec V le volume. Un pinceau plus large envoie plus d'énergie, comme un pinceau plus
  large dépose plus de couleur ;
- puissance constante par entrée : g = V · a · m / √(Σ a²), où m est la plus grande valeur de la ligne et la somme porte
  sur la ligne. Chaque entrée garde la puissance de sa case la plus forte, quel que soit le nombre de sorties couvertes.

La matrice du projecteur est ensuite composée avec ses diffusions d'entrée et de sortie, comme le fait `confload` :
sortie-diffusion × G × entrée-diffusion.

## La publication

À chaque passage de @gfx (`ms_Frame`, même fenêtre fermée) : le pinceau (souris ou trajectoire), les cibles, les
valeurs des cases, puis, si elles ont changé, une liste creuse (indice de la matrice, gain) des cases non nulles, dans
un double tampon et avec un numéro de séquence écrit en dernier. @block (`ms_BlockHook`, dans la boucle des projecteurs)
écrit la consigne du projecteur (`prx_pcons` : les autres coefficients à 0 quand la liste change) et son interpolation
dans le temps publié (la période de @gfx au moins, ou la Latency). La prise et la libération du projecteur sont celles de
la MetaSurface (`ms_Take`, `ms_Release`, le mode manuel).

## Le moteur commun

Les vues « Sound Brush A » … « D » sont les vues 4 … 7 du moteur de la MetaSurface (`MS_NV` = 8 ; 0 … 3 : « MetaSurface
A » … « D ») ; leurs entrées SB1 … SB32 sont les entrées 32 … 63 de sa bibliothèque (`MS_NLIB` reste 32 pour les
MetaSurfaces, la bibliothèque en a 64). Une entrée Sound Brush n'a pas de configurations : ses réglages propres vont dans
la place des configurations (Rows, Cols, Law, W, H, la permutation A et la permutation B en cours, …). Les réglages
communs gardent leur numéro (Projector, Spread, Power, Shape, Rotation, Angle, Volume, Latency, Attack, Release, les
trajectoires, les modulateurs, la couleur du chemin).

Communs : le pinceau à la souris ou tenu, ses dessins (halo, croix), les trajectoires et leur placement, Record,
Simulate, Pause, Play / Edit (un bypass), les modulateurs, la prise du projecteur, l'enregistrement avec le projet
(l'enregistrement `msf3` : 64 entrées, 8 vues ; `msf2` migré), les settings mSL et les exports (un bloc
`SoundBrush n …`). Propres : le dessin de la surface (la matrice au lieu des zones), le passage des coordonnées de la
surface aux cases, le calcul des gains, les lignes 1 et 3 du pad, la surface XY, les permutations.

## L'interface

Le module : le pad (7 lignes, comme la MetaSurface ; les lignes 2, 4 à 7 ont les mêmes cellules), puis la matrice avec
les numéros A à gauche et B en haut, et à sa droite la surface XY (D) et la courbe du profil.

- Pad, ligne 1 : la Sound Brush montrée (SB1 … ; gauche : la suivante, Shift : la précédente, droite : le menu de la
  bibliothèque), le mode Edit / Play, Rows, Cols, A, B (leurs menus), le projecteur, Actions (renommer,
  dupliquer, effacer). Ligne 3 : Volume, Law, Latency, Attack, Release, l'état (posé, levé, en montée, en descente), Pause.
- La souris sur la matrice : le pinceau la suit ; Alt + clic, tenu / rattaché ; la molette, le Spread (Shift : le
  Power) ; clic gauche, posé / levé avec Attack et Release ; clic droit, immédiatement.
- La surface XY : un glissé règle W et H ; avec Shift, le Spread.
- Les numéros : un glissé de l'un sur un autre les échange ; clic droit, le menu de la permutation.

## Les étapes

1. La matrice et les permutations : les modules Sound Brush A … D (vues 4 … 7, entrées SB1 … SB32), la matrice dessinée,
   A et B (affichage, échange, identité, hasard, inversion, bibliothèque nommée), la ligne 1 du pad, l'enregistrement
   `msf3`. Sans pinceau ni son.
2. Le pinceau : forme, W, H, Spread, Power, rotation, la surface XY, la souris ; les valeurs des cases animées par Attack
   et Release, à l'écran.
3. Le son : la prise du projecteur, la publication creuse, Law, Volume ; les vues Space montrent le résultat.
4. Les trajectoires, Record, Simulate, les modulateurs, vérifiés sur les vues Sound Brush.
5. Les settings `SoundBrush n …`, les exports, le dépôt d'un fichier, le chapitre du manuel d'Espaces, les tests Ex-30xx.
