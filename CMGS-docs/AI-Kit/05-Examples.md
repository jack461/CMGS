# Examples (scripts checked on Espaces)

Each example is a complete `.mSL` file, which may be run again: a diffusion or a preset number already used is an
error, so a script starts with `clear` (everything erased) or with `remove conf n` / `remove prop n` for the numbers it
defines. Imitate their form: comments, one `settings(data(...))` per subject, the
result printed, `wait(0.5)` after the settings. They assume the conventions below; adapt the numbers to the user's
installation.

**The ring of 8 used in the examples**: loudspeakers 1 to 8 clockwise seen from above, 1 front left, 2 front right,
3 and 4 on the right side, 5 rear right, 6 rear left, 7 and 8 on the left side. The REAPER track has 8 channels (or
more), the stereo sound arrives on channels 1 (left) and 2 (right), and the module Global shows Inputs 2 (or more) and
Outputs 8.

## 1. A stereo on a ring of 8: five diffusions, chosen by hand or at random

```
// Example 1 : a stereo (channels 1-2) on a ring of 8 loudspeakers.
// Five diffusions in group 1 of scene 1 ; projector 1 plays them by hand (preset 1) or at random (preset 2).
// CAUTION : clear erases the diffusions, scenes, presets, sources and loudspeakers of the project.
var r = settings(data(
    clear
    vol 0  vadj 0  morpht 3
    conf 1 "Frontal"     : 1 > 1 ; 2 > 2 ;
    conf 2 "Large"       : 1 > 1, 8 -3 ; 2 > 2, 3 -3 ;
    conf 3 "Enveloppant" : 1 > 1, 8, 7, 6 ; 2 > 2, 3, 4, 5 ;
    conf 4 "Arriere"     : 1 > 6 ; 2 > 5 ;
    conf 5 "Croise"      : 1 > 2, 4 ; 2 > 1, 7 ;
    end
    // Random 1 draws among the 16 items of the group : the 5 diffusions repeated, none empty
    scene 1
    group 1   1 2 3 4 5   1 2 3 4 5   1 2 3 4 5   3
    end
    prop 1 (default Active Manual morpht 4 sgi 1 1 1)              // by hand, starting on "Frontal"
    prop 2 (default Active Random1 morpht 6 rdelay 15 sgi 1 1 1)   // a new diffusion every 7.5 to 22.5 s
    pload 1 1 ;
));
print(sprintf(0, "Example 1 : %d", r));    // 0 : everything was read
wait(0.5);
```

To go to the random mode later: `settings(data( pload 1 2 ; ));`. In the module *Projector A*, the cells Scene,
Group, Item and Config choose the diffusion by hand.

## 2. A stereo turning slowly around the room (spatial projector)

```
// Example 2 : the loudspeaker positions, a stereo source, projector 1 moving it on a slow circle.
var r = settings(data(
    // the ring of 8 in a cube [-1, 1], room of 6 x 6 x 3 m ; y : back to front
    hppos clear ;
    hppos frame -1 1  size 6 6 3
        1 < -0.3827  0.9239 0,   2 <  0.3827  0.9239 0,
        3 <  0.9239  0.3827 0,   4 <  0.9239 -0.3827 0,
        5 <  0.3827 -0.9239 0,   6 < -0.3827 -0.9239 0,
        7 < -0.9239 -0.3827 0,   8 < -0.9239  0.3827 0 ;
    // the source : two points 0.6 apart, channel 1 on the left, channel 2 on the right
    source 1 : 1 < -0.3 0 0, 2 < 0.3 0 0 ;
    // a number of diffusion or preset already used is an error (0202, 0223) : remove them first, so that the
    // script may run again (removing a number not used is not an error)
    remove conf 1  remove prop 1
    // the projector passes its two channels unchanged to the source
    conf 1 "Stereo" : 1 > 1 ; 2 > 2 ;
    scene 1  group 1  1
    end
    prop 1 (default Active Manual sgi 1 1 1 space 1)
    pload 1 1 ;
));
print(sprintf(0, "Example 2, configuration : %d", r));
wait(0.5);

// the motion : a circle of radius 0.8, 2 turns per minute, energy shared by the nearest loudspeakers
r = settings(data(
Space 1  mode Trajectory  space 1
    law Equal  reach 0.5  level 0
    A Circle  radius 0.8
    anim On  speed 2  pace Path
    frame Trajectory  limit On
End
));
print(sprintf(0, "Example 2, motion : %d", r));
wait(0.5);
```

`speed -2` turns the other way; `frame Absolute` keeps left on the left of the room instead of following the motion.
A module *Space A* shows the room, the loudspeakers and the source.

## 3. A shared room: reverb A for projector 1

```
// Example 3 : the reverb A (preset Salle) fed by projector 1 at -12 dB, its dry sound kept at 0 dB.
var r = settings(data(
Reverb A  on On  preset Salle  return -6
    send 1 -12  dry 1 0
End
));
print(sprintf(0, "Example 3 : %d", r));
wait(0.5);
```

Lower `return` or the sends if it is too strong; keep a module *Limiter A* on the outputs.

## 4. A stereo listening point for headphones on outputs 9-10

```
// Example 4 : listener A at the centre of a 6 x 6 x 3 m room, an ORTF pair, written on channels 9 and 10.
// mode Add : the 8 loudspeakers keep playing (mode Replace would silence them all).
// The REAPER track needs 10 channels ; channels 9-10 are routed to the headphones.
var r = settings(data(
Listener A  output Stereo  channel 9  mode Add  level 0
    room 6 6 3  at 3 3 1.6  yaw 0
    pair ORTF
End
));
print(sprintf(0, "Example 4 : %d", r));
wait(0.5);
```

## 5. A window arranged for this work (Layout)

```
// Example 5 : two tabs. A Layout is alone in its settings call.
// CAUTION : the modules of tabs 1 and 2 are replaced (the other tabs are kept) ; to add tabs instead, use numbers
// after the user's tabs (settings(data( Layout Dump )) writes the current layout in the log).
var r = settings(data(
Layout
    Tab 1  name "Espace"  panes 2  pane1 "Space A"  pane2 "Projector A" "Global" "System Log"
    Tab 2  name "Salle"   panes 2  pane1 "Reverb A" "Listener A"  pane2 "VU meter A" "Limiter A"
    Current 1
));
print(sprintf(0, "Example 5 : %d", r));
```

## 6. A user module: a small control panel with an On/Off button

```
// Example 6 : a module "Stereo 1" : the On/Off button, the state of projector 1, its volume, its diffusion typed.
var r = settings(data(
UserModule "Stereo 1"  short "Stereo1"  power On
    pad    etat   cells "Actif|Muet|Solo|Arret"  bind Projector 1 status
    slider vol    bind Projector 1 volume  label "Volume"
    slider morph  bind Projector 1 morph   label "Morphing"
    diffusion diff  bind Projector 1  init "1 > 1 ; 2 > 2"
End
));
print(sprintf(0, "Example 6 : %d", r));
wait(0.5);
```

The module is then in the Studio menu (sub-menu User), or in a Layout: `pane1 "Stereo 1"`.

## 7. A timed sequence

```
// Example 7 : projector 1 goes through presets 1 and 2 of example 1, twice, 30 s each.
var k = 0;
while (k < 2) (
    settings(data( pload 1 1 ; ));
    print("manual");
    wait(30);
    settings(data( pload 1 2 ; ));
    print("random");
    wait(30);
    k += 1;
);
```

The script runs in a thread of its own; the sound goes on meanwhile. The module *Processes Manager* counts the
running scripts; with Cmd held down, its cell Kill Scripts stops them all.
