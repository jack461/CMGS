# Versions stables et expérimentales (13 décembre 2026)

## Le besoin

Le dépôt change chaque jour : c'est la version **expérimentale**, utile à l'auteur et aux curieux, mais où une
fonction nouvelle peut être inachevée ou casser une habitude. Les utilisateurs ordinaires ont besoin d'une version
**stable** : fiable, testée, documentée (manuels FR et EN à jour, PDF compris), qui ne change que de loin en loin. Une
version stable n'est pas publiée à date fixe, mais quand l'auteur a le sentiment d'être arrivé à une étape stable.

## Le principe : une branche, des étiquettes

- Une seule branche, `main`, où le travail continue comme avant : c'est la version expérimentale.
- Une version stable est un état de `main` marqué d'une étiquette git annotée `vX.Y` (`v1.0`, `v1.1`… ; `vX.Y.Z` pour
  une correction), publié comme *release* GitHub.
- Pas de seconde branche « stable » : chaque correction serait à reporter de l'une à l'autre, et `main` reste ce que
  montrent GitHub et son bouton *Download ZIP*. Exception, rare : corriger d'urgence une stable quand `main` n'est pas
  publiable ; on part alors de l'étiquette (`git switch -c stable-1.0 v1.0`), on publie `1.0.1` depuis cette branche,
  on reporte la correction dans `main`.

## ReaPack : une seule adresse, deux publics

ReaPack (son code : `VersionName::parse`) tient pour **pré-version** tout nom de version qui contient une lettre, et
n'installe les pré-versions que pour l'utilisateur qui les a demandées : *Enable pre-releases (bleeding-edge)* (clic
droit sur un paquet dans *Browse packages*), ou l'option générale de ReaPack. Les noms :

| Version | Nom | Pour qui |
|---|---|---|
| stable | `1.0`, `1.1`, `1.0.1` | tous (par défaut) |
| candidate | `1.1-rc1`, `1.1-rc2` | pré-version : ceux qui ont activé les pré-versions |
| expérimentale | `1.1-dev.2026.12.13` (puis `.2`, `.3` le même jour) | pré-version : idem |

`X.Y` est la prochaine stable. La date est en trois segments : `reapack-index` refuse un segment plus grand que 65 535
(`20261213` est refusé). L'ordre de ReaPack : `1.0-dev…` < `1.0-rc1` < `1.0` < `1.1-dev…`. Toutes les versions sont
dans le même `index.xml` ; chacune désigne les fichiers de **son** commit (`raw/<commit>/…`) : la stable reste intacte
pendant que `main` avance, et `reapack-index` ne réécrit pas une version existante.

Vérifié dans un REAPER séparé (12-13 décembre 2026), sur un clone avec `0.9.1`, `1.0-dev…`, `1.0-rc1`, `1.0` et
`1.1-dev…` : sans pré-versions, ReaPack installe `1.0` ; avec `prereleases=1` (`reapack.ini`), la synchronisation passe
à `1.1-dev.2026.12.13`.

## L'installation à la main

Chaque stable est une *release* GitHub (`https://github.com/jack461/CMGS/releases/latest`) : l'archive
`CMGS-X.Y.zip` (les fichiers d'une installation à la main : `CMGS-effects`, `CMGS-data`, `CMGS-scripts`,
`CMGS-auxiliary.eel`, le README, le CHANGELOG, les PDF des manuels), les PDF à part, et les notes de la version. Le
*Download ZIP* de `main` donne la version expérimentale. Le chapitre 4 du manuel général (§ 4.2.1 et 4.4.1), le
README et la page jack461.github.io le disent depuis le 13 décembre 2026 ; tant qu'aucune stable n'est publiée,
l'installation à la main prend la version expérimentale.

## Les conditions d'une stable

`CMGS-aux/tools/release/release.py check --version X.Y [--tests]` :

- l'arbre de travail propre (seuls les fichiers personnels de l'auteur, `Expressions.mSL`, sont tolérés) ;
- `paren_balance.py` et `def_order.py` sur chaque plug-in ;
- `CMGS-auxiliary.eel` à jour (`make_auxiliary.py --check`) ;
- une seule version dans les quatre en-têtes ReaPack, aucun fichier de données oublié, `reapack-index --check` ;
- le manuel anglais complet (aucun segment à traduire) ; chaque PDF plus récent que son `.fodt` ;
- la section `## X.Y` du `CHANGELOG.md` rédigée (FR et EN) ;
- les essais à la main faits pour cette version (`hand-tests.md` : `Fait pour la version : X.Y`) ;
- avec `--tests` : les suites automatiques de `autotests.txt` (les cinq applications, `cmgs_test.sh`, REAPER fermé ;
  long).

## Le déroulement

1. Chaque jour (à chaque poussée) : `release.py dev` donne la version du jour (`X.Y-dev.AAAA.MM.JJ`), commit des
   en-têtes, `index.xml` régénéré et commité ; puis `git push` (ou `--push`).
2. Quand l'auteur juge l'étape stable : rédiger la section du `CHANGELOG.md`, puis `release.py rc X.Y --push` : une
   candidate (`vX.Y-rcN`, pré-version GitHub et ReaPack), avec toutes les vérifications sauf les essais à la main.
3. Les essais à la main (`hand-tests.md`) sur la candidate, quelques jours ; une correction : une nouvelle candidate.
4. `release.py stable X.Y --push` : toutes les vérifications avec les suites automatiques, les en-têtes, l'index,
   l'étiquette `vX.Y`, l'archive dans `../CMGS-dist`, la *release* GitHub (archive, PDF, notes).
5. Ensuite la version du jour devient `X.(Y+1)-dev…`.

Essais des trois commandes sur un clone jetable (13 décembre 2026) : deux versions du jour, une candidate refusée tant
que la section du CHANGELOG n'est pas rédigée, puis `1.0-rc1`, `1.0` (étiquette, archive), et `1.1-dev…` ensuite.

## Mis en place (13 décembre 2026)

- Première version du jour publiée : `1.0-dev.2026.12.13` (commits `47e152a` et `37837c9`) ; l'index contient `0.9.0`,
  `0.9.1` et `1.0-dev.2026.12.13` : sans pré-versions, ReaPack reste en `0.9.1`.
- Première passe des suites automatiques complètes : ScriptMaster 32/32, Interstys 73/73, GamePlayer 3/3,
  FilePlayer 3/3, Espaces 25/26. L'échec (Ex-3018) venait de l'ordre des essais : il écrit le profil d'Espaces dans le
  journal, un anneau d'environ 800 lignes, que les courbes échantillonnées créées par les essais précédents rendent
  trop long ; Ex-3018 tourne désormais seul (`autotests.txt`), et `release.py` montre les lignes en échec.
- Le README de CMGS et la page jack461.github.io ont le même texte dans leurs parties communes (installation, versions
  stables et versions d'essai, tutoriels) ; le chapitre 4 du manuel général décrit les versions (§ 4.2.1) et la page
  des *releases* (§ 4.4.1).

## Avant la 1.0

- La section `## 1.0` du `CHANGELOG.md`.
- Les essais à la main (`hand-tests.md`), sur une candidate `1.0-rc1`.
