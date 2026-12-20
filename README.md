# CMGS — Concrete Music Gran Studio

*[Version française plus bas](#version-française).*

The **Concrete Music Gran Studio**, or **CMGS**, is a set of tools for composers of concrete and electroacoustic
music: a sampler coupled with a music generator, a multichannel spatialization system, a modular delay, and the
auxiliary plugins they need in the studio, in concerts or in installations.

CMGS is written in **JSFX**, the plugin language of [REAPER](https://www.reaper.fm), so it runs only inside
REAPER, version **7.25 or later**.

## The plugins

| Application | Plugins | Role |
|---|---|---|
| **Game Master** | `GamePlayer`, with `FilePlayer`, `ScriptMaster`, `MIDI_In`, `MIDIduino` | Sampler and electroacoustic music generator: clip players, generator, scheduler, live control. `FilePlayer` is a sample reader driven by the Game Master, `ScriptMaster` an editor, debugger and runner of scripts, `MIDI_In` and `MIDIduino` bring MIDI and sensors into the Game Master. |
| **Espaces** | `Espaces` | Spatialization of up to 128 inputs and outputs: projectors, banks of configurations, morphing, 3D trajectories, configurations of the loudspeakers, control by an AKAI APCmini. Named Diffusion-3 until November 2026 (`Diffusion-3` stays, for the old projects). |
| **Interstys** | `Interstys` | Modular fractional delay: lines, readers (Stretch, Grains…), writers, effects (filters, saturation, feedback matrix, flanger, phaser, shimmer, reverb, noise, random…), curves, MIDI links; all these operations accept up to 128 channels. |

These applications share **mSL**, a scripting language: scripts drive them, exchange messages, and describe their
configurations, patches and presets. mSL even lets you rebuild their graphical interfaces entirely, to suit your own
wishes. Ready-to-use scripts are in [`CMGS-scripts/`](CMGS-scripts/README.md).

### Auxiliary plugins

- `MCBM-64`, `MCBM-128`: multichannel bass managers, up to 128 channels (`MCBM-128`: Linkwitz-Riley crossovers).
- `SmoothMultiLimiter`: a limiter for up to 128 channels.
- `Multichannel_VU_meter` (and its variant `Multichannel_VU_meter_U`): a VU meter for up to 128 channels.
- Small utilities: `ChannelReducer16/24/48`, `CheapChannelReducer`, `ChannelsMuter`, `ChannelsSwitcher`,
  `mid-side`, `channels-folder`, `Synchronizer`.
- Examples: `AKAI-Ex-01`, `AKAI-Ex-02` (AKAI APCmini), `Space3D-Demo` (the 3D view of Espaces).

## Why would I want to use CMGS? Who needs yet another plugin?

CMGS offers no dedicated tools for rhythm or tonality, but it can handle them. It is not specialized in sound design,
but it can be used for that purpose. On the other hand, it may become useful, even indispensable, if you are a
composer of electroacoustic music interested in the spatialization of your works, in the creation of installations,
in the diffusion on acousmoniums. Designed for, and with, composers, with a wealth of built-in effects and many tools
dedicated to the handling of space, it opens countless approaches to the immense field of spatialization, too often
limited by the reductive approaches of commercial formats, even though it masters these as well.

## Installation

1. Install **REAPER** 7.25 or later (<https://www.reaper.fm/download.php>), and check that it recognizes your sound
   card (*Options > Settings… > Audio > Device*).

   > [!IMPORTANT]
   > Some settings stop the Game Master. In *Options > Settings… > Audio*, the two options *Close audio device
   > when stopped…* must **not** be checked, and in *Audio > Playback*, *Run FX when stopped* must be checked.

2. Install CMGS **either with ReaPack** (recommended, easier to update) **or by hand**: both give the same files in
   the same places. Use only one of the two: ReaPack silently replaces the files copied by hand, and the action list
   would then hold two auxiliary scripts. The general manual (chapter 4) tells how to move from one to the other.

### With ReaPack

1. Install [ReaPack](https://reapack.com) if you do not have it: download the file for your system, put it in the
   `UserPlugins` folder of the REAPER resource folder (*Options > Show REAPER resource path in explorer/finder*),
   and restart REAPER.
2. *Extensions > ReaPack > Import repositories…*, paste `https://github.com/jack461/CMGS/raw/main/index.xml`, then *OK*.
3. *Extensions > ReaPack > Browse packages…*, type `CMGS` in *Filter*, click *Select all*, right click,
   *Install/update selection*, then *OK*. The four packages are: `GamePlayer` (all the plugins, in
   `Effects/CMGS-effects`), `CMGS data` (`Data/CMGS-data`), `CMGS auxiliary script` (installed and added to the
   action list), `CMGS scripts` (optional, `Data/CMGS-scripts`).
4. Run the auxiliary script in each session, best automatically (below).

**Updating:** *Extensions > ReaPack > Synchronize packages*, then restart REAPER. **Uninstalling:** *Extensions >
ReaPack > Manage repositories…*, right click on `CMGS-effects`, *Uninstall*, *OK*.

### By hand

1. Get CMGS: download the ZIP file of the latest stable version from the
   [Releases page](https://github.com/jack461/CMGS/releases/latest), or, for the trial version, click the green **Code** button on
   <https://github.com/jack461/CMGS>, then **Download ZIP** (or `git clone` the repository); unzip it wherever you like. Do not put
   this folder itself in the REAPER resource folder.

2. Open the REAPER resource folder (*Options > Show REAPER resource path in explorer/finder*), and copy into it:

   | From the CMGS folder | To the REAPER resource folder |
   |---|---|
   | `CMGS-effects/` | `Effects/CMGS-effects/` |
   | `CMGS-data/` | `Data/CMGS-data/` |
   | `CMGS-auxiliary.eel` | `Scripts/CMGS-auxiliary.eel` |

   Keep these names: the plugins look for these folders, and REAPER projects refer to the plugins as
   `CMGS-effects/<plugin>.jsfx`.

3. Declare the auxiliary script once: *Actions > Show action list… > New action > Load ReaScript…*, choose
   `Scripts/CMGS-auxiliary.eel`.

4. Optional: copy `CMGS-scripts/` into `Data/` as well (next to `CMGS-data`); the plugins can then open a script by
   a name such as `CMGS-scripts/Algorithms/Matrix-Metal.mSL`.

**Updating:** delete `Effects/CMGS-effects` and `Data/CMGS-data`, copy the new versions, replace
`Scripts/CMGS-auxiliary.eel`, then restart REAPER. Your projects keep working: they refer to the plugins by name.

### Then, in each session

The auxiliary script must run in each REAPER session. To have it started each time REAPER starts (recommended),
add these three lines at the end of `Scripts/__startup.lua` in the REAPER resource folder (create this plain-text file
if it does not exist), then restart REAPER:

```lua
do local f = reaper.GetResourcePath()
  .. "/Data/CMGS-data/CMGS-startup.lua"
if reaper.file_exists(f) then dofile(f) end end
```

`CMGS-startup.lua`, installed with the data by either method, starts the auxiliary script wherever it is installed
(and only one copy). Otherwise, run the action *Script: CMGS-auxiliary.eel* by hand (*Actions > Show action list…*,
type `aux`, *Run*). The script stays in the background and lets the plugins write files (for instance the export of
the system log with the key `p`, or the patches and sessions exported by Interstys), know the folder of the project,
and drive the transport of REAPER from scripts. The plugins appear in the FX browser of REAPER, under *JS*, in the
folder `CMGS-effects`.

**For developers:** instead of copying, you may make symbolic links from the REAPER resource folder to a clone of
the repository (`ln -s` on macOS and Linux, `mklink /D` on Windows); REAPER then sees every change of the sources.
Do not install CMGS with ReaPack through such links: ReaPack would write into the clone. macOS Finder aliases do not
work. `CMGS-auxiliary.eel` is generated: edit
`CMGS-effects/CMGS-libs/CMGS-auxiliary-src.eel`, then run `python3 -I CMGS-aux/tools/make_auxiliary.py`.

## Stable versions and trial versions

CMGS comes in two versions:

- **The stable version** (1.0, 1.1…) is published when a stable stage is reached: tested, documented, with the list
  of its changes ([CHANGELOG.md](CHANGELOG.md)). Each one has its page on
  [Releases](https://github.com/jack461/CMGS/releases), with its ZIP file and its notes. ReaPack installs it by default; it is the one
  to use in the studio and in concert.
- **The trial version** (experimental) is the main branch of the repository, updated almost every day: it brings the
  new features as they come, but may contain errors. Its numbers give the next stable version and the day, such as
  `1.1-dev.2026.12.20`; the candidates for a stable version are named `1.1-rc1`, `1.1-rc2`…
  - With ReaPack: in *Browse packages*, right click on each CMGS package, *Enable pre-releases (bleeding-edge)*,
    then *Synchronize packages*. To go back to the stable version, uncheck this option, then right click,
    *Versions*, and choose the latest stable version.
  - By hand: the green **Code** button, then **Download ZIP**.

The first stable version, 1.0, is in preparation: until then, ReaPack installs version 0.9.1 by default, and the
manual installation takes the trial version.

## Documentation

The manuals are in [`CMGS-docs/`](CMGS-docs/) and are written in French, except `CMGS-Manuel-EN.pdf`, the English
version of the general manual (the `.fodt` files are their LibreOffice sources).

| File | Contents |
|---|---|
| `CMGS-Manuel.pdf` | General manual: what CMGS is, installation, the common user interface, the mSL language (with a programming course), the tutorials, the list of all the error codes |
| `CMGS-Manuel-EN.pdf` | The general manual in English |
| `GameMaster-Manuel.pdf` | The Game Master (what is specific to it; the rest is in the general manual) |
| `GameMaster-Doc-1.7.8.pdf` | The former complete manual of the Game Master (version 1.7.8, 2024) |
| `GM-Commandes.pdf` | Commands of the Game Master |
| `Espaces-Manuel.pdf` | Espaces |
| `Interstys-Manuel.pdf` | Interstys |
| `MCBM-Manuel.pdf`, `SmoothMultiLimiter-Manuel.pdf`, `Multichannel_VU_meter-Manuel.pdf` | Auxiliary plugins |
| `CMGS-Keys.md` | The keyboard keys of all the plugins |
| `CMGS-Internals.pdf` | Internal documentation (in progress) |

## Tutorials

[CMGS-Tutorials](https://github.com/jack461/CMGS-Tutorials) holds **GM-Octo-2024**, a complete Game Master project
with about 850 MB of sound files: download it the same way (**Code**, then **Download ZIP**), and follow its README
or § 3.1 of the general manual.

## Repository layout

| Path | Contents |
|---|---|
| `CMGS-effects/` | The plugins (`.jsfx`) and `README.txt`, a marker the Game Master looks for. `CMGS-libs/` holds the shared libraries and the code of the large plugins (`.jsfx-inc`). |
| `CMGS-data/` | What the plugins read at run time: `themes/` (the bitmap themes), `Diffusions/` (configurations read by Espaces), `CMGS-startup.lua` (starts the auxiliary script when REAPER starts). |
| `CMGS-auxiliary.eel` | The auxiliary ReaScript (generated, see above). |
| `CMGS-scripts/` | mSL scripts: algorithms and presets for Interstys, examples, test series. |
| `index.xml`, `ReaPack/`, `.reapack-index.conf` | The ReaPack index (generated by `reapack-index`) and the description of the packages; the versions are prepared by `CMGS-aux/tools/release/release.py`. |
| `CMGS-docs/` | The manuals. |
| `CHANGELOG.md` | The changes of each stable version. |
| `CMGS-aux/` | Development tools (Python) and archives. |

## Credits

CMGS is written by **Jean-Jacques Girardot**, with the invaluable help of **Jean-François Minjard**.
The UI library `ui-lib.jsfx-inc` and the original *SmoothMultiLimiter* are by **Geraint Luff**.

---

# Version française

Le **Concrete Music Gran Studio**, ou **CMGS**, est un ensemble d'outils pour les compositeurs de musique concrète et
électroacoustique : un échantillonneur couplé à un générateur de musique, un système de spatialisation multicanal, un
délai modulaire, et les plugins auxiliaires dont ils ont besoin en studio, en concert ou en installation.

CMGS est écrit en **JSFX**, le langage de plugins de [REAPER](https://www.reaper.fm) : il ne fonctionne donc que dans
REAPER, version **7.25 ou ultérieure**.

## Les plugins

| Application | Plugins | Rôle |
|---|---|---|
| **Game Master** | `GamePlayer`, avec `FilePlayer`, `ScriptMaster`, `MIDI_In`, `MIDIduino` | Échantillonneur et générateur de musique électroacoustique : lecteurs de clips, générateur, ordonnanceur, contrôle en direct. `FilePlayer` est un lecteur d'échantillons piloté par le Game Master, `ScriptMaster` un éditeur, débogueur et exécuteur de scripts, `MIDI_In` et `MIDIduino` font entrer le MIDI et les capteurs dans le Game Master. |
| **Espaces** | `Espaces` | Spatialisation jusqu'à 128 entrées et sorties : projecteurs, banques de configurations, morphing, trajectoires 3D, configurations des haut-parleurs, contrôle par un AKAI APCmini. Nommé Diffusion-3 jusqu'en novembre 2026 (`Diffusion-3` reste, pour les anciens projets). |
| **Interstys** | `Interstys` | Délai fractionnaire modulaire : lignes, lecteurs (Stretch, Grains…), écrivains, effets (filtres, saturation, matrice de réinjection, flanger, phaser, shimmer, réverbération, bruit, aléatoire…), courbes, liens MIDI ; toutes ces opérations acceptant jusqu'à 128 canaux. |

Ces applications partagent **mSL**, un langage de script : les scripts les pilotent, échangent des messages, et
décrivent leurs configurations, leurs patchs et leurs presets. mSL vous permet même de reconstruire entièrement leurs
interfaces graphiques pour les adapter à vos envies spécifiques. Des scripts prêts à l'emploi se trouvent dans
[`CMGS-scripts/`](CMGS-scripts/README.md).

### Plugins auxiliaires

- `MCBM-64`, `MCBM-128` : gestionnaires de basses multicanaux, jusqu'à 128 canaux (`MCBM-128` : filtres de
  Linkwitz-Riley).
- `SmoothMultiLimiter` : un limiteur jusqu'à 128 canaux.
- `Multichannel_VU_meter` (et sa variante `Multichannel_VU_meter_U`) : un VU-mètre jusqu'à 128 canaux.
- Petits utilitaires : `ChannelReducer16/24/48`, `CheapChannelReducer`, `ChannelsMuter`, `ChannelsSwitcher`,
  `mid-side`, `channels-folder`, `Synchronizer`.
- Exemples : `AKAI-Ex-01`, `AKAI-Ex-02` (AKAI APCmini), `Space3D-Demo` (la vue 3D d'Espaces).

## Pourquoi aurais-je envie d'utiliser le CMGS ? Qui a besoin d'encore un plugin supplémentaire ?

Le CMGS ne propose pas d'outils spécifiques de gestion de rythme ou de tonalité, mais il peut le faire. Il n'est pas
spécialisé dans le sound design, mais il est possible de l'utiliser dans ce but. Par contre, il peut vous devenir utile,
voire devenir indispensable, si vous êtes un compositeur de musique électroacoustique, et que vous vous intéressez à la
mise en espace de vos œuvres, à la création d'installations, à la diffusion dans des acousmoniums. Conçu pour, et avec,
des compositeurs, grâce à une multitude d'effets intégrés et de nombreux outils spécialisés dans la gestion de
l'espace, il ouvre d'innombrables approches à cet immense domaine de la spatialisation, trop souvent limité par les
approches réductrices des formats du commerce, même s'il maîtrise ces derniers.

## Installation

1. Installez **REAPER** 7.25 ou ultérieur (<https://www.reaper.fm/download.php>), et vérifiez qu'il reconnaît votre
   carte son (*Options > Préférences… > Audio > Périphérique*).

   > [!IMPORTANT]
   > Certains réglages arrêtent le Game Master. Dans *Options > Préférences… > Audio*, les deux options *Fermer le
   > périphérique audio à l'arrêt…* ne doivent **pas** être cochées, et dans *Audio > Lecture*, *Exécuter les effets
   > à l'arrêt* doit être cochée.

2. Installez CMGS **soit avec ReaPack** (recommandé, plus simple à mettre à jour), **soit à la main** : les deux
   donnent les mêmes fichiers aux mêmes endroits. N'employez qu'une des deux méthodes : ReaPack remplace sans
   prévenir les fichiers copiés à la main, et la liste des actions contiendrait alors deux scripts auxiliaires. Le
   manuel général (chapitre 4) explique comment passer de l'une à l'autre.

### Avec ReaPack

1. Installez [ReaPack](https://reapack.com) si vous ne l'avez pas : téléchargez le fichier de votre système,
   placez-le dans le dossier `UserPlugins` du dossier des ressources de REAPER (*Options > Afficher le chemin des
   ressources de REAPER dans l'explorateur/le Finder*), et relancez REAPER.
2. *Extensions > ReaPack > Import repositories…*, collez `https://github.com/jack461/CMGS/raw/main/index.xml`, puis *OK*.
3. *Extensions > ReaPack > Browse packages…*, écrivez `CMGS` dans *Filter*, cliquez sur *Select all*, clic droit,
   *Install/update selection*, puis *OK*. Les quatre paquets sont : `GamePlayer` (tous les plugins, dans
   `Effects/CMGS-effects`), `CMGS data` (`Data/CMGS-data`), `CMGS auxiliary script` (installé et ajouté à la liste
   des actions), `CMGS scripts` (facultatif, `Data/CMGS-scripts`).
4. Lancez le script auxiliaire à chaque session, de préférence automatiquement (ci-dessous).

**Mise à jour :** *Extensions > ReaPack > Synchronize packages*, puis relancez REAPER. **Désinstallation :**
*Extensions > ReaPack > Manage repositories…*, clic droit sur `CMGS-effects`, *Uninstall*, *OK*.

### À la main

1. Récupérez CMGS : téléchargez le fichier ZIP de la dernière version stable sur la
   [page Releases](https://github.com/jack461/CMGS/releases/latest), ou, pour la version d'essai, cliquez sur le bouton vert **Code**
   de <https://github.com/jack461/CMGS>, puis sur **Download ZIP** (ou faites un `git clone` du dépôt) ; décompressez-le où vous
   voulez. Ne placez pas ce dossier lui-même dans le dossier des ressources de REAPER.

2. Ouvrez le dossier des ressources de REAPER (*Options > Afficher le chemin des ressources de REAPER dans
   l'explorateur/le Finder*), et copiez-y :

   | Depuis le dossier de CMGS | Vers le dossier des ressources de REAPER |
   |---|---|
   | `CMGS-effects/` | `Effects/CMGS-effects/` |
   | `CMGS-data/` | `Data/CMGS-data/` |
   | `CMGS-auxiliary.eel` | `Scripts/CMGS-auxiliary.eel` |

   Gardez ces noms : les plugins cherchent ces dossiers, et les projets REAPER désignent les plugins par
   `CMGS-effects/<plugin>.jsfx`.

3. Déclarez une fois le script auxiliaire : *Actions > Afficher la liste des actions… > Nouvelle action > Charger
   un ReaScript…*, choisissez `Scripts/CMGS-auxiliary.eel`.

4. Facultatif : copiez aussi `CMGS-scripts/` dans `Data/` (à côté de `CMGS-data`) ; les plugins peuvent alors ouvrir
   un script par un nom comme `CMGS-scripts/Algorithms/Matrix-Metal.mSL`.

**Mise à jour :** supprimez `Effects/CMGS-effects` et `Data/CMGS-data`, copiez les nouvelles versions, remplacez
`Scripts/CMGS-auxiliary.eel`, puis relancez REAPER. Vos projets continuent de fonctionner : ils désignent les
plugins par leur nom.

### Ensuite, à chaque session

Le script auxiliaire doit tourner à chaque session de REAPER. Pour qu'il soit lancé à chaque démarrage de REAPER
(recommandé), ajoutez ces trois lignes à la fin de `Scripts/__startup.lua` dans le dossier des ressources de REAPER
(créez ce fichier texte brut s'il n'existe pas), puis relancez REAPER :

```lua
do local f = reaper.GetResourcePath()
  .. "/Data/CMGS-data/CMGS-startup.lua"
if reaper.file_exists(f) then dofile(f) end end
```

`CMGS-startup.lua`, installé avec les données par l'une ou l'autre méthode, lance le script auxiliaire là où il est
installé (et un seul exemplaire). Sinon, lancez l'action *Script: CMGS-auxiliary.eel* à la main (*Actions > Afficher
la liste des actions…*, écrivez `aux`, *Exécuter*). Le script reste en tâche de fond et permet aux plugins d'écrire
des fichiers (par exemple l'export du journal système avec la touche `p`, ou les patchs et sessions exportés par
Interstys), de connaître le dossier du projet, et de piloter le transport de REAPER depuis les scripts. Les plugins
apparaissent dans le navigateur d'effets de REAPER, sous *JS*, dans le dossier `CMGS-effects`.

**Pour les développeurs :** au lieu de copier, vous pouvez créer des liens symboliques du dossier des ressources de
REAPER vers un clone du dépôt (`ln -s` sous macOS et Linux, `mklink /D` sous Windows) ; REAPER voit alors chaque
modification des sources. N'installez pas CMGS par ReaPack à travers ces liens : ReaPack écrirait dans le
clone. Les alias du Finder de macOS ne fonctionnent pas. `CMGS-auxiliary.eel` est généré :
modifiez `CMGS-effects/CMGS-libs/CMGS-auxiliary-src.eel`, puis lancez
`python3 -I CMGS-aux/tools/make_auxiliary.py`.

## Versions stables et versions d'essai

CMGS existe en deux versions :

- **La version stable** (1.0, 1.1…) est publiée quand une étape stable est atteinte : testée, documentée, avec la
  liste de ses changements ([CHANGELOG.md](CHANGELOG.md)). Chacune a sa page sur
  [Releases](https://github.com/jack461/CMGS/releases), avec son fichier ZIP et ses notes. C'est celle qu'installe ReaPack par
  défaut, et celle à employer en studio et en concert.
- **La version d'essai** (expérimentale) est la branche principale du dépôt, mise à jour presque chaque jour : elle
  apporte les nouveautés au fur et à mesure, mais peut contenir des erreurs. Ses numéros indiquent la prochaine
  version stable et le jour, par exemple `1.1-dev.2026.12.20` ; les candidates à une version stable s'appellent
  `1.1-rc1`, `1.1-rc2`…
  - Avec ReaPack : dans *Browse packages*, clic droit sur chacun des paquets CMGS, *Enable pre-releases
    (bleeding-edge)*, puis *Synchronize packages*. Pour revenir à la version stable, décochez cette option, puis
    clic droit, *Versions*, et choisissez la dernière version stable.
  - À la main : le bouton vert **Code**, puis **Download ZIP**.

La première version stable, la 1.0, est en préparation : d'ici là, ReaPack installe par défaut la version 0.9.1, et
l'installation à la main prend la version d'essai.

## Documentation

Les manuels se trouvent dans [`CMGS-docs/`](CMGS-docs/) et sont écrits en français, sauf `CMGS-Manuel-EN.pdf`, la
version anglaise du manuel général (les fichiers `.fodt` en sont les sources LibreOffice).

| Fichier | Contenu |
|---|---|
| `CMGS-Manuel.pdf` | Manuel général : présentation de CMGS, installation, l'interface commune, le langage mSL (avec une initiation à la programmation), les tutoriels, la liste de tous les codes d'erreur |
| `CMGS-Manuel-EN.pdf` | Le manuel général en anglais |
| `GameMaster-Manuel.pdf` | Le Game Master (ce qui lui est propre ; le reste est dans le manuel général) |
| `GameMaster-Doc-1.7.8.pdf` | L'ancien manuel complet du Game Master (version 1.7.8, 2024) |
| `GM-Commandes.pdf` | Les commandes du Game Master |
| `Espaces-Manuel.pdf` | Espaces |
| `Interstys-Manuel.pdf` | Interstys |
| `MCBM-Manuel.pdf`, `SmoothMultiLimiter-Manuel.pdf`, `Multichannel_VU_meter-Manuel.pdf` | Plugins auxiliaires |
| `CMGS-Keys.md` | Les touches du clavier de tous les plugins |
| `CMGS-Internals.pdf` | Documentation interne (en cours) |

## Tutoriels

[CMGS-Tutorials](https://github.com/jack461/CMGS-Tutorials) contient **GM-Octo-2024**, un projet complet du Game
Master avec environ 850 Mo de fichiers son : téléchargez-le de la même façon (**Code**, puis **Download ZIP**), et
suivez son README ou le § 3.1 du manuel général.

## Organisation du dépôt

| Chemin | Contenu |
|---|---|
| `CMGS-effects/` | Les plugins (`.jsfx`) et `README.txt`, un repère que cherche le Game Master. `CMGS-libs/` contient les bibliothèques partagées et le code des gros plugins (`.jsfx-inc`). |
| `CMGS-data/` | Ce que les plugins lisent à l'exécution : `themes/` (les thèmes bitmap), `Diffusions/` (configurations lues par Espaces), `CMGS-startup.lua` (lance le script auxiliaire au démarrage de REAPER). |
| `CMGS-auxiliary.eel` | Le ReaScript auxiliaire (généré, voir plus haut). |
| `CMGS-scripts/` | Scripts mSL : algorithmes et presets pour Interstys, exemples, séries de tests. |
| `index.xml`, `ReaPack/`, `.reapack-index.conf` | L'index de ReaPack (généré par `reapack-index`) et la description des paquets ; les versions se préparent avec `CMGS-aux/tools/release/release.py`. |
| `CMGS-docs/` | Les manuels. |
| `CHANGELOG.md` | Les changements de chaque version stable. |
| `CMGS-aux/` | Outils de développement (Python) et archives. |

## Crédits

CMGS est écrit par **Jean-Jacques Girardot**, avec l'aide précieuse de **Jean-François Minjard**.
La bibliothèque d'interface `ui-lib.jsfx-inc` et le *SmoothMultiLimiter* d'origine sont de **Geraint Luff**.
