---
title: "CMGS — fragment CMGS Tools"
lang: fr-FR
---

# CMGS Tools : des outils faits avec CMGS (projet)

*Première réflexion, 29 décembre 2026, à la demande de l'auteur. Le constat vient de lui : parmi les « tutoriels » écrits
jusqu'ici, certains montrent un concept, d'autres, comme les Grains, sont déjà de vrais outils. Ce chapitre propose ce
qu'est un outil, comment on en construit un, et quelles briques communes il faut en tirer. Trois points sont décidés (« Les
décisions », à la fin) ; les choix marqués « proposé » attendent l'avis de l'auteur. Il est fait pour être repris à chaque nouveau développement (« La question à se
poser », plus bas).*

## L'idée en quelques lignes

Un **CMGS Tool** est un module utilisateur que l'on dépose dans une application et dont on se sert aussitôt, sans connaître
mSL ni l'application. Il fait **une** chose musicale, sous un nom, avec peu de réglages, de larges plages, des présets et une aide.

Le nom est un hommage aux GRM Tools, dont la leçon tient en trois points : un traitement par outil ; peu de réglages, tous
utiles ; une interface où l'on **joue** autant que l'on règle. CMGS y ajoute ce qui lui est propre :

- **jusqu'à 128 canaux** : un outil s'adapte à la piste, et l'espace fait partie du son ;
- **un outil est ouvert** : c'est un script lisible, que l'on peut copier, modifier, renommer ;
- **les extrêmes** : des plages bien plus larges que la prudence ne le voudrait.

CMGS Tools reprend un esprit, pas des noms d'outils, ni des interfaces.

## Tutoriel, recette, outil

Trois genres de scripts existent déjà, mélangés. Les séparer clarifie ce que l'on attend de chacun.

| | Tutoriel | Recette | Outil |
|---|---|---|---|
| Son but | faire comprendre **un** concept | offrir un algorithme | faire de la musique |
| Son lecteur | celui qui veut écrire des scripts | celui qui connaît l'application | un compositeur |
| Son texte | court, commenté pour être lu | un algorithme et une instance | aussi long qu'il le faut |
| Sa présentation | la plus simple | aucune | un module complet |
| Présets, aide, mémoire | seulement si c'est le sujet | non | oui |
| Sa stabilité | peut changer à tout moment | peut changer | une version ; les projets et les présets anciens restent valides |

Le classement de l'existant, rangé le 29 décembre 2026 (les outils dans `CMGS-data/Scripts/Tools`, les tutoriels dans
`CMGS-data/Scripts/Tutorials`) :

| Script | Lignes | Genre |
|---|---|---|
| `Tools/Interstys` : Averse, Galets, Ressac (d'abord Grains 1.0, 2.0, 3.0) | 350 à 440 | des outils |
| `Tools/Interstys/Squelette` | 190 environ | le point de départ d'un outil |
| `Tools/Espaces` : Morphing | 334 | un outil ; un tutoriel plus court resterait à en tirer |
| `Tools/Espaces` : Scene, Scene-2.0 | 48, 70 | un outil (l'essentiel est dans Espaces) |
| Tuto-01 Projecteur 1 | 26 | tutoriel |
| Tuto-04 Pulsation | 69 | tutoriel |
| Tuto-05 Semis | 117 | un tutoriel, qui peut devenir un outil |
| `CMGS-scripts/Algorithms` | une soixantaine | des recettes : **des moteurs sans façade** |
| `CMGS-scripts/Presets` | 5 pièces | des processus autonomes, à part |

La ligne des recettes est la plus prometteuse : une recette et une façade font un outil. Les moteurs existent ;
ce qui manque est ce qui se répète d'un outil à l'autre.

## L'anatomie d'un outil

Un outil a cinq parties. Les trois Grains les ont déjà, dans cet ordre.

1. **Le moteur** : l'algorithme d'Interstys, les projecteurs d'Espaces, les clips du Game Master. Il ne sait rien de l'écran.
2. **La façade** : le bloc `UserModule`.
3. **Les liens** : de la façade au moteur, avec les calculs intermédiaires (une balance qui règle quatre lecteurs).
4. **Les services** : présets, Random, Help, Memory use, touches, On/Off.
5. **Le démarrage** : première fois, projet rouvert, script déposé de nouveau.

L'auteur d'un outil ne devrait écrire que les trois premières ; les deux autres devraient lui être presque données.

## Le contrat : ce qu'un outil garantit

*Proposé.* Un script porte le nom de CMGS Tool s'il tient ces promesses. Chacune répond à un défaut réellement rencontré, ou à
un service qui existe.

1. **Il sonne tout de suite** : un dépôt, un son, un résultat. Les valeurs par défaut sont déjà intéressantes.
2. **Il accepte ce qu'on lui donne** : un fichier, l'entrée de la piste, la sortie d'un autre outil ; un son mono, stéréo ou multicanal, à toute fréquence d'échantillonnage, trop long pour
   la mémoire ; une piste de 1 à 128 canaux. (Ressac, alors Grains 3, restait muet avec un son mono : corrigé le 29 décembre 2026.)
3. **Il ne laisse pas seul** : une ligne d'aide dit quoi faire, ou pourquoi rien ne sort, en mots simples ; Help dit le reste.
4. **Il vit avec les autres** : ses bus sont réservés (``get(`resource …)``), ses noms lui sont propres, sa mémoire se règle
   (Memory use).
5. **Il se retrouve** : le projet rouvert donne le même son et le même écran ; les réglages sont dans les présets.
6. **Il se met à jour** : une version nouvelle, déposée sur l'ancienne, corrige le module en place sans perdre les réglages.
7. **Il se retire** : tout ce qu'il a créé est rendu.
8. **Il ne surprend pas** : un réglage extrême est permis, une explosion de niveau ne l'est pas ; sur Off, sa sortie devient vraiment nulle.

La promesse 7 est tenue par la commande « Remove… » (plus loin dans ce chapitre). La promesse 6 ne l'est aujourd'hui que par des
lignes écrites à la main.

## Les briques

### Celles qui existent

| Brique | Forme | Où |
|---|---|---|
| Les présets, l'étoile, l'identification | `presets`, `` `onSave ``, `` `onLoad `` | Espaces, Interstys, ScriptMaster, Game Master |
| Les variations au hasard | `` `onRandom `` | les mêmes |
| L'aide | `` `onHelp ``, `` `help `` | les mêmes |
| La part de mémoire | `` `onMemory ``, `` `memory `` | les mêmes ; utile surtout dans Interstys |
| Les touches | `` `onKey `` | les mêmes |
| Les entrées propres du menu Action | `` `action `` | les mêmes |
| On/Off | `power` | les mêmes |
| Les valeurs gardées avec le projet | sans rien écrire | les mêmes |
| Les ressources réservées | ``get(`resource …)`` | Interstys (les bus) |
| Le nom de l'outil dans le Patch | `` `instance `` | Interstys |
| Un texte Markdown sous un module, déroulant | la touche `?` ; `hlp_Before`, `hlp_After` (mSL_Help), les textes dans `CMGS-data/Help` | Interstys (étape 1) ; ensuite les autres applications, l'aide des outils, des notes de patch |

Une brique réussie a une forme constante, à garder pour les suivantes : **une entrée du menu Action, une fonction déclarée par
le script, rien d'autre à savoir ; l'entrée est grise si la fonction manque.**

### Celles que les scripts recopient

Ce que l'on recopie est ce qu'il faut abstraire. La comparaison des tutoriels (29 décembre 2026) donne :

| Fonction | Copies | Ce qu'elle devrait devenir |
|---|---|---|
| `aide` | 4, identiques | une ligne d'état du module : ``umod(`say, M, "…")`` |
| `nom` (le nom d'un fichier, sans son dossier) | 3, identiques | une fonction de mSL |
| `raison` (une erreur en mots simples) | 4, en 3 versions | un texte court par code d'erreur, commun à tous |
| `plein`, `charger`, `vider`, `portion` | 3 chacune | **l'élément `sound`**, ci-dessous |
| `pastilles`, `conseil`, `marche` | 2, identiques | l'élément `sound` |
| `creer`, et le démarrage | 3 | **le cycle de vie**, ci-dessous |
| le corps de `onRandom` (un tableau des plages, déjà écrites dans `UserModule`) | les Grains, 3 | un Random automatique |
| `boucle`, `depart`, `arret` | 2, en 2 versions | un processus de l'outil : Départ, Arrêt, tempo |

### Celles à créer

*Proposé, par ordre d'utilité.*

**1. Le Random automatique.** Le module connaît déjà ses curseurs, leurs plages et leurs échelles. Sans `` `onRandom ``, Random
pourrait les déplacer lui-même ; une clé `norandom` protégerait un élément (le volume). Le tableau recopié disparaît, et tout module
à présets a Random sans une ligne.

**2. Glisser d'un préset à l'autre.** Load en 0, 1, 5, 20 ou 60 s : les curseurs et potentiomètres glissent, selon leur échelle ;
les pads changent au début. C'est l'idée la plus musicale des GRM Tools, et le module a déjà les deux états. Suite naturelle : la
surface de présets (plus bas).

**3. L'élément `sound`.** Une case de son complète : dépôt, nom affiché, clic droit (retirer, Mute, Solo), pastilles, chargement
selon la mémoire permise, son mono ou stéréo, erreur en mots simples, chemin gardé dans les présets. C'est la moitié du texte des
Averse et Galets, et c'est là que les cas imprévus arrivent (mono, trop long, introuvable).

La case ne reçoit pas seulement un fichier : son clic droit choisit **la source** (section suivante).

**4. Le cycle de vie.** Trois mots dans l'en-tête, `tool`, `version`, `needs` (l'application et sa version la plus ancienne), et deux
entrées du menu Action : Update et Remove (Remove existe : `` `own ``, une fois, dans le script). Le script déclare ce qu'il a créé ; l'application appelle sa fonction avec
`` `new ``, `` `loaded `` ou `` `updated `` (le projet de la fonction de démarrage, plus haut dans le chapitre des modules
utilisateurs, l'a déjà dessiné). Il faut l'écrire une fois pour toutes : les Grains déposés de nouveau ne refont pas leur
algorithme, et toute correction du moteur doit aujourd'hui être doublée par un réglage.

**5. L'agitation.** Un réglage qui bouge seul, de peu ou de beaucoup, vite ou lentement ; par élément, ou pour tout l'outil. Elle doit
agir par les modulateurs de l'application (Random, LFO), non par un script : voir « Le temps » dans la convergence avec les
méta-algorithmes.

**6. La surface à deux dimensions.** Un élément `xy` : deux réglages sous un seul geste.

**7. Annuler.** Une entrée du menu Action qui rend l'état d'avant le dernier Random, Load ou Reset. On n'ose Random à 95 % que
si l'on peut revenir.

**8. Le niveau.** Un petit indicateur de sortie dans l'en-tête : « muet » se voit, et l'on sait où chercher.

### La source d'une case : un fichier, la piste, un autre outil

*Idée de l'auteur, 29 décembre 2026. La mise en œuvre est proposée.* Le clic droit sur une case de son ouvre un menu qui choisit d'où
vient le son :

| Entrée du menu | La source | Ce que l'on choisit |
|---|---|---|
| Fichier | le fichier déposé, comme aujourd'hui | rien ; le dernier fichier est retrouvé |
| Entrée de la piste | des canaux de la piste, en direct | le premier canal, le nombre de canaux |
| Sortie d'un outil | ce que produit un autre outil de la même application | l'outil, dans la liste de ceux qui sont là |
| Retirer | rien | |

La case montre la source : le nom du fichier, « In 3-4 », ou « < Averse ». Déposer un fichier revient à la source Fichier. Le choix est
gardé avec le projet et dans les présets.

**Ce que cela change.** Un outil devient aussi un effet : il traite ce qui arrive sur la piste, un instrument, un micro, un autre
plugin. Et les outils **s'enchaînent** : des grains dans des résonateurs, les résonateurs dans un espace. On compose avec des outils
simples au lieu d'en écrire de compliqués. C'est peut-être la brique qui compte le plus.

**Du direct dans des grains.** Un lecteur en grains lit une ligne, non une entrée. Pour une source en direct, un Writer enregistre donc
sans fin dans une ligne courte, et les grains le suivent : c'est ce que fait déjà Ressac pour ses quatre bandes. Il faut alors une
**durée de mémoire** (5 à 30 s, par exemple), qui compte dans Memory use ; et Gelé, qui arrête l'écriture, prend tout son sens. Un outil
sans ligne (des résonateurs, un phaser) prend l'entrée directement.

**La sortie d'un outil.** Chaque outil déclare sa sortie, un nom et un nombre de canaux ; dans Interstys, c'est un bus réservé à son nom
(``get(`resource …)``). Celui qui écoute n'a besoin que du nom de l'outil. À décider ou à vérifier :

- l'outil écouté continue-t-il à sortir sur la piste ? (proposé : oui, avec un réglage pour ne garder que l'envoi) ;
- le nombre de canaux : une source de 8 canaux dans un outil qui en attend 2, et l'inverse ; le premier canal et le nombre, comme pour
  la piste, répondent au cas courant ;
- les boucles : A écoute B, qui écoute A. À refuser d'abord ; un jour, à permettre avec un limiteur, car une réinjection est aussi une
  matière ;
- l'ordre des calculs : le retard d'un outil au suivant, et ce qu'il devient dans une chaîne ;
- un outil retiré, ou pas encore là quand le projet s'ouvre : la case le dit, reste muette, et reprend quand il revient ;
- un outil d'une **autre** application : par les canaux de la piste REAPER, donc par la source Entrée de la piste.

Ce choix vaut pour toute case de son, donc dans l'élément `sound`, écrit une fois. Les applications n'ont pas toutes les mêmes sources :
dans Espaces, une source est déjà un groupe de canaux de la piste.

### La surface de présets

*Idée de l'auteur, 29 décembre 2026. La mise en œuvre est proposée.* On dépose des présets sur une surface, comme les configurations sur
la MetaSurface d'Espaces ; on y promène un point, et l'outil prend un mélange des présets voisins, selon leur distance. Le point se
déplace à la main, par une trajectoire ou par une modulation.

**Un seul calcul.** Glisser d'un préset à l'autre, c'est parcourir une surface qui n'a que deux présets. Les deux idées demandent la même
fonction : plusieurs présets, un poids pour chacun, et les valeurs qui en résultent. Il faut l'écrire ainsi dès le glissement ; la
surface n'ajoute alors que le calcul des poids et le dessin.

**Trois sortes de contenus** dans un préset :

| Contenu | Exemples | Entre deux présets |
|---|---|---|
| ce qui se mélange | curseurs, potentiomètres, matrices | la moyenne pondérée, selon l'échelle de chacun |
| ce qui se choisit | pads, nombre de canaux, type de boucle | le préset le plus proche, avec une marge pour ne pas hésiter à la frontière |
| la matière | les fichiers, l'entrée de la piste, un autre outil | c'est la question difficile |

**Quand les présets n'ont pas les mêmes sons.** Quatre réponses, de la plus simple à la plus riche :

1. **Les réglages seulement.** La surface ne touche pas aux sons : ceux de l'outil restent. Toujours possible, sans mémoire de plus, et
   souvent ce que l'on veut : la même matière, plusieurs manières de la jouer.
2. **Le son du plus proche.** Il change en passant une frontière, par un fondu. Les deux sons doivent être en mémoire : lire un fichier
   au moment du passage se ferait attendre.
3. **Tous les sons à la fois**, chacun au niveau de son poids. Un vrai mélange, mais un moteur par son : la mémoire et le calcul
   se multiplient.
4. **Le poids comme probabilité.** Propre aux grains : chaque nouveau grain tire son **son** au hasard, selon les poids. À mi-chemin, un
   grain sur deux vient de chaque préset. Pas de fondu à faire, un seul moteur, et le même nombre de grains : une matière se change en une
   autre grain par grain. Il manque au lecteur en grains de savoir choisir parmi plusieurs lignes ; à défaut, quatre lecteurs, un par
   son, dont la densité suit le poids : c'est déjà le moteur d'Averse.

Proposé : la réponse 1 d'abord, pour tous les outils ; puis la 4 pour les grains, et la 2 pour les autres.

**Les sons à garder en mémoire.** Quand un préset est posé sur la surface, son fichier est lu à ce moment, non pendant le jeu. Deux présets
qui citent le même fichier le partagent. Le nombre de sons **différents** est limité (4, proposé), et la part de Memory use se divise
entre eux. Au-delà, le préset est accepté, mais pour ses réglages seulement, et une marque le montre.

À décider aussi : un préset modifié après avoir été posé change-t-il la surface (un renvoi au fichier) ou non (une copie) ? La copie est
plus sûre pour rouvrir un projet ; le renvoi plus naturel pendant que l'on cherche. Et la MetaSurface est aujourd'hui dans Espaces : son calcul
des poids serait à mettre en commun.

### Où mettre une brique

Trois places, de la plus proche de l'auteur à la plus profonde :

1. **Un fichier de fonctions mSL**, commun aux outils, pour essayer : facile à changer. `import "fichier"` existe dans mSL, mais le
   chemin est pris tel quel : il faudrait un préfixe pour la bibliothèque distribuée, et décider ce que devient un script **copié**
   dans un projet quand sa bibliothèque change. À essayer avant de s'y appuyer.
2. **Une clé ou une commande des modules** (`UserModule`, `umod`) : quand deux outils s'en servent et que la forme est stable.
3. **Un objet de l'application** (un type d'effet, un mode de lecteur) : quand il faut agir à l'échantillon près.

La règle proposée : **la première fois, l'écrire dans le script ; la deuxième, la noter dans ce chapitre ; la troisième, en faire
une brique.**

## La méthode : construire un outil

1. **Une phrase.** « Un son relu en allers-retours, séparé en quatre bandes, dispersé en grains. » Si elle demande deux phrases, il y
   a peut-être deux outils.
2. **Le moteur, nu.** Partir d'une recette ou d'un patch fait à la main, exporté. Pas encore de façade ; écouter, pousser aux
   extrêmes.
3. **Les réglages.** Les choisir à l'oreille : ceux qui changent le son, 5 à 12. Les autres deviennent des constantes. Regrouper
   (une moyenne et une balance valent mieux que quatre curseurs). Nommer par l'effet entendu, non par le paramètre technique.
4. **La façade**, puis **les liens**.
5. **Les services** : l'aide d'abord (ce que l'on n'arrive pas à expliquer est à simplifier), puis présets, Random, Memory use.
6. **Une dizaine de présets**, dont deux extrêmes. Ils sont la vraie démonstration de l'outil.
7. **La liste d'essais**, commune à tous :
    - un son mono, stéréo, de plus de deux canaux ; court ; trop long ;
    - une piste de 2, 8 et 64 canaux ;
    - le script déposé deux fois ; la version précédente, puis la nouvelle ;
    - le projet enregistré et rouvert ; un préset chargé pendant le jeu ;
    - trois outils ensemble, puis l'un dans l'autre ; l'outil retiré, pendant qu'un autre l'écoute ;
    - tous les réglages au minimum, puis au maximum.

Une bonne part de cette liste peut être automatique : les mesures de niveau, canal par canal, ont servi ainsi pour Ressac.

La liste à copier est dans `CMGS-aux/tools/release/tools-checklist.md`.

**Un squelette** (`Tools/Interstys/CMGS-Tool-INT-Squelette.mSL`), que l'on copie, porte les cinq parties, réduites et commentées ; il marche tel quel :
un son en grains, un filtre, une réverbération. Il montre aussi, par sa longueur, ce qui reste à abstraire (les services en sont la plus grande part) : **son texte doit raccourcir à chaque nouvelle brique.** C'est la mesure du progrès.

## Des outils par application

*Des pistes, à choisir et à écouter. La première colonne dit d'où partir.*

**Interstys : transformer la matière.**

| Point de départ | L'outil |
|---|---|
| existants | Averse, Galets, Ressac, Airain |
| recettes Reverb et Shimmer | un espace résonant, de la salle au gel infini |
| recettes Matrix, Preset-Resonances | Airain : des résonateurs accordés : métal, cloche, accord |
| recettes Flanger, Phaser, Chorus | un mouvement : un seul outil, plusieurs moteurs |
| recettes Noise et Random | une texture : crépitements, souffles, rafales |
| Preset-Sillons | des sillons fermés, arrêts de bande, effacements |
| Preset-Glacier | l'étirement extrême |

**Espaces : placer et déplacer.** La Scène (placer des sons) ; Morphing (glisser d'une configuration à l'autre) ; une rotation ou
une orbite, avec accélération ; une dispersion, du point au nuage ; une distance, qui lie niveau, filtre et réverbération.

**Game Master : organiser dans le temps.** Semis (des clips au hasard) ; une accumulation, du rare au dense ; un canon de clips
décalés ; un relais, où chaque clip en appelle un autre.

**ScriptMaster : conduire.** Pas de son, mais un chef : il enchaîne, à des instants choisis, les présets des outils des autres
applications. Il demande que ``umod(`preset …)`` puisse être appelée d'une application à l'autre.

**FiFTyz : spectral.** Aucun code n'existe. Ses fonctions pourraient être pensées dès le départ comme des moteurs pour des outils.

**FilePlayer** n'a pas les modules utilisateur. À discuter : en a-t-il besoin ?

## Ranger et distribuer

*Proposé :*

- `CMGS-data/Scripts/Tutorials` : les seuls tutoriels, courts ;
- `CMGS-data/Scripts/Tools/<Application>` : les outils ; `Tools/Lib` : leurs fonctions communes, s'il y en a ;
- `CMGS-data/Presets` : les présets livrés (le dossier que les modules lisent déjà, après celui du projet) ;
- les sons cités par un préset livré : aucun, ou livrés avec lui.

**Le nom du fichier** (décision de l'auteur) : `CMGS-Tool-INT-Averse.mSL` : le genre, le code de l'application (INT Interstys, ESP
Espaces, GMS Game Master, SCM ScriptMaster ; les mêmes que pour les présets), le nom de l'outil. Le fichier se reconnaît ainsi hors de
son dossier. Un menu, lui, n'affiche que le nom : « Averse ».

**Le menu des outils** (écrit le 29 décembre 2026) : dans le menu Studio des quatre applications, « Tools… » ouvre la liste des fichiers
`CMGS-Tool-<code>-*.mSL`, dans l'ordre des noms ; en choisir un le lance, comme si on l'avait déposé. Deux dossiers sont lus :
`REAPER/Data/CMGS-data/Scripts/Tools/<Application>` (`Interstys`, `Espaces`, `GamePlayer`, `ScriptMaster`), et le dossier Data du projet, dont les outils sont
notés « (project) ». Un compositeur y met donc ses propres outils, sans rien installer. Le nom : 47 caractères au plus ; 64 outils au plus.
Le code : `umt_…` dans `mSL_UserPresets` ; la liste vient de `CMGS-auxiliary.eel` 1.14 (commande 35 : les fichiers d'un dossier d'après le début de
leur nom). Erreur 0917.

**Retirer un outil** (écrit le 29 décembre 2026) : la commande « Remove… », commune à tous les modules utilisateurs ; voir « Module, outil,
graphe », plus bas.

Fait le 29 décembre 2026, sans souci des projets antérieurs (décision de l'auteur) ; les présets livrés et `Tools/Lib` attendent.

Un numéro de version fait partie de l'outil, pas de son nom : « Grains 1 », « Grains 2 » et « Grains 3 » n'étaient pas trois
versions, mais trois outils différents. Ils auront trois noms : Averse, Galets, Ressac.

## Module, outil, graphe : que veut dire « retirer » ?

*Réflexion, 29 décembre 2026. Le constat vient de l'auteur : un outil est aussi un module
utilisateur ; « Remove » supprime tout ce qu'il utilise, « Delete a user module » ne retire que son écran. Le même jour,
l'auteur a retenu les directions B et C, et répondu à la première question : oui, on veut parfois garder le son. C'est
écrit (« La commande « Remove… » »).*

### Ce que faisaient les commandes

| Commande | L'écran | Le graphe (Interstys) | Un projecteur emprunté (Espaces) | Les scripts en marche |
|---|---|---|---|---|
| fermer le panneau, Clear Tab | caché ; le module reste installé | reste | reste | continuent |
| Action, « Delete a user module » | supprimé | **reste, et sonne** | rendu | continuent |
| `UserModule "X" remove End`, dans un script | supprimé | reste, et sonne | rendu | continuent |
| « Tools… », Remove | supprimé | supprimé, bus rendus | rendu | continuent |
| Clear All | reste | supprimé, avec tout le reste | mis sur Off | arrêtés |

Trois défauts apparaissent :

1. **Deux mots voisins, deux effets différents.** Rien, dans « Delete » et « Remove », ne dit lequel garde le son.
2. **Deux menus pour les mêmes objets.** Remove, dans « Tools… », liste tous les modules utilisateurs, outils ou non.
3. **Un graphe orphelin.** Après Delete, l'instance joue encore, son bus reste réservé, et Remove ne peut plus rien : il ne connaît que
   les modules installés. Il reste à déposer l'outil de nouveau (il retrouve son instance), puis à choisir Remove ; ou à la supprimer à la main.

### Les concepts

Le mot « module » recouvre trois choses :

- **la façade** : l'écran, ses cases, ses curseurs, ses présets ;
- **le graphe** : ce que le script a créé dans l'application (instances, bus) ou emprunté (un projecteur) ;
- **le script** : ses fonctions, et ses boucles en marche.

La vraie différence n'est donc pas entre « outil » et « module utilisateur » : un outil est un module utilisateur qui tient le contrat.
Elle est entre un module qui **possède** son graphe et un module qui **regarde** quelque chose qui existe sans lui :

- Averse possède son instance : sans lui, elle n'a pas de raison d'être ;
- un tableau de bord posé sur un patch fait à la main ne possède rien : le retirer ne doit pas toucher au patch.

Le code connaît déjà une partie de cette différence : ``umod(`instance …)`` dit quelle instance un module pilote. Mais « piloter » n'est pas
« posséder », et c'est peut-être le mot qui manque.

### Quatre directions

| | Ce que cela change | Pour | Contre |
|---|---|---|---|
| **A. Garder les deux, mieux nommées** | « Remove the screen only », « Remove with its sound » | presque rien à écrire ; aucun effet nouveau | deux commandes à comprendre ; les orphelins restent |
| **B. Une seule commande, qui demande** | « Remove… » : le menu dit ce que le module utilise, et propose les deux choix | un seul mot, un seul endroit ; le choix se fait en voyant ses effets | un clic de plus |
| **C. La propriété, dite par le script** | le module déclare ce qu'il possède ; retirer enlève cela, et cela seul | rien à demander ; juste pour les outils et pour les tableaux de bord | un mot de plus dans mSL ; les scripts actuels à compléter |
| **D. Tout est toujours retiré** | Delete devient Remove | le plus simple | perd un patch que l'on voulait garder |

**Retenu par l'auteur** : B d'abord, puis C, qui donnerait à B son choix par défaut. Un seul « Remove… », dans le menu Action du Studio et
dans celui du module ; « Tools… » ne servirait plus qu'à ouvrir un outil. D est à écarter : on ne peut pas revenir en arrière.

Dans tous les cas, deux points sont utiles :

- **les orphelins** : montrer les instances et les bus réservés qui n'ont plus de façade, et proposer de les retirer ;
- **les scripts** : ``umod(`onRemove …)``, pour qu'un module arrête ses boucles et rende ce qu'il a emprunté.

### La commande « Remove… » (écrite le 29 décembre 2026)

Une seule commande, à deux endroits : le menu Studio, Action, « Remove a user module… », et le menu Action du module, « Remove… ». « Delete a user
module » et le sous-menu de « Tools… » ont disparu. Elle nomme ce que le module utilise, et demande :

```
Remove Averse
   The screen only : the sound goes on
 ✓ The screen and its sound : its instance averse (lines : 4, writers : 0, readers : 4, effects : 8), its bus 64
```

- **Un module qui possède son graphe** : le second choix est coché. ``umod(`instance, M, `averse, `own)`` le dit ; un bus réservé au nom du module
  est à lui aussi.
- **Un module qui pilote sans posséder** : le premier est coché ; le second dit que l'instance n'est pas à lui. Une instance que pilote aussi un
  autre module ne part pas, sauf si le module retiré la possède.
- **Un module sans graphe** : un seul choix, « Remove it ». Dans Espaces, les projecteurs empruntés sont rendus.
- **Le son gardé** : l'instance reste dans le menu, sous « Without a screen », au nom de son outil. On peut l'y retirer ; déposer l'outil de nouveau
  lui rend son écran, sur On si le son joue.
- **La propriété est gardée avec l'instance**, dans le projet (l'enregistrement `rsv1` : type 2).
- ``UserModule "X" remove End``, dans un script, ne demande rien : l'écran seul, comme avant.
- Les présets et les sons, sur le disque, restent toujours. Une boucle du module encore en marche n'est pas arrêtée (``umod(`onRemove …)``, proposé).

Le code : `umt_Graph`, `umt_Remove`, `umt_RmMenu` dans `mSL_UserPresets` ; `umt_HostIns`, `umt_HostRsv`, `umt_HostOwn`, `umt_HostOwned` dans chaque application.

### Ce qu'il faut trancher

1. Veut-on parfois garder le son en retirant l'écran ? **Oui** (l'auteur, 29 décembre 2026).
2. Un outil retiré par erreur : le menu de confirmation suffit-il, ou faut-il pouvoir annuler ?
3. Dans les autres applications, que possède un outil ? Un projecteur (Espaces) ; des clips, des générateurs (Game Master) ?
4. Un graphe que l'utilisateur a modifié à la main appartient-il encore à l'outil ?
5. Retirer un outil dont un autre écoute la sortie (« La source d'une case ») : prévenir, refuser, ou laisser faire ?

## La question à se poser

À la fin de chaque développement, nouveau ou ancien, se demander :

1. Qu'ai-je écrit ici pour la deuxième fois ?
2. Un outil aurait-il pu s'en servir ? Sous quelle forme la plus simple ?
3. Est-ce propre à cette application, ou commun à toutes ?
4. Qu'est-ce qu'un utilisateur a dû comprendre et qu'il n'aurait pas dû avoir à comprendre ?
5. Quelle promesse du contrat ce défaut a-t-il rompue ?

Et noter la réponse ici, même en une ligne :

| Date | D'où vient l'idée | La brique | État |
|---|---|---|---|
| 2026-12-28 | les Grains | présets, Random, Help, touches | faite |
| 2026-12-28 | plusieurs Grains ensemble | ressources réservées, Memory use | faite |
| 2026-12-29 | Grains 3 muet avec un son mono | ``call(`chan …)`` ; l'élément `sound` | faite ; proposé |
| 2026-12-29 | la correction de Grains 3 à doubler par un réglage | le cycle de vie, Update | proposé |
| 2026-12-29 | les fonctions recopiées | `` `say ``, nom de fichier, erreurs en mots simples | proposé |
| 2026-12-29 | l'auteur, sur les cases de son des Grains | la source d'une case : fichier, piste, autre outil | proposé |
| 2026-12-29 | l'auteur, la MetaSurface d'Espaces | la surface de présets ; le poids comme probabilité d'un grain | proposé |
| 2026-12-29 | l'auteur, le nom des fichiers | un menu Tools, qui installe un outil sans le chercher sur le disque | faite |
| 2026-12-29 | l'auteur, après le menu Tools | retirer un outil et tout son graphe | faite |
| 2026-12-29 | la boucle d'un outil retiré | ``umod(`onRemove …)`` : l'outil arrête ses scripts | proposé |
| 2026-12-29 | l'auteur, -54 dB sur le canal 1, Averse et Galets sur Off (une valeur figée dans le câble d'un lecteur arrêté : corrigé dans Interstys) | l'essai de silence, dans la liste d'essais ; à rendre automatique | faite (à la main) ; proposé |
| 2026-12-29 | l'auteur, Delete et Remove | la propriété d'un graphe ; une seule commande pour retirer ; les orphelins | faite |
| 2026-12-29 | Airain | la source d'une case, écrite une première fois à la main (fichier ou entrée de la piste) ; un fichier mono étendu à tous les canaux (Math, `bchan One`) | à abstraire dans `sound` |
| 2026-12-29 | l'auteur, sur Airain | Reset defaults dans le menu Action de tous les modules à présets, sans rien écrire dans l'outil ; `default` pour un pad | faite |
| 2026-12-29 | l'auteur, sur Airain | un clic sur la case Son : du fichier à l'entrée de la piste, et retour ; règle commune aux cases de son qui ont une source (dans les Grains, le clic reste Off, Play, Solo, Mute) | faite dans Airain ; à reprendre dans `sound` |
| 2026-12-29 | l'auteur, le corps Random d'Airain | un tirage gardé dans l'instance et les présets : un choix au hasard que l'on peut retrouver | à la main dans Airain |
| 2026-12-29 | l'auteur, un enregistrement d'Airain décalé de zéro | l'essai de la composante continue et des moins de 20 Hz, à côté de l'essai de silence, pour tout outil qui réinjecte | proposé |
| 2026-12-29 | l'auteur, un fréquencemètre | la hauteur d'un son (`mSL_FreqMeter`, partagé entre applications) : l'effet, et ``call(`freq …)`` | étapes 1 et 2 faites (la mesure ; la sortie Pitch, en octaves) ; un outil qui s'accorde sur ce qu'il reçoit : proposé ; étape 3, les partiels d'un accord |
| 2026-12-29 | les GRM Tools | glisser entre présets, agitation, surface `xy` | proposé |

## Le lien avec les méta-algorithmes

Le projet de convergence (chapitre des modules utilisateurs) décrit les **couches** : cibles, paramètres, listes nommées, moteur,
présentation, comportement. CMGS Tools en est l'**usage** : ce chapitre dit quels outils on veut, l'autre dit sur quoi les bâtir.
Les briques 1, 2, 5 et 6 gagneraient toutes à ce qu'un paramètre soit un objet connu (son nom, sa plage, son échelle, ses cibles).
Construire deux ou trois outils avant d'écrire ces couches dira lesquelles sont vraiment nécessaires.

## Les étapes proposées

0. **Ranger** (fait le 29 décembre 2026) : l'accord sur le vocabulaire, les noms, les dossiers. Pas de code.
1. **Le squelette et la liste d'essais** (écrits le 29 décembre 2026), tirés de Grains 1.0.
2. **Les briques simples** : Random automatique, `` `say ``, nom de fichier, erreurs en mots simples, Annuler. Réécrire les Grains
   avec elles, et mesurer ce que leur texte a perdu.
3. **L'élément `sound` et le cycle de vie** : le fichier d'abord, puis l'entrée de la piste, puis la sortie d'un autre outil.
4. **Un outil nouveau : les résonateurs accordés**, faits des recettes Matrix, en suivant la méthode : c'est elle que l'on essaie, autant que l'outil.
   Airain est écrit (29 décembre 2026 ; 1.1 : les corps Dim, Aug et Random ; 1.2 : le filtre des très basses fréquences ; 1.3 : le corps 6/7/9), à écouter. Quatre effets Matrix à retards égaux, un par note de l'accord. Ce que les mesures ont appris :
    - la matrice Householder ou Hadamard des recettes ne convient pas à un peigne accordé : elle éteint, ou décale d'une octave, ce que les canaux ont en
      commun (un son mono) ; la matrice Ring garde l'énergie, et dédouble la note ;
    - un passe-haut à 20 Hz dans la boucle divise par deux la durée de résonance à 200 Hz : au minimum, il est coupé ;
    - un peigne sonne aussi à 0 Hz, aussi fort qu'à sa note : 54 dB pour les quatre, à 4 s de résonance. L'auteur l'a vu (signal décalé, puis emballement
      dans l'extrême grave en réinjectant des grains de la sortie, au-dessus de -45 dB : 0 Hz est la seule fréquence que la transposition des grains ne
      déplace pas). Le remède (1.2) : un passe-haut à 20 Hz **avant** les résonateurs ; il n'écourte pas la résonance. Mesuré dans Interstys, un son décalé
      de 0.01, puis des grains réinjectés à -35 dB : le très grave passe de -26 à -88 dB ;
    - un algorithme a 32 déclarations au plus, et Airain en a 31 : le tirage de Random tient en un seul paramètre, une graine ;
    - les réglages de l'écran sont gardés dans l'instance, en paramètres sans effet : l'écran retiré puis remis les retrouve.
5. **Glisser entre présets**, écrit pour plusieurs présets pondérés ; puis la surface de présets, l'agitation et la surface `xy`.
6. **Un outil par application**, puis un chapitre « CMGS Tools » dans le manuel général.

Les étapes 0 et 1 précèdent la version 1.0 ; les suivantes viennent après elle.

## Les décisions de l'auteur (29 décembre 2026)

1. **Les trois Grains** sont trois outils différents, non trois versions, et portent des noms propres :
    - Grains 1 devient **Averse** (quatre sons dans une même pluie de grains) ;
    - Grains 2 devient **Galets** (quatre sons, chacun avec sa taille, sa densité, sa vitesse) ;
    - Grains 3 devient **Ressac** (un son en va-et-vient, en quatre bandes, dispersé dans l'espace).

   Fait le jour même, sans conversion des anciens présets ni des anciens projets : table rase.
2. **Le premier outil nouveau** : des résonateurs accordés, à partir des recettes Matrix ; son nom : **Airain**.
3. **Avant la version 1.0** : le rangement, le squelette et la liste d'essais. Les nouvelles briques, après.

## Les questions pour l'auteur

1. **Le contrat** : ces huit promesses sont-elles les bonnes ? Lesquelles sont obligatoires ?
2. **Les noms** : Averse, Galets, Ressac, Airain sont choisis ; les outils suivants auront-ils aussi des noms propres ?
3. **Une dizaine de réglages au plus** : règle ou conseil ? Ressac en a 14.
4. **Un outil ouvert** : que devient, à la mise à jour, un outil que l'utilisateur a modifié ? (proposé : il le renomme, et c'est le
   sien)
5. **La source d'une case** : un outil écouté par un autre continue-t-il à sortir sur la piste ?
6. **Retirer** : B et C sont retenus ; restent les questions 2 à 5 de « Module, outil, graphe ».
