---
title: "Espaces — chapitre Les réverbérations"
lang: fr-FR
---

# Les réverbérations

## Le principe

Espaces a quatre réverbérations partagées, A, B, C et D. Chaque projecteur a un niveau direct (le dry) et un envoi vers
chacune d'elles : il peut alimenter plusieurs réverbérations, chacune à son propre dosage, et plusieurs projecteurs
partagent la même réverbération, chacun plus ou moins réverbéré. Une réverbération renvoie seulement le son réverbéré
sur les sorties, à son niveau de retour (Return). Un projecteur dont le dry est à 0 dB, et qui n'envoie vers aucune
réverbération, joue comme avant, sans aucun coût ; un projecteur dont le dry est Off et qui envoie vers une seule
réverbération en fait un insert.

Le moteur est celui de la Reverb d'Interstys (voir son manuel) : un pré-retard, huit premières réflexions par canal, des
diffuseurs en série, puis un réseau de lignes à retard bouclées. Ses réglages, ses modes de traîne (Normal, Gate, Swell)
et ses boucles (Decay, Freeze, Grow) sont les mêmes, et ses recettes d'Interstys sont devenues les presets d'Espaces.

Les canaux d'une réverbération sont les sorties utilisées par Espaces, au plus son réglage Channels. Au-delà, les sorties
se partagent ses canaux : la sortie o entre dans le canal o modulo Channels, et en ressort mêlée à un autre canal (un
mélange décorrélé, dont le signe alterne d'un repli au suivant) ; chaque haut-parleur garde ainsi une traîne différente.
Une réverbération qui ne reçoit plus de son s'endort quand sa traîne est passée sous −120 dB pendant une seconde (elle ne
coûte plus rien), et se réveille au premier son qui lui est envoyé.

Les réglages, les niveaux des projecteurs et les entrées de modulation sont sauvés avec le projet. Les modules sont dans
le sous-menu Reverb du menu des panneaux : Reverb A à D.

## Les modules Reverb A à D

Chacun montre une réverbération : un pad, une ligne de texte (son coût, son état), puis ses réglages en curseurs ou en
potentiomètres (la rubrique GUI). Le pad a trois lignes de 8 cellules ; il se replie quand le module est étroit.

| Cellule  | Contenu                                                                                         | Souris                                                                      |
|------------|----------------------------------------------------------|----------------------------------------|
| 0        | Reverb A : On ou Off ; « asleep » quand elle dort, « no memory » quand sa mémoire manque        | gauche : On ↔ Off ; droit : menu                                            |
| 1        | le preset appliqué (« Preset : - » dès qu'un réglage a changé)                                  | gauche : le suivant (Shift : le précédent) ; droit : menu                   |
| 2        | la matrice : Householder, Hadamard, Ring ou Mesh                                                | gauche : la suivante (Shift : la précédente) ; droit : menu                 |
| 3        | la boucle : Decay, Freeze ou Grow                                                               | idem                                                                        |
| 4        | la traîne : Normal, Gate ou Swell                                                               | idem                                                                        |
| 5        | la répartition des retards : Geometric, Linear, Harmonic, Equal ou Random                       | idem                                                                        |
| 6        | les canaux : ceux qui tournent, le maximum réglé (Channels, 64 par défaut), le nombre de lignes | la règle Std : gauche la valeur suivante de la liste (Shift : la précédente), droit un menu, Cmd + glisser, Cmd + clic droit une valeur tapée, Cmd + Shift + clic le défaut |
| 7        | Actions                                                                                         | menu (voir plus bas)                                                        |
| 8 à 23   | l'envoi de chaque projecteur vers cette réverbération (P1 … P16), en dB ou Off                  | la règle Std (la liste Off, −40 … +12 dB ; le défaut : Off)                 |

Changer la matrice, la boucle, la traîne ou la répartition oublie le preset, comme un curseur (sauf Return). Changer
les canaux, la matrice, le nombre de lignes, Delay min ou Delay max, la taille, le pré-retard, le Wow ou le nombre
d'étages peut demander une zone de mémoire d'une autre taille : la réverbération repart alors du silence (sa traîne est
perdue). Les autres réglages s'appliquent sans coupure.

Le menu Actions :

| Entrée                                              | Effet                                                                                                         |
|----------------------------------------|------------------------------------------------------------------------------------------|
| (le titre)                                          | la mémoire de cette réverbération, et celle de toutes (40 MW en tout)                                         |
| Start again (silence)                               | la réverbération repart du silence                                                                            |
| Default settings                                    | les réglages par défaut (On / Off gardé)                                                                      |
| Copy the settings to ▷ Reverb …                     | ses réglages copiés vers une autre réverbération (son On / Off gardé)                                         |
| All the sends to Reverb A : off                     | les envois de tous les projecteurs vers elle, à Off                                                           |
| All the dry levels : 0 dB                           | le dry de tous les projecteurs à 0 dB                                                                         |
| Modulation inputs (Decay, Damping, Size)            | la ligne de ses entrées de modulation, sous le pad (voir plus bas)                                            |
| Settings -> log (mSL settings)                      | ses réglages, dans le journal, sous la forme des settings                                                     |
| Export (mSL settings)                               | les mêmes, écrits dans un fichier du dossier Data du projet (voir plus bas)                                   |

La ligne de texte donne la part d'un cœur du processeur que prend la réverbération : sa moyenne et son pic (le plus
haut de la dernière seconde), ses lignes et ses canaux. Au-delà de 60 % d'un cœur, elle prévient (« TOO HEAVY ») et le
journal le note : le reste d'Espaces prend sa part du même cœur, et au-delà d'environ 90 % du temps d'un bloc audio, le
son se casse. Voir « Le coût du calcul ».

## Les réglages

Les curseurs sont ceux de la Reverb d'Interstys (son manuel décrit leurs effets et leurs extrêmes), plus Return :

| Réglage                         | Plage               | Défaut    | Rôle                                                                     |
|------------------------|----------------|----------|--------------------------------------------------|
| Return                          | Off, −80 à +12 dB   | 0 dB      | le niveau de la réverbération sur les sorties                            |
| Decay (T60)                     | 0,01 à 1000 s       | 3 s       | la durée de la traîne (−60 dB)                                           |
| Damping                         | 1 à 24000 Hz        | 5000 Hz   | le passe-bas de la boucle                                                |
| High pass                       | 1 à 24000 Hz        | 40 Hz     | le passe-haut de la boucle                                               |
| Predelay                        | 0 à 2000 ms         | 20 ms     | le temps entre le son direct et la réverbération                         |
| Size                            | × 0,01 à × 100      | 1         | le facteur de tous les retards internes                                  |
| Early                           | 0 à 1               | 0,4       | le niveau des premières réflexions                                       |
| Diffuse                         | −0,99 à 0,99        | 0,7       | le coefficient des diffuseurs                                            |
| Stages                          | 0 à 8               | 4         | le nombre d'étages des diffuseurs                                        |
| Density                         | −0,99 à 0,99        | 0,5       | le passe-tout de chaque ligne                                            |
| Bass                            | × 0,1 à × 10        | 1         | la durée des graves, relative à Decay                                    |
| Delay min, Delay max            | 0,02 à 20000 ms     | 25, 90 ms | les retards des lignes (à la taille 1)                                   |
| Lines                           | 1 à 128             | 16        | le nombre minimal de lignes (Hadamard : la puissance de 2 au-dessus, et au moins les canaux) |
| Diffusion                       | −2 à 2              | 1         | le mélange de la matrice (Householder, Ring, Mesh)                       |
| Wow, Wow rate, Wow spread       | 0 à 2000 ms, 0,001 à 1000 Hz, 0 à 1 | 0,3 ms, 0,2 Hz, 0,25 | la modulation des retards                    |
| Glide                           | 0 à 10 s            | 0,05 s    | le glissement des retards, du pré-retard et de la taille                 |
| Tail time, Threshold            | 10 à 10000 ms, −80 à 0 dB | 300 ms, −30 dB | Gate et Swell : la durée, le seuil                           |
| Seed                            | 0 à 999             | 0         | la graine des retards et des premières réflexions                        |

La matrice Mesh fait tourner les échos entre chaque ligne et les lignes des haut-parleurs les plus proches dans l'espace
(les positions des haut-parleurs du projet : voir hppos) ; leur nombre (nearest, 3 par défaut) se règle dans les
settings. Le son direct n'est jamais dans la réverbération : il passe par le dry des projecteurs.

## Les presets

La cellule 1 applique un preset : tous les réglages (sauf On / Off et Channels), dont Return. Ce sont les recettes
Reverb-… d'Interstys ; Spirale est le dernier, pour que les numéros des autres, sauvés dans les projets, ne changent pas.

| Preset      | Decay | Size | Predelay | Damping | Bass | Early | Return | Particularité                                     |
|-----------|-------|------|---------|---------|------|-------|--------|------------------------------------|
| Salle       | 2,2 s | 1    | 25 ms    | 6000 Hz | 1,3  | 0,5   | −6 dB  | une salle de concert, naturelle, large et chaude   |
| Cathedrale  | 9 s   | 3    | 60 ms    | 3500 Hz | 1,8  | 0,3   | −4 dB  | 32 lignes, Wow 0,5 ms : une nef immense et sombre  |
| Boite       | 4 s   | 1,5  | 5 ms     | 9000 Hz | 1    | 0,6   | −3 dB  | Gate, 250 ms, −30 dB : une boîte qui se referme    |
| Gel         | 300 s | 2    | 40 ms    | 4000 Hz | 2    | 0,2   | −8 dB  | 32 lignes, Wow 1 ms à 0,15 Hz : un espace gelé ; Freeze à la main |
| Respire     | 5 s   | 2    | 0 ms     | 7000 Hz | 1    | 0     | −2 dB  | Swell, 900 ms, −35 dB : chaque son fait monter sa traîne |
| Nuage       | 20 s  | 8    | 300 ms   | 5000 Hz | 1,5  | 0     | −6 dB  | 64 lignes, 8 étages, Diffuse 0,95 : un espace sans murs |
| Spirale     | 6 s   | 1,5  | 20 ms    | 6000 Hz | 1    | 0     | −5 dB  | un LFO à 0,07 Hz sur Size : la taille respire, la traîne glisse comme une bande |

Spirale prend un bloc de modulation pour son LFO (sinus, 0,07 Hz, une octave de profondeur sur l'entrée Size) : celui
qui est déjà sur l'entrée Size s'il est un LFO, sinon le premier bloc libre de la réserve (B1 … B64) ; le journal dit
lequel, et la ligne des entrées de la réverbération s'affiche. En passant à un autre preset, le LFO est débranché de
l'entrée Size (le bloc reste un LFO, et Spirale le reprend si l'on y revient). Un preset ne change ni les entrées de
modulation, ni les niveaux des projecteurs.

## Le dry et les envois des projecteurs

Dans les modules Projector A à H, le menu de la cellule 0 (clic droit) montre ou cache deux lignes :

- **Reverbs (the dry, the sends to A … D)** : cinq cellules, « Dry 0.0 » puis « Rev A Off » … « Rev D Off » (la règle
  Std : gauche la valeur suivante de la liste, Shift la précédente, droit un menu, Cmd + glisser, Cmd + clic droit une
  valeur tapée, Cmd + Shift + clic le défaut, 0 dB pour le dry, Off pour un envoi) ; un envoi vers une réverbération
  éteinte est grisé ;
- **Modulation inputs of the reverbs (Dry, Send A … D)** : les entrées de modulation de ces cinq niveaux (voir plus
  bas).

Les lignes 2 et 3 du module Reverb donnent les mêmes envois, ceux de tous les projecteurs vers cette réverbération. Les
niveaux glissent en 20 ms environ : on peut les changer pendant le jeu sans clic.

## Les entrées de modulation

Comme les réglages des projecteurs et de leurs sources spatiales (voir « Les entrées de modulation des projecteurs »),
huit réglages des réverbérations ont une entrée de modulation, qui prend la sortie d'un bloc (B1 … B64) avec une
profondeur et une loi :

| Entrée                  | Où                                                    | Loi par défaut, profondeur par défaut                 |
|----------------------|----------------------------------------|----------------------------------------|
| Decay, Damping, Size    | le module Reverb (Actions ▷ Modulation inputs)        | Octaves, 1 (Size : 0,5)                               |
| Dry, Send A … D         | les modules Projector (menu de la cellule 0)          | Add, en dB, 6                                         |

La ligne a 10 cellules, deux par entrée : la source (gauche : le bloc suivant qui a un type, Shift : le précédent ; droit :
un menu, la source et la loi ; Cmd + Shift + clic : aucune), puis la profondeur (la règle Std ; droit : une liste de
valeurs). Une entrée active est verte et montre la valeur modulée, qui bouge (« Send A~B2 −9.4 ») ; le réglage lui-même
ne change pas. Un niveau Off reste Off, quelle que soit sa modulation. Les quatre dernières cellules de la ligne d'une
réverbération sont vides.

Moduler Size allonge et raccourcit tous les retards ensemble : la hauteur de la traîne glisse, comme une bande qui
ralentit puis accélère (Glide règle la douceur du glissement). Pour que les longs retards ne soient pas bornés, Espaces
prévoit des lignes deux, quatre ou huit fois plus longues selon l'ampleur de l'entrée (sa profondeur et sa loi) :
brancher ou débrancher l'entrée Size, ou faire passer sa profondeur d'un palier à l'autre, fait repartir la
réverbération du silence. Moduler un envoi fait respirer la réverbération d'un seul projecteur ; moduler le dry, son
son direct.

## Le coût du calcul

Une réverbération coûte selon ses lignes, ses canaux, ses étages et ses premières réflexions ; elle ne dépend pas du
nombre de projecteurs qui lui envoient du son. Espaces est calculé sur un seul cœur du processeur, avec les autres
plugins de sa piste : la part d'un cœur est la vraie limite, alors que le pourcentage du moniteur de REAPER porte sur
tous les cœurs (avec 8 cœurs, 12,5 % y font un cœur entier).

- **La ligne de texte de chaque module Reverb** donne sa part d'un cœur et son pic.
- **Le module Global** a une ligne CPU : les parts des entrées, des projecteurs, des réverbérations, des sorties et de
  @block, leur total et son pic. Son menu Actions (cellule 7) écrit cette trace dans le journal (CPU -> log), remet les
  pics à zéro (Reset the CPU peaks), ou mesure les réverbérations pendant 2 s (Profile the reverbs : les réglages,
  l'entrée, les lignes, la matrice, les écritures et sorties).

Quand le son se casse (des « RT Xruns » dans REAPER), il faut moins de lignes, de canaux ou d'étages. Au départ d'une
réverbération, Espaces fait d'abord travailler le processeur pendant quatre blocs : macOS ralentit un cœur peu chargé,
et une charge qui arrive d'un coup sur un cœur lent casserait le son.

## Les settings et l'export

Une réverbération s'écrit dans les settings, avec les niveaux des projecteurs vers elle et leurs entrées :

```
settings(data(
Reverb A  on On  preset Salle  return -6  channels 64  nearest 3
    matrix Hadamard  loop Decay  tailmode Normal  delays Geometric
    decay 2.2  damp 6000  hp 40  predelay 25  size 1  early 0.5  diffuse 0.7  stages 4  density 0.5  bass 1.3
    dmin 25  dmax 90  lines 16  diffusion 1  wow 0.3  rate 0.2  spread 0.25  glide 0.05  time 300  thresh -30  seed 0
    mod Size B3 depth 1
    send 1 -6  dry 1 0  mod Send 1 B2 depth 6
    send 2 Off  dry 2 -3
End
));
```

| Clé                                                 | Rôle                                                                                                          |
|----------------------------------------|------------------------------------------------------------------------------------------|
| Reverb X                                            | la réverbération : A, B, C, D (ou 1 à 4) ; les clés suivent dans n'importe quel ordre, jusqu'à End ou au premier mot qui n'en est pas une |
| on On, on Off                                       | allumée ou éteinte                                                                                            |
| preset P                                            | Salle, Cathedrale, Boite, Gel, Respire, Nuage ou Spirale ; appliqué en premier, les autres clés le corrigent  |
| return dB, channels n, nearest n                    | le retour (ou Off), les canaux (1 à 128), les lignes voisines de Mesh (1 à 8)                                 |
| matrix, loop, tailmode, delays                      | Householder, Hadamard, Ring, Mesh ; Decay, Freeze, Grow ; Normal, Gate, Swell ; Geometric, Linear, Harmonic, Equal, Random |
| decay, damp, hp, predelay, size, early, diffuse, stages, density, bass, dmin, dmax, lines, diffusion, wow, rate, spread, glide, time, thresh, seed | les réglages des curseurs, dans leurs plages (les noms des clés de la Reverb d'Interstys) |
| mod Decay, mod Damping, mod Size source [depth d] [law L] [uni On] | une entrée de la réverbération                                              |
| send p dB, dry p dB                                 | l'envoi du projecteur p (1 à 24) vers cette réverbération, son dry (commun à toutes) ; dB ou Off              |
| mod Send p, mod Dry p source [depth d] [law L] [uni On] | une entrée de l'envoi ou du dry du projecteur p                                                       |

Une source est B1 à B64 (ou 1 à 64), None ou Off ; L est Default, Add, Scale, Oct ou dB ; uni On rend l'entrée unipolaire
(de 0 à la profondeur). Les clés absentes laissent les réglages tels qu'ils sont ; une erreur n'applique rien (voir « Les
codes d'erreur »). Le journal résume ce qui est lu (« Reverb A : read from settings (48 keys, preset Salle) »).

Actions ▷ Export (mSL settings) du module Reverb écrit la réverbération sous cette forme dans le dossier Data du projet
(Reverb-A-esp-reverb-date.mSL) : tous ses réglages, ses entrées, l'envoi et le dry de chaque projecteur et leurs entrées.
On la recharge en déposant le fichier sur Espaces, ou dans un autre projet. Les blocs de modulation ne sont pas écrits
(les sources gardent leurs numéros : voir les Meta-Blocks et les métas). Actions ▷ Settings -> log écrit le même texte
dans le journal, pour le lire sans fichier.

## Quelques points de départ

| Envie                              | Réglages                                                                                          | Ce qu'on entend                                                     |
|----------------------------|--------------------------------------------|------------------------------------|
| Une salle partagée                 | Reverb A : Salle ; tous les projecteurs envoient −12 dB vers A, dry 0 dB                         | un même lieu pour tous les sons                                     |
| Proche et lointain                 | Reverb A : Salle ; Reverb B : Nuage ; un projecteur vers A, un autre vers B (dry −6 dB)          | deux plans de profondeur                                            |
| Un son qui s'éloigne               | un même LFO lent (0,05 Hz) sur le dry (profondeur 12) et sur l'envoi (profondeur −12)            | le son entre dans l'espace puis en sort                             |
| Un espace qui respire              | Spirale, ou un Random lent sur Size (Glide 2 s)                                                  | la traîne glisse vers le grave puis remonte                         |
| Une traîne qui s'assombrit         | un LFO très lent sur Damping (profondeur 2 octaves)                                              | la couleur de l'espace change lentement                             |
| Un insert                          | dry Off, envoi 0 dB vers une seule réverbération, Return 0 dB                                    | le projecteur ne s'entend plus que réverbéré                        |
| Un espace figé                     | Gel, puis la boucle Freeze après un son                                                          | une nappe immobile                                                  |

## Précautions

Le niveau. Un retour et des envois à +12 dB, une petite taille sans diffusion, une Decay très longue ou la boucle Grow
peuvent donner un niveau très fort : découvrir un réglage extrême à faible niveau, et garder un limiteur (module Limiter)
sur les sorties.

La mémoire. Les quatre réverbérations partagent 40 MW pour leurs lignes. Une réverbération qui n'en trouve pas assez le
signale (« no memory » dans la cellule 0, et dans le journal) et garde ses réglages précédents : moins de canaux, une
taille ou un pré-retard plus petits. Une instance d'Espaces chargée avec une ancienne version peut en avoir moins (le
journal le dit à l'ouverture) : retirer le plugin et le remettre, ou rouvrir le projet.

Le calcul. 128 lignes sur beaucoup de canaux prennent une grande part d'un cœur ; une taille modulée en permanence
(Spirale) coûte un peu plus, ses lignes glissant sans arrêt. Surveiller la ligne CPU, et réduire les lignes plutôt que
les canaux : à l'oreille, 64 et 128 lignes sont très proches.
