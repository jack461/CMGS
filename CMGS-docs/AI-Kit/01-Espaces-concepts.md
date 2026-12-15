# Espaces: the concepts

## The plugin in REAPER

Espaces is a JSFX effect placed on a REAPER track. It reads the channels of that track (up to 128) and writes the
channels of the same track (up to 128), which go to the loudspeakers. The user sets the number of channels of the
track (Routing button of the track) and sends the sounds to it (child tracks, or items on the track). Espaces only
sees the channels that exist on its track: with 8 loudspeakers, the track needs at least 8 channels.

The window is made of **tabs**; each tab has 1 to 4 **panes**; each pane shows a column of **modules** (Projector A,
Space A, Reverb A, ...). Shift + right clic in the window opens the Studio menu, whose sub-menu *Modules* adds a
module to a pane. A script can build the whole layout (`Layout`, see `03-Espaces-settings.md`).

## Diffusion (conf)

A **diffusion** is a matrix N inputs x P outputs: the gain of each input channel on each output channel. It is written
by its non-zero coefficients:

    conf 10 : 1 > 1 ; 2 > 2 ;            // input 1 to output 1, input 2 to output 2
    conf 11 : 1 > 1, 3 0.3 ; 2 > 2, 4 0.3 ;

`i > j1 v1, j2 v2 ;` sends input i to the outputs j1, j2 with the volumes v1, v2 (1 by default). Volumes: a negative
value is in dB (-6 is 0.5012), 0 is silence, positive values are normalized per input (constant power: `1 > 1, 5`
gives 0.707 on each). Numbers 1 ... 4095; up to 4095 diffusions in a project. An optional name and global level:
`conf 12 "tutti" dB -6 : ...`.

## Scenes, groups, items

Diffusions are arranged in 16 **scenes** of 16 **groups** of 16 **items**: an item holds a diffusion number. Choosing
a scene, a group and an item chooses a diffusion. An undefined number N followed by defined N+1 ... N+p is a *virtual
diffusion*: choosing it picks one of them at random.

## Projector

A **projector** applies a diffusion to the channels: up to 16 projectors run at once, their outputs add up. Each one
has a **status** (Off, Active, Mute, Solo), a **mode** (Manual; Random 1, 2, 4, 8, 16: it changes by itself among the
items of 1 ... 16 groups, every Delay seconds on average; Hyper Slider), its current diffusion, a **morphing time**
(the time to go from one diffusion to the next, at constant power: sounds seem to move between loudspeakers), a
volume, optionally an input diffusion (`indiff`) and an output diffusion (`outdiff`) that regroup or permute channels.
A **preset** (`prop n (...)`) holds settings of a projector; `pload p n` loads the preset n into the projector p.

## Loudspeakers (hppos)

The positions of the loudspeakers (`hppos`), in a frame chosen by the user (a cube `frame 0 1`, or metres with
`frame Metres size X Y Z`). They are needed by the spatial projectors, the Space views and the Live screen; a plain
diffusion does not need them. Axes: x left to right, y back to front (toward the stage), z bottom to top.

## Spatial projector, source, trajectory

A projector can feed a **source** instead of the outputs: a set of points in the cube [-1, 1]^3 (`source n : k < x y
z, ... ;`), or `Mono` (all its channels in one point), or the image of the loudspeakers (`source n : speakers ;`). The
channel k of the projector feeds the point k. The source is placed and moved in the room, then projected on the real
loudspeakers by a **law** of gains: Equal (energy to the nearest loudspeakers within Reach), Radius (the loudspeakers
within Reach of the point), DBAP (all the loudspeakers, decreasing with distance).

Its **mode**: Direct (not spatial: its diffusion goes to the outputs), Move (the source stays where it is put, moved
by the mouse in a Space view), Trajectory (the source follows a path). The path mixes up to 8 **trajectories** A ... H
(shapes Circle, Square, Star, Spiral, Central, the editors Edit A ... D, or the library T1 ... T128), each with its
placement (offset, size, inclinations); `mix` moves along the chain of trajectories, `anim` and `speed` (turns per
minute) animate the motion, `glide` makes the changes progressive. The views **Space A ... D** show and set the
spatial projectors (Space A shows projector 1 by default, Space B projector 2...).

## Other parts

- **Reverb A ... D**: four reverbs (feedback delay networks); each projector has a dry level and a send to each.
- **Listener A ... D**: a stereo listening point (a pair of virtual microphones placed in the room), for headphones.
- **MetaSurface A ... D**: configurations placed on a 2D surface, a brush interpolates between them.
- **Sound Brush A ... D**: a diffusion matrix painted by a moving brush.
- **Meta-Block, Meta-Edit, Meta-Set**: modulators (LFO, Random, Math) and meta-algorithms that drive settings.
- **Edit A ... D**: editors of 3D points (loudspeakers, sources, trajectories). **Curves A ... D**: envelopes and
  waveforms used by the dynamics and the modulators.
- **User modules**: modules described by a script (`UserModule ... End`), bound to the settings of the projectors.
- **Bass**: the bass manager, set from `hppos` (loudspeakers marked `Sub`): the loudspeakers high-passed, their bass
  sent to the subwoofers (Linkwitz-Riley), before the output limiters.
- **VU meter A ... D**, **Limiter A ... D**: meters and limiters on the inputs or outputs.

Everything set by a script, and by the mouse, is saved with the REAPER project.
