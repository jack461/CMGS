# Le schéma d'Espaces (trajet du son et contrôle), d'après le dessin de J.-J. Girardot (JJG-Espaces.png)
# python3 -I espaces_schema.py out.svg
# (2026-12-04) the copy of the user : ~/Pictures/Espaces-schema.svg ; a PNG preview :
#   /Applications/LibreOffice.app/Contents/MacOS/soffice --headless --convert-to png out.svg
# Block 4 : the binaural, stereo and ambisonic outputs are drawn "en développement" (grey, dashed) : draw them plain
# when they exist.
import sys

W, H = 1700, 980
F = 'Helvetica, Arial, sans-serif'
SON = '#222'          # le son
CTL = '#1f5fbf'       # le contrôle
PRJ = '#888'          # en projet
out = []


def a(s):
    out.append(s)


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def text(x, y, t, size=22, anchor='middle', weight='normal', color='#111', style='normal'):
    lines = t.split('\n')
    y0 = y - (len(lines) - 1) * size * 0.6
    for i, l in enumerate(lines):
        a('<text x="%g" y="%g" font-family="%s" font-size="%g" text-anchor="%s" font-weight="%s" font-style="%s" '
          'fill="%s" dominant-baseline="middle">%s</text>' % (x, y0 + i * size * 1.2, F, size, anchor, weight, style,
                                                              color, esc(l)))


def box(x, y, w, h, t='', fill='#fff', stroke=SON, dash=False, size=22, r=10, weight='normal', color='#111', sw=2):
    a('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="%g"%s/>' % (
        x, y, w, h, r, fill, stroke, sw, ' stroke-dasharray="10 6"' if dash else ''))
    if t:
        text(x + w / 2, y + h / 2, t, size, weight=weight, color=color)


def arrow(pts, color=SON, dash=False, w=2.5, head=True):
    d = 'M %g %g ' % pts[0] + ' '.join('L %g %g' % p for p in pts[1:])
    m = {SON: 'as', CTL: 'ac', PRJ: 'ap'}[color]
    a('<path d="%s" fill="none" stroke="%s" stroke-width="%g"%s%s/>' % (
        d, color, w, ' stroke-dasharray="9 6"' if dash else '', ' marker-end="url(#%s)"' % m if head else ''))


def num(x, y, n, t):
    a('<circle cx="%g" cy="%g" r="20" fill="#333"/>' % (x, y))
    text(x, y + 1, str(n), 24, weight='bold', color='#fff')
    text(x + 32, y, t, 24, anchor='start', weight='bold')


a('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W, H, W, H))
a('<defs>')
for m, c in (('as', SON), ('ac', CTL), ('ap', PRJ)):
    a('<marker id="%s" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
      '<path d="M 0 0 L 10 5 L 0 10 z" fill="%s"/></marker>' % (m, c))
a('</defs>')
a('<rect width="%d" height="%d" fill="#fff"/>' % (W, H))

# ---------------- le contrôle (en haut)
box(20, 14, 1660, 180, fill='#f2f6fc', stroke=CTL, dash=True, r=14)
text(40, 40, 'Contrôle : ne traite pas le son, écrit la matrice M ou règle les paramètres', 22, anchor='start',
     weight='bold', color=CTL)
cy, ch = 60, 110
ctl = [(40, 190, 'Diffusions\nbanques, groupes,\nitems, morphing'), (245, 150, 'Hyper\nSlider'),
       (410, 150, 'Conf\nEditor'), (575, 200, 'MetaSurface\n+ trajectoire'), (790, 200, 'Sound Brush\n+ trajectoire')]
for x, w, t in ctl:
    box(x, cy, w, ch, t, stroke=CTL, size=21, color=CTL)
box(1060, cy, 600, ch, 'Modulateurs : Meta-Blocks A … H (LFO, Random, Math),\nméta-algorithmes ; règlent les volumes,\nles sources, les réverbérations', stroke=CTL, size=21, color=CTL)

# ---------------- le son
Y0, Y1 = 290, 760          # la bande du son
MY = 470                    # la ligne principale

# les entrées
box(20, 380, 110, 180, 'Entrées\n\npistes\nREAPER\n≤ 128\ncanaux', fill='#f4f4f4', size=21)
arrow([(130, MY), (178, MY)])

# 1 : les projecteurs (16 cartes empilées)
for k in (2, 1):
    box(180 + 12 * k, 300 - 12 * k, 360, 340, fill='#fafafa', stroke='#999', r=12)
box(180, 300, 360, 340, fill='#fff', r=12)
text(505, 328, '× 16', 24, weight='bold')
box(189, 410, 106, 120, 'Diffusion\nd’entrée', size=20)
box(312, 395, 96, 150, 'M', fill='#fdf3df', size=44, weight='bold')
text(360, 520, 'N × P', 20)
box(425, 410, 106, 120, 'Diffusion\nde sortie', size=20)
arrow([(295, MY), (310, MY)])
arrow([(408, MY), (423, MY)])
text(360, 590, 'état (Off, Active, Mute, Solo),\nvolume, temps de morphing', 20, color='#444')

# flèches du contrôle vers M
for x, w, t in ctl:
    arrow([(x + w / 2, cy + ch), (x + w / 2, 225), (360, 225)], color=CTL, dash=True, head=False)
arrow([(360, 225), (360, 393)], color=CTL, dash=True)

# 2 : les transferts
SX = 590
a('<path d="M 540 %g L %g %g" stroke="%s" stroke-width="2.5"/>' % (MY, SX - 10, MY, SON))
arrow([(SX - 10, MY), (SX - 10, 380), (SX + 18, 380)])
arrow([(SX - 10, MY), (SX - 10, 560), (SX + 18, 560)])
box(SX + 20, 330, 230, 100, 'Direct\ncanal k → sortie k', size=21)
box(SX + 20, 480, 300, 170, '', size=21)
text(SX + 170, 515, 'Source spatiale\n+ trajectoire', 21, weight='bold')
text(SX + 170, 600, 'points de la source →\nhaut-parleurs (positions) :\nlois Equal, Radius, DBAP', 20, color='#444')

# vers les réverbérations
RX = 1000
JX = 960
arrow([(SX + 250, 380), (JX, 380), (JX, MY)], head=False)
arrow([(SX + 320, 560), (JX, 560), (JX, MY)], head=False)

# 3 : les réverbérations (en parallèle)
SY = 345
arrow([(JX, MY), (JX, SY), (1224, SY)])
text(975, SY - 34, 'direct (dry,\npar projecteur)', 20, anchor='start', color='#444')
for i, n in enumerate('ABCD'):
    y = 395 + i * 80
    arrow([(JX, MY), (JX, y + 30), (RX - 2, y + 30)]) if i == 0 else arrow([(JX, y + 30), (RX - 2, y + 30)])
    box(RX, y, 170, 60, 'Reverb ' + n, size=21)
    arrow([(RX + 170, y + 30), (1200, y + 30)], head=False)
a('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="2.5"/>' % (JX, MY, JX, 395 + 3 * 80 + 30, SON))
text(1085, 730, 'envois A … D\n(par projecteur)', 20, color='#444')

# la somme (les retours des réverbérations par en dessous)
a('<line x1="1200" y1="%g" x2="1200" y2="400" stroke="%s" stroke-width="2.5"/>' % (395 + 3 * 80 + 30, SON))
arrow([(1200, 400), (1250, 400), (1250, SY + 26)])
text(1208, 470, 'retours', 20, anchor='start', color='#444')
a('<circle cx="1250" cy="%g" r="24" fill="#fff" stroke="%s" stroke-width="2.5"/>' % (SY, SON))
text(1250, SY + 1, 'Σ', 28, weight='bold')

# 4 : les sorties (un choix parmi 4)
OX, OW = 1420, 260
BX = 1395
arrow([(1274, SY), (1293, SY)])
box(1293, SY - 34, 84, 68, 'Limiter\nVU', size=19, r=6)
arrow([(1375, SY), (BX, SY)], head=False)
a('<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="2.5"/>' % (BX, SY, BX, 300 + 3 * 105 + 40, SON))
outs = [('Haut-parleurs\nde l’installation', False), ('Binaural\n(casque)', True),
        ('Réduction stéréo\n(2 micros)', True), ('Ambisonique\n(ordre 1, 2, 3 …)', True)]
for i, (t, p) in enumerate(outs):
    y = 300 + i * 105
    arrow([(BX, y + 40), (OX - 2, y + 40)], color=PRJ if p else SON, dash=p)
    box(OX, y, OW, 80, t, stroke=PRJ if p else SON, dash=p, size=20, color='#555' if p else '#111')
text(OX + OW / 2, 735, 'en développement :\nun point d’écoute mobile', 20, color=PRJ,
     style='italic')


# modulateurs -> projecteurs, sources, réverbérations
MX, MB = 1360, 252
arrow([(MX, cy + ch), (MX, MB), (880, MB), (880, 478)], color=CTL, dash=True)
arrow([(1150, MB), (1150, 393)], color=CTL, dash=True)
arrow([(880, MB), (480, MB), (480, 298)], color=CTL, dash=True)

# ---------------- les numéros des blocs
NY = 800
num(200, NY, 1, 'Projecteurs')
num(610, NY, 2, 'Transferts')
num(1000, NY, 3, 'Réverbérations')
num(1430, NY, 4, 'Sorties')
text(200, NY + 50, '16 projecteurs indépendants,\ndont les sorties s’additionnent', 20, anchor='start', color='#444')
text(610, NY + 50, 'vers les sorties directement,\nou par une source dans l’espace', 20, anchor='start', color='#444')
text(1000, NY + 50, 'en parallèle : le direct\net quatre envois', 20, anchor='start', color='#444')
text(1430, NY + 50, 'un choix parmi quatre', 20, anchor='start', color='#444')

# la légende
LY = 930
arrow([(200, LY), (270, LY)])
text(285, LY, 'le son', 21, anchor='start')
arrow([(420, LY), (490, LY)], color=CTL, dash=True)
text(505, LY, 'le contrôle', 21, anchor='start')
box(680, LY - 18, 60, 36, stroke=PRJ, dash=True, r=6)
text(755, LY, 'en développement', 21, anchor='start')

a('</svg>')
open(sys.argv[1], 'w').write('\n'.join(out))
