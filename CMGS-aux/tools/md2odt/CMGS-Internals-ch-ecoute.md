---
title: "CMGS — fragment point d'écoute"
lang: fr-FR
---

# Le point d'écoute d'Espaces (projet)

*Conception du 5 décembre 2026, à la demande de l'auteur : donner à Espaces des sorties qui font entendre l'installation
depuis un point de la salle, pour composer chez soi sans l'acousmonium. Trois sorties sont attendues : binaurale (une
tête placée dans la salle, pour le casque), stéréophonique (deux microphones placés) et ambisonique (un microphone
ambisonique d'ordre 1, 2 ou plus). L'auteur tient à ce que la tête et les microphones soient non seulement placés, mais
déplacés, même si un déplacement devait coûter quelques secondes de calcul. Rien n'est encore réalisé. Ces sorties
forment le bloc 4 du schéma d'Espaces (dessinées « en développement ») et sont citées dans l'argumentaire du projet
LADS. Choix de l'auteur à la relecture (5 décembre 2026) : les modules s'appellent Listener ; l'utilisateur entre les
dimensions de la salle où le matériel sera installé (trois valeurs) ; un mot-clé à part, basspos, pour les caissons de
basse, en vue d'intégrer peut-être à Espaces les fonctions de MCBM ; les licences des HRTF vérifiées et leur collecte
commencée ; la latence de la convolution n'est pas déclarée à REAPER.*

## Principe

Espaces connaît la place de chaque haut-parleur : la déclaration `hppos` donne leurs positions et, avec `size` (ou
`frame Metres`), les dimensions réelles de la salle. Le point d'écoute traite donc les haut-parleurs comme des **sources
virtuelles** : chaque sortie d'Espaces (le signal que reçoit le haut-parleur, après les réverbérations et les modules
Limiter) est entendue depuis le point d'écoute, comme dans la salle.

Pour chaque couple (haut-parleur *k*, récepteur *r*), le moteur calcule :

- **un retard** : la distance divisée par la vitesse du son (343 m/s). C'est l'essentiel du réalisme : un auditeur
  décentré entend d'abord les haut-parleurs proches, et l'effet de précédence place l'image de leur côté. Se déplacer
  dans l'acousmonium change ainsi ce que l'on entend, comme dans la salle ;
- **un gain** : 1/distance (avec une distance minimale, 0,5 m par défaut, pour qu'un haut-parleur frôlé ne sature pas),
  multiplié par la directivité du récepteur ;
- **un filtre**, s'il y a lieu : l'ombre de la tête pour une oreille, l'absorption de l'air pour les grandes distances
  (un passe-bas d'un pôle).

Les sorties ne diffèrent que par la nature de leurs récepteurs :

| Sortie | Récepteurs | Ce que le moteur calcule |
|-----------------------|---------------------------------|----------------------------------------------|
| Stéréo | deux microphones (ou plus), chacun avec sa position, son orientation et sa directivité | un retard, un gain par haut-parleur et par microphone |
| Binaurale paramétrique | les deux oreilles d'une tête sphérique | un retard, un gain et l'ombre de la tête par haut-parleur et par oreille |
| Ambisonique | un seul point | un retard par haut-parleur, puis les (N+1)² gains de sa direction (ordre N) |
| Binaurale HRTF | l'ambisonique d'ordre 3 | puis un filtre par canal ambisonique, vers les deux oreilles |

## Le moteur

**Une ligne à retard par haut-parleur.** Chaque sortie d'Espaces écrit son signal dans une ligne circulaire ; tous les
récepteurs y lisent, chacun à son retard. La longueur se déduit de la plus grande distance possible (deux fois la
diagonale de la salle, arrondie à une puissance de 2) : pour l'Acousmonef (8,9 × 12,5 m), 4096 échantillons à 48 kHz
(85 ms) suffisent, soit 0,5 MW pour 128 haut-parleurs (1 MW à 96 kHz).

**Les lectures.** Un retard fractionnaire est lu par interpolation d'Hermite à 4 points : l'interpolation linéaire,
pour un retard fixe, est un filtre passe-bas qui varie d'un haut-parleur à l'autre. Le réglage de qualité (chapitre
précédent) pourra revenir à l'interpolation linéaire en mode temps réel.

**Les threads.** @gfx calcule les positions (celles du point d'écoute, et celles des haut-parleurs ramenées en mètres) ;
@block, à chaque bloc, calcule les cibles (retards, gains, coefficients de filtre) quand le point d'écoute a bougé ;
@sample fait glisser chaque valeur vers sa cible et lit les lignes. Comme pour les projecteurs spatiaux, @gfx publie vers
@block par un double tampon.

**Le mouvement est en temps réel.** Retards et gains ne coûtent presque rien à recalculer : le point d'écoute peut
bouger continûment, sans les « quelques secondes de calcul » que l'auteur acceptait.

- **Un déplacement continu** fait glisser les retards : on entend l'effet Doppler naturel d'un auditeur qui marche
  (0,4 % de hauteur à 1,5 m/s), ce qui est juste.
- **Un saut** (une nouvelle position tapée, un preset) passe par un fondu enchaîné de 50 ms entre deux jeux de lectures,
  l'ancien et le nouveau, plutôt que par un glissement qui ferait un « glissando » de tous les haut-parleurs.
- **Une rotation de la tête** ne change que les directions : en ambisonique comme en binaural, chaque haut-parleur est
  encodé directement dans le repère de la tête, et il suffit de recalculer ses gains. Aucune matrice de rotation des
  harmoniques sphériques n'est nécessaire.

**Le placement et les trajectoires.** Le point d'écoute se place et se déplace comme la source d'un projecteur spatial
(Espaces-Spatial) : position, Yaw / Pitch / Roll, trajectoires A et B, vitesse, dynamique, et le repère Frame (pièce, ou
trajectoire : la tête regarde alors dans le sens de la marche). Le code du mouvement (sp_Motion, sp_Place) est repris
plutôt que réécrit. Une promenade dans l'acousmonium devient une trajectoire de la bibliothèque.

**Les axes** sont ceux d'Espaces : x vers la droite, y vers l'avant (la scène), z vers le haut ; un point d'écoute sans
orientation regarde vers +y. En mètres, l'oreille d'un auditeur assis est à 1,2 m du sol.

**Les dimensions de la salle.** Le point d'écoute a besoin des dimensions réelles de la salle où le matériel sera
installé : trois valeurs, la largeur (x), la profondeur (y) et la hauteur (z), en mètres ; la salle reste un
parallélépipède. Ce sont celles de `hppos size` : l'utilisateur les entre dans la configuration, ou dans la cellule
Room des modules Listener (trois valeurs tapées), qui les écrit dans la disposition des haut-parleurs ; elles sont
alors sauvées avec le projet et réécrites par les exports, comme si elles avaient été déclarées. Les positions écrites
dans un cadre (`frame -1 1`, ou la règle d'origine) sont ramenées à ces dimensions ; avec `frame Metres`, elles y sont
déjà. Tant que la salle n'a pas de dimensions, la cellule Room a le rôle Alerte et la ligne d'état le dit ; le point
d'écoute calcule alors dans un cube de 10 m, pour que l'on entende quelque chose.

## Les sorties

### Stéréo : deux microphones

Chaque microphone a une position, une orientation (lacet et site) et une directivité : le gain vers un haut-parleur
vaut a + (1 − a)·cos ψ, où ψ est l'angle entre l'axe du microphone et la direction du haut-parleur. a = 1 : omni ;
0,5 : cardioïde ; 0,37 : supercardioïde ; 0,25 : hypercardioïde ; 0 : figure 8.

Un menu propose les couples classiques, que l'on règle ensuite librement :

| Couple | Microphones | Écartement | Angle |
|-----------|-----------------------|------------|----------|
| AB | 2 omnis | 40 à 60 cm | parallèles |
| XY | 2 cardioïdes coïncidents | 0 | ± 45° |
| ORTF | 2 cardioïdes | 17 cm | ± 55° |
| NOS | 2 cardioïdes | 30 cm | ± 45° |
| Blumlein | 2 figures 8 coïncidentes | 0 | ± 45° |
| MS | une cardioïde vers l'avant, une figure 8 latérale | 0 | décodés en gauche / droite, largeur réglable |
| Mono | un seul microphone (omni, directivité réglable) vers l'avant | 0 | le même signal sur les deux canaux |

Le moteur accepte N récepteurs : le même module pourra plus tard faire un arbre Decca (3 microphones) ou une prise
surround (5 microphones). Pour beaucoup plus tard (demande de l'auteur, 2026-12-07) : le placement libre des deux
microphones, chacun avec sa position et son orientation (six valeurs de plus par point d'écoute), au lieu d'un couple
défini par un écartement et un angle autour de la tête.

### Binaurale paramétrique : une tête sphérique

Sans aucune donnée à charger, une tête sphérique de rayon *a* (8,75 cm par défaut, réglable) donne les deux indices
principaux de la latéralisation :

- **la différence de temps entre les oreilles** : chaque oreille est un récepteur placé à ± *a* sur l'axe des oreilles,
  et le chemin autour de la tête suit la formule de Woodworth, (a / c)·(θ + sin θ) ;
- **l'ombre de la tête** : un filtre d'un pôle et d'un zéro (le modèle de Brown et Duda, 1998), dont la pente des aigus
  dépend de l'angle entre l'oreille et le haut-parleur.

Le modèle de Brown et Duda ajoute, en option, des échos du pavillon de l'oreille qui donnent un peu d'élévation. Cette
sortie localise bien à gauche et à droite, moins bien devant ou derrière et en hauteur ; elle est légère (deux lectures
et deux filtres par haut-parleur) et sans question de licence.

### Ambisonique

Le point d'écoute est un microphone ambisonique : chaque haut-parleur, retardé et atténué selon sa distance, est encodé
dans sa direction, vue du point d'écoute. Format AmbiX (ordre des canaux ACN, normalisation SN3D), celui des outils
courants (IEM Plug-in Suite, Ambisonic Toolkit) ; ordres 1 (4 canaux), 2 (9), 3 (16), et jusqu'à 7 (64 canaux) tant que
la piste en a assez. Le rendu ambisonique se décode ensuite ailleurs : sur un autre dispositif de haut-parleurs, ou au
casque.

### Binaurale par HRTF

Pour un rendu au casque plus réaliste (l'avant, l'arrière, la hauteur), la sortie binaurale passe par l'ambisonique
d'ordre 3 puis par des filtres mesurés sur une tête réelle (une HRTF) :

- **les filtres sont calculés hors ligne** par un outil Python (CMGS-aux/tools/hrtf), par la méthode MagLS (Schörkhuber,
  Zaunschirm et Höldrich, 2018), à partir d'un jeu de HRTF libre (ci-dessous). Ils sont rangés dans CMGS-data, en
  fichiers WAV (un par tête et par fréquence d'échantillonnage, quelques centaines de Ko), qu'Espaces lit avec
  file_open ;
- **16 filtres seulement** : la tête étant symétrique, l'oreille droite reçoit les mêmes convolutions que la gauche, au
  signe près des harmoniques impaires en y ;
- **la convolution se fait par FFT** (fft_real, convolve_c de JSFX), par partitions : c'est la première convolution de
  CMGS. Elle ajoute une latence d'une partition (256 échantillons, 5 ms à 48 kHz), sans gêne pour l'écoute. Elle
  n'est pas déclarée à REAPER (pdc_delay) : la compensation n'apporterait rien, même quand on écoute à la fois dans la
  salle et au casque ;
- **la rotation de la tête reste libre** : elle change l'encodage des haut-parleurs, pas les filtres ;
- **plusieurs têtes** : un menu Head choisit les filtres ; une tête qui convient à un auditeur ne convient pas
  forcément à un autre.

**Les jeux de HRTF.** Le critère est une licence compatible avec une distribution permissive de CMGS : usage libre,
attribution acceptée, sans « share-alike » (qui imposerait sa licence aux filtres dérivés). Licences vérifiées le
5 décembre 2026 ; la collecte est dans ~/CMGS-FULL/CMGS-HRTF, hors des dépôts git (sa fiche README.md donne les sources
et les citations) :

| Jeu | Têtes | Licence | État |
|-----------------------|-----------------------------------|----------------|------------|
| SADIE II (York), D1 et D2 | Neumann KU 100 et KEMAR (mannequins) ; 44,1, 48 et 96 kHz | Apache 2.0 | collecté |
| TH Köln, champ lointain | KU 100, grille de Lebedev de 2702 points, idéale pour l'ambisonique ; 48 kHz | CC BY 3.0 | collecté |
| MIT KEMAR (1994) | KEMAR, 710 directions ; 44,1 kHz | sans restriction, citer les auteurs | collecté |
| SADIE II, H3 … H20 | 18 personnes réelles | Apache 2.0 | à collecter |
| HUTUBS (TU Berlin) | 96 personnes | CC BY 4.0 | candidat |
| TH Köln, champ proche | KU 100 à plusieurs distances | CC BY 4.0 | candidat |
| SONICOM (Imperial College) | plus de 200 personnes | MIT (à confirmer) | candidat |
| ARI (Vienne) | plus de 100 personnes | CC BY-SA 3.0 | écarté |

La première tête proposée serait le KU 100 de TH Köln (la grille de 2702 points donne les meilleurs filtres
ambisoniques), puis le KEMAR de SADIE II et quelques têtes réelles, à choisir à l'écoute. Le manuel d'Espaces citera
chaque jeu utilisé, comme le demandent les licences.

## Où vont les canaux

Le point d'écoute écrit ses canaux (2, ou (N+1)² en ambisonique) à partir d'un **premier canal** choisi, selon un
**mode** :

- **Replace** : les canaux du point d'écoute remplacent les sorties, les haut-parleurs se taisent. C'est le mode « à
  la maison » : la piste d'Espaces sort en stéréo ou en binaural sur les canaux 1 et 2, ou en ambisonique sur 1 à 16 ;
- **Add** : les canaux sont écrits après le dernier haut-parleur utilisé (par exemple 81-82 pour l'Acousmonef), pour
  rendre en même temps l'installation et son écoute, ou pour écouter au casque pendant un concert.

Le point d'écoute lit les sorties après les modules Limiter : il entend ce que jouent vraiment les haut-parleurs. Les
canaux doivent rester dans ceux de la piste (128 au plus) ; sinon, une erreur le dit.

## Les modules Listener A à D

Quatre points d'écoute au plus, chacun sa sortie : par exemple un binaural pour le casque et un ambisonique pour le
rendu, ou deux couples de microphones à comparer. Un module Listener A … D (sous-menu Space, ou Effects) montre un pad,
une ligne d'état (le coût, les canaux écrits, la salle utilisée) et les réglages en potentiomètres (la rubrique GUI) :

- **la sortie** : Off, Stereo, Binaural, Ambisonic (ordre), Binaural HRTF ; le premier canal ; Replace / Add ; le
  niveau ; Mute ;
- **la position** X, Y, Z (en mètres), **l'orientation** Yaw, Pitch, Roll ; **la salle** : Room, ses trois dimensions ;
- **la tête** : son rayon, ou ses filtres (Head) ; **les microphones** : le couple (menu), l'écartement, l'angle, la directivité ;
- **la propagation** : les retards (Real, ou Aligned : sans retard, pour comparer avec une salle alignée), la loi de
  distance (1/d, ou aucune), la distance minimale, l'absorption de l'air ;
- **le mouvement** : les trajectoires, la vitesse et le repère, comme dans les vues Space.

**Dans les vues 3D.** Les vues Space A … D et la boîte des haut-parleurs de l'écran Live dessinent chaque point
d'écoute actif : une tête (une boule de sa couleur, sa lettre, un nez vers l'avant, deux oreilles ; grise s'il est muet)
et, en stéréo, les axes de ses microphones (gauche en rouge, droite en vert ; MS : le milieu et le côté), agrandis pour
être vus. On saisit la tête à la souris : glissée, elle suit l'écran ; Cmd + glissé vertical, en profondeur ; Alt +
glissé horizontal, elle tourne (le lacet). La position reste dans ses limites : la salle, ou (la cellule Limits, la clé
`outside 0|1|2|4`, demande de l'auteur du 7 décembre 2026) la salle et 1, 2 ou 4 salles de plus au-delà de chaque mur :
de forts effets Doppler. Les lignes de retard (65 536 échantillons au plus, 1,37 s à 48 kHz : un trajet de 467 m ; 8 MW)
s'allongent quand il le faut ; un changement de longueur les vide (une brève coupure).

**Demandes de l'auteur du 7 décembre 2026.** La tête et les microphones sont dessinés plus gros (traits de 2 pixels). Dans
une vue Space : `z` garde les têtes dans leur plan horizontal (Alt + glissé ne change pas z ; Shift + Alt + glissé vertical monte ou
descend le plan) ; Shift + `z` ramène la tête à la position standard (le centre de la salle, à mi-hauteur, tournée vers
+y, angles nuls) ; `?` montre une aide brève de la souris et des touches, selon le mode de la souris
et Frame, à droite, puis à gauche, puis la cache. Le couple **Mono** : un seul
microphone vers l'avant, le même signal sur les deux canaux ; `i` et Shift + `i` passent au couple suivant, précédent.
Les flèches déplacent la salle dans la vue d'un cinquantième (Home : au milieu ; End : la distance 1), et l'aide la pousse de côté. Autour de la tête, le
**diagramme polaire** de chaque microphone (a + (1 - a) cos θ dans son plan horizontal : un cercle pour l'omni, un
cœur pour la cardioïde, deux lobes pour la figure 8, le lobe arrière, de polarité inverse, plus sombre). L'écartement des microphones espacés est dessiné à l'échelle de
la tête (un mince segment qui la traverse, les bases des microphones à ses bouts) ; le nom du couple porte une étoile
(« ORTF* ») quand l'écartement, l'angle, la directivité ou la largeur diffèrent de ses valeurs standard. **La largeur**
(Width) de l'image stéréo vaut pour tous les couples : G = g (1 + w) / 2 + d (1 - w) / 2, D = g (1 - w) / 2 + d (1 + w) / 2
(0 : mono, 1 : la prise telle quelle, 2 : élargie) ; pour MS, c'est le gain du côté dans son décodage ; deux microphones
espacés alimentent chacun les deux canaux (l'interpolation de la ligne reste commune).

**Les quatre modes de la souris des vues Space** (demande de l'auteur du 7 décembre 2026 : Shift, Cmd ou Alt + glissé
ne faisaient rien quand le glissé partait près de la tête, qui le prenait quels que soient les modificateurs). Le mode
dit ce que les glissés avec Shift, Cmd ou Alt déplacent, et ce que montre la ligne 3 du pad (la cellule Mouse à gauche,
Reset à droite) ; `<`, ou la cellule Mouse, passe au suivant :

| Mode | Ce qui bouge | Ligne 3 |
|---|---|---|
| Path | tout le chemin des trajectoires A … D | X Y Z, taille, rotation, inclinaison, Room |
| Traj. A … D | le placement d'une trajectoire dans le chemin | X Y Z, taille, 3 inclinaisons |
| Sources | leur groupe autour du point mobile | Frame, Spread, Size, Yaw, Pitch, Roll |
| Head A … D | un point d'écoute, dans la salle | X Y Z (m), yaw, pitch, roll, Plane |

Les mêmes gestes partout : Alt déplace dans le plan de l'écran, Shift + Alt en profondeur, Shift change la taille, Cmd
tourne, Cmd + Alt tourne dans le plan de l'écran ; le glissé seul reste l'orbite de la caméra, Cmd + Shift le mix. La
vitesse ne se règle plus à la souris (la cellule Anim). Une tête se choisit d'un clic (un anneau doré) ou par le menu de
Mouse. La tête reste dans le repère de la salle : elle est commune à tous les projecteurs. Le mode de chaque vue est
sauvé avec le projet.

**Ce que montre la vue** (étape 2, 7 décembre 2026). Ce que la souris déplace est dessiné en or : le chemin en mode Path,
la trajectoire placée en mode Traj., les sources et leur centre en mode Sources ; en mode Head, la tête choisie garde son
anneau doré. Le reste est estompé (les haut-parleurs jamais). Le sous-menu Show du menu de la vue (clic droit) choisit,
pour chaque vue : le chemin (`x`), les trajectoires A … D de la chaîne, chacune placée, dessinées en trait fin orange
(Shift + `x` ; pendant un placement : les autres trajectoires, et le chemin en rouge fin si `x`), les sources, les têtes
des auditeurs (cachées, elles ne se prennent plus à la souris), et l'estompage. Ces choix sont sauvés avec le projet
(l'enregistrement `s3dm`, qui suit `s3dl` : les options de chaque vue). Dans le code : `s3d_tgtHL` (mis par Espaces
autour du dessin de la vue), `s3d_dim`, les bits `s3d_oTrjAll`, `s3d_oHideHd`, `s3d_oNoDim` (mSL_ui_Space3D) ; les
trajectoires fines `s3d_gtA` / `s3d_gtNb`, calculées par `sx_Ghost` dans `sx_Show`.

**L'anneau des positions d'écoute**, pour comparer vite plusieurs écoutes : 16 positions au plus, partagées par les
points d'écoute, sauvées avec le projet. Une position garde la place, l'orientation, les microphones (couple,
écartement, angle, directivité, largeur) et les limites. Dans une vue Space : `p` note la position du point d'écoute
déplacé en dernier (sinon le premier actif), `j` et Shift + `j` rappellent la suivante et la précédente, Backspace retire
celle rappelée ; dans le module Listener : la cellule Note, et la cellule Ring (clic : la suivante, Shift : la
précédente, clic droit : un menu avec chaque position, Remplacer, Retirer, Vider).

**Les niveaux montrés par une vue Space** (demande de l'auteur, 5 décembre 2026). Les halos des haut-parleurs montraient
la sortie finale : un point d'écoute en Replace sur 1-2 ne laissait voir que ces deux canaux. Chaque vue choisit
maintenant l'endroit du chemin où elle mesure (menu Options, « Levels shown », touche e, Shift + e pour revenir ; sauvé avec
le projet) :

- le projecteur de la vue seul (sa part des sorties, avant les réverbérations) ;
- tous les projecteurs (avant les réverbérations) ;
- après les réverbérations et les limiteurs : ce qu'entendent les points d'écoute, l'endroit où l'on veut les déplacer ;
- les sorties (après les points d'écoute), comme avant.

Une mesure n'est faite par @sample que si une vue la demande (une crête par canal, puis la même puissance que les
sorties toutes les 40 ms). Un texte dans la vue rappelle le choix, sauf pour les sorties.

**Sauvé** avec le projet (un enregistrement 'lsn1' à la fin de @serialize) et dans les presets de session.

**mSL** : des settings `Listener A … End`, comme ceux des réverbérations (A à D, ou 1 à 4), exportés et relus
(l'action Export, ou Settings -> log, du module) :

```
settings(data(
Listener A  output Stereo  channel Auto  mode Replace  level 0  mute Off
    at 4.45 6.25 1.2  yaw 0  pitch 0  roll 0
    pair ORTF  spacing 0.17  angle 55  directivity 0.5  width 1
    delays Real  gain Distance  mindist 0.5  outside Off  room 8.9 12.5 4.5
End
));
```

La paire (pair) s'applique d'abord, les valeurs données ensuite la corrigent ; room donne la taille de la salle (hppos
size), pour tous les points d'écoute. Erreurs 2520 (le point d'écoute), 2521 (une valeur hors de sa plage), 2522 (un
mot hors de la liste de sa clé), 2523 (l'export).

Les entrées de modulation (les modulateurs M1 … M16, les courbes) agissent sur X, Y, Z, Yaw et le niveau.

## Les haut-parleurs particuliers

- **Les caissons de basse** n'ont pas de direction audible : ils sont entendus avec le retard de leur distance, mais
  sans ombre de tête, et encodés seulement dans le canal omnidirectionnel en ambisonique. Ils sont déclarés à part, par
  un nouveau mot-clé de la configuration, `basspos`, de la même forme que hppos :

  ```
  basspos 81 < 0.5 0.5 0, 82 < 8.4 0.5 0, 83 < 0.5 12 0, 84 < 8.4 12 0 ;
  ```

  (la sortie de chaque caisson et sa position, dans le cadre de hppos). Un caisson n'est pas un haut-parleur de hppos :
  les lois des projecteurs spatiaux l'ignorent, les vues 3D le dessinent à part (un cube au sol), la boîte Live aussi.
- **Les fonctions de MCBM** (la gestion des basses : les filtres de Linkwitz-Riley, l'envoi des graves des
  haut-parleurs vers les caissons) pourraient entrer un jour dans Espaces : basspos en serait le lieu (la fréquence
  de coupure, l'ordre, les haut-parleurs qui envoient leurs graves à chaque caisson). C'est un projet à part ; le point
  d'écoute, placé après, entendrait alors les caissons tels qu'ils sont réellement nourris.
- **Les haut-parleurs Off** (hppos) restent entendus : Off ne concerne que les lois des projecteurs spatiaux, et un
  haut-parleur Off peut recevoir le routage direct des diffusions. Seules les sorties sans position sont ignorées
  (signalées par la ligne d'état).
- **La directivité et la couleur des haut-parleurs** (un acousmonium mêle des haut-parleurs très différents, tournés
  dans tous les sens) : une orientation et une directivité par haut-parleur, et un filtre de couleur. C'est une option
  pour plus tard, mais elle fait le caractère d'un acousmonium.

## La salle

Sans acoustique, le rendu est celui d'une salle anéchoïque : nette, mais sèche, et au casque le son reste « dans la
tête ». Trois moyens, du plus simple au plus coûteux :

1. **Les réverbérations A … D d'Espaces** : elles passent déjà par les haut-parleurs, donc par le point d'écoute ;
2. **une réverbération propre au point d'écoute** : une des réverbérations A … D, nourrie par les canaux du point
   d'écoute plutôt que par les projecteurs ;
3. **les premières réflexions** de la salle : des sources images d'ordre 1 sur les six parois du cube (dont la taille
   est connue par `hppos size`), avec un coefficient d'absorption. Chaque haut-parleur en ajoute six : c'est sept fois
   le coût de l'encodage, à réserver au rendu (le réglage de qualité) ou à l'ordre 1.

## Le coût

Ordres de grandeur, par échantillon, pour 80 haut-parleurs (à mesurer par le module Global, comme les réverbérations) :

| Sortie | Lectures interpolées | Autres opérations |
|----------------------|--------------|------------------------------------------------|
| Stéréo | 160 | 160 gains |
| Binaurale paramétrique | 160 | 160 filtres d'un pôle |
| Ambisonique d'ordre 3 | 80 | 1280 gains (16 par haut-parleur) |
| Binaurale HRTF | 80 | 1280 gains, puis 16 convolutions par FFT (par bloc) |

L'écriture des lignes à retard (une par haut-parleur) s'y ajoute, une fois pour tous les points d'écoute.

## Les étapes proposées

*Avancement : l'étape 1 est écrite le 5 décembre 2026 (Espaces-Listener : le moteur, la sortie stéréo, les modules
Listener A … D dans un sous-menu Listener, la cellule Room, l'enregistrement 'lsn1', les settings Listener et leur
export, le dessin et le glisser des têtes dans les vues Space et la boîte des haut-parleurs ; le test Ex-3017 passe).
Le glissement des retards et des gains se fait par rampes d'environ 30 ms : le fondu des sauts reste pour l'étape 4.*

1. **Le moteur, la sortie stéréo et le placement** : les lignes à retard, les récepteurs, le module Listener A … D,
   Replace / Add, le dessin et le déplacement dans les vues Space, l'enregistrement 'lsn1', les settings Listener et
   leur export, des tests Ex-30xx.
2. **La sortie binaurale paramétrique** (tête sphérique, Woodworth, Brown et Duda).
3. **La sortie ambisonique** (AmbiX, ordres 1 à 7).
4. **Le mouvement** : les trajectoires, les entrées de modulation, le fondu des sauts.
5. **La sortie binaurale par HRTF** : l'outil Python (un environnement virtuel avec numpy et h5py, pour lire les
   fichiers SOFA), les filtres des têtes choisies dans CMGS-data, la convolution par FFT, le menu Head.
6. **Les options** : les caissons (basspos), la salle (réverbération propre, premières réflexions), la directivité des
   haut-parleurs ; le manuel d'Espaces (un chapitre « Le point d'écoute ») ; le schéma d'Espaces (le bloc 4 dessiné en
   trait plein).

## Questions ouvertes

- Le sous-menu des modules Listener A … D : un sous-menu Listener pour l'instant (comme Reverb) ; Space, Effects ?
- basspos : les numéros de sortie suffisent-ils, ou faut-il aussi nommer les caissons (LFE 1 … 4, comme MCBM) ?
- Les têtes livrées avec CMGS : combien, et lesquelles, après écoute.
