# Touches du clavier dans CMGS

*Fichier produit par `CMGS-aux/tools/keys_table.py` : ne pas le modifier à la main, relancer le script.*

Pour chaque plugin, les touches testées par le code `@gfx`, par niveau dans l'ordre où les niveaux voient la touche pendant une trame. « Modif. » : les modificateurs testés sur la même ligne (vide : non testés, la touche agit avec ou sans modificateur ; « none » : sans modificateur). L'action est le début du code exécuté. Les bibliothèques partagées (mSL_Dbg_Memory…) apparaissent dans chaque plugin qui les inclut.

## Conflits

### GamePlayer

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (19)

- `$` : commandes d'onglet (GamePlayer.jsfx-inc:18905), pas au-dessus de : Scripts / Settings
- `Backspace` : commandes d'onglet (GamePlayer.jsfx-inc:18930), pas au-dessus de : ?, GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), Scripts / Settings
- `Shift+Down` : largeur des colonnes (GamePlayer.jsfx-inc:27743), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (GamePlayer.jsfx-inc:27712), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (GamePlayer.jsfx-inc:27684), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:801), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (GamePlayer.jsfx-inc:27743), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:802), pas au-dessus de : ?
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Banks : `g`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Clips selection : `a` `c` `d` `e` `f` `g` `h` `i` `j` `k` `l` `m` `q` `r` `s` `t` `u` `v` `w` `x` `y` `z`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) : `f` `k` `r` `u`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de GUI : l'aperçu de la palette montré ou caché : `v`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de LED interactive : `x`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Play control : `a` `c` `g` `r` `s`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Scripts / Settings : `a` `c` `d` `e` `f` `g` `h` `i` `j` `k` `l` `m` `q` `r` `s` `t` `u` `w` `x` `z`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Units : `a` `c` `d` `e` `f` `g` `h` `i` `j` `k` `l` `m` `q` `r` `s` `t` `u` `v` `w` `z`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de log système / log utilisateur : `j` `k` `l` `m` `t` `v` `z`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de mémoire (débogueur) : `c` `g` `j` `k` `l` `m` `x`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de paramètres dynamiques : `a` `c` `f` `i` `m` `q` `r` `s` `t` `v` `x` `z`

### FilePlayer

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (14)

- `Shift+Down` : largeur des colonnes (mSL_Panes.jsfx-inc:947), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (mSL_Panes.jsfx-inc:916), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (mSL_Panes.jsfx-inc:888), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:801), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (mSL_Panes.jsfx-inc:947), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:802), pas au-dessus de : ?
- `c` : commandes système (mSL_System_Keys.jsfx-inc:28), pas au-dessus de : mémoire (débogueur)
- `g` : commandes système (mSL_System_Keys.jsfx-inc:24), pas au-dessus de : mémoire (débogueur)
- `k` : commandes système (mSL_System_Keys.jsfx-inc:25), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), log système, mémoire (débogueur)
- `l` : commandes système (mSL_System_Keys.jsfx-inc:29), pas au-dessus de : log système, mémoire (débogueur)
- `m` : commandes système (mSL_System_Keys.jsfx-inc:26), pas au-dessus de : log système, mémoire (débogueur)
- `r` : commandes système (mSL_System_Keys.jsfx-inc:30), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer)
- `s` : commandes système (mSL_System_Keys.jsfx-inc:37), pas au-dessus de : File Player Status
- `t` : commandes système (mSL_System_Keys.jsfx-inc:35), pas au-dessus de : log système

### ScriptMaster

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (13)

- `Shift+Down` : largeur des colonnes (mSL_Panes.jsfx-inc:947), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (mSL_Panes.jsfx-inc:916), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (mSL_Panes.jsfx-inc:888), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:801), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (mSL_Panes.jsfx-inc:947), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:802), pas au-dessus de : ?
- `c` : commandes système (mSL_System_Keys.jsfx-inc:28), pas au-dessus de : mémoire (débogueur)
- `g` : commandes système (mSL_System_Keys.jsfx-inc:24), pas au-dessus de : mémoire (débogueur)
- `k` : commandes système (mSL_System_Keys.jsfx-inc:25), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), log système, mémoire (débogueur)
- `l` : commandes système (mSL_System_Keys.jsfx-inc:29), pas au-dessus de : log système, mémoire (débogueur)
- `m` : commandes système (mSL_System_Keys.jsfx-inc:26), pas au-dessus de : log système, mémoire (débogueur)
- `r` : commandes système (mSL_System_Keys.jsfx-inc:30), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer)
- `t` : commandes système (mSL_System_Keys.jsfx-inc:35), pas au-dessus de : log système

### Espaces

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (14)

- `Shift+Down` : largeur des colonnes (mSL_Panes.jsfx-inc:947), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (mSL_Panes.jsfx-inc:916), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (mSL_Panes.jsfx-inc:888), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:801), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (mSL_Panes.jsfx-inc:947), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:802), pas au-dessus de : ?
- `a` : écran Live : commandes (Espaces.jsfx-inc:6196), pas au-dessus de : écran Live : boîte sous la souris
- `c` : commandes système (mSL_System_Keys.jsfx-inc:28), pas au-dessus de : mémoire (débogueur)
- `g` : commandes système (mSL_System_Keys.jsfx-inc:24), pas au-dessus de : mémoire (débogueur)
- `k` : commandes système (mSL_System_Keys.jsfx-inc:25), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), log système, mémoire (débogueur)
- `l` : commandes système (mSL_System_Keys.jsfx-inc:29), pas au-dessus de : log système, mémoire (débogueur)
- `m` : commandes système (mSL_System_Keys.jsfx-inc:26), pas au-dessus de : Edit A ... D (éditeurs de points), log système, mémoire (débogueur)
- `r` : commandes système (mSL_System_Keys.jsfx-inc:30), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer)
- `t` : commandes système (mSL_System_Keys.jsfx-inc:35), pas au-dessus de : Conf Editor (éditeur de configurations), log système

### Interstys

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (13)

- `Shift+Down` : largeur des colonnes (Interstys.jsfx-inc:29317), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (Interstys.jsfx-inc:29286), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (Interstys.jsfx-inc:29258), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:801), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (Interstys.jsfx-inc:29317), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:802), pas au-dessus de : ?
- `c` : commandes système (mSL_System_Keys.jsfx-inc:28), pas au-dessus de : mémoire (débogueur)
- `g` : commandes système (mSL_System_Keys.jsfx-inc:24), pas au-dessus de : mémoire (débogueur)
- `k` : commandes système (mSL_System_Keys.jsfx-inc:25), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), log système, mémoire (débogueur)
- `l` : commandes système (mSL_System_Keys.jsfx-inc:29), pas au-dessus de : log système, mémoire (débogueur)
- `m` : commandes système (mSL_System_Keys.jsfx-inc:26), pas au-dessus de : log système, mémoire (débogueur)
- `r` : commandes système (mSL_System_Keys.jsfx-inc:30), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer)
- `t` : commandes système (mSL_System_Keys.jsfx-inc:35), pas au-dessus de : log système

## Commandes des plugins : comparaison

Les commandes du plugin (do_Plugin_Keys : Tab, affichages) et les commandes système (do_System_Keys, communes à FilePlayer, ScriptMaster, Espaces et Interstys). Majuscules pour les affichages, minuscules pour les commandes. GamePlayer : ses commandes de concert sont au niveau de l'onglet, et ses raccourcis sont définis par l'utilisateur.

| Touche | FilePlayer | ScriptMaster | Espaces | Interstys |
|---|---|---|---|---|
| `c` | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; |
| `g` | gc_run(2); | gc_run(2); | gc_run(2); | gc_run(2); |
| `k` | mSL_kill_all_thread(); | mSL_kill_all_thread(); | mSL_kill_all_thread(); | mSL_kill_all_thread(); |
| `l` | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) /  | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) /  | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) /  | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) /  |
| `m` | mem_walk(0); mem_show(); | mem_walk(0); mem_show(); | mem_walk(0); mem_show(); | mem_walk(0); mem_show(); |
| `n` | mem_walk(8); mem_show(); | mem_walk(8); mem_show(); | mem_walk(8); mem_show(); | mem_walk(8); mem_show(); |
| `o` | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test =  | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test =  | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test =  | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test =  |
| `r` | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNon | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNon | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNon | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNon |
| `s` | mSL_run_test = 0; | mSL_run_test = 0; | mSL_run_test = 0; | mSL_run_test = 0; |
| `t` | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = |
| `Tab` | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui_jtab_step(uix_jG_menuscr, -1); 1 |
| `U` |  |  |  | gui_show_UI = gui_show_UI ? 0 : 1; |

## GamePlayer

Ordre : Cmd + - + = 0 (taille d'affichage) → module sous la souris (puis ses pads) → panneau → commandes d'onglet (do_Generic_Commands) → raccourcis de l'utilisateur (do_Plugin_Keys) → pad Studio, s'il est affiché (do_StudioPadKeyboard) ; pendant l'apprentissage d'un raccourci, la touche va d'abord à celui-ci.

| Touche | Modif. | Niveau | Module | Action | Source |
|---|---|---|---|---|---|
| `+` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `-` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK - 1); 1 | ui-lib-JJ-GUI.jsfx-inc:128 |
| `0` |  | début de trame | taille d'affichage (GM_Size_Keys) | (ui_jzoom_set(ui_jzoomDef); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:130 |
| `=` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `Backspace` |  | module | ? (jg_Def) | 40 | mSL_GUI.jsfx-inc:433 |
| `Tab` |  | module | ? (jg_Def) | 35 : (k === 12) ? 100 : (k === 13) ? 3 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:434 |
| `Enter` |  | module | ? (jg_Def) | 3 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:434 |
| `Esc` |  | module | ? (jg_Def) | 1 : (k === 28) ? 10 | mSL_GUI.jsfx-inc:436 |
| `Space` |  | module | ? (jg_Def) | ui_jg_mframeD : (k === 33) ? ui_jg_mradiusD : (k === 34) ? ui_jg_mthickD : (k === 35) ? ui_jg_mcolD | mSL_GUI.jsfx-inc:438 |
| `Enter` |  | module | ? (jg_EnumCur) | jg_Var() : jg_Get(k); ) | mSL_GUI.jsfx-inc:1434 |
| `Enter` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The variation (the cells of the pads)\|%sStd : filled with their color\|%sFaded : their col… | mSL_GUI.jsfx-inc:1449 |
| `Esc` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The tabs bar\|%sAs the style (Classic : shown ; Soft : when the mouse comes near the top)\|… | mSL_GUI.jsfx-inc:1470 |
| `Space` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The frame of the modules\|%sAuto : as the theme and the style (Soft : none)\|%sNone\|%sRect… | mSL_GUI.jsfx-inc:1466 |
| `Enter` |  | module | ? (jg_EnumN) | 4 : (k === 20) ? JG_NFAM : (k === 27) ? 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 … | mSL_GUI.jsfx-inc:1433 |
| `Esc` |  | module | ? (jg_EnumN) | 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1433 |
| `Space` |  | module | ? (jg_EnumN) | 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1433 |
| `Backspace` |  | module | ? (jg_FlName0) | "Futura" : (k === 9) ? "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Tab` |  | module | ? (jg_FlName0) | "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Enter` |  | module | ? (jg_FlName0) | "Baskerville" : (k === 14) ? "Courier New" : "Monaco"; | mSL_GUI.jsfx-inc:211 |
| `Backspace` |  | module | ? (jg_Get) | ui_jpad_fade : (k === 9) ? floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:375 |
| `Tab` |  | module | ? (jg_Get) | floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:375 |
| `Enter` |  | module | ? (jg_Get) | ui_jvariant | mSL_GUI.jsfx-inc:376 |
| `Esc` |  | module | ? (jg_Get) | ui_jg_tabs | mSL_GUI.jsfx-inc:380 |
| `Space` |  | module | ? (jg_Get) | ui_jg_mframe : (k === 33) ? ui_jg_mradius : (k === 34) ? ui_jg_mthick : (k === 35) ? ui_jg_mcol | mSL_GUI.jsfx-inc:382 |
| `Backspace` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|30\|40\|50\|60\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1482 |
| `Tab` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|25\|35\|50\|65\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1483 |
| `Backspace` |  | module | ? (jg_RoleName) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:464 |
| `Tab` |  | module | ? (jg_RoleName) | "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:464 |
| `Enter` |  | module | ? (jg_RoleName) | "Off" | mSL_GUI.jsfx-inc:465 |
| `Space` |  | module | ? (jg_RoleName) | "User 1" : (k === 33) ? "User 2" : (k === 34) ? "User 3" : (k === 35) ? "User 4" : (k === 36) ? "User 5" : (k … | mSL_GUI.jsfx-inc:466 |
| `Backspace` |  | module | ? (jg_RoleSym) | jg_kRInfo | mSL_GUI.jsfx-inc:457 |
| `Tab` |  | module | ? (jg_RoleSym) | jg_kREmpty : (k === 10) ? jg_kRAlert : (k === 11) ? jg_kRMute : (k === 12) ? jg_kRSolo : (k === 13) ? jg_kROff… | mSL_GUI.jsfx-inc:458 |
| `Enter` |  | module | ? (jg_RoleSym) | jg_kROff : -1; | mSL_GUI.jsfx-inc:458 |
| `Backspace` |  | module | ? (jg_Set) | ui_jpad_fade = max(0, min(80, v)) | mSL_GUI.jsfx-inc:396 |
| `Tab` |  | module | ? (jg_Set) | ui_jpad_selmix = max(0, min(80, v)) / 100 | mSL_GUI.jsfx-inc:397 |
| `Enter` |  | module | ? (jg_Set) | ui_jvariant = max(-1, min(3, v)) | mSL_GUI.jsfx-inc:401 |
| `Esc` |  | module | ? (jg_Set) | ui_jg_tabs = max(0, min(2, v)) | mSL_GUI.jsfx-inc:415 |
| `Space` |  | module | ? (jg_Set) | ui_jg_mframe = max(0, min(3, v)) | mSL_GUI.jsfx-inc:420 |
| `Backspace` |  | module | ? (jg_ThemeName) | "Dark Red" : (k === 9) ? "Light Amber" | mSL_GUI.jsfx-inc:524 |
| `Tab` |  | module | ? (jg_ThemeName) | "Light Amber" | mSL_GUI.jsfx-inc:524 |
| `Space` |  | module | ? (ui_jas_mtypes) | "\|<" : "\|"); (cur === k) ? strcat(#ui_jas_m, "!"); strcat(#ui_jas_m, ui_jas_cname(k, #ui_jas_t)); k += 1;) | mSL_ui_Pads.jsfx-inc:1028 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1580 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1580 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1527 |
| `Backspace` |  | module | ? (uix_jrole_name) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_ui_Pads.jsfx-inc:713 |
| `Tab` |  | module | ? (uix_jrole_name) | "Empty" : (k === 10) ? "Alert" | mSL_ui_Pads.jsfx-inc:713 |
| `Enter` |  | module | ? (uix_jrole_name) | "Off" : "Role"; | mSL_ui_Pads.jsfx-inc:714 |
| `g` |  | module | Banks (doBanksInteract) | GM_key_take('g'); | GamePlayer.jsfx-inc:23113 |
| `g` |  | module | Banks (doBanksInteract) | BnkGrpLock(); | GamePlayer.jsfx-inc:23114 |
| `Ctrl+C` |  | module | Clips selection (show_Clips_Selection) | i = curB; loop(100,  // ^C | GamePlayer.jsfx-inc:21791 |
| `Enter` |  | module | Clips selection (show_Clips_Selection) | GvPlayCl3 = cellAlt;  // Enter : play (not Space : play / stop in REAPER) | GamePlayer.jsfx-inc:21676 |
| `Enter` |  | module | Clips selection (show_Clips_Selection) | GvPlayCl3 = cellAlt;  // Enter : play (not Space : play / stop in REAPER) | GamePlayer.jsfx-inc:21726 |
| `Ctrl+Z` |  | module | Clips selection (show_Clips_Selection) | (gmem[clInfStart+xcell] < -10000) ? ( | GamePlayer.jsfx-inc:21799 |
| `!` |  | module | Clips selection (show_Clips_Selection) | gmem[clClAlias+xcell] = 0;  // remove the alias and clear the entry | GamePlayer.jsfx-inc:21693 |
| `%` |  | module | Clips selection (show_Clips_Selection) | showClNbrs = (showClNbrs - 1 + showStates) % showStates ; | GamePlayer.jsfx-inc:21759 |
| `+` |  | module | Clips selection (show_Clips_Selection) | (gmem[clInfStart+xcell] < -10000) ? (  // validate/unvalidate all entries | GamePlayer.jsfx-inc:21746 |
| `/` |  | module | Clips selection (show_Clips_Selection) | i = curB; loop(100,  // clear all entries | GamePlayer.jsfx-inc:21738 |
| `0..9` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 1 | GamePlayer.jsfx-inc:21680 |
| `0..9` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 0 - 9 | GamePlayer.jsfx-inc:21730 |
| `:` |  | module | Clips selection (show_Clips_Selection) | gmem[clInfStart+xcell] = 0;  // clear the entry | GamePlayer.jsfx-inc:21688 |
| `=` |  | module | Clips selection (show_Clips_Selection) | (gmem[clInfStart+xcell] < -10000) ? (  // (un)validate the entry | GamePlayer.jsfx-inc:21699 |
| `A..Z` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 10 - N | GamePlayer.jsfx-inc:21734 |
| `a..z` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 10 - N | GamePlayer.jsfx-inc:21684 |
| `0xA0` |  | module | Clips selection (show_Clips_Selection) | GvPlayCl3 = cellAlt;  // alt+' '  => play | GamePlayer.jsfx-inc:21770 |
| `Up` | none | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 1) % 10; | GamePlayer.jsfx-inc:21556 |
| `Up` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 100 - 10) % 100; | GamePlayer.jsfx-inc:21715 |
| `Up` |  | module | Clips selection (show_Clips_Selection) | showClNbrs = (showClNbrs + 1) % showStates ; | GamePlayer.jsfx-inc:21762 |
| `Up` |  | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 1) % 10; | GamePlayer.jsfx-inc:21783 |
| `Down` | none | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 10 - 1) % 10; | GamePlayer.jsfx-inc:21553 |
| `Down` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 10) % 100; | GamePlayer.jsfx-inc:21712 |
| `Down` |  | module | Clips selection (show_Clips_Selection) | showClNbrs = (showClNbrs - 1 + showStates) % showStates ; | GamePlayer.jsfx-inc:21759 |
| `Down` |  | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 10 - 1) % 10; | GamePlayer.jsfx-inc:21780 |
| `Home` | none | module | Clips selection (show_Clips_Selection) | slBankset = slGroupNum = 0; | GamePlayer.jsfx-inc:21559 |
| `Home` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB; | GamePlayer.jsfx-inc:21718 |
| `Left` | none | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 10 - 1) % 10; | GamePlayer.jsfx-inc:21550 |
| `Left` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 100 - 1) % 100; | GamePlayer.jsfx-inc:21709 |
| `Left` |  | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 10 - 1) % 10; | GamePlayer.jsfx-inc:21777 |
| `Right` | none | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 1) % 10; | GamePlayer.jsfx-inc:21547 |
| `Right` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 1) % 100; | GamePlayer.jsfx-inc:21706 |
| `Right` |  | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 1) % 10; | GamePlayer.jsfx-inc:21774 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2145 |
| `Up` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + readerCount - 8) % readerCount; | GamePlayer.jsfx-inc:20283 |
| `Down` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + 8) % readerCount; | GamePlayer.jsfx-inc:20277 |
| `Left` | none | module | Generator (show_Generator) | unitbkl[0] = (unitbkl[0] - 1 + 4) % 4; | GamePlayer.jsfx-inc:20269 |
| `Left` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + readerCount - 1) % readerCount; | GamePlayer.jsfx-inc:20280 |
| `Right` | none | module | Generator (show_Generator) | unitbkl[0] = (unitbkl[0] + 1) % 4; | GamePlayer.jsfx-inc:20266 |
| `Right` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + 1) % readerCount; | GamePlayer.jsfx-inc:20274 |
| `x` |  | module | LED interactive (show_jled) | led[ui_jled_status] = led[ui_jled_status] > 0.5 ? 0 : 1; | mSL_ui_Pads.jsfx-inc:118 |
| `*` |  | module | Play control (show_Play_Control) | // very slow stop all... | GamePlayer.jsfx-inc:26523 |
| `a` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypAnyClip | GamePlayer.jsfx-inc:26520 |
| `b` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypBank | GamePlayer.jsfx-inc:26519 |
| `c` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypClip | GamePlayer.jsfx-inc:26514 |
| `g` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypGroup | GamePlayer.jsfx-inc:26518 |
| `p` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypPartial | GamePlayer.jsfx-inc:26517 |
| `r` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypRange | GamePlayer.jsfx-inc:26516 |
| `s` |  | module | Play control (show_Play_Control) | GvPlayTyp = 0 | GamePlayer.jsfx-inc:26515 |
| `Left` |  | module | Play control (show_Play_Control) | GvPlayTyp = (GvPlayTyp + menuActModeCnt - 1) % menuActModeCnt | GamePlayer.jsfx-inc:26521 |
| `Right` |  | module | Play control (show_Play_Control) | GvPlayTyp = (GvPlayTyp + 1) % menuActModeCnt | GamePlayer.jsfx-inc:26522 |
| `Backspace` |  | module | Scripts / Settings (show_Scripts) | (v !== 0\|v) ? (  // backspace | GamePlayer.jsfx-inc:23654 |
| `$` |  | module | Scripts / Settings (show_Scripts) | ssnd = 1; | GamePlayer.jsfx-inc:23673 |
| `+` |  | module | Scripts / Settings (show_Scripts) | v = v + 1; | GamePlayer.jsfx-inc:23642 |
| `-` |  | module | Scripts / Settings (show_Scripts) | v = v + u - 1; | GamePlayer.jsfx-inc:23645 |
| `0..9` |  | module | Scripts / Settings (show_Scripts) | GM_key_take(zzch); | GamePlayer.jsfx-inc:23620 |
| `0..9` |  | module | Scripts / Settings (show_Scripts) | GM_key_take(zzch); | GamePlayer.jsfx-inc:23624 |
| `0..9` |  | module | Scripts / Settings (show_Scripts) | // goto marker "n" | GamePlayer.jsfx-inc:24731 |
| `=` |  | module | Scripts / Settings (show_Scripts) | v = v + 1; | GamePlayer.jsfx-inc:23642 |
| `A..F` |  | module | Scripts / Settings (show_Scripts) | GM_key_take(zzch); | GamePlayer.jsfx-inc:23632 |
| `X` |  | module | Scripts / Settings (show_Scripts) | padSettingC7fmt = padSettingC7fmt === 0; | GamePlayer.jsfx-inc:23639 |
| `Z` |  | module | Scripts / Settings (show_Scripts) | v = 0; | GamePlayer.jsfx-inc:23636 |
| `_` |  | module | Scripts / Settings (show_Scripts) | v = v + u - 1; | GamePlayer.jsfx-inc:23645 |
| `a..f` |  | module | Scripts / Settings (show_Scripts) | GM_key_take(zzch); | GamePlayer.jsfx-inc:23628 |
| `a` |  | module | Scripts / Settings (show_Scripts) | parSet(p_GvAutoMd, ! paramValues[p_GvAutoMd]); | GamePlayer.jsfx-inc:24673 |
| `e` |  | module | Scripts / Settings (show_Scripts) | playSkipSlnc = ! playSkipSlnc ; | GamePlayer.jsfx-inc:24728 |
| `g` |  | module | Scripts / Settings (show_Scripts) | recOptMarkReplay = ! recOptMarkReplay ; | GamePlayer.jsfx-inc:24693 |
| `h` |  | module | Scripts / Settings (show_Scripts) | setRModeStop(); | GamePlayer.jsfx-inc:24713 |
| `i` |  | module | Scripts / Settings (show_Scripts) | // invert read direction | GamePlayer.jsfx-inc:24696 |
| `j` |  | module | Scripts / Settings (show_Scripts) | playJmpLoop = ! playJmpLoop ; | GamePlayer.jsfx-inc:24687 |
| `k` |  | module | Scripts / Settings (show_Scripts) | playAndLock ? SchedAddTask(5, 2, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:24679 |
| `l` |  | module | Scripts / Settings (show_Scripts) | playRepeatMd = ! playRepeatMd ; | GamePlayer.jsfx-inc:24690 |
| `m` |  | module | Scripts / Settings (show_Scripts) | replayUnMute = ! replayUnMute; | GamePlayer.jsfx-inc:24717 |
| `o` |  | module | Scripts / Settings (show_Scripts) | recOptLockSnds = ! recOptLockSnds; | GamePlayer.jsfx-inc:24720 |
| `p` |  | module | Scripts / Settings (show_Scripts) | setPModeSwitch(); | GamePlayer.jsfx-inc:24666 |
| `q` |  | module | Scripts / Settings (show_Scripts) | playReeval = 1; | GamePlayer.jsfx-inc:24669 |
| `r` |  | module | Scripts / Settings (show_Scripts) | setRModeSwitch(); | GamePlayer.jsfx-inc:24676 |
| `s` |  | module | Scripts / Settings (show_Scripts) | playModeStep = ! playModeStep ; | GamePlayer.jsfx-inc:24706 |
| `t` |  | module | Scripts / Settings (show_Scripts) | recOptRecReplay = ! recOptRecReplay ; | GamePlayer.jsfx-inc:24710 |
| `u` |  | module | Scripts / Settings (show_Scripts) | playAndUnLock = ! playAndUnLock ; | GamePlayer.jsfx-inc:24683 |
| `w` |  | module | Scripts / Settings (show_Scripts) | // various play speed | GamePlayer.jsfx-inc:24701 |
| `x` |  | module | Scripts / Settings (show_Scripts) | padSettingC7fmt = padSettingC7fmt === 0; | GamePlayer.jsfx-inc:23639 |
| `z` |  | module | Scripts / Settings (show_Scripts) | v = 0; | GamePlayer.jsfx-inc:23636 |
| `z` |  | module | Scripts / Settings (show_Scripts) | parSet(p_GvAutoMd, 0); | GamePlayer.jsfx-inc:24723 |
| `Up` |  | module | Scripts / Settings (show_Scripts) | Settings_F_Sel = (Settings_F_Sel - 1 + FlagsCount) % FlagsCount; | GamePlayer.jsfx-inc:23670 |
| `Up` |  | module | Scripts / Settings (show_Scripts) | inc = (jmc === 0x00) ? 10 : (jmc === 0x04) ? 60 : (jmc === 0x10) ? 300 : (jmc === 0x14) ? 1800 : 0; | GamePlayer.jsfx-inc:24742 |
| `Down` |  | module | Scripts / Settings (show_Scripts) | Settings_F_Sel = (Settings_F_Sel + 1) % FlagsCount; | GamePlayer.jsfx-inc:23667 |
| `Down` |  | module | Scripts / Settings (show_Scripts) | inc = (jmc === 0x00) ? -10 : (jmc === 0x04) ? -60 : (jmc === 0x10) ? -300 : (jmc === 0x14) ? -1800 : 0; | GamePlayer.jsfx-inc:24745 |
| `Left` | none | module | Scripts / Settings (show_Scripts) | v = (padSettingC7fmt === 0) ? v << 4 : v * 10; | GamePlayer.jsfx-inc:23648 |
| `Left` |  | module | Scripts / Settings (show_Scripts) | inc = (jmc === 0x00) ? -1 : (jmc === 0x04) ? -0.1 : (jmc === 0x10) ? -0.01 : (jmc === 0x14) ? -0.001 : 0; | GamePlayer.jsfx-inc:24736 |
| `Right` | none | module | Scripts / Settings (show_Scripts) | v = (padSettingC7fmt === 0) ? v >> 4 : (v / 10); | GamePlayer.jsfx-inc:23651 |
| `Right` |  | module | Scripts / Settings (show_Scripts) | inc = (jmc === 0x00) ? 1 : (jmc === 0x04) ? 0.1 : (jmc === 0x10) ? 0.01 : (jmc === 0x14) ? 0.001 : 0; | GamePlayer.jsfx-inc:24739 |
| `+` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += 1; | GamePlayer.jsfx-inc:20649 |
| `-` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += MIDI_States_siz - 1; | GamePlayer.jsfx-inc:20652 |
| `0..9` |  | module | Sensors (show_Sensors) | GM_key_take(zzch); | GamePlayer.jsfx-inc:20655 |
| `2` |  | module | Sensors (show_Sensors) | setSensorSize(zzch) | GamePlayer.jsfx-inc:20712 |
| `3` |  | module | Sensors (show_Sensors) | setSensorSize(zzch) | GamePlayer.jsfx-inc:20712 |
| `=` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += MIDI_States_siz - 1; | GamePlayer.jsfx-inc:20652 |
| `_` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += 1; | GamePlayer.jsfx-inc:20649 |
| `!` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 2.5, 0, 0); | GamePlayer.jsfx-inc:22484 |
| `E` |  | module | Units (show_Units) | gmem[Un+RCB_State_Changed] \|= i_M_Rst; | GamePlayer.jsfx-inc:22459 |
| `E` |  | module | Units (show_Units) | gmem[Un+RCB_Cl_Flgs] = 1;  // also Lock entry (the key is already taken) | GamePlayer.jsfx-inc:22462 |
| `a` |  | module | Units (show_Units) | BplayerA[2] = rd; | GamePlayer.jsfx-inc:22443 |
| `b` |  | module | Units (show_Units) | BplayerB[2] = rd; | GamePlayer.jsfx-inc:22447 |
| `c` |  | module | Units (show_Units) | BplayerC[2] = rd; | GamePlayer.jsfx-inc:22451 |
| `d` |  | module | Units (show_Units) | BplayerD[2] = rd; | GamePlayer.jsfx-inc:22455 |
| `e` |  | module | Units (show_Units) | gmem[Un+RCB_State_Changed] \|= i_M_Rst; | GamePlayer.jsfx-inc:22459 |
| `f` |  | module | Units (show_Units) | SchedAddTask(5, 8, -1, -1, 1, 0, 0); | GamePlayer.jsfx-inc:22468 |
| `g` |  | module | Units (show_Units) | parSet(p_GvAutoMd, ! paramValues[p_GvAutoMd]); | GamePlayer.jsfx-inc:22440 |
| `h` |  | module | Units (show_Units) | SchedAddTask(5, 8, -1, -1, 0.20, 0, 0); | GamePlayer.jsfx-inc:22471 |
| `i` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 3.5, 0, 0); | GamePlayer.jsfx-inc:22487 |
| `j` |  | module | Units (show_Units) | Kbtp = cmdClMdBase + GvPlayTypGrLoop; | GamePlayer.jsfx-inc:22509 |
| `k` |  | module | Units (show_Units) | SchedAddTask(5, 7, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22474 |
| `l` |  | module | Units (show_Units) | SchedAddTask(5, 1\|ActFlg1, 1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22437 |
| `m` |  | module | Units (show_Units) | SchedAddTask(5, 6, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22419 |
| `n` |  | module | Units (show_Units) | lmode = ! lmode ; | GamePlayer.jsfx-inc:22490 |
| `o` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 5, 0, 0); | GamePlayer.jsfx-inc:22496 |
| `p` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 8, 0, 0); | GamePlayer.jsfx-inc:22499 |
| `q` |  | module | Units (show_Units) | qmode = ! qmode ; | GamePlayer.jsfx-inc:22493 |
| `r` |  | module | Units (show_Units) | SchedAddTask(5, 2, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22502 |
| `s` |  | module | Units (show_Units) | SchedAddTask(5, 5\|ActFlg1, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22423 |
| `t` |  | module | Units (show_Units) | SchedAddTask(5, 3, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22477 |
| `u` |  | module | Units (show_Units) | SchedAddTask(5, 1, 1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22434 |
| `v` |  | module | Units (show_Units) | gDispPlay = rd; | GamePlayer.jsfx-inc:22481 |
| `w` |  | module | Units (show_Units) | SchedAddTask(5, 2, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22506 |
| `z` |  | module | Units (show_Units) | SchedAddTask(5, 1\|ActFlg1, 3, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22431 |
| `Ctrl+C` |  | module | log système / log utilisateur (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | GamePlayer.jsfx-inc:20849 |
| `Enter` |  | module | log système / log utilisateur (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | GamePlayer.jsfx-inc:20829 |
| `1` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 1; | GamePlayer.jsfx-inc:20841 |
| `2` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 2; | GamePlayer.jsfx-inc:20842 |
| `3` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 3; | GamePlayer.jsfx-inc:20843 |
| `4` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 4; | GamePlayer.jsfx-inc:20844 |
| `5` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 5; | GamePlayer.jsfx-inc:20845 |
| `6` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 6; | GamePlayer.jsfx-inc:20846 |
| `7` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 7; | GamePlayer.jsfx-inc:20847 |
| `8` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 8; | GamePlayer.jsfx-inc:20848 |
| `P` |  | module | log système / log utilisateur (show_SysLog) | sysout(SysLogBox, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | GamePlayer.jsfx-inc:20851 |
| `j` |  | module | log système / log utilisateur (show_SysLog) | box[7] = (box[7]+1) % box[2]; | GamePlayer.jsfx-inc:20834 |
| `k` |  | module | log système / log utilisateur (show_SysLog) | box[7] = max(0, box[7]-1); | GamePlayer.jsfx-inc:20833 |
| `l` |  | module | log système / log utilisateur (show_SysLog) | box[6] = max(0, box[6]-1); | GamePlayer.jsfx-inc:20831 |
| `m` |  | module | log système / log utilisateur (show_SysLog) | box[6] = min(20, box[6]+1); | GamePlayer.jsfx-inc:20830 |
| `p` |  | module | log système / log utilisateur (show_SysLog) | sysout(SysLogBox); | GamePlayer.jsfx-inc:20850 |
| `t` |  | module | log système / log utilisateur (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | GamePlayer.jsfx-inc:20835 |
| `v` |  | module | log système / log utilisateur (show_SysLog) | ShowConfig(); | GamePlayer.jsfx-inc:20836 |
| `z` |  | module | log système / log utilisateur (show_SysLog) | box[7] = 0; | GamePlayer.jsfx-inc:20832 |
| `Up` |  | module | log système / log utilisateur (show_SysLog) | box[7] = max(0, box[7]-10); | GamePlayer.jsfx-inc:20837 |
| `Down` |  | module | log système / log utilisateur (show_SysLog) | box[7] = (box[7]+10) % box[2]; | GamePlayer.jsfx-inc:20838 |
| `Left` | none | module | log système / log utilisateur (show_SysLog) | box[7] = 0; | GamePlayer.jsfx-inc:20839 |
| `Right` | none | module | log système / log utilisateur (show_SysLog) | box[7] = (box[7]+100) % box[2]; | GamePlayer.jsfx-inc:20840 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1492 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1491 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1490 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1488 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1489 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1488 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:251 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:302 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:247 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:298 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[7] + knb * u_ms_y; | mSL_Dbg_Memory.jsfx-inc:257 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[16]; | mSL_Dbg_Memory.jsfx-inc:308 |
| `g` |  | module | mémoire (débogueur) (show_Memory) | membox[16] = memoryBoxAdd; | mSL_Dbg_Memory.jsfx-inc:311 |
| `j` |  | module | mémoire (débogueur) (show_Memory) | act = 3; | mSL_Dbg_Memory.jsfx-inc:266 |
| `k` |  | module | mémoire (débogueur) (show_Memory) | act = 4; | mSL_Dbg_Memory.jsfx-inc:269 |
| `l` |  | module | mémoire (débogueur) (show_Memory) | act = 2; | mSL_Dbg_Memory.jsfx-inc:263 |
| `m` |  | module | mémoire (débogueur) (show_Memory) | act = 1; | mSL_Dbg_Memory.jsfx-inc:260 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 4; | mSL_Dbg_Memory.jsfx-inc:254 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 8; | mSL_Dbg_Memory.jsfx-inc:305 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:223 |
| `Up` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 256; | mSL_Dbg_Memory.jsfx-inc:241 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:286 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:226 |
| `Down` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 256; | mSL_Dbg_Memory.jsfx-inc:244 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:289 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:229 |
| `Left` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 32; | mSL_Dbg_Memory.jsfx-inc:235 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:292 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:232 |
| `Right` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 32; | mSL_Dbg_Memory.jsfx-inc:238 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:295 |
| `+` |  | module | pad Studio (show_Studio_Play_Pad) | padStGFact += max(0.1, padStGFact * 0.1); | GamePlayer.jsfx-inc:26286 |
| `-` |  | module | pad Studio (show_Studio_Play_Pad) | padStGFact = max(0, padStGFact - padStGFact * 0.1); | GamePlayer.jsfx-inc:26289 |
| `=` |  | module | pad Studio (show_Studio_Play_Pad) | padStGFact = 2; | GamePlayer.jsfx-inc:26292 |
| `+` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell + 1)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:25118 |
| `+` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = (currCpMode + 1) % 3; | GamePlayer.jsfx-inc:25178 |
| `-` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell - 1 + padDynPrstSizT)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:25121 |
| `:` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell - 1 + padDynPrstSizT)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:25121 |
| `=` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell + 1)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:25118 |
| `=` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = (currCpMode + 1) % 3; | GamePlayer.jsfx-inc:25178 |
| `A` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 2, 0) | GamePlayer.jsfx-inc:24948 |
| `E` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 10, 0) | GamePlayer.jsfx-inc:24950 |
| `I` |  | module | paramètres dynamiques (show_Dyn_pars) | interType = 1; | GamePlayer.jsfx-inc:24954 |
| `R` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 25, 0) | GamePlayer.jsfx-inc:24951 |
| `T` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 50, 0) | GamePlayer.jsfx-inc:24952 |
| `X` |  | module | paramètres dynamiques (show_Dyn_pars) | interType = 2; | GamePlayer.jsfx-inc:24961 |
| `Y` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 75, 0) | GamePlayer.jsfx-inc:24953 |
| `Z` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 5, 0) | GamePlayer.jsfx-inc:24949 |
| `_` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell - 1 + padDynPrstSizT)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:25121 |
| `a` |  | module | paramètres dynamiques (show_Dyn_pars) | (currVal && (currDPars < 0)) ? (  // abend edit | GamePlayer.jsfx-inc:25160 |
| `a` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = 0; | GamePlayer.jsfx-inc:25169 |
| `c` |  | module | paramètres dynamiques (show_Dyn_pars) | // copy current currpad | GamePlayer.jsfx-inc:25093 |
| `c` |  | module | paramètres dynamiques (show_Dyn_pars) | // copy if valid | GamePlayer.jsfx-inc:25129 |
| `c` |  | module | paramètres dynamiques (show_Dyn_pars) | // copy to "65" | GamePlayer.jsfx-inc:25484 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs1, mSL_Dyn_Flg1_def); | GamePlayer.jsfx-inc:25186 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs2, mSL_Dyn_Flg2_def); | GamePlayer.jsfx-inc:25194 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_And_Mask = mSL_Dyn_Mask_def; | GamePlayer.jsfx-inc:25202 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_Or_Mask = mSL_Dyn_Mask_def; | GamePlayer.jsfx-inc:25210 |
| `i` |  | module | paramètres dynamiques (show_Dyn_pars) | (currVal && (currDPars < 0)) ? (  // install in clip and save right now | GamePlayer.jsfx-inc:25151 |
| `m` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = 2; | GamePlayer.jsfx-inc:25175 |
| `p` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  65; | GamePlayer.jsfx-inc:25106 |
| `p` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = 1; | GamePlayer.jsfx-inc:25172 |
| `q` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  66; | GamePlayer.jsfx-inc:25109 |
| `r` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  67; | GamePlayer.jsfx-inc:25112 |
| `s` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  68; | GamePlayer.jsfx-inc:25115 |
| `s` |  | module | paramètres dynamiques (show_Dyn_pars) | (currVal && (currDPars < 0)) ? (  // save right now | GamePlayer.jsfx-inc:25143 |
| `t` |  | module | paramètres dynamiques (show_Dyn_pars) | // alternate "show mode" | GamePlayer.jsfx-inc:25223 |
| `v` |  | module | paramètres dynamiques (show_Dyn_pars) | // paste to currpad | GamePlayer.jsfx-inc:25098 |
| `v` |  | module | paramètres dynamiques (show_Dyn_pars) | // paste to clip if valid | GamePlayer.jsfx-inc:25136 |
| `v` |  | module | paramètres dynamiques (show_Dyn_pars) | // paste "65" | GamePlayer.jsfx-inc:25492 |
| `x` |  | module | paramètres dynamiques (show_Dyn_pars) | // alternate "show mode" | GamePlayer.jsfx-inc:25215 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  0; | GamePlayer.jsfx-inc:25103 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs1, 0); | GamePlayer.jsfx-inc:25183 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs2, 0); | GamePlayer.jsfx-inc:25191 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_And_Mask = 0; | GamePlayer.jsfx-inc:25199 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_Or_Mask = 0; | GamePlayer.jsfx-inc:25207 |
| `Left` |  | module | paramètres dynamiques (show_Dyn_pars) | iKPar = (iKPar + paramDynCnt - 1) % paramDynCnt; | GamePlayer.jsfx-inc:25397 |
| `Right` |  | module | paramètres dynamiques (show_Dyn_pars) | iKPar = (iKPar + 1) % paramDynCnt; | GamePlayer.jsfx-inc:25398 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | GamePlayer.jsfx-inc:27743 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | GamePlayer.jsfx-inc:27743 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | GamePlayer.jsfx-inc:27712 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | GamePlayer.jsfx-inc:27684 |
| `Backspace` |  | onglet | commandes d'onglet (do_Generic_Commands) | flagStopOne += 1; | GamePlayer.jsfx-inc:18930 |
| `"` |  | onglet | commandes d'onglet (do_Generic_Commands) | parSet(p_GvAutoMd, 0); | GamePlayer.jsfx-inc:18925 |
| `#` |  | onglet | commandes d'onglet (do_Generic_Commands) | ui_GFXdoNow \|= 1; ui_GFXReason = 38; | GamePlayer.jsfx-inc:18891 |
| `$` |  | onglet | commandes d'onglet (do_Generic_Commands) | setRModeRec(); | GamePlayer.jsfx-inc:18905 |
| `&` |  | onglet | commandes d'onglet (do_Generic_Commands) | setPlayMark(-1, psKPlaying, recOptMarkReplay ? psKReplaying : 0, 0); | GamePlayer.jsfx-inc:18901 |
| `'` |  | onglet | commandes d'onglet (do_Generic_Commands) | setRModeSwitch(); | GamePlayer.jsfx-inc:18912 |
| `;` |  | onglet | commandes d'onglet (do_Generic_Commands) | DynParamsReset(); | GamePlayer.jsfx-inc:18909 |
| `<` |  | onglet | commandes d'onglet (do_Generic_Commands) | switchAuto(); ui_GFXdoNow \|= 1; ui_GFXReason = 38; | GamePlayer.jsfx-inc:18884 |
| `>` |  | onglet | commandes d'onglet (do_Generic_Commands) | ui_GFXdoNow \|= 1; parSet(p_GvAutoMd, 0); | GamePlayer.jsfx-inc:18887 |
| `@` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 11\|ActFlg1, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:18895 |
| `\|` |  | onglet | commandes d'onglet (do_Generic_Commands) | // '\|' : switch to previous tabulation | GamePlayer.jsfx-inc:18946 |
| `}` |  | onglet | commandes d'onglet (do_Generic_Commands) | // switch tabulations | GamePlayer.jsfx-inc:18954 |
| `~` |  | onglet | commandes d'onglet (do_Generic_Commands) | // '~' : switch to next tabulation | GamePlayer.jsfx-inc:18950 |
| `Del` |  | onglet | commandes d'onglet (do_Generic_Commands) | studPrefDispPanes = 1 + (studPrefDispPanes % 4) ; | GamePlayer.jsfx-inc:18933 |
| `0x80` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 1\|ActFlg1, 1, -1, -1, 0, 0);  // ù '☒' ou F17 | GamePlayer.jsfx-inc:18881 |
| `0x90` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 1\|ActFlg1, 1, -1, -1, 0, 0);  // ù '☒' ou F17 | GamePlayer.jsfx-inc:18881 |
| `à` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 11\|ActFlg1, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:18895 |
| `0xF9` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 1\|ActFlg1, 1, -1, -1, 0, 0);  // ù '☒' ou F17 | GamePlayer.jsfx-inc:18881 |
| `0x42A` |  | onglet | commandes d'onglet (do_Generic_Commands) | // '~' : switch to next tabulation | GamePlayer.jsfx-inc:18950 |
| `Del` |  | onglet | commandes d'onglet (do_Generic_Commands) | // clearCmd(); | GamePlayer.jsfx-inc:18876 |
| `End` |  | onglet | commandes d'onglet (do_Generic_Commands) | Kbtp = cmdClMdBase + GvPlayTypGrLoop; | GamePlayer.jsfx-inc:18922 |
| `F10` |  | onglet | commandes d'onglet (do_Generic_Commands) | // switch tabulations | GamePlayer.jsfx-inc:18954 |
| `F11` |  | onglet | commandes d'onglet (do_Generic_Commands) | uix_switch += 1; | GamePlayer.jsfx-inc:18938 |
| `F12` |  | onglet | commandes d'onglet (do_Generic_Commands) | studPrefDispPanes = 1 + (studPrefDispPanes % 4) ; | GamePlayer.jsfx-inc:18933 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:801 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:802 |
| `a` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 0 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26120 |
| `c` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispClip; | GamePlayer.jsfx-inc:26141 |
| `d` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 10 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26130 |
| `e` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 2 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26122 |
| `f` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 11 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26131 |
| `g` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 12 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26132 |
| `h` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 13 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26133 |
| `i` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 7 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26127 |
| `j` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 14 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26134 |
| `k` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 15 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26135 |
| `l` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispRng; | GamePlayer.jsfx-inc:26139 |
| `m` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispErr; | GamePlayer.jsfx-inc:26140 |
| `q` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 8 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26128 |
| `r` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 3 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26123 |
| `s` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 9 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26129 |
| `t` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 4 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26124 |
| `u` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 6 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26126 |
| `v` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispGrp; | GamePlayer.jsfx-inc:26137 |
| `w` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispPar; | GamePlayer.jsfx-inc:26136 |
| `x` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispGBk; | GamePlayer.jsfx-inc:26138 |
| `y` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 5 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26125 |
| `z` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 1 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26121 |

## FilePlayer

Ordre : Cmd + - + = 0 (taille d'affichage) → module sous la souris → panneau → commandes du plugin (do_Plugin_Keys) → commandes système (do_System_Keys).

| Touche | Modif. | Niveau | Module | Action | Source |
|---|---|---|---|---|---|
| `+` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `-` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK - 1); 1 | ui-lib-JJ-GUI.jsfx-inc:128 |
| `0` |  | début de trame | taille d'affichage (GM_Size_Keys) | (ui_jzoom_set(ui_jzoomDef); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:130 |
| `=` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `Backspace` |  | module | ? (jg_Def) | 40 | mSL_GUI.jsfx-inc:433 |
| `Tab` |  | module | ? (jg_Def) | 35 : (k === 12) ? 100 : (k === 13) ? 3 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:434 |
| `Enter` |  | module | ? (jg_Def) | 3 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:434 |
| `Esc` |  | module | ? (jg_Def) | 1 : (k === 28) ? 10 | mSL_GUI.jsfx-inc:436 |
| `Space` |  | module | ? (jg_Def) | ui_jg_mframeD : (k === 33) ? ui_jg_mradiusD : (k === 34) ? ui_jg_mthickD : (k === 35) ? ui_jg_mcolD | mSL_GUI.jsfx-inc:438 |
| `Enter` |  | module | ? (jg_EnumCur) | jg_Var() : jg_Get(k); ) | mSL_GUI.jsfx-inc:1434 |
| `Enter` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The variation (the cells of the pads)\|%sStd : filled with their color\|%sFaded : their col… | mSL_GUI.jsfx-inc:1449 |
| `Esc` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The tabs bar\|%sAs the style (Classic : shown ; Soft : when the mouse comes near the top)\|… | mSL_GUI.jsfx-inc:1470 |
| `Space` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The frame of the modules\|%sAuto : as the theme and the style (Soft : none)\|%sNone\|%sRect… | mSL_GUI.jsfx-inc:1466 |
| `Enter` |  | module | ? (jg_EnumN) | 4 : (k === 20) ? JG_NFAM : (k === 27) ? 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 … | mSL_GUI.jsfx-inc:1433 |
| `Esc` |  | module | ? (jg_EnumN) | 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1433 |
| `Space` |  | module | ? (jg_EnumN) | 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1433 |
| `Backspace` |  | module | ? (jg_FlName0) | "Futura" : (k === 9) ? "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Tab` |  | module | ? (jg_FlName0) | "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Enter` |  | module | ? (jg_FlName0) | "Baskerville" : (k === 14) ? "Courier New" : "Monaco"; | mSL_GUI.jsfx-inc:211 |
| `Backspace` |  | module | ? (jg_Get) | ui_jpad_fade : (k === 9) ? floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:375 |
| `Tab` |  | module | ? (jg_Get) | floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:375 |
| `Enter` |  | module | ? (jg_Get) | ui_jvariant | mSL_GUI.jsfx-inc:376 |
| `Esc` |  | module | ? (jg_Get) | ui_jg_tabs | mSL_GUI.jsfx-inc:380 |
| `Space` |  | module | ? (jg_Get) | ui_jg_mframe : (k === 33) ? ui_jg_mradius : (k === 34) ? ui_jg_mthick : (k === 35) ? ui_jg_mcol | mSL_GUI.jsfx-inc:382 |
| `Backspace` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|30\|40\|50\|60\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1482 |
| `Tab` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|25\|35\|50\|65\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1483 |
| `Backspace` |  | module | ? (jg_RoleName) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:464 |
| `Tab` |  | module | ? (jg_RoleName) | "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:464 |
| `Enter` |  | module | ? (jg_RoleName) | "Off" | mSL_GUI.jsfx-inc:465 |
| `Space` |  | module | ? (jg_RoleName) | "User 1" : (k === 33) ? "User 2" : (k === 34) ? "User 3" : (k === 35) ? "User 4" : (k === 36) ? "User 5" : (k … | mSL_GUI.jsfx-inc:466 |
| `Backspace` |  | module | ? (jg_RoleSym) | jg_kRInfo | mSL_GUI.jsfx-inc:457 |
| `Tab` |  | module | ? (jg_RoleSym) | jg_kREmpty : (k === 10) ? jg_kRAlert : (k === 11) ? jg_kRMute : (k === 12) ? jg_kRSolo : (k === 13) ? jg_kROff… | mSL_GUI.jsfx-inc:458 |
| `Enter` |  | module | ? (jg_RoleSym) | jg_kROff : -1; | mSL_GUI.jsfx-inc:458 |
| `Backspace` |  | module | ? (jg_Set) | ui_jpad_fade = max(0, min(80, v)) | mSL_GUI.jsfx-inc:396 |
| `Tab` |  | module | ? (jg_Set) | ui_jpad_selmix = max(0, min(80, v)) / 100 | mSL_GUI.jsfx-inc:397 |
| `Enter` |  | module | ? (jg_Set) | ui_jvariant = max(-1, min(3, v)) | mSL_GUI.jsfx-inc:401 |
| `Esc` |  | module | ? (jg_Set) | ui_jg_tabs = max(0, min(2, v)) | mSL_GUI.jsfx-inc:415 |
| `Space` |  | module | ? (jg_Set) | ui_jg_mframe = max(0, min(3, v)) | mSL_GUI.jsfx-inc:420 |
| `Backspace` |  | module | ? (jg_ThemeName) | "Dark Red" : (k === 9) ? "Light Amber" | mSL_GUI.jsfx-inc:524 |
| `Tab` |  | module | ? (jg_ThemeName) | "Light Amber" | mSL_GUI.jsfx-inc:524 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1580 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1580 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1527 |
| `+` |  | module | File Player Status (do_local_Control) | gfx_col_width = min(560, gfx_col_width + 10) ; | FilePlayer.jsfx-inc:7317 |
| `-` |  | module | File Player Status (do_local_Control) | gfx_col_width = max(260, gfx_col_width - 10) ; | FilePlayer.jsfx-inc:7318 |
| `=` |  | module | File Player Status (do_local_Control) | gfx_col_width = gfx_col_def_width ; | FilePlayer.jsfx-inc:7319 |
| `A` |  | module | File Player Status (do_local_Control) | info_config(0, 4, 5, 6, 7, 8, 1, 2, 3, 9, 10, 11); | FilePlayer.jsfx-inc:7315 |
| `Z` |  | module | File Player Status (do_local_Control) | info_config(0, 1, 2, 3); | FilePlayer.jsfx-inc:7316 |
| `a` |  | module | File Player Status (do_local_Control) | nbligMax = min(glIsizCnt, nbligMax+1) ; | FilePlayer.jsfx-inc:7320 |
| `s` |  | module | File Player Status (do_local_Control) | nbligMax = max(1, nbligMax-1); memset(glIsizTab, 0, glIsizCnt); | FilePlayer.jsfx-inc:7321 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2145 |
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | FilePlayer.jsfx-inc:7525 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | FilePlayer.jsfx-inc:7505 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | FilePlayer.jsfx-inc:7517 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | FilePlayer.jsfx-inc:7518 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | FilePlayer.jsfx-inc:7519 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | FilePlayer.jsfx-inc:7520 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | FilePlayer.jsfx-inc:7521 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | FilePlayer.jsfx-inc:7522 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | FilePlayer.jsfx-inc:7523 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | FilePlayer.jsfx-inc:7524 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | FilePlayer.jsfx-inc:7527 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | FilePlayer.jsfx-inc:7510 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | FilePlayer.jsfx-inc:7509 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | FilePlayer.jsfx-inc:7507 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | FilePlayer.jsfx-inc:7506 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | FilePlayer.jsfx-inc:7526 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | FilePlayer.jsfx-inc:7511 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | FilePlayer.jsfx-inc:7508 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | FilePlayer.jsfx-inc:7513 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | FilePlayer.jsfx-inc:7514 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | FilePlayer.jsfx-inc:7515 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | FilePlayer.jsfx-inc:7516 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1492 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1491 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1490 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1488 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1489 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1488 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:251 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:302 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:247 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:298 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[7] + knb * u_ms_y; | mSL_Dbg_Memory.jsfx-inc:257 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[16]; | mSL_Dbg_Memory.jsfx-inc:308 |
| `g` |  | module | mémoire (débogueur) (show_Memory) | membox[16] = memoryBoxAdd; | mSL_Dbg_Memory.jsfx-inc:311 |
| `j` |  | module | mémoire (débogueur) (show_Memory) | act = 3; | mSL_Dbg_Memory.jsfx-inc:266 |
| `k` |  | module | mémoire (débogueur) (show_Memory) | act = 4; | mSL_Dbg_Memory.jsfx-inc:269 |
| `l` |  | module | mémoire (débogueur) (show_Memory) | act = 2; | mSL_Dbg_Memory.jsfx-inc:263 |
| `m` |  | module | mémoire (débogueur) (show_Memory) | act = 1; | mSL_Dbg_Memory.jsfx-inc:260 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 4; | mSL_Dbg_Memory.jsfx-inc:254 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 8; | mSL_Dbg_Memory.jsfx-inc:305 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:223 |
| `Up` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 256; | mSL_Dbg_Memory.jsfx-inc:241 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:286 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:226 |
| `Down` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 256; | mSL_Dbg_Memory.jsfx-inc:244 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:289 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:229 |
| `Left` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 32; | mSL_Dbg_Memory.jsfx-inc:235 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:292 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:232 |
| `Right` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 32; | mSL_Dbg_Memory.jsfx-inc:238 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:295 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:947 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:947 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:916 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:888 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:801 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:802 |
| `c` |  | système | commandes système (do_System_Keys) | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_System_Keys.jsfx-inc:28 |
| `g` |  | système | commandes système (do_System_Keys) | gc_run(2); | mSL_System_Keys.jsfx-inc:24 |
| `k` |  | système | commandes système (do_System_Keys) | mSL_kill_all_thread(); | mSL_System_Keys.jsfx-inc:25 |
| `l` |  | système | commandes système (do_System_Keys) | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) / 10; | mSL_System_Keys.jsfx-inc:29 |
| `m` |  | système | commandes système (do_System_Keys) | mem_walk(0); mem_show(); | mSL_System_Keys.jsfx-inc:26 |
| `n` |  | système | commandes système (do_System_Keys) | mem_walk(8); mem_show(); | mSL_System_Keys.jsfx-inc:27 |
| `o` |  | système | commandes système (do_System_Keys) | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test = 1; mSL_run_max = 1); | mSL_System_Keys.jsfx-inc:36 |
| `r` |  | système | commandes système (do_System_Keys) | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNone) ? ( | mSL_System_Keys.jsfx-inc:30 |
| `s` |  | système | commandes système (do_System_Keys) | mSL_run_test = 0; | mSL_System_Keys.jsfx-inc:37 |
| `t` |  | système | commandes système (do_System_Keys) | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = 25; | mSL_System_Keys.jsfx-inc:35 |

## ScriptMaster

Ordre : Cmd + - + = 0 (taille d'affichage) → module sous la souris → panneau → commandes du plugin (do_Plugin_Keys) → commandes système (do_System_Keys).

| Touche | Modif. | Niveau | Module | Action | Source |
|---|---|---|---|---|---|
| `+` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `-` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK - 1); 1 | ui-lib-JJ-GUI.jsfx-inc:128 |
| `0` |  | début de trame | taille d'affichage (GM_Size_Keys) | (ui_jzoom_set(ui_jzoomDef); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:130 |
| `=` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `Backspace` |  | module | ? (jg_Def) | 40 | mSL_GUI.jsfx-inc:433 |
| `Tab` |  | module | ? (jg_Def) | 35 : (k === 12) ? 100 : (k === 13) ? 3 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:434 |
| `Enter` |  | module | ? (jg_Def) | 3 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:434 |
| `Esc` |  | module | ? (jg_Def) | 1 : (k === 28) ? 10 | mSL_GUI.jsfx-inc:436 |
| `Space` |  | module | ? (jg_Def) | ui_jg_mframeD : (k === 33) ? ui_jg_mradiusD : (k === 34) ? ui_jg_mthickD : (k === 35) ? ui_jg_mcolD | mSL_GUI.jsfx-inc:438 |
| `Enter` |  | module | ? (jg_EnumCur) | jg_Var() : jg_Get(k); ) | mSL_GUI.jsfx-inc:1434 |
| `Enter` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The variation (the cells of the pads)\|%sStd : filled with their color\|%sFaded : their col… | mSL_GUI.jsfx-inc:1449 |
| `Esc` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The tabs bar\|%sAs the style (Classic : shown ; Soft : when the mouse comes near the top)\|… | mSL_GUI.jsfx-inc:1470 |
| `Space` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The frame of the modules\|%sAuto : as the theme and the style (Soft : none)\|%sNone\|%sRect… | mSL_GUI.jsfx-inc:1466 |
| `Enter` |  | module | ? (jg_EnumN) | 4 : (k === 20) ? JG_NFAM : (k === 27) ? 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 … | mSL_GUI.jsfx-inc:1433 |
| `Esc` |  | module | ? (jg_EnumN) | 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1433 |
| `Space` |  | module | ? (jg_EnumN) | 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1433 |
| `Backspace` |  | module | ? (jg_FlName0) | "Futura" : (k === 9) ? "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Tab` |  | module | ? (jg_FlName0) | "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Enter` |  | module | ? (jg_FlName0) | "Baskerville" : (k === 14) ? "Courier New" : "Monaco"; | mSL_GUI.jsfx-inc:211 |
| `Backspace` |  | module | ? (jg_Get) | ui_jpad_fade : (k === 9) ? floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:375 |
| `Tab` |  | module | ? (jg_Get) | floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:375 |
| `Enter` |  | module | ? (jg_Get) | ui_jvariant | mSL_GUI.jsfx-inc:376 |
| `Esc` |  | module | ? (jg_Get) | ui_jg_tabs | mSL_GUI.jsfx-inc:380 |
| `Space` |  | module | ? (jg_Get) | ui_jg_mframe : (k === 33) ? ui_jg_mradius : (k === 34) ? ui_jg_mthick : (k === 35) ? ui_jg_mcol | mSL_GUI.jsfx-inc:382 |
| `Backspace` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|30\|40\|50\|60\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1482 |
| `Tab` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|25\|35\|50\|65\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1483 |
| `Backspace` |  | module | ? (jg_RoleName) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:464 |
| `Tab` |  | module | ? (jg_RoleName) | "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:464 |
| `Enter` |  | module | ? (jg_RoleName) | "Off" | mSL_GUI.jsfx-inc:465 |
| `Space` |  | module | ? (jg_RoleName) | "User 1" : (k === 33) ? "User 2" : (k === 34) ? "User 3" : (k === 35) ? "User 4" : (k === 36) ? "User 5" : (k … | mSL_GUI.jsfx-inc:466 |
| `Backspace` |  | module | ? (jg_RoleSym) | jg_kRInfo | mSL_GUI.jsfx-inc:457 |
| `Tab` |  | module | ? (jg_RoleSym) | jg_kREmpty : (k === 10) ? jg_kRAlert : (k === 11) ? jg_kRMute : (k === 12) ? jg_kRSolo : (k === 13) ? jg_kROff… | mSL_GUI.jsfx-inc:458 |
| `Enter` |  | module | ? (jg_RoleSym) | jg_kROff : -1; | mSL_GUI.jsfx-inc:458 |
| `Backspace` |  | module | ? (jg_Set) | ui_jpad_fade = max(0, min(80, v)) | mSL_GUI.jsfx-inc:396 |
| `Tab` |  | module | ? (jg_Set) | ui_jpad_selmix = max(0, min(80, v)) / 100 | mSL_GUI.jsfx-inc:397 |
| `Enter` |  | module | ? (jg_Set) | ui_jvariant = max(-1, min(3, v)) | mSL_GUI.jsfx-inc:401 |
| `Esc` |  | module | ? (jg_Set) | ui_jg_tabs = max(0, min(2, v)) | mSL_GUI.jsfx-inc:415 |
| `Space` |  | module | ? (jg_Set) | ui_jg_mframe = max(0, min(3, v)) | mSL_GUI.jsfx-inc:420 |
| `Backspace` |  | module | ? (jg_ThemeName) | "Dark Red" : (k === 9) ? "Light Amber" | mSL_GUI.jsfx-inc:524 |
| `Tab` |  | module | ? (jg_ThemeName) | "Light Amber" | mSL_GUI.jsfx-inc:524 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1580 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1580 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1527 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2145 |
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | ScriptMaster.jsfx-inc:2712 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | ScriptMaster.jsfx-inc:2692 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | ScriptMaster.jsfx-inc:2704 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | ScriptMaster.jsfx-inc:2705 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | ScriptMaster.jsfx-inc:2706 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | ScriptMaster.jsfx-inc:2707 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | ScriptMaster.jsfx-inc:2708 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | ScriptMaster.jsfx-inc:2709 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | ScriptMaster.jsfx-inc:2710 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | ScriptMaster.jsfx-inc:2711 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | ScriptMaster.jsfx-inc:2714 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | ScriptMaster.jsfx-inc:2697 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | ScriptMaster.jsfx-inc:2696 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | ScriptMaster.jsfx-inc:2694 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | ScriptMaster.jsfx-inc:2693 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | ScriptMaster.jsfx-inc:2713 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | ScriptMaster.jsfx-inc:2698 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | ScriptMaster.jsfx-inc:2695 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | ScriptMaster.jsfx-inc:2700 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | ScriptMaster.jsfx-inc:2701 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | ScriptMaster.jsfx-inc:2702 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | ScriptMaster.jsfx-inc:2703 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1492 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1491 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1490 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1488 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1489 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1488 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:251 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:302 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:247 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:298 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[7] + knb * u_ms_y; | mSL_Dbg_Memory.jsfx-inc:257 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[16]; | mSL_Dbg_Memory.jsfx-inc:308 |
| `g` |  | module | mémoire (débogueur) (show_Memory) | membox[16] = memoryBoxAdd; | mSL_Dbg_Memory.jsfx-inc:311 |
| `j` |  | module | mémoire (débogueur) (show_Memory) | act = 3; | mSL_Dbg_Memory.jsfx-inc:266 |
| `k` |  | module | mémoire (débogueur) (show_Memory) | act = 4; | mSL_Dbg_Memory.jsfx-inc:269 |
| `l` |  | module | mémoire (débogueur) (show_Memory) | act = 2; | mSL_Dbg_Memory.jsfx-inc:263 |
| `m` |  | module | mémoire (débogueur) (show_Memory) | act = 1; | mSL_Dbg_Memory.jsfx-inc:260 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 4; | mSL_Dbg_Memory.jsfx-inc:254 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 8; | mSL_Dbg_Memory.jsfx-inc:305 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:223 |
| `Up` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 256; | mSL_Dbg_Memory.jsfx-inc:241 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:286 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:226 |
| `Down` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 256; | mSL_Dbg_Memory.jsfx-inc:244 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:289 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:229 |
| `Left` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 32; | mSL_Dbg_Memory.jsfx-inc:235 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:292 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:232 |
| `Right` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 32; | mSL_Dbg_Memory.jsfx-inc:238 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:295 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:947 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:947 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:916 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:888 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:801 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:802 |
| `c` |  | système | commandes système (do_System_Keys) | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_System_Keys.jsfx-inc:28 |
| `g` |  | système | commandes système (do_System_Keys) | gc_run(2); | mSL_System_Keys.jsfx-inc:24 |
| `k` |  | système | commandes système (do_System_Keys) | mSL_kill_all_thread(); | mSL_System_Keys.jsfx-inc:25 |
| `l` |  | système | commandes système (do_System_Keys) | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) / 10; | mSL_System_Keys.jsfx-inc:29 |
| `m` |  | système | commandes système (do_System_Keys) | mem_walk(0); mem_show(); | mSL_System_Keys.jsfx-inc:26 |
| `n` |  | système | commandes système (do_System_Keys) | mem_walk(8); mem_show(); | mSL_System_Keys.jsfx-inc:27 |
| `o` |  | système | commandes système (do_System_Keys) | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test = 1; mSL_run_max = 1); | mSL_System_Keys.jsfx-inc:36 |
| `r` |  | système | commandes système (do_System_Keys) | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNone) ? ( | mSL_System_Keys.jsfx-inc:30 |
| `s` |  | système | commandes système (do_System_Keys) | mSL_run_test = 0; | mSL_System_Keys.jsfx-inc:37 |
| `t` |  | système | commandes système (do_System_Keys) | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = 25; | mSL_System_Keys.jsfx-inc:35 |

## Espaces

Ordre : Cmd + - + = 0 (taille d'affichage) → module sous la souris (écran Live : la boîte sous la souris) → panneau → écran Live (do_live_actions) → commandes du plugin (do_Plugin_Keys) → commandes système (do_System_Keys).

| Touche | Modif. | Niveau | Module | Action | Source |
|---|---|---|---|---|---|
| `+` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `-` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK - 1); 1 | ui-lib-JJ-GUI.jsfx-inc:128 |
| `0` |  | début de trame | taille d'affichage (GM_Size_Keys) | (ui_jzoom_set(ui_jzoomDef); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:130 |
| `=` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `Ctrl+C..Ctrl+E` |  | module | ? (ce_OpsDo) | ce_Normalize(k - 3) | Espaces-ConfEditor.jsfx-inc:1259 |
| `Backspace` |  | module | ? (jg_Def) | 40 | mSL_GUI.jsfx-inc:433 |
| `Tab` |  | module | ? (jg_Def) | 35 : (k === 12) ? 100 : (k === 13) ? 3 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:434 |
| `Enter` |  | module | ? (jg_Def) | 3 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:434 |
| `Esc` |  | module | ? (jg_Def) | 1 : (k === 28) ? 10 | mSL_GUI.jsfx-inc:436 |
| `Space` |  | module | ? (jg_Def) | ui_jg_mframeD : (k === 33) ? ui_jg_mradiusD : (k === 34) ? ui_jg_mthickD : (k === 35) ? ui_jg_mcolD | mSL_GUI.jsfx-inc:438 |
| `Enter` |  | module | ? (jg_EnumCur) | jg_Var() : jg_Get(k); ) | mSL_GUI.jsfx-inc:1434 |
| `Enter` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The variation (the cells of the pads)\|%sStd : filled with their color\|%sFaded : their col… | mSL_GUI.jsfx-inc:1449 |
| `Esc` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The tabs bar\|%sAs the style (Classic : shown ; Soft : when the mouse comes near the top)\|… | mSL_GUI.jsfx-inc:1470 |
| `Space` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The frame of the modules\|%sAuto : as the theme and the style (Soft : none)\|%sNone\|%sRect… | mSL_GUI.jsfx-inc:1466 |
| `Enter` |  | module | ? (jg_EnumN) | 4 : (k === 20) ? JG_NFAM : (k === 27) ? 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 … | mSL_GUI.jsfx-inc:1433 |
| `Esc` |  | module | ? (jg_EnumN) | 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1433 |
| `Space` |  | module | ? (jg_EnumN) | 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1433 |
| `Backspace` |  | module | ? (jg_FlName0) | "Futura" : (k === 9) ? "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Tab` |  | module | ? (jg_FlName0) | "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Enter` |  | module | ? (jg_FlName0) | "Baskerville" : (k === 14) ? "Courier New" : "Monaco"; | mSL_GUI.jsfx-inc:211 |
| `Backspace` |  | module | ? (jg_Get) | ui_jpad_fade : (k === 9) ? floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:375 |
| `Tab` |  | module | ? (jg_Get) | floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:375 |
| `Enter` |  | module | ? (jg_Get) | ui_jvariant | mSL_GUI.jsfx-inc:376 |
| `Esc` |  | module | ? (jg_Get) | ui_jg_tabs | mSL_GUI.jsfx-inc:380 |
| `Space` |  | module | ? (jg_Get) | ui_jg_mframe : (k === 33) ? ui_jg_mradius : (k === 34) ? ui_jg_mthick : (k === 35) ? ui_jg_mcol | mSL_GUI.jsfx-inc:382 |
| `Backspace` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|30\|40\|50\|60\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1482 |
| `Tab` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|25\|35\|50\|65\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1483 |
| `Backspace` |  | module | ? (jg_RoleName) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:464 |
| `Tab` |  | module | ? (jg_RoleName) | "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:464 |
| `Enter` |  | module | ? (jg_RoleName) | "Off" | mSL_GUI.jsfx-inc:465 |
| `Space` |  | module | ? (jg_RoleName) | "User 1" : (k === 33) ? "User 2" : (k === 34) ? "User 3" : (k === 35) ? "User 4" : (k === 36) ? "User 5" : (k … | mSL_GUI.jsfx-inc:466 |
| `Backspace` |  | module | ? (jg_RoleSym) | jg_kRInfo | mSL_GUI.jsfx-inc:457 |
| `Tab` |  | module | ? (jg_RoleSym) | jg_kREmpty : (k === 10) ? jg_kRAlert : (k === 11) ? jg_kRMute : (k === 12) ? jg_kRSolo : (k === 13) ? jg_kROff… | mSL_GUI.jsfx-inc:458 |
| `Enter` |  | module | ? (jg_RoleSym) | jg_kROff : -1; | mSL_GUI.jsfx-inc:458 |
| `Backspace` |  | module | ? (jg_Set) | ui_jpad_fade = max(0, min(80, v)) | mSL_GUI.jsfx-inc:396 |
| `Tab` |  | module | ? (jg_Set) | ui_jpad_selmix = max(0, min(80, v)) / 100 | mSL_GUI.jsfx-inc:397 |
| `Enter` |  | module | ? (jg_Set) | ui_jvariant = max(-1, min(3, v)) | mSL_GUI.jsfx-inc:401 |
| `Esc` |  | module | ? (jg_Set) | ui_jg_tabs = max(0, min(2, v)) | mSL_GUI.jsfx-inc:415 |
| `Space` |  | module | ? (jg_Set) | ui_jg_mframe = max(0, min(3, v)) | mSL_GUI.jsfx-inc:420 |
| `Backspace` |  | module | ? (jg_ThemeName) | "Dark Red" : (k === 9) ? "Light Amber" | mSL_GUI.jsfx-inc:524 |
| `Tab` |  | module | ? (jg_ThemeName) | "Light Amber" | mSL_GUI.jsfx-inc:524 |
| `Ctrl+C..Ctrl+F` |  | module | ? (ma_ECell) | // the cells of values (the rule Std : the drags, a value typed : ma_EDrag) : Cmd + Shift + left, the default … | Espaces-Algo.jsfx-inc:1021 |
| `Ctrl+C..Ctrl+F` |  | module | ? (ma_EDrag) | v = (k === 6) ? ma_Val(L, L[6]) : L[k]; | Espaces-Algo.jsfx-inc:746 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1580 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1580 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1527 |
| `Backspace` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_RRemove(); ui_GFXdoNow \|= 4;  // (2026-12-08 : Backspace, Remove from the ring) | Espaces-ConfEditor.jsfx-inc:2670 |
| `+` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Keep(); ce_Set(ce_row, ce_col, ce_Wt(ce_row, ce_col) + 1); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2667 |
| `-` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | (ce_Wt(ce_row, ce_col) > 0) ? (ce_Keep(); ce_Set(ce_row, ce_col, ce_Wt(ce_row, ce_col) - 1);); ui_GFXdoNow \|=… | Espaces-ConfEditor.jsfx-inc:2668 |
| `<` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_mode = !ce_mode; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2663 |
| `=` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Keep(); ce_Set(ce_row, ce_col, ce_Wt(ce_row, ce_col) + 1); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2667 |
| `>` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_pres = (ce_pres + 1) % 6; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2662 |
| `V` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_SetView3(s3d_ViewNext(ce_ViewK3(), -1)); ui_GFXdoNow \|= 4;  // (2026-12-03 : the previous view) | Espaces-ConfEditor.jsfx-inc:2661 |
| `a` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Level3(); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2659 |
| `a` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_mode = !ce_mode; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2663 |
| `e` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | (ce_Wt(ce_row, ce_col) > 0) ? (ce_Keep(); ce_Set(ce_row, ce_col, 0);); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2669 |
| `t` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_opt = ce_opt ~ ce_oTilt; ui_GFXdoNow \|= 4;  // (2026-12-08 : the matrix tilted) | Espaces-ConfEditor.jsfx-inc:2665 |
| `v` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_SetView3(s3d_ViewNext(ce_ViewK3(), 1)); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2660 |
| `v` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_opt = ce_opt ~ ce_oNo3D; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2664 |
| `z` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Undo(); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2666 |
| `Up` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 3 : GM_key_take('down') ? 4 : 0; | Espaces-ConfEditor.jsfx-inc:2673 |
| `Del` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | (ce_Wt(ce_row, ce_col) > 0) ? (ce_Keep(); ce_Set(ce_row, ce_col, 0);); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2669 |
| `Down` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 4 : 0; | Espaces-ConfEditor.jsfx-inc:2673 |
| `Left` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 1 : GM_key_take('rght') ? 2 : GM_key_take('up') ? 3 : GM_key_take('down') ? 4 : 0; | Espaces-ConfEditor.jsfx-inc:2673 |
| `Right` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 2 : GM_key_take('up') ? 3 : GM_key_take('down') ? 4 : 0; | Espaces-ConfEditor.jsfx-inc:2673 |
| `Ctrl+A` | Cmd | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | i = 0; loop(b[crv_fN], crv_selF[i] = 1; i += 1;); | mSL_Curves.jsfx-inc:1563 |
| `a` | Cmd | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | i = 0; loop(b[crv_fN], crv_selF[i] = 1; i += 1;); | mSL_Curves.jsfx-inc:1563 |
| `d` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_Dump(k) | mSL_Curves.jsfx-inc:1560 |
| `h` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_SetSus(b, k, -2) | mSL_Curves.jsfx-inc:1561 |
| `z` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_Undo(k); crv_SelClear(); ui_GFXdoNow \|= 4; | mSL_Curves.jsfx-inc:1562 |
| `Ctrl+A` | Cmd | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_SelOp(e, 0); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2927 |
| `Ctrl+E` | Cmd | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_SelOp(e, 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2928 |
| `Backspace` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_DelSelK(e); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2940 |
| `<` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | st[ed_sMode] = (st[ed_sMode] + 1) % 3; ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2934 |
| `>` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | st[ed_sGrid] = (st[ed_sGrid] + 1) % 6; ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2935 |
| `V` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | !st[ed_sLock] ? ed_GoView(e, s3d_ViewNext((st[ed_sView] >= 0) ? st[ed_sView] : 4, -1)); ui_GFXdoNow \|= 4;  //… | Espaces-Edit.jsfx-inc:2930 |
| `a` | Cmd | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_SelOp(e, 0); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2927 |
| `a` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Level(e); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2931 |
| `b` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, (cur <= 0) ? n - 1 : cur - 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2938 |
| `d` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | st[ed_sShow] = (st[ed_sShow] + 2) % 3; ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2937 |
| `e` | Cmd | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_SelOp(e, 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2928 |
| `f` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, (cur + 1) % n); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2939 |
| `m` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | st[ed_sMode] = 1; ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2932 |
| `p` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | st[ed_sMode] = 2; ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2933 |
| `v` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | !st[ed_sLock] ? ed_GoView(e, s3d_ViewNext((st[ed_sView] >= 0) ? st[ed_sView] : 4, 1)); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2929 |
| `z` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Undo(e); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2936 |
| `Up` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, 0); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2944 |
| `Del` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_DelSelK(e); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2940 |
| `Down` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, n - 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2945 |
| `Left` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, (cur <= 0) ? n - 1 : cur - 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2942 |
| `Right` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, (cur + 1) % n); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:2943 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2145 |
| `b` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_PadCell(v, 24, ui_jpad_ev_lmc) | Espaces-MetaSurface.jsfx-inc:3932 |
| `d` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | vw[ms_vPan] = !vw[ms_vPan]; ui_GFXdoNow \|= 4;  // (2026-12-01 : d the panels Power and Brush) | Espaces-MetaSurface.jsfx-inc:3935 |
| `e` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_RecToggle(v, e) | Espaces-MetaSurface.jsfx-inc:3924 |
| `h` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_PadCell(v, 15, ui_jpad_ev_lmc) | Espaces-MetaSurface.jsfx-inc:3931 |
| `j` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_OnOff(v, e, 1) | Espaces-MetaSurface.jsfx-inc:3933 |
| `p` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_PadCell(v, 22, ui_jpad_ev_lmc)  // (2026-12-01, the user : p the pause, as a left clic on the cell Pause) | Espaces-MetaSurface.jsfx-inc:3934 |
| `x` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | // (2026-12-01, the user) Edit -> Play by the key : the sound on at once (as j), unless it comes back by | Espaces-MetaSurface.jsfx-inc:3925 |
| `b` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | sb_PadCell(v, 24, ui_jpad_ev_lmc) | Espaces-SoundBrush.jsfx-inc:1384 |
| `d` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | vw[ms_vPanH] = !vw[ms_vPanH]; ui_GFXdoNow \|= 4;  // (2026-12-01 : d the panels Power and Brush) | Espaces-SoundBrush.jsfx-inc:1387 |
| `e` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | ms_RecToggle(v, e) | Espaces-SoundBrush.jsfx-inc:1377 |
| `h` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | sb_PadCell(v, 15, ui_jpad_ev_lmc) | Espaces-SoundBrush.jsfx-inc:1383 |
| `j` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | sb_OnOff(v, e, 1) | Espaces-SoundBrush.jsfx-inc:1385 |
| `p` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | sb_PadCell(v, 22, ui_jpad_ev_lmc)  // (2026-12-01, the user : p the pause, as a left clic on the cell Pause) | Espaces-SoundBrush.jsfx-inc:1386 |
| `x` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | // (2026-12-01, the user) Edit -> Play by the key : the brush down at once (as j : no silence) | Espaces-SoundBrush.jsfx-inc:1378 |
| `Backspace` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 4; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2047 |
| `<` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_MStep(1); ui_GFXdoNow \|= 4;  // (2026-12-07 : Path, Trajectory, Sources, Head) | Espaces-Space3D.jsfx-inc:2027 |
| `>` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_PresSet((s3d_PresCur() + 1) % 6); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2028 |
| `?` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_hlpSide = (sx_hlpSide + 1) % 3; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2048 |
| `E` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_LvSet(v, sx_LvMode(v) - 1); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2037 |
| `I` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 6; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2053 |
| `J` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 3; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2046 |
| `V` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_StepView(-1); ui_GFXdoNow \|= 4;  // (2026-12-03 : Shift + v, the previous view) | Espaces-Space3D.jsfx-inc:2033 |
| `X` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oTrjAll; ui_GFXdoNow \|= 4;  // (2026-12-07) | Espaces-Space3D.jsfx-inc:2030 |
| `Z` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_homeRq = 1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2041 |
| `a` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_level(); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2034 |
| `b` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_SelStep(-1); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2025 |
| `e` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_LvSet(v, sx_LvMode(v) + 1); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2036 |
| `f` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_SelStep(1); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2026 |
| `h` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_style = !s3d_style; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2024 |
| `i` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 5; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2052 |
| `j` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 2; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2045 |
| `p` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2044 |
| `v` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_StepView(1); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2032 |
| `w` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oClamp; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2031 |
| `x` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oTraj; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2029 |
| `z` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_xflat = !s3d_xflat; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2040 |
| `Up` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_pany -= 0.02 * h; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2056 |
| `End` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_ViewGo(s3d_camId, s3d_az, s3d_el, s3d_Dist3D, s3d_roll); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2059 |
| `Down` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_pany += 0.02 * h; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2057 |
| `Home` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx = s3d_pany = 0; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2058 |
| `Left` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx -= 0.02 * w; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2054 |
| `Right` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx += 0.02 * w; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2055 |
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | Espaces.jsfx-inc:6715 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | Espaces.jsfx-inc:6695 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | Espaces.jsfx-inc:6707 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | Espaces.jsfx-inc:6708 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | Espaces.jsfx-inc:6709 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | Espaces.jsfx-inc:6710 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | Espaces.jsfx-inc:6711 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | Espaces.jsfx-inc:6712 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | Espaces.jsfx-inc:6713 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | Espaces.jsfx-inc:6714 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | Espaces.jsfx-inc:6717 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | Espaces.jsfx-inc:6700 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | Espaces.jsfx-inc:6699 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | Espaces.jsfx-inc:6697 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | Espaces.jsfx-inc:6696 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | Espaces.jsfx-inc:6716 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | Espaces.jsfx-inc:6701 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | Espaces.jsfx-inc:6698 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | Espaces.jsfx-inc:6703 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | Espaces.jsfx-inc:6704 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | Espaces.jsfx-inc:6705 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | Espaces.jsfx-inc:6706 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1492 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1491 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1490 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1488 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1489 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1488 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:251 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:302 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:247 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:298 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[7] + knb * u_ms_y; | mSL_Dbg_Memory.jsfx-inc:257 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[16]; | mSL_Dbg_Memory.jsfx-inc:308 |
| `g` |  | module | mémoire (débogueur) (show_Memory) | membox[16] = memoryBoxAdd; | mSL_Dbg_Memory.jsfx-inc:311 |
| `j` |  | module | mémoire (débogueur) (show_Memory) | act = 3; | mSL_Dbg_Memory.jsfx-inc:266 |
| `k` |  | module | mémoire (débogueur) (show_Memory) | act = 4; | mSL_Dbg_Memory.jsfx-inc:269 |
| `l` |  | module | mémoire (débogueur) (show_Memory) | act = 2; | mSL_Dbg_Memory.jsfx-inc:263 |
| `m` |  | module | mémoire (débogueur) (show_Memory) | act = 1; | mSL_Dbg_Memory.jsfx-inc:260 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 4; | mSL_Dbg_Memory.jsfx-inc:254 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 8; | mSL_Dbg_Memory.jsfx-inc:305 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:223 |
| `Up` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 256; | mSL_Dbg_Memory.jsfx-inc:241 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:286 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:226 |
| `Down` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 256; | mSL_Dbg_Memory.jsfx-inc:244 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:289 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:229 |
| `Left` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 32; | mSL_Dbg_Memory.jsfx-inc:235 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:292 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:232 |
| `Right` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 32; | mSL_Dbg_Memory.jsfx-inc:238 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:295 |
| `$` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_opt = s3d_opt ~ s3d_oLevels; | Espaces.jsfx-inc:7155 |
| `%` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_opt = s3d_opt ~ s3d_oGains; | Espaces.jsfx-inc:7158 |
| `,` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_ViewStop(5); s3d_dist = min(12, s3d_dist * 1.02); | Espaces.jsfx-inc:7141 |
| `/` |  | module | écran Live : boîte sous la souris (mouse_hover) | sx_lbg = !sx_lbg; | Espaces.jsfx-inc:7161 |
| `:` |  | module | écran Live : boîte sous la souris (mouse_hover) | HP_Dr_updsize(mh_cur_box, max(10, floor(mh_cur_box[bx_sfact]  * 0.96))); | Espaces.jsfx-inc:7133 |
| `;` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_ViewStop(5); s3d_dist = max(1.8, s3d_dist * 0.98); | Espaces.jsfx-inc:7138 |
| `=` |  | module | écran Live : boîte sous la souris (mouse_hover) | HP_Dr_updsize(mh_cur_box, max(mh_cur_box[bx_sfact] + 1, ceil(mh_cur_box[bx_sfact]  * 1.04))); | Espaces.jsfx-inc:7130 |
| `>` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_PresSet((s3d_PresCur() + 1) % 6); | Espaces.jsfx-inc:7152 |
| `?` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_camId = 5; sx_SetView((sx_view + 1) % 4); | Espaces.jsfx-inc:7144 |
| `a` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_basis(); s3d_LevelStart(5); | Espaces.jsfx-inc:7148 |
| `Up` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_el += 0.05; | Espaces.jsfx-inc:7168 |
| `Down` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_el -= 0.05; | Espaces.jsfx-inc:7171 |
| `Home` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_camId = 5; sx_GoView(sx_view, s3d_Dist3D); | Espaces.jsfx-inc:7164 |
| `Left` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_az -= 0.05; | Espaces.jsfx-inc:7174 |
| `Right` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_az += 0.05; | Espaces.jsfx-inc:7177 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:947 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:947 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:916 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:888 |
| `-` |  | onglet | écran Live : commandes (do_live_actions) | check_graph = 1 - check_graph; | Espaces.jsfx-inc:6255 |
| `.` |  | onglet | écran Live : commandes (do_live_actions) | mk_display_box(1, "*", 1, -1, 180); | Espaces.jsfx-inc:6258 |
| `C` |  | onglet | écran Live : commandes (do_live_actions) | coloriterate = coloriterate ? 0: 1; | Espaces.jsfx-inc:6203 |
| `a` |  | onglet | écran Live : commandes (do_live_actions) | wrefresh = 1; | Espaces.jsfx-inc:6196 |
| `b` |  | onglet | écran Live : commandes (do_live_actions) | perform_action(7, 0, actpars); | Espaces.jsfx-inc:6234 |
| `c` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:6199 |
| `g` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:6191 |
| `i` |  | onglet | écran Live : commandes (do_live_actions) | HP_Box_Show(-1); | Espaces.jsfx-inc:6252 |
| `j` |  | onglet | écran Live : commandes (do_live_actions) | HP_ViewN = (HP_ViewN + 1) % 4; | Espaces.jsfx-inc:6247 |
| `k` |  | onglet | écran Live : commandes (do_live_actions) | statkeyd = statkeyd ? 0 : 1; | Espaces.jsfx-inc:6219 |
| `l` |  | onglet | écran Live : commandes (do_live_actions) | // Clear non permanent boxes | Espaces.jsfx-inc:6240 |
| `m` |  | onglet | écran Live : commandes (do_live_actions) | show_mouse = 1 - show_mouse; | Espaces.jsfx-inc:6212 |
| `p` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:6230 |
| `r` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = 1; | Espaces.jsfx-inc:6215 |
| `t` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:6222 |
| `u` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1;  // next tabulation (Tab, Shift + Tab : see do_Plugin_Keys) | Espaces.jsfx-inc:6226 |
| `v` |  | onglet | écran Live : commandes (do_live_actions) | show_used = 1 - show_used; | Espaces.jsfx-inc:6209 |
| `w` |  | onglet | écran Live : commandes (do_live_actions) | perform_action(8, 0, actpars); | Espaces.jsfx-inc:6244 |
| `x` |  | onglet | écran Live : commandes (do_live_actions) | wrefresh = 3; | Espaces.jsfx-inc:6206 |
| `z` |  | onglet | écran Live : commandes (do_live_actions) | perform_action(10, 0, actpars); | Espaces.jsfx-inc:6237 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:801 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:802 |
| `c` |  | système | commandes système (do_System_Keys) | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_System_Keys.jsfx-inc:28 |
| `g` |  | système | commandes système (do_System_Keys) | gc_run(2); | mSL_System_Keys.jsfx-inc:24 |
| `k` |  | système | commandes système (do_System_Keys) | mSL_kill_all_thread(); | mSL_System_Keys.jsfx-inc:25 |
| `l` |  | système | commandes système (do_System_Keys) | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) / 10; | mSL_System_Keys.jsfx-inc:29 |
| `m` |  | système | commandes système (do_System_Keys) | mem_walk(0); mem_show(); | mSL_System_Keys.jsfx-inc:26 |
| `n` |  | système | commandes système (do_System_Keys) | mem_walk(8); mem_show(); | mSL_System_Keys.jsfx-inc:27 |
| `o` |  | système | commandes système (do_System_Keys) | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test = 1; mSL_run_max = 1); | mSL_System_Keys.jsfx-inc:36 |
| `r` |  | système | commandes système (do_System_Keys) | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNone) ? ( | mSL_System_Keys.jsfx-inc:30 |
| `s` |  | système | commandes système (do_System_Keys) | mSL_run_test = 0; | mSL_System_Keys.jsfx-inc:37 |
| `t` |  | système | commandes système (do_System_Keys) | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = 25; | mSL_System_Keys.jsfx-inc:35 |

## Interstys

Ordre : Cmd + - + = 0 (taille d'affichage) → module sous la souris (puis ses pads) → panneau → commandes d'onglet (do_Generic_Commands) → commandes du plugin (do_Plugin_Keys) → commandes système (do_System_Keys).

| Touche | Modif. | Niveau | Module | Action | Source |
|---|---|---|---|---|---|
| `+` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `-` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK - 1); 1 | ui-lib-JJ-GUI.jsfx-inc:128 |
| `0` |  | début de trame | taille d'affichage (GM_Size_Keys) | (ui_jzoom_set(ui_jzoomDef); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:130 |
| `=` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `Backspace` |  | module | ? (jg_Def) | 40 | mSL_GUI.jsfx-inc:433 |
| `Tab` |  | module | ? (jg_Def) | 35 : (k === 12) ? 100 : (k === 13) ? 3 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:434 |
| `Enter` |  | module | ? (jg_Def) | 3 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:434 |
| `Esc` |  | module | ? (jg_Def) | 1 : (k === 28) ? 10 | mSL_GUI.jsfx-inc:436 |
| `Space` |  | module | ? (jg_Def) | ui_jg_mframeD : (k === 33) ? ui_jg_mradiusD : (k === 34) ? ui_jg_mthickD : (k === 35) ? ui_jg_mcolD | mSL_GUI.jsfx-inc:438 |
| `Enter` |  | module | ? (jg_EnumCur) | jg_Var() : jg_Get(k); ) | mSL_GUI.jsfx-inc:1434 |
| `Enter` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The variation (the cells of the pads)\|%sStd : filled with their color\|%sFaded : their col… | mSL_GUI.jsfx-inc:1449 |
| `Esc` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The tabs bar\|%sAs the style (Classic : shown ; Soft : when the mouse comes near the top)\|… | mSL_GUI.jsfx-inc:1470 |
| `Space` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The frame of the modules\|%sAuto : as the theme and the style (Soft : none)\|%sNone\|%sRect… | mSL_GUI.jsfx-inc:1466 |
| `Enter` |  | module | ? (jg_EnumN) | 4 : (k === 20) ? JG_NFAM : (k === 27) ? 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 … | mSL_GUI.jsfx-inc:1433 |
| `Esc` |  | module | ? (jg_EnumN) | 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1433 |
| `Space` |  | module | ? (jg_EnumN) | 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1433 |
| `Backspace` |  | module | ? (jg_FlName0) | "Futura" : (k === 9) ? "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Tab` |  | module | ? (jg_FlName0) | "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Enter` |  | module | ? (jg_FlName0) | "Baskerville" : (k === 14) ? "Courier New" : "Monaco"; | mSL_GUI.jsfx-inc:211 |
| `Backspace` |  | module | ? (jg_Get) | ui_jpad_fade : (k === 9) ? floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:375 |
| `Tab` |  | module | ? (jg_Get) | floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:375 |
| `Enter` |  | module | ? (jg_Get) | ui_jvariant | mSL_GUI.jsfx-inc:376 |
| `Esc` |  | module | ? (jg_Get) | ui_jg_tabs | mSL_GUI.jsfx-inc:380 |
| `Space` |  | module | ? (jg_Get) | ui_jg_mframe : (k === 33) ? ui_jg_mradius : (k === 34) ? ui_jg_mthick : (k === 35) ? ui_jg_mcol | mSL_GUI.jsfx-inc:382 |
| `Backspace` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|30\|40\|50\|60\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1482 |
| `Tab` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|25\|35\|50\|65\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1483 |
| `Backspace` |  | module | ? (jg_RoleName) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:464 |
| `Tab` |  | module | ? (jg_RoleName) | "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:464 |
| `Enter` |  | module | ? (jg_RoleName) | "Off" | mSL_GUI.jsfx-inc:465 |
| `Space` |  | module | ? (jg_RoleName) | "User 1" : (k === 33) ? "User 2" : (k === 34) ? "User 3" : (k === 35) ? "User 4" : (k === 36) ? "User 5" : (k … | mSL_GUI.jsfx-inc:466 |
| `Backspace` |  | module | ? (jg_RoleSym) | jg_kRInfo | mSL_GUI.jsfx-inc:457 |
| `Tab` |  | module | ? (jg_RoleSym) | jg_kREmpty : (k === 10) ? jg_kRAlert : (k === 11) ? jg_kRMute : (k === 12) ? jg_kRSolo : (k === 13) ? jg_kROff… | mSL_GUI.jsfx-inc:458 |
| `Enter` |  | module | ? (jg_RoleSym) | jg_kROff : -1; | mSL_GUI.jsfx-inc:458 |
| `Backspace` |  | module | ? (jg_Set) | ui_jpad_fade = max(0, min(80, v)) | mSL_GUI.jsfx-inc:396 |
| `Tab` |  | module | ? (jg_Set) | ui_jpad_selmix = max(0, min(80, v)) / 100 | mSL_GUI.jsfx-inc:397 |
| `Enter` |  | module | ? (jg_Set) | ui_jvariant = max(-1, min(3, v)) | mSL_GUI.jsfx-inc:401 |
| `Esc` |  | module | ? (jg_Set) | ui_jg_tabs = max(0, min(2, v)) | mSL_GUI.jsfx-inc:415 |
| `Space` |  | module | ? (jg_Set) | ui_jg_mframe = max(0, min(3, v)) | mSL_GUI.jsfx-inc:420 |
| `Backspace` |  | module | ? (jg_ThemeName) | "Dark Red" : (k === 9) ? "Light Amber" | mSL_GUI.jsfx-inc:524 |
| `Tab` |  | module | ? (jg_ThemeName) | "Light Amber" | mSL_GUI.jsfx-inc:524 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1580 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1580 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1527 |
| `Ctrl+A` | Cmd | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | i = 0; loop(b[crv_fN], crv_selF[i] = 1; i += 1;); | mSL_Curves.jsfx-inc:1563 |
| `a` | Cmd | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | i = 0; loop(b[crv_fN], crv_selF[i] = 1; i += 1;); | mSL_Curves.jsfx-inc:1563 |
| `d` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_Dump(k) | mSL_Curves.jsfx-inc:1560 |
| `h` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_SetSus(b, k, -2) | mSL_Curves.jsfx-inc:1561 |
| `z` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_Undo(k); crv_SelClear(); ui_GFXdoNow \|= 4; | mSL_Curves.jsfx-inc:1562 |
| `d` |  | module | Effect (show_Effect_Pad) | GM_Dump(fx, its_Efx_BlkSize, sprintf(#, "Effect %d", fxn+1)) | Interstys.jsfx-inc:24656 |
| `+` |  | module | Effect : hauteur du graphique (VU meter, Limiter) (its_FxGraph_Keys) | hp[0] = max(its_FxGraphHMin, min(its_FxGraphHMax, h + its_FxGraphHStep)); | Interstys.jsfx-inc:24567 |
| `-` |  | module | Effect : hauteur du graphique (VU meter, Limiter) (its_FxGraph_Keys) | hp[0] = max(its_FxGraphHMin, min(its_FxGraphHMax, min(h, hs) - its_FxGraphHStep)); | Interstys.jsfx-inc:24570 |
| `=` |  | module | Effect : hauteur du graphique (VU meter, Limiter) (its_FxGraph_Keys) | hp[0] = max(its_FxGraphHMin, min(its_FxGraphHMax, h + its_FxGraphHStep)); | Interstys.jsfx-inc:24567 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:697 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:698 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2145 |
| `d` |  | module | Line (show_Line_Pad) | GM_Dump(lcbl, its_Lin_BlkSize, sprintf(#, "Line %d", lnr+1)) | Interstys.jsfx-inc:22653 |
| `d` |  | module | Reader (show_Reader_Pad) | GM_Dump(rcbl, its_Rdr_BlkSize, sprintf(#, "Reader %d", rdr+1)) | Interstys.jsfx-inc:21612 |
| `e` |  | module | Reader (show_Reader_Pad) | RDBL[6] = (RDBL[6] + 1) % 3;  // 'e' (extent, étendue) : the length shown of the region, Full / 10 s / 1 s | Interstys.jsfx-inc:22276 |
| `i` |  | module | Reader (show_Reader_Pad) | RDBL[10] = RDBL[10] ~ its_WaveInter;  // (2026-12-08) 'i' : the interactive loop (its_WaveInter, its_wave_mous… | Interstys.jsfx-inc:22273 |
| `j` |  | module | Reader (show_Reader_Pad) | Rd_Set_Status(rdr, -1);  // 'j' (joue) : toggle run/pause state | Interstys.jsfx-inc:22270 |
| `d` |  | module | Writer (show_Writer_Pad) | GM_Dump(wcbl, its_Wrt_BlkSize, sprintf(#, "Writer %d", wrt+1)) | Interstys.jsfx-inc:25003 |
| `+` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | hp[0] = min(its_WaveHMax, h + its_WaveHStep); | Interstys.jsfx-inc:1703 |
| `-` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | hp[0] = max(its_WaveHMin, h - its_WaveHStep); | Interstys.jsfx-inc:1707 |
| `=` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | hp[0] = min(its_WaveHMax, h + its_WaveHStep); | Interstys.jsfx-inc:1703 |
| `v` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | fp[0] = fp[0] ~ its_WaveOver; | Interstys.jsfx-inc:1711 |
| `w` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | fp[0] = fp[0] ~ its_WaveHide; | Interstys.jsfx-inc:1700 |
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | Interstys.jsfx-inc:20369 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | Interstys.jsfx-inc:20349 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | Interstys.jsfx-inc:20361 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | Interstys.jsfx-inc:20362 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | Interstys.jsfx-inc:20363 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | Interstys.jsfx-inc:20364 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | Interstys.jsfx-inc:20365 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | Interstys.jsfx-inc:20366 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | Interstys.jsfx-inc:20367 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | Interstys.jsfx-inc:20368 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | Interstys.jsfx-inc:20371 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | Interstys.jsfx-inc:20354 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | Interstys.jsfx-inc:20353 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | Interstys.jsfx-inc:20351 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | Interstys.jsfx-inc:20350 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | Interstys.jsfx-inc:20370 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | Interstys.jsfx-inc:20355 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | Interstys.jsfx-inc:20352 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | Interstys.jsfx-inc:20357 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | Interstys.jsfx-inc:20358 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | Interstys.jsfx-inc:20359 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | Interstys.jsfx-inc:20360 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1492 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1491 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1490 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1488 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1489 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1488 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:251 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:302 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:247 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:298 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[7] + knb * u_ms_y; | mSL_Dbg_Memory.jsfx-inc:257 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[16]; | mSL_Dbg_Memory.jsfx-inc:308 |
| `g` |  | module | mémoire (débogueur) (show_Memory) | membox[16] = memoryBoxAdd; | mSL_Dbg_Memory.jsfx-inc:311 |
| `j` |  | module | mémoire (débogueur) (show_Memory) | act = 3; | mSL_Dbg_Memory.jsfx-inc:266 |
| `k` |  | module | mémoire (débogueur) (show_Memory) | act = 4; | mSL_Dbg_Memory.jsfx-inc:269 |
| `l` |  | module | mémoire (débogueur) (show_Memory) | act = 2; | mSL_Dbg_Memory.jsfx-inc:263 |
| `m` |  | module | mémoire (débogueur) (show_Memory) | act = 1; | mSL_Dbg_Memory.jsfx-inc:260 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 4; | mSL_Dbg_Memory.jsfx-inc:254 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 8; | mSL_Dbg_Memory.jsfx-inc:305 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:223 |
| `Up` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 256; | mSL_Dbg_Memory.jsfx-inc:241 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:286 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:226 |
| `Down` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 256; | mSL_Dbg_Memory.jsfx-inc:244 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:289 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:229 |
| `Left` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 32; | mSL_Dbg_Memory.jsfx-inc:235 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:292 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:232 |
| `Right` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 32; | mSL_Dbg_Memory.jsfx-inc:238 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:295 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | Interstys.jsfx-inc:29317 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | Interstys.jsfx-inc:29317 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | Interstys.jsfx-inc:29286 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | Interstys.jsfx-inc:29258 |
| `U` |  | plugin | commandes d'Interstys (do_Plugin_Keys) | gui_show_UI = gui_show_UI ? 0 : 1; | Interstys.jsfx-inc:19728 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:801 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:802 |
| `c` |  | système | commandes système (do_System_Keys) | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_System_Keys.jsfx-inc:28 |
| `g` |  | système | commandes système (do_System_Keys) | gc_run(2); | mSL_System_Keys.jsfx-inc:24 |
| `k` |  | système | commandes système (do_System_Keys) | mSL_kill_all_thread(); | mSL_System_Keys.jsfx-inc:25 |
| `l` |  | système | commandes système (do_System_Keys) | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) / 10; | mSL_System_Keys.jsfx-inc:29 |
| `m` |  | système | commandes système (do_System_Keys) | mem_walk(0); mem_show(); | mSL_System_Keys.jsfx-inc:26 |
| `n` |  | système | commandes système (do_System_Keys) | mem_walk(8); mem_show(); | mSL_System_Keys.jsfx-inc:27 |
| `o` |  | système | commandes système (do_System_Keys) | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test = 1; mSL_run_max = 1); | mSL_System_Keys.jsfx-inc:36 |
| `r` |  | système | commandes système (do_System_Keys) | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNone) ? ( | mSL_System_Keys.jsfx-inc:30 |
| `s` |  | système | commandes système (do_System_Keys) | mSL_run_test = 0; | mSL_System_Keys.jsfx-inc:37 |
| `t` |  | système | commandes système (do_System_Keys) | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = 25; | mSL_System_Keys.jsfx-inc:35 |

## Éditeurs de nombres

Appelés par les modules avec la touche qu'ils ont reçue (hors analyse des conflits).

| Fonction | Fichier | Touches |
|---|---|---|
| updtBNumber | Espaces.jsfx-inc | `0..9` `%` `z` `+` `=` `:` `/` `;` `.` `,` `?` `$` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` `Home` |
| updtBNumber | FilePlayer.jsfx-inc | `0..9` `%` `z` `+` `=` `:` `/` `;` `.` `,` `?` `$` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` `Home` |
| updtNumber | GamePlayer.jsfx-inc | `0..9` `%` `Home` `+` `=` `:` `/` `;` `.` `,` `?` `_` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` |
| updtBNumber | GamePlayer.jsfx-inc | `0..9` `%` `z` `+` `=` `:` `/` `-` `;` `.` `,` `?` `$` `_` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` `Home` |
| updClipNumber | GamePlayer.jsfx-inc | `0..9` `(` `)` `%` `Home` `+` `=` `:` `/` `-` `;` `,` `.` `?` `_` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` |
| updPlMdNumber | GamePlayer.jsfx-inc | `0..9` `%` `z` `Home` `+` `=` `:` `/` `-` `;` `.` `,` `?` `_` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` |
| updSpMdNumber | GamePlayer.jsfx-inc | `0..9` `%` `z` `Home` `+` `=` `:` `/` `-` `_` `n` `p` `b` `Right` `Left` `,` `;` `?` `.` `Down` `Up` `PgDn` `PgUp` |
| updGrBkNumber | GamePlayer.jsfx-inc | `0..9` `%` `Home` `+` `=` `:` `/` `-` `_` `Down` `Up` `n` `p` `b` `Right` `Left` |
| updGroupNumber | GamePlayer.jsfx-inc | `0..9` `%` `Home` `+` `=` `:` `/` `-` `Down` `PgDn` `Up` `PgUp` `n` `p` `b` `Right` `Left` |
| updGroupBnkNumber | GamePlayer.jsfx-inc | `n` `+` `=` `p` `:` `/` `-` `Right` `Left` `Up` `PgUp` `Down` `PgDn` |
| updPartNumber | GamePlayer.jsfx-inc | `0..9` `%` `Home` `+` `=` `_` `:` `/` `-` `Up` `PgUp` `Down` `PgDn` `n` `p` `b` `Right` `Left` |
| updStudPadKey | GamePlayer.jsfx-inc | `'` `(` `)` `>` `,` |
| updHPSel | GamePlayer.jsfx-inc | `0..9` `%` `+` `=` `:` `/` `d` `m` `.` `?` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` `Home` |
| updtBNumber | ScriptMaster_Utilities.jsfx-inc | `0..9` `%` `z` `+` `=` `:` `/` `;` `.` `,` `?` `$` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` `Home` |
| mcon_Key | mSL_Console.jsfx-inc | `Backspace` `Del` `Left` `Right` `Home` `End` `Up` `Down` `Enter` `Ctrl+V` `Ctrl+E` `Ctrl+C` `Esc` |
