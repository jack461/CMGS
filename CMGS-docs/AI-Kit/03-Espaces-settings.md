# Espaces settings: the reference

Everything here is written inside `settings(data( ... ))`. Words are case-sensitive. A value out of its range is an
error, and the first error stops the reading: the blocks (`Space`, `Reverb`, `UserModule` ...) are not applied, but
the configuration declarations read before it (`conf`, `prop`, `pload`, `hppos` ...) stay done. **Use nothing that is
not in this file.**

Capacities: 128 input and 128 output channels (limited by the channels of the REAPER track), 16 projectors,
diffusions 1 ... 4095, banks and groups 1 ... 16, projector presets 0 ... 511, sources 1 ... 255, trajectories
1 ... 128, 4 views of each kind (Space A ... D, Reverb A ... D, Listener A ... D ...).

## 1. Configuration keywords

| Keyword | Meaning |
|---|---|
| `clear` | erases all definitions: diffusions, banks, presets, sources, loudspeakers (not the trajectories). Warn the user. |
| `conf n [ "name" ] [ dB v ] : i > j v, j v ... ; i > ... ;` | diffusion `n` (1 ... 4095); `diff` is a synonym; see below |
| `conf n : invert m ;` | the transpose of diffusion `m` (declared before) |
| `bank n` | bank 1 ... 16, followed by its groups (`scene n`: its former name, still accepted) |
| `group n  c1 c2 ... c16` | group 1 ... 16 of the current bank: 1 to 16 diffusion numbers (completed with 0) |
| `vol v` | initial Volume, -120 ... 0 dB |
| `vadj v` | initial volume adjustment, -20 ... +20 dB |
| `morpht t` | initial morphing time, 0.01 ... 60 s |
| `opmod m` | mode: 0 Off, 1 Manual, 2 ... 6 Random 1 ... 16, 7 Hyper Slider |
| `rdelay t` | delay of the random changes, 0.01 ... 900 s |
| `defaultconf n` | the diffusion used when a diffusion does not exist (1 by default) |
| `remove conf n`, `remove prop n` | removes a diffusion, a preset |
| `prop n "name" ( ... )` | projector preset `n` (0 ... 511), see section 2; the name is optional (31 characters) |
| `pload p n ;`, `pload p "name" ;` | loads preset `n` (or the preset of this name) into projector `p` (1 ... 16) |
| `psave p n "name" ;` | saves the present state of projector `p` as preset `n` (replaced if it exists); `psave p n ;` keeps the name of `n` (its color is kept too); `psave p "name" ;` uses the preset of this name, or the first free number |
| `pfreeze p On|Off ;` | freezes projector `p`: its morphing stops where it is, its random changes wait, the MetaSurface or Sound Brush that drives it is paused; `Off`: all goes on from there (the key `@` does it on the current projector) |
| `csave p n "name" ;` | saves the matrix of projector `p`, as heard now, as diffusion `n` (replaced if it exists), without its volume and its `indiff` / `outdiff`; `csave p n ;` keeps the name of `n`; `csave p "name" ;` uses the diffusion of this name, or a free number (the key `#` asks for them, for the current projector) |
| `hppos ... ;` | loudspeaker positions, see section 3 |
| `source n "name" : k < x y z, ... ;` | spatial source `n` (the name is optional), see section 4 |
| `source n : speakers [first last] ;` | a source made of the loudspeaker positions |
| `trajectory n [ "name" ] [closed|open] : x y z, x y z, ... ;` | trajectory `n` (1 ... 128) of the library; points -10 ... 10, at most 4096 |
| `pad n1 ... n16` | the 16 diffusions of the AKAI APCmini pad |
| `actions n : op args, op args + op args, ... ;` | action package for the APCmini (rarely needed) |
| `bgcolor c1 c2` | colours of the Live screen background (`0xRRGGBB`) |
| `end` | closes a run of `conf`, `bank`, `group` declarations (optional) |

**Numbers already used.** Defining a diffusion or a preset whose number is already used is an error (0202, 0223):
the user's project may hold them from a previous run. Write `remove conf n` and `remove prop n` before redefining them
(no error when the number is free), or start with `clear`. Sources, trajectories, groups and `hppos` positions are
simply replaced.

### Diffusions (`conf`)

`i > j1 v1, j2 v2 ;` : input channel `i` goes to output channels `j1`, `j2`... with volumes `v` (optional, 1 by default).

- A **negative** volume is in dB: `-6` is 0.501, `-20` is 0.1.
- `0` is silence.
- **Positive** volumes are normalized per input channel, to keep its power: each `v` becomes `sqrt(v / V)` with
  `V = max(1, sum of the v of this input)`. So `1 > 1, 5 ;` gives 0.707 on both outputs.
- `conf 12 "tutti" dB -6 : ...` : a name (40 characters max, shown in the menus) and a global volume (at most +20 dB).
- `conf 40 "silence" : ;` is silence. `conf 33 : 1 > 1 0 ;` is a null matrix (fades).
- The `:` after the number is optional; `:`, `>`, `,`, `;` are separators that make the text readable.

Examples: `conf 2 : 1 > 2 ; 2 > 1 ;` swaps left and right; `conf 8 : 1 > 1, 3, 5, 7 ; 2 > 2, 4, 6, 8 ;` spreads a
stereo over 8 loudspeakers (odd ones left); `conf 6 : 1 > 1, 3 -20, 5 -10 ; 2 > 2, 3 -20, 6 -10 ;` a stereo on a 5.1
without the subwoofer (channel 4).

Input/output diffusions of a projector (`indiff`, `outdiff`) are ordinary diffusions: `conf 201 : 5 > 1 ; 6 > 2 ;`
gives input channels 5 and 6 to the projector as its channels 1 and 2.

## 2. Projector presets (`prop`) and `pload`

```
prop 2 (default Active Manual morpht 10 sgi 1 1 1)
prop 12 "Nappe" (default Active Random4 morpht 20 rdelay 40 volume -6 sgi 1 2 1)
pload 1 2 ;  pload 2 "Nappe" ;
```

Inside the parentheses, any of (separated by spaces or commas):

| Declaration | Meaning |
|---|---|
| `default` | every characteristic gets its default value first (otherwise those not given stay unchanged) |
| `Off`, `Active`, `Mute`, `Solo` | the state after loading. **Only an Active (or Solo) projector sounds.** |
| `Manual`, `Random1`, `Random2`, `Random4`, `Random8`, `Random16`, `HyperSlider` | the mode |
| `morpht t` | morphing time, 0.01 ... 60 s |
| `rdelay t` | delay of random changes, 0.01 ... 900 s |
| `blur b` | blur, 0 ... 100 % |
| `hyper x`, `ambitus n`, `Linear`, `Circular`, `Infinite` | the Hyper Slider: its position (0 ... 1), its ambitus (2 ... 32), its mode |
| `volume v` | the volume of the projector in dB, -120 ... 0, or `Off` (silence) |
| `indiff n`, `outdiff n` | input / output diffusion (0: none; declared before the preset) |
| `space n` | the spatial source (0: none; `space Mono`: all channels in one point; a source declared before) |
| `sgi s g i` | bank, group and item of the diffusion loaded at once |
| `config n` | a diffusion loaded as it is, instead of that of `sgi` (declared before the preset); useful when it is in no group |
| `pad s g i` | first of the 16 diffusions on the APCmini pad |
| `color c` | colour 0 ... 15 on the control surface |

A **bank / group / item** points to a diffusion: `sgi 1 2 3` is the 3rd number of group 2 of bank 1. To load a
diffusion by `sgi`, declare it in a group: `bank 1 group 1 10 11 12`.

## 3. Loudspeaker positions (`hppos`)

```
hppos clear ;
hppos frame Metres size 8 6 3
   1 < 2 6 1.5,  2 < 6 6 1.5,  3 < 8 3 1.5,  4 < 6 0 1.5,
   5 < 2 0 1.5,  6 < 0 3 1.5 ;
```

- `h < x y z` : loudspeaker `h` (1 ... 128) at x (left to right), y (back to front), z (bottom to top).
- `frame a b` : the coordinates are in [a, b] on the three axes (`frame 0 1`, `frame -1 1`); `frame Metres` (or
  `Meters`) : in metres, in [0, X] x [0, Y] x [0, Z], with `size` required. Without `frame`: coordinates in [-5, 5].
- `size X Y Z` : the real dimensions of the room in metres (the spatial laws then use the real proportions).
- `Off` after a position: an inactive loudspeaker (ignored by spatial laws). `Sub`: a subwoofer (ignored by spatial
  laws; it receives the LFE points of the sources and, with the block `Bass`, the bass of the loudspeakers).
  `hppos 4 Off, 12 Off, 25 Sub ;` changes only the activation. `hppos clear ;` empties the layout first. Declarations add up otherwise.
- Coordinates must stay inside the frame (error 2426).
- Named layouts: `hppos "Studio" frame ... ;` defines a layout named Studio (64 at most); `hppos use "Studio" ;` makes it
  the layout in use, `hppos use 3 ;` the layout number 3 (its number in the module `Configurations`, view `Speakers`:
  the first free place when it was defined).
- Colors (a way to class the loudspeakers, shown in the 3D views): numbers in a palette of 16 colors (1 ... 16; 0: none).
  `hpcolor k` (a comma may follow) gives the color k to the loudspeakers that follow, until the next `hpcolor`; a number
  after the position (or after `On`, `Off`, `Sub`) gives a color to this loudspeaker only: `hppos hpcolor 8, 1 < 0 1 0,
  2 < 1 1 0, 3 < 1 0 0 11 ;` (1 and 2: color 8; 3: color 11). Without `hpcolor`, a loudspeaker declared again keeps its
  color; `clear` removes them. Errors 0266, 0267. A script reads or changes them: ``call(`hpcolor, n [, k])``,
  ``call(`palette, k [, 0xRRGGBB])`` (``call(`palette, 0)``: the palette of CMGS again).

## 4. Spatial sources (`source`)

```
source 3 : 1 < -0.8 0.5 0, 2 < 0.8 0.5 0 ;   // a stereo pair: channel 1 left, channel 2 right
source 250 : speakers ;                      // a source whose points are the loudspeakers
```

Source `n` (1 ... 255); point `k` (1 ... 128) receives channel `k` of the projector; x y z from -1 to 1. A point not
given stays at the centre. A name may follow the number (`source 206 "5.1" : ...`). `k < LFE` instead of the coordinates:
an LFE channel, sent to the loudspeakers marked `Sub` in `hppos` (silent without them). The file
`CMGS-data/Diffusions/Formats-standard.mSL` declares the usual formats as sources 201 ... 243 (2.0 ... 7.1, Atmos 5.1.2 ...
9.1.6, Auro 9.1 ... 13.1, 22.2, octophonies A, B, C). The projector gets its source from a preset (`space n`, `space Mono`) or from a `Space` block.

## 5. Blocks

Each block starts with its name and number or letter, then keys in any order, then `End`. Absent keys change nothing.

### Space n: the motion of spatial projector n (1 ... 16)

```
Space 1  mode Trajectory  space 3
    law DBAP  reach 1  level -3  rolloff 9
    A Circle  radius 0.8  anim On  speed 2  pace Path
End
```

| Key | Values |
|---|---|
| `mode` | `Trajectory` (the source follows the path), `Direct` (not spatial: the diffusion only), `Move` (fixed position, set by `at` or the mouse) |
| `attached` | `On`, `Off` (Trajectory: the source on its path, or detached) |
| `at x y z` | the position in Move or detached, -4 ... 4 (the room is -1 ... 1) |
| `space` | `n` (1 ... 255), `Mono` (all the channels on one point), `Stereo` (two points, the channels 1 and 2) or `None` |
| `law` | `Equal`, `Radius`, `DBAP` |
| `reach` | 0 ... 3 |
| `level` | -120 ... 12 dB |
| `rolloff` | DBAP slope, 1 ... 24 dB |
| `A` ... `H` *shape* | a trajectory: `None`, `Circle`, `Square`, `Star`, `Spiral`, `Central`, `Edit A` ... `Edit D`, `T1` ... `T128` |
| `place x y z s rx ry rz` | after a trajectory letter: its placement (x y z -4 ... 4, size 0.05 ... 10, angles -360 ... 360 degrees); after `path`: the whole path |
| `chain` | `AB`, `ABC`, ... `ABCDEFGH`, or `AA` (the loop of A) |
| `mix` | 0 ... 1: the place in the chain |
| `radius` | 0.05 ... 1.5: radius of Circle, Square, Star, Spiral |
| `glide t [On|Off]` | glide time 1 ... 300 s, then the Glide mode |
| `anim` | `On`, `Off` |
| `speed` | -240 ... 240 turns per minute |
| `pace` | `Path` (constant speed along the path) or `Points` (the same time between points) |
| `dyn` *curve* [*mode*] | `Linear`, `Quad`, `Cubic`, `Quartic`, `Quintic`, `Exp`, `Circle`, `Sine`, `Elastic`, `Bounce`, `Curve n`, `Curve "name"`; mode `In`, `Out`, `InOut`, `OutIn` |
| `frame` | `Absolute` or `Trajectory` (the front of the group follows the motion) |
| `spread` | 0 ... 1: spacing of the points of the source |
| `size` | 0.05 ... 10: size of the group of points |
| `yaw`, `pitch`, `roll` | rotations of the group, degrees |
| `limit` | `On`, `Off`: the source kept inside the room |
| `roomsize` | 1 ... 2, common to all projectors |

Errors 2524 (projector number), 2525 (value out of range), 2526 (unknown word), 2447, 2448 (trajectory).

### Reverb X: reverb A ... D (or 1 ... 4)

```
Reverb A  on On  preset Salle  return -6
    send 1 -12  dry 1 0
End
```

| Key | Values |
|---|---|
| `on` | `On`, `Off` |
| `preset` | `Salle`, `Cathedrale`, `Boite`, `Gel`, `Respire`, `Nuage`, `Spirale` (applied first, the other keys correct it) |
| `return` | dB, or `Off` |
| `channels` | 1 ... 128 |
| `nearest` | 1 ... 8 (Mesh) |
| `matrix` | `Householder`, `Hadamard`, `Ring`, `Mesh` |
| `loop` | `Decay`, `Freeze`, `Grow` |
| `tailmode` | `Normal`, `Gate`, `Swell` |
| `delays` | `Geometric`, `Linear`, `Harmonic`, `Equal`, `Random` |
| `decay damp hp predelay size early diffuse stages density bass dmin dmax lines diffusion wow rate spread glide time thresh seed` | numbers, in the ranges of the module's sliders (decay in s, damp and hp in Hz, predelay, dmin, dmax, time in ms) |
| `send p dB`, `dry p dB` | the send of projector `p` (1 ... 24) to this reverb, its dry level (common to all reverbs); dB or `Off` |
| `mod Decay|Damping|Size src [depth d] [law L] [uni On]`, `mod Send p src ...`, `mod Dry p src ...` | modulation inputs; `src` = `B1` ... `B64` (Meta-Blocks), `None`, `Off` |

Starting points: shared room = `preset Salle`, every projector `send p -12`, `dry p 0`; frozen space = `preset Gel`.
Caution: long decays, `Grow`, high returns can be very loud: keep a module Limiter on the outputs.

### Listener X: stereo listening point A ... D (headphones, a stereo mix-down)

```
Listener A  output Stereo  channel 9  mode Add  level -6
    at 4 3 1.6  yaw 0  pair ORTF
End
```

| Key | Values |
|---|---|
| `output` | `Off`, `Stereo` |
| `channel` | first output channel 1 ... 128, or `Auto` (Replace: channel 1; Add: the first channel after the loudspeakers). The channels must exist in the REAPER track; they may be beyond the Outputs of the module Global |
| `mode` | `Add`: the loudspeakers keep playing, the stereo is written on other channels (headphones or a recording **during** the diffusion); `Replace`: **all the outputs of Espaces are silenced**, the track plays only the listening point (to hear the room from elsewhere, without loudspeakers) |
| `level` | -60 ... 24 dB |
| `mute` | `On`, `Off` |
| `at x y z` | position in metres |
| `yaw`, `pitch`, `roll` | degrees (yaw, roll -180 ... 180, pitch -90 ... 90) |
| `pair` | `AB`, `XY`, `ORTF`, `NOS`, `Blumlein`, `MS`, `Mono` |
| `spacing`, `angle`, `directivity`, `width` | 0 ... 2 m, 0 ... 90 degrees, 0 ... 1, 0 ... 2 |
| `delays` | `Real`, `Aligned` |
| `gain` | `Distance`, `None` |
| `mindist` | 0.1 ... 5 m |
| `outside` | 0, 1, 2, 4 (rooms beyond the walls) |
| `room X Y Z` | room size, 0.5 ... 1000 m |

Errors 2520 ... 2522.

### Bass: the bass manager (the last stage before the output limiters)

```
Bass  on On  freq 80  order LR4  law Distance  sub 0  lfe 0  lfelp Off
End
```

The loudspeakers marked `Sub` in `hppos` (16 at most) are the subwoofers; each active loudspeaker is high-passed at
`freq`, its bass goes to the subwoofers (summed per subwoofer, then low-passed once: Linkwitz-Riley, flat sum); what the
subwoofer outputs already carry (LFE) is kept. Off by default; nothing done without `Sub`. One block, no letter.

| Key | Values |
|---|---|
| `on` | `On`, `Off` |
| `freq` | crossover 20 ... 400 Hz (80 usual) |
| `order` | `LR2` (12 dB/oct), `LR4` (24), `LR8` (48) |
| `law` | `Nearest` (the nearest subwoofer), `Distance` (all, 1/d, constant power; default), `All` (all, equally) |
| `sub` | gain of the bass sent to the subwoofers, -40 ... 20 dB |
| `lfe` | gain of what the subwoofer outputs already carry, -40 ... 20 dB (cinema LFE: +10) |
| `lfelp` | low-pass of the LFE: `Off`, or 20 ... 400 Hz (120 usual) |

Advise a separate Limiter module for the subwoofer outputs (the limiters are linked: a shared one pumps with the bass).
Errors 2527, 2528.

### Edit X: the point editors A ... D (paths, loudspeaker or source layouts drawn by hand)

```
Edit A  name "Etoile"  kind Trajectory  closed On  smooth On  free Off
    point 0.5 0 0  bend 0 0.1 0
    point 0 0.5 0
    point -0.5 0 0
End
```

`kind Speakers|Sources|Trajectory`; `closed`, `smooth`, `free` `On|Off`; `point x y z` in [-1, 1] (free On: [-10, 10]);
`bend dx dy dz` the curvature of the segment from this point. Given points replace all the points. A Space block uses
it as a trajectory shape: `A Edit A`. Errors 2486 ... 2491.

### Curve id: the curves library (1 ... 64, or a name)

```
Curve "Montee"  type Env  points 0 0 0  0.5 1 0  1 0 0
```

`name "text"`; `type Env|Wave|HEnv|QWave|HWave`; `periodic On|Off`; `sustain n|Off`; `points x y c ...` (2 ... 128
points, x 0 ... 1 not decreasing, y 0 ... 1 for envelopes or -1 ... 1, c the curvature -1 ... 1). Used by `dyn Curve`.

### MetaSurface n and SoundBrush n (1 ... 32): advanced

A **MetaSurface** places diffusions (zones) on a 2D surface; a brush moving on it (mouse or path) interpolates them
into a projector. A **Sound Brush** paints the matrix of a projector directly. Their blocks are long: give one only if
the user asks for it, copying the model of `05-Examples.md`, and tell them that the module views MetaSurface A ... D and
Sound Brush A ... D must be in Play to drive the projector.

MetaSurface keys: `name "t"`, `zone c x y [weight]` (diffusion c at x, y in 0 ... 1; weight 0.1 ... 10), `aspect`
(0.5 ... 4), `surface Rect|Disk`, `band`, `proj` (the projector), `spread`, `power`, `shape`, `stretch`, `offset`,
`rotation`, `angle`, `volume`, `latency`, `rule Fixed|Distance`, `attack`, `release`, `edge` (0 ... 1, or `Fade`,
`Full`), `brush Mouse|Path`, `duration`, `mode Once|Loop|Back|Reverse`, `speed Path|Points`, `radius`, `color
Orange|Magenta|Yellow|Green|Cyan|Blue|Contrast`, `A` ... `D` trajectory + `place x y turn size` + `flip None|X|Y|XY`,
`chain AB|ABC|ABCD`, `mix`, `glide t [On|Off]`, `dyn ...`, `modrot|modspeed|modmix Off|Curve id cycle Path|s depth d`.

SoundBrush keys: those of MetaSurface except `zone aspect surface band stretch rule edge`, plus `rows`, `cols` (`Auto`
or 1 ... 128), `law Raw|Power`, `width`, `height` (0 ... 128 cells), `inputs`, `outputs` (permutations of 1 ... 128),
`modspr|modpow|modvol|modoff`.

### Layout: the tabs and the modules shown (must be alone in its settings call)

```
settings(data(
Layout
    Tab 1  name "Diffusion"  panes 2  pane1 "Projector A" "Space A"  pane2 "System Log"
    Tab 2  name "Reverb"     panes 1  pane1 "Reverb A" "Limiter A"
    Current 1
));
```

| Key | Meaning |
|---|---|
| `Clear` | every tab emptied (no module, 1 pane, no name) |
| `Tabs n` | the count of tabs (1 ... 16; fewer: only empty tabs are removed, put `Clear` first) |
| `Tab n [name "x"] [panes p] [widths a b c d] [live On|Off] [pane1 "Module" ...] ... [pane4 "Module" ...]` | a tab (1 ... 16); `panes` 1 ... 4; `pane1` ... `pane4` list the modules of each pane from top to bottom, and replace all the panes of the tab; `live On` shows the Live screen. A number beyond the current count of tabs also creates the empty tabs in between: to add one tab right after the user's, ask how many they have (or have them run `Layout Dump`) |
| `Height "Module" h` | the height of a module (0: automatic) |
| `Current n` | the tab shown |
| `Dump` | writes the current layout in the log (useful to learn the user's layout) |

Module names come **only** from `04-Espaces-modules.md`. An unknown name is ignored with a message in the log.
Errors 1644 ... 1648.

### UserModule: a small custom control panel

```
settings(data(
UserModule "Projecteur 1"  power On
    pad    etat  cells "Actif|Muet|Solo|Arret"  bind Projector 1 status
    slider vol   bind Projector 1 volume  label "Volume"
    diffusion diff  bind Projector 1  init "1 > 1 ; 2 > 2"
End
));
```

Header keys: `short "text"` (8 characters), `script "file.mSL"` (a script run with the module), `columns n` (1 ... 16),
`remove`, `power [On|Off] [own]` (an On/Off button: Off puts its projectors Off, On gives their states back; with `own`, the button touches no projector: its script does the work through the event `` `power ``).
`menu Configurations`: a right click in the module (on its title or its diffusions; not on its pads, sliders, dials) opens a menu: **Load
a configuration** (its weights into the matrix of the module's first diffusion bound to a projector), **Save as new
configuration...** (the matrix saved under a number and / or a name asked: `120`, `Large`, `120 Large`), **Replace
configuration** (an existing configuration takes the weights of the matrix, its name kept). The module needs a
`diffusion ... bind Projector n` (error 0872); Espaces does it all, no script needed.
`show`: when the description is dropped (or run), the module opens in the current tab (unless already there); put
it in tutorials and examples, so that the user sees the module at once. `` umod(`show, "Module") `` does it from a script.

Elements, top to bottom, each `kind [name] ["text"] keys`; **names: 8 characters at most**, unique in the module:

| Element | Keys |
|---|---|
| `text name "text"` | a line of text |
| `pad name` | `cells "A|B|C"` (64 at most), `roles "..."`, `lines n`, `default n` (without `bind`: the cell lit at the start, from 0) |
| `slider name`, `dial name` | `label "..."`, `fmt "..."`, `min`, `max`, `default` |
| `value name "label"` | a value shown; `label`, `fmt`, `min`, `max`, `default` |
| `separator` | a line |
| `diffusion name` | a line where a diffusion is typed, and its matrix; `init "text"`, `conf n` or `conf "name"`; the weights as in `conf`: 1 by default, a negative one is in dB (`1 > 2 -6`) |
| `matrix name` | a matrix of values shown (not edited by the mouse): `rows n cols n` (1 ... 128), `min`, `max` (the color scale, 0 and 1 by default), `fmt "%.2f"`, `scale dB` (min -60, max 0); `bind Projector n` (no setting): the current weights of the projector (its gains 0 ... 1, moving during a morphing), the size of the track; matrices that follow each other are shown side by side, with square cells as large as the room allows (up to 5 characters) |
| `plan name` | the plan of the *Scène*: the room from above, up to 16 sounds placed with the mouse (one scene per Espaces; the module `Scène` is `CMGS-data/Scripts/Tools/Espaces/CMGS-Tool-ESP-Scene.mSL`: propose it to a beginner who wants to place sounds). `plan name levels`: with the height, when the speakers have several levels (version 2.0, `CMGS-Tool-ESP-Scene-2.0.mSL`) |
| `bind Sound n setting` | a sound of the *Scène* (`n` 1 ... 16; 0: the sound chosen on the plan): `level`, `width`, `reverb`, `decay`, `pass`, `height` (0 ... 100 %, from the lowest to the highest level of the speakers), `dome` (0, 1, for the whole scene: 1, the height follows the place, highest at the center), `inleft`, `inright` (its two input channels, 1 ...) (sliders, dials, values), `list`, `options`, `tools`, `snaps` (pads; `snaps`: the 16 snapshots of the scene, `umod(`set, module, element, k)` recalls the snapshot k, `-k` keeps the scene in it) |
| `bind Projector n setting` | binds the element to projector `n`: settings `status`, `mode`, `volume`, `morph`, `blur`, `delay`, `config` |

A pad bound to `status` has its cells in the order Active, Mute, Solo, Off (its value, read by `umod(`get ...)`:
0 Off, 1 Active, 2 Mute, 3 Solo). A pad bound to `mode` has its cells in the order Manual, Random 1, 2, 4, 8, 16,
Hyper Slider. The module is shown by the Studio menu
(sub-menu User) or by a Layout with its name.

Scripts drive a user module with `umod`:

| Call | Effect |
|---|---|
| `umod(`set, "Module", `elem, value)` | sets an element (a number; a text for a text element; a diffusion line for a diffusion) |
| `umod(`set, "Module", `pad, "A\|B\|C")` | names the cells of a pad again (`""`: those of its description); its value stays a number (the cell lit, -1 none) |
| `umod(`get, "Module", `elem)` | its value |
| `umod(`apply, "Module", `elem)` | a diffusion element: the line given by `set` applied |
| `umod(`on, "Module", `elem [, cell [, gesture]], f)` | the function `f(ev)` called at each interaction (`ev[`val]`, `ev[`cell]`, `ev[`gest]`) |
| `umod(`on, "Module", `channels, f)` | `f(ev)` called when the number of channels of the track changes (`ev[`val]` its outputs, `ev[`cell]` its inputs) |
| `umod(`handler, "Module", f)` | the function of all interactions without their own |
| `umod(`run, "Module")` | runs its script again |
| `umod(`power, "Module" [, on])` | reads (1 On, 0 Off) or sets its On/Off button |
| `umod(`show, "Module")` | opens the module in the current tab (1; 0: no room) |
| `umod(`menu, "Module", "A\|B\|C")` | a menu at the mouse (`#` greyed, `!` checked, `>`/`<` a sub-menu, empty item: a separator); the item chosen (1 ..., a greyed item counts, a sub-menu header does not), 0: none |
| `umod(`menu, "Module", "A\|B", `config [, c])` | the items, then the configurations of Espaces (`c` checked): a configuration chosen gives its number, the item `i` gives `-i`, 0: none |
| `umod(`get, "Module", `mat [, i, j])` | a matrix: a copy of its values (a new block, `m[(i - 1) * cols + j - 1]`), or the cell `i, j` (from 1) |
| `umod(`set, "Module", `mat, i, j, v)`, `umod(`set, "Module", `mat, m)` | writes a cell, or copies the block `m` (not for a projector: read only) |
| `umod(`size, "Module", `mat [, rows, cols])` | `array(rows, cols)`, or a new size |
| `umod(`bind, "Module", `mat, m, rows, cols)` | shows the block `m` of the script: the script writes `m`, the display follows |
| `umod(`bind, "Module", `mat, `Projector, n)`, `umod(`bind, "Module", `mat, 0)` | shows the current weights of projector `n`; back to its own source |
| `umod(`bind, "Module", `mat, `config, c)` | shows the gains of configuration `c` (as the projectors hear it; read only: `umod(`get ...)` reads them, for `call(`target ...)`) |
| `umod(`bind, "Module", `mat, `Projector, n, `config)` | shows the gains of the configuration that projector `n` uses (follows its changes) |
| `umod(`size, "Module", `mat, rows, cols)` on a matrix bound to a projector or a configuration | the part shown (from the first cell); a new `bind` gives back the size of the track |

Errors 0882 ... 0897, 0900 ... 0902, 0904.

The **Target mode** of a projector: a script writes the target matrix, Espaces goes to it sample by sample (as a morphing
between two configurations); the projector stays in manual mode and ignores the loads of configurations meanwhile.

| Call | Effect |
|---|---|
| `call(`target, n, m, rows, cols [, t])` | projector `n` goes to the gains of the block `m` (`m[(i - 1) * cols + j - 1]`: input `i` on output `j`, kept in 0 ... 1) in `t` seconds (by default its Morph; 0: at once) |
| `call(`target, n, 0)` | releases it: its configuration again, with its Morph |
| `call(`target, n)` | 1 if a script drives it |
| `call(`cpu [, k])` | the load of the audio of Espaces, a share of one core (mean over about 0.3 s ; `k` : 0 inputs, 1 projectors, 2 reverbs, 3 outputs, 4 `@block`, -1 the peak of the last second, 5 the step of the interpolations: 1, or 4 ... 128 samples when the audio is loaded) |

A projector driven by a MetaSurface or a Sound Brush refuses it (error 0903). A `matrix` element bound to the projector
shows its current weights moving toward the target (`Scripts/Tools/Espaces/CMGS-Tool-ESP-Morphing.mSL`).

**Rule: a user module whose interactions are handled by functions must name its script** (`script "file.mSL"`). The
description is saved with the project, but the functions given by `umod(`on ...)` and `umod(`handler ...)` are not:
when the project is opened again, the script is run again and gives them back. The script is the code of the module:
it registers the functions and may define the module too (the same script is not run twice). A module without `script`
that receives a function from a script file takes that file as its script by itself (a line in the log says so).
A module whose script is not found or not compiled shows it under its title (a clic runs it again).

Deleting a user module (`UserModule "name" remove End`, or Studio > Action > Remove a user module...) gives its
projectors back the state they had before it (configuration, mode, status, morphing); removing it from a tab does not.
