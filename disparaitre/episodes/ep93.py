"""Épisode 93 — Mythe : le « Jour noir » du 19 mai 1780.
Sources :
- Wikipédia (EN), « New England's Dark Day » : 19 mai 1780 ; à Cambridge (Mass.) obscurité entre 10 et 11 h, jusqu'au
  milieu de la nuit suivante ; bougies nécessaires dès midi ; grenouilles et coqs actifs à 14 h à Ipswich ; Lune rouge ;
  cause admise : fumée de feux de forêt + brouillard épais + nuages.
- WGBH (2015) : poules retournées au perchoir, foule dans les églises, crainte du Jugement dernier, Abraham Davenport,
  le Soleil se lève le lendemain matin.
- Université du Missouri (McMurry, Guyette et al., 2007 ; ScienceDaily / EurekAlert 2008) : cicatrices de feu dans les
  cernes d'arbres des Algonquin Highlands (Ontario), incendie majeur à des centaines de km.
- NASA Earth Observatory / presse, juin 2023 : fumée des feux canadiens, ciel orange à New York.
Choix prudents : « très probablement » pour la cause ; citation de Davenport résumée (plusieurs versions existent).
"""
from engine import *

EPISODE = 93
BOOM_SCENE = 6
LEGENDE = """Épisode 93 : le Jour noir de 1780, quand la nuit est tombée à midi 🕯️🌑

Le 19 mai 1780, dans le nord-est des États-Unis, il a fait si sombre en pleine journée que beaucoup ont cru au Jugement dernier. Le coupable le plus probable : la fumée d'immenses feux de forêt au Canada, mêlée au brouillard et aux nuages. Des chercheurs de l'université du Missouri en ont retrouvé la trace dans des cicatrices d'arbres en Ontario.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #journoir #histoire #feuxdeforet #mythe #science #vulgarisation #scienceenfrançais"""

# ---------- petits dessins ----------
def rrect(d, x0, y0, x1, y1, r, col):
    d.rounded_rectangle([s(x0), s(y0), s(x1), s(y1)], radius=s(r), fill=hexc(col))

def ell(d, x0, y0, x1, y1, col):
    d.ellipse([s(x0), s(y0), s(x1), s(y1)], fill=hexc(col))

def poly(d, pts, col):
    d.polygon([(s(x), s(y)) for x, y in pts], fill=hexc(col))

def at(d, txt, cx, y, col, size=46, fp=FB, a=1.0):
    f = font(fp, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(col, int(255 * max(0, min(1, a)))))

def mix(a, b, k):
    k = max(0, min(1, k)); A, B = hexc(a), hexc(b)
    return '#%02x%02x%02x' % tuple(int(A[i] + (B[i] - A[i]) * k) for i in range(3))

def glow(img, cx, cy, r, col, a=70):
    """Halo translucide."""
    L = Image.new('RGBA', img.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(L)
    for i in range(4): circle(dd, cx, cy, r * (1 - i * .2), fill=hexc(col, int(a * (i + 1) / 4)))
    img.alpha_composite(L)

def candle(d, cx, base, k=1.0, t=0.0, h=230, lit=1.0, wax='#fff3d6'):
    """Bougie : fil rouge de l'épisode."""
    ell(d, cx - 105 * k, base - 22 * k, cx + 105 * k, base + 22 * k, '#b8862e')
    rrect(d, cx - 44 * k, base - h * k, cx + 44 * k, base, 14 * k, wax)
    rrect(d, cx - 44 * k, base - h * k, cx - 18 * k, base - h * k + 85 * k, 13 * k, '#e8d3a0')
    y = base - h * k
    line(d, [(cx, y), (cx, y - 30 * k)], '#2a1a10', 8 * k)
    if lit > 0:
        w = 9 * math.sin(t * 9) * k; q = k * lit
        for sc_, c in ((1, '#ff9a2e'), (.58, '#fff0a0')):
            b = y - 14 * k
            ell(d, cx - 36 * q * sc_, b - 75 * q * sc_, cx + 36 * q * sc_, b, c)
            poly(d, [(cx - 33 * q * sc_, b - 48 * q * sc_), (cx + 33 * q * sc_, b - 48 * q * sc_), (cx + w, b - 140 * q * sc_)], c)

def sun(d, cx, cy, r, col, t=0, rays=True):
    if rays:
        for i in range(12):
            a = i * math.pi / 6 + t * .25
            line(d, [(cx + (r + 28) * math.cos(a), cy + (r + 28) * math.sin(a)), (cx + (r + 75) * math.cos(a), cy + (r + 75) * math.sin(a))], col, 18)
    circle(d, cx, cy, r, fill=hexc(col))

def cloud(d, cx, cy, k, col):
    for x, y, r in ((-170, 25, 75), (-80, -30, 105), (40, -45, 120), (150, 15, 88)):
        circle(d, cx + x * k, cy + y * k, r * k, fill=hexc(col))
    rrect(d, cx - 240 * k, cy + 10 * k, cx + 235 * k, cy + 102 * k, 45 * k, col)

def house(d, x, y, k, wall, roof, win):
    rrect(d, x - 100 * k, y - 150 * k, x + 100 * k, y, 4, wall)
    poly(d, [(x - 125 * k, y - 145 * k), (x, y - 255 * k), (x + 125 * k, y - 145 * k)], roof)
    for a in (-48, 48): rrect(d, x + (a - 25) * k, y - 110 * k, x + (a + 25) * k, y - 55 * k, 4, win)

def person(d, cx, cy, col, k=1.0):
    circle(d, cx, cy - 46 * k, 26 * k, fill=hexc(col))
    rrect(d, cx - 34 * k, cy - 14 * k, cx + 34 * k, cy + 60 * k, 26 * k, col)

def fir(d, x, y, k, col):
    rrect(d, x - 10 * k, y - 40 * k, x + 10 * k, y, 2, '#3a2012')
    for i in range(3):
        poly(d, [(x - (85 - i * 18) * k, y - (30 + i * 62) * k), (x + (85 - i * 18) * k, y - (30 + i * 62) * k), (x, y - (150 + i * 62) * k)], col)

def flame(d, x, y, k, t):
    w = 12 * math.sin(t * 8 + x) * k
    for q, c in ((1, '#ff5a1f'), (.58, '#ffd23f')):
        ell(d, x - 48 * k * q, y - 95 * k * q, x + 48 * k * q, y, c)
        poly(d, [(x - 45 * k * q, y - 62 * k * q), (x + 45 * k * q, y - 62 * k * q), (x + w, y - 185 * k * q)], c)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    k = max(0, min(1, (t - .5) / 1.6))
    bg(d, mix('#ffc93c', '#b07a1e', k)); header(d, hexc('#4a2f00'))
    sun(d, 540, 620, 170, '#fff4c2', t)
    cloud(d, -330 + 800 * ease(k), 650, 1.5, '#4a4038'); cloud(d, 1400 - 740 * ease(k), 570, 1.4, '#2f2823')
    text_block(img, ["Et si la nuit tombait…", ("…en plein midi ?", 1.2)], t, 1070, '#2e1c00', size=90)

def sc_dark(img, d, t, D):
    k = (t - .6) / 2.4
    bg(d, mix('#5aa9e0', '#1f3347', k)); header(d, hexc('#e4f3ff'))
    sun(d, 800, 450, 75, mix('#ffe26a', '#6b5a3a', k), t, k < .45)
    cloud(d, 260 + 90 * t, 470, .9, mix('#ffffff', '#1a2632', k))
    cloud(d, 1100 - 60 * t, 500, 1.0, mix('#e8eef4', '#141e28', k))
    rrect(d, 0, 880, 1080, 975, 0, mix('#5c9a4a', '#16261a', k))
    for x, q in ((230, 1.0), (540, 1.2), (850, 1.0)):
        house(d, x, 885, q, mix('#f3e0c0', '#4a4a50', k), mix('#b5483a', '#33201f', k), mix('#7a5a3a', '#ffd25a', (t - 2) / .6))
    text_block(img, ["19 mai 1780, nord-est des États-Unis.", ("Dans la matinée, le ciel s'assombrit. Et ça ne s'arrête pas.", 1.4)], t, 1050, '#ffffff', size=72)

def sc_noon(img, d, t, D):
    bg(d, '#5a3a78')
    glow(img, 770, 590, 260, '#ffc14a', 80); header(d, hexc('#e6d2ff'))
    circle(d, 330, 640, 205, fill=hexc('#2e1c42')); circle(d, 330, 640, 180, fill=hexc('#fff6e6'))
    for i in range(12):
        a = i * math.pi / 6; line(d, [(330 + 145 * math.cos(a), 640 + 145 * math.sin(a)), (330 + 165 * math.cos(a), 640 + 165 * math.sin(a))], '#2e1c42', 9)
    q = 1 - ease(t / 1.0)
    for L, w, sp in ((90, 18, 1.2), (135, 11, 5)):
        a = -math.pi / 2 - q * sp; line(d, [(330, 640), (330 + L * math.cos(a), 640 + L * math.sin(a))], '#2e1c42', w)
    circle(d, 330, 640, 14, fill=hexc('#d0433a'))
    candle(d, 770, 900, 1.15, t, lit=ease((t - .9) / .4))
    text_block(img, ["À midi, on ne voit plus assez clair.", ("Il faut allumer les bougies.", 1.2)], t, 1060, '#ffffff', size=80)

def sc_hens(img, d, t, D):
    bg(d, '#1f6f6a'); header(d, hexc('#bdf0ea'))
    line(d, [(90, 745), (990, 745)], '#5a3418', 30)
    for x in (150, 930): line(d, [(x, 745), (x, 960)], '#5a3418', 26)
    for i, (x, c) in enumerate(((270, '#f4ead8'), (540, '#c9713a'), (810, '#f4ead8'))):
        y = 640 + 7 * math.sin(t * 2 + i) - 160 * (1 - ease((t - i * .2) / .5)); dk = mix(c, '#000000', .22)
        for a in (-20, 20): line(d, [(x + a, y + 50), (x + a, 735)], '#f0a830', 9)
        poly(d, [(x + 55, y - 20), (x + 150, y - 85), (x + 110, y + 40)], dk)
        ell(d, x - 95, y - 70, x + 105, y + 75, c); circle(d, x - 70, y - 80, 48, fill=hexc(c))
        ell(d, x - 25, y - 25, x + 70, y + 40, dk)
        for a in (-92, -70, -48): circle(d, x + a, y - 128, 15, fill=hexc('#d8342c'))
        poly(d, [(x - 112, y - 88), (x - 112, y - 62), (x - 148, y - 72)], '#f0a830')
        d.arc([s(x - 96), s(y - 98), s(x - 62), s(y - 72)], 10, 170, fill=hexc('#1a1a1a'), width=s(6))
        z = (t * .6 + i * .33) % 1; at(d, "z", x - 90 + 40 * z, y - 180 - 110 * z, '#ffffff', 40 + 30 * z, FB, 1 - z)
    text_block(img, ["Les poules vont se coucher.", ("À 14 h, les grenouilles chantent comme en pleine nuit.", 1.3)], t, 1050, '#ffffff', size=76)

def sc_church(img, d, t, D):
    bg(d, '#8c2f4f'); header(d, hexc('#ffd0de'))
    rrect(d, 0, 890, 1080, 975, 0, '#4a1428')
    rrect(d, 690, 600, 1000, 895, 4, '#f3e6d8'); poly(d, [(665, 605), (845, 480), (1025, 605)], '#5a2a3a')
    rrect(d, 785, 420, 905, 600, 4, '#f3e6d8'); poly(d, [(765, 425), (845, 290), (925, 425)], '#5a2a3a')
    rrect(d, 795, 720, 895, 895, 45, '#ffc14a')
    sw = 10 * math.sin(t * 7); poly(d, [(845 + sw * .3, 465), (815 + sw, 535), (875 + sw, 535)], '#c99a2e')
    for i in range(6):
        x = 90 + i * 105 + 45 * t; y = 835 + 7 * abs(math.sin(t * 6 + i))
        if x < 760:
            person(d, x, y, ('#f7c8a0', '#e89bb0', '#ffe0c0')[i % 3], 1.0)
    text_block(img, ["Les gens se ruent dans les églises.", ("Pour beaucoup, c'est le Jugement dernier.", 1.4)], t, 1060, '#ffffff', size=80)

def sc_boom(img, d, t, D):
    bg(d, '#050507')
    k = ease((t - 1.9) / .8)
    if k > 0: glow(img, 540, 560, 290, '#c0281c', int(70 * k))
    header(d, hexc('#8a8a96'))
    if k > 0:
        c = mix('#050507', '#c8372a', k); circle(d, 540, 560, 165, fill=hexc(c))
        for x, y, r in ((490, 510, 32), (600, 600, 42), (580, 480, 20), (475, 625, 24)): circle(d, x, y, r, fill=hexc(mix('#050507', '#9c2a20', k)))
    for x, q in ((200, .8), (430, 1.0), (680, .85), (900, 1.0)): house(d, x, 930, q, '#15151b', '#0e0e12', '#ffbe3d')
    rrect(d, 0, 925, 1080, 975, 0, '#101014')
    text_block(img, ["L'obscurité dure jusqu'au milieu de la nuit.", ("Puis la Lune apparaît. Rouge sang.", 1.9)], t, 1060, '#ffffff', size=80)

def sc_davenport(img, d, t, D):
    bg(d, '#2d4a9c')
    glow(img, 540, 480, 270, '#ffd06a', 85); header(d, hexc('#cfdcff'))
    candle(d, 540, 790, 1.25, t)
    rrect(d, 120, 785, 960, 835, 10, '#8a5228'); rrect(d, 170, 835, 220, 960, 4, '#6b3d1c'); rrect(d, 860, 835, 910, 960, 4, '#6b3d1c')
    for x in (215, 735):
        poly(d, [(x + 15, 735), (x + 150, 735), (x + 165, 785), (x, 785)], '#fff6e6')
        for j in range(3): line(d, [(x + 28, 748 + j * 12), (x + 138, 748 + j * 12)], '#a8a090', 4)
    text_block(img, ["Au Connecticut, des élus veulent rentrer chez eux.", ("L'un d'eux, Abraham Davenport, refuse : « Qu'on apporte des bougies ! »", 1.4)], t, 1030, '#ffffff', size=70)

def sc_joke(img, d, t, D):
    bg(d, '#ff8f6b'); header(d, hexc('#5c1c08'))
    rrect(d, 210, 350, 870, 930, 34, '#ffffff'); rrect(d, 210, 350, 870, 470, 34, '#d0433a'); rrect(d, 210, 430, 870, 470, 0, '#d0433a')
    at(d, "19 MAI", 540, 375, '#ffffff', 62, FBK)
    for i, (h, txt) in enumerate((("10 h", "Réunion"), ("12 h", "Fin du monde"), ("14 h", "Réunion (suite)"))):
        k = ease((t - .3 - i * .45) / .3); y = 510 + i * 135
        if k > 0:
            c = ('#dbe6ff', '#2a2a34', '#dbe6ff')[i]; tx = ('#20305c', '#ffffff', '#20305c')[i]
            rrect(d, 400, y, 400 + 435 * k, y + 108, 18, c)
            at(d, h, 305, y + 30, '#7a6a64', 42)
            if k > .9: at(d, txt, 617, y + 30, tx, 46)
    text_block(img, ["Même la fin du monde…", ("…n'a pas réussi à annuler une réunion.", 1.6)], t, 1070, '#431405', size=82)

def sc_fire(img, d, t, D):
    bg(d, '#3d5a3a')
    for i in range(9):
        p = (t * .22 + i / 9) % 1
        circle(d, 200 + 900 * p, 620 - 165 * p ** .7 + 20 * math.sin(i * 2 + t), 50 + 75 * p, fill=hexc(mix('#8a8378', '#4a4742', p)))
    rrect(d, 0, 0, 1080, 285, 0, '#3d5a3a'); header(d, hexc('#d6f0c8'))
    rrect(d, 0, 900, 1080, 975, 0, '#1e2e1c')
    for x, k in ((90, .95), (240, 1.15), (400, 1.0)): fir(d, x, 910, k, '#17301a')
    for x, k in ((40, .8), (165, 1.1), (320, 1.0), (460, .85)): flame(d, x, 915, k, t)
    house(d, 920, 905, .75, '#cfc4b0', '#6b3a2e', '#ffd25a')
    text_block(img, ["Le coupable ? Très probablement la fumée de gros feux de forêt au Canada.", ("À des centaines de kilomètres, avec brouillard et nuages en plus.", 1.8)], t, 1030, '#ffffff', size=66)

def sc_rings(img, d, t, D):
    bg(d, '#e9d2a0'); header(d, hexc('#5c3a14'))
    circle(d, 540, 630, 310, fill=hexc('#5c3618'))
    n = 9
    for i in range(n):
        r = 285 - i * 31; circle(d, 540, 630, r, fill=hexc('#d9a55e' if i % 2 else '#eec184'))
    circle(d, 540, 630, 14, fill=hexc('#8a5628'))
    k = ease((t - 1.2) / .5)
    if k > 0:
        d.arc([s(540 - 200), s(430), s(740), s(830)], -60, -60 + 75 * k, fill=hexc('#1c0f08'), width=s(30))
        if k > .8:
            pr = 4 * math.sin(t * 5)
            line(d, [(730, 545), (830, 440)], '#d0331f', 9)
            rrect(d, 765 - pr, 340 - pr, 985 + pr, 440 + pr, 24, '#d0331f'); at(d, "1780", 875, 354, '#ffffff', 64, FBK)
    text_block(img, ["Un gros indice se cache dans des troncs d'arbres, en Ontario.", ("Des cicatrices de brûlure, datées de 1780.", 1.4)], t, 1050, '#3a210a', size=74)

def sc_ny(img, d, t, D):
    bg(d, '#f07a1c'); header(d, hexc('#4a1c00'))
    circle(d, 780, 450, 80, fill=hexc('#ffd9a0'))
    for lay, (c, y0) in enumerate((('#d0620f', 560), ('#9a430a', 660))):
        for i in range(8):
            h = [60, 190, 110, 250, 80, 170, 220, 100][(i * 3 + lay * 2) % 8]
            rrect(d, i * 140 - 20 + lay * 30, y0 + 130 - h, i * 140 + 95 + lay * 30, 975, 4, c)
    L = Image.new('RGBA', img.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(L)
    for i in range(6): dd.rounded_rectangle([s(-300 + i * 190 + 40 * t), s(480 + i * 75), s(300 + i * 190 + 40 * t), s(530 + i * 75)], radius=s(25), fill=hexc('#ffc27a', 95))
    img.alpha_composite(L)
    text_block(img, ["C'est encore arrivé en juin 2023.", ("La fumée du Canada a rendu le ciel de New York orange.", 1.2)], t, 1060, '#2e1000', size=78)

def sc_verdict(img, d, t, D):
    k = ease((t - .3) / 1.5)
    bg(d, '#2a9fd8'); header(d, hexc('#dff5ff'))
    sun(d, 540, 800 - 190 * k, 150, '#ffe04a', t)
    cloud(d, 330 - 190 * k, 640, 1.0, '#5c6670'); cloud(d, 760 + 190 * k, 700, 1.0, '#5c6670')
    rrect(d, 0, 900, 1080, 975, 0, '#3f8f4a')
    text_block(img, ["La fumée peut cacher le Soleil. Elle ne peut pas l'éteindre.", ("Le lendemain matin, il s'est levé comme d'habitude.", 1.7)], t, 1040, '#06283a', size=74)

sc_title = scene_title(["LE JOUR", "NOIR"], "Scénario d'extinction n°93", color='#17171d')
sc_end = scene_end("Bref : même dans le noir complet, vous devrez payer vos impôts. À la bougie.", color='#b3121b')

SCENES = [
    (sc_hook, 3.0), (sc_title, 2.4), (sc_dark, 4.4), (sc_noon, 3.6), (sc_hens, 3.9), (sc_church, 3.8),
    (sc_boom, 4.4), (sc_davenport, 4.8), (sc_joke, 3.9), (sc_fire, 5.0), (sc_rings, 4.2), (sc_ny, 4.0),
    (sc_verdict, 4.4), (sc_end, 4.2),
]
