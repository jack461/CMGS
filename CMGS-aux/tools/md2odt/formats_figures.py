#!/usr/bin/env python3
"""The figures of the standard formats and of the Scène, for the manual of Espaces (PostScript, then PNG by gs).

    python3 -I CMGS-aux/tools/md2odt/formats_figures.py [folder]     (default : images/ beside this file)

The positions of the formats are those of CMGS-aux/tools/espaces_formats.py (FORMATS) : a format added there only has
to be named in PLANS below (importing that module writes its two files again, the same). A plan is seen from above, the front at the top ; the distance to the center tells the
height : the circle is the level of the ears, a raised speaker is nearer the center (90 degrees : the center), a speaker
below the ears is outside the circle.
"""
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from espaces_formats import FORMATS  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'images')
PLANS = {
    'Espaces-formats-plans': (3, [201, 203, 204, 206, 207, 208]),
    'Espaces-formats-hauteur': (3, [212, 214, 215, 222, 232, 233]),
    'Espaces-formats-octo': (4, [241, 242, 243, 'cercle']),
}
EAR, UP, DOWN, SUB = '0.20 0.36 0.60', '0.88 0.45 0.10', '0.10 0.55 0.45', '0.45 0.45 0.45'

PRO = '''%!PS-Adobe-3.0 EPSF-3.0
%%BoundingBox: 0 0 {w} {h}
/Latin {{ findfont dup length dict begin {{ 1 index /FID ne {{ def }} {{ pop pop }} ifelse }} forall
  /Encoding ISOLatin1Encoding def currentdict end definefont pop }} def
/He /Helvetica Latin /HeB /Helvetica-Bold Latin
/F {{ /He findfont exch scalefont setfont }} def /B {{ /HeB findfont exch scalefont setfont }} def
/C {{ 3 1 roll moveto dup stringwidth pop 2 div neg 0 rmoveto show }} def
/L {{ 3 1 roll moveto show }} def
/K {{ setrgbcolor }} def
/O {{ 0 360 arc }} def
1 1 1 K 0 0 {w} {h} rectfill
1 setlinejoin
'''


def s(t):
    t = t.replace('-', '\xad')  # (the code 45 of ISOLatin1Encoding is a minus sign)
    return '(' + ''.join(c if ord(c) < 128 and c not in '()\\' else '\\%03o' % ord(c) for c in t) + ')'


def center(x, y, size, text, col='0 0 0', bold=False):
    """the text centered on x y (the middle of its capitals)"""
    return '%s K %g %s %g %g %s C\n' % (col, size, 'B' if bold else 'F', x, y - 0.36 * size, s(text))


def left(x, y, size, text, col='0 0 0'):
    return '%s K %g F %g %g %s L\n' % (col, size, x, y - 0.36 * size, s(text))


def listener(x, y, r):
    """a head seen from above, looking to the top"""
    return ('0.55 0.55 0.55 K 0.8 setlinewidth newpath %g %g %g O stroke newpath %g %g moveto %g %g lineto %g %g lineto stroke\n'
            % (x, y, r, x - 0.4 * r, y + 0.95 * r, x, y + 1.6 * r, x + 0.4 * r, y + 0.95 * r))


def speaker(x, y, r, n, kind):
    if kind == 'ear':
        o = '%s K %g %g %g %g rectfill\n' % (EAR, x - r, y - r, 2 * r, 2 * r)
    elif kind == 'sub':
        o = '%s K %g %g %g %g rectfill\n' % (SUB, x - r, y - r, 2 * r, 2 * r)
    else:
        k = 1 if kind == 'up' else -1
        q = 1.45 * r
        o = '%s K newpath %g %g moveto %g %g lineto %g %g lineto closepath fill\n' % (
            UP if kind == 'up' else DOWN, x - q, y - k * 0.75 * q, x + q, y - k * 0.75 * q, x, y + k * 1.1 * q)
        y -= k * 0.22 * q
    return o + center(x, y, 1.15 * r if kind in ('ear', 'sub') else 1.0 * r, n, '1 1 1', True)


def plan(x, y, R, name, chans, r):
    o = '0.80 0.80 0.80 K 0.7 setlinewidth newpath %g %g %g O stroke\n' % (x, y, R)
    if any(el for _, az, el in chans if az is not None and el > 0):
        o += '[2 2] 0 setdash newpath %g %g %g O stroke [] 0 setdash\n' % (x, y, R * 2 / 3)
    o += listener(x, y, 0.07 * R)
    subs = []
    for k, (lab, az, el) in enumerate(chans):
        if az is None:
            subs.append(k + 1)
            continue
        d = R * (1 - el / 90.0) if el >= 0 else R * 1.27
        a = math.radians(az)
        o += speaker(x + d * math.sin(a), y + d * math.cos(a), r, str(k + 1), 'ear' if el == 0 else 'up' if el > 0 else 'down')
    for i, n in enumerate(subs):  # the LFE channels have no place : beside the title
        o += speaker(x - R * 1.06 + i * 2.6 * r, y + R * (1.74 if any(el and el < 0 for _, az, el in chans) or R > 50 else 1.48), r, str(n), 'sub')
    return o + center(x, y + R * (1.74 if any(el and el < 0 for _, az, el in chans) or R > 50 else 1.48), 12, name, '0 0 0', True)


def figure(name, cols, ids):
    by = {f[0]: f for f in FORMATS}
    big = 'hauteur' in name
    R, r = (52, 6.4) if big else (44, 7.0)
    if cols == 4:
        R, r = 40, 7.0
    cw, chh = 2 * R * 1.36 + 14, R * (3.2 if big else 2.95) + 10
    rows = (len(ids) + cols - 1) // cols
    W, H = cols * cw, rows * chh + (26 if big or 'plans' in name else -4)
    o = ''
    for i, n in enumerate(ids):
        if n == 'cercle':
            nm, ch = 'Cercle de 8 (Scène)', [(str(k + 1), -22.5 + 45 * k, 0) for k in range(8)]
        else:
            nm, ch = by[n][1], by[n][3]
        o += plan((i % cols + 0.5) * cw, H - (i // cols) * chh - R * (1.95 if big else 1.68), R, nm, ch, r)
    items = []
    if 'plans' in name:
        items = [('sub', 'canal LFE, vers les caissons')]
    if big:
        items = [('ear', 'à hauteur d\'oreille'), ('up', 'en hauteur'), ('down', 'en bas'), ('sub', 'canal LFE')]
    x = 16
    for kind, t in items:
        o += speaker(x, 13, 5.5, '', kind) + left(x + 11, 13, 10, t)
        x += 30 + 5.4 * len(t)
    return W, H, o


def dot(x, y, r, col, side):
    """a sound (side o + : the channels of the sound chosen, circled)"""
    o = '0.15 0.15 0.15 K newpath %g %g %g O fill\n' % (x, y, r + 2) if side else ''
    o += '%s K newpath %g %g %g O fill\n' % (col, x, y, r)
    o += '1 1 1 K 1.8 setlinewidth '
    if side == 'o':
        o += 'newpath %g %g %g O stroke\n' % (x, y, 0.45 * r)
    elif side == '+':
        o += '%g %g moveto %g %g lineto %g %g moveto %g %g lineto stroke\n' % (
            x - 0.55 * r, y, x + 0.55 * r, y, x, y - 0.55 * r, x, y + 0.55 * r)
    else:
        o += '\n'
    return o


def scene():
    """the plan of the Scène : the room, a circle of 8, a stereo sound coupled, a mono sound, what each thing is"""
    W, H, cx, cy, R = 470, 258, 235, 122, 95
    BLUE, ORANGE = '0.20 0.50 0.85', '0.95 0.52 0.08'
    light = {1: 0.75, 2: 0.45, 8: 0.15}
    o = '0.955 0.955 0.955 K %g %g %g %g rectfill 0.75 0.75 0.75 K 0.8 setlinewidth %g %g %g %g rectstroke\n' % (
        (cx - R, cy - R, 2 * R, 2 * R) * 2)
    o += center(cx, cy + R + 14, 11, 'avant', '0.4 0.4 0.4')
    for k in range(8):
        a = math.radians(-22.5 + 45 * k)
        x, y = cx + R * math.sin(a), cy + R * math.cos(a)
        v = light.get(k + 1, 0)
        o += '%g %g %g K %g %g 11 11 rectfill 0.35 0.35 0.35 K 0.8 setlinewidth %g %g 11 11 rectstroke\n' % (
            1 - 0.8 * v, 1 - 0.5 * v, 1 - 0.15 * v, x - 5.5, y - 5.5, x - 5.5, y - 5.5)
        o += center(x + 14 * math.sin(a), y + 14 * math.cos(a), 10, str(k + 1), '0.45 0.45 0.45')
    ax, ay, bx, by, mx, my = cx - 48, cy + 50, cx + 18, cy + 40, cx - 15, cy + 45
    for x, y in ((ax, ay), (bx, by)):
        o += '0.80 0.88 0.97 K newpath %g %g 21 O fill\n' % (x, y)
    o += '%s K 1.4 setlinewidth %g %g moveto %g %g lineto stroke\n' % (BLUE, ax, ay, bx, by)
    o += dot(ax, ay, 9, BLUE, 'o') + dot(bx, by, 9, BLUE, '+')
    o += '%s K newpath %g %g moveto %g %g lineto %g %g lineto %g %g lineto closepath fill\n' % (
        BLUE, mx - 5, my, mx, my + 5, mx + 5, my, mx, my - 5)
    o += center(mx, my - 20, 11, '1 Voix')
    ox, oy = cx + 40, cy - 45
    o += '0.99 0.90 0.78 K newpath %g %g 14 O fill\n' % (ox, oy) + dot(ox, oy, 8, ORANGE, '')
    o += center(ox, oy - 21, 11, '2 Cloche')

    def call(tx, ty, x, y, text, right=False):
        t = '0.35 0.35 0.35 K 0.6 setlinewidth %g %g moveto %g %g lineto stroke\n' % (tx + (-4 if right else 4), ty, x, y)
        if right:
            return t + left(tx, ty, 10.5, text)
        return t + '0 0 0 K 10.5 F %g %g moveto %s dup stringwidth pop neg 0 rmoveto show\n' % (tx, ty - 3.8, s(text))
    x, y = cx + R * math.sin(math.radians(-22.5)), cy + R * math.cos(math.radians(-22.5))
    o += call(118, 236, x - 6, y + 2, 'haut-parleur qui reçoit')
    o += '0 0 0 K 10.5 F 118 %g moveto %s dup stringwidth pop neg 0 rmoveto show\n' % (236 - 16, s('le son choisi'))
    o += call(118, 182, ax - 11, ay + 1, 'canal gauche')
    o += call(118, 118, mx - 4, my - 4, 'marque : tire les deux')
    o += call(345, 222, bx + 9, by + 7, 'canal droit', True)
    o += call(345, 178, bx + 21, by - 3, 'halo : la largeur du son', True)
    o += call(345, 55, ox + 8, oy - 3, 'un son mono', True)
    return W, H, o


def scene2():
    """the plan of the Scène 2.0, two circles of 8, and its ladder : a pair not coupled on two levels, a mono sound between them"""
    W, H, cx, cy, R = 470, 262, 135, 126, 92
    BLUE, ORANGE = '0.20 0.50 0.85', '0.95 0.52 0.08'
    o = '0.955 0.955 0.955 K %g %g %g %g rectfill 0.75 0.75 0.75 K 0.8 setlinewidth %g %g %g %g rectstroke\n' % (
        (cx - R, cy - R, 2 * R, 2 * R) * 2)
    o += center(cx, cy + R + 14, 11, 'avant', '0.4 0.4 0.4')
    for k in range(8):
        a = math.radians(-22.5 + 45 * k)
        x, y = cx + R * math.sin(a), cy + R * math.cos(a)
        for h in (8, 5):
            o += '0.4 0.4 0.4 K 0.8 setlinewidth %g %g %g %g rectstroke\n' % (x - h, y - h, 2 * h, 2 * h)
    ax, ay, bx, by = cx - 42, cy + 48, cx + 36, cy + 48

    def pair(x0, y0, x1, y1):
        return '%s K 1.4 setlinewidth [5 4] 0 setdash %g %g moveto %g %g lineto stroke [] 0 setdash\n' % (BLUE, x0, y0, x1, y1) + dot(
            x0, y0, 8, BLUE, 'o') + dot(x1, y1, 8, BLUE, '+')
    o += pair(ax, ay, bx, by) + center(cx - 3, cy + 27, 11, '1 Voix')
    ox, oy = cx + 30, cy - 38
    o += dot(ox, oy, 8, ORANGE, '') + center(ox, oy - 19, 11, '2 Cloche')
    # the ladder
    lx, lw, lo, hi = 262, 100, cy - 62, cy + 62
    o += '0.955 0.955 0.955 K %g %g %g %g rectfill\n' % (lx, cy - R, lw, 2 * R)
    for y in (lo, hi):
        o += '%s K 2 setlinewidth %g %g moveto %g %g lineto stroke\n' % ('0.55 0.72 0.92', lx, y, lx + lw, y)
    o += pair(lx + 25, lo, lx + 45, hi) + dot(lx + 78, cy, 8, ORANGE, '')
    o += center(lx + 35, cy - R + 11, 11, '1') + center(lx + 78, cy - R + 11, 11, '2')

    def call(tx, ty, x, y, text):
        return '0.35 0.35 0.35 K 0.6 setlinewidth %g %g moveto %g %g lineto stroke\n' % (tx - 4, ty, x, y) + left(tx, ty, 10.5, text)
    o += center(lx + lw / 2, cy + R + 14, 11, "l'échelle", '0.4 0.4 0.4')
    o += call(378, hi, lx + lw + 1, hi, 'niveau du haut') + call(378, lo, lx + lw + 1, lo, 'niveau du bas')
    o += call(378, cy, lx + 89, cy, 'entre les deux')
    return W, H, o


os.makedirs(OUT, exist_ok=True)
todo = [(n, figure(n, *v)) for n, v in PLANS.items()] + [('Espaces-Scene-plan', scene()), ('Espaces-Scene-echelle', scene2())]
for name, (W, H, body) in todo:
    ps = (PRO.format(w=math.ceil(W), h=math.ceil(H)) + body + 'showpage\n').encode('latin-1')
    r = subprocess.run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-dEPSCrop', '-sDEVICE=png16m', '-r220', '-dTextAlphaBits=4',
                        '-dGraphicsAlphaBits=4', '-sOutputFile=' + os.path.join(OUT, name + '.png'), '-'], input=ps, capture_output=True)
    print(name, '%d x %d pt' % (W, H), (r.stdout + r.stderr).decode('utf-8', 'replace')[:400])
