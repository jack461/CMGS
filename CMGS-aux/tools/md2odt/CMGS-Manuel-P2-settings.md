---
title: "CMGS — fragment Settings"
lang: fr-FR
---

# Les modules communs

## Settings

Le module **Settings** exporte l'état de l'application sous forme de scripts mSL, exécute son profil au démarrage, et
garde les scripts que l'on dépose sur lui. Il existe dans les cinq plug-ins (Game Master, FilePlayer, ScriptMaster,
Espaces, Interstys) ; il remplace le module Scripts, et dans le Game Master le module Scripts Settings (le nom Scripts
reste accepté par la rubrique Layout).

### Le pad du module

| Cellule | Rôle |
|--------------------|------------------------------------------------------------------------------|
| Settings | un clic montre le nom de l'application, le nombre de ses parties, les parties de la session, le profil exécuté, les dossiers du projet et de REAPER |
| Selection n / m | le menu des parties : celles qui sont cochées forment la sélection (All, None, As the session) ; le menu se rouvre après chaque changement |
| Session : nom | le nom de la session exportée ; un clic le demande |
| Partial : nom | le nom de la sélection exportée ; un clic le demande |
| Options | Comments : un en-tête qui liste les parties de chaque fichier ; Verbose : le niveau des messages de l'application dans le journal (voir plus bas) |
| Action | le menu des exports, des écritures dans le journal et des options |

Sous le pad viennent les cases des scripts, puis trois lignes de texte : le profil, la dernière action, et le chemin
du script sous la souris.

Le niveau des messages (Verbose) va de 0 à 3 : 0, les erreurs seulement ; 1, et les résultats des actions (un fichier
écrit, un profil, un script choisi) ; 2, et les exécutions (un profil, un script) et l'écho des réglages (le niveau
par défaut) ; 3, et les détails. Il est enregistré avec le projet ; un script le lit et le change par la variable
externe `verbose` (`ext verbose; verbose = 1;`).

### Les parties et les exports

L'état d'une application est découpé en parties : Layout (les onglets, les panneaux, les modules et leurs hauteurs)
et GUI (l'aspect, § 8.7) dans toutes, puis les parties propres à chaque plug-in, décrites dans son manuel (dans
Espaces, par exemple : Speakers, Sources, Configurations, Presets, Edit, Reverbs, Listeners…). Chaque partie est
écrite dans le fichier sous la forme :

```
part("Nom") ? (
settings(data( ... ));
);
```

Le fichier reste un script ordinaire : déposé sur un plug-in, il applique toutes ses parties.

Le sous-menu Export du menu Action écrit un fichier, par le script auxiliaire (qui doit être lancé) :

| Entrée | Fichier écrit |
|--------------------|------------------------------------------------------------------------------|
| GUI | Data/\<App\>-GUI.mSL : la partie GUI |
| Selection | Data/\<nom\>.mSL : les parties cochées (le nom de la cellule Partial) |
| Session | Data/\<nom\>.mSL : toutes les parties de la session (le nom de la cellule Session) ; déposé sur un plug-in vierge, il le rend identique, sauf les données enregistrées (sons, buffers) |
| as profile | Data/\<App\>-profile.mSL : la session, comme profil du projet |
| as CMGS profile | REAPER/Data/CMGS/\<App\>-profile.mSL : la session, comme profil de tous les projets |

Data est le dossier Data du projet ; \<App\> est le nom de l'application (GameMaster, FilePlayer, ScriptMaster,
Espaces, Interstys). Un nom vide est demandé avant l'export. Le sous-menu Write écrit les mêmes textes dans le
journal, sans fichier ni script auxiliaire : la sélection, la session, le profil, la rubrique Layout. Un plug-in peut
ajouter ses propres entrées : Interstys le patch d'un module, le Game Master sa configuration et le sous-menu
Initialisation (voir plus bas).

Les options, à la fin du menu Action :

| Option | Effet |
|--------------------|------------------------------------------------------------------------------|
| Do not load profile | le profil n'est pas exécuté au prochain chargement du projet (voir plus bas) |
| Replace files silently | un fichier qui existe déjà est remplacé ; sans cette option, une fenêtre propose replace (le remplacer), cancel (renoncer) ou change (un autre nom, tapé dans la fenêtre) |
| Auto date filenames | la date et l'heure suivent le nom du fichier (Toto-2026-12-08-00-15-03.mSL ; sauf les profils) ; le nom n'est alors demandé que s'il est vide |

### Le profil

Au démarrage, chaque plug-in cherche son profil, \<App\>-profile.mSL, dans le dossier Data du projet, puis dans
REAPER/Data/CMGS, et l'exécute s'il le trouve, sauf si l'option Do not load profile est cochée. L'exécution du profil
coche cette option, qui est enregistrée avec le projet : un profil n'est donc chargé qu'une fois, par une instance
nouvelle du plug-in. On décoche l'option pour qu'il soit de nouveau exécuté au prochain chargement du projet. Un
export « as profile » coche aussi l'option, puisque l'instance est alors la source du profil.

Le plug-in doit connaître le dossier du projet : il est enregistré avec le projet, ou demandé au script auxiliaire ;
sinon, on dépose le fichier .RPP du projet sur la fenêtre du plug-in (§ 9.1).

### Les scripts du module

Un fichier .mSL déposé sur le module n'est pas exécuté : il prend place dans une case de script, sous le pad, trois
par ligne (une ligne de plus quand aucune case n'est libre). Déposé sur une case occupée, il remplace son fichier ;
ailleurs dans le module, il prend la première case libre ; plusieurs fichiers déposés ensemble vont dans les cases
libres. Un clic gauche sur une case exécute son script ; un clic droit ouvre son menu : Run, Forget the file, Move to
the left, Move to the right, Write the path in the log. La case montre le nom du fichier, la dernière ligne du module
son chemin quand la souris est sur la case.

Les scripts sont enregistrés avec le projet. Leurs chemins sont gardés par rapport au dossier Data du projet
(\<Project\>/x.mSL) ou au dossier REAPER/Data/CMGS (\<CMGS\>/x.mSL) : un projet déplacé retrouve ses scripts.

### Dans le Game Master

Le menu Action du Game Master a en plus le sous-menu Initialisation, pour le fichier d'initialisation qui décrit sa
configuration (GM_mSL_ini.mSL par défaut) : Run again (les tables remises à zéro, le fichier exécuté, les clips
vérifiés), Choose the file..., Default, None et Write the path in the log. Le sous-menu Write écrit aussi sa
configuration (les fichiers, les chemins). Les cellules de mise au point de l'ancien module Scripts Settings (le
drapeau, sa valeur, le script auxiliaire) sont maintenant dans le module Processes Manager (§ 8.5).
