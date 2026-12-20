# Les banques d'Espaces et les redéfinitions (15 décembre 2026)

*Jusqu'au 20 décembre 2026, les banques s'appelaient des « scènes », et le module `Scenes`. L'auteur a réservé ce mot au module de mise
en scène des sons (chapitre « La Scène »). Le mot-clé `scene` reste un synonyme de `bank` ; dans le code, le préfixe `scn_` et des
noms comme `prx_svscene` sont inchangés.*

## Le besoin

Les banques d'Espaces (16 banques de 16 groupes de 16 items, chaque item un numéro de configuration) ne s'écrivaient que
dans un fichier de configuration (`bank n`, `group n …`). Le module **Banks** les montre et les édite comme le module
Configurations montre les configurations, et les exporte, avec les configurations qu'elles utilisent, pour les
recharger dans un autre projet. Recharger dans un projet des définitions qui y existent déjà demandait une règle : c'est
le mot-clé **redefine** des settings, préalable au module (étape 0).

## redefine : une règle par genre

`redefine [genre] Cancel|Warn|Keep|Replace`. Les genres : `conf` (ou `diff`), `prop`, `source`, `trajectory`, `hppos`
(une disposition nommée), `group`, `actions`, `Curve`, `Meta`, `UserModule` ; sans genre, la règle vaut pour tous.

| Règle | Une définition différente d'une définition présente |
|---|---|
| Cancel | erreur (0202 conf, 0223 prop, 0265 les autres) ; le chargement est annulé, l'état d'avant est rétabli |
| Warn | l'erreur est écrite au journal, `lErr` est posé ; l'ancienne définition est gardée, le chargement continue |
| Keep | l'ancienne définition est gardée, sans message |
| Replace | la nouvelle remplace l'ancienne ; une ligne du journal quand la règle a été écrite dans le fichier |

- Chaque chargement repart des règles par défaut : Cancel pour `conf` et `prop` (le comportement d'origine : un numéro
  déjà utilisé était une erreur), Replace pour les autres genres (ils remplaçaient déjà).
- Une définition identique n'est jamais un conflit : un fichier rechargé deux fois ne change rien. La comparaison se
  fait mot à mot (`d3_SameW`) ; pour une configuration, sur le bloc stocké (`d3_ConfPut`, qui vérifie `b[-1] >= len` :
  un bloc alloué peut être plus grand que la configuration).
- 0264 : la règle manque ou est inconnue.
- `group n` vide d'abord ses 16 items, puis prend les numéros donnés ; 0 est accepté comme un item vide. Un groupe
  écrit remplace donc entièrement l'ancien, et le module Banks peut écrire des groupes vides.

L'annulation s'appuie sur l'instantané de la configuration (`cg_Rec`, `cg_WriteAll`, `cg_Restore`, déplacés dans
Espaces-Set-Table) : pris au début de `d3_Settings` quand les settings contiennent des définitions (`d3_HasDefs`), rétabli à la fin
si `d3_rdErr` est posé. Les genres que l'analyseur ne voit qu'à la fin (courbes, métas, modules utilisateurs) sont
comparés par `d3_EndChecks` : les métas sur leur source gardée (`ma_src`), les modules utilisateurs sur leurs mots.
Les règles sont `d3_rdf[genre]`, avec `d3_rdx[genre]` pour savoir si elles ont été écrites. Test : Ex-3025 (32 lignes
attendues, 10 erreurs attendues, aucune autre).

## Le module Banks

Fichier `Espaces-Banks.jsfx-inc` (préfixe `scn_`), inclus après Espaces-ConfEditor ; module `blockBanks`, dans la
liste générale du menu des modules. Les données sont celles de la configuration : `groupdefs[(s−1)·256 + (g−1)·16 +
(i−1)]` ; le dernier item (banque 16, groupe 16, item 16) porte la configuration par défaut et n'est pas modifiable ici.
Tout se fait dans `@gfx` ; `@block` lit `groupdefs` un mot à la fois, et un projecteur prend un item changé à son
prochain changement de configuration.

- Le pad du haut (8 cellules) : la banque, les groupes montrés, leur nombre (1, 2 ou 4 : 2, 4 ou 8 lignes de 8
  cellules), le compte des items, Export (.mSL), Load a file, « Pn here », Action (vider, copier vers une autre banque, Undo).
- La grille : une cellule par item ; « - » vide ; « n ? » une configuration non définie (gardée, en alerte) ;
  « n~ r-s » une configuration virtuelle (n non définie, n+1 … n+p définies : `getconfux` en prend une au hasard ;
  `scn_Real` rend la première et pose `scn_vp` = p), en bleu ; les projecteurs à cette place, éclairés.
- Les gestes : gauche / Shift, la configuration définie suivante / précédente ; Cmd + clic, le projecteur courant à
  cette place ; Backspace, vider ; droit, un menu (les configurations, Type a number..., Empty, Load into the current
  projector / the projector, puis le menu d'une configuration du module Configurations, `cg_ConfOp`).
- Undo : `scn_Keep` copie `groupdefs` avant chaque changement ; `scn_Undo` échange les deux copies (un second Undo
  refait).

### Charger une place dans un projecteur

Régler la banque, le groupe et l'item d'un projecteur par trois requêtes successives ne marchait pas : chacune
recharge, et la dernière seule compte. Une requête de plus, `prv_rPlace` (comme `prv_rConf`) : `prv_Request(prv_rPlace,
p, k)`, appliquée par `prv_Apply` dans `@block`, pose les trois valeurs ensemble et demande le chargement.

### Glisser-déposer

- Dans la grille : appuyé sur un item, la souris sur une autre cellule, le bouton tenu : l'item est emporté (hachuré,
  une bulle `uix_jtip` dit ce qui va se faire) ; lâché, il est déplacé, échangé si la cellule est occupée, copié avec
  Alt (`scn_Drop`). Le clic de lâcher n'est pas pris comme un clic.
- Depuis le module Configurations : `control_jpad` ne voit pas un relâchement dont l'appui s'est fait dans un autre
  module. La configuration emportée est une globale partagée, `cg_carry`, effacée deux images après le relâchement :
  le module Banks la voit quel que soit l'ordre de dessin des panneaux ; `scn_tipSet` arbitre la bulle.

### Export

`scn_Export(s0, s1)` écrit `Data/esp-banks-date.mSL` (ou `esp-bankN-date.mSL`) : les configurations utilisées
(`cg_XpOne`, une configuration virtuelle avec toute sa suite n+1 … n+p), puis les banques non vides avec leurs 16
groupes, vides compris (`cg_XpGroups(s0, s1, 1)`) : à la relecture, chaque banque écrite remplace tous ses groupes. Une
configuration non définie est écrite 0, avec un commentaire. L'en-tête rappelle `redefine conf Keep / Replace / Warn`
pour un projet où les mêmes numéros existent déjà.

## Les étapes

| Étape | Contenu | État |
|---|---|---|
| 0 | redefine, `group` vidé d'abord | Ex-3025 OK |
| 1 | le module : pad, grille, menus, Type a number (2516), virtuelles en couleur, Load into | essayé OK |
| 2 | glisser dans la grille, `prv_rPlace` | essayé OK |
| 3 | glisser depuis Configurations (`cg_carry`) | essayé OK |
| 4 | documentation : manuel d'Espaces (chapitre « Le module Banks », § 20.2, 20.4, codes), ce chapitre | fait |

Reste possible : une partie « Banks » dans le module Settings (export / import par `part`), si le besoin s'en fait
sentir.
