---
title: "CMGS — fragment courbes"
lang: fr-FR
---

# Le langage en détail

## Les courbes : l'opération curve

Espaces et Interstys ont chacun une bibliothèque de 64 courbes, que leurs modules Curves montrent et éditent (Curves A
à D dans Espaces, Curves A à H dans Interstys) : des enveloppes, dont les y vont de 0 à 1, et des formes d'onde, dont
les y vont de −1 à 1. Dans Interstys, une courbe donne la forme d'un LFO, d'un Flanger, d'un Chorus ou d'un Phaser,
l'enveloppe des grains, la loi d'une Saturation ou d'un Random ; dans Espaces, elle règle le mouvement d'un projecteur
spatial ou d'une MetaSurface sur son chemin, ou module une MetaSurface. Les manuels de ces deux applications décrivent
le module Curves, les types de courbes et leurs usages.

Dans ces deux applications, et seulement dans elles, un script peut créer une courbe, ou en remplacer une, par
l'opération `curve`. Elle a deux formes :

```
curve(`samples, c, a [, type])      // des valeurs : une courbe échantillonnée
curve(`points, c, a [, type])       // des points et leurs courbures
```

| Argument | Rôle |
|----------------------|----------------------------------------------------------------------------------------|
| `` `samples `` ou `` `points `` | le mode : les valeurs de la courbe, ou ses points |
| `c` | la courbe : un numéro, de 1 à 64, ou un nom entre guillemets (`"Cloche"`) ; un nom désigne la courbe qui le porte, sinon la première courbe libre, qui prend ce nom |
| `a` | un bloc (voir « Tableaux et mémoire ») créé par `malloc`, `array` ou `data`, qui contient les valeurs ou les points |
| `type` | `` `Env `` (une enveloppe), `` `Wave `` (une forme d'onde, le type par défaut), `` `HEnv ``, `` `QWave `` ou `` `HWave `` (une demi-enveloppe, un quart ou une moitié de forme d'onde, complétés par symétrie) |

`curve` rend le numéro de la courbe (de 1 à 64). La courbe est aussitôt dans la bibliothèque : les effets qui s'en
servent la lisent, et les modules Curves la montrent. Comme après une modification faite à la souris, la touche z d'un
module Curves (ou sa cellule Undo) rend à la courbe son état d'avant la dernière opération `curve`. Les courbes faites
par un script sont enregistrées avec le projet, comme les autres, et figurent dans les exports (le fichier des
courbes ; dans Interstys, les sessions et les patches).

Le nom d'une courbe a de 1 à 31 caractères, sans guillemet ; la casse compte. Dans les settings d'Interstys, un nom
de 8 caractères au plus, fait de lettres, de chiffres et de `_`, peut s'écrire sans guillemets :
`Effect lfo1 type LFO mode Curve curve Cloche`.

### Des valeurs (mode samples)

Le bloc contient de 2 à 4096 nombres : les valeurs de la courbe pour des x régulièrement espacés, de x = 0 (la
première valeur) à x = 1 (la dernière). La courbe les garde, rééchantillonnées en 4097 valeurs par interpolation
linéaire, et ramenées dans les bornes de son type : une valeur trop grande devient 1, une valeur trop petite 0
(`` `Env ``) ou −1 (`` `Wave ``). Seuls les types `` `Env `` et `` `Wave `` sont admis.

C'est une courbe **échantillonnée** : sa forme est exactement celle des valeurs, sans passer par des points. Le module
Curves la dessine, et affiche « Sampled (4097 values) » à la place du nombre de points ; il ne l'édite pas à la souris
(un clic le rappelle dans le journal). La commande « Actions › Convert to points (a sampled curve becomes editable) »
en fait une courbe ordinaire, éditable : 128 points au plus, reliés par des segments droits, qui suivent les valeurs au
plus près (une approximation). Undo annule la conversion.

```
// une forme d'onde : le fondamental et l'harmonique 3, 4096 valeurs
var n = 4096, a = malloc(n), i = 0;
loop(n, a[i] = sin(2 * $pi * i / (n - 1)) + sin(6 * $pi * i / (n - 1)) / 3; i += 1;);
var k = curve(`samples, "Impairs", a, `Wave);
mfree(a);                      // la courbe a gardé ses valeurs : le bloc peut être rendu
print(sprintf(0, "Impairs : courbe %d", k));
```

Le journal annonce chaque courbe : « Curves : curve 8 "Impairs" (Wave) : 4096 values (sampled, 117 points to edit
it) » (117 : le nombre de points qu'en garderait la conversion). Peu de valeurs suffisent pour une forme simple, et
`data` accepte les nombres négatifs :

```
curve(`samples, "Pics", data(0 1 0.3 0.8 0), `Env);       // 5 valeurs, des segments droits entre elles
curve(`samples, 12, data(0 -1 1 -0.5 0), `Wave);          // la courbe 12, par son numéro
```

### Des points et leurs courbures (mode points)

Le bloc contient de 2 à 128 points, chacun en trois nombres x y c, comme dans les blocs Curve des settings et dans le
module Curves :

- x, de 0 à 1, sans décroître : le premier point en x = 0, le dernier en x = 1 ; deux points de même x font un saut ;
- y, dans les bornes du type : de 0 à 1 pour `` `Env `` et `` `HEnv ``, de −1 à 1 pour les autres ;
- c, de −1 à 1, la courbure du segment qui part du point : 0 donne un segment droit, c > 0 un départ rapide qui
  ralentit, c < 0 un départ lent qui accélère ; la courbure du dernier point ne sert pas.

Tous les types sont admis. Les règles du type s'appliquent ensuite, comme dans le module Curves : le premier y d'une
`` `QWave `` ou d'une `` `HWave `` vaut 0, de même que le dernier y d'une `` `HWave ``. La courbe n'a ni point de
sustain ni périodicité (le module Curves ou un bloc Curve des settings les ajoutent) ; elle est aussitôt éditable à la
souris.

```
// des rebonds : chaque chute accélère (c < 0), chaque remontée ralentit (c > 0)
curve(`points, "Rebonds", data(
    0    1    -0.6
    0.3  0     0.6
    0.45 0.5  -0.6
    0.6  0     0.6
    0.7  0.25 -0.6
    0.8  0     0
    1    0     0
    ), `Env);

// une demi-enveloppe : une montée rapide ; la descente est son miroir
var p = array(0, 0, 0.6,   1, 1, 0);
curve(`points, "Bosse", p, `HEnv);
mfree(p);
```

### Des courbes faites par des fonctions

Une fonction étant une valeur (voir « Fonctions » et « Fonctions anonymes »), une fonction f(x), nommée ou anonyme,
peut fournir les valeurs ou les points d'une courbe :

```
// 4096 valeurs de f, de x = 0 à x = 1, dans la courbe c
function crvF(c, f, ty) local(n, a, i, r)
(
    n = 4096; a = malloc(n); i = 0;
    loop(n, a[i] = f(i / (n - 1)); i += 1;);
    r = curve(`samples, c, a, ty);
    mfree(a);
    r;
);

// n points de f (de 2 à 128), reliés par des segments droits : une courbe éditable
function crvP(c, f, n, ty) local(a, i, x, lo, r)
(
    lo = ((ty === `Env) || (ty === `HEnv)) ? 0 : -1;
    a = malloc(3 * n); i = 0;
    loop(n, x = i / (n - 1); a[3 * i] = x; a[3 * i + 1] = max(lo, min(1, f(x))); a[3 * i + 2] = 0; i += 1;);
    r = curve(`points, c, a, ty);
    mfree(a);
    r;
);

// une cloche : une attaque de 2 %, puis une chute exponentielle
crvF("Cloche", function (x) ( (x < 0.02) ? x / 0.02 : exp(-5 * (x - 0.02)) ), `Env);
// une gaussienne, centrée
crvF("Gauss", function (x) ( exp(-(x - 0.5) * (x - 0.5) / 0.0288) ), `Env);
// une dent de scie de 8 harmoniques
crvF("Scie8", function (x) local(s, k) (
        s = 0; k = 1;
        loop(8, s += sin(2 * $pi * k * x) / k; k += 1;);
        0.5 * s;
    ), `Wave);
// une saturation douce (tanh), 33 points éditables
crvP("Tanh3", function (x) local(u) ( u = 3 * (2 * x - 1); (exp(2 * u) - 1) / (exp(2 * u) + 1) ), 33, `Wave);
```

`crvP` ramène les y dans les bornes du type, que les points doivent respecter ; `crvF` n'en a pas besoin, `curve` le
fait pour les valeurs. Le fichier `CMGS-scripts/Algorithms/Courbes.mSL` contient ces deux fonctions et ces exemples :
déposé dans Espaces ou dans Interstys, il crée les courbes Impairs, Scie8, Cloche, Gauss, Tanh3 et Rebonds.

### Les erreurs

| Code | Cause |
|--------|------------------------------------------------------------------------------------------------------|
| 1657 | les arguments : leur nombre (3 ou 4), le mode (ni `` `samples `` ni `` `points ``), le type (le mode samples n'admet que `` `Env `` et `` `Wave ``), le numéro de la courbe (de 1 à 64) ou son nom (vide, trop long ou avec un guillemet) |
| 1658 | le bloc : `a` n'est pas un bloc, ou ne contient pas de 2 à 4096 nombres (mode samples), ou ses points ne suivent pas les règles ci-dessus (mode points) ; `malloc` a pu rendre 0, faute de mémoire |
| 1659 | un nom nouveau, mais aucune des 64 courbes n'est libre |

Une erreur arrête le processus (voir « Les erreurs d'un processus ») et ne change aucune courbe. Dans la console mSL,
`? 1658` donne l'explication détaillée de la dernière erreur de ce code.
