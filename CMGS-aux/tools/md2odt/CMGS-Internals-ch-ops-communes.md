---
title: "CMGS-Internals — chapitre Les opérations communes de mSL"
lang: fr-FR
---

# Les opérations communes de mSL : l'existant et les ajouts (projet)

Relevé du 22 décembre 2026, à la demande de l'auteur : dresser la liste des opérations que les scripts trouvent dans
tous les plugins, repérer celles qui manquent (couper et coller des chaînes de caractères, lire et écrire des fichiers
texte au travers du script auxiliaire…), et proposer comment les ajouter. Ce chapitre est le socle des chapitres qui
décrivent l'API propre à chaque plugin (Espaces d'abord, au chapitre suivant ; puis le Game Master, le FilePlayer et
Interstys). La première partie décrit ce qui existe ; la seconde est un projet : rien n'en est réalisé, et les noms
proposés sont provisoires.

## Ce qui existe

### Les primitives du langage

Elles sont définies une fois pour toutes par ``mSL_define_primitives`` (mSL_Comp_lib) et interprétées par
mSL_Evaluator : elles sont les mêmes dans les cinq plugins.

| Domaine              | Primitives                                                                                                      |
|----------------|--------------------------------------------------------------------------------|
| calcul               | sin cos tan asin acos atan atan2 pow sqr sqrt invsqrt exp log log10 abs sign floor ceil int min max sum rand irand |
| tests                | isint isfun isstring isblock size                                                                               |
| temps et audio       | time ptime srate num_ch tempo                                                                                   |
| mémoire              | malloc mfree array memcpy poke memtop, les blocs ``data``, la lecture ``gmem[i]``                               |
| chaînes              | stralloc strfree strtmp sprintf strlen strcpy strcat strcmp stricmp strgetch strsetch symbol edn                |
| contrôle             | return exit error, ``while``, ``loop``                                                                          |
| compilation          | compile, et ``import "fichier"`` (à la compilation seulement)                                                    |
| processus            | thread wait yield, et event (les messages entre processus d'un même plugin)                                     |
| hôte                 | get set call settings (table) action play player gui part, et les opcodes 133 à 171 que chaque hôte nomme       |

Les opcodes nommés par les hôtes (``mSL_define_extensions``) : 133 ``GM_Log`` et ``print``, 134 ``prod``, 135
``GM_Addr``, 136 ``xxx`` (un passage du ramasse-miettes) dans les cinq ; 143 ``part`` et 147 ``poke`` dans tous
(mSL_Comp_lib) ; 138 ``D3_config``, 141 ``curve``, 142 ``trajectory``, 144 ``umod`` dans Espaces ; 141 ``curve`` dans
Interstys. Les opcodes 137, 139, 140, 145, 146 et 148 à 171 sont libres (des fonctions vides ``mSL_NNN`` dans
mSL_Comp_lib).

### Les opérations de l'hôte communes

| Opération                                   | Effet                                                                                         |
|----------------------------------|-------------------------------------------------------------|
| ``get(`JSFX, `nom)``, ``set(`JSFX, `nom, v)`` | une variable JSFX de l'hôte, par une table générée : mSL_GM_Vars_Access (Game Master), mSL_FR_Vars_Access (FilePlayer, et Espaces qui l'inclut aussi), la table propre d'Interstys |
| ``get(`pval, n)``, ``set(`pval, n, v)``     | un paramètre, de 0 à 1023 (une plage par application, mSL_gmem_map) ; écrire n'est permis que dans sa propre plage (sinon 0621) |
| ``get(b, `clé)``, ``set(b, `clé, v [, 1])`` | la valeur d'une clé d'un bloc ; le drapeau 1 crée la clé dans une place vide                    |
| ``get(a, i)``, ``set(a, i, v)``             | un mot de la mémoire, sans contrôle (une adresse négative : gmem)                              |
| ``call(`errLock [, v])``                    | une erreur arrête son processus seul (0, le défaut) ou tous (1)                                |
| ``settings(…)``                             | les rubriques Layout et GUI dans les cinq plugins ; le reste dépend de l'hôte                  |
| ``part("Nom")``                             | une partie d'un fichier exporté par le module Settings, appliquée ou non                       |

### Le script auxiliaire

CMGS-auxiliary.eel (source : CMGS-libs/CMGS-auxiliary-src.eel, version 1.11) est un ReaScript qui tourne en permanence
dans REAPER et fait pour les plugins ce que JSFX ne permet pas. Les plugins lui écrivent une commande dans une boîte
aux lettres de gmem (``cmndKode``, ``cmndPar1`` à ``cmndPar3``, ``scptPar2``, ``scptPar3``), puis les dates
``dateRqst`` et ``dateCfrm`` ; il répond par ``rtrnVal1`` à ``rtrnVal4`` et la date ``dateDone``. Une seule commande à
la fois, pour tous les plugins du projet.

| Commande          | Effet                                                                                                      | Utilisée par                         |
|------------------|----------------------------------------------------------------------|-------------------------|
| 0, 1              | rien ; les traces du script                                                                                | Game Master (1), par ``action``      |
| 2, 3              | aller à un marqueur (dans l'ordre de lecture, dans l'ordre des marqueurs)                                  | Game Master, par ``action``          |
| 4, 5, 6           | lecture, arrêt, pause                                                                                      | idem                                 |
| 7, 8, 9, 10       | la position de lecture (deux formes), l'état du transport, la position du curseur d'édition                | idem                                 |
| 11, 12, 13, 14    | placer le curseur d'édition (sans ou avec lecture), aller au début, la vitesse de lecture                  | idem                                 |
| 15, 16            | une action de REAPER, par son numéro (``Main_OnCommand``)                                                   | idem                                 |
| 17                | une boîte de dialogue (un texte et un titre fixes : une ébauche)                                           | —                                    |
| 18, 19, 20        | arrêter le script ; reprendre son travail (19), le retarder de quelques images (20)                        | Game Master, par ``action``          |
| 21                | le dossier du projet                                                                                       | Interstys, mSL_Remote                |
| 30                | écrire un fichier texte (le nom et le texte en gmem, 6 caractères par mot) dans le dossier du projet, ou dans REAPER/Data/CMGS pour un nom ``<CMGS>/…`` ; sans remplacer un fichier existant (``cmndPar1 & 1``) | mSL_Export (exports, module Settings, module GUI), l'export du journal (touche p) |
| 31                | un texte dans la console des ReaScripts                                                                    | —                                    |
| 32, 33            | lire, écrire le presse-papiers                                                                             | mSL Console (Paste, Copy)            |

Le script publie aussi le dossier de REAPER (``rmtResDir``), et conduit les tests automatiques (mSL_Remote : compiler un fichier dans une application nommée, exporter son journal, dire
si elle est au repos). Aucune de ses commandes n'est accessible directement aux scripts : seul le Game Master en
transmet, par ``action`` (les commandes 1 à 20, sauf 17), sans attendre la réponse.

### Les contraintes

- Les chaînes sont celles de JSFX : une réserve de chaînes numérotées (mSL_Strings), longues de 16 k caractères au plus.
  Les fonctions de JSFX qui les découpent existent (``strcpy_substr``, ``strncpy``, ``strcpy_from``, ``str_delsub``,
  ``str_insert``, ``str_setlen``, ``match`` et ``matchi`` avec leurs jokers et leurs captures ``%d``, ``%s``, ``%f``…),
  mais mSL n'en expose aucune.
- JSFX lit un fichier texte n'importe où (``file_open`` sur un chemin, ``file_string`` ligne à ligne) : c'est ainsi que
  le compilateur lit les scripts (``GM_file_open`` : le nom tel quel, le dossier du projet, le dossier des scripts,
  REAPER/Data, REAPER/Data/CMGS-data). Il n'écrit que dans ``@serialize``, et ne liste pas un dossier : l'écriture et
  les listes passent par le script auxiliaire.
- Les scripts s'exécutent dans ``@gfx`` (dans le Game Master, ``@block`` prend le relais quand ``@gfx`` s'arrête) : une
  opération qui attend le script auxiliaire doit rendre la main (comme ``wait``), jamais boucler.
- Le script auxiliaire traite une commande à un passage de sa boucle (``defer``, une trentaine de fois par seconde), et
  une seule à la fois :
  deux plugins qui l'appellent en même temps doivent attendre leur tour (aujourd'hui, ``xpt_Ready`` répond « occupé »).

## Projet : les chaînes de caractères

Les opérations qui manquent le plus. Chacune rend son résultat dans une chaîne temporaire (comme ``sprintf(0, …)``), ou
dans la chaîne d donnée en premier argument quand il y en a une, à la manière de ``sprintf`` ; les positions comptent à
partir de 0, une position négative compte depuis la fin.

| Proposition                          | Effet                                                                                 | En JSFX                         |
|------------------------|----------------------------------------------------|--------------------------|
| ``substr(s, i [, n])``               | les n caractères de s à partir de i (jusqu'à la fin sans n)                           | ``strcpy_substr``               |
| ``find(s, t [, i])``                 | la position de t dans s, à partir de i ; −1 : absente                                 | boucle sur ``strncmp``          |
| ``match(motif, s)``, ``matchi``      | 1 si s suit le motif (``*``, ``?``, ``%d``, ``%s``…) ; les valeurs capturées dans un bloc rendu par ``match(motif, s, `values)`` | ``match``, ``matchi`` |
| ``replace(s, t, u [, n])``           | s où t est remplacé par u (toutes les fois, ou n fois)                                | ``str_delsub``, ``str_insert``  |
| ``upper(s)``, ``lower(s)``           | en majuscules, en minuscules (ASCII et lettres accentuées courantes en UTF-8)         | ``str_getchar``, ``str_setchar`` |
| ``trim(s)``                          | sans les espaces du début et de la fin                                                |                                 |
| ``split(s, sep)``                    | un bloc des morceaux de s (des chaînes temporaires)                                   |                                 |
| ``join(b, sep)``                     | les chaînes du bloc b, séparées par sep                                               |                                 |
| ``num(s)``                           | le nombre écrit dans s (``$undef`` sinon) : la réciproque de ``sprintf``              | ``match("%f", …)``              |
| ``char(c)``, ``code(s, i)``          | la chaîne d'un caractère, le code du caractère i                                      | ``str_setchar``, ``str_getchar`` |
| ``symname(`x)``                      | le nom d'un symbole, réciproque de ``symbol(s)``                                      | ``mSL_id2Str``                  |

Les noms ``find``, ``match``, ``replace``, ``split`` sont courts et parlants, mais ``match`` et ``num`` sont aussi des
mots de settings (Interstys, Espaces) : ce ne sont que des symboles dans un bloc ``data``, sans conflit, mais un script
qui nommerait une variable ``match`` cacherait la primitive. Préférer peut-être un préfixe commun (``str_sub``,
``str_find``…), comme JSFX.

Les chaînes rendues sont temporaires : elles vieillissent et sont reprises (mSL_Strings) ; un script qui les garde les
copie dans une chaîne de ``stralloc``. ``split`` crée un bloc de chaînes temporaires : il faut que le ramasse-miettes ne
les reprenne pas tant que le bloc vit (les marquer comme des chaînes de ``stralloc``, libérées avec le bloc).

## Projet : les blocs et les tables

| Proposition                     | Effet                                                                                      |
|---------------------|------------------------------------------------------------|
| ``sort(b [, f])``               | trie le bloc b (des nombres, ou selon la fonction de comparaison f) ; rend b               |
| ``index(b, v [, i])``           | la position de v dans le bloc b ; −1 : absent                                              |
| ``resize(b, n)``                | un bloc de n éléments, avec les valeurs de b (un bloc ne grandit pas : 1634)              |
| ``keys(t)``                     | un bloc des clés d'une table associative                                                   |
| ``copy(b)``                     | une copie du bloc b (``memcpy`` demande un bloc déjà alloué)                              |

## Projet : les fichiers texte

### Lire

La lecture se fait dans le plugin lui-même, sans le script auxiliaire : ``file_open``, puis ``file_string`` ligne à
ligne, comme le compilateur.

| Proposition                          | Effet                                                                                       |
|------------------------|-------------------------------------------------------------|
| ``file(`read, "nom")``               | tout le texte du fichier dans une chaîne (16 k caractères au plus ; au-delà, l'erreur)      |
| ``file(`lines, "nom")``              | un bloc des lignes du fichier (des chaînes), sans limite de taille du fichier                |
| ``file(`exists, "nom")``             | 1 si le fichier s'ouvre                                                                      |

Le nom est cherché comme ``GM_file_open`` le fait (tel quel, le dossier du projet, celui des scripts, REAPER/Data,
REAPER/Data/CMGS-data), et un nom ``Data/…`` désigne le dossier Data du projet, comme pour l'écriture. Une lecture
longue se fait par tranches, en rendant la main entre deux tranches.

### Écrire

L'écriture passe par la commande 30 du script auxiliaire, que mSL_Export sait déjà préparer (``xpt_Begin``,
``xpt_Line``, ``xpt_Send``, ``xpt_PollFor``). L'opération proposée :

| Proposition                                  | Effet                                                                                |
|---------------------------|-------------------------------------------------------------|
| ``file(`write, "nom", texte [, options])``   | écrit le texte (une chaîne, ou un bloc de lignes) ; rend 1, 0 (un fichier existant gardé, option ``` `keep ```), −1 une erreur |
| ``file(`append, "nom", texte)``              | ajoute à la fin du fichier (commande nouvelle : ``fopen`` en mode ``"a"``)            |
| ``file(`list, "dossier" [, "*.mSL"])``       | un bloc des noms des fichiers d'un dossier (commande nouvelle : ``EnumerateFiles``)   |
| ``file(`dir)``                               | le dossier du projet (la commande 21)                                                 |

L'opération attend la réponse du script auxiliaire sans bloquer le plugin : le processus est suspendu, comme par
``wait`` ou ``event(`wait)`` (le mécanisme du code 129 de l'évaluateur, ``SchedmSLEvWait``), et repris quand
``dateDone`` dépasse la date de sa demande ; au-delà d'un délai (2 s), elle rend −1 et le journal dit que le script
auxiliaire ne répond pas. Les noms restent ceux de la commande 30 : relatifs au dossier du projet (``Data/notes.txt``),
ou ``<CMGS>/…`` pour REAPER/Data/CMGS ; les dossiers manquants sont créés.

Pour que plusieurs plugins puissent écrire à la fois, la boîte aux lettres devient une file : un verrou pris par
``atomic_setifequal`` sur un mot de gmem (comme ``rmtTaken`` pour les tests), libéré par la réponse. Une demande qui
trouve la boîte prise attend son tour, en rendant la main.

## Projet : le script auxiliaire au service des scripts

Une opération ``aux(…)`` donnerait aux scripts de tous les plugins les commandes utiles du script auxiliaire, avec la
même attente que ``file`` :

| Proposition                                       | Effet                                                                          | Commande               |
|-------------------------------|-----------------------------------------------------|-------------|
| ``aux(`play)``, ``aux(`stop)``, ``aux(`pause)``   | le transport de REAPER                                                         | 4, 5, 6                |
| ``aux(`cursor [, t [, `play]])``                  | lire ou placer le curseur d'édition                                            | 10, 11, 12             |
| ``aux(`marker, n)``                               | aller au marqueur n                                                            | 3                      |
| ``aux(`action, id)``                              | une action de REAPER, par son numéro, ou par son nom (``"_SWS_…"``, ``NamedCommandLookup`` : nouveau) | 15, nouveau |
| ``aux(`ask, "titre", "question" [, "défaut"])``   | demander un texte à l'utilisateur (``GetUserInputs`` : nouveau) ; la réponse, ou 0 s'il annule | nouveau  |
| ``aux(`message, "titre", "texte")``               | une boîte de dialogue (la commande 17, avec son texte)                         | 17 complétée           |
| ``aux(`clip)``, ``aux(`clip, s)``                 | lire, écrire le presse-papiers                                                 | 32, 33                 |
| ``aux(`console, s)``                              | un texte dans la console des ReaScripts                                        | 31                     |
| ``aux(`version)``                                 | la version du script auxiliaire (0 : il ne tourne pas)                         | ``versionGMScript``    |

Le transport se lit sans le script auxiliaire (voir plus bas) : ``aux`` ne sert qu'à le commander. Les actions de
REAPER donnent beaucoup de pouvoir à un script (enregistrer, effacer des pistes) : à réserver à des numéros connus, et à
dire dans le manuel.

## Projet : le temps et le transport

JSFX donne à chaque plugin, sans le script auxiliaire, l'état et la position du transport (``play_state``,
``play_position``, ``beat_position``, ``tempo``, ``ts_num``, ``ts_denom``) ; mSL n'en expose que ``tempo()``. Une
opération ``transport(`state | `pos | `beat | `bar | `sig)`` les rendrait, lus dans ``@block`` (où ils sont exacts) et
recopiés pour ``@gfx``. Un événement « la lecture démarre, s'arrête » (voir « Les événements de l'hôte » au chapitre
suivant) évite aux scripts de surveiller l'état en boucle.

## Projet : la communication entre plugins

Aujourd'hui, les processus ne s'échangent des messages qu'à l'intérieur d'un plugin (``event``) ; d'un plugin à
l'autre, il n'y a que gmem et les paramètres (``get(`pval, n)``). Propositions :

- ``remote("Espaces", "texte mSL")`` : faire exécuter une ligne de mSL par la première instance d'une application, comme
  une ligne de la console. La boîte de mSL_Remote existe (``rmtSeq``, ``rmtName``, ``rmtCmd``, ``rmtStr``, prise
  atomique de ``rmtTaken``) ; il suffit d'une commande 4 « compiler et exécuter ce texte » à côté de la commande 1
  (« ce fichier »), et de l'ouvrir aux scripts. Une réponse (``rmtRes``) rend la valeur de la ligne.
- ``shared(`nom [, v])`` : une valeur nommée partagée par tous les plugins (une petite table de gmem : un symbole, une
  valeur), pour les scripts qui coopèrent sans s'envoyer de messages.
- Les paramètres publiés : chaque application range dans sa plage de gmem les valeurs qu'un autre plugin peut lire ;
  Espaces, qui n'a pas de paramètre, publierait ses curseurs Ctl (voir le chapitre suivant).

## Projet : l'interface et la mise au point

- ``menu("A|B|C")`` : un menu à la souris, dans tous les plugins (Espaces l'a pour ses modules utilisateurs,
  ``umod(`menu …)``) ; la fonction attend, en rendant la main, que l'utilisateur choisisse (les scripts tournent dans
  ``@gfx``, où ``gfx_showmenu`` est permis).
- ``typeof(x)`` : ``` `number ```, ``` `string ```, ``` `block ```, ``` `function ```, ``` `symbol ``` ; les tests
  ``is…`` existent, mais pas le symbole.
- ``assert(c, "texte")`` : une erreur nommée quand c est faux, pour les tests.
- ``log(n, s)`` : une ligne du journal au niveau n de ``verbose`` (0 à 3), que le module Settings règle.

## Les priorités proposées

1. Les chaînes (``substr``, ``find``, ``replace``, ``num``, ``match``, ``split``, ``join``), puis la lecture d'un
   fichier (``file(`read …)``, ``file(`lines …)``) et le transport en lecture : tout se fait dans le plugin, sans le
   script auxiliaire, et sert aussitôt aux scripts qui lisent des notes, des listes de sons, des partitions.
2. L'écriture de fichiers et ``aux`` : la file d'attente de la boîte aux lettres d'abord, puis l'attente qui rend la
   main, puis les commandes nouvelles du script auxiliaire (``append``, ``list``, ``ask``, ``action`` par nom) ; la
   version du script auxiliaire monte (1.12).
3. ``remote`` et ``shared`` : la coopération des plugins par les scripts.
4. Les blocs (``sort``, ``resize``…) et la mise au point.

Chaque étape a ses tests (Ex-00NN : ils doivent réussir dans les cinq plugins), ses codes d'erreur (une plage à
réserver, vérifiée libre dans les sources), et sa place dans le manuel général (« Le langage en détail », « Les fonctions
prédéfinies »).

## Les questions pour l'auteur

1. Les noms : des noms courts (``substr``, ``find``) ou préfixés (``str_sub``, ``str_find``) ?
2. ``file`` et ``aux`` : une opération par famille, avec un mot-clé (comme ``thread`` ou ``umod``), ou une primitive
   par opération ?
3. Les actions de REAPER depuis un script : toutes, ou une liste permise ?
4. ``remote`` : peut-on exécuter n'importe quel texte dans une autre application, ou seulement des fonctions qu'elle
   déclare (comme les fonctions ``ext`` des paquets d'actions d'Espaces) ?
