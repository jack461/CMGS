#!/usr/bin/env python3
"""The standard formats (2.0 ... 22.2, octophonies) as Espaces sources: CMGS-data/Diffusions/Formats-standard.mSL and
the test CMGS-scripts/Tests/Ex-3026.mSL.

    python3 -I CMGS-aux/tools/espaces_formats.py

A format = a source of Espaces : point k = channel k of the file (the usual order of the format, below), at its
nominal position on the unit sphere. Azimuth in degrees, positive to the RIGHT (clockwise seen from above ; the ITU
tables count to the left), elevation positive upwards. Espaces : x to the right, y to the front, z upwards, in [-1, 1].
(2026-12-15, the user : octophonies A, B and C (pairs) ; the names "source n "name" :" ; the LFE channels "k < LFE" : to the
speakers marked Sub in hppos, out of the spatial law.)
"""
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LFE = ('LFE', None, None)


def ch(label, az, el=0):
    return (label, az, el)


# the layers
L, R, C = ch('L', -30), ch('R', 30), ch('C', 0)
LS110, RS110 = ch('Ls', -110), ch('Rs', 110)
LSS, RSS = ch('Lss', -90), ch('Rss', 90)           # sides (7.1)
LRS, RRS = ch('Lrs', -135), ch('Rrs', 135)         # rears (7.1)
LTF, RTF = ch('Ltf', -45, 45), ch('Rtf', 45, 45)   # Dolby tops
LTM, RTM = ch('Ltm', -90, 60), ch('Rtm', 90, 60)
LTR, RTR = ch('Ltr', -135, 45), ch('Rtr', 135, 45)
HL, HR, HC = ch('HL', -30, 30), ch('HR', 30, 30), ch('HC', 0, 30)   # Auro-3D, ITU U layer
HLS, HRS = ch('HLs', -110, 30), ch('HRs', 110, 30)
TOP = ch('T', 0, 90)

FORMATS = [
    # number, name, comment, channels
    (201, '2.0', 'stereo (ITU-R BS.775)', [L, R]),
    (202, '2.1', 'stereo + LFE', [L, R, LFE]),
    (203, '3.0', 'L R C', [L, R, C]),
    (204, '4.0', 'quadriphonie', [ch('L', -45), ch('R', 45), ch('Ls', -135), ch('Rs', 135)]),
    (205, '5.0', 'ITU-R BS.775', [L, R, C, LS110, RS110]),
    (206, '5.1', 'ITU-R BS.775, ordre SMPTE / WAV', [L, R, C, LFE, LS110, RS110]),
    (207, '6.1', '5.1 + arriere centre', [L, R, C, LFE, LS110, RS110, ch('Cs', 180)]),
    (208, '7.1', 'ITU-R BS.2051 0+7+0, Dolby', [L, R, C, LFE, LSS, RSS, LRS, RRS]),
    (211, '5.1.2', 'Dolby Atmos (bed)', [L, R, C, LFE, LS110, RS110, LTM, RTM]),
    (212, '5.1.4', 'Dolby Atmos (bed)', [L, R, C, LFE, LS110, RS110, LTF, RTF, LTR, RTR]),
    (213, '7.1.2', 'Dolby Atmos (bed)', [L, R, C, LFE, LSS, RSS, LRS, RRS, LTM, RTM]),
    (214, '7.1.4', 'Dolby Atmos (bed)', [L, R, C, LFE, LSS, RSS, LRS, RRS, LTF, RTF, LTR, RTR]),
    (215, '9.1.6', 'Dolby Atmos', [L, R, C, LFE, LSS, RSS, LRS, RRS, ch('Lw', -60), ch('Rw', 60),
                                   LTF, RTF, LTM, RTM, LTR, RTR]),
    (221, 'Auro 9.1', 'Auro-3D', [L, R, C, LFE, LS110, RS110, HL, HR, HLS, HRS]),
    (222, 'Auro 10.1', 'Auro-3D, + voix de Dieu', [L, R, C, LFE, LS110, RS110, HL, HR, HLS, HRS, TOP]),
    (223, 'Auro 11.1', 'Auro-3D', [L, R, C, LFE, LS110, RS110, HL, HR, HC, HLS, HRS, TOP]),
    (224, 'Auro 13.1', 'Auro-3D', [L, R, C, LFE, LSS, RSS, LRS, RRS, HL, HR, HC, HLS, HRS, TOP]),
    (231, '4+5+0', 'ITU-R BS.2051 systeme D', [L, R, C, LFE, LS110, RS110, ch('Ltf', -30, 30), ch('Rtf', 30, 30),
                                                 ch('Ltb', -110, 30), ch('Rtb', 110, 30)]),
    (232, '4+5+1', 'ITU-R BS.2051 systeme E', [L, R, C, LFE, LS110, RS110, ch('Ltf', -30, 30), ch('Rtf', 30, 30),
                                                 ch('Ltb', -110, 30), ch('Rtb', 110, 30), ch('Bfc', 0, -30)]),
    (233, '22.2', 'NHK, ITU-R BS.2051 systeme H, ordre SMPTE ST 2036-2', [
        ch('FL', -60), ch('FR', 60), ch('FC', 0), ('LFE1', None, None), ch('BL', -135), ch('BR', 135),
        ch('FLc', -30), ch('FRc', 30), ch('BC', 180), ('LFE2', None, None), ch('SiL', -90), ch('SiR', 90),
        ch('TpFL', -45, 30), ch('TpFR', 45, 30), ch('TpFC', 0, 30), ch('TpC', 0, 90), ch('TpBL', -135, 30),
        ch('TpBR', 135, 30), ch('TpSiL', -90, 30), ch('TpSiR', 90, 30), ch('TpBC', 180, 30),
        ch('BtFC', 0, -30), ch('BtFL', -45, -30), ch('BtFR', 45, -30)]),
    (241, 'Octo A', 'octophonie : 1 avant gauche, 2 avant centre, 3 avant droit ... 8 cote gauche (sens horaire)',
     [ch('%+g' % a if a not in (0, 180) else '%g' % a, a) for a in ([-45, 0, 45, 90, 135, 180, -135, -90])]),
    (242, 'Octo B', 'octophonie : 1 avant centre, 2 avant droit ... 8 avant gauche (sens horaire)',
     [ch('%+g' % a if a not in (0, 180) else '%g' % a, a) for a in ([0, 45, 90, 135, 180, -135, -90, -45])]),
    (243, 'Octo C', 'octophonie par paires : 1 2 devant, 3 4 devant pres de l axe lateral, 5 6 derriere pres de l axe '
     'lateral, 7 8 tout derriere (gauche puis droit)',
     [ch('%+g' % a if a not in (0, 180) else '%g' % a, a) for a in ([-22.5, 22.5, -67.5, 67.5, -112.5, 112.5, -157.5, 157.5])]),
]


def num(v):
    v = round(v, 4)
    if abs(v) < 0.00005:
        return '0'
    s = ('%.4f' % v).rstrip('0').rstrip('.')
    return s


def xyz(az, el):
    a, e = math.radians(az), math.radians(el)
    return math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)


def source_lines(n, name, comment, chans):
    out = []
    for text in ('%d : %s (%d canaux) : %s' % (n, name, len(chans), comment),
                 ('  (azimuts) ' if name.startswith('Octo') else '  ') +
                 ' '.join('%d %s' % (k + 1, c[0]) for k, c in enumerate(chans))):
        line = '    //'
        for w in text.split(' '):
            if len(line) + 1 + len(w) > 116:
                out.append(line)
                line = '    //  '
            line += ' ' + w
        out.append(line)
    pts = []
    for k, (lab, az, el) in enumerate(chans):
        if az is None:
            pts.append('%d < LFE' % (k + 1))
            continue
        x, y, z = xyz(az, el)
        pts.append('%d < %s %s %s' % (k + 1, num(x), num(y), num(z)))
    line, body = '    source %d "%s" :' % (n, name), []
    for i, p in enumerate(pts):
        piece = ' ' + p + (',' if i < len(pts) - 1 else ' ;')
        if len(line) + len(piece) > 116:
            body.append(line)
            line = '       '
        line += piece
    body.append(line)
    return out + body


def data_block():
    lines = []
    for f in FORMATS:
        lines += source_lines(*f)
        lines.append('')
    return lines[:-1]


HEADER = r'''print("Espaces : les formats usuels (2.0 ... 22.2, octophonies) comme sources 201 a 243.");

/*
  Les formats du commerce et de l'acousmatique, chacun une source d'Espaces : le point k recoit le canal k du fichier,
  dans l'ordre usuel du format (ci-dessous), a sa position nominale sur la sphere unite (x vers la droite, y vers
  l'avant, z vers le haut). Genere par CMGS-aux/tools/espaces_formats.py : ne pas modifier a la main.

  Deux usages :
  - jouer un fichier fait pour ce format sur l'installation : un projecteur en mode Move recoit la source (preset
    "space n", ou cellule 3 d'une vue Space) ; Settings > Adapt the source to the speakers met chaque canal sur un
    haut-parleur (loi Equal, Reach 0) ; Equal ou DBAP avec un Reach plus grand : des haut-parleurs virtuels ;
  - le format comme objet : modes Move et Trajectory, Size pour le rendre plus petit que la salle, Spread, rotations,
    Anim, repere Trajectory (l'avant suit le mouvement).
  Un autre ordre des canaux (par exemple L C R Ls Rs LFE) : une diffusion de permutation en diffusion d'entree du
  projecteur (indiff).
  Le LFE (.1) : "k < LFE", hors de la loi spatiale, vers les haut-parleurs marques Sub dans hppos (par exemple
  "hppos 81 Sub, 82 Sub ;"), a parts egales en puissance ; sans Sub, il se tait.

  Numeros : 201-208 ITU / cinema, 211-215 Dolby Atmos, 221-224 Auro-3D, 231-233 ITU-R BS.2051, 241-243 octophonies.
  Recharger le fichier ne change rien (une definition identique n'est pas un conflit) ; une source de meme numero,
  differente, est remplacee (regle redefine source Replace, par defaut).
*/

var r = settings(data(
'''

FOOTER = r'''));
print(sprintf(0, "Formats standard : %d (0 : charges)", r));
'''


def main():
    body = '\n'.join(data_block())
    p = os.path.join(ROOT, 'CMGS-data', 'Diffusions', 'Formats-standard.mSL')
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(HEADER + body + '\n' + FOOTER)
    t = os.path.join(ROOT, 'CMGS-scripts', 'Tests', 'Ex-3026.mSL')
    test = ('print("Ex-3026. Espaces : les formats standard (sources 201 a 243), lus deux fois.");\n\n'
            '// (genere par CMGS-aux/tools/espaces_formats.py, comme CMGS-data/Diffusions/Formats-standard.mSL)\n'
            'var fmt = data(\n' + body + '\n);\n'
            'var r = settings(fmt);\n'
            'print(sprintf(0, "Ex-3026. 1 : %d", r));\n'
            '// Expected "Ex-3026. 1 : 0"\n\n'
            '// 2) relus avec la regle Cancel (dans le meme chargement) : identiques, pas de conflit\n'
            'r = settings(data( redefine source Cancel\n' + body + '\n));\n'
            'print(sprintf(0, "Ex-3026. 2 : %d", r));\n'
            '// Expected "Ex-3026. 2 : 0"\n\n'
            '// 3) le meme 5.1 sous un autre nom, regle Cancel : 0265, le chargement annule\n'
            'r = settings(data( redefine source Cancel  source 206 "Autre" : 1 < -0.5 0.866 0, 2 < 0.5 0.866 0, 3 < 0 1 0, '
            '4 < LFE, 5 < -0.9397 -0.342 0, 6 < 0.9397 -0.342 0 ; ));\n'
            '// Expected error 0265\n'
            '// Expected "Configurations : the load cancelled, the configuration as before : %d configurations"\n'
            'print(sprintf(0, "Ex-3026. 3 : %d", r));\n'
            '// Expected "Ex-3026. 3 : 265"\n\n'
            '// 4) LFE suivi d une coordonnee : 2496\n'
            'r = settings(data( source 239 : 1 < LFE 0 ; ));\n'
            '// Expected error 2496\n'
            'print(sprintf(0, "Ex-3026. 4 : %d", r));\n'
            '// Expected "Ex-3026. 4 : 2496"\n'
            'mfree(fmt);\n')
    with open(t, 'w', encoding='utf-8', newline='\n') as f:
        f.write(test)
    print(p, '\n', t, '\n', len(FORMATS), 'formats,', sum(len(f[3]) for f in FORMATS), 'points')


main()
