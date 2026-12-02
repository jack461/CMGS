---
title: "CMGS — fragment du patch au méta"
lang: fr-FR
---

# Du patch au méta : Interstys (projet)

*Conception du 2 décembre 2026, à la demande de l'auteur : « réfléchir à la manière de créer un nouveau patch à partir de
ce qui est affiché dans le module Patch ». On modifie des réglages et des connexions, on active ou désactive des modules,
on met des liens en solo ou en mute ; que faire ensuite de ce résultat ? Puis : « conserver la chose sous la forme d'un
méta, comme cela a été fait dans Espaces ». Ce chapitre prolonge le chapitre « Modulations, méta-algorithmes et
réverbération », dont l'étape 9 prévoyait les méta-algorithmes dans Interstys. Rien n'est encore réalisé.*

## Principe

Le module Patch d'Interstys est devenu un lieu d'exploration : on y voit tout le patch, on coupe ou isole un lien d'un
clic, on met un module en Off, en Bypass ou en mute, on coupe In, Out ou un bus. Ces manipulations n'ont aujourd'hui
qu'une issue : l'état courant, sauvé avec le projet. Le projet propose une chaîne en quatre temps :

1. **les instantanés** : mémoriser l'état complet à plusieurs moments de l'exploration (A … H), y revenir, comparer ;
2. **la consolidation** : transformer « ce qui est branché » en « ce qu'on entend » (les liens coupés retirés, les
   modules sans influence supprimés…) ;
3. **le méta** : à partir de plusieurs instantanés d'un même patch, fixer la structure, déduire les réglages ajustables
   (ceux qui varient d'un instantané à l'autre) et les presets (les valeurs de chaque instantané) ;
4. **la commande du méta**, comme dans Espaces : un module utilisateur (Meta-Set : un pad d'une ligne et N curseurs),
   ou une MetaSurface dont les points sont les presets.

L'idée centrale : **l'exploration produit elle-même le méta**. L'utilisateur n'a pas à déclarer ses paramètres à la
main : ce sont les réglages qu'il a fait varier entre ses instantanés.

## Ce qui existe, ce qui manque

Existe déjà :

- *Export the patch* (menu Action du module Patch, des modules Reader, Writer, Effect, Line) : le graphe d'un module
  (ce qu'il alimente, et ce qui alimente ces modules) écrit en recette mSL, `Algorithm` puis `Instance`, dans `Data/` ;
- *Export Session* : tout l'état d'Interstys (Global, Controls, Curves, modèles, lignes, instances, modules, onglets et
  vues), rechargeable ;
- les `Algorithm` / `Instance` / `Set` : des modèles à paramètres, substitués mot à mot ; `Set` ne réapplique que les
  clés dont la valeur dépend d'un paramètre changé ;
- dans Espaces : les métas (`Meta "nom" block … link … param … output … preset … input … End`), les modules Meta-Block,
  Meta-Edit et Meta-Set, la MetaSurface de presets (le pinceau donne les parts des presets voisins, chaque paramètre est
  la moyenne pondérée de leurs valeurs).

Manque :

- **les états des liens** (solo, mute, posés au clic dans le Patch) n'ont pas de clé de table : ils sont sauvés avec le
  projet (enregistrement `pls1`) mais aucun export ne les transporte ;
- **rien ne distingue ce qu'on entend de ce qui est présent** : un export recopie aussi les modules Off, muets, sans
  influence, et les liens coupés ;
- **les réglages modifiés ne sont pas repérés** : ce sont pourtant les bons candidats pour des paramètres.

## Les états des liens dans les settings

Une clé de table pour les états des liens, écrite par les exports et la session, relue par les settings :

```
settings(data(
    Wire Effect 3 > Out solo
    Wire Reader 2 > Effect 5 mute
    Wire Effect 7 > Writer 1 mute     // (la source d'un writer)
    Wire Clear                         // tous les liens : ni solo, ni mute
));
```

Le mot `Link` est déjà pris (les liens MIDI) ; `Cable` désigne, dans Interstys, la sortie propre d'un module : d'où
`Wire` (à confirmer). Le mot devient réservé (il ne peut plus nommer un paramètre ou un module : vérifier les scripts de
`CMGS-scripts`). Dans un `Algorithm`, les modules sont désignés par leurs noms locaux, comme ailleurs. `Dump Wire` écrit
les états dans le journal. Les liens qui ne se coupent pas (une ligne vers ses readers, un writer vers sa ligne, les
boucles et les retards) donnent une erreur, comme au clic.

## Les instantanés

### Ce qu'ils contiennent

Un instantané (A … H) mémorise l'état d'Interstys **sans le son** : pour chaque module défini (reader, writer, effet,
ligne), son type, ses réglages, ses sources et sorties, son état (Ready, Paused, Reading ; On, Off, Bypass ; mute, solo) ;
les réglages globaux (In, Out et bus Off compris), les Controls, les états des liens. Pas le contenu des lignes (les
échantillons enregistrés), ni les états internes des effets (les tampons, les phases).

### La forme

Deux formes possibles :

- **le texte d'une session** gardé en mémoire : robuste aux changements de version, déjà écrit (export Session) ; mais
  le rappeler par `Clear All` recréerait tout (les lignes vidées, les tampons des effets réalloués : coupures) ;
- **les images des réglages** de chaque module (les mots de réglages de ses blocs, pas ceux d'état) : rappel rapide et
  exact.

Proposé : les images, avec un **rappel différentiel** : seuls les réglages qui diffèrent sont réécrits, puis les modules
concernés sont vérifiés à nouveau (`its_Run_Check`) ; un module absent est créé, un module en trop est mis en Off (pas
supprimé : sa ligne et ses tampons restent) ; un effet dont le type change est recréé. Les lignes gardent leur contenu.
Le texte de session reste la forme d'**export** d'un instantané (`Data/<nom>-its-snapshot-<date>.mSL`). Les instantanés
sont sauvés avec le projet (un enregistrement `snp1`, à la fin de @serialize) ; huit suffisent pour commencer.

### Le rappel avec un glissé

Rappeler un instantané change d'un coup des dizaines de réglages : craquements possibles. Un temps de transition
(0 à 10 s) fait glisser les réglages continus de leur valeur courante vers celle de l'instantané ; les réglages discrets
(modes, formes, sources) changent au début (ou à la fin, au choix). C'est déjà une MetaSurface à deux points : le même
moteur d'interpolation que les presets d'un méta.

### L'interface

Dans le module Patch, menu Action : *Snapshot ▷ Take A … H*, *Recall A … H*, *Compare with A … H* (les différences
dans le journal : module, réglage, valeur courante, valeur de l'instantané), *Glide time*. Une ligne du pad du Patch
(ou une cellule) montre les instantanés pris et le dernier rappelé. Settings : `Snapshot A take`, `Snapshot A recall
[glide 2]`, `Dump Snapshot A`.

## La consolidation

### Ce qu'elle fait

Une action du module Patch (*Consolidate…*) transforme le patch pour qu'il ne contienne que ce qu'on entend. Elle prend
d'abord un instantané automatique (le dernier libre, ou un instantané « Z » réservé) : c'est son annulation.

- un **lien en mute** : la source est retirée (l'entrée d'un effet, la source d'un writer, l'entrée de modulation d'un
  reader : vides ; la sortie d'un reader ou d'un effet vers Out ou un bus : `out none`) ;
- un **lien en solo** : les autres sources du même genre de la même entrée sont retirées ;
- un **module sans influence** (dessiné en rouge sombre, `its_PgSil` : Off, muet, en erreur, générateur en Bypass, un
  reader qui ne lit pas, et tout ce qui n'alimente que des modules sans influence) : **supprimé**, ou laissé en Off
  (option) ;
- un **effet en Bypass** (qui passe une source) : remplacé par un fil, ses lecteurs lisant directement la source qu'il
  passe (option ; sinon il reste en Bypass) ;
- un **bus Off** : les modules qui y écrivent et n'écrivent nulle part ailleurs deviennent sans influence ; le bus est
  retiré des sources de ses lecteurs ;
- **In ou Out Off** : restent des états globaux (la consolidation ne réécrit pas l'entrée et la sortie de la piste).

À la fin, les états des liens sont effacés (ils sont devenus la structure). Le journal résume : liens retirés, modules
supprimés, effets remplacés par un fil.

### Les options

Une boîte de dialogue courte, ou un sous-menu : *Delete the silent modules* / *Keep them Off* ; *Bypass → wire* oui ou
non ; *Only the patch shown* (« Its patch ») ou *All modules*. Les choix sont retenus.

## Le méta d'Interstys

### Ce qu'il est

Comme dans Espaces, un méta est : des modules (ici des effets, readers, writers et lignes d'Interstys, au lieu de blocs
LFO, Random, Math), leurs connexions, des valeurs fixes, N paramètres ajustables (1 à 16), des entrées et sorties
nommées, des presets. Il prolonge l'`Algorithm` d'Interstys, qui a déjà les modules à noms locaux, les ports `input` /
`output` et des paramètres substitués :

```
settings(data(
Meta "Brume"  input src  output dst
    Effect pre  type Mixer  chan 2  src1 src  src2 Bus 64
    Effect rev  type Reverb  chan 2  source Effect pre  mix 100  decay 4.5  size 80  damp 6000
    Effect sat  type Saturation  chan 2  source Effect rev  drive 6
    Effect post  type Mixer  chan 2  src1 Effect pre  src2 Effect sat  out dst
    Wire Effect pre > Effect post mute     // (si l'auteur l'a laissé ainsi)
    param "Taille" 20 100 lin 80  > rev size  > rev decay 2 9
    param "Chaleur" 0 1 lin 0.4  > rev damp 12000 2000  > sat drive 0 12
    param "Traine" Normal Gate Swell list Normal  > rev tailmode
    preset 1 "Salle" 60 0.3 Normal
    preset 2 "Nuage" 100 0.1 Swell
    preset 3 "Mur" 30 0.9 Gate
End
Instance br1 Brume  src In:0  dst Out:0  preset 2
));
```

- `param "nom" min max échelle défaut > cible réglage [min max] …` : le nom (8 caractères au plus, comme les noms mSL),
  la plage, l'échelle (`lin`, `log`, ou une liste de mots `list`), le défaut, puis une ou plusieurs cibles ; une cible
  est un module local et l'une de ses clés de table (`size`, `decay`, `drive`…), avec une plage propre (la plage du
  paramètre est projetée sur celle de la cible, éventuellement inversée : « Chaleur » baisse la fréquence de `damp`) ;
  la syntaxe exacte (l'ordre des mots, l'échelle) reprendra celle d'Espaces, à aligner ;
- `preset n "nom" v1 v2 …` : les N valeurs, dans l'ordre des `param` ;
- l'`Instance` choisit ses ports, et un preset ou des valeurs (`Taille 0.5`).

Différence avec les paramètres actuels des `Algorithm` : ceux-ci sont **substitués** dans le texte (n'importe où, même
un nombre de canaux), et `Set` réexécute les clés concernées ; les paramètres d'un méta ont des **cibles explicites** et
s'appliquent directement, en continu (curseur, MetaSurface, MIDI), sans réexécuter de texte. Les deux formes coexistent :
un paramètre substitué est structurel (le nombre de lignes d'une Matrix), un paramètre à cibles est un réglage de jeu.

### Plusieurs instances

Dans Espaces, un méta est unique. Dans Interstys, un `Algorithm` a déjà plusieurs instances (le même traitement sur deux
bus) : un méta aussi. Chaque instance a ses propres valeurs, son preset courant, sa MetaSurface éventuelle. Les presets
appartiennent au méta (partagés par ses instances) ; « sauver comme preset » depuis une instance l'ajoute au méta.

### Faire un méta depuis le Patch

L'action *Make a meta…* du module Patch :

1. **la structure** : le patch montré (« Its patch » ou « All modules »), consolidé ou non (proposé : consolidé) ; les
   ports : In, Out et les bus par lesquels le patch communique avec le reste deviennent ses `input` / `output` ; les
   Controls et les courbes utilisés sont recopiés, comme dans *Export the patch* ;
2. **les instantanés retenus** : ceux qui ont **la même structure** que le patch (mêmes modules, mêmes types, mêmes
   connexions). Un instantané de structure différente est signalé et écarté (un autre méta, ou un paramètre structurel) ;
3. **les paramètres proposés** : chaque réglage qui diffère entre les instantanés retenus (ou, s'il n'y en a qu'un,
   entre l'instantané et l'état courant). Pour chacun, une ligne : la cible (module, réglage), un nom proposé (« revsize »,
   à renommer), une plage (de la plus petite à la plus grande valeur rencontrée, élargie d'un quart, bornée par celle du
   réglage), l'échelle (log pour les fréquences et les durées), le défaut (la valeur courante). L'utilisateur coche,
   renomme, réunit plusieurs lignes sous un même nom (un paramètre, plusieurs cibles), en ajoute (n'importe quel réglage
   des modules du patch) ;
4. **les presets** : un par instantané retenu, nommé d'après lui (« A », renommable), plus l'état courant ;
5. **l'enregistrement** : le méta est créé (une `Instance` qui remplace les modules du patch, ou un modèle seul, au
   choix), et peut être exporté (`Data/<nom>-its-meta-<date>.mSL`, ou dans `CMGS-scripts/Algorithms/` pour la
   bibliothèque de recettes).

Les étapes 3 et 4 se font dans un module **Meta-Edit** (comme dans Espaces) : une ligne d'en-tête (le méta, ses actions),
une ligne par paramètre, une ligne pour les entrées, une pour les sorties, une pour les presets ; le graphe du méta est
celui du module Patch (le méta désigné comme module).

### La commande

Les deux modes d'Espaces :

- **Meta-Set** : un pad d'une ligne (l'instance, le preset courant ; charger, suivant, précédent, sauver, renommer,
  supprimer, exporter ; le mode de commande) et N curseurs, un par paramètre ;
- **la MetaSurface de presets** : les points sont les presets du méta ; le pinceau, à la main ou sur une trajectoire,
  donne les parts des presets voisins ; chaque paramètre est la moyenne pondérée de leurs valeurs (dans son échelle ;
  pour une liste de mots, celui de la plus grande part). Les curseurs du Meta-Set montrent ce que la MetaSurface envoie.

En plus, propres à Interstys : un paramètre de méta est une **cible des liens MIDI** (un bouton d'un contrôleur pilote
« Taille » de l'instance br1) et, plus tard, une **entrée de modulation** (un LFO ou un Random d'Interstys le fait
varier).

### L'application des valeurs

Interstys exécute ses modules dans @sample et règle tout dans @gfx. Une valeur de paramètre est projetée sur chacune de
ses cibles et écrite dans le mot de réglage du module, comme le ferait son curseur (la même fonction, pour garder les
mêmes vérifications et les mêmes recalculs : coefficients d'un filtre, longueurs d'une Matrix). Les réglages déjà lissés
par leur module le restent ; pour les autres, la couche méta lisse elle-même (une rampe courte), à vérifier réglage par
réglage. Les réglages qui réallouent (le nombre de lignes, la taille d'un tampon) ne sont pas des cibles : ce sont des
paramètres substitués.

## Le code partagé

Dans Espaces, les métas vivent dans `Espaces-Algo` (`ma_` : la réserve, les presets, l'application, l'export,
`ma_MsDrive`), `Espaces-Set-Table` (`mta_Tb` : la lecture du format) et `Espaces-MetaSurface` (`ms_` : le moteur, avec
la cible `MS_PMETA`). Le chapitre précédent prévoyait une couche commune `mSL_Meta` (`mta_`). Proposé :

- **`mSL_Meta`** : la description d'un méta (paramètres, échelles, cibles, presets, entrées, sorties), l'interpolation
  des presets, l'export, le pad Meta-Set ; ce qui dépend de l'application passe par des fonctions que chaque plug-in
  définit avant l'inclusion (nommer une cible, lire et écrire sa valeur, sa plage, la liste des réglages d'un module),
  comme `mSL_event_ops` pour les messages ;
- **le moteur de la MetaSurface** (zones, pinceau, parts, trajectoires, enregistrement) séparé de ce qui est propre à
  Espaces (les configurations de haut-parleurs, la loi du Hyper Slider, les projecteurs) ; c'est l'extraction la plus
  lourde : les tests d'Espaces (Ex-3001 … 3015) et un essai à la main la valident, comme pour `mSL_Modulators` et
  `mSL_FDN`.

Variante plus légère, écartée : la MetaSurface d'Espaces piloterait Interstys par `gmem` (les plages de paramètres de
`mSL_gmem_map`). Moins de code, mais il faut Espaces ouvert, et le méta n'est plus autonome.

## Les étapes proposées

1. **La clé `Wire`** : les états des liens dans les settings, les exports Patch et Session, `Dump Wire` ; un test
   Ex-10xx.
2. **Les instantanés A … H** : prendre, rappeler (différentiel, avec glissé), comparer ; l'enregistrement `snp1` ; les
   clés `Snapshot` ; le menu Action du Patch.
3. **La consolidation**, avec son instantané d'annulation et ses options.
4. **`mSL_Meta`** extrait d'Espaces ; Espaces identique (tests Ex-30xx, essai des Meta-Edit / Meta-Set).
5. **Les métas d'Interstys** : le format (`Meta … End`, les `param` à cibles, les `preset`), les instances, Meta-Edit et
   Meta-Set, l'export ; *Make a meta…* depuis le Patch (les instantanés deviennent paramètres et presets) ; les
   paramètres comme cibles des liens MIDI.
6. **La MetaSurface de presets dans Interstys** : l'extraction du moteur, puis la cible « meta » comme dans Espaces.
7. Le manuel d'Interstys, les tests, quelques recettes de la bibliothèque refaites en métas (avec leurs presets).

Plus tard : les paramètres de méta comme entrées de modulation ; le Game Master (les paramètres des lecteurs).

## Questions ouvertes

- **Un mot ou deux** : garder `Algorithm` (paramètres substitués) et `Meta` (paramètres à cibles et presets) comme deux
  formes, ou faire de `Meta` la seule forme, `Algorithm` restant lu pour les anciennes recettes ? **Décidé (2 décembre 2026) : les
  algorithmes deviennent des Meta.**
- **Le mot `Wire`** pour les connexions entre modules : **retenu (2 décembre 2026).**
- **La consolidation** : par défaut, supprimer les modules sans influence, ou les laisser en Off ?
- **Les instantanés** : huit suffisent-ils ? Faut-il pouvoir en nommer ?
- **Plusieurs instances d'un méta** dans une même session d'Interstys : **décidé (2 décembre 2026)** ; et dans Espaces,
  à terme ?
- **Les paramètres proposés** : seulement ceux qui varient entre instantanés, ou toujours la liste complète des réglages
  du patch, ceux qui varient en tête et cochés ?
