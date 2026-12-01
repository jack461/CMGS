---
title: "CMGS — fragment modulations, méta-algorithmes et réverbération"
lang: fr-FR
---

# Modulations, méta-algorithmes et réverbération (projet)

*Conception du 1er décembre 2026, à la demande de l'auteur : ajouter à Espaces des modulations venues d'Interstys (LFO,
Random, Math) et une réverbération (la Reverb d'Interstys) sur les projecteurs. Ses choix : les modulations agissent sur
les modulateurs des MetaSurfaces et des Sound Brushes, sur les réglages des projecteurs et sur les projecteurs
spatiaux ; les moteurs sont extraits d'Interstys dans des bibliothèques communes. Ses remarques à la lecture de la
première version : plusieurs projecteurs vers une même réverbération, chacun avec son dosage ; des « méta-algorithmes »,
blocs connectés produisant des sources de modulation, avec N réglages ajustables, des presets, un module utilisateur ou
une MetaSurface de presets ; à terme aussi dans Interstys (les Algorithm / Instance, plus simples à utiliser et à
ajuster) et peut-être dans le Game Master (les paramètres des lecteurs). Validée par l'auteur le 1er décembre 2026 (huit modules de blocs, le graphe d'une sortie sur demande) ; l'étape 1 est en cours.*

## Principe

Trois couches :

- des **blocs** de modulation (LFO, Random, Math), calculés une fois par bloc audio, dont les sorties pilotent des
  **entrées de modulation** : un réglage d'Espaces qui accepte une source (une courbe du module Curves, une sortie de
  bloc), avec une profondeur et une loi ;
- des **méta-algorithmes** : des blocs connectés entre eux, dont certains réglages sont fixés et N autres ajustables ;
  un **preset** est un jeu de N valeurs ; on les commande par un module utilisateur (N curseurs) ou par une MetaSurface où
  l'on dépose des presets. Un modulateur simple est un méta-algorithme d'un seul bloc ;
- des **réverbérations** partagées, vers lesquelles plusieurs projecteurs envoient leur son, chacun avec son dosage.

## Les blocs de modulation

### Le rythme

Dans Interstys, LFO, Random et Math sont des effets à la fréquence audio, sur plusieurs canaux. Ce qu'ils piloteraient
dans Espaces se calcule une fois par bloc audio (les projecteurs, `sliderevent` ; les sources spatiales, `sp_Block`) ou
à chaque passage de @gfx (les MetaSurfaces, les Sound Brushes, `ms_Frame`) : les blocs sont **calculés une fois par
bloc audio** (environ toutes les 10 ms), une valeur par sortie, à un coût négligeable. Leurs valeurs sont lues par @gfx
et par @block.

### Les types

| Type | Réglages | Sortie |
|------|----------------------|------------------------------|
| LFO | forme (Sine, Tri, Saw up, Saw down, Square, Curve n), fréquence (0,001 à 20 Hz, ou une période), phase, amplitude, offset | offset + amp × forme(phase) |
| Audio | l'entrée audio (une, ou la somme de plusieurs), la caractéristique et ses réglages (seuils, temps) | la valeur de la caractéristique |
| Random | mode (Step, Smooth, Walk), loi (Uniform, Gauss, Binary, Curve), fréquence et jitter de l'horloge, glide, paliers, pas de la marche, amplitude, offset ; un déclenchement (une entrée, optionnelle) | une valeur au hasard à chaque tic |
| Math | opération (Scale, Mul, Add, Sub, Min, Max, Abs, Env, Gate, Slew, Log, Exp), entrées A et B, valeur, attaque, release, amplitude, offset | offset + amp × op(A, B) |

Les entrées A et B d'un Math, le déclenchement d'un Random : la sortie d'un autre bloc, dont un bloc « Audio » (les
caractéristiques d'une entrée audio d'Espaces, ci-dessous) — un son peut piloter un pinceau ou un projecteur.

### Les caractéristiques des sources audio

Les entrées audio d'Espaces (chacune, ou la somme de plusieurs) peuvent alimenter un méta par leurs caractéristiques,
calculées dans @sample (les simples, à chaque échantillon) et publiées une fois par bloc. Une proposition, à choisir :

| Caractéristique | Ce qu'elle mesure | Coût | Usage typique |
|---------------|------------------------|--------|------------------------|
| Enveloppe | le niveau (crête ou RMS), avec attaque et release ; en dB ou linéaire | faible | le pinceau grossit, le volume suit |
| Attaque (onset) | une montée brusque du niveau : une impulsion, et le temps depuis la dernière | faible | déclencher un Random, faire avancer une trajectoire, poser le pinceau |
| Silence court | le niveau sous un seuil pendant plus de t1 (par exemple 0,2 s) : un état et sa durée | faible | geler un mouvement entre deux phrases |
| Silence long | sous le seuil pendant plus de t2 (par exemple 5 s) | faible | changer de preset, ramener une MetaSurface, éteindre une réverbération |
| Densité | le nombre d'attaques par seconde, lissé | faible | un rythme rapide accélère la rotation |
| Brillance | la part des aigus (le rapport des énergies de deux filtres, ou les passages par zéro) | faible | les sons clairs vont vers le haut de la salle |
| Bandes | l'énergie en grave, médium, aigu (trois filtres) | moyen | une bande par axe de la MetaSurface |
| Bruité / tonal | le taux de passages par zéro comparé à la brillance, ou la planéité spectrale | moyen | séparer les souffles des sons tenus |
| Dynamique | l'écart entre l'enveloppe lente et l'enveloppe rapide | faible | les sons percussifs ouvrent la diffusion |
| Hauteur | la fréquence fondamentale (autocorrélation) | élevé | les graves au centre, les aigus autour |
| Répartition | entre plusieurs entrées : la plus forte, le barycentre de leurs énergies, leur corrélation | faible à moyen | suivre la source qui parle, élargir quand les entrées divergent |

Chaque caractéristique est une sortie de bloc (un bloc « Audio » : l'entrée choisie, la caractéristique, ses réglages),
utilisable comme toute autre source, y compris comme déclenchement d'un Random.

### Les entrées de modulation

Une entrée a une source (aucune, une courbe, la sortie d'un bloc), une profondeur et une loi, comme dans Interstys
(`its_Mod_Law`) : Add (b + k d u), Scale (b (1 + d u)), Oct (b 2^(d u)), dB (b 10^(d u / 20)), la forme (Lin, Exp, Log,
Curve), la polarité, le bypass. Les entrées :

| Cible | Entrées | Où elles agissent |
|------|----------------------|------------------------------|
| Blocs | les réglages continus de chaque bloc (fréquence, amplitude, offset, valeur, glide…) : ce sont les **connexions** entre blocs | @block, avant le calcul du bloc |
| MetaSurface, Sound Brush | leurs 3 ou 7 modulateurs (rotation, vitesse, mix ; spread, power, volume, offset) : une courbe, comme aujourd'hui, ou une sortie de bloc | `ms_ModV` (@gfx) |
| Projecteur 1 … 24 | Volume (dB), Hyper (la position du Hyper Slider), Ambitus, Blur, Morph, l'envoi vers la réverbération | @block |
| Source spatiale | la vitesse de sa trajectoire, son placement (x, y, rotation, taille) | `sp_Block` (@block) |

Le choix de la source, comme pour les modulateurs des MetaSurfaces : le menu de l'entrée (Off, Curves, Curves module,
les sorties des méta-algorithmes, la loi). L'ordre de calcul des blocs suit leurs connexions (une boucle : la valeur du
bloc précédent, un bloc de retard).

### Le partage du code

Les calculs (formes du LFO ; horloge, lois et marche du Random ; opérations du Math ; lois des entrées) deviennent
`CMGS-libs/mSL_Modulators.jsfx-inc` (préfixe `mod_`), sur un petit bloc d'état (phase, horloge, valeur courante, états du
suiveur) avec les réglages en arguments, sans dépendre des blocs d'effets d'Interstys. Interstys l'appelle dans
`exec_fx` (LFO), `exec_random` et `exec_math`, pour chaque canal et chaque échantillon ; Espaces une fois par bloc et par
bloc de modulation. Les tests d'Interstys (Ex-1001 … Ex-1067) doivent rester corrects.

## Les méta-algorithmes

### Ce qu'est un méta-algorithme

Un méta-algorithme (« méta ») est :

- des **blocs** (LFO, Random, Math ; plus tard d'autres), chacun avec ses réglages ;
- des **connexions** : les sorties de blocs branchées sur les entrées de modulation d'autres blocs, avec leur profondeur
  et leur loi ;
- des **valeurs fixes** : les réglages que l'auteur du méta ne veut pas voir changer ;
- **N réglages ajustables** (des « paramètres », 1 à 16) : chacun a un nom, une plage, une échelle (linéaire,
  logarithmique, une liste de mots), une valeur par défaut, et une ou plusieurs **cibles**, avec une transformation (la
  plage du paramètre sur celle de la cible) : un paramètre peut en piloter plusieurs. Une cible est un réglage d'un bloc
  ou d'une connexion, mais aussi **un autre réglage d'Espaces** qui accepte une valeur : un réglage d'un projecteur, d'une
  MetaSurface ou d'une Sound Brush (son pinceau, son volume…), d'une réverbération, d'une source spatiale ;
- des **sorties** : une ou plusieurs sorties de blocs, nommées, qui deviennent des sources de modulation (« Houle.lent »,
  « Houle.vif ») ;
- des **presets** : des jeux de N valeurs, numérotés et nommés.

Un modulateur simple est un méta d'un seul bloc, dont tous les réglages sont ajustables. Les blocs sont pris dans une
réserve commune (64 blocs, 16 métas actifs à la fois : à ajuster), sauvée avec le projet.

### Le format mSL

Un méta se décrit (et s'exporte) en mSL :

    settings(data(
        Meta "Houle"
            block l1 LFO shape Sine rate 0.2 amp 1
            block r1 Random mode Smooth rate 1.5 amp 0.3
            block m1 Math mode Add  A l1  B r1
            link r1 > l1 rate  depth 0.5 law Oct
            param "Vitesse" 0.05 2 log 0.2  > l1 rate
            param "Agitation" 0 1 lin 0.3  > r1 amp
                > l1 amp 1 0.5
            output "lent" l1  output "mixte" m1
            preset 1 "Calme" 0.1 0.1
            preset 2 "Tempête" 1.5 0.9
        End
    ));

Les blocs et les connexions décrivent l'assemblage et ses valeurs fixes ; `param` déclare un réglage ajustable (son nom,
sa plage, son échelle, son défaut) et ses cibles ; `preset` donne ses N valeurs. C'est la forme des Algorithm / Instance
d'Interstys, réduite à ce que l'utilisateur ajuste.

### Les deux modes de commande

Charger un méta (un fichier déposé, les settings, la bibliothèque des métas du projet) l'instancie ; l'utilisateur choisit
comment le commander :

- **le module utilisateur** : un module « Meta A » … créé pour lui : un pad d'une ligne (le méta, le preset courant ;
  charger un preset, le suivant, le précédent ; sauver sous un numéro, un nom ; renommer, supprimer ; exporter ; le
  mode de commande) et N curseurs, un par paramètre, avec son nom, sa valeur et son unité ;
- **la MetaSurface de presets** : une MetaSurface dont les points sont des presets du méta au lieu de configurations.
  Le pinceau, à la main ou sur une trajectoire, donne les parts des presets voisins (le même calcul que pour les
  configurations : la triangulation, la loi du Hyper Slider, les poids) ; la valeur de chaque paramètre est la moyenne
  des valeurs des presets pondérée par leurs parts (dans l'échelle du paramètre : logarithmique pour une fréquence ; pour
  une liste de mots, celui du preset qui a la plus grande part). La MetaSurface pilote le méta au lieu d'un projecteur ;
  ses modulateurs, ses trajectoires, Simulate, Record restent les mêmes.

Les deux modes partagent les valeurs : les curseurs montrent ce que la MetaSurface envoie ; « sauver comme preset »
fige une position de la MetaSurface en un nouveau preset.

### L'édition : les modules de blocs et les éditeurs (EMA)

Un méta se construit dans un onglet, avec des modules de deux sortes :

- **les modules de blocs** : huit vues « Block A » … « Block H » (LFO, Random, Math, Audio), chacune montrant un bloc
  d'un méta, ses réglages et ses entrées de modulation ; le graphe de la sortie du bloc sur demande (Actions) ; brancher la sortie d'un bloc sur l'entrée d'un autre, c'est faire une
  connexion (le menu de l'entrée, comme partout) ;
- **les éditeurs de méta-algorithmes**, « EMA A » … « EMA D » (4 suffisent) : chacun édite un méta.

Le pad d'un EMA :

- une ligne d'en-tête : le méta (son nom ; nouveau, charger, dupliquer, renommer, supprimer, exporter), le mode de
  commande, le graphe montré ou non ;
- **une ligne par réglage ajustable** : le nom affiché du paramètre ; le bloc cible et le réglage du bloc qu'il pilote ;
  un min et un max qui réduisent l'excursion de ce réglage ; la valeur par défaut. Plusieurs lignes du **même nom**
  forment un seul paramètre du méta, qui pilote tous leurs réglages (chacun dans sa plage) ;
- **une ligne pour les entrées du méta** : ce qu'il reçoit de l'extérieur (une entrée audio d'Espaces, la sortie d'un
  autre méta), branché sur un de ses blocs ;
- **une ligne pour les sorties du méta** : les sorties de blocs qu'il offre comme sources de modulation, et leurs noms.

Sur option, l'EMA montre **le graphe du méta** (les blocs, de gauche à droite, et leurs connexions, comme le graphe des
cellules d'Interstys) ; un clic sur un bloc l'ouvre dans un module de blocs.

### Une couche commune

Le méta (sa description, ses paramètres, ses presets, le module utilisateur, la MetaSurface de presets) ne dépend pas
d'Espaces : `CMGS-libs/mSL_Meta.jsfx-inc` (préfixe `mta_`), avec, dans chaque plug-in, ce qui applique les valeurs des
paramètres à ses cibles. Espaces d'abord (ses blocs de modulation) ; puis Interstys, où un méta serait un Algorithm /
Instance dont les paramètres sont déclarés (le `Set` d'aujourd'hui ne réapplique déjà que ceux qui changent) ; peut-être
le Game Master, pour les paramètres envoyés aux lecteurs.

## La réverbération

### Les modules « Reverb A » … « D », partagés

Quatre réverbérations ; chaque projecteur a un niveau direct (dry) et **un envoi vers chacune** (wet A … D) : il peut
alimenter plusieurs réverbérations, chacune à son propre dosage. La réverbération renvoie seulement le son réverbéré, sur les sorties ;
plusieurs projecteurs partagent ainsi la même réverbération, chacun plus ou moins réverbéré. Un seul projecteur avec dry
0 : un insert. Les réglages d'une réverbération sont ceux de la Reverb d'Interstys (decay, damping, hp, predelay, size,
diffuse et stages, density, early, bass, la matrice, les lignes, wow, les modes Gate et Swell), avec des préréglages
(Salle, Cathédrale, Boîte, Gel, Spirale, Respire, Nuage). Le dry, le wet et les réglages Decay, Damping et Size sont des
entrées de modulation.

### Le chemin du son

Aujourd'hui, chaque projecteur ajoute son son aux sorties dans @sample. Un projecteur qui envoie vers des réverbérations
ajoute dry × son son aux sorties et, pour chacune, wet × son son au bus de cette réverbération (un tampon de la taille des sorties) ;
la réverbération traite son bus et ajoute son résultat aux sorties. Les canaux de la réverbération sont les sorties
utilisées par Espaces ; le nombre de lignes du FDN est borné (16 à 64) pour tenir le coût, les canaux en plus partageant
des lignes (le mode Fold d'Interstys). Le coût : une réverbération par module utilisé, quel que soit le nombre de
projecteurs qui y envoient ; le budget de mémoire des lignes se partage entre les quatre (`options:maxmem` d'Espaces à
revoir).

### Le partage du code

Le moteur FDN (`exec_matrix` et ses fonctions : lignes, délais, matrices, diffuseurs, early, saturation de la boucle)
devient `CMGS-libs/mSL_FDN.jsfx-inc` (préfixe `fdn_`), sur un bloc de réglages et d'état qui lui est propre ; Interstys
traduit ses effets Matrix, Shimmer et Reverb vers ce bloc. C'est la partie la plus délicate : les tests d'Interstys
(Ex-1037, Ex-1038, Ex-1042, Ex-1061) et une écoute comparée avant / après la valident.

## Les étapes proposées

1. `mSL_Modulators` : les moteurs LFO, Random, Math et les lois des entrées extraits d'Interstys ; ses tests restent
   corrects.
2. Les blocs de modulation d'Espaces (la réserve, le calcul dans @block, leurs connexions) ; un module pour régler un
   bloc ; les modulateurs des MetaSurfaces et Sound Brushes acceptent leurs sorties.
3. Les entrées de modulation des projecteurs et des sources spatiales.
4. Les méta-algorithmes (`mSL_Meta`) : la description, les paramètres, les presets, le format mSL, l'export ; les
   modules de blocs et les éditeurs EMA A … D (le graphe) ; le module utilisateur.
5. La MetaSurface de presets.
6. `mSL_FDN` : le moteur de la réverbération extrait d'Interstys ; ses tests et une écoute.
7. Les modules Reverb A … D partagés ; le dry et l'envoi de chaque projecteur.
8. Les settings, les exports, le manuel d'Espaces, les tests Ex-30xx.
9. Plus tard : les méta-algorithmes dans Interstys (les Algorithm / Instance), puis peut-être le Game Master.

## Questions ouvertes

- Les caractéristiques audio : d'abord les moins coûteuses (enveloppe, attaque, silences, densité, brillance, dynamique,
  répartition), la hauteur plus tard (proposé le 1er décembre).
