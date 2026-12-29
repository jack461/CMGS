# CMGS Tools : la liste d'essais d'un outil

À copier pour chaque outil, nouveau ou modifié (la méthode : `CMGS-aux/tools/md2odt/CMGS-Internals-ch-outils.md`).

Les sons
- [ ] un son mono : on l'entend sur tous les canaux
- [ ] un son stéréo ; un son de plus de deux canaux
- [ ] un son très court (moins d'une seconde) ; un son trop long pour la mémoire : l'outil le dit
- [ ] un fichier introuvable, ou qui n'est pas un son : un message en mots simples, l'outil reste utilisable

La piste
- [ ] 2, 8 et 64 canaux ; le nombre de canaux changé pendant le jeu

Le démarrage
- [ ] le script déposé deux fois : rien ne change, le son continue
- [ ] la version précédente, puis la nouvelle par-dessus : la correction agit, les réglages restent
- [ ] le projet enregistré, puis rouvert : le même son, le même écran

Le menu Action
- [ ] Save, Load, Reload ; un préset chargé pendant le jeu ; l'étoile
- [ ] Random à 5 % et à 95 %, plusieurs fois
- [ ] Reset defaults : tous les réglages reviennent, on l'entend, le son est gardé ; les pads qui sont des réglages ont un `default`
- [ ] Memory use à 2 % et à 50 %, puis Default
- [ ] Help : tout ce qu'il dit est vrai

Avec les autres
- [ ] trois outils ensemble ; le même son dans deux outils
- [ ] l'outil retiré (menu Action, Remove…), l'écran seul, puis déposé de nouveau ; puis l'écran et le son : son instance, ses ressources, sa mémoire sont rendues

Le silence
- [ ] l'outil sur Off, la réverbération éteinte, le VU-mètre effacé d'un clic : il reste à -60, sur tous les canaux
- [ ] de même après plusieurs On / Off, et après un changement du nombre de canaux, en jeu et à l'arrêt

Les extrêmes
- [ ] tous les réglages au minimum, puis au maximum : ni silence inexpliqué, ni explosion de niveau
