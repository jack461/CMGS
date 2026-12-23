---
title: "CMGS — fragment FiFTyz"
lang: fr-FR
---

# FiFTyz, le plugin spectral (projet)

*Première conception, 19 et 20 décembre 2026. L'auteur a décidé que les traitements spectraux feraient l'objet d'un nouveau
plugin, nommé FiFTyz. Ses inspirations : les GRM Tools spectraux, Soundpaint, et surtout MetaSynth et SPEAR, pour le dessin du
son. Ce chapitre résume ce que leur documentation publique en dit, puis propose une architecture. Seul l'essai de l'étape 0 est
réalisé ; les
choix marqués « proposé » attendent l'avis de l'auteur.*

## L'idée en quelques lignes

FiFTyz transforme le son en une suite de spectres, travaille sur ces spectres, puis refait du son. Il offre trois matières,
que l'on peut écouter ensemble :

1. **La bande.** Le son est gardé dans une mémoire, comme sur une bande magnétique, et des têtes de lecture spectrales
   la parcourent à la vitesse que l'on veut : gel, étirement, flou, retards.
2. **L'image.** Une toile où l'on peint du son : la hauteur est la fréquence, l'horizontale le temps. Elle sert d'instrument,
   ou de filtre pour la bande. C'est la leçon de MetaSynth.
3. **Les traces.** Le son décomposé en lignes, une par partiel, que l'on choisit, déplace, étire ou dessine une à une. C'est
   la leçon de SPEAR.

Et une idée les relie : **la couleur est un lieu**. Dans les trois matières, chaque partie du son a sa place parmi les
haut-parleurs, jusqu'à 128 canaux. MetaSynth ne connaît que la gauche et la droite ; l'auteur de SPEAR souhaitait une position spatiale
par partiel, sans l'avoir réalisée. C'est ce qui convient à un acousmonium.

## Les sources d'inspiration

Cette étude s'appuie sur des pages publiques : présentations, critiques, manuels. Aucun de ces logiciels n'a été essayé ni
décompilé pour l'écrire. Quand un point n'est pas documenté, le texte le dit. FiFTyz reprend des idées, pas du code, ni des
noms, ni des interfaces.

### Les GRM Tools

Les outils spectraux du GRM sont répartis en deux lots.

| Plugin | Ce qu'il fait |
|-----------------|-----------------------------------------------------------------------|
| Contrast | sépare les composantes en fortes, moyennes et faibles, et règle le niveau de chaque groupe, dans une zone de fréquences choisie ; jusqu'à 256 bandes par canal |
| Equalize | 31 curseurs d'un tiers d'octave, que l'on peut dessiner |
| FreqWarp | déplace chaque fréquence selon une courbe dessinée (entrée, sortie) ; jusqu'à 4 096 bandes. Une droite descendante renverse le spectre |
| FreqShift | ajoute une fréquence à toutes les composantes, ou les multiplie |
| Evolution | échantillonne le timbre à intervalles réguliers, au hasard ou sur commande, et passe de l'un à l'autre par interpolation. « Purity » ne garde que les composantes fortes ; « Grain » ajoute du hasard à chacune |
| Fusion | montre un sonagramme qui défile, où l'on pose jusqu'à huit têtes de lecture : leur hauteur filtre, leur inclinaison décale les graves et les aigus, avec réinjection et panoramique |
| Grinder | refait le son avec un nombre réglable de sinusoïdes ; gèle séparément les fréquences et les amplitudes ; peut prendre les unes dans l'entrée et les autres dans un fichier |

Leur interface compte autant que leurs algorithmes : des préréglages entre lesquels on glisse en un temps choisi, un
contrôle à deux dimensions pour les deux réglages principaux, un « élastique » qui ralentit le geste, et une « agitation »
qui fait bouger un réglage au hasard.

**Atelier**, plus récent, n'est pas présenté comme un outil spectral ; ses auteurs ont dit sur un forum que le spectral
viendrait. Deux de ses idées sont à retenir : une modulation qui vise plusieurs instances est calculée séparément pour
chacune, et un traitement s'adapte au nombre de canaux de la piste.

**Ce qui est retenu** : les trois groupes de Contrast, la courbe de FreqWarp, les instantanés d'Evolution, les têtes de
Fusion, la séparation des fréquences et des amplitudes de Grinder. CMGS a déjà l'équivalent des gestes : les interpolations
de la MetaSurface, les modulateurs, les courbes.

### SynthEdit

SynthEdit est un atelier modulaire : on relie des modules sur un plan, on dessine une façade, et l'on exporte un plugin VST3
ou Audio Unit. Pour le spectral, la principale bibliothèque trouvée vient d'un autre auteur : **ESD** (Elena Spectral
Domain), d'environ 200 modules.

Son principe est ce qui nous intéresse. Un module change le son en une suite de **trames spectrales**, dont la taille et le
recouvrement sont libres ; ces trames circulent dans des câbles, d'un module à l'autre, et portent une date ; un dernier
module refait le son. Parmi les modules nommés : enveloppe spectrale, hauteur, décalage de fréquence, pics, lissage des
amplitudes, spectre défini par une formule ou par un dessin, spectre harmonique jusqu'à 200 pics, détection de hauteur.

**Ce qui est retenu** : une trame est un objet qui passe d'un traitement au suivant. Un seul aller et retour par la
transformée de Fourier suffit pour une chaîne entière, au lieu d'un par effet : moins de calcul, moins de retard, et un son
moins abîmé.

### Soundpaint

Soundpaint, de 8Dio, est un lecteur d'instruments échantillonnés. On y combine plusieurs parties, et l'on **croise** deux
sons : une flèche désigne celui qui domine, un curseur règle la quantité. La documentation donne un exemple parlant :
l'attaque d'un piano qui devient la tenue d'un son en dent de scie. Le moteur crée aussi les nuances entre les échantillons
joués doucement et fort, en temps réel.

**La méthode n'est pas publiée.** Rien n'indique même qu'elle soit spectrale. On retient donc ce que l'on entend, pas la
manière : le croisement de l'attaque de l'un et de la tenue de l'autre, le côté dominant, et un timbre qui suit la force du
jeu.

### MetaSynth

MetaSynth (U&I Software) est construit autour de l'image. Trois de ses « salles » nous intéressent.

**Image Synth** joue une image. Chaque point est un oscillateur, ou un échantillon : sa hauteur donne la fréquence, sa
position horizontale le moment, sa luminosité l'amplitude, sa couleur la place (rouge à gauche, vert à droite, jaune au
centre). Trois idées en font un instrument :

- **L'échelle est libre.** Une ligne de l'image n'est pas une fréquence fixe : on choisit des demi-tons, des quarts de ton,
  jusqu'à 300 degrés par octave, une série harmonique ou une gamme personnelle. La même image devient une mélodie, un accord
  ou un bruit selon son échelle.
- **Les brosses sont musicales.** L'une peint un son avec ses harmoniques, une autre une attaque nette suivie d'une chute,
  une autre prolonge, étale, lisse ou sème des grains.
- **Les filtres d'image sont des effets sonores.** Un flou horizontal devient une résonance, une répétition vers la droite un
  écho, vers la gauche un pré-écho ; une grille donne un rythme ; une « carte de déplacement », qui tord une image selon une
  autre, donne des vibratos et des glissandos.

**Image Filter** lit la même image comme un filtre : un gris moyen ne change rien, plus clair amplifie, plus sombre atténue.
L'image d'un son peut ainsi filtrer un autre son, ce qui donne des effets de vocodeur.

**Spectrum Synth** découpe un son en événements. Chacun est un spectre complet (1 024 ou 2 048 composantes, avec leur phase),
qui dure jusqu'au suivant. On change leur ordre, on les retourne, on les étire, et l'on choisit pour chacun une transition
lente, rapide ou nette depuis le précédent. On peut aussi donner à l'un l'enveloppe d'un autre.

Le manuel prévient d'une limite : un son changé en image, puis rejoué, n'est pas fidèle, car l'image perd la phase et arrondit
les fréquences. Pour un travail précis, il renvoie à Spectrum Synth.

### SPEAR

SPEAR (Michael Klingbeil, université Columbia) ne montre pas une image mais des **partiels** : chaque ligne est une sinusoïde
dont la fréquence et l'amplitude évoluent. Sa thèse, publique, décrit tout le programme.

- **L'analyse** cherche les pics de chaque spectre, puis les relie d'une trame à l'autre en prédisant où chaque ligne devrait
  continuer. L'utilisateur ne donne pas une taille de fenêtre, mais une **résolution en hertz** : l'écart entre les composantes
  à séparer. Deux seuils décident de la naissance et de la mort d'un partiel.
- **Les données** sont des lignes brisées : pour chaque point, un temps, une fréquence, une amplitude, une phase. Une minute de
  son peut en compter plus de vingt mille.
- **La sélection** se fait au point, au rectangle, au lasso, par zone de temps ou de fréquence, et les choix s'ajoutent ou se
  retranchent. On peut aussi choisir par une règle : les partiels plus courts qu'une durée, ou plus faibles qu'un niveau.
- **Les gestes** : transposer, décaler en hertz, déplacer, étirer, retourner une zone de fréquences, couper, coller. Un crayon
  dessine de nouveaux partiels ; leur amplitude suit la vitesse de la main. On peut modifier pendant l'écoute, et parcourir le
  son à la souris.
- **L'étirement a deux formes.** L'une étire tout ensemble. L'autre étire chaque partiel depuis son propre début : les attaques
  restent en place et les résonances se chevauchent.
- **La synthèse en temps réel** ne calcule pas les sinusoïdes une à une : elle écrit un petit motif de 9 raies par partiel dans
  un spectre, puis fait une seule transformée inverse. Des centaines de partiels coûtent ainsi très peu.

**Ses limites**, reconnues par l'auteur : un seul canal, et le bruit (un souffle, une consonne) mal représenté par des
sinusoïdes. **Ses souhaits** : un langage de script pour choisir les partiels, et des données en plus pour chaque point, dont une
position en trois dimensions. CMGS a déjà le langage, et Espaces a déjà les positions.

### PaulXStretch

PaulXStretch (Jesse Chappell, d'après Xenakios et l'algorithme de Nasca Octavian Paul) étire un son de façon extrême. Ses
sources sont publiques, sous licence GPL v3 : elles ont été lues pour en comprendre les idées ; aucune ligne n'en sera reprise.

- **L'étirement**, jusqu'à 1 024 fois, avec de très longues fenêtres : on garde les amplitudes de chaque trame, et l'on tire
  toutes les phases au hasard. Il ne reste aucune attaque, seulement une matière lisse.
- **Les attaques rendues.** Un seuil détecte les attaques. À chacune, l'étirement s'interrompt pour la laisser passer à sa
  vitesse, et le temps ainsi avancé est rendu ensuite, peu à peu. La durée totale ne change pas.
- **Une chaîne de modules que l'on réordonne**, chacun avec son bouton marche-arrêt. Voici ceux que FiFTyz n'avait pas prévus :
    - *Harmonics* : ne garde que les harmoniques d'une fondamentale (jusqu'à 100, avec une largeur en centièmes de demi-ton) ;
    - *Tonal vs Noise* : fait pencher le son vers ses raies stables, ou vers son bruit ;
    - *Ratio mix* : ajoute au spectre jusqu'à huit copies transposées, chacune avec son niveau ;
    - *Spread* : élargit chaque raie en fréquence ;
    - *Compressor* : rapproche les niveaux des trames successives ;
    - *Free filter* : un filtre dessiné, que l'on décale, incline, ou remplace par des bandes tirées au hasard.
- **Les battements binauraux** : un léger écart de fréquence entre la gauche et la droite.

**Ce que FiFTyz pourrait en retenir** (proposé) :

| Idée | Dans FiFTyz |
|-------------------------|----------------------------------------------------------------|
| les attaques rendues | un réglage `Onset` des têtes : elles ralentissent le son sans perdre ses attaques. C'est l'apport le plus utile, et la détection sert déjà à `Relais` et aux instantanés |
| Harmonics | un traitement `Comb` : la fondamentale, le nombre d'harmoniques, la largeur ; la fondamentale est modulable |
| Tonal vs Noise | un traitement `Tonal`, de -1 (le bruit) à 1 (les raies). Il donne en direct ce que les traces et leur reste donnent en studio, et chaque moitié peut avoir sa place dans la salle |
| Ratio mix | un traitement `Stack` : huit copies transposées. Dans l'espace, chacune sur son groupe de haut-parleurs |
| Spread | un troisième réglage de `Blur` : l'élargissement des raies, plus fort dans les aigus si on le veut |
| Compressor | un traitement `Level` : utile après un étirement, où les niveaux des trames voisines diffèrent beaucoup |
| le filtre au hasard | un mode de `Curve` : une nouvelle courbe tirée à intervalles réguliers, avec un glissement de l'une à l'autre |
| les battements | généralisés à N canaux : un écart de quelques dixièmes de hertz d'un haut-parleur au suivant, donc un son qui tourne ou qui respire selon la place de l'auditeur |

Deux points demandent une décision. **Les longues fenêtres** : l'étirement extrême vit de fenêtres bien plus longues que les
16 384 échantillons prévus ici. Une seconde à 48 kHz dépasse ce qu'une transformée de JSFX accepte en une fois (32 768 points). Au-delà,
il faudrait la découper, et répartir le calcul sur plusieurs blocs. **La phase au hasard** laisse une modulation du niveau
d'une trame à l'autre ; PaulXStretch la corrige, et FiFTyz devra le faire aussi.

FiFTyz prévoit déjà, en revanche, le gel, le décalage, la transposition, l'ordre libre des traitements et le filtre
dessiné.

### Un mot de REAPER

REAPER est livré avec des effets JSFX spectraux, dont « Spectral Hold » (un gel) et « Spectropaint Filter » (un filtre peint).
Ils montrent que la technique fonctionne dans cet environnement.

## Le chemin du son

Une **voie** est un chemin complet, de l'entrée à la sortie. FiFTyz en aurait quatre, A à D (proposé) : quatre matières indépendantes, ou deux que
l'on croise.

| Étape | Rôle |
|--------------|------------------------------------------------------------------------|
| Bande | garde le son de 1 à 8 canaux d'entrée par voie |
| Image | une toile peinte, jouée comme un instrument ou comme un filtre |
| Traces | des partiels tirés de la bande, importés ou dessinés |
| Têtes | 1 à 8 par voie : elles analysent la bande où l'on veut, à la vitesse et dans la zone de fréquences voulues |
| Traitements | jusqu'à 8 par voie, dans l'ordre que l'on veut |
| Répartition | quelle partie du spectre va sur quel canal de sortie |
| Synthèse | les trames redeviennent du son, 1 à 128 canaux |

```
entrée -> BANDE -> têtes (analyse) ---+
            |                         | (filtre)
            +-> IMAGE ----------------+-> traitements
            +-> TRACES ---------------+       |
                                              |
      sortie <- synthèse <- répartition <-----+
```

### La trame

Une trame est le spectre d'un court instant. C'est un nombre complexe par **raie**, qui contient à la fois l'amplitude et la
phase. En comparant deux trames voisines, on connaît l'avance de la phase, donc la fréquence exacte (le principe du vocodeur de
phase). C'est ce qui permet de lire la bande à n'importe quelle vitesse.

La phase est refaite à la synthèse, de trois façons :

| Phase | Son | Pour |
|-------------|--------------------------------------|-------------------------------------------|
| d'origine | le plus fidèle | filtres et contrastes, sans changement de vitesse |
| continue | net, un peu « vocodeur » | étirement, transposition, gel d'un son tenu |
| au hasard | lisse, sans attaque | flou, nappes, canaux décorrélés |

**Des rotations, pas des angles.** Recalculer chaque phase demande un sinus et un cosinus par raie et par sortie. L'étape 0 a
montré qu'il vaut mieux garder chaque phase sous la forme d'un nombre complexe de module 1, et son avance comme une rotation :
avancer d'une trame est alors une multiplication complexe, que JSFX sait faire en code natif sur tout un spectre
(`convolve_c`). La rotation est calculée une seule fois par trame, et sert à toutes les sorties.
Une phase au hasard, un filtre, une bande de fréquences sont des multiplications du même genre.

### Les tailles

Un seul réglage de taille pour tout le plugin (proposé), car un plugin JSFX n'annonce à REAPER qu'un seul retard à
compenser.

| Fenêtre | Retard à 48 kHz | Écart entre deux raies | Usage |
|-----------|-------------------|---------------------------|---------------------------------------|
| 1 024 | 21 ms | 47 Hz | percussions, jeu en direct |
| 2 048 | 43 ms | 23 Hz | voix |
| 4 096 | 85 ms | 12 Hz | usage général (par défaut) |
| 8 192 | 171 ms | 5,9 Hz | sons graves, nappes |
| 16 384 | 341 ms | 2,9 Hz | gels, textures très lentes |

Le recouvrement est de quatre fenêtres (une trame tous les quarts de fenêtre), avec une fenêtre de Hann à l'analyse et à la
synthèse : la somme de leurs produits est constante. Deux façons de traiter le retard : **Compensé** (`pdc_delay`, pour le
studio) ou **Direct** (REAPER n'est pas prévenu, pour jouer en public).

## La bande et ses têtes

### La mémoire

**La règle, posée par l'auteur** : le spectre complexe ne doit pas tenir plus de place que le son lui-même.

C'est possible, car une transformée ne crée pas de données : N échantillons donnent N/2 nombres complexes, donc N mots, et l'on
revient au son sans perte. Ce qui prend de la place, c'est le **recouvrement**. Pour lire un son à une autre vitesse, il faut une
trame tous les quarts de fenêtre ; chaque échantillon est alors dans quatre trames, et les garder toutes prend quatre fois la
place du son.

| On garde (un canal à 48 kHz) | Mots par minute | Durée possible |
|------------------------------------------------------|-------------------|-------------------|
| le son | 2,9 millions | 46 min |
| ses spectres complexes, sans recouvrement | 2,9 millions | 46 min |
| ses spectres complexes, avec quatre recouvrements | 11,5 millions | 11 min |
| amplitude, fréquence et phase, quatre recouvrements | 17,3 millions | 7 min |

La durée possible est celle d'un seul canal qui occuperait toute la mémoire : 128 millions de mots au plus, la limite de REAPER 7
pour un JSFX, soit 1 Go. La taille de la fenêtre ne change pas ces quantités.

Les deux premières lignes contiennent exactement la même information. Mais des spectres sans recouvrement ne peuvent pas être lus
directement à une autre vitesse : il faudrait d'abord revenir au son. **La bande garde donc le son**, qui est la forme la plus
compacte de son spectre complexe, et chaque tête calcule les trames dont elle a besoin, là où elle se trouve. Mesuré le 20
décembre 2026 : 0,48 % d'un cœur par tête et par canal lu, contre 0,20 % si les trames étaient gardées. On y gagne une position
continue, et le droit de changer la taille de la fenêtre à tout moment.

Ce qui en découle :

- la bande garde 1 minute par voie par défaut, réglable ;
- un petit **cache** de trames, de taille fixe (une dizaine de secondes), sert aux réglages qui lisent plusieurs instants à la fois
  (`Tilt`, `Jitter`, `Spread`). Il ne grandit pas avec la durée du son ;
- l'image et les traces ne modifient pas la bande : l'une est un filtre, les autres une copie ;
- quand on veut fixer un travail sur le spectre, le résultat est réécrit comme du son, et prend la même place.

La bande a trois états : **Enregistre** (elle défile), **Ajoute** (le nouveau son se mélange à l'ancien), **Tient**
(elle ne change plus, et l'on joue avec son contenu).

### Les têtes

| Réglage | Effet |
|-------------------|------------------------------------------------------------------|
| `Pos` | position : un retard derrière l'enregistrement, ou un point de la bande tenue |
| `Speed` | 1 normal ; 0,1 étiré dix fois ; 0 gelé ; négatif à l'envers |
| `Low`, `High` | la zone de fréquences lue |
| `Tilt` | l'inclinaison : les aigus lus avant ou après les graves |
| `Spread` | l'épaisseur : la moyenne de plusieurs trames voisines, donc un flou dans le temps |
| `Jitter` | une dispersion au hasard de la position, raie par raie |
| `Gain`, `Feed` | le niveau, et la part réinjectée dans la bande |

Avec ces seuls réglages, on obtient déjà :

- **le gel** : `Speed` 0 ; avec un peu de `Jitter`, il respire au lieu de rester immobile ;
- **l'étirement** : une bande tenue, lue lentement ;
- **le retard spectral** : plusieurs têtes, chacune dans sa zone ; avec `Tilt`, une attaque devient un glissement ;
- **le nuage** : `Spread` et `Jitter` larges, phases au hasard ;
- **une rétroaction spectrale** : `Feed`, avec une transposition dans la chaîne, monte ou descend sans fin.

### Les instantanés

Un **instantané** est une trame gardée à part, avec un nom. Il y en aurait 32, partagés par les voies (proposé). On les prend
à la main, au hasard, à intervalles réguliers ou à chaque attaque. Une tête peut les lire au lieu de la bande, de trois
façons :

- **une suite**, comme dans Spectrum Synth : chaque instantané a une date et une transition (lente, rapide, nette). On change
  l'ordre, on retourne, on mélange, on étire ;
- **une surface** : les instantanés forment un paysage de timbres où l'on se promène avec un pinceau. C'est la MetaSurface
  d'Espaces, dont les poids s'appliqueraient ici à des spectres ;
- **une échelle de forces** : le timbre suit le niveau de l'entrée. Jouer fort ne rend pas seulement plus fort, mais plus
  brillant ou plus rugueux.

## L'image

### La toile

Une image a des colonnes (le temps) et des lignes (la fréquence). Proposition : jusqu'à 1 024 colonnes et 256 lignes, quatre
images par projet. Elle ne dépend pas de la taille de la fenêtre d'analyse : on peut changer celle-ci sans perdre son dessin.

Chaque case a trois valeurs, qui sont aussi les trois composantes naturelles d'une couleur :

| Couleur | Son |
|----------------|-------------------------------------------------------------------|
| luminosité | le niveau, de noir (rien) à clair (0 dB) |
| teinte | la direction : le tour des teintes est le tour de la salle |
| saturation | la concentration : une couleur vive sort d'un seul point, un gris sort de partout |

Les teintes sont réparties sur les canaux choisis, dans leur ordre, avec une puissance constante entre deux voisins. Les
couleurs des haut-parleurs d'Espaces pourront servir de repère.

### L'échelle

| `Scale` | Les lignes |
|---------------|--------------------------------------------------------------------|
| `Tempered` | 12, 24, 48, 96 degrés par octave |
| `Harmonic` | les multiples d'une fondamentale |
| `Linear` | un écart constant en hertz : des spectres de cloches ou de métal |
| `List` | une gamme donnée par un script, ou les partiels d'un instantané |

Changer l'échelle sans toucher au dessin est un effet en soi. La fondamentale est modulable : toute l'image glisse. L'échelle
tirée d'un instantané est propre à FiFTyz : on peint alors avec les fréquences d'un son réel.

### Ses deux rôles

- **Instrument** : chaque ligne est un oscillateur. L'image est lue à sa vitesse (durée en secondes ou en mesures), en boucle,
  à l'envers, gelée, ou à la souris.
- **Filtre** : chaque ligne multiplie une zone du spectre de la bande. Le gris moyen ne change rien, le clair amplifie, le
  noir supprime. La teinte place ce qui passe ; un gris le laisse sur
  son canal d'origine. La bande elle-même n'est jamais modifiée : effacer le dessin rend le son
  d'origine.

### Peindre

| Brosse | Ce qu'elle fait |
|---------------|--------------------------------------------------------------------|
| `Pen` | un trait net, calé sur la grille si on le veut |
| `Air` | un trait doux, qui naît et meurt progressivement |
| `Harm` | un trait et ses harmoniques, de plus en plus faibles |
| `Strike` | une attaque, puis une chute ; les aigus s'éteignent d'abord |
| `Spray` | des points au hasard |
| `Tail` | prolonge ce qui existe vers la droite |
| `Smear` | étale, et fait glisser les hauteurs |
| `Stamp` | recopie un morceau de l'image |
| `Gain` | éclaircit ou assombrit sans changer la couleur |
| `Place` | change la couleur sans changer le niveau |

Un trait se combine avec ce qui est dessous : le plus fort des deux (par défaut), la somme, la différence ou le produit. Une
brosse peut aussi se répéter à chaque temps de la grille.

### Transformer

Les transformations s'appliquent à toute l'image ou à une sélection, et s'entendent aussitôt.

| Geste | Effet sonore |
|-------------------------------|-----------------------------------------------------|
| flou horizontal, vertical | sons tenus ; sons plus bruités |
| copies vers la droite, vers la gauche | écho ; pré-écho |
| découpe par une grille | rythme, hachage |
| prolonger chaque point | résonance, réverbération |
| contraste | ne garder que l'essentiel, ou faire ressortir le fond |
| retourner, tourner, étirer | à l'envers, en miroir, en glissando |
| tordre selon une autre image | vibratos, ondulations, dislocations |
| tourner les teintes | tout l'espace pivote, sans toucher au son |

Cette dernière transformation, modulée, fait tourner la toile entière dans la salle.

### D'où vient une image

- de la main, ou d'un script ;
- de la bande, ou d'un de ses passages : la conversion n'est pas fidèle, et c'est son intérêt ;
- **d'un fichier** : une photo, une partition, un dessin scanné, déposés sur le module. REAPER sait lire une image et en
  donner les couleurs ; sa luminosité devient le niveau, sa teinte la direction.

L'image est enregistrée avec le projet : trois octets par case, soit 1 Mo au plus, et beaucoup moins pour un dessin
clairsemé, les zones vides n'étant pas écrites.

## Les traces

### Ce qu'est une trace

Une trace est un partiel : une suite de points (temps, fréquence, niveau), et **une place**, qui peut évoluer avec le temps.
Cette dernière donnée n'existe pas dans SPEAR. Elle permet, par exemple, d'éclater une cloche : chacun de ses partiels dans son
haut-parleur, puis tous réunis lentement au centre.

### D'où viennent les traces

1. **D'un fichier de SPEAR.** Il exporte ses analyses dans un format de texte simple, une ligne par partiel, que l'on
   déposerait sur le module. C'est la première étape proposée : on profite d'une analyse éprouvée, et l'on peut travailler les
   traces avant d'avoir écrit la nôtre. L'export dans le même format permettra l'aller et retour.
2. **De la bande**, par notre propre analyse, en tranches de temps dans `@gfx`. Le réglage principal sera la résolution en
   hertz, comme dans SPEAR, car elle se règle à l'oreille. Relier les pics par simple proximité suffira pour commencer ; la
   prédiction viendra si les vibratos sont mal suivis.
3. **Du crayon**, ou d'un script.

### Choisir

Au point, au rectangle, au lasso, par zone de temps ou de fréquence ; avec Shift pour ajouter, Cmd pour retrancher. Et par
règle, en mSL, comme le souhaitait l'auteur de SPEAR. Quelques exemples de règles :

- les partiels de moins de 50 ms : les supprimer nettoie une analyse, ne garder qu'eux donne une poussière de sons ;
- un partiel sur trois, au hasard ;
- ceux qui vibrent, ceux qui montent, ceux qui naissent en même temps ;
- ceux qui sont proches d'un accord donné.

### Agir

| Geste | Effet |
|-----------------------------|-------------------------------------------------------|
| transposer, décaler | l'harmonie est gardée ; ou détruite |
| étirer ensemble | le temps ralentit |
| étirer chacun depuis son début | les attaques restent, les résonances se chevauchent |
| renverser une zone de fréquences | un autre timbre, les mêmes durées |
| accorder | chaque partiel glisse vers une note, en gardant ses fluctuations |
| disperser | départs et hauteurs tirés au hasard autour de leur valeur |
| mélanger deux sons | les partiels proches glissent de l'un à l'autre, les autres se croisent en fondu |
| placer | par fréquence, par ordre de naissance, au hasard, à la main |

Un partiel très étiré et isolé devient un événement : avec quelques centaines de traces, on compose plus qu'on ne filtre.

### Le bruit

Les traces rendent mal le souffle et les attaques. Le **reste**, ce que les traces n'expliquent pas, demeure dans la bande : on
le retrouve en y éteignant les zones couvertes par les traces. Les deux s'écoutent ensemble, ou séparément. Jouer les partiels
à gauche et le reste à droite, ou l'un devant et l'autre partout, est déjà une pièce d'espace.

### La synthèse

Elle suit la méthode de SPEAR : un motif de 9 raies par partiel, ajouté au spectre de chaque canal où il sonne. Comme la
fréquence est fixe pendant une trame, les variations rapides demandent une fenêtre courte : 512 dans SPEAR, 1 024 proposés ici.
Cette fenêtre est indépendante de celle de la bande, et les traces sont retardées pour rester en phase avec elle. Pour 500
partiels et 188 trames par seconde, cela fait environ 850 000 raies par seconde, contre 24 millions d'échantillons pour 500
oscillateurs. L'image jouée comme un instrument utilise le même moteur.

## Les traitements

Chaque traitement reçoit une trame et en rend une. L'ordre est libre, comme dans ESD.

| Nom | Effet | Réglages |
|----------------|----------------------------------------|----------------------------------|
| `Curve` | filtre dessiné | une courbe, sa profondeur |
| `Contrast` | trois groupes : fort, moyen, faible | deux seuils, trois niveaux |
| `Shift` | fréquences décalées ou multipliées | en Hz, en demi-tons |
| `Warp` | fréquences déplacées selon une courbe | une courbe, sa profondeur |
| `Blur` | amplitudes lissées | en temps, en fréquence |
| `Pure` | ne garde que les raies les plus fortes, ou toutes sauf elles | leur nombre, de 1 à 2 048 |
| `Bands` | résolution réduite, une seule valeur par bande | nombre de bandes |
| `Hold` | gèle les amplitudes, ou les fréquences | deux quantités séparées |
| `Scatter` | hasard propre à chaque raie | en amplitude, en fréquence |
| `Tune` | attire les raies vers un accord ou une gamme | les notes, la force |
| `Formant` | déplace l'enveloppe sans la hauteur, ou l'inverse | en demi-tons |
| `Cross` | croise avec une autre voie | voir ci-dessous |

Conformément au goût de l'auteur pour les effets extrêmes, les plages seront très larges : `Pure` à une seule raie réduit le
son à une sinusoïde qui le suit ; `Bands` à 3 bandes n'en laisse qu'un souvenir ; `Tune` à pleine force change un bruit de
rue en accord.

### Le croisement

`Cross` prend l'**enveloppe** (la forme générale du spectre) et le **détail** (les raies) dans deux voies différentes.

| Mode | Résultat |
|--------------|-------------------------------------------------------------------|
| Vocodeur | l'enveloppe de B sur le détail de A |
| Mélange | le spectre va de A à B : les amplitudes en dB, les fréquences des raies associées |
| Relais | l'attaque de A, puis la tenue de B, comme dans l'exemple de Soundpaint |
| Minimum | seulement ce que les deux ont en commun |
| Différence | ce que A contient et que B n'a pas |

Le « Relais » demande de repérer les attaques : une hausse soudaine de l'énergie sur beaucoup de raies à la fois. Ce repérage
sert aussi à prendre les instantanés, et à remettre les phases à leur valeur d'origine pour garder la netteté des
percussions.

## Le spectre dans l'espace

La répartition décide, pour chaque raie, sur quels canaux elle sort et avec quels gains.

| `Spat` | Répartition |
|-------------|--------------------------------------------------------------------|
| `Copy` | tout le spectre sur chaque canal, avec des phases différentes : une nappe immense à partir d'un son mono |
| `Freq` | les graves d'un côté, les aigus de l'autre, en bandes plus ou moins larges |
| `Level` | les trois groupes de `Contrast` vers trois ensembles de haut-parleurs |
| `Random` | chaque bande sur un canal tiré au hasard, renouvelé plus ou moins vite |
| `Turn` | les bandes tournent, chacune à sa vitesse |
| `Paint` | la place donnée par l'image ou par les traces |

Le passage d'une raie d'un canal à un autre se fait sur au moins deux trames, à puissance constante. Une répartition trop
fine (chaque raie seule) affaiblit les attaques et donne un son « aquatique » : la largeur minimale des bandes sera
réglable, avec un tiers d'octave par défaut.

**Avec Espaces.** FiFTyz ne connaît que des canaux numérotés, comme les lecteurs. Pour de vraies positions en trois
dimensions, ses sorties vont dans un projecteur d'Espaces : 16 bandes de fréquences deviennent 16 sources mobiles.

## L'écran

Un seul grand module, la **toile**, superpose les trois matières : le sonagramme de la bande en gris, l'image en couleurs, les
traces en lignes. Chacune peut être montrée, cachée, verrouillée, écoutée seule. Le temps est en abscisse, la fréquence en
ordonnée, sur l'échelle choisie. Un pad à côté donne les brosses, les outils de sélection et les transformations.

- L'écoute à la souris : en glissant sur la toile, on entend l'instant touché, à la vitesse du geste.
- Toute modification s'entend pendant la lecture.
- L'annulation garde les zones et les partiels modifiés, sur plusieurs niveaux.
- Les calculs longs (flou d'une image entière, analyse en traces) se font par tranches, sans bloquer l'affichage.

Les scripts mSL pourront peindre, tracer, choisir et transformer avec des valeurs exactes : une image ou un ensemble de traces
peut ainsi être calculé de bout en bout.

## Dans CMGS

| Besoin | Ce qui existe |
|-------------------------------|------------------------------------------------------|
| modules, onglets, pads, menus, thèmes | l'interface commune aux cinq applications |
| réglages en mSL, exports | `settings(data(…))`, module Settings |
| courbes (`Curve`, `Warp`) | `mSL_Curves`, commune à Espaces et Interstys |
| modulations | `mSL_Modulators`, une valeur par trame suffit |
| surface d'instantanés | `Espaces-MetaSurface`, à rendre commune |
| couleurs (teinte, saturation, luminosité) | `prgb_to_hsv` et `hsv_to_prgb`, déjà communes |
| fichiers déposés sur le plugin | comme les scripts et les clips |
| VU-mètre et limiteur | `GM-Meters` ; le limiteur est indispensable avec `Feed` |
| automation | des sliders génériques, comme Interstys |
| commandes du Game Master | un départ d'effets des lecteurs (chapitre précédent, 22.3.3) |

À attribuer avant le premier code : une plage de numéros de paramètres, une plage de codes d'erreur à quatre chiffres, une
étiquette pour les cellules et les exports (`ffz`, proposé).

## Les limites de JSFX

- **La transformée** (`fft`, `fft_real`) va de 16 à 32 768 points. Son tampon ne doit pas traverser une limite de 65 536
  mots : chacun sera aligné. Le résultat doit être divisé par la taille.
- **Un seul cœur.** Une instance calcule tout dans le fil audio. Plusieurs instances sur des pistes différentes peuvent se
  répartir sur plusieurs cœurs.
- **Les pointes de calcul.** Avec une fenêtre de 4 096, une trame arrive d'un coup tous les 1 024 échantillons. Si tous les
  canaux calculent la leur en même temps, un seul bloc audio supporte toute la charge. Chaque entrée aura donc son propre
  moment, et ses sorties seront calculées avec elle.
- **Le dessin n'utilise pas de calcul audio.** Peindre se fait dans `@gfx`, qui tourne en même temps que le son : une case ou un
  point doit toujours être écrit d'un seul coup, et un partiel retiré seulement après que le son l'a quitté.
- **Le coût.** La transformée est du code natif, donc rapide ; ce sont les boucles EEL2 sur les raies qui coûtent. Il faut les
  remplacer partout où c'est possible par les fonctions natives : `convolve_c`, `memcpy`, `memset`.

Deux économies sont prévues : une voie silencieuse ne calcule rien ; les réglages sont calculés une fois par trame, et non à
chaque échantillon.

## Ce que l'étape 0 a mesuré

L'effet d'essai (`CMGS-aux/tools/fiftyz-step0`) a été écrit et mesuré le 20 décembre 2026, sur un Apple M1 Max, à 48 kHz, par
blocs de 512, avec une fenêtre de 4 096. La pointe est le bloc le plus long, en part de sa durée.

| Configuration | Part d'un cœur | Pointe |
|-----------------------------------------------------|------------------|-------------|
| filtre, 8 entrées, 64 sorties | 14 % | 15 % |
| phase continue, 8 entrées, 64 sorties, boucles EEL2 | 36 % | 41 % |
| la même, `convolve_c` | 16 % | 20 % |
| phase continue, 8 entrées, 128 sorties | 27 % | 34 % |
| phase au hasard, 8 entrées, 128 sorties | 25 % | 28 % |
| 500 partiels sur 8 canaux | 4 % | 5 % |
| 2 000 partiels sur 64 canaux | 19 % | 21 % |
| 32 entrées, 128 sorties, 2 000 partiels | 64 % | 75 % |

Sauf la deuxième, toutes ces lignes utilisent les fonctions natives. Le son est juste : une chaîne qui ne change rien rend le
son d'entrée à -200 dB près ; un partiel isolé sort au niveau voulu, et le reste est à -94 dB.

Ce que l'on en retient :

- **Les fonctions natives** divisent par sept le travail sur les raies pour 64 sorties (de 21,7 % à 3,0 % d'un cœur). Ce qui
  coûte ensuite, ce sont les fenêtres et l'addition des trames, qui restent en EEL2.
- **La taille de la fenêtre** ne change presque pas le coût moyen.
- **Les pointes** : avec 8 entrées et 32 sorties, calculer tout ensemble donne une pointe de 19 % ; chaque entrée à son moment,
  11 %. Étaler aussi les sorties n'apporte rien de plus, et ajoute un quart de fenêtre de retard.
- **L'espacement des tampons** des canaux ne doit pas être une puissance de deux : le cache du processeur les gère alors mal, et
  les entrées et sorties de 64 canaux coûtent deux fois plus.
- **`mdct`**, l'autre transformée de JSFX, coûte moins encore (8 % pour 64 sorties). Elle convient aux filtres, mais n'a pas de
  phase : ni gel, ni étirement. Elle est limitée à 4 096 points.

**Un fichier long.** Cinq minutes de stéréo, à 24 bits, sont lues en 0,2 s (le fichier étant déjà dans le cache du disque) et
analysées en entier en 0,9 s. Ni la lecture ni l'analyse ne sont donc un obstacle : la limite est la mémoire. Avec 23 minutes de
stéréo, ou près de 6 minutes en 8 canaux, elle est pleine, sans rien laisser au reste ; un fichier plus long se jouerait
morceau par morceau, comme dans le FilePlayer.

**Pas encore mesuré** : les traitements, l'image, la recherche des partiels. Une transposition ou un accord demandent les angles, donc un
sinus et un cosinus par raie, une fois par trame. Il faut garder de la marge, d'autant que tous les ordinateurs ne sont pas aussi
rapides.

## Les étapes

Le dessin vient tôt, comme le souhaite l'auteur.

| Étape | Contenu | Ce que l'on peut déjà faire |
|---------|-------------------------------------------|------------------------------------|
| 0 | fait : un effet d'essai, analyse, synthèse, partiels ; mesure du coût | décider des capacités |
| 1 | le squelette CMGS, une voie, la bande, une tête, les trois phases, le sonagramme | gel, étirement, flou |
| 2 | l'image : échelles, cinq brosses, les deux rôles, la teinte comme lieu | peindre du son dans l'espace |
| 3 | les transformations, les autres brosses, l'import d'images | échos, rythmes, photos |
| 4 | les traces importées de SPEAR : affichage, sélection, gestes, places | éclater un son |
| 5 | l'analyse en traces, le crayon, les règles en mSL, le reste | tout faire sans SPEAR |
| 6 | les traitements et la répartition automatique | l'essentiel des effets en direct |
| 7 | les instantanés (suite, surface), plusieurs têtes, réinjection | paysages de timbres |
| 8 | quatre voies, `Cross`, modulations | croisements, effets extrêmes |

Les essais automatiques vérifieront d'abord qu'une chaîne vide, avec la phase d'origine, rend le son d'entrée avec le retard
annoncé et une erreur inférieure à -100 dB ; puis qu'une sinusoïde gelée, étirée ou transposée a la fréquence et le niveau
attendus ; enfin, qu'une case peinte sonne à la fréquence, au niveau et sur les canaux voulus.

Comme pour les opérations du FilePlayer, il est conseillé de ne commencer l'étape 1 qu'après la version 1.0.

## Les décisions

**Prises par l'auteur, le 20 décembre 2026 :**

- les trois matières, la bande, l'image et les traces, réalisées par étapes ;
- la couleur est un lieu : la teinte donne la direction, la saturation la concentration, la luminosité le niveau ;
- l'image d'abord, puis les traces ;
- FiFTyz est un outil de studio d'abord : la fenêtre de 4 096 par défaut, un retard compensé par REAPER ;
- il enregistre son entrée dans un premier temps ; le chargement d'un fichier viendra ensuite ;
- le spectre gardé ne tient pas plus de place que le son : la bande garde le son, analysé à la demande.

**À prendre :**

1. **L'import de SPEAR** avant notre propre analyse (proposé) ?
2. **Les capacités** : quatre voies, 8 canaux analysés par voie, jusqu'à 128 canaux de sortie, des images de 1 024 sur 256 : est-ce
   le bon ordre de grandeur ? L'étape 0 montre que c'est possible sur un M1 Max, sans les
   traitements.
3. **La chaîne** : des traitements en série dans chaque voie (proposé), ou un patch libre, avec des câbles spectraux, comme dans
   Interstys ?
4. **Les apports de PaulXStretch** (23 décembre 2026) : `Onset`, `Comb`, `Tonal`, `Stack`, `Level`, le hasard de `Curve`, les
   battements sur N canaux. Proposition : `Onset` à l'étape 1, avec l'étirement ; les autres à l'étape 6. Faut-il des fenêtres
   d'une seconde et plus ?

## Les documents consultés

Pages lues les 19 et 20 décembre 2026 :

- GRM Tools : Sound On Sound, « INA GRM Tools 3 » (soundonsound.com/reviews/ina-grm-tools-3) ; MIX, « GRM Tools ST »
  (mixonline.com) ; les fiches « Spectral Transform » et « Evolution » de KVR Audio (kvraudio.com).
- Atelier : sa documentation (mqtthiqs.github.io/at-doc) ; Sound On Sound (soundonsound.com/reviews/grm-tools-atelier) ; un
  extrait du forum de KVR Audio.
- SynthEdit : synthedit.com ; la bibliothèque ESD (elenadesign.eu/esd).
- Soundpaint : sa foire aux questions (soundpaint.com/a/faqs) et son glossaire. Son manuel n'a pas pu être lu.
- MetaSynth : son manuel (uisoftware.com/metasynth-manual), pour les salles Image Synth, Image Filter et Spectrum Synth ; Sound
  On Sound (soundonsound.com/reviews/ui-software-metasynth-xx-ctx).
- SPEAR : son site (klingbeil.com/spear) ; la thèse de son auteur, « Spectral Analysis, Editing, and Resynthesis: Methods and
  Applications », 2009 (klingbeil.com/data/Klingbeil_Dissertation_web.pdf), chapitres 3 à 5.
- PaulXStretch, lu le 23 décembre 2026 : sa présentation et ses sources (github.com/essej/paulxstretch).
- JSFX : la référence de REAPER (reaper.fm/sdk/js/advfunc.php et vars.php).
