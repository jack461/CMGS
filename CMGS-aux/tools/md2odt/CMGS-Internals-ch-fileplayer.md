---
title: "CMGS — fragment FilePlayer"
lang: fr-FR
---

# Les nouvelles opérations du FilePlayer (projet)

*Conception du 19 décembre 2026, à la demande de l'auteur, après la relecture de toute la logique des FilePlayers.
Quatorze opérations sont décrites, des plus simples aux plus expérimentales ; l'une d'elles, le traitement spectral (13),
ira dans un nouveau plugin, FiFTyz. Rien n'est encore réalisé ; il est
conseillé de ne commencer qu'après la version 1.0.*

## L'existant, et ce qui est libre

Le FilePlayer joue un clip à la fois, par une commande du Game Master. Il a deux générateurs : **Play** (le clip lu une
fois, ou en boucle s'il est verrouillé) et **Loop** (des grains, du looper à la synthèse granulaire). Le signal généré
passe ensuite par un **algorithme d'espace**, qui le répartit sur les haut-parleurs.

Le code garde beaucoup de places prévues et jamais remplies :

| Place | Libre aujourd'hui |
|-----------------------------|----------------------------------------------------------|
| Paramètres dynamiques (28 par clip) | les numéros 19 à 26 : huit paramètres, déjà transmis au lecteur, déjà gardés dans le play log et dans les préréglages |
| Drapeaux FLM1 et FLM2 | les bits 0x100000 à 0x8000000, un pour chacun de ces huit paramètres |
| Bloc du lecteur (400 mots) | les mots 124 à 255, jamais lus ni écrits pour un lecteur |
| Entrée du play log (88 mots) | onze mots de plus au maximum avec 80 000 entrées |
| Générateurs (`genAlgo`) | les numéros 11 à 18 ; le 7 est une copie du Play, inutilisée |
| Algorithmes d'espace (`SPAlgo`) | les numéros 5 et suivants |
| Événements datés | les numéros 9 à 12 |
| Actions envoyées à un lecteur | les numéros 16 et suivants |
| Facettes d'un mode de jeu | quatre mots sur 36 ; cette taille peut être augmentée sans risque |

Certains réglages sont même déjà affichés par le Game Master sans avoir d'effet sur le son :

| Réglage | État |
|--------------------------|-------------------------------------------------------------|
| `Xtnd.Fact`, `Ovlp.Size` | déclarés, lus par personne |
| `Cl.Pl.Start`, `Cl.Pl.End` | le code qui les lisait est en commentaire |
| `Cl.Start.Pos` | idem |
| Facettes `FX1`, `FX2` | les niveaux arrivent au lecteur, aucun signal ne sort |
| `Tempo Sync.`, `Synchro` | déclarés, sans effet dans le lecteur |
| `Modul. Alg`, `Depth`, `Width`, `Freq` | changent l'état affiché, pas le son |
| Bit 2 de `PMod` (« slow play ») | reconnu, puis joué comme un Play normal |

## Le socle commun

Ces règles valent pour les quatorze opérations. Elles évitent de casser les projets existants.

1. **Zéro veut dire « comme avant ».** Les préréglages des anciens projets contiennent des zéros aux places 19 à 26. La
   valeur neutre de chaque nouveau paramètre dynamique est donc 0, et un clip qui n'en utilise aucun doit sonner
   exactement comme aujourd'hui.
2. **Dynamique ou fixe.** Ce que l'on veut jouer en direct devient un paramètre dynamique (il suit FLM1 et FLM2). Ce qui
   définit le son est une facette du mode de jeu, fixée au lancement.
3. **Le play log garde tout.** Une facette transmise au lecteur et absente de l'entrée du play log rend le rejeu faux :
   c'était le défaut corrigé le 19 décembre. Les onze mots disponibles sont attribués dans le tableau ci-dessous ; au-delà,
   il faudrait réduire le nombre d'entrées (avec 60 000 entrées, 132 mots par son).
4. **Aucun mot du bloc ne change de place.** Les afficheurs enregistrés dans les projets utilisent ces numéros.
5. **La version du protocole.** Le Game Master et les lecteurs doivent être compilés ensemble. Le lecteur publie déjà sa
   version (`gmem[versionFReader]`) ; le Game Master la comparera à celle qu'il attend et le dira dans le journal. Une
   version différente donne sinon des sons faux, sans message.
6. **Les noms** des facettes et des paramètres ont huit caractères au plus.
7. **Le coût est mesuré**, comme dans Espaces (`` call(`cpu) ``), avant et après chaque étape : douze lecteurs tournent en même
   temps, et chacun doit rester léger.

### Les paramètres dynamiques

| Numéro | Nom | Rôle | Neutre (0) |
|-----------|--------------|---------------------------------|---------------------------|
| 19 | `ScanSpd` | vitesse du balayage | position fixe, comme aujourd'hui |
| 20 | `GrPath` | trajet des grains dans l'espace | canal tiré au hasard |
| 21 | `GrTurn` | vitesse de ce trajet (tours par seconde) | immobile |
| 22 | `GrWidth` | largeur du trajet, en % | un seul canal |
| 23 | `GrVolVar` | variation de volume des grains, en dB | aucune |
| 24 | `GrMiss` | probabilité qu'un grain manque, en % | tous les grains |
| 25 | `GrFilt` | dispersion du filtre des grains, en % | pas de filtre |
| 26 | `GrPick` | choix des grains par leur contenu, en % | pas de choix |

À faire une fois pour toutes dans le Game Master : le nombre de paramètres dynamiques actifs (`paramDynCnt`) s'arrête
aujourd'hui avant le panoramique (`Dyn.X-Pan`) ; il passera à 27. La valeur maximale de FLM1 et FLM2, leur affichage et
les masques « And » et « Or » passeront de 20 à 28 bits. L'éditeur de drapeaux a déjà 28 cases.

L'interpolation entre deux préréglages dynamiques calcule aujourd'hui une moyenne de tous les paramètres. `GrPath` est un
numéro de trajet, qui n'a pas de valeur intermédiaire : il prendra celui du préréglage le plus proche.

### Les mots du play log

| Mots | Contenu |
|---------|-------------------------------------------------------------------------|
| 2 | début et fin de la portion jouée |
| 1 | facteur d'étirement et recouvrement, dans un seul mot |
| 2 | niveaux des départs FX1 et FX2 |
| 2 | loi de rythme, ou opération des wavesets, et ses valeurs (un son n'utilise que l'une ou l'autre) |
| 1 | réglages des grains : descripteur du choix, fin du balayage, division du tempo, lecteur suivi |
| 1 | second clip et mode de croisement |
| 1 | numéros des trois courbes |
| 1 | modulation : algorithme, profondeur, fréquence |

### Le bloc d'un grain

Un grain occupe 16 mots. Il passera à 32 : 258 grains de plus de 16 mots font environ 4 000 mots, une quantité négligeable
devant la mémoire audio. Les mots ajoutés : second canal de sortie et gains des deux canaux, gain propre, état du filtre,
adresse, nombre de canaux et taille de la source (pour le croisement de deux clips).

## Les quatorze opérations

Dans tout ce chapitre, le numéro d'une opération est le dernier de sa section : le balayage (6) est décrit dans la sixième.

### L'étirement du temps

**Ce qu'on entend.** Le clip dure plus ou moins longtemps sans changer de hauteur ; la vitesse et la transposition gardent
leur rôle.

**Réglages.** Facette `Xtnd` (facteur de durée, deux valeurs pour un tirage au hasard) ; à défaut, le paramètre
`Xtnd.Fact` : 2 = deux fois plus long, 0,5 = deux fois plus court. Facette `Ovlp`, ou `Ovlp.Size` : la durée du
recouvrement des blocs, en millisecondes. Le mode est choisi par le bit 2 de `PMod`, comme prévu à l'origine.

**Algorithme.** Celui du mode Stretch d'Interstys (`exec_stretch`, SOLA) : des blocs lus à la hauteur voulue, recouverts
en cos² et sin², chacun décalé de ce qu'il faut pour ressembler à la fin du précédent. La corrélation est calculée par
tranches pendant le bloc en cours, sur la somme des huit premiers canaux, et le même décalage vaut pour tous les canaux.
Le FilePlayer simplifie ce code : son tampon est fixe et linéaire, il n'a ni enregistreur à ne pas dépasser, ni ligne
circulaire.

**Intégration.** Le générateur 7, aujourd'hui copie du Play, devient ce mode. Un point demande de l'attention : la fin du
clip et son fondu (`playEndEV`) sont calculés avec `ClRIndInc`, qui est à la fois la hauteur et l'avancée dans le clip. Il
faut séparer les deux : une avancée (`PrgInc`) pour les dates, `ClRIndInc` pour la lecture.

**Limites.** Les fichiers trop longs pour la mémoire sont exclus dans un premier temps. Un facteur extrême (plus de 8)
s'entend : c'est un effet, pas une transparence.

**Essais.** Un clip de 35 s au facteur 2 finit à 70 s, avec son fondu ; une sinusoïde garde sa fréquence.

### Jouer une portion du clip

**Ce qu'on entend.** Une partie seulement du fichier : utile pour un long enregistrement dont on veut plusieurs extraits.

**Réglages.** Facette `Part` : début et fin en % du clip. Facette `PartRnd` : une longueur en %, placée au hasard entre ces
deux limites. À défaut, les paramètres `Cl.Pl.Start` et `Cl.Pl.End`, qui existent. Les modules Displayer pourront les
changer pendant le jeu.

**Algorithme.** Les limites de lecture sont `ClLowLimit` et `ClHighLimit`, déjà utilisées par le Play et par `playEndEV` :
il suffit de les calculer avec la portion. Les grains, eux, utilisent directement les limites du fichier (`ClTpl1st`,
`ClTplLast`, `ClTplSize`) ; ils passeront à celles de la portion.

**Détails.** Une coupe au milieu d'un son fait un clic : le fondu d'entrée et celui de sortie auront au moins 5 ms. Une
portion verrouillée se répète avec un recouvrement de la même durée. Si le début est après la fin, ils sont échangés.

**Fichiers longs.** La portion permettrait de ne lire qu'un extrait d'un fichier de plusieurs heures. À vérifier : JSFX ne
semble pas avoir de fonction pour se placer dans un fichier audio ; il faudrait alors lire et jeter ce qui précède, avec
une attente au départ.

**Essais.** Un clip fait de paliers de niveaux différents : les positions lues restent dans la portion, en Play, en Loop et
en lecture inversée.

### Les départs d'effets

**Ce qu'on entend.** Chaque son envoie, en plus de sa sortie, une part réglable vers une réverbération d'Espaces, une ligne
d'Interstys ou n'importe quel effet de REAPER.

**Réglages.** Les facettes `FX1` et `FX2` existent : deux niveaux en dB, entre lesquels tirer au hasard. Il manque deux
réglages généraux dans le Game Master : le premier canal et le nombre de canaux (1 ou 2) de chaque départ.

**Algorithme.** Le signal est pris après le générateur, son fondu et son volume, mais avant la mise en espace. Il est
réduit à un ou deux canaux (gain 1 / racine du nombre de canaux réunis) et ajouté aux canaux du départ, situés au-delà de
ceux des haut-parleurs. La piste du lecteur doit avoir assez de canaux ; sinon, le journal le dit une seule fois.

**Coût.** Négligeable : deux multiplications par canal et par échantillon.

**Conseil.** C'est l'opération au meilleur rapport entre l'effet obtenu et le travail.

### La synchronisation

Trois niveaux, à réaliser dans cet ordre.

1. **Un départ à une date exacte.** Le Game Master transmet déjà un champ pour cette date (`RCB_SmpPStart`), toujours à 0
   aujourd'hui (« dès que possible »). Le lecteur charge le clip, attend comme dans un « hold », puis démarre à
   l'échantillon voulu : c'est le nouvel événement daté 9. Le compteur d'échantillons du Game Master, reçu par tous les
   lecteurs, sert d'horloge commune. Si le chargement finit trop tard, le clip part aussitôt et le journal donne le retard.
2. **Les grains sur le tempo.** Facette `GrSync` : l'intervalle entre deux grains vaut une division de la noire du projet
   (1, 1/2, 1/3, 1/4…). La position de la grille est calculée depuis le début de la mesure, sans accumuler d'erreur. Quand
   le transport est arrêté, la grille part du début du son.
3. **Suivre un autre lecteur.** Facette `Follow` : le lecteur suit les départs de grains d'un autre, avec un décalage. Le
   lecteur suivi publie la date de son dernier grain dans son bloc. Les lecteurs étant sur des pistes différentes, le
   suiveur réagit au bloc audio suivant, soit environ 10 ms plus tard : ce retard est fixe et peut faire partie du décalage.

**Essais.** Quatre clips lancés à la même date démarrent au même échantillon ; une impulsion le montre sur les pistes.

### La modulation

**Réglages.** `Modul. Alg` choisit l'algorithme, `Depth`, `Width` et `Freq` le règlent pour tous les lecteurs. Une
facette `Modul` (algorithme, profondeur, fréquence) les remplace pour un mode de jeu.

| `Modul. Alg` | Effet | Agit sur |
|--------------|------------------------------------------|-------------------------|
| 1 | vibrato | la vitesse |
| 2 | trémolo | le volume |
| 3 | modulation en anneau | le signal |
| 4 | dérive lente au hasard (vieux magnétophone) | la vitesse |
| 5 | vitesse modulée par le niveau du clip lui-même | la vitesse |
| 6 | hachage (porte carrée à bords adoucis) | le volume |
| 7 | réduction de la fréquence et de la résolution | le signal |

**Algorithme.** Les modulations lentes sont calculées tous les 16 échantillons et lissées ; l'anneau est calculé à chaque
échantillon. Chaque lecteur a sa propre phase, pour que douze vibratos ne battent pas ensemble.

**Attention.** Une modulation de vitesse ne doit pas faire recalculer la fin du clip à chaque instant : `playEndEV` sera
appelé avec la vitesse moyenne, et le fondu tient compte de ce qui reste vraiment.

### Le balayage

**Ce qu'on entend.** Les grains avancent dans le clip au lieu de rester autour d'une position. À la vitesse 1, on reconnaît
le clip ; à 0,1, il est étiré dix fois ; à 0, il est gelé ; à -1, il défile à l'envers alors que chaque grain reste à
l'endroit.

**Réglages.** `ScanSpd`, de -8 à 8. Facette `ScanEnd` : que faire au bout du clip ? Recommencer (par défaut), rebondir, ou
s'arrêter.

**Algorithme.** La position de référence des grains (`Dyn.Position`) reçoit un décalage. À chaque nouveau grain, ce
décalage augmente de `ScanSpd` × temps écoulé × vitesse du clip. `Dyn.Pos.var` reste la dispersion autour de la position.

**Attention.** `Dyn.Pos.var` vaut 100 % par défaut : les grains sont pris dans tout le clip, et le balayage ne s'entendrait
pas. Proposition : dès que `ScanSpd` n'est pas nul, cette variation se mesure en pourcentage de la taille d'un grain, et
non du clip.

**Avec « s'arrêter »**, les grains en cours se terminent, puis le lecteur se libère : le mécanisme existe déjà.

**Essais.** Les positions des grains, notées pendant 10 s, suivent la droite attendue aux vitesses 1 ; 0,1 ; -1.

### La trajectoire des grains

**Ce qu'on entend.** Les grains ne sortent plus au hasard : ils tournent autour de la salle, vont et viennent, se
resserrent en un point ou s'ouvrent.

| `GrPath` | Trajet |
|----------|------------------------------------------------------------------|
| 0 | au hasard (comme aujourd'hui) |
| 1 | dans l'ordre des canaux, un par grain |
| 2 | rotation continue, à `GrTurn` tours par seconde |
| 3 | aller et retour |
| 4 | autour d'un point (`Dyn.X-Pan`), sur une largeur `GrWidth` |
| 5 | spirale : la rotation, dont la largeur s'ouvre ou se ferme pendant la durée du son |

**Algorithme.** À sa création, un grain reçoit une position continue sur le cercle des canaux, donc deux canaux voisins et
deux gains à puissance constante. Il garde cette position jusqu'à sa fin, ce qui évite de déplacer un grain en plein vol.

**Le piège de l'ordre.** Le lecteur mélange les haut-parleurs à chaque lancement, sauf quand le drapeau 0x10 de `HPFlags`
est posé. Une rotation sur des haut-parleurs mélangés ne s'entend pas comme une rotation. Dès que `GrPath` n'est pas nul,
l'ordre de la configuration de haut-parleurs sera gardé.

**Et Espaces ?** Pour de vraies positions en trois dimensions, Espaces reste l'outil : le lecteur lui envoie ses canaux, et
une source spatiale les place. La trajectoire des grains donne ce qu'Espaces ne peut pas faire, une position par grain.

### Les variations propres à chaque grain

- **Volume** (`GrVolVar`) : un gain tiré au hasard entre -x et 0 dB. Jamais au-dessus de 0, pour ne pas saturer.
- **Silence** (`GrMiss`) : le grain n'est pas créé, mais sa date est comptée : le rythme reste lisible. Les trous ne
  coûtent aucun calcul.
- **Filtre** (`GrFilt`) : un passe-bande du second ordre, dont la fréquence est tirée au hasard entre 100 Hz et 10 kHz, sur
  une échelle logarithmique ; à 100 %, la bande est étroite et chaque grain a sa couleur. C'est la seule variation
  coûteuse : elle ajoute environ une dizaine d'opérations par grain et par échantillon.

L'inversion du sens existe déjà (`Direction`) et agit grain par grain depuis le 19 décembre, comme l'inharmonicité.

### Les rythmes

Aujourd'hui, l'intervalle entre deux grains vaut leur taille moyenne divisée par leur nombre (`GDepth` × masse), plus ou
moins une part de hasard (`Asynchronicity`). La facette `Rhythm` remplace cette règle.

| `Rhythm` | Valeurs | Effet |
|--------------------|----------------------|--------------------------------------------|
| `Euclid k n r` | k coups sur n pas, décalés de r | un motif régulier qui se répète |
| `Accel a b` | intervalles en ms | passe de a à b pendant la durée du son |
| `Bounce a q` | premier intervalle, rapport | une balle qui rebondit, puis recommence |
| `Cloud a b` | nombre de grains | un nuage de plus en plus dense, ou l'inverse |
| `List n` | numéro d'une suite de durées | un rythme écrit à la main, dans un script |

**Algorithme.** Une seule fonction donne la date du prochain grain ; les lois la remplacent. Elle est calculée au moment
d'un grain, et ne coûte donc rien entre deux grains. `Asynchronicity` s'ajoute aux lois : à petite dose, elle humanise.

**Avec la synchronisation (4).** Pour `Euclid` et `List`, le pas peut être une division du tempo.

**Avec la durée.** `GDepth` n'a plus de sens avec ces lois : le nombre de grains simultanés découle du rythme et de la
taille des grains. Le volume sera calculé sur le nombre réellement obtenu.

### Choisir les grains par leur contenu

**Ce qu'on entend.** Seulement les attaques d'un enregistrement, ou ses moments calmes, ou ses passages les plus brillants.

**Réglages.** Facette `Pick` : le descripteur, 1 niveau, 2 brillance, 3 attaque. `GrPick` de -100 à 100 : à 100, seulement
les plus fortes valeurs (le dixième supérieur) ; à -100, les plus faibles ; à 50, la moitié supérieure ; à 0, pas de
choix.

**L'analyse.** Après le chargement, `@gfx` découpe le clip en trames de 1 024 échantillons et calcule, par tranches de
temps limitées comme la lecture des fichiers, trois valeurs par trame : le niveau efficace, la brillance (énergie des
différences entre échantillons voisins, rapportée à l'énergie totale) et la montée du niveau. Quatre minutes à 48 kHz font
environ 11 250 trames, soit 34 000 valeurs. Le son démarre sans attendre : tant que l'analyse n'est pas finie, les grains
sont pris au hasard.

**Le tri.** Trier 11 000 valeurs avec le tri actuel (`mSL_sort_bl`, qui compare tout à tout) serait beaucoup trop long. Les
trames seront rangées en 128 classes par comptage, en deux passages.

**Le tirage.** Une trame est tirée au hasard dans les classes permises et dans la portion jouée (2) ; le grain commence sur
elle. Avec le descripteur « attaque », il commence 5 ms avant.

**Mémoire.** Ces tables sont prises sur la mémoire audio : moins d'une demi-seconde de son en stéréo.

Cette analyse sert aussi au croisement (12), et pourra dessiner la forme d'onde dans le module du lecteur.

### Les wavesets

**Ce qu'on entend.** Le son est découpé en petits cycles, entre deux passages par zéro montants, puis ces cycles sont
répétés, remplacés ou mélangés. Les résultats sont bruts, souvent métalliques, et très différents de la synthèse
granulaire : c'est le son lui-même qui décide du découpage.

| Opération | Effet |
|---------------|-----------------------------------------------------------------|
| Répéter n fois | étire le son en le rendant rauque, presque vocal |
| Sauter | raccourcit, rend le son haché |
| Remplacer | chaque cycle devient une sinusoïde, un carré ou un triangle de même durée et de même niveau |
| Retourner | chaque cycle lu à l'envers |
| Mélanger | l'ordre des cycles changé dans un groupe de n |
| Égaliser | tous les cycles au même niveau : une saturation extrême |
| Moyenner | un cycle de plus en plus proche des précédents |

**Réglages.** Facettes `Wset` (opération, valeur) et `WsGrp` (nombre de cycles traités ensemble, de 1 à 64).

**Algorithme.** Un nouveau générateur, le 11. Quand un groupe se termine, le lecteur cherche les passages par zéro du
suivant. Cette recherche est répartie sur la durée du groupe en cours : elle ne fait pas de pointe de calcul. Un cycle est
limité à une durée comprise entre 0,2 et 50 ms ; un silence ou un son très grave est découpé de force.

**Plusieurs canaux.** Le découpage est fait sur un canal de référence (ou la somme) et vaut pour tous : l'image est gardée,
au prix de petits clics sur les autres canaux. Un recouvrement de 32 échantillons, facultatif, les adoucit. Au contraire,
« un découpage par canal » les désynchronise : l'espace éclate, ce qui est intéressant sur un acousmonium.

**Coût.** Faible, proche d'un Play.

### Le croisement de deux clips

**Ce qu'on entend.** Deux matières dans un même nuage de grains.

| Mode | Effet |
|---------------|------------------------------------------------------------------|
| Alterner | chaque grain vient de l'un ou de l'autre, selon une proportion réglable |
| Fondre | la proportion passe de l'un à l'autre pendant la durée du son |
| Épouser | les grains du premier prennent le niveau du second, trame par trame |
| Répondre | les attaques du second déclenchent les grains du premier |

**Réglages.** Facette `Cross` : le second clip (un numéro, un intervalle ou un ensemble), le mode, la proportion.

**Le chargement.** Les deux fichiers sont lus l'un après l'autre dans la même mémoire, partagée selon leurs tailles ; si
elle ne suffit pas, les deux sont raccourcis. Ils peuvent avoir des fréquences et des nombres de canaux différents : chaque
grain porte donc l'adresse, le nombre de canaux et le facteur de vitesse de sa source. Si le second clip manque, le premier
est joué seul et le journal le dit.

**Dépend de** l'analyse (10) pour « Épouser » et « Répondre ».

### Le gel et le flou spectral : le plugin FiFTyz

*Décision de l'auteur, le 19 décembre 2026 : les traitements spectraux ne seront pas dans le FilePlayer. Ils feront l'objet
d'un nouveau plugin, FiFTyz, dont la conception reste à faire.*

**Pourquoi.** C'était l'opération la plus coûteuse des quatorze, à multiplier par douze lecteurs. Un plugin séparé ne fait ce
calcul qu'une fois, et peut traiter n'importe quel son : celui d'un lecteur, d'Interstys, d'Espaces ou d'une entrée.

**Dans le FilePlayer.** Rien à ajouter : un lecteur enverra son signal à FiFTyz par ses départs d'effets (3) ou par les
connexions de REAPER. Le balayage à la vitesse 0 (6) donne déjà un gel, fait de grains.

**Ce qui était prévu**, et peut servir de point de départ à FiFTyz :

- le gel : un instant tenu indéfiniment, sans la répétition que l'on entend avec des grains ; on peut geler, avancer un peu,
  geler de nouveau ;
- le flou : le son entier comme vu à travers un verre dépoli ;
- le seuil : ne garder que les composantes les plus fortes ;
- l'algorithme : une fenêtre de 4 096 ou 8 192 échantillons, recouverte quatre fois ; la transformée de Fourier de REAPER
  (`fft`), les amplitudes gardées, les phases tirées au hasard, puis la transformée inverse. Les tampons ne doivent pas
  traverser une limite de 65 536 mots ;
- beaucoup de canaux : une seule analyse suffit pour plusieurs sorties, avec des phases différentes pour chacune. Huit canaux
  décorrélés à partir d'un son mono donnent une nappe très large. Les calculs des canaux sont décalés dans le temps, pour
  éviter les pointes.

### Les courbes

**Ce qu'on entend.** Un volume, une vitesse ou une position qui suivent un dessin pendant la durée du son, à la place du
simple fondu d'entrée et de sortie.

**Réglages.** Facettes `CrvVol`, `CrvSpd` et `CrvPos` : un numéro de courbe, 0 pour aucune. La durée de la courbe est celle
du son.

**Où vivent les courbes ?** Espaces et Interstys ont chacun leur bibliothèque (`mSL_Curves`), dans leur propre mémoire. Le
FilePlayer n'a pas à avoir d'éditeur : la bibliothèque sera dans le Game Master, avec le module et les settings existants.
Il publiera les tables dans la mémoire partagée : 64 courbes de 257 points, soit 16 448 mots, qui tiennent dans la place
restante.

**Algorithme.** La courbe est lue tous les 32 échantillons et lissée. `CrvSpd` est une suite de changements de vitesse : la
fin du clip est déjà recalculée à chaque changement.

**Rejeu.** Le play log garde le numéro de la courbe, pas son dessin : une courbe modifiée change les sons rejoués. C'est
acceptable si le manuel le dit.

## Les dépendances

| Opération | A besoin de | Sert à |
|-----------------------|--------------------------------|---------------------------|
| 1. Étirement | — | — |
| 2. Portion | — | 10 |
| 3. Départs d'effets | — | 13 (FiFTyz) |
| 4. Synchronisation | — | 9 |
| 5. Modulation | — | — |
| 6. Balayage | socle | — |
| 7. Trajectoire | socle, bloc de grain de 32 mots | — |
| 8. Variations | socle, bloc de grain de 32 mots | — |
| 9. Rythmes | — | — |
| 10. Contenu | 2 de préférence | 12 |
| 11. Wavesets | — | — |
| 12. Croisement | 10, bloc de grain de 32 mots | — |
| 13. Spectral | dans FiFTyz | — |
| 14. Courbes | bibliothèque dans le Game Master | — |

## L'ordre proposé

| Étape | Contenu | Travail |
|---------|--------------------------------------------------------------|-----------|
| 0 | le socle : 8 paramètres, drapeaux sur 28 bits, play log de 99 mots, contrôle des versions, mesure du coût | moyen |
| 1 | le balayage (6), la portion (2) | petit |
| 2 | la trajectoire (7) et les variations (8) | moyen |
| 3 | les départs d'effets (3) | petit |
| 4 | les wavesets (11) | moyen |
| 5 | les rythmes (9) et la synchronisation, niveaux 1 et 2 (4) | moyen |
| 6 | l'étirement (1), la modulation (5) | moyen |
| 7 | le contenu (10), puis le croisement (12) | grand |
| 8 | les courbes (14) | moyen |
| 9 | suivre un autre lecteur (4, niveau 3) | moyen |

Le spectral (13) n'est pas dans cette liste : FiFTyz aura sa propre conception.

Chaque étape est utilisable seule, et finit par des essais automatiques, une écoute, et la section du manuel du Game
Master.

## Les essais

Un script mSL du Game Master peut lire les blocs des lecteurs (`gmem`), lancer un clip sur un lecteur connu (`` play(…, `unit) ``) et lui envoyer des actions : c'est la méthode utilisée le 19 décembre pour comparer l'ancien et le nouveau code.
Chaque étape aura son script, et deux règles :

- un script joue d'abord les modes de jeu existants et vérifie que rien n'a changé ;
- un rejeu depuis le play log doit redonner les mêmes réglages.

Les mots du bloc lus par ces essais (position du dernier grain, canal, nombre de grains actifs) seront publiés en
permanence : ils servent aussi aux modules Displayer.

## Les décisions à prendre

1. **La variation de position pendant un balayage** : en pourcentage de la taille d'un grain (proposé), ou laissée en
   pourcentage du clip ?
2. **L'ordre des haut-parleurs** : gardé automatiquement dès qu'il y a une trajectoire (proposé), ou seulement avec le
   drapeau 0x10 ?
3. **Les départs d'effets** : après le fondu et le volume du clip (proposé), ou avant ?
4. **Le play log** : 80 000 entrées de 99 mots (proposé), ou 60 000 entrées plus grandes ?
5. **Les courbes** : dans le Game Master seul (proposé), ou une bibliothèque commune à Espaces, Interstys et au Game
   Master ?
6. **L'ordre des étapes** : convient-il, ou faut-il commencer par les wavesets ?

Une question est déjà réglée : le spectral ira dans FiFTyz.
