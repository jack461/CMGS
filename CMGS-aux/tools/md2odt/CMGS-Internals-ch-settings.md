---
title: "CMGS — fragment module Settings"
lang: fr-FR
---

# Le module Settings : exporter l'état par parties (projet)

*Conception du 5 décembre 2026, à la demande de l'auteur : un module « Settings », dans chaque application de CMGS, qui
réalise à la demande les différents exports de l'état sous forme de scripts mSL. Une case ouvre un menu à cocher pour
choisir ce qui est exporté ; on exporte soit les parties cochées, soit la session entière. Toutes les parties de la
session figurent parmi les options, y compris les réglages du GUI. Choix de l'auteur (5 décembre 2026) : Settings
remplace le module Scripts du 25 novembre (le Profile est gardé, « Scripts » reste accepté comme ancien nom) ; chaque
partie d'un fichier est gardée par `part("Nom")`, pour l'import sélectif ; Espaces vient juste après la bibliothèque ;
l'anneau des looks du GUI n'est pas exporté (il ne dure que la session). Les étapes 1 et 2 sont écrites.*

## Ce qui existait

Le module **Scripts** (bibliothèque commune `mSL_Scripts`, 25 novembre 2026), installé dans ScriptMaster et FilePlayer :
le **Profile** (un fichier mSL qui donne à l'application son environnement stable, exécuté par une instance vierge),
l'export de la **session** et celui du **profil**, la rubrique **Layout** (onglets, panneaux, modules, hauteurs) et la
rubrique **GUI**. Chaque application y ajoutait ses propres réglages par une seule fonction.

Espaces, Interstys et le Game Master exportent chacun leurs morceaux depuis leurs modules, chaque fois dans un fichier
à part : rien ne rassemble l'ensemble, et une partie de l'état n'est sauvée qu'avec le projet.

## Le principe : un catalogue de parties

Chaque application déclare la liste des **parties** de son état. Pour chacune :

- une **étiquette** interne (pour l'application qui l'écrit) ;
- un **nom** : celui du menu, et celui de `part("Nom")` dans le fichier ;
- un **groupe** : les sous-menus de la case Contenu ;
- des **drapeaux** : dans la session, dans le profil, cochée par défaut.

La bibliothèque ajoute les parties communes à toutes les applications : **Layout** et **GUI** (le look, les rôles, les
palettes, les assignations des cases ; sans l'anneau des looks). L'ordre des parties est celui du fichier : une partie
qui en suppose une autre vient après elle (les haut-parleurs avant les configurations, les courbes avant les
MetaSurfaces).

Chaque partie doit pouvoir être **relue** par un mot-clé de settings : c'est la condition de l'aller-retour exact
(exporter, déposer sur une instance vierge, exporter de nouveau : deux fichiers identiques, sauf la date).

## Le format des fichiers

```
print("Concert. Session Espaces, exportee le 05/12/2026 20h10m00.");

/*
  ... les parties : Layout, GUI, Haut-parleurs, ...
*/

part("Layout") ? (
settings(data( Layout  Clear  Tabs 4 ...
    Current 1 ));
);

part("GUI") ? (
settings(data( GUI ... ));
);
```

La fonction mSL **`part("Nom")`** (opération 143, dans le compilateur : toutes les applications la connaissent) vaut 1,
sauf pendant un import sélectif, où elle ne vaut 1 que pour les parties choisies. Le fichier reste donc un script
ordinaire : déposé n'importe où, il applique tout. `part` note aussi chaque nom rencontré : un fichier exécuté « à
blanc » dit quelles parties il contient.

## Le module

Deux lignes de cases, les cases des scripts, puis trois lignes de texte :

| Case | Clic | |
|---|---|---|
| 0 Settings (*n* parts) | le résumé : les parties de la session, du profil | état |
| 1 Contents *k* / *n* | le menu à cocher (les deux clics) | choix |
| 2 le nom | le nom des exports | valeur |
| 3 Export selection | les parties cochées (rien de coché : inactive) | action |
| 4 Export session | toutes les parties de la session | action |
| 5 Action | les mêmes textes dans le journal (sans fichier : les tests), la rubrique Layout | action |
| 6 Profile | gauche : l'exécuter ; droit : son menu ; un fichier déposé dessus devient le profil | objet |
| 7 Export profile | les parties du profil | action |
| 8 Options | les commentaires du fichier (un en-tête qui liste ses parties) | choix |

**Le Profile** : un fichier mSL déposé sur la case Profile devient le profil ; il est sauvé avec le projet. Une
instance vierge exécute `REAPER/Data/Profiles/<App>.mSL` ; un projet chargé garde son état, et son profil n'est exécuté
qu'à la demande (un clic sur la case), ou, si l'option « Run it at each loading of the project » du menu de la case
est cochée, à chaque chargement du projet, après son état.

**Les scripts** (5 décembre 2026, à la demande de l'auteur) : sous les deux lignes de cases, des cases où l'on dépose des
fichiers mSL ; un clic gauche exécute le fichier de la case, le clic droit ouvre son menu (Run, Forget the file, Move to
the left / right, le chemin dans le journal). Il reste toujours au moins une case libre : quand la dernière case libre
est prise, une nouvelle ligne de cases libres apparaît ; « Forget the file » libère la case et les suivantes sont
compactées. Un fichier déposé sur une case prise remplace son fichier ; plusieurs fichiers déposés ensemble vont dans
les cases libres qui suivent. Au plus 24 scripts, sauvés avec le projet (`scr2`, version 3). Un fichier déposé ailleurs
dans le module est refusé (un message), et n'est pas compilé.

**Le menu Contents** : All, None, « As the session », « As the profile », puis les parties, en sous-menus par groupe
quand il y a plusieurs groupes. Il se rouvre après chaque coche, jusqu'à un clic dehors ou Close. Les parties cochées
sont sauvées avec le projet (par leurs noms : une partie ajoutée dans une version suivante prend sa valeur par défaut).

**Les fichiers** vont dans le dossier `Data/` du projet : `<nom>-<app>-selection|session|profile-<date>.mSL`, écrits
par le script auxiliaire `CMGS-auxiliary.eel` (`mSL_Export`). Une partie qui n'a rien à écrire (aucune courbe, aucune
MetaSurface utilisée…) est omise du fichier.

**Dans le journal** : le menu Action, ou la rubrique `settings(data( Settings log session|profile|selection ))`, écrit
le même texte dans le journal, sans fichier ni script auxiliaire. C'est ce qu'utilisent les tests automatiques, et
l'aller-retour se vérifie ainsi : le texte du journal, rejoué comme script, puis écrit de nouveau, doit être identique.

## Les parties d'Espaces

| Groupe | Partie | Mot-clé de relecture | État |
|---|---|---|---|
| Lieu | Haut-parleurs : `hppos`, dispositions nommées, repère, taille, activations | `hppos` | export existant |
| | Sources des projecteurs spatiaux | `source` | existant |
| Diffusion | Configurations, configuration par défaut, banques et groupes | `conf`, `defaultconf`, `bank` | existant |
| | Presets des projecteurs | `prop` | existant |
| | Actions | | à écrire |
| | État des projecteurs : actif, muet, solo, volume, configuration, mode, blur | `Projector n … End` | à écrire |
| | Projecteurs spatiaux : loi, portée, trajectoires A–D, mix, glide, animation, groupe | `Space n … End` | à écrire |
| Formes | Edit A–D | `Edit A …` | existant |
| | Bibliothèque des trajectoires | `trajectory` | existant |
| | Courbes | `Curve` | existant |
| Méta | MetaSurfaces, Sound Brushes | `MetaSurface`, `SoundBrush` | existant |
| | Méta-algorithmes | `Meta` | existant |
| Effets | Reverb A–D | `Reverb` | existant |
| | Listener A–D | `Listener` | existant |
| | VU-mètres et limiteurs | | à écrire |
| Interface | Global : sorties demandées, volume, … | | à écrire |
| | Vues 3D : caméras, options, niveaux montrés | | à écrire |
| | Écran Live : boîtes, caméra | | à écrire |
| | APC mini | | à écrire |
| Commun | Layout, GUI | `Layout`, `GUI` | Layout à installer |

Les exports existants écrivent chacun un fichier entier (`xpt_Begin` … `xpt_Send`). Pour les rassembler, chacun est
séparé en deux : **écrire le corps** (appelé par Settings, ou par son module) et **envoyer le fichier** (son module
seul). Les fichiers des modules restent ceux d'avant.

**Le profil d'Espaces** (son environnement stable) : Clear, les haut-parleurs, les sources, les configurations, les
presets, Background, Layout et GUI. **La sélection par défaut** : toutes les parties, sauf Clear (qui vide la
configuration : à cocher seulement quand on veut remplacer).

## Les autres applications

- **Game Master** : le module « Scripts Settings » se fond dans Settings. Le Profile (les tables Clips, ClipSets,
  HPConf, SModes, PModes, Banks, Sensors, Studio) devient un ensemble de parties ; il reste exécuté à chaque chargement.
- **Interstys** : son Export Session et son Export Patch se découpent en parties : Global, Controls, Curves,
  Algorithmes, lignes, lecteurs, écritures et effets, liens MIDI, instances.
- **ScriptMaster**, **FilePlayer** : déjà hôtes ; FilePlayer ajoutera ses VU-mètres et limiteurs.

## Ce que le module pourra gérer ensuite

- **L'import sélectif** : un fichier déposé sur le module est exécuté à blanc (`part` note les parties qu'il contient,
  sans rien appliquer) ; le menu montre ses parties à cocher ; seules les parties choisies sont appliquées.
- **Des informations par partie** : « Configurations : 62, Sources : 4, Reverb : 2 actives » ; l'en-tête du fichier
  donne l'application et sa version, signalée à l'import si elle diffère.
- **Un historique** des fichiers exportés et importés, pour les recharger.
- **Des options d'export** : un fichier par partie ; seulement ce qui est utilisé (les courbes des MetaSurfaces, par
  exemple) ; une copie de sécurité de la session à chaque sauvegarde du projet, les *N* dernières gardées.
- **Des sélections nommées** (1 … 4), sauvées avec le projet.
- **Des instantanés A / B** en mémoire, pour comparer à l'écoute (ils rejoignent les instantanés d'Interstys, chapitre
  13), plus tard.

## Les étapes

1. **La bibliothèque** (écrite le 5 décembre 2026) : `mSL_Scripts` devient `mSL_Settings` ; le catalogue
   (`scr_PartAdd`), le menu Contents, les exports de la sélection, de la session et du profil, l'option des commentaires,
   l'enregistrement `scr2` (le profil, le nom, les options, les parties cochées et connues ; `scr1` relu) ; les parties
   Layout et GUI ; la fonction mSL `part` (`mSL_143`, `mSL_Comp_lib`) ; « Scripts » accepté par la rubrique Layout.
   Installée dans ScriptMaster et FilePlayer. L'hôte définit avant la bibliothèque `scr_HostHas(tag)` (la partie a-t-elle
   quelque chose à écrire) et `scr_HostPart(tag, kind)` (l'écrire avec `xpt_Line`), puis déclare ses parties après elle
   (`scr_PartAdd`). `xpt_ToLog` (`mSL_Export`) envoie les lignes au journal. Test Ex-0028 (la fonction `part`), passé
   dans les cinq applications ; l'écran du module reste à essayer.
2. **Espaces** (écrite le 5 décembre 2026) : le module Settings (après Listener D) ; Layout installé (`mSL_Export` et
   `mSL_Layout` avant `Espaces-Set-Table`) ; les quatorze parties du tableau dont l'export existait, écrites par les
   fonctions de leurs modules, découpées pour cela (`cg_XpSpk`, `cg_XpSrc`, `cg_XpConf`, `cg_XpProp`, `ma_XpMark`,
   `ma_XpBody` ; `esp_xBody` pour Reverb et Listener) ; le Background (`bgcolor`). Test Ex-3018 (le profil dans le
   journal : la session, après les autres tests, déborde l'anneau du journal) ; aller-retour exact sur Diffusion-Test-4 (le texte rejoué puis réécrit : identique, aucune erreur).
3. **Espaces** : les parties à écrire (projecteurs, Space, Global, VU-mètres et limiteurs, Live, actions, vues 3D).
4. **L'import sélectif**.
5. **Le Game Master**, puis **Interstys**.
6. **Les manuels** : le manuel général (le module commun), ceux des applications.
