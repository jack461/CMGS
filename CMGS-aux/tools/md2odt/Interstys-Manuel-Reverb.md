---
title: "Interstys — la Reverb"
lang: fr-FR
---

# Le module Effect

## Reverb

La Reverb est une réverbération bâtie sur la Matrix. Elle va de la salle naturelle aux espaces impossibles : petites
pièces qui sonnent comme du métal, cathédrales sans fond, canyons aux échos distincts, nuages sans attaque, traînes
coupées net ou qui montent à rebours, espaces qui s'étirent, se figent ou enflent.

La Reverb a le pad, les clés et les curseurs de la Matrix (voir « Matrix »). Ses valeurs par défaut sont celles d'une
salle : Hadamard, Decay 3 s, Damping 5000 Hz, Mix 35 %, retards de 25 à 90 ms, High pass 40 Hz, Input fold, Wow 0,3 ms
à 0,4 Hz, 16 lignes au moins, Predelay 20 ms, Size 1, Diffuse 0,7, 4 étages, Density 0,5, Early 0,4, Bass 1, traîne
Normal.

### Le principe

Le son traverse quatre étages, que les réglages façonnent un par un :

| Étage                  | Ce qu'il fait                                                                                                        | Réglages                         |
|--------------------|--------------------------------------------------------|------------------------|
| le pré-retard          | retarde le début de la réverbération : la traîne se détache du son direct                                   | Predelay                         |
| les premières réflexions | huit échos par canal, lus après le pré-retard, de 5 à 80 ms (multipliés par la taille), décroissants, de signes tirés au hasard, la moitié lue sur le canal voisin : ils situent la source dans un espace avant que la traîne ne s'installe | Early, Size, la graine (cellule 12) |
| les diffuseurs         | des filtres passe-tout en série (0 à 8 étages, de 1,3 à 11 ms multipliés par la taille, différents pour chaque canal) : ils étalent chaque attaque avant qu'elle n'entre dans le réseau | Diffuse, cellule 20, Size        |
| le réseau              | les retards bouclés de la Matrix, chaque ligne avec en plus un passe-tout qui densifie la traîne ; à chaque passage, l'amortissement éteint l'aigu, le passe-haut le grave, et les graves (au-dessous de 250 Hz environ) ont leur propre durée | Decay, Damping, High pass, Bass, Density, Delay min, Delay max, Lines, la matrice, Size |

La sortie est le son direct (1 − Mix) plus le son traité (Mix) : les premières réflexions et la traîne. Avec l'entrée
Input fold (cellule 14, par défaut), chaque canal nourrit plusieurs lignes, et chaque haut-parleur garde sa propre traîne,
même avec beaucoup de lignes.

La taille (Size) multiplie tous les retards internes : les lignes, les passe-tout des lignes, les diffuseurs, les
premières réflexions, mais pas le pré-retard. La durée de décroissance (Decay) reste la même : une petite taille donne
beaucoup de passages très rapprochés, une grande taille peu de passages très espacés. C'est le réglage qui change le
plus le caractère de l'espace : vers × 0,01, la traîne devient une résonance métallique, un peigne serré qui sonne comme
un tube ou une plaque ; vers × 10 et au-delà, les échos se séparent, et l'espace devient un canyon.

### Le pad et les réglages

Le pad ajoute trois cellules à celles de la Matrix :

| Cellule | Rôle                                                                                                                          |
|----------|------------------------------------------------------------------------------------------|
| 20      | le nombre d'étages de diffusion, de 0 à 8 (clic gauche : +1 ; clic droit : −1) ; 0 : les attaques entrent telles quelles dans le réseau, ses premiers échos restent distincts |
| 21      | le pré-retard le plus long possible (« Pre. max ») : la mémoire des pré-retards est partagée entre les canaux, plus de canaux donnent un pré-retard maximal plus court |
| 22      | la traîne, « Tail Normal », « Tail Gate » ou « Tail Swell » (clic gauche : la suivante ; clic droit : menu) ; voir « La traîne : Normal, Gate, Swell » |

Les curseurs, ceux de la Matrix et ceux qui sont propres à la Reverb :

| Réglage            | Plage               | Effet ; aux extrêmes                                                                                          |
|------------------|------------------|----------------------------------------------------------------|
| Decay              | 0,01 à 1000 s       | la durée de la traîne (−60 dB) ; 0,1 à 0,5 s : une pièce ; 2 à 4 s : une salle ; 10 s et plus : une église, un espace sans fond ; plusieurs minutes : un espace presque gelé |
| Damping            | 1 à 24000 Hz        | le passe-bas de la boucle : l'aigu s'éteint plus vite que le reste ; 2000 à 4000 Hz : une traîne sombre, de pierre, de velours ; au-delà de 0,45 fois la fréquence d'échantillonnage : aucun, une traîne brillante, métallique |
| High pass          | 1 à 24000 Hz        | le passe-haut de la boucle ; 1 Hz : aucun ; 200 à 800 Hz : une traîne fine, qui siffle, sans corps |
| Bass               | × 0,1 à × 10        | la durée des graves, relative à Decay ; 2 : une salle chaude ; 0,5 : une traîne claire ; 10 : un grondement qui reste longtemps après le reste ; 0,1 : les graves disparaissent presque aussitôt |
| Predelay           | 0 à 2000 ms         | le temps entre le son direct et la réverbération (au plus le « Pre. max » de la cellule 21) ; 10 à 60 ms : une grande salle ; au-delà de 100 ms : un écho, puis la traîne ; il glisse vers sa nouvelle valeur pendant le Glide |
| Size               | × 0,01 à × 100      | le facteur de tous les retards internes (voir ci-dessus) ; les retards les plus longs sont bornés par la mémoire des lignes (cellule 11) |
| Diffuse            | −0,99 à 0,99        | le coefficient des diffuseurs ; près de 0 : les attaques restent nettes, on entend leurs premiers échos ; vers ±0,7 et au-delà : elles se fondent en un souffle lisse ; ±0,99 : chaque attaque devient un long frottement |
| Density            | −0,99 à 0,99        | le coefficient du passe-tout de chaque ligne ; 0 : la traîne de la Matrix, granuleuse au début ; vers ±0,9 : elle se remplit très vite, lisse, sans aspérité |
| Early              | 0 à 1               | le niveau des premières réflexions ; 0 : la traîne seule, sans lieu ; 0,6 à 1 : une pièce nette, proche, ou un rebond marqué quand la taille est grande |
| Tail time          | 10 à 10000 ms       | Gate : le temps où la traîne reste ouverte après le son ; Swell : la durée de sa montée |
| Threshold          | −80 à 0 dB          | Gate, Swell : le niveau du son d'entrée qui ouvre la traîne, ou qui la déclenche |
| Delay min, Delay max | 0,02 ms à 20 s    | les retards des lignes (à la taille 1) ; leur rapport règle l'étalement des échos |
| Lines              | 1 à 128             | le nombre minimal de lignes (16 par défaut) ; 32 à 64 : une traîne plus dense et plus large, qui coûte plus |
| Wow, Wow rate, Wow spread | 0 à 2000 ms, 0,001 à 1000 Hz, 0 à 1 tour | la modulation des retards ; 0,3 à 2 ms à moins de 1 Hz : une traîne vivante, qui ondule doucement ; plusieurs millisecondes : elle se désaccorde, chante |
| Glide              | 0 à 10 s            | le glissement des retards, du pré-retard et de la taille vers leurs nouvelles valeurs |
| Mix                | 0 à 100 %           | la part du son traité ; les recettes le mettent à 100 % et mélangent le son sec ailleurs |

La matrice (cellule 9) et la Diffusion agissent comme dans la Matrix : Hadamard (par défaut) mélange toutes les lignes à
chaque passage, la traîne la plus dense ; Householder garde à chaque ligne sa propre traîne ; Ring fait tourner les échos
d'une ligne à la suivante, autour des haut-parleurs. La répartition des retards (cellule 13) aussi : Equal met toutes les
lignes au même retard (le passe-tout de chaque ligne garde le sien : la traîne reste moins métallique que celle de la
Matrix).

### La traîne : Normal, Gate, Swell

En Normal, la traîne suit le son et s'éteint d'elle-même, selon la durée Decay. Les deux autres modes la découpent selon
le niveau du son d'entrée (son enveloppe : le plus fort de ses canaux, qui retombe en 50 ms environ). Ils agissent sur
tout le son traité, premières réflexions comprises ; le son direct n'est pas touché.

| Traîne | Effet                                                                                                                            |
|----------|------------------------------------------------------------------------------------------|
| Normal | la réverbération habituelle                                                                                                      |
| Gate   | la traîne s'ouvre (en 1 ms) quand le son dépasse Threshold, reste ouverte tant qu'il le dépasse, puis pendant Tail time, et se ferme en 15 ms : la traîne est coupée net dès que le son s'arrête ; c'est la réverbération « gatée » des batteries des années 1980, ou une pièce qui se referme |
| Swell  | à chaque attaque (le son dépasse Threshold), la traîne monte depuis le silence pendant Tail time (en carré : lentement, puis de plus en plus vite), puis elle est coupée net ; elle reste muette jusqu'à ce que le son redescende de 6 dB sous Threshold : l'attaque suivante la déclenche à nouveau ; c'est l'effet d'une réverbération à l'envers, qui gonfle vers un sommet et s'arrête |

Une Decay longue sous un Gate court donne une traîne dense et brève, qui garde toute son énergie jusqu'à la coupure ;
une Decay courte sous un Gate long donne une traîne qui s'éteint avant la coupure : le Gate n'a plus d'effet. En Swell,
une Tail time de 500 à 2000 ms et une Decay au moins aussi longue donnent les montées les plus nettes ; un son continu, qui
ne redescend pas 6 dB sous Threshold, ne déclenche qu'une montée, puis le silence jusqu'à ce qu'il redescende.

### Les boucles et la taille en mouvement

La boucle (cellule 10) a la même signification que dans la Matrix. En Freeze, l'entrée et les premières réflexions sont
coupées, la boucle est sans perte, et ses filtres (Damping, High pass, la durée propre des graves) sont hors service : la
traîne se fige, et tient aussi longtemps qu'on veut. Avec un peu de Wow (1 à 3 ms, très lent), le son figé continue de
bouger, comme une nappe. En Grow, la boucle gagne +60 dB par durée Decay et passe par une saturation qui la borne : la
traîne enfle en une masse saturée ; avec une Decay longue (20 à 60 s), elle monte lentement.

La taille peut être modulée : la troisième entrée de modulation de la Reverb est Size (en octaves : avec Size depth à 1,
une source qui va de −1 à 1 fait varier la taille de la moitié au double). Tous les retards s'étirent ou se contractent
ensemble, et la hauteur de la traîne glisse pendant le changement, comme une bande qui ralentit ou accélère ; le Glide
règle la douceur de ce glissement. Un LFO très lent donne une traîne qui ondule ; un Random en marches, avec un Glide
d'une seconde, des glissandos de la traîne à chaque saut. Les deux autres entrées, Decay et Damping (en octaves),
allongent la traîne ou l'assombrissent au rythme de leur source. La Reverb n'a pas d'entrée Diffusion : si une troisième
entrée est branchée, elle le reste quand on passe à la Matrix ou au Shimmer, où elle devient Diffusion.

### Quelques points de départ

Ces réglages partent des valeurs par défaut de la Reverb (Mix à 100 % pour les entendre seuls) ; seuls ceux qui changent
sont donnés. Les extrêmes sont à écouter d'abord à faible niveau.

| Nom                  | Réglages                                                                                          | Ce qu'on entend                                                                           |
|------------------|--------------------------------------------|--------------------------------------|
| Petite pièce         | Decay 0,6 s ; Size 0,3 ; Predelay 2 ms ; Early 0,7 ; Damping 8000 Hz                              | une pièce boisée, proche                                                                   |
| Boîte de métal       | Decay 3 s ; Size 0,03 ; cellule 20 à 0 ; Diffuse 0 ; Density 0 ; Damping 24000 Hz                  | une résonance de tôle, serrée, qui sonne longtemps                                        |
| Canyon               | Size 20 ; Predelay 150 ms ; Decay 12 s ; Early 0,8 ; Diffuse 0,2 ; cellule 20 à 1 ; Density 0,1   | des échos distincts qui rebondissent, de plus en plus lointains                           |
| Cathédrale sans fond | Decay 60 s ; Size 3 ; Predelay 60 ms ; Damping 3000 Hz ; Bass 2 ; Lines 32                         | un espace immense, sombre, dont la traîne ne finit pas                                    |
| Batterie gatée       | Gate ; Tail time 200 ms ; Threshold −25 dB ; Decay 2 s ; Size 0,8 ; Early 0,8 ; Density 0,8        | une traîne dense et brève, coupée net : le son des batteries des années 1980               |
| À l'envers           | Swell ; Tail time 1500 ms ; Threshold −30 dB ; Decay 6 s ; Predelay 0 ; Early 0                    | chaque attaque fait gonfler la traîne jusqu'à un sommet, puis tout s'arrête               |
| Nuage                | Size 8 ; Diffuse 0,95 ; cellule 20 à 8 ; Density 0,95 ; Decay 30 s ; Early 0 ; Wow 2 ms à 0,2 Hz   | un nuage sans attaque ni écho, qui flotte                                                 |
| Nappe gelée          | Freeze (après un son) ; Wow 3 ms à 0,1 Hz ; Lines 32                                               | le son figé, qui bouge lentement, comme une nappe                                         |
| Bande qui ralentit   | entrée Size : un LFO Sine à 0,05 Hz, Size depth 1 ; Glide 2 s ; Decay 8 s                          | la traîne glisse lentement vers le grave, puis remonte                                    |
| Grondement           | Bass 10 ; Decay 4 s ; Damping 2000 Hz ; Size 2                                                     | un grondement grave qui reste longtemps après le reste de la traîne                       |
| Verre                | Bass 0,1 ; High pass 400 Hz ; Damping 24000 Hz ; Decay 8 s ; Size 0,5                              | une traîne fine et claire, sans corps, qui siffle                                         |
| Masse qui enfle      | Grow ; Decay 20 s ; Size 2 ; Damping 4000 Hz                                                       | une masse saturée qui monte lentement à chaque son                                        |
| Tourbillon           | Ring (cellule 9) ; Diffusion 2 ; Input direct ; Size 4 ; Decay 10 s ; sur beaucoup de haut-parleurs               | les échos passent d'un haut-parleur à l'autre et tournent autour de l'auditeur           |

Les recettes Reverb-… de CMGS-scripts/Algorithms (voir « La bibliothèque d'algorithmes ») sont des points de départ
prêts à l'emploi : on change leurs paramètres sur la ligne Instance de leur fichier, puis on redépose le fichier ; ou à
la main, dans le module Effect qui montre leur effet « rv ».

| Recette           | Decay | Size  | Predelay | Damping | Bass  | Early | Particularité                                     |
|-----------------|----------|-------|------------|-------------|--------|---------|------------------------|
| Reverb-Salle      | 2,2 s | 1     | 25 ms    | 6000 Hz | 1,3   | 0,5   | le point de départ des autres                      |
| Reverb-Cathedrale | 9 s   | 3     | 60 ms    | 3500 Hz | 1,8   | 0,3   | 32 lignes, Wow 0,5 ms                              |
| Reverb-Boite      | 4 s   | 1,5   | 5 ms     | 9000 Hz | 1     | 0,6   | Gate, 250 ms, −30 dB                               |
| Reverb-Gel        | 300 s | 2     | 40 ms    | 4000 Hz | 2     | 0,2   | 32 lignes, Wow 1 ms à 0,15 Hz ; Freeze à la main   |
| Reverb-Spirale    | 6 s   | 1,5   | 20 ms    | 6000 Hz | 1     | 0     | un LFO à 0,07 Hz sur Size                          |
| Reverb-Respire    | 5 s   | 2     | 0 ms     | 7000 Hz | 1     | 0     | Swell, 900 ms, −35 dB                              |
| Reverb-Nuage      | 20 s  | 8     | 300 ms   | 5000 Hz | 1,5   | 0     | 64 lignes, 8 étages, Diffuse 0,95, Density 0,9     |

### Précautions

Le niveau. Une petite taille sans diffusion concentre l'énergie sur quelques fréquences de résonance, une Decay très
longue l'accumule, et la boucle Grow fait enfler la traîne : le limiteur automatique de l'effet (en service par défaut)
borne la sortie, mais il vaut mieux découvrir un réglage extrême à faible niveau.

La mémoire. Le pré-retard le plus long possible dépend du nombre de canaux (cellule 21) ; le retard le plus long des
lignes, multiplié par la taille, est borné par leur mémoire (cellule 11) : avec beaucoup de lignes et une grande taille,
les retards les plus longs sont raccourcis.

Le calcul. La Reverb coûte un peu plus que la Matrix : un passe-tout de plus par ligne et, par canal, les diffuseurs et
huit lectures pour les premières réflexions ; ses lignes prennent une fois et demie la mémoire de celles de la Matrix.
Beaucoup de lignes sur beaucoup de canaux pèsent lourd. Après un bypass, la Reverb repart du silence.
