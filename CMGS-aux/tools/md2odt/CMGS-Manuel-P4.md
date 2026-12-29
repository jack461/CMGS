---
title: "CMGS — Partie IV"
lang: fr-FR
---

# Liste des erreurs

## Lire un message d'erreur

Les plugins de CMGS vérifient autant que possible les données et les opérations qu'on leur confie. Lorsqu'un
problème est détecté, ils le signalent par un **code d'erreur**, un nombre de quatre chiffres, accompagné le plus
souvent d'un message, dans le journal (module *System Log*), sous la forme :

```
ERR: 2474    Space : the library of trajectories is full (128) : "Spirale" not kept
```

Certains modules affichent aussi le code de la dernière erreur dans une de leurs cellules (par exemple la cellule 13 du
module *Play Control* du Game Master).

Chaque code est **unique** dans l'ensemble des sources de CMGS : on peut le chercher tel quel dans ce chapitre, et le
développeur peut le retrouver dans le code. Les codes sont classés ici par ordre numérique ; la colonne « Application »
indique le plugin qui le produit (« tous » : les bibliothèques communes, en particulier le langage mSL, présentes dans
tous les plugins).

**Erreurs de scripts.** Une erreur de **compilation** est signalée avec le numéro de la ligne et la position dans la
ligne où le compilateur s'est arrêté. Une erreur d'**exécution** arrête le processus qui l'a commise, et lui seul
(sauf en mode de mise au point, après `` call(`errLock, 1); `` : voir le § 13.3). Un script peut signaler lui-même une
erreur par la fonction `error(n)` : le code affiché est alors **10000 + n**. Dans la console mSL (§ 8.6), `? n`
donne l'explication de l'erreur n et le détail de sa dernière occurrence (l'identificateur en cause, le mot refusé…).

**Erreurs internes.** Les erreurs marquées « erreur interne » ou « erreur système » ne devraient pas se produire :
elles révèlent un défaut du logiciel ou une mémoire endommagée. Si l'une d'elles apparaît, notez les circonstances,
exportez le journal (touche `p`) et signalez-la à l'auteur ; il est en général prudent de recharger le projet.

## Les familles de codes

| Codes | Domaine |
|----------------------|------------------------------------------------------------------------------|
| 0100 à 0199 | mémoire statique, configurations de haut-parleurs du Game Master |
| 0200 à 0299 | tables d'Espaces, listes d'actions du Game Master |
| 0300 à 0399 | configurations de haut-parleurs et banques du Game Master |
| 0400 à 0499 | fichiers son, écran « Live » |
| 0500 à 0599 | lecture des clips (Game Master) |
| 0600 à 0699 | blocs de commande des lecteurs (FilePlayer), paramètres |
| 0700 à 0899 | tables du Game Master, matrices d'Espaces, modules définis par `gui` |
| 1000 à 1999 | compilateur, mémoire dynamique, exécution des scripts |
| 2000 à 2499 | syntaxe de mSL, lancement des scripts, tables d'Espaces |
| 2600 à 2999 | Interstys |
| 3000 à 4999 | compilateur, ramasse-miettes, ordonnanceur, erreurs internes d'Espaces |
| 6000 à 7999 | script auxiliaire, playlog, actions différées |
| 9000 à 9999 | erreurs internes et d'initialisation |
| 10000 et plus | erreurs signalées par les scripts (`error(n)`) |

Les codes de l'ancien manuel du Game Master qui ne figurent pas ici (par exemple 0310 à 0357, ou 0606 à 0610) ne sont
plus utilisés : ils concernaient les anciens fichiers de configuration séparés, remplacés par le Profile.

## Codes 0100 à 0999

| Code | Application | Signification |
|--------|----------------------|----------------------------------------------------------------------|
| 0101 | tous | Mémoire statique : borne basse d'un bloc absente (bloc endommagé). |
| 0103 | tous | Mémoire statique : allocation impossible, la zone demandée n'est pas disponible. |
| 0104 | tous | Mémoire statique : allocation impossible (zone insuffisante). |
| 0105 | tous | Mémoire statique : un bloc est déjà ouvert et n'a pas été terminé. |
| 0106 | tous | Mémoire statique : fin de bloc demandée alors qu'aucun bloc n'est ouvert. |
| 0107 | tous | Mémoire statique : mémoire insuffisante, ou fin de la mémoire endommagée. |
| 0109 | tous | Mémoire statique : création d'un tableau refusée hors du mode statique (la fonction rend 0). |
| 0111 | tous | Contrôle de la mémoire : type de bloc invalide. |
| 0112 | tous | Contrôle de la mémoire : longueur de bloc invalide. |
| 0113 | tous | Contrôle de la mémoire : les longueurs inscrites au début et à la fin du bloc ne correspondent pas. |
| 0114 | tous | Contrôle de la mémoire : les types inscrits au début et à la fin du bloc ne correspondent pas. |
| 0115 | tous | Contrôle de la mémoire : type de bloc invalide. |
| 0116 | tous | Ramasse-miettes : longueur de bloc invalide (mémoire endommagée). |
| 0117 | tous | Contrôle de la mémoire : longueurs de début et de fin de bloc différentes. |
| 0118 | tous | Ramasse-miettes : types de début et de fin de bloc différents (mémoire endommagée). |
| 0127 | script auxiliaire | Commande inconnue (numéro 127 ou plus) envoyée au script auxiliaire. |
| 0137 | Game Master | Configuration de haut-parleurs : table d'utilisation des HP de taille incorrecte. |
| 0140 | Game Master | Configuration de haut-parleurs : numéro de HP hors limites. |
| 0141 | Game Master | Configuration de haut-parleurs : numéro de configuration hors limites. |
| 0148 | tous | Interprète : instruction interne inconnue (code machine invalide). |
| 0202 | Espaces | Settings : cette configuration est déjà définie, et différente ; le chargement est annulé (règle redefine Cancel, par défaut pour conf ; voir redefine Warn, Keep, Replace). |
| 0203 | Espaces | Table de diffusion : erreur de syntaxe dans une déclaration de diffusion. |
| 0204 | Espaces | Table de diffusion : numéro de canal incorrect ou manquant dans une diffusion. |
| 0206 | Espaces | Table de diffusion : le caractère « > » est attendu. |
| 0207 | Espaces | Table de diffusion : numéro de paquet d’actions incorrect (1 à 16). |
| 0208 | Espaces | Table de diffusion : numéro d’opération incorrect dans un paquet d’actions. |
| 0209 | Espaces | Table de diffusion : un volume est attendu après dB. |
| 0210 | Espaces | Table de diffusion : conf ou prop est attendu après remove. |
| 0211 | Espaces | Table de diffusion : numéro de groupe manquant ou incorrect. |
| 0212 | Espaces | Table de diffusion : numéro de diffusion attendu après remove conf. |
| 0213 | Espaces | Table de diffusion : diffusion non définie (dans un groupe, ou après pad). |
| 0214 | Espaces | Table de diffusion : trop de diffusions après pad. |
| 0215 | Espaces | Table de diffusion : plus de 16 diffusions dans un groupe. |
| 0216 | Espaces | Table de diffusion : volume incorrect (vol). |
| 0217 | Espaces | Table de diffusion : ajustement de volume incorrect (vadj). |
| 0218 | Espaces | Table de diffusion : temps de morphing incorrect (morpht). |
| 0219 | Espaces | Table de diffusion : mode incorrect (opmod). |
| 0220 | Espaces | Table de diffusion : délai aléatoire incorrect (rdelay). |
| 0222 | Espaces | Table de diffusion : numéro de banque attendu. |
| 0223 | Espaces | Settings : ce préset (prop) est déjà défini, et différent ; le chargement est annulé (règle redefine Cancel, par défaut pour prop ; voir redefine Warn, Keep, Replace). |
| 0224 | Espaces | Table de diffusion : numéro de préset ou parenthèse attendus après prop. |
| 0225 | Espaces | Table de diffusion : numéro de préset ou parenthèse attendus après prop. |
| 0226 | Espaces | Table de diffusion : déclaration incorrecte dans un préset. |
| 0227 | Espaces | Table de diffusion : déclaration incorrecte dans un préset. |
| 0228 | Espaces | Table de diffusion : valeur de morpht attendue dans un préset. |
| 0229 | Espaces | Table de diffusion : valeur de rdelay attendue dans un préset. |
| 0230 | Espaces | Table de diffusion : diffusion non définie (indiff, outdiff, config) : elle doit être déclarée avant le préset. |
| 0231 | Espaces | Table de diffusion : numéro de diffusion attendu (indiff, outdiff, config). |
| 0233 | Espaces | Table de diffusion : numéro de diffusion attendu après defaultconf. |
| 0234 | Espaces | Table de diffusion : numéro de banque attendu (sgi, pad). |
| 0235 | Espaces | Table de diffusion : numéro de projecteur attendu (pload, psave, csave, pfreeze). |
| 0236 | Espaces | Table de diffusion : préset non défini (pload ; son numéro, ou son nom). |
| 0237 | Espaces | Table de diffusion : numéro ou nom de préset attendu (pload, psave). |
| 0238 | Espaces | Table de diffusion : numéro de préset attendu après remove prop. |
| 0239 | Espaces | Table de diffusion : numéro de couleur attendu (color). |
| 0240 | Espaces | Table de diffusion : numéro de couleur attendu (color). |
| 0241 | Espaces | Table de diffusion, préset (prop) : valeur attendue pour blur (0 à 100), hyper (0 à 1), ambitus (2 à 32) ou volume (-120 à 0 dB, ou Off). |
| 0250 | Espaces | Table de diffusion : numéro de haut-parleur (1 à 128), frame, size ou « ; » attendu (hppos). |
| 0251 | Espaces | Table de diffusion : « < », On, Off ou Sub attendu après un numéro de haut-parleur (hppos). |
| 0252 | Espaces | Table de diffusion : position x attendue, un nombre (hppos ; le cadre est vérifié à la fin : 2426). |
| 0253 | Espaces | Table de diffusion : position y attendue, un nombre (hppos ; le cadre est vérifié à la fin : 2426). |
| 0254 | Espaces | Table de diffusion : position z attendue, un nombre (hppos ; le cadre est vérifié à la fin : 2426). |
| 0255 | Espaces | Table de diffusion : On, Off, Sub, « , » ou « ; » attendu (hppos). |
| 0256 | Espaces | Table de diffusion : la configuration est trop grande (plus de 34 000 mots ; conf). |
| 0257 | Game Master | Liste d'actions trop longue. |
| 0258 | Game Master | Liste d'actions : adresse incorrecte (trop basse). |
| 0259 | Espaces | Table de diffusion : invert : une diffusion déclarée avant (et pas celle-ci) est attendue. |
| 0260 | Game Master | Table des macro-définitions saturée. |
| 0261 | Game Master | Action inconnue (non reconnue). |
| 0262 | Game Master | Macro-définition : symbole introuvable. |
| 0263 | Game Master | Action inconnue. |
| 0264 | Espaces | Settings, redefine : Cancel, Warn, Keep ou Replace est attendu (précédé ou non d'un genre : conf, prop, source, trajectory, hppos, group, actions, Curve, Meta, UserModule). |
| 0265 | Espaces | Settings : cet élément (source, trajectoire, disposition hppos, groupe, action, courbe, Meta, module utilisateur) est déjà défini, et différent ; règle redefine Cancel (annulation du chargement) ou Warn (l'ancien est gardé). |
| 0266 | Espaces | Settings, hppos : après hpcolor, un numéro de couleur dans [0, 16] est attendu (0 : aucune couleur). |
| 0267 | Espaces | Settings, hppos : la couleur d'un haut-parleur (le nombre après sa position, ou après On, Off, Sub) doit être un numéro dans [0, 16]. |
| 0269 | Espaces | Table de diffusion : état inconnu de l'analyseur (erreur interne). |
| 0297 | Espaces | Table de diffusion : caractère inattendu. |
| 0298 | Espaces | Table de diffusion : mot-clé inconnu. |
| 0299 | Espaces | Table de diffusion : l'analyseur s'est arrêté (erreur interne). |
| 0311 | Game Master | Configuration de haut-parleurs : numéro de configuration trop élevé. |
| 0312 | Game Master | Configuration de haut-parleurs : nombre de HP incorrect. |
| 0313 | Game Master | Configuration de haut-parleurs : identification de configuration invalide. |
| 0314 | Game Master | Configuration de haut-parleurs : identification de configuration invalide. |
| 0315 | Game Master | Configuration de haut-parleurs : numéro de HP invalide. |
| 0316 | Game Master | Configuration de haut-parleurs : le « 0 » final est absent. |
| 0317 | Game Master | Configuration de haut-parleurs : configuration déjà définie. |
| 0340 | Game Master | Banques : numéro de clip invalide. |
| 0341 | Game Master | Banques : numéro de clip de fin hors limites. |
| 0342 | Game Master | Banques : numéro de clip incorrect. |
| 0344 | Game Master | Banques : numéro de groupe invalide. |
| 0345 | Game Master | Banques : numéro de banque invalide. |
| 0348 | Game Master | Banques : numéro de mode de jeu invalide. |
| 0349 | Game Master | Banques : numéro de mode d'espace invalide. |
| 0350 | Game Master | Banques : volume minimum invalide. |
| 0351 | Game Master | Banques : volume maximum invalide. |
| 0352 | Game Master | Banques : « poids » du partiel invalide. |
| 0353 | Game Master | Banques : valeur des indicateurs (flags) invalide. |
| 0354 | Game Master | Banques : table des partiels pleine. |
| 0400 | Interstys | Fichier son : le fichier ne peut pas être ouvert. |
| 0401 | Interstys | Fichier son : nombre de canaux nul. |
| 0402 | Interstys | Fichier son : plus de 128 canaux. |
| 0403 | Interstys | Fichier son : fréquence d'échantillonnage hors de [2 400, 384 000] Hz. |
| 0404 | Game Master, FilePlayer | Fichier audio introuvable (clip absent). |
| 0405 | FilePlayer | Fichier son trop court (480 échantillons au plus). |
| 0406 | FilePlayer | Fichier son sans canal. |
| 0407 | FilePlayer | Numéro de clip invalide, ou clip introuvable. |
| 0408 | Interstys | Fichier son trop court (480 échantillons au plus). |
| 0411 | Interstys | Fichier son : numéro de ligne invalide pour le chargement. |
| 0412 | Interstys | Fichier son : la ligne de destination n'existe pas. |
| 0416 | Interstys | Fichier son : lecture incomplète (moins d'échantillons lus que prévu). |
| 0421 | Game Master | Fichier audio non pris en charge (probablement endommagé). |
| 0433 | FilePlayer | Fichier son : fréquence d'échantillonnage hors de [2 400, 384 000] Hz. |
| 0444 | FilePlayer | Lecture du fichier son incomplète (moins d'échantillons lus que demandé). |
| 0448 | Game Master | Fichier audio non pris en charge : plus de 128 canaux. |
| 0454 | FilePlayer | Lecture du fichier son : taille lue incorrecte. |
| 0464 | FilePlayer | Fichier son de plus de 128 canaux. |
| 0468 | Game Master | Fichier audio trop court. |
| 0490 | tous | Écran « Live » : erreur interne en libérant une boîte d'affichage. |
| 0491 | tous | Écran « Live » : erreur interne en libérant une boîte d'affichage. |
| 0492 | tous | Écran « Live » : erreur interne (boîte d'affichage incohérente). |
| 0493 | tous | Écran « Live » : erreur interne en libérant une boîte d'affichage. |
| 0496 | Game Master | Fichier audio non pris en charge (hors des limites du FilePlayer). |
| 0499 | FilePlayer | Fichier son trop long. |
| 0500 | Game Master | Erreur dans une commande de lecture de clip. |
| 0503 | Game Master | Lecture d'un clip : partiel invalide (aucune entrée). |
| 0504 | Game Master | Lecture d'un clip : partiel invalide. |
| 0505 | tous | Écran « Live » : rien à afficher (avertissement interne). |
| 0506 | Game Master | Lecture d'un clip : mode de jeu hors limites. |
| 0507 | Game Master | Lecture d'un clip : mode de jeu incorrect. |
| 0508 | Game Master | Lecture d'un clip : mode d'espace probablement non défini. |
| 0509 | Game Master | Lecture d'un clip : le mode d'espace désigne une configuration de HP non définie. |
| 0511 | Game Master | Aucun lecteur (FilePlayer) disponible. |
| 0513 | Game Master | Commande « loop » incorrecte. |
| 0515 | Game Master | Commande « play » incorrecte. |
| 0516 | Game Master | Commande de lecture inconnue. |
| 0517 | Game Master | Ce n'est pas une commande de lecture. |
| 0518 | Game Master | Clip injouable (introuvable ou invalide). |
| 0519 | Game Master | Aucune configuration de haut-parleurs trouvée. |
| 0601 | FilePlayer | Informations de clip reçues du Game Master incorrectes (type, taille, canaux ou fréquence). |
| 0602 | FilePlayer | Aucun canal de sortie indiqué : la première paire stéréo est utilisée. |
| 0603 | FilePlayer | Configuration de haut-parleurs invalide (premier jeu de canaux). |
| 0604 | FilePlayer | Configuration de haut-parleurs incorrecte (premier jeu de canaux). |
| 0605 | FilePlayer | Numéro de canal invalide (premier jeu de canaux). |
| 0613 | FilePlayer | Configuration de haut-parleurs invalide (second jeu de canaux). |
| 0614 | FilePlayer | Configuration de haut-parleurs incorrecte (second jeu de canaux). |
| 0615 | FilePlayer | Numéro de canal invalide (second jeu de canaux). |
| 0620 | FilePlayer | `` set(`pval, …) `` : les paramètres sont en lecture seule dans un FilePlayer. |
| 0621 | Espaces, Game Master, Interstys, ScriptMaster | `` set(`pval, …) `` : ce paramètre appartient à une autre application (il n'est donc pas modifié). |
| 0702 | Game Master | Table : nom réservé. |
| 0710 | Espaces | Matrices : libération d’une matrice qui n’était pas utilisée : erreur interne. |
| 0711 | Game Master | Table : identification de configuration invalide. |
| 0712 | Game Master | Table : identification de configuration invalide. |
| 0714 | Game Master | Table : identification de configuration invalide. |
| 0715 | Game Master | Table : identification de configuration invalide. |
| 0716 | Game Master | Table : identification de configuration invalide. |
| 0723 | Game Master | Table : identification de configuration invalide. |
| 0724 | Game Master | Table : identification de dossier invalide. |
| 0725 | Game Master | Table : identification de dossier invalide. |
| 0730 | Game Master | Table : données en trop à la fin de la table. |
| 0731 | Game Master | Table : fin de table incorrecte (état final inattendu). |
| 0732 | Game Master | Table : fin de table incorrecte (données non lues). |
| 0733 | Game Master | Table : la table ne contient aucune définition. |
| 0735 | Game Master | Table : erreur de syntaxe. |
| 0736 | Game Master | Configuration de haut-parleurs (table) : numéro de configuration hors limites. |
| 0737 | Game Master | Configuration de haut-parleurs (table) : adresse de configuration invalide. |
| 0738 | Game Master | Configuration de haut-parleurs (table) : numéro de configuration incohérent. |
| 0741 | Game Master | Table : les nombres ne correspondent pas. |
| 0747 | Game Master | Table : cette configuration existe déjà. |
| 0748 | Game Master | Table : dépassement de capacité. |
| 0756 | Game Master | Table : identification de configuration invalide. |
| 0759 | Game Master | Table des ensembles de clips (ClipSets) pleine. |
| 0777 | FilePlayer, Game Master | Capteurs : numéro de capteur ou nombre de commandes incorrect. |
| 0788 | Game Master | Table : capacité dépassée. |
| 0870 | Game Master, Interstys | Module défini par un script (`gui`) : description incorrecte. |
| 0871 | Game Master, Interstys | Module défini par un script (`gui`) : description incorrecte. |
| 0872 | Espaces | `settings(data( UserModule ... menu ... ))` : menu Configurations est attendu, et le module a besoin d'une diffusion liée à un projecteur (`diffusion ... bind Projector n`). |
| 0873 | Espaces | Module utilisateur, Save as new configuration... : un numéro de 1 à 4094 non défini est attendu (Replace configuration remplace une configuration existante), ou un nom qui n'est pas celui d'une autre configuration. |
| 0874 | Espaces | Module utilisateur, menu Configurations : aucun numéro de configuration libre, ou pas de mémoire. |
| 0880 | Game Master, Interstys | Module défini par un script (`gui`) : description incorrecte. |
| 0881 | Game Master, Interstys | Module défini par un script (`gui`) : description incorrecte. |
| 0882 | Game Master, Espaces, Interstys, ScriptMaster | `settings(data( UserModule ... ))` : un nom est attendu après UserModule ("nom", non vide). |
| 0883 | Game Master, Espaces, Interstys, ScriptMaster | `settings(data( UserModule ... ))` : une valeur hors de sa plage (columns 1 à 16, lines 1 à 16, groups 1 à 16, bind : le numéro de l’objet, conf 1 à 4095 ; scale log : 0 < min < max, sans bind), une clé qui ne s’applique pas à l’élément (cells, roles, lines : pad ; groups : dial ; label, fmt, min, max : slider, dial, value ; default : de même, et un pad sans bind, l’une de ses cases, à partir de 0 ; conf, init : diffusion), une clé avant tout élément, ou un élément lié deux fois. |
| 0884 | Game Master, Espaces, Interstys, ScriptMaster | `settings(data( UserModule ... ))` : un "texte" est attendu après la clé (un mot de plus de 8 caractères s’écrit entre guillemets). |
| 0885 | Game Master, Espaces, Interstys, ScriptMaster | `settings(data( UserModule ... ))` : bind : un objet de l’application est attendu (Espaces : Projector n), puis un de ses réglages permis pour cet élément (status, mode : pad, value ; volume, morph, blur, delay : slider, dial, value ; config : value, diffusion ; une diffusion peut n’en nommer aucun). |
| 0886 | Game Master, Espaces, Interstys, ScriptMaster | `settings(data( UserModule ... ))` : un module trop grand (64 éléments, 4096 caractères au plus), ou trop de modules dans les mêmes settings. |
| 0887 | Game Master, Espaces, Interstys, ScriptMaster | `settings(data( UserModule ... ))` : un élément incomplet (un pad sans ses cases ; une diffusion sans bind). |
| 0888 | Game Master, Espaces, Interstys, ScriptMaster | Module utilisateur : pas de mémoire pour lui, ou 255 modules utilisateurs déjà définis. |
| 0889 | Game Master, Espaces, Interstys, ScriptMaster | `settings(data( UserModule ... ))` : le nom d’un élément a 8 caractères au plus, et n’est pas celui d’un autre élément du module. |
| 0890 | Game Master, Espaces, Interstys, ScriptMaster | `settings(data( UserModule ... ))` : le texte d’une diffusion (`init`, ou la matrice identité) n’est pas une diffusion des entrées sur les sorties de la piste (« 1 > 1 ; 2 > 2, 3 0.5 »), ou aucun numéro de configuration n’est libre. |
| 0891 | Game Master, Espaces, Interstys, ScriptMaster | `umod(...)` : une commande est attendue en premier argument (`` `set ``, `` `get ``, `` `apply ``, `` `on ``, `` `handler ``, `` `run ``, `` `power ``, `` `show ``, `` `menu ``, `` `size ``, `` `bind ``, `` `preset ``, `` `onMemory ``, `` `memory ``, `` `reset `` ... : le message donne la liste). |
| 0892 | Game Master, Espaces, Interstys, ScriptMaster | `umod(..., module ...)` : aucun module utilisateur de ce nom ("nom"), de cet identifiant (1 à 255) ou de ce numéro (257 à 511). |
| 0893 | Game Master, Espaces, Interstys, ScriptMaster | `` umod(`on ...) ``, `` umod(`handler ...) ``, `` umod(`onSave\|`onLoad\|`onRandom\|`onHelp\|`onKey\|`onMemory ...) `` : une fonction (ou 0 pour la retirer) est attendue en dernier argument ; un geste s’écrit `` `left ``, `` `right ``, `` `Alt_left ``, `` `Shift_left ``, `` `Cmd_left ``, `` `Cmd_Shift_Alt_right `` ... ou `` `key `` (une ligne tapée). |
| 0894 | Game Master, Espaces, Interstys, ScriptMaster | `umod(...)` : pas de mémoire pour les valeurs et les fonctions du module, ou plus de 32 fonctions `` `on `` dans un module. |
| 0895 | Game Master, Espaces, Interstys, ScriptMaster | `umod(..., module, élément ...)` : le module n’a pas d’élément de ce nom (le nom donné à l’élément dans sa description, par exemple `` `diff ``). |
| 0896 | Game Master, Espaces, Interstys, ScriptMaster | `` umod(`set, module, élément, valeur) `` : quatre arguments ; un nombre pour un pad, un slider, un dial, une valeur ; un séparateur n’a pas de valeur. |
| 0897 | Game Master, Espaces, Interstys, ScriptMaster | `` umod(`apply, module, élément) `` : l’élément n’est pas une diffusion. |
| 0898 | Game Master, Espaces, Interstys, ScriptMaster | Module utilisateur : une fonction donnée par `` umod(`on ...) ``, `` umod(`handler ...) ``, `` umod(`onMemory ...) ``, etc. n’a pas pu être lancée (pas de processus libre, ou une erreur dans ses arguments) ; le System Log donne l’erreur. |
| 0899 | Game Master, Espaces, Interstys, ScriptMaster | Module utilisateur : son script (`script "fichier"`) est introuvable ; cherché tel quel s’il contient un « / », sinon dans le dossier Data du projet, puis dans REAPER/Data/CMGS. |
| 0900 | Game Master, Espaces, Interstys, ScriptMaster | `` umod(`power, module [, on]) `` : le module n’a pas de bouton On/Off (`power` dans sa description), ou on n’est pas un nombre (0 : Off). |
| 0901 | Game Master, Espaces, Interstys, ScriptMaster | `settings(data( UserModule ... ))` : un élément `matrix` sans taille (`rows n cols n`) ni lien (`bind Projector n`), un `bind` avec un réglage (une matrice montre les poids de l’objet), ou `scale` suivi d’autre chose que `lin` ou `dB`. |
| 0902 | Espaces | `umod(..., module, matrice ...)` : une commande invalide sur un élément `matrix` (`get`, `set`, `size`, `bind`, `on` seulement), une case hors de la matrice, un bloc attendu ou trop petit, une matrice qui montre les poids d’un projecteur (lecture seule), ou `size` / `bind` sur un élément qui n’est pas une matrice. |
| 0903 | Espaces | `` call(`target, n, m, rows, cols [, t]) `` : n n’est pas le numéro d’un projecteur, m n’est pas un bloc ou ne contient pas rows × cols valeurs, rows et cols hors de 1 … 128, t négatif, un nombre d’arguments faux, ou le projecteur est piloté par une vue d’une MetaSurface ou d’une Sound Brush. |
| 0904 | Espaces | `` umod(`menu, module, "A\|B\|C" [, `config [, c]]) `` : les articles ne sont pas une chaîne, un argument après eux n’est pas `` `config ``, ou la configuration cochée n’est pas un nombre. |
| 0905 | Espaces | Module utilisateur : l’élément `plan` n’existe que dans une application qui a un plan à montrer (la Scène d’Espaces). |
| 0906 | Game Master, Espaces, Interstys, ScriptMaster | `` umod(`dots, module, pad, cell, c1 [, c2 [, c3]]) `` : l’élément n’est pas un pad sans `bind`, la case n’est pas un nombre de 0 à 63, ou une couleur n’est ni un nombre de 0 à 0xFFFFFF, ni `` `mute ``, ni `` `solo ``, ni -1 (aucune). |
| 0907 | Game Master, Espaces, Interstys, ScriptMaster | Préset d’un module utilisateur (`UserModule "nom" preset n "ident" … End`) : un nom d’élément suivi de sa valeur (nombre ou chaîne) est attendu ; après `onLoad`, des nombres, des chaînes ou des symboles ; puis `End`. |
| 0908 | Game Master, Espaces, Interstys, ScriptMaster | Préset d’un module utilisateur : le module n’existe pas, ou aucun de ses pads n’a la clé `presets`. |
| 0909 | Game Master, Espaces, Interstys, ScriptMaster | `` umod(`preset, module, `save\|`load [, n]) `` : n n’est pas un nombre de 1 à 32 ; ou un préset est déjà en cours de lecture ou d’écriture. `` umod(`reset, module) `` : de même. `` umod(`random, module, x) ``, `` umod(`memory, module, x) `` : x n’est pas un nombre de 0 à 100. |
| 0910 | Game Master, Espaces, Interstys, ScriptMaster | Préset d’un module utilisateur : le fichier n’existe pas (dossier Data du projet, puis REAPER/Data/CMGS-data/Presets), ou n’a pas pu être lu. |
| 0911 | Game Master, Espaces, Interstys, ScriptMaster | Préset d’un module utilisateur : le fichier n’a pas pu être écrit (CMGS-auxiliary.eel arrêté, trop ancien ou occupé ; texte trop long). |
| 0912 | Game Master, Espaces, Interstys, ScriptMaster | Préset d’un module utilisateur : la fonction `onSave` a échoué, dure plus de 10 s, ou n’a pas rendu un `array(...)` de nombres, de chaînes et de symboles. Rien n’est écrit. |
| 0913 | Game Master, Espaces, Interstys, ScriptMaster | umod(`` `help `` ...) : forme incorrecte (`` `clear ``, `` `show ``, `` `hide ``, `` `title `` et un texte, des textes, `` `color `` ou `` `back `` et une couleur 0xRRGGBB). |
| 0914 | tous | settings(data( ... £ nom ... )) : aucune variable externe de ce nom (elle se déclare avant : ext nom = valeur), ou elle n’a pas de valeur, ou c’est un bloc ou une fonction. Un nombre, une chaîne ou un symbole est attendu. |
| 0915 | Interstys | get(`` `resource ``, "nom", `` `bus `` [, k [, n ou `` `free ``]]), get(`` `resource ``, "nom", `` `free ``) : le nom du propriétaire (1 à 32 caractères), le rang k de ce bus pour lui (depuis 1), un bus voulu n de 0 à 64 (0 : un bus libre) ou `` `free `` pour le rendre. |
| 0916 | tous | umod(`` `instance ``, module [, `` `a `` [, `` `b `` ...] [, `` `own ``]]) : les noms (symboles) de 1 à 4 instances, ou 0, sont attendus. |
| 0917 | Game Master, Espaces, Interstys, ScriptMaster | Menu Studio, Tools : la liste des outils n’a pas pu être lue : CMGS-auxiliary.eel ne tourne pas, est trop ancien (il faut la version 1.14 : relancer REAPER), ou est occupé. |

## Codes 1000 à 1999

| Code | Application | Signification |
|--------|----------------------|----------------------------------------------------------------------|
| 1001 | tous | Compilateur : mémoire insuffisante pour compiler. |
| 1002 | tous | Compilateur : débordement d'une table (par exemple un appel de plus de 250 arguments : pour une longue liste de constantes, employez `data`). |
| 1003 | tous | Compilateur : mémoire insuffisante pour la table des variables locales. |
| 1010 | tous | Compilateur : erreur en créant la table des constantes. |
| 1016 | tous | Création d'un processus impossible : plus de place. |
| 1025 | tous | Mémoire dynamique : initialisation impossible (zone de moins de 131 072 mots, ou déjà initialisée). |
| 1026 | tous | Mémoire dynamique (erreur système) : un bloc semble hors de la mémoire. |
| 1027 | tous | Mémoire dynamique (erreur système) : un bloc libre n'a pas le type « free ». |
| 1028 | tous | Mémoire dynamique (erreur système) : bloc plus petit que prévu. |
| 1029 | tous | Mémoire dynamique (erreur système) : les tailles de début et de fin d'un bloc diffèrent. |
| 1030 | tous | Mémoire dynamique (erreur système) : le type de fin de bloc n'est pas celui d'un bloc libre. |
| 1031 | tous | Mémoire dynamique (erreur système) : élément de liste incorrect. |
| 1032 | tous | Mémoire dynamique : le bloc relu après allocation est incorrect. |
| 1033 | tous | Mémoire dynamique : plus de bloc libre ; le processus qui demandait de la mémoire s'arrête. |
| 1034 | tous | Mémoire dynamique (erreur système) : bloc libre suivant invalide. |
| 1035 | tous | Mémoire dynamique (erreur système) : bloc libre précédent invalide. |
| 1036 | tous | Mémoire dynamique (erreur système) : élément de liste incorrect. |
| 1037 | tous | Mémoire dynamique (erreur système) : erreur en tête de liste. |
| 1038 | tous | Mémoire dynamique (erreur système) : erreur en fin de liste. |
| 1039 | tous | Mémoire dynamique (erreur système) : un bloc semble hors de la mémoire. |
| 1040 | tous | Mémoire dynamique endommagée. |
| 1100 | tous | Appel de `malloc` incorrect (nombre d'arguments). |
| 1104 | tous | `sprintf` : trop de paramètres. |
| 1271 | tous | Compilateur : impossible d'allouer la mémoire nécessaire. |
| 1272 | tous | Compilateur : impossible d'allouer la mémoire nécessaire. |
| 1273 | tous | Compilateur : impossible d'allouer les structures de compilation. |
| 1274 | tous | Compilateur : impossible d'allouer les structures de compilation. |
| 1275 | tous | Compilateur : tables des variables non disponibles. |
| 1276 | tous | Compilateur : allocation de mémoire impossible. |
| 1277 | tous | Compilateur : allocation de mémoire impossible. |
| 1278 | tous | Compilateur : impossible d'allouer les chaînes constantes. |
| 1279 | tous | Compilateur : trop de constantes statiques. |
| 1423 | tous | Table des variables « semi-locales » (`loc`) pleine : impossible de la mettre à jour. |
| 1601 | tous | Ordonnanceur : plus d'entrée libre pour une nouvelle tâche. |
| 1602 | tous | Ordonnanceur : trop de tâches actives. |
| 1603 | tous | Ordonnanceur : libération d'une entrée de tâche invalide (erreur interne). |
| 1604 | tous | Ordonnanceur : libération d'une entrée de tâche encore attachée à une liste (erreur interne). |
| 1619 | tous | Débordement de la pile (expression trop profonde, ou récursion trop profonde) : le processus s'arrête. |
| 1620 | tous | Une fonction est attendue (appel d'une valeur qui n'est pas une fonction). |
| 1621 | tous | Appel de fonction : nombre d'arguments incorrect. |
| 1622 | tous | Une fonction est attendue. |
| 1623 | tous | Appel de fonction : paramètres incorrects. |
| 1627 | tous | Affectation à l'adresse 0 (variable non initialisée). |
| 1628 | tous | Affectation à l'adresse 0 (variable non initialisée). |
| 1629 | tous | Écriture indexée hors d'un bloc (indice négatif ou trop grand), ou hors de la partie utilisée de la pile. |
| 1630 | tous | Écriture indexée dans quelque chose qui n'est pas un bloc (par exemple un tableau non défini, qui vaut 0). |
| 1631 | tous | `poke` : arguments ou adresse incorrects. |
| 1632 | tous | `settings` (ou `table`) appelé sans argument. |
| 1633 | tous | `settings` : plus de 1024 arguments (utiliser un bloc `data`). |
| 1634 | tous | Écriture `` t[`clé] = v `` dans une table associative : la clé n’y est pas (un bloc ne s’agrandit pas ; prévoir la paire à sa création). |
| 1640 | tous | `settings(data( GUI ... ))` : une clé est attendue (theme, shade, size, style, tabs, variant, fonts, palette, hue, chroma, light, danger, hover, disabled, fadetime, title, tcolor, tstyle, tfont, fontlist, mframe, mradius, mthick, mcolor, mlight, tabcount, adjust, ucolor, assign, ptext, bold, ftext, fbold, fwidth, gapx, gapy, corners, fade, extend, select, contrast, frame, radius, thick, color, opacity, defaults, default, restore) ; après default (le défaut de l'utilisateur), size et tabcount ne sont pas acceptés, ni restore (theme l'est depuis le 2026-11-28). |
| 1641 | tous | `settings(data( GUI ... ))` : une valeur hors de sa plage. |
| 1642 | tous | `settings(data( GUI ... ))` : une valeur parmi celles de la clé est attendue (frame : None, Rect, Round ; color : Cell, Lighter, Darker, Grey ; extend, bold, fbold : Off, On ; tcolor : Border, Accent, Text ; tstyle : Std, Bold, Italic, BoldItalic ; tfont : Std, le numéro d'une police de la liste ou son nom entre guillemets (liste pleine : 16) ; fontlist : des noms de polices entre guillemets (16 au plus) ou Std ; mframe : Auto, None, Rect, Round ; mcolor : Border, Accent, Text, Grey ; style : Classic, Soft ; tabs : Style, Always, Hover ; variant : Std, Faded, Text, Outline ; palette : Theme, Mono, Analog, Complement, Spectrum, Muted, Pastel, Contrast ; danger : Red, Palette ; adjust : un rôle (Action, Choice, Navigation, Value, Object, State, Danger, Alert, Mute, Solo, Off, Information, Empty, ou Identity suivi d'une lettre A ... P), une palette ou reset ; theme : 0 ... 11 ou un nom entre guillemets, "Light Blue" (ou "Default"), "Black", "Tron", "Light Cyan", "Orange", "Blue", "Dark Cyan", "Dark Green", "Dark Red", "Light Amber", "Neon Green", "Light Magenta"). |
| 1643 | tous | `settings(data( GUI tabcount n ))` : moins d'onglets refusé, pas assez d'onglets vides (seuls les onglets sans module ni affichage live sont supprimés : les derniers d'abord, puis ceux du milieu) ; rien n'est changé. |
| 1644 | ScriptMaster, FilePlayer | `settings(data( Layout ... ))` : une clé est attendue (Clear, Tabs, Tab, Height, Current, Dump) ; après Tab n : name, panes, widths, live, pane1 ... pane4 ; live : On ou Off. |
| 1645 | ScriptMaster, FilePlayer | `settings(data( Layout ... ))` : un nombre hors de sa plage (Tab, Tabs, Current : 1 ... 16 ; panes : 1 ... 4 ; widths : 1 ... 100000 ; Height : 0 ... 100000). |
| 1646 | ScriptMaster, FilePlayer | `settings(data( Layout ... ))` : un texte entre guillemets est attendu (Tab n name "nom", Height "module" h). |
| 1647 | ScriptMaster, FilePlayer | `settings(data( Layout Tabs n ))` : moins d'onglets refusé, pas assez d'onglets vides (mettre Clear avant) ; rien n'est changé. |
| 1648 | ScriptMaster, FilePlayer | `settings(data( Layout Height "module" h ))` : aucun module de ce nom. |
| 1649 | tous | `settings(data( GUI assign ... ))` ou Cmd + Alt + clic droit sur une cellule : trop d'étiquettes de pads (64), trop de types donnés aux cellules (128) ou de règles (64 : un type quand la cellule montre un texte). |
| 1650 | Espaces | `settings(data( Curve id ... ))` : un numéro de courbe (1 à 64) ou un nom est attendu, ou plus de courbe libre pour un nouveau nom. |
| 1651 | Espaces | `settings(data( Curve ... name ... ))` : un nom de 1 à 31 caractères, sans guillemet, est attendu ; ou ce nom est celui d’une autre courbe. |
| 1652 | Espaces | `settings(data( Curve ... ))` : type Env, Wave, HEnv, QWave ou HWave ; periodic On ou Off. |
| 1653 | Espaces | `settings(data( Curve ... points ... ))` : des points x y c (2 à 128), x de 0 à 1 sans décroître, c de −1 à 1. |
| 1654 | Espaces | `settings(data( Curve ... points ... ))` : un y hors de la plage du type (0 à 1 pour Env et HEnv, −1 à 1 pour les formes d’onde). |
| 1655 | Espaces | `settings(data( Curve ... sustain ... ))` : un numéro de point de la courbe, ou Off ; seule une enveloppe (Env) a un point de sustain. |
| 1656 | Espaces, Interstys | Curves, export : pas de courbe, le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit. |
| 1657 | Espaces, Interstys | `` curve(`samples, c, a [, type]) `` ou `` curve(`points, c, a [, type]) `` : les arguments ; c, un numéro de courbe (1 à 64) ou un nom ; le mode samples : les types Env et Wave seulement. |
| 1658 | Espaces, Interstys | `curve(...)` : le troisième argument, un bloc (malloc, array, data) ; le mode samples : 2 à 4096 valeurs ; le mode points : 2 à 128 points x y c (x de 0 à 1 sans décroître, y dans les bornes du type, c de -1 à 1). |
| 1659 | Espaces, Interstys | `curve(...)` : un nouveau nom, mais aucune courbe libre (64 courbes). |
| 1666 | tous | Les mots 0 à 7 de la mémoire ont été modifiés (erreur grave, mémoire endommagée). |
| 1667 | tous | Les mots 0 à 7 de la mémoire ont été modifiés (erreur grave, mémoire endommagée). |
| 1668 | tous | Les mots 0 à 7 de la mémoire ont été modifiés (erreur grave, mémoire endommagée). |
| 1669 | tous | Les mots 0 à 7 de la mémoire ont été modifiés (erreur grave, mémoire endommagée). |
| 1670 | tous | Les mots 0 à 7 de la mémoire ont été modifiés (erreur grave, mémoire endommagée). |
| 1675 | tous | Compilateur : structure interne incorrecte. |
| 1677 | tous | Création de la table des variables « semi-locales » d'un processus impossible (dictionnaire plein). |
| 1717 | tous | Une erreur a déjà été détectée : le script n'est pas lancé. |
| 1796 | tous | Copie d'un bloc impossible : mémoire insuffisante. |
| 1901 | tous | Instruction illégale « 0 » : code exécutable endommagé. |
| 1980 | tous | Interprète invalide (erreur interne). |
| 1983 | tous | Compilateur invalide (erreur interne). |
| 1999 | tous | Paramètre de `compile` incorrect (une chaîne est attendue). |

## Codes 2000 à 2999

| Code | Application | Signification |
|--------|----------------------|----------------------------------------------------------------------|
| 2011 | tous | Compilateur : chaînage interne rompu (erreur à la libération). |
| 2101 | tous | Conversion d'une chaîne en nombre : chaîne vide. |
| 2103 | tous | Conversion d'une chaîne en nombre : chaîne vide ou caractère illégal. |
| 2104 | tous | Conversion d'une chaîne en nombre : aucun chiffre après le « e » de l'exposant. |
| 2105 | tous | Conversion d'une chaîne en nombre : un nombre est attendu après le signe « - » ou « + ». |
| 2106 | tous | Conversion d'une chaîne en nombre : caractère inattendu. |
| 2201 | tous | Erreur de syntaxe sur un opérateur. |
| 2202 | tous | Erreur de syntaxe : opérande incorrect. |
| 2203 | tous | Fin de fichier inattendue. |
| 2204 | tous | Caractère inattendu. |
| 2205 | tous | Fin de fichier inattendue. |
| 2206 | tous | Erreur de syntaxe dans un opérateur. |
| 2207 | tous | Opérande manquant. |
| 2208 | tous | Fin de fichier inattendue. |
| 2209 | tous | Fin de fichier inattendue (chaîne ou constante non terminée). |
| 2210 | tous | Fin de fichier inattendue. |
| 2220 | tous | Erreur de syntaxe. |
| 2221 | tous | Compilateur : erreur de chaînage interne. |
| 2222 | tous | Compilateur : erreur de chaînage interne. |
| 2223 | tous | Compilateur : erreur de chaînage interne. |
| 2224 | tous | Parenthèse ou crochet fermant manquant. |
| 2225 | tous | Parenthèses ou crochets mal imbriqués. |
| 2226 | tous | Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`. |
| 2227 | tous | Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`. |
| 2228 | tous | Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`. |
| 2229 | tous | Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`. |
| 2230 | tous | Erreur de syntaxe dans une déclaration (point-virgule attendu). |
| 2231 | tous | Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`. |
| 2232 | tous | Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`. |
| 2233 | tous | Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`. |
| 2234 | tous | Caractère invalide dans un `data`. |
| 2235 | tous | Erreur dans une instruction `import`. |
| 2236 | tous | Opérateur sans ses opérandes : une expression incomplète (par exemple « 2 + ; »). |
| 2251 | tous | Erreur dans la définition d'une fonction (`function`). |
| 2252 | tous | Erreur dans la définition d'une fonction (`function`). |
| 2253 | tous | Erreur dans la définition d'une fonction (`function`). |
| 2254 | tous | Erreur dans la définition d'une fonction (`function`). |
| 2255 | tous | Erreur dans les paramètres d'une fonction (un « ; » n'est permis que dans la forme variadique `(n; args)`). |
| 2256 | tous | Lambda-expression (`function (x) (…)`) : son corps doit suivre ses paramètres (et ses groupes `local(…)`), entre parenthèses. |
| 2257 | tous | Lambda-expression (`function (x) (…)`) : une parenthèse ouverte n'est pas fermée. |
| 2258 | tous | Trop de lambda-expressions dans un même texte (62 au plus). |
| 2259 | tous | Lambda-expression : son code compilé n'est pas trouvé (erreur interne du compilateur). |
| 2301 | tous | Identificateur trop long. |
| 2302 | tous | Erreur lexicale (caractère ou suite de caractères non reconnus). |
| 2303 | tous | Compilateur : \` suivi d'un caractère qui ne donne pas une ponctuation (erreur interne). |
| 2331 | tous | Erreur de syntaxe dans une expression entre parenthèses. |
| 2332 | tous | Erreur de syntaxe dans des crochets. |
| 2333 | tous | Indexation : il faut un identificateur ou une expression avant les crochets. |
| 2334 | tous | Erreur dans une construction `gmem[…]`. |
| 2335 | tous | Erreur de syntaxe dans un appel de fonction. |
| 2336 | tous | Erreur de syntaxe dans un `while`. |
| 2337 | tous | Erreur de syntaxe dans un `while`. |
| 2338 | tous | Erreur de syntaxe dans une expression entre parenthèses. |
| 2341 | tous | Unité inconnue dans une expression. |
| 2404 | tous | Le fichier n'a pas pu être ouvert. |
| 2405 | tous | Le script n'a pas pu être ouvert. |
| 2406 | tous | Pas de processus disponible pour exécuter le script. |
| 2407 | tous | Trop de fichiers à compiler en même temps : ce fichier est ignoré. |
| 2408 | tous | Impossible de créer un nouveau processus. |
| 2409 | tous | Une erreur dans le script a empêché sa compilation (aucun code produit). |
| 2410 | tous | Aucun processus disponible. |
| 2411 | tous | `thread` : nombre d'arguments incorrect. |
| 2412 | tous | Entrée d'ordonnanceur incorrecte (erreur interne). |
| 2413 | tous | Code exécutable incorrect. |
| 2414 | tous | Processus incorrect. |
| 2415 | tous | `` thread(`new, …) `` : une fonction est attendue. |
| 2416 | tous | Code exécutable incorrect. |
| 2417 | tous | Pas de pile définie pour le processus (erreur interne). |
| 2418 | tous | Pas de table des variables globales (erreur interne). |
| 2419 | tous | Pas de table des variables pointeurs (erreur interne). |
| 2420 | tous | Pas de table des variables propres (erreur interne). |
| 2421 | tous | Appel de fonction : le nombre d'arguments ne correspond pas au nombre de paramètres. |
| 2423 | Espaces | hppos frame : deux nombres a b (a < b) ou Metres attendus. |
| 2424 | Espaces | hppos size : trois nombres X Y Z attendus (les dimensions en mètres, positives). |
| 2425 | Espaces | hppos frame Metres : les dimensions sont nécessaires (size X Y Z). |
| 2426 | Espaces | hppos : la position d'un haut-parleur sort du cadre (frame a b : [a, b] ; Metres : [0, X] × [0, Y] × [0, Z] ; sans frame : [−5, 5]) ; le log donne le haut-parleur. |
| 2427 | Espaces | hppos : trop d'entrées. |
| 2428 | Espaces | hppos : mémoire insuffisante pour les positions. |
| 2429 | Espaces | Meta : un nom entre guillemets est attendu (Meta, param, output, preset). |
| 2430 | Espaces | Meta : un mot ou une valeur n’est pas celui attendu (block, link, param, output, preset, End ; LFO, Random, Math ; « > » ; un nombre). |
| 2431 | Espaces | Meta : trop de blocs (16), de lignes de paramètres (16), de sorties (8), d’entrées d’un bloc (4) ou de métas lus avant l’image suivante (4). |
| 2432 | Espaces | Meta : ce n’est pas l’étiquette d’un bloc déclaré avant (block). |
| 2433 | Espaces | Meta : ce n’est pas un réglage du bloc (link, param). |
| 2434 | Espaces | Meta : aucun méta libre (16 au plus), ou pas assez de blocs libres dans la réserve (64). |
| 2435 | Espaces | Meta, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit. |
| 2436 | Espaces | `settings(data( MetaSurface ... meta ... ))` : un numéro de méta (1 à 16) ou un « nom » est attendu. |
| 2437 | Espaces | MetaSurface : aucun méta de ce nom (clé meta des settings) ; le bloc Meta « nom » … End doit être lu avant ou dans les mêmes settings. |
| 2438 | Espaces | D3_config : l’argument n’est pas une liste de mots (data(…)). |
| 2439 | Espaces | Couleur attendue, de 0 à 0xFFFFFF (bgcolor). |
| 2440 | Espaces | Fichier de configuration non trouvé. |
| 2441 | Espaces | `settings(data( MetaSurface n ... ))` : un numéro de MetaSurface (1 à 32) est attendu. |
| 2443 | Espaces | `settings(data( MetaSurface ... ))` : une valeur hors de sa plage (réglages, zone, place, glide, cycle, depth). |
| 2444 | Espaces | `settings(data( MetaSurface ... ))` : un mot de la liste de la clé est attendu (surface Rect, Disk ; rule Fixed, Distance ; edge Fade, Full (ou un nombre de 0 à 1) ; brush Mouse, Path ; mode Once, Loop, Back, Reverse ; speed Path, Points ; chain AB, ABC, ABCD ; flip None, X, Y, XY ; dyn Linear, Quad, Cubic, Quartic, Quintic, Exp, Circle, Sine, Elastic, Bounce). |
| 2445 | Espaces | `settings(data( MetaSurface ... name ... ))` : un « texte » est attendu. |
| 2446 | Espaces | `settings(data( MetaSurface ... zone ... ))` : plus de 32 configurations. |
| 2447 | Espaces | `settings(data( MetaSurface ... ))`, `settings(data( Space ... ))` : dyn, modrot, modspeed, modmix : Curve n (1 à 64) ou Curve "nom" (une courbe du projet, ou d’un bloc Curve placé avant) est attendu. |
| 2448 | Espaces | `settings(data( MetaSurface ... A ... ))` : une trajectoire est attendue après A, B, C ou D (Space : A à H ; None, Circle, Square, Star, Spiral, Central, Edit A à D, T1 à T128). |
| 2449 | Espaces | `settings(data( MetaSurface ... ))` : place ou flip sans A, B, C, D ou path avant. |
| 2450 | Espaces | MetaSurface, export : aucune MetaSurface utilisée, le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, ou le texte est trop long : rien n’est écrit. |
| 2451 | Espaces | MetaSurface, export : le fichier n’a pas pu être écrit. |
| 2452 | Espaces | `` trajectory(`xyz, t, a [, `closed]) `` ou `` trajectory(`xy, t, a [, `closed]) `` : les arguments ; t, un numéro de trajectoire (1 à 128) ou un nom (31 caractères au plus, sans guillemet) ; le quatrième, closed ou open. |
| 2453 | Espaces | `trajectory(...)` : le troisième argument, un bloc (malloc, array, data), de 1 à 4096 points (3 nombres par point en mode xyz, 2 en mode xy), les coordonnées de −10 à 10. |
| 2454 | Espaces | `trajectory(...)` : un nouveau nom, mais aucune trajectoire vide (128 trajectoires). |
| 2455 | Espaces | `settings(data( SoundBrush n ... ))` : un numéro de Sound Brush (1 à 32) est attendu. |
| 2456 | Espaces | `settings(data( SoundBrush ... ))` : une clé des MetaSurfaces qu’une Sound Brush n’a pas (zone, aspect, surface, band, stretch, rule, edge). |
| 2457 | Espaces | `settings(data( SoundBrush ... inputs ... ))` ou `outputs` : une permutation est attendue, des numéros de 1 à 128 tous différents. |
| 2458 | Espaces | Sound Brush, export : aucune Sound Brush utilisée, le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit : rien n’est écrit. |
| 2459 | Espaces | Hppos use : cette disposition des haut-parleurs (son nom, ou son numéro) n’est pas définie (hppos "nom" … ; d’abord). |
| 2460 | Espaces | Projet : des enregistrements de la configuration trop grands, perdus au chargement. |
| 2461 | Espaces | Configurations, copie ou renumérotation : un numéro de source (1 à 255) ou de diffusion (1 à 4094) est attendu. |
| 2462 | Espaces | Configurations : ce numéro est déjà utilisé : supprimer d’abord la source ou la diffusion. |
| 2463 | Espaces | Configurations, copie ou renumérotation : un numéro de source (1 à 255) ou de diffusion (1 à 4094) est attendu. |
| 2464 | Espaces | Configurations : ce numéro est déjà utilisé : supprimer d’abord la source ou la diffusion. |
| 2465 | Espaces | Configurations : la diffusion n’est plus définie. |
| 2466 | Espaces | Configurations : pas de mémoire pour la copie. |
| 2467 | Espaces | Export (Configurations, Trajectories) : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien (à relancer), ou est occupé : rien n’est écrit. |
| 2468 | Espaces | Export (Configurations, Trajectories) : le texte est trop long : rien n’est écrit. |
| 2469 | Espaces | Hppos : trop de dispositions nommées des haut-parleurs (64 au plus). |
| 2470 | Espaces | Numéro de trajectoire attendu, de 1 à 128 (trajectory). |
| 2471 | Espaces | « nom », closed, open ou « : » attendu (trajectory). |
| 2472 | Espaces | Coordonnée attendue, de −10 à 10 (trajectory ; ou plus de 4096 points). |
| 2473 | Espaces | « , » ou « ; » attendu (trajectory). |
| 2474 | Espaces | Trajectoire de GRM Spaces déposée : la bibliothèque est pleine (128). |
| 2475 | Espaces | Edit, copie du tracé dans la bibliothèque : elle est pleine. |
| 2476 | Espaces | Edit, copie du tracé dans la bibliothèque : il faut au moins 2 points. |
| 2477 | Espaces | Export (Configurations, Trajectories) : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien (à relancer), ou est occupé : rien n’est écrit. |
| 2478 | Espaces | Export (Configurations, Trajectories) : le texte est trop long : rien n’est écrit. |
| 2480 | Espaces | Edit, export : la configuration n’a pas de point. |
| 2481 | Espaces | Edit, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien (à relancer), ou est occupé : rien n’est écrit. |
| 2482 | Espaces | Edit, export : le texte est trop long : rien n’est écrit. |
| 2483 | Espaces | Edit, export : le fichier n’a pas pu être écrit. |
| 2484 | Espaces | Edit : la configuration de la bibliothèque a plus de 128 points : elle n’est pas chargée. |
| 2485 | Espaces | Edit, export d’une trajectoire (.xml) : il faut au moins 2 points. |
| 2486 | Espaces | Edit, settings : un bloc Edit A, B, C ou D est attendu. |
| 2487 | Espaces | Edit, settings : name attend un "texte". |
| 2488 | Espaces | Edit, settings : kind attend Speakers, Sources ou Trajectory. |
| 2489 | Espaces | Edit, settings : une clé (name, kind, closed, smooth, free, point) ou Edit est attendue. |
| 2490 | Espaces | Edit, settings : une valeur hors de sa plage (coordonnées, courbures, On / Off). |
| 2491 | Espaces | Edit, settings : plus de 128 points. |
| 2492 | Espaces | Numéro de source attendu, de 1 à 255 (source). |
| 2493 | Espaces | « "nom" » ou « : » attendu après le numéro (source). |
| 2494 | Espaces | Numéro de point attendu, de 1 à 128, suivi de « < » (source ; ou plus de 128 points). |
| 2495 | Espaces | Coordonnée attendue, entre −1 et 1, ou LFE à la place des trois coordonnées (source). |
| 2496 | Espaces | « , » ou « ; » attendu (source). |
| 2497 | Espaces | Space (préset) : la source n’est pas déclarée. |
| 2498 | Espaces | Space (préset) : un numéro de source (ou Mono) est attendu. |
| 2499 | Espaces | Source n : speakers : deux numéros de haut-parleurs, de 1 à 128, le premier au plus égal au second, sont attendus (ou aucun : tous les haut-parleurs). |
| 2501 | Espaces | Conf Editor : la configuration n’est pas définie (chargement, Add, Subtract). |
| 2502 | Espaces | Conf Editor : un numéro de configuration entre 1 et 4094 est attendu (Save as, Rename). |
| 2503 | Espaces | Conf Editor : (plus utilisé depuis le 2026-11-21 : une matrice vide est enregistrée comme une configuration sans source). |
| 2504 | Espaces | Conf Editor : plus de mémoire pour la configuration. |
| 2505 | Espaces | Conf Editor : le ring est plein (64 configurations) : en retirer une d’abord. |
| 2506 | Espaces | Conf Editor : plus de numéro libre pour une nouvelle configuration. |
| 2507 | Espaces | Conf Editor : un facteur entre 0.1 et 10 (ou entre -20 dB et +20 dB) est attendu (cellule 3, Other value). |
| 2510 | Espaces | `settings(data( Reverb X ... ))` : une réverbération A, B, C, D (ou 1 à 4) est attendue après Reverb. |
| 2511 | Espaces | `settings(data( Reverb ... ))` : une valeur hors de sa plage (les réglages, ceux des curseurs du module ; return, send, dry : des dB ou Off ; channels 1 à 128 ; nearest 1 à 8 ; depth −100 à 100). |
| 2512 | Espaces | `settings(data( Reverb ... ))` : un mot de la liste de la clé est attendu (on On, Off ; preset Salle, Cathedrale, Boite, Gel, Respire, Nuage, Spirale ; matrix Householder, Hadamard, Ring, Mesh ; loop Decay, Freeze, Grow ; tailmode Normal, Gate, Swell ; delays Geometric, Linear, Harmonic, Equal, Random ; law Default, Add, Scale, Oct, dB ; uni On, Off). |
| 2513 | Espaces | `settings(data( Reverb ... ))` : après mod, une entrée est attendue (Decay, Damping, Size ; Dry p, Send p) ; après send, dry, mod Dry, mod Send, un numéro de projecteur de 1 à 24. |
| 2514 | Espaces | `settings(data( Reverb ... mod ... ))` : une source est attendue : B1 à B64 (ou 1 à 64), None ou Off. |
| 2515 | Espaces | Reverb, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit. |
| 2516 | Espaces | Banks, Type a number... : un numéro de configuration dans [0, 4094] est attendu (0 : l'item vidé ; un numéro non défini est gardé, marqué « n ? »). |
| 2520 | Espaces | `settings(data( Listener X ... ))` : un point d’écoute A, B, C, D (ou 1 à 4) est attendu après Listener. |
| 2521 | Espaces | `settings(data( Listener ... ))` : une valeur hors de sa plage (channel 1 à 128 ou Auto ; level −60 à 24 dB ; at, room : des mètres, room 0,5 à 1000 ; yaw, roll −180 à 180 ; pitch −90 à 90 ; spacing 0 à 2 m ; angle 0 à 90 ; directivity 0 à 1 ; width 0 à 2 ; mindist 0,1 à 5 m ; outside 0, 1, 2 ou 4). |
| 2522 | Espaces | `settings(data( Listener ... ))` : un mot de la liste de la clé est attendu (output Off, Stereo ; mode Replace, Add ; mute On, Off ; pair AB, XY, ORTF, NOS, Blumlein, MS, Mono ; delays Real, Aligned ; gain Distance, None ; outside Off, On). |
| 2523 | Espaces | Listener, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit. |
| 2524 | Espaces | `settings(data( Space n ... ))` : un projecteur 1 à 16 est attendu après Space. |
| 2525 | Espaces | `settings(data( Space ... ))` : une valeur hors de sa plage (at, place x y z −4 à 4 ; size, place size 0,05 à 10 ; les angles −360 à 360 ; reach 0 à 3 ; level −120 à 12 dB ; rolloff 1 à 24 ; mix, spread 0 à 1 ; radius 0,05 à 1,5 ; glide 1 à 300 s ; speed −240 à 240 ; roomsize 1 à 2 ; space 1 à 255, None ou Mono), ou place sans trajectoire (A à H) ni path avant lui. |
| 2526 | Espaces | `settings(data( Space ... ))` : un mot de la liste de la clé est attendu (mode Trajectory, Direct, Move ; attached, anim, limit On, Off ; law Equal, Radius, DBAP ; chain AB, ABC ... ABCDEFGH, AA ; pace Path, Points ; dyn Linear, Quad, Cubic, Quartic, Quintic, Exp, Circle, Sine, Elastic, Bounce ; frame Absolute, Trajectory). |
| 2527 | Espaces | `settings(data( Bass ... ))` : une valeur hors de sa plage (freq 20 à 400 Hz ; sub, lfe −40 à 20 dB ; lfelp 20 à 400 Hz ou Off). |
| 2528 | Espaces | `settings(data( Bass ... ))` : un mot de la liste de la clé est attendu (on On, Off ; order LR2, LR4, LR8 ; law Nearest, Distance, All). |
| 2529 | Espaces | Bass, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit. |
| 2530 | Espaces | Edit, les points deviennent les haut-parleurs d’Espaces : l’éditeur n’a pas de point. |
| 2531 | Espaces | Edit, les points deviennent les haut-parleurs d’Espaces : la disposition est refusée (l’erreur juste avant dans le log : un point hors du cadre, plus de mémoire) ; rien ne change. |
| 2532 | Espaces | Edit, nouvelle disposition nommée des haut-parleurs : le nom a 31 caractères au plus. |
| 2533 | Espaces | Edit, nouvelle disposition nommée des haut-parleurs : il y a déjà 64 dispositions nommées (module Configurations, vue Speakers : en supprimer une). |
| 2534 | Espaces | Configurations, vue Speakers (renommer, copier, nommer) : le nom d’une disposition a 31 caractères au plus. |
| 2535 | Espaces | Configurations, vue Speakers (renommer, copier, nommer) : une disposition porte déjà ce nom. |
| 2536 | Espaces | Configurations, vue Speakers (copier, nommer) : il y a déjà 64 dispositions nommées : en supprimer une. |
| 2537 | Espaces | Configurations, vue Speakers, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien (à relancer), ou est occupé : rien n’est écrit. |
| 2538 | Espaces | Configurations, vue Speakers, export : le texte est trop long : rien n’est écrit. |
| 2539 | Espaces | Présets des projecteurs (sauver, copier, renuméroter) : un numéro de 0 à 511, un nom de 31 caractères au plus, ou les deux (12 Nappe). |
| 2540 | Espaces | Présets des projecteurs (sauver, copier, psave) : plus de numéro libre, ou plus de mémoire. |
| 2541 | Espaces | Configurations, vue Presets, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien (à relancer), ou est occupé : rien n’est écrit. |
| 2542 | Espaces | Configurations, vue Presets, export : le texte est trop long : rien n’est écrit. |
| 2543 | Espaces | csave, touche # : la matrice d’un projecteur spatial (qui a une source) n’est pas une configuration. |
| 2544 | Espaces | csave, touche # : le projecteur est Off, ou sa matrice est vide : rien n’est sauvé. |
| 2545 | Espaces | csave, touche # : numéro de configuration (1 à 4094), nom, ou les deux, attendus. |
| 2546 | Espaces | csave, touche # : plus de numéro libre pour la configuration, ou plus de mémoire. |
| 2601 | Interstys | Numéro de lecteur (Reader) invalide. |
| 2602 | Interstys | Numéro d'enregistreur (Writer) invalide. |
| 2603 | Interstys | Lecteur non défini, ou pas en mode délai. |
| 2604 | Interstys | Enregistreur non défini, ou sans ligne. |
| 2605 | Interstys | Numéro de lecteur invalide. |
| 2606 | Interstys | Lecteur non défini, ou mode inconnu. |
| 2607 | Interstys | Numéro de ligne invalide. |
| 2608 | Interstys | L'entrée de la ligne n'est pas une ligne valide. |
| 2609 | Interstys | Action inconnue sur une ligne (ou « Create » sur une ligne existante). |
| 2610 | Interstys | Ligne : mémoire insuffisante (affiché « No memory » dans le pad de la ligne). |
| 2701 | Interstys | Effet : nombre de canaux incorrect. |
| 2702 | Interstys | Effet : sortie incorrecte (câble propre, Out ou bus). |
| 2703 | Interstys | Effet : source incorrecte. |
| 2704 | Interstys | Effet : une source recouvre la sortie. |
| 2705 | Interstys | Effet : pas de source (le déclencheur d'un Random, les entrées A et B d'un Math ou d'un Ring sont facultatifs). |
| 2706 | Interstys | Effet : type sans traitement (None, ou inconnu). |
| 2716 | Interstys | Les paramètres d'Interstys dépassent sa plage de numéros. |
| 2717 | Interstys | Les clés des effets dépassent la taille des tableaux d'un bloc (erreur interne). |
| 2718 | Interstys | Table : trop de clés. |
| 2720 | Interstys | Export : texte trop long : rien n'est écrit. |
| 2721 | Interstys | Export : pas de nom. |
| 2722 | Interstys | Export : le script auxiliaire n'est pas lancé (ou il faut le relancer). |
| 2723 | Interstys | Export : cet élément n'existe pas. |
| 2724 | Interstys | Export : le fichier ne peut pas être écrit. |
| 2725 | Interstys | Table : « Control n value v » : la valeur est attendue. |
| 2726 | Interstys | Table : « Export » : « Patch » ou « Session » attendu. |
| 2727 | Interstys | Table : « Tab » : un nom est attendu. |
| 2728 | Interstys | Table : « Dump View » : ce module n'a pas de vue. |
| 2730 | Interstys | Lien MIDI : cible attendue (Ctl, Reader, Writer, Effect ou LEDs). |
| 2731 | Interstys | Lien MIDI : « min » ou « max » avant la cible. |
| 2732 | Interstys | Lien MIDI : « cc m » ou « note m », ou la cible, attendu. |
| 2733 | Interstys | Lien MIDI : « min » et « max » attendus (valeurs de la clé pour 0 et pour 127). |
| 2734 | Interstys | Lien MIDI : cette clé ne peut pas être liée (ce n'est pas un nombre). |
| 2735 | Interstys | Lien MIDI : l'élément visé n'existe pas. |
| 2736 | Interstys | Lien MIDI : cette clé n'a pas de sens pour ce type d'effet. |
| 2737 | Interstys | Lien MIDI : loi « Exp » : « min » et « max » doivent être de même signe et non nuls. |
| 2738 | Interstys | « Dump Link » : pas de lien. |
| 2739 | Interstys | « Inject » : « cc » ou « note » attendu. |
| 2740 | Interstys | Lien MIDI : la cible est une action : pas de « min » ni de « max ». |
| 2741 | Interstys | Lien MIDI : options incompatibles (pickup, pas, courbe, vitesse) pour ce mode. |
| 2742 | Interstys | Lien MIDI : « rate » n'est possible que pour un cc (bouton, fader), pas pour une note. |
| 2743 | Interstys | Lien MIDI : une cible Bank (Prev, Next ou n) est dans toutes les banques : pas de « bank n ». |
| 2744 | Interstys | Table : « mod ... perchannel » : seule l'entrée Desync d'un reader a cette option. |
| 2750 | Interstys | Table : un nom de bloc est attendu (Line, Writer, Reader, Effect, Global, Control, Curve, Algorithm, Instance, Set, Dump, Check, Free, Display, Remove, Clear, Export, Tab…). |
| 2751 | Interstys | Table : « Line », « Writer », « Reader » ou « Effect » attendu. |
| 2752 | Interstys | Table : identificateur incorrect (un numéro ou un nom). |
| 2753 | Interstys | Table : clé inconnue. |
| 2754 | Interstys | Table : « Check Global » : une action ne peut pas être vérifiée. |
| 2755 | Interstys | Table : plus d'élément libre de ce type. |
| 2756 | Interstys | Table : ce nom ne désigne pas un élément de ce type. |
| 2757 | Interstys | Table : nom déjà utilisé par un autre élément. |
| 2758 | Interstys | Table : « Line » : canaux du lecteur incompatibles avec la ligne. |
| 2759 | Interstys | Table : « Check » : la valeur ou l'état vérifié ne correspond pas à l'attente. |
| 2762 | Interstys | Table : trop de noms. |
| 2763 | Interstys | Table : l'enregistreur désigne une ligne non définie. |
| 2764 | Interstys | Table : canaux de l'enregistreur incompatibles avec la ligne. |
| 2765 | Interstys | Table : retard du lecteur plus long que la ligne. |
| 2766 | Interstys | Table : mémoire insuffisante pour cet élément. |
| 2767 | Interstys | Table : cette clé n'a pas de sens pour ce type d'effet. |
| 2768 | Interstys | Table : la sortie de l'effet est aussi sa source. |
| 2769 | Interstys | Table : fichier : le dossier du projet est inconnu (script auxiliaire, ou déposer le .RPP de la session sur l’application). |
| 2770 | Interstys | Table : le fichier ne peut pas être ouvert. |
| 2771 | Interstys | Fichier son : le fichier ne peut pas être ouvert. |
| 2772 | Interstys | Fichier son : nombre de canaux (1 à 128) ou fréquence (2 400 à 384 000 Hz) hors limites. |
| 2773 | Interstys | Fichier son : lecture incomplète. |
| 2774 | Interstys | Table : lecteur en mode « Delay » : il suit un enregistreur (clé « writer »), pas une ligne. |
| 2775 | Interstys | Table : le lecteur suit un enregistreur qui n'écrit pas dans sa ligne. |
| 2776 | Interstys | Table : « Display » : Effect, Reader, Writer, Line, Curve, Instance ou le nom d'un module attendu. |
| 2777 | Interstys | Table : « Display » : aucun module de ce nom. |
| 2781 | Interstys | Table : « Instance » : algorithme inconnu. |
| 2782 | Interstys | Table : « Algorithm » : un nom est attendu. |
| 2783 | Interstys | Table : « Instance » : un nom est attendu. |
| 2784 | Interstys | Table : « Instance » : argument incorrect pour cet algorithme. |
| 2785 | Interstys | Table : « Instance » : valeur d'argument hors des bornes déclarées par l'algorithme. |
| 2786 | Interstys | Table : « Instance » : argument obligatoire manquant. |
| 2787 | Interstys | Table : « Set » : instance inconnue. |
| 2788 | Interstys | Table : trop d'arguments, de « Set » ou de modèles dans cette table. |
| 2790 | Interstys | Table : mémoire insuffisante (arguments, algorithme ou table développée). |
| 2792 | Interstys | Table : « Curve » : ce n'est pas une courbe (un numéro ou un nom). |
| 2793 | Interstys | Table : « Curve » : trop de courbes. |
| 2794 | Interstys | Table : « Curve » : les « x » des points doivent aller de 0 à 1 sans décroître. |
| 2795 | Interstys | Table : « Curve » : un « y » est hors de l'intervalle permis pour ce type de courbe. |
| 2796 | Interstys | Table : « Curve » : nom incorrect ou trop long. |
| 2799 | Interstys | Table : « Curve » : seule une enveloppe (Env) a un point de maintien (sustain). |
| 2801 | Interstys | Lecteur : changement d'état impossible (lecteur invalide). |
| 2802 | Interstys | Lecteur : changement de ligne impossible (lecteur invalide). |
| 2803 | Interstys | Lecteur : changement de ligne impossible (ligne invalide). |
| 2804 | Interstys | Lecteur : changement de ligne : lecteur non défini (ne devrait pas arriver). |
| 2805 | Interstys | Lecteur : changement de ligne impossible. |
| 2807 | Interstys | Lecteur : changement de ligne : ligne non définie (ne devrait pas arriver). |
| 2808 | Interstys | Lecteur : changement d'état impossible. |
| 2809 | Interstys | Lecteur : changement d'état : lecteur non défini (ne devrait pas arriver). |
| 2810 | Interstys | Lecteur : changement d'état impossible. |
| 2812 | Interstys | Lecteur : changement de vitesse impossible (lecteur invalide). |
| 2813 | Interstys | Lecteur : changement de vitesse : ce n'est pas un lecteur. |
| 2822 | Interstys | Lecteur : action impossible (lecteur invalide). |
| 2823 | Interstys | Lecteur : action impossible. |
| 2827 | Interstys | Lecteur : action impossible. |
| 2832 | Interstys | Lecteur : mise à jour impossible (lecteur invalide). |
| 2833 | Interstys | Lecteur : mise à jour impossible. |
| 2840 | Interstys | Chargement de l'état sauvegardé : bloc de disposition (studio) trop grand. |
| 2850 | Interstys | Chargement de l'état sauvegardé : données incorrectes. |
| 2856 | Interstys | Chargement de l'état sauvegardé : bloc endommagé. |
| 2860 | Interstys | Chargement de l'état sauvegardé : lecture d'un bloc incomplète. |
| 2870 | Interstys | Chargement de l'état sauvegardé : mémoire insuffisante pour un bloc. |
| 2871 | Interstys | Chargement de l'état sauvegardé : pas de place ou de mémoire pour un modèle d'algorithme. |
| 2872 | Interstys | Chargement de l'état sauvegardé : mémoire insuffisante pour une instance. |
| 2873 | Interstys | Chargement de l'état sauvegardé : numéro d'instance incorrect. |
| 2874 | Interstys | Chargement de l'état sauvegardé : numéro de courbe ou nombre de points incorrect. |
| 2875 | Interstys | Chargement de l'état sauvegardé : mémoire insuffisante pour une courbe. |
| 2880 | Interstys | Chargement de l'état sauvegardé : numéro de bloc hors limites. |
| 2910 | Interstys | Enregistreur : bloc invalide (erreur interne). |
| 2912 | Interstys | Enregistreur : référence de ligne invalide (erreur interne). |
| 2917 | Interstys | Enregistreur : bloc endommagé (erreur interne). |
| 2918 | Interstys | Enregistreur : informations de ligne incohérentes (erreur interne). |
| 2930 | Interstys | Mode d'exécution inconnu (erreur interne). |
| 2950 | Interstys | L'enregistreur référencé n'est pas un bloc (erreur interne). |
| 2954 | Interstys | La ligne n'est pas un bloc (erreur interne). |
| 2960 | Interstys | Le lecteur n'est pas un bloc (erreur interne). |
| 2964 | Interstys | La ligne n'est pas un bloc (erreur interne). |
| 2965 | Interstys | Bloc de lecteur endommagé (erreur interne). |
| 2966 | Interstys | Ligne incohérente avec le lecteur (erreur interne). |

## Codes 3000 à 4999

| Code | Application | Signification |
|--------|----------------------|----------------------------------------------------------------------|
| 3001 | tous | Compilateur : marqueur perdu (erreur système possible). |
| 3301 | tous | Erreur dans une instruction `import`. |
| 3303 | tous | Compilateur : code manquant. |
| 3333 | tous | Ramasse-miettes : bloc endommagé. |
| 3334 | tous | Opération non définie. |
| 3335 | tous | Opération non définie. |
| 3336 | tous | Ramasse-miettes : erreur en reconstruisant la mémoire libre. |
| 3337 | tous | Ramasse-miettes : tables pleines, certains objets n'ont pas pu être marqués : rien n'est libéré. |
| 3338 | tous | Ramasse-miettes : taille de bloc incorrecte (rien de plus n'est libéré). |
| 3381 | tous | Processus non noté actif (erreur interne de l'ordonnanceur). |
| 3401 | tous | Expression invalide. |
| 3402 | tous | Expression invalide. |
| 3403 | tous | Expression invalide. |
| 3404 | tous | Indexation invalide. |
| 3411 | tous | Instruction `loop` invalide. |
| 3412 | tous | Expression invalide dans un `data`. |
| 3413 | tous | Expression invalide dans un `data`. |
| 3414 | tous | Expression invalide dans un `data`. |
| 3415 | tous | Compilateur : type inconnu. |
| 3416 | tous | Identificateur non déclaré. |
| 3417 | tous | Identificateur non déclaré. |
| 3418 | tous | Identificateur non déclaré (lu comme valeur) ; « ? 3418 » dans la console mSL donne son nom et sa position. |
| 3419 | tous | Identificateur non déclaré (affecté : il manque var, loc ou ext) ; « ? 3419 » dans la console mSL donne son nom et sa position. |
| 3420 | tous | Identificateur non déclaré. |
| 3422 | tous | Compilateur : structure interne incorrecte. |
| 3555 | tous | Appel de fonction invalide. |
| 3556 | tous | Appel de fonction invalide. |
| 4001 | tous | Compilateur : zone de travail trop petite. |
| 4002 | tous | Compilateur : débordement d'une table interne. |
| 4003 | tous | Compilateur : pas de mémoire virtuelle fournie. |
| 4090 | Espaces | Écriture en mémoire refusée (adresse trop basse) : erreur interne. |
| 4092 | Espaces | Écriture en mémoire refusée (adresse hors de la zone de travail) : erreur interne. |
| 4093 | Espaces | Matrices : plus de matrice libre (mémoire saturée) : erreur interne. |
| 4094 | Espaces | Projecteur compromis : erreur interne. |
| 4097 | Espaces | Actions : erreur dans l'exécution d'une liste d'actions. |
| 4401 | tous | Erreur dans la définition d'une fonction. |
| 4402 | tous | Erreur dans la définition d'une fonction. |
| 4403 | tous | Erreur dans la définition d'une fonction. |
| 4404 | tous | Erreur dans la définition d'une fonction. |
| 4410 | Espaces | Erreur interne d'Espaces. |
| 4444 | tous | Compilateur : erreur en lisant une chaîne de caractères. |
| 4621 | tous | Ordonnanceur : entrée de tâche invalide (erreur interne). |
| 4622 | tous | Ordonnanceur : entrée de tâche invalide (erreur interne). |
| 4623 | tous | Ordonnanceur : liste de tâches incohérente (erreur interne). |
| 4626 | tous | Ordonnanceur : entrée de tâche invalide (erreur interne). |

## Codes 6000 à 9999

| Code | Application | Signification |
|--------|----------------------|----------------------------------------------------------------------|
| 6001 | Game Master | Le script auxiliaire n'est pas lancé. |
| 6002 | Game Master | Numéro de tâche de journal non défini. |
| 7123 | FilePlayer | Table des actions différées pleine. |
| 7273 | Game Master | Playlog saturé : impossible d'enregistrer un nouveau son. |
| 7276 | Game Master | Rejouage du playlog : aucun lecteur disponible. |
| 9124 | tous | Compilateur : erreur interne. |
| 9602 | tous | Erreur en restaurant un processus (`mSL_load_thread`). |
| 9603 | tous | Erreur en sauvegardant un processus (`mSL_save_thread`). |
| 9606 | tous | Aucun processus disponible. |
| 9905 | Game Master | Initialisation : débordement des paramètres des lecteurs (erreur interne). |
| 9906 | Game Master | Initialisation : débordement de la zone des lecteurs (erreur interne). |
| 9922 | Game Master | Initialisation : trop de couleurs (erreur interne). |
| 9923 | Game Master | Initialisation : trop d'onglets (erreur interne). |
| 9924 | Game Master | Initialisation : erreur dans le bloc de sauvegarde (erreur interne). |
| 9925 | Game Master | Initialisation : débordement du bloc de sauvegarde (erreur interne). |
| 9926 | Game Master | Initialisation : erreur dans le bloc de sauvegarde (erreur interne). |
| 9927 | Game Master, Interstys | Initialisation : débordement du tableau des chaînes de préréglage (erreur interne). |
| 9936 | Game Master, Interstys | Initialisation : taille des entrées de paramètres incorrecte (erreur interne). |
| 9937 | Game Master | Initialisation : nombre de paramètres incorrect (erreur interne). |
| 9988 | tous | Mémoire statique saturée (erreur interne). |
| 9991 | Game Master | Initialisation : bloc de contrôle des lecteurs trop grand (erreur interne). |
| 9992 | Game Master | Initialisation : bloc de contrôle des lecteurs incohérent (erreur interne). |
