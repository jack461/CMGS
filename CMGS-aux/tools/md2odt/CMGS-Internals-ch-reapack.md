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
