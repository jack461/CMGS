# Un assistant IA pour Espaces

Ce dossier contient un « kit » de fichiers à donner à une intelligence artificielle conversationnelle (Claude,
ChatGPT, Le Chat, Gemini…) pour qu'elle vous aide à utiliser **Espaces**, le plugin de diffusion et de spatialisation
de CMGS : conseils, explications, et scripts mSL prêts à déposer sur la fenêtre du plugin (diffusions, projecteurs,
positions des haut-parleurs, trajectoires, réverbérations, disposition des modules…).

Les fichiers sont écrits en anglais, la langue que les IA suivent le mieux pour une référence technique. L'IA vous
répond dans votre langue.

| Fichier | Contenu |
|---|---|
| `00-Instructions.md` | le rôle de l'IA, sa démarche (questions, explication, script, vérification) et ses règles |
| `01-Espaces-concepts.md` | les notions : diffusion, projecteur, banque / groupe / item, haut-parleurs, sources spatiales |
| `02-mSL-essentials.md` | l'essentiel du langage mSL pour configurer Espaces |
| `03-Espaces-settings.md` | la référence de tous les mots-clés des settings, avec leurs valeurs et leurs plages |
| `04-Espaces-modules.md` | les noms exacts des modules |
| `05-Examples.md` | des scripts complets, vérifiés sur Espaces |
| `06-Error-codes.md` | les codes d'erreur (généré depuis `CMGS-data/CMGS-Erreurs.tsv`) |
| `CMGS-Espaces-AI-Kit.md` | **les sept fichiers réunis en un seul**, pour les outils qui acceptent peu de fichiers |

L'ensemble fait environ 80 Ko (de l'ordre de 25 000 « tokens ») : il tient dans la mémoire de travail des IA actuelles,
gratuites comme payantes.

## Mise en place

**Avec un abonnement (Claude Pro, ChatGPT Plus…)** : créez un *projet* (Claude : Projects ; ChatGPT : Projects, ou un
GPT personnalisé) et placez-y les fichiers du kit comme connaissances. Copiez le texte de `00-Instructions.md` dans les
instructions du projet. Chaque nouvelle conversation de ce projet dispose alors du kit, sans rien refaire.

**Avec une version gratuite** : au début de chaque conversation, joignez le fichier unique `CMGS-Espaces-AI-Kit.md`, et
écrivez par exemple : « Lis ce fichier : tu es l'assistant qu'il décrit. Voici ma question : … ». Les versions gratuites
limitent le nombre de fichiers joints et de messages par jour : un seul fichier, et des questions précises, économisent
ces limites.

## Poser une question

Donnez d'emblée ce que l'IA vous demanderait sinon :

- votre installation : le nombre de haut-parleurs, leur disposition, si possible leurs positions ou les dimensions de
  la salle en mètres ;
- la piste REAPER : son nombre de canaux, et ce qui y arrive (une stéréo sur 1-2, des fichiers multicanaux…) ;
- ce que vous voulez entendre ou faire ;
- si le projet contient déjà une configuration à garder.

Par exemple :

> J'ai 8 haut-parleurs en cercle dans une salle de 6 × 6 m, numérotés de 1 à 8 dans le sens des aiguilles d'une
> montre à partir de l'avant gauche. Ma piste a 8 canaux, une stéréo arrive sur 1-2. Je voudrais que ce son tourne
> lentement autour du public, avec un peu de réverbération, et voir la pièce en 3D dans la fenêtre.

## Essayer le script proposé

1. Enregistrez le script dans un fichier d'extension `.mSL` (avec n'importe quel éditeur de texte).
2. Faites-le glisser sur la fenêtre d'Espaces (ou collez-le dans le module *mSL Console*, Cmd+V).
3. Regardez le module *System Log* : chaque partie lue y est annoncée, chaque erreur y est une ligne `ERR: nnnn …`.
4. Si quelque chose ne va pas, copiez ces lignes du journal dans la conversation : l'IA les explique et corrige son
   script.

Un script commence souvent par `clear`, qui efface les diffusions, présets, sources et haut-parleurs du projet : l'IA
doit vous en prévenir. Faites-le d'abord sur un projet d'essai.

## Ce qu'il faut savoir

- Une IA peut se tromper, même avec ce kit : elle peut inventer un mot-clé qui n'existe pas. Le journal le montre
  aussitôt (une erreur, et rien n'est appliqué) ; renvoyez-lui l'erreur.
- Les modèles les plus puissants suivent mieux une longue référence ; avec un modèle plus léger, posez des questions
  plus simples, une étape à la fois (d'abord les haut-parleurs, puis la diffusion, puis le mouvement).
- L'IA n'entend pas le résultat et ne voit pas votre fenêtre : décrivez-lui ce que vous entendez.
- Elle ne peut pas régler REAPER lui-même (pistes, routage, lecture), ni le nombre d'entrées et de sorties d'Espaces
  (module *Global*) : elle vous dit quoi faire.

## Mettre le kit à jour

Les fichiers 00 à 05 et ce README s'écrivent à la main. Après un changement de la table des erreurs, ou de l'un des
fichiers, `python3 -I CMGS-aux/tools/ai_kit.py` refait `06-Error-codes.md` et le fichier unique. Les exemples de
`05-Examples.md` se vérifient en les passant aux tests automatiques sur Espaces.
