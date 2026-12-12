# Distribuer CMGS par ReaPack (étude, 12 décembre 2026)

## Ce que fait ReaPack

ReaPack (déjà installé dans le REAPER de l'auteur) lit un fichier `index.xml` publié avec le dépôt, et installe les
fichiers des paquets qu'il décrit. L'utilisateur ajoute le dépôt par *Extensions > ReaPack > Import repositories*, en
donnant l'adresse de l'index (ici `https://github.com/jack461/CMGS/raw/main/index.xml`) ; les mises à jour arrivent
ensuite par *Synchronize packages*.

L'index est produit par l'outil `reapack-index` (Ruby, `gem install reapack-index`), qui parcourt l'historique git et
lit les en-têtes des fichiers : `version`, `author`, `changelog`, `provides`, `about`… Un fichier à la racine du dépôt
n'est jamais un paquet ; le premier dossier d'un fichier est sa catégorie.

Les chemins d'installation (code de ReaPack, `Source::targetPath`) :

| Type de paquet | Installé dans |
|---|---|
| effet (`.jsfx`), script (`.lua`, `.eel`) | `Effects/<nom de l'index>/<catégorie>/<fichier>` (`Scripts/…` pour un script) ; les sous-dossiers du fichier sont gardés ; le fichier peut remonter jusqu'au dossier de l'index (`../`) |
| données (`.data`, un méta-paquet : seuls ses `provides` sont installés) | `Data/<fichier>` : ni l'index ni la catégorie ; le nom donné par `provides … > cible` |

Un fichier n'appartient qu'à un paquet ; ReaPack retire les fichiers d'un paquet désinstallé ou qui ne les fournit plus.

## Ce que CMGS suppose

- Les projets désignent les plug-ins par leur chemin sous `Effects` : `<JS CMGS-effects/FilePlayer.jsfx "">`. Les
  plug-ins doivent donc rester dans `Effects/CMGS-effects/`, sinon les projets existants ne les trouvent plus (c'est
  pourquoi `Diffusion-3.jsfx` est resté comme coquille).
- Les plug-ins s'incluent par des chemins relatifs (`import CMGS-libs/X.jsfx-inc`, `include("CMGS-libs/…")`) : le dossier
  `CMGS-libs` doit être à côté des `.jsfx`.
- Les données sont lues sous `Data/CMGS-data/` : `themes/`, `Diffusions/`, `CMGS-Erreurs.tsv`, `CMGS-Erreurs-EN.tsv`,
  `Scripts/` (tutoriels, recettes) ; les réglages de l'utilisateur sont écrits dans `Data/CMGS/` (profils, exports
  `<CMGS>/…`) : ce dossier n'est pas distribué, une mise à jour ne le touche pas.
- `CMGS-auxiliary.eel` est à la racine du dépôt (copié à la main dans `Scripts`).

## Proposition

1. Le nom de l'index : `CMGS-effects` (un nom de dossier : il donne `Effects/CMGS-effects/`). Les plug-ins forment un
   seul paquet, décrit par l'en-tête d'un fichier principal (par exemple `CMGS-effects/GamePlayer.jsfx`) :

   ```
   desc: Game Master (CMGS)
   version: 1.0.0
   author: Jean-Jacques Girardot
   changelog: …
   provides:
     . > ../GamePlayer.jsfx
     Espaces.jsfx > ../Espaces.jsfx
     …
     CMGS-libs/*.jsfx-inc > ../CMGS-libs/
     README.txt > ../README.txt
   ```

   Les autres `.jsfx` portent `noindex: true` (ils sont fournis par ce paquet). Le `../` ramène les fichiers de
   `Effects/CMGS-effects/CMGS-effects/` à `Effects/CMGS-effects/` : c'est le point à vérifier en premier (ReaPack
   l'autorise jusqu'au dossier de l'index ; il faut voir si `reapack-index` l'écrit).
2. Un paquet de données, `CMGS-data/CMGS-data.data` (un méta-paquet) :

   ```
   version: 1.0.0
   provides:
     themes/*.png > CMGS-data/themes/
     Diffusions/* > CMGS-data/Diffusions/
     Scripts/Tutorials/* > CMGS-data/Scripts/Tutorials/
     CMGS-Erreurs.tsv > CMGS-data/CMGS-Erreurs.tsv
     CMGS-Erreurs-EN.tsv > CMGS-data/CMGS-Erreurs-EN.tsv
   ```

3. Un paquet de script pour `CMGS-auxiliary.eel` : le fichier généré déplacé dans un dossier (par exemple
   `CMGS-scripts/ReaScript/CMGS-auxiliary.eel`, avec `make_auxiliary.py` adapté), installé dans
   `Scripts/CMGS-effects/…` et inscrit dans la liste des actions (`[main]`).
4. `index.xml` à la racine du dépôt, produit par `reapack-index` et commité ; un `.reapack-index.conf` qui écarte les
   dossiers qui ne sont pas des paquets (`--ignore CMGS-aux`, `CMGS-docs`, `CMGS-scripts/Tests` …).
5. Une seule version pour tout CMGS (celle du Game Master, `GameMasterVersion`), augmentée à chaque publication ; le
   `changelog` résume les commits depuis la précédente.
6. Le manuel général (installation, § 4) : l'installation par ReaPack, la manuelle restant possible ; ne pas mélanger
   les deux (ReaPack refuserait d'écraser des fichiers qu'il n'a pas installés, et deux copies d'un plug-in apparaîtraient).

## Ce qu'il faut vérifier avant

- `reapack-index --check` sur le dépôt : les en-têtes acceptés, les `../` et les cibles `> dossier/` écrites comme prévu.
- Une installation réelle, dans un REAPER portable de test (pas celui de l'auteur, qui a les liens `CMGS-effects` et
  `CMGS-data`) : les chemins obtenus, un projet existant qui retrouve ses plug-ins, une mise à jour, une désinstallation.
- Les lignes d'en-tête ajoutées aux `.jsfx` (`version:`, `provides:` …) : REAPER les ignore avant `desc:`, à confirmer
  sur une compilation.

## L'essai (12 décembre 2026)

Fait sur un clone du dépôt (le vrai dépôt n'est pas modifié), avec les en-têtes proposés ci-dessus.

- L'outil : `reapack-index` 1.2.6, installé pour l'utilisateur (`gem install --user-install`). Avec le Ruby 2.6 de macOS,
  il faut `cmake` (installé par `pip install --user cmake`, le Homebrew Intel de `/usr/local` demandant des droits
  d'administrateur), le bon dossier d'en-têtes de Ruby dans le SDK de Xcode (`universal-darwin26` au lieu de
  `universal-darwin25` : `MAKEFLAGS="arch_hdrdir=…"` et `--with-cppflags=-I…`), et `public_suffix` 5.1.1.
- `reapack-index --check` : aucune erreur, une fois écartés de l'analyse les fichiers qui ne sont pas des paquets. Les
  `.txt` sont pris pour des fichiers de noms de notes MIDI : `CMGS-data/Diffusions`, `CMGS-effects/README.txt` ;
  aussi `CMGS-effects/CMGS-libs` (`CMGS-auxiliary-src.eel` serait un script), `CMGS-aux`, `CMGS-docs`,
  `CMGS-scripts/Tests`, `Algorithms`, `Presets`, `Examples`. Le `.reapack-index.conf` :

  ```
  --ignore CMGS-aux        --ignore CMGS-docs           --ignore CMGS-scripts/Tests
  --ignore CMGS-scripts/Algorithms   --ignore CMGS-scripts/Presets   --ignore CMGS-scripts/Examples
  --ignore CMGS-data/Diffusions      --ignore CMGS-effects/README.txt  --ignore CMGS-effects/CMGS-libs
  --url-template https://github.com/jack461/CMGS/raw/$commit/$path
  ```

- L'index obtenu : les plug-ins `file="../GamePlayer.jsfx"`, `../CMGS-libs/…` ; les données `CMGS-data/themes/…`,
  `CMGS-data/CMGS-Erreurs.tsv` ; `CMGS-auxiliary.eel` une action (`main`).
- L'installation réelle, dans un REAPER séparé (`REAPER -newinst -nosplash -ignoreerrors -cfgfile <dossier>/reaper.ini` :
  le dossier du fichier devient celui des ressources ; l'extension ReaPack copiée dans son `UserPlugins`, et les caches
  des plug-ins de l'auteur, sans lesquels l'analyse des plug-ins plante sur l'Arturia MiniFreak) ; un `__startup.lua` :
  `ReaPack_AddSetRepository("CMGS-effects", "file://…/index.xml", true, 1)`, `ReaPack_ProcessQueue`, l'action
  `_REAPACK_SYNC`, puis les vérifications. Résultat : `Effects/CMGS-effects/` identique au dossier `CMGS-effects` du
  dépôt (les `.jsfx`, `README.txt`, `CMGS-libs/`), aucune copie dans `Effects/CMGS-effects/CMGS-effects/` (le `../`
  est accepté) ; `Data/CMGS-data/` avec `themes/`, `Diffusions/`, `Scripts/Tutorials/`, les deux `CMGS-Erreurs` ;
  `Scripts/CMGS-effects/CMGS-scripts/ReaScript/CMGS-auxiliary.eel` ; les plug-ins chargés par leur chemin
  `CMGS-effects/Espaces.jsfx` et `CMGS-effects/FilePlayer.jsfx`, comme dans les projets.

## Ce qui reste pour publier

1. Les en-têtes dans le vrai dépôt : `GamePlayer.jsfx` (le paquet des plug-ins, sa liste `provides` à tenir à jour à
   chaque plug-in ajouté), `noindex: true` dans les autres `.jsfx`, `CMGS-data/CMGS-data.data`, le
   `.reapack-index.conf` ; `CMGS-auxiliary.eel` déplacé (`make_auxiliary.py`, `cmgs_test.sh` et le manuel à adapter).
2. À chaque publication : la version augmentée dans les en-têtes (`version:`), le `changelog`, puis `reapack-index`
   (il ajoute la version à `index.xml`), le commit et le push.
3. Une mise à jour et une désinstallation à essayer de la même façon ; le manuel (installation par ReaPack, sans
   mélanger avec une copie à la main).
