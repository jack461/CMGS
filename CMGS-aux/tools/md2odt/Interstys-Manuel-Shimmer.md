---
title: "Interstys — le Shimmer"
lang: fr-FR
---

# Le module Effect

## Shimmer

Le Shimmer est la Matrix avec un transpositeur dans chaque ligne. À chaque passage dans le réseau, ce qui revient est
transposé à nouveau : la traîne monte (ou descend) d'intervalle en intervalle, et les filtres de la boucle éteignent les
transpositions extrêmes. Les lignes paires et les lignes impaires ont chacune leur intervalle : la traîne peut monter en
accord. Des réglages modérés donnent le halo lumineux du shimmer classique ; poussés à leurs limites, ils donnent des
escaliers d'échos, des glissandos sans fin, des chutes dans l'infra-grave, des poussières granulaires, des sons figés
qui continuent de monter.

Le Shimmer a le pad, les clés et les entrées de modulation de la Matrix (voir « Matrix »). Ses valeurs par défaut sont
celles d'une traîne de shimmer : Hadamard, Decay 8 s, Damping 7000 Hz, Mix 50 %, retards de 30 à 120 ms, High pass
100 Hz, Wow 0,3 ms, 8 lignes au moins, Shimmer 60 %, Shift et Shift 2 à +12 demi-tons, Grain 80 ms.

### Le principe

Chaque ligne du réseau est un retard bouclé. Le Shimmer relit chaque ligne une seconde fois, par un transpositeur : deux
lectures, décalées d'une demi-fenêtre (le Grain), dont les retards glissent pendant la fenêtre, plus vite ou plus
lentement que le temps, chacune pondérée par une fenêtre en cosinus ; quand une lecture arrive au bout de sa fenêtre,
elle repart de l'autre bout, pendant que l'autre est au milieu de la sienne. Le son relu est ainsi transposé, sans
changer de durée. Le curseur Shimmer règle la part de ce son transposé dans la sortie de la ligne ; le reste est la ligne
elle-même. La sortie passe ensuite par l'amortissement (Damping) et le passe-haut (High pass), puis par la matrice, et
revient dans les lignes.

Le premier écho est donc transposé une fois, le deuxième deux fois, et ainsi de suite. Un passage dure le retard de la
ligne (entre Delay min et Delay max) plus le retard du transpositeur (de 0 au Grain : la moitié du Grain en moyenne).
Avec les valeurs par défaut, un passage dure un peu plus de 0,1 s : en moins d'une seconde, la traîne contient toutes
les transpositions que les filtres laissent passer. Ce n'est pas une montée qu'on entend, mais un halo stable, dont
l'équilibre entre les octaves fait le timbre : l'amortissement éteint les plus aiguës, le passe-haut les plus graves,
la durée Decay règle la vitesse à laquelle l'ensemble s'éteint. Pour entendre l'escalier lui-même, il faut des retards
longs (voir « Quelques points de départ »).

La part transposée (Shimmer) règle la forme de cet escalier :

| Shimmer          | Effet                                                                                                                 |
|----------------|------------------------------------------------------------------------------------|
| 0 %              | la Matrix seule : aucun écho n'est transposé                                                                          |
| 10 à 30 %        | une réverbération, avec un halo discret au-dessus (ou au-dessous) d'elle                                              |
| 40 à 70 %        | le shimmer classique : à chaque passage, une part reste à sa hauteur et une part monte ; toutes les hauteurs intermédiaires coexistent |
| 100 %            | rien ne reste à sa hauteur : chaque écho est exactement un intervalle plus haut que le précédent ; le son d'origine n'est pas dans la traîne, dont le premier écho est déjà transposé |

L'intervalle (Shift, Shift 2) donne le rapport de hauteur d'un passage : 2 puissance (demi-tons / 12).

| Intervalle (demi-tons) | Rapport | Effet d'un passage                                                                     |
|----------------------|--------------|----------------------------------------------------------------|
| +12                    | 2       | une octave plus haut : le shimmer classique                                            |
| +7                     | 1,498   | une quinte : la traîne monte par quintes, et sort vite de la tonalité                  |
| +19, +24               | 3, 4    | la douzième, la double octave : des sauts très grands, quelques passages atteignent l'aigu extrême |
| +36                    | 8       | trois octaves : un seul passage suffit à sortir de l'audible ; un éclat métallique     |
| −12                    | 0,5     | une octave plus bas : la traîne s'enfonce dans le grave                                |
| −36                    | 0,125   | trois octaves plus bas : la traîne tombe aussitôt dans l'infra-grave, un grondement   |
| ±0,05 à ±0,5           | 1,003 à 1,03 | quelques centièmes : chaque passage désaccorde un peu plus, la traîne glisse lentement, comme un chorus sans fin |
| 0                      | 1       | aucune transposition : le transpositeur n'est plus qu'un retard de plus, fixe          |

Le transpositeur a sa propre couleur. Ses fenêtres se relaient à la fréquence |rapport − 1| / Grain (en secondes) :
une octave vers le haut avec un Grain de 80 ms, 12,5 Hz ; vers le bas, 6,25 Hz ; trois octaves vers le haut avec un
Grain de 10 ms, 700 Hz. Lente, cette alternance est un léger tremblement, fondu dans la traîne ; rapide, elle module le
son comme un modulateur en anneau, et la traîne grésille ou bourdonne. Un Grain long donne un son plus lisse, mais
étale chaque attaque sur toute sa durée et allonge chaque passage.

Les deux lectures ne s'additionnent pas toujours en phase : à chaque passage, le transpositeur perd un peu d'énergie,
surtout dans l'aigu. Plus le Shimmer est grand, plus la traîne s'éteint avant la durée Decay. Inversement, la boucle
Grow peut compenser cette perte (voir « Les boucles Freeze et Grow »).

### Les réglages, un par un

| Réglage                | Plage                | Effet ; aux extrêmes                                                                                       |
|------------------|------------------|----------------------------------------------------------------|
| Shimmer                | 0 à 100 %            | la part transposée de chaque ligne (voir ci-dessus) ; 0 : la Matrix ; 100 : l'escalier pur                 |
| Shift                  | −36 à 36 demi-tons   | l'intervalle des lignes paires (0, 2, 4…)                                                                  |
| Shift 2                | −36 à 36 demi-tons   | l'intervalle des lignes impaires (1, 3, 5…) ; égal à Shift : un seul intervalle ; différent : un accord (voir « La matrice et les deux intervalles ») |
| Grain                  | 10 à 1000 ms         | la fenêtre du transpositeur ; 10 à 20 ms : granulaire, une poussière ou un bourdonnement ; 50 à 150 ms : le shimmer habituel ; 300 à 1000 ms : lisse, mais les attaques s'étalent et la traîne réagit lentement ; le Grain s'ajoute à la mémoire de chaque ligne : la cellule 11 montre un retard possible plus court |
| Decay                  | 0,01 à 1000 s        | la durée de la traîne (−60 dB, sans compter les pertes du transpositeur) ; courte, quelques échos transposés ; 100 s et plus, un halo qui ne finit pas |
| Damping                | 1 à 24000 Hz         | le passe-bas de la boucle : à chaque passage, l'aigu est atténué ; il borne la montée ; bas (1000 à 3000 Hz), le halo reste sombre et ne monte guère ; au-delà de 0,45 fois la fréquence d'échantillonnage, aucun : la montée va jusqu'en haut du spectre et s'y replie (voir « Précautions ») |
| High pass              | 1 à 24000 Hz         | le passe-haut de la boucle : il borne la descente ; 1 Hz : aucun ; 200 à 1000 Hz, une traîne fine, qui siffle ; indispensable avec un intervalle négatif |
| Mix                    | 0 à 100 %            | la part du son traité ; les recettes le mettent à 100 % et mélangent le son sec ailleurs                   |
| Delay min, Delay max   | 0,02 ms à 20 s       | les retards des lignes ; 20 à 150 ms : le halo ; 300 ms à quelques secondes : l'escalier des échos, chacun un intervalle plus haut ; 1 à 10 ms : un résonateur, dont la hauteur glisse avec les transpositions |
| Diffusion              | −2 à 2               | le couplage des lignes (sauf en Hadamard, qui mélange toujours tout) ; voir « La matrice et les deux intervalles » |
| Wow, Wow rate, Wow spread | 0 à 2000 ms, 0,001 à 1000 Hz, 0 à 1 tour | la modulation des retards : un vibrato de plus sur chaque passage ; lent et faible, il épaissit le halo ; rapide (au-delà de 20 Hz), des bandes latérales qui se transposent à leur tour |
| Glide                  | 0 à 10 s             | le glissement des retards vers leurs nouvelles valeurs (un changement de Delay min ou Delay max) |
| Lines                  | 1 à 128              | le nombre minimal de lignes ; plus de lignes, une traîne plus dense ; les recettes l'appellent « thick » |
| Gain 1                 | dB                   | le gain d'entrée                                                                                           |

Shift et Shift 2 n'ont pas d'entrée de modulation. On les change au curseur ou par un script (clés shift et shift2 de
la table de l'effet) : le nouvel intervalle s'applique aussitôt à ce qui passe dans les lignes, la traîne déjà
transposée garde ses hauteurs. Passer d'un intervalle positif à un intervalle négatif renverse le sens des lectures :
un petit saut peut s'entendre.

### La matrice et les deux intervalles

La matrice (cellule 9) décide de ce que deviennent les deux intervalles : elle mélange, ou non, les lignes paires et les
lignes impaires d'un passage à l'autre.

| Matrice     | Les deux intervalles                                                                                                   |
|----------------|------------------------------------------------------------------------------------|
| Hadamard    | à chaque passage, toutes les lignes sont mélangées : les deux intervalles se combinent ; avec +12 et +7, la traîne contient l'octave, la quinte, la douzième (12 + 7), la double octave, la neuvième (7 + 7), etc. : un accord qui se densifie en montant |
| Householder | chaque ligne garde surtout sa propre traîne, et reçoit un peu des autres (la Diffusion règle ce couplage ; vers 0, des lignes presque indépendantes) : les lignes paires montent par Shift, les impaires par Shift 2, en deux escaliers séparés |
| Ring        | les échos passent d'une ligne à une autre, autour des haut-parleurs : la traîne transposée tourne dans l'espace en montant |

Avec l'entrée Input direct, le canal c de la source entre dans la ligne c, et la sortie c est la ligne c. En stéréo et
en Householder avec une faible Diffusion (0,1 à 0,3), le canal gauche (ligne 0, paire) suit Shift et le canal droit
(ligne 1, impaire) suit Shift 2 : avec +12 et −12, la traîne monte à gauche et descend à droite. Sur beaucoup de
haut-parleurs, un haut-parleur sur deux suit chaque intervalle.

Deux intervalles dont la somme fait une octave (+5 et +7) donnent un accord ouvert, dont les sommes retombent sur des
octaves (5 + 7 = 12) : quartes, quintes, octaves. Deux intervalles voisins (+12 et +12,1) donnent une octave qui bat
et se désaccorde peu à peu. Deux intervalles de signes opposés (+12 et −12) écartent la traîne vers les deux extrêmes ;
en Hadamard, ils se compensent aussi : une part de la traîne revient sans cesse à sa hauteur d'origine.

### Les boucles Freeze et Grow

La boucle (cellule 10) a la même signification que dans la Matrix, mais le transpositeur change ce qu'on entend.

En Freeze, l'entrée est coupée, la boucle est sans perte, et l'amortissement et le passe-haut sont hors service. Le
transpositeur, lui, continue : le son figé ne reste pas immobile, il continue de monter (ou de descendre) à chaque
passage. Vers le haut, il atteint le haut du spectre et s'y replie en une matière métallique et grouillante ; vers le
bas, il s'enfonce dans l'infra-grave. Seules les pertes du transpositeur finissent par l'éteindre, l'aigu d'abord. Pour
figer un son sans le transposer, il faut mettre Shimmer à 0 (la Matrix) ; avec des intervalles infimes (±0,05), le son
figé se désaccorde lentement sans changer de registre.

En Grow, la boucle gagne +60 dB par durée Decay et passe par une saturation qui la borne. Avec une Decay courte, la
traîne enfle et sature : une masse qui monte en hurlant. Avec une Decay longue (30 à 200 s), le gain de la boucle
compense à peu près les pertes du transpositeur : la traîne se maintient et monte sans fin, les filtres de la boucle
(qui restent en service en Grow) fixant son registre. C'est le moyen d'obtenir un halo permanent.

### Quelques points de départ

Ces réglages partent des valeurs par défaut du Shimmer ; seuls ceux qui changent sont donnés. Ils sont à écouter d'abord
à faible niveau : certains produisent beaucoup d'énergie dans l'extrême aigu ou l'extrême grave.

| Nom                  | Réglages                                                                                          | Ce qu'on entend                                                                           |
|------------------|--------------------------------------------|--------------------------------------|
| Escalier             | Shimmer 100 ; Delay min 400 ms, Delay max 600 ms ; Decay 20 s ; Damping 12000 Hz                   | chaque écho revient une octave plus haut, distinctement : quatre ou cinq marches, puis l'aigu s'éteint |
| Escalier descendant  | le même, Shift et Shift 2 à −12 ; High pass 60 Hz                                                  | les échos tombent d'octave en octave, jusqu'au grave                                       |
| Gamme                | Shimmer 100 ; Shift et Shift 2 à +2 ; Delay min 150 ms, Delay max 200 ms ; Decay 15 s              | les échos montent par tons, une gamme par tons qui s'élève                                 |
| Accord ouvert        | Shift +5, Shift 2 +7 ; Shimmer 55 ; Decay 12 s                                                     | un accord de quartes et de quintes, qui se remplit en montant                             |
| Écartement           | Householder, Diffusion 0,2 ; Shift +12, Shift 2 −12 ; Shimmer 70 ; High pass 50 Hz ; Input direct  | en stéréo, la traîne monte à gauche et descend à droite                                    |
| Glissando sans fin   | Shimmer 100 ; Shift et Shift 2 à +0,5 ; Grain 300 ms ; Decay 60 s ; Damping 9000 Hz                | une montée continue, qui semble ne jamais finir : chaque passage monte d'un quart de ton, et l'aigu s'éteint pendant que de nouveaux sons montent |
| Chute                | Shimmer 100 ; Shift et Shift 2 à −0,5 ; Grain 300 ms ; Decay 60 s ; High pass 80 Hz                | la même, vers le grave                                                                    |
| Brume                | Shimmer 100 ; Shift +0,08, Shift 2 −0,08 ; Grain 500 ms ; Decay 120 s ; Lines 32                   | une traîne immense qui se désaccorde lentement, comme un chœur flou                       |
| Grésil               | Shimmer 90 ; Shift +24, Shift 2 +31 ; Grain 10 ms ; Damping 16000 Hz ; High pass 400 Hz ; Decay 4 s | une poussière granulaire, scintillante et rugueuse                                         |
| Bourdon              | Shimmer 100 ; Shift et Shift 2 à −36 ; Grain 15 ms ; High pass 25 Hz ; Decay 6 s                   | chaque attaque s'effondre en un grondement granuleux, sous le son                         |
| Résonateur glissant  | Equal (cellule 13) ; Delay min 4 ms ; Shimmer 40 ; Shift et Shift 2 à +1 ; Grain 30 ms ; Decay 10 s | un peigne métallique dont la résonance se brouille et glisse vers l'aigu                   |
| Gel qui monte        | Freeze (après un son) ; Shimmer 100 ; Shift et Shift 2 à +1                                         | le son figé monte de demi-ton en demi-ton, jusqu'à se replier en haut du spectre          |
| Halo permanent       | Grow ; Decay 60 s ; Shimmer 70 ; Damping 6000 Hz ; High pass 150 Hz                                | un halo qui ne s'éteint pas, entretenu par chaque nouveau son                            |

Les recettes Shimmer-… de CMGS-scripts/Algorithms (voir « La bibliothèque d'algorithmes ») sont des points de départ
prêts à l'emploi : on change leurs paramètres sur la ligne Instance de leur fichier, puis on redépose le fichier ; ou à
la main, dans le module Effect qui montre leur effet « sh ».

| Recette        | Shift, Shift 2 | Shimmer | Grain  | Decay | Damping  | High pass | Lignes |
|-----------------|-------------|-------------|----------|----------|------------|----------|---------|
| Shimmer-Ciel   | +12, +12       | 60 %    | 80 ms  | 10 s  | 8000 Hz  | 120 Hz    | 8      |
| Shimmer-Abime  | −12, −12       | 70 %    | 80 ms  | 14 s  | 5000 Hz  | 40 Hz     | 8      |
| Shimmer-Quinte | +12, +7        | 55 %    | 80 ms  | 9 s   | 7000 Hz  | 120 Hz    | 8      |
| Shimmer-Derive | +0,3, −0,3     | 100 %   | 200 ms | 60 s  | 6000 Hz  | 60 Hz     | 16     |
| Shimmer-Givre  | +19, +24       | 80 %    | 15 ms  | 6 s   | 12000 Hz | 200 Hz    | 8      |

### Précautions

Le niveau. Un intervalle positif concentre l'énergie dans l'aigu, un intervalle négatif dans le grave, et la boucle Grow
fait enfler la traîne : le limiteur automatique de l'effet (en service par défaut) borne la sortie, mais il vaut mieux
découvrir un réglage extrême à faible niveau.

Le haut du spectre. Le transpositeur ne filtre pas ce qu'il transpose : un son transposé au-delà de la moitié de la
fréquence d'échantillonnage se replie vers le bas, en sons inharmoniques. Le Damping l'évite (vers 6000 à 12000 Hz pour
une octave) ; sans lui, la traîne se remplit d'une matière métallique, ce qui peut être voulu.

Le bas du spectre. Avec un intervalle négatif, la traîne descend jusqu'à l'infra-grave, que les haut-parleurs
reproduisent mal et que le limiteur prend pour du signal : le High pass (40 à 100 Hz) l'arrête.

La mémoire et le calcul. Le Grain s'ajoute à la mémoire de chaque ligne : un Grain long raccourcit le retard possible
(cellule 11). Le Shimmer coûte un peu plus que la Matrix (deux lectures de plus par ligne et par échantillon). Après un
bypass, il repart du silence.

Les entrées de modulation sont celles de la Matrix : Decay et Damping (en octaves), Diffusion (sauf en Hadamard). Un LFO
lent sur le Damping fait respirer le halo, qui s'éclaire et s'assombrit ; un Random sur la Decay allonge et raccourcit
la traîne au hasard.

