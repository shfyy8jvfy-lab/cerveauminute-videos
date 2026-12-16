"""Épisode 90 — Les Champs Phlégréens, le super-volcan sous Naples.
Sources :
- Protection civile italienne : éruption de l'Ignimbrite campanienne il y a ~39 000 ans (100-150 km3 de magma) ;
  Monte Nuovo (1538), cône d'environ 130 m ; zone rouge ~500 000 habitants ; alerte jaune.
- INGV (ingv.it) : caldeira d'environ 130 km2, partie marine comprise ; éruption de 1538 : environ une semaine ;
  éruption d'il y a ~40 000 ans = la plus violente de la région méditerranéenne.
- INGV Osservatorio Vesuviano (état actuel, automne 2026) + MeteoWeb (nov. 2026) : sol +170 cm environ depuis
  nov. 2005 à Pouzzoles ; alerte jaune (depuis déc. 2012).
- NPR / OPB (25 nov. 2025) : cendres sur l'Europe et une partie de la Russie, baisse des températures mondiales ;
  agitation actuelle plutôt liée aux gaz ; risque « pas nul ».
- CNN (9 nov. 2023, G. De Natale, INGV) : si éruption, le plus probable serait de type 1538, pas une super-éruption.
- Il Fatto Quotidiano (14 janv. 2026) : étude de l'université de Genève, éruption pas imminente.
"""
from engine import *

EPISODE = 90
BOOM_SCENE = 8
LEGENDE = """Épisode 90 : le super-volcan sous Naples 🌋🍕

Les Champs Phlégréens, à l'ouest de Naples, sont un immense volcan sans montagne. À Pouzzoles, le sol a monté d'environ 1,70 m depuis 2005 (mesures de l'INGV, l'institut italien de volcanologie). Mais les scientifiques ne voient pas d'éruption imminente, et si elle arrivait, la plus probable ressemblerait à celle de 1538 : petite, dangereuse sur place, mais pas la fin du monde.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #volcan #naples #champsphlégréens #géologie #science #vulgarisation #scienceenfrançais"""

DOUGH, CRUST, LAVA = '#f6dfae', '#dba255', '#ff6a1f'

# ---------- petits dessins ----------
def rrect(d, x0, y0, x1, y1, r, col):
    d.rounded_rectangle([s(x0), s(y0), s(x1), s(y1)], radius=s(r), fill=hexc(col))

def ctext_at(d, txt, cx, y, col, size=46, fp=FB):
    f = font(fp, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(col))

def dome_y(x, base, h, cx=540, w=300):
    return base - h * math.exp(-((x - cx) / w) ** 2)

def ground(d, base, h, col, bottom=960, cx=540, w=300, x0=90, x1=990):
    pts = [(s(x), s(dome_y(x, base, h, cx, w))) for x in range(x0, x1 + 1, 10)]
    d.polygon(pts + [(s(x1), s(bottom)), (s(x0), s(bottom))], fill=hexc(col))

def house(d, cx, y, w, h, col, roof='#c8452f', win='#ffe27a'):
    d.rectangle([s(cx - w / 2), s(y - h), s(cx + w / 2), s(y + 14)], fill=hexc(col))
    d.polygon([(s(cx - w * .62), s(y - h)), (s(cx), s(y - h - w * .5)), (s(cx + w * .62), s(y - h))], fill=hexc(roof))
    q = w * .14
    for kx in (-.22, .22):
        d.rectangle([s(cx + kx * w - q), s(y - h * .72), s(cx + kx * w + q), s(y - h * .72 + 2 * q)], fill=hexc(win))

HOUSES = [(190, 70, 80, '#f2c9a0'), (290, 80, 110, '#ffd98a'), (395, 74, 90, '#f6b8a0'), (495, 84, 130, '#ffe6c0'),
          (600, 76, 100, '#f2c9a0'), (700, 84, 120, '#f6b8a0'), (800, 72, 85, '#ffd98a'), (890, 70, 95, '#ffe6c0')]
def town(d, base, h, t=0, shake=0):
    for i, (x, w, hh, c) in enumerate(HOUSES):
        house(d, x + shake * math.sin(t * 42 + i * 2), dome_y(x, base, h), w, hh, c)

def volcano(d, cx, base, w, h, col, crater=.22):
    d.polygon([(s(cx - w), s(base)), (s(cx - w * crater), s(base - h)), (s(cx + w * crater), s(base - h)), (s(cx + w), s(base))], fill=hexc(col))

def pizza(d, cx, cy, r, flat=1.0, rot=0.0):
    def el(x, y, q, c): d.ellipse([s(x - q), s(y - q * flat), s(x + q), s(y + q * flat)], fill=hexc(c))
    el(cx, cy, r, CRUST); el(cx, cy, r * .84, '#d8402c')
    for i in range(6):
        a = rot + i * math.pi / 3; q = r * (.5 if i % 2 else .34)
        el(cx + q * math.cos(a), cy + q * math.sin(a) * flat, r * .17, '#fff6e0')
    for i in range(3):
        a = rot + .5 + i * 2.1
        el(cx + r * .62 * math.cos(a), cy + r * .62 * math.sin(a) * flat, r * .09, '#3f9b4a')

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#17243f'); header(d, hexc('#ffc59a'))
    for i, (x, y, r, ph) in enumerate(STARS[:70]):
        if 260 < y < 620: circle(d, x, y, r, fill=hexc('#ffffff', int(150 + 90 * math.sin(t * 2 + ph * 6))))
    h = 60 * ease(t / 2.2)
    ground(d, 780, h, '#6b4632', x0=0, x1=1080)
    town(d, 780, h)
    r = 60 + 45 * ease(t / 2.2) + 5 * math.sin(t * 5)
    d.ellipse([s(540 - r * 3), s(890 - r * .55), s(540 + r * 3), s(890 + r * .55)], fill=hexc(LAVA))
    d.ellipse([s(540 - r * 2.1), s(890 - r * .34), s(540 + r * 2.1), s(890 + r * .34)], fill=hexc('#ffc93c'))
    text_block(img, ["Et si un super-volcan se réveillait… juste sous une ville ?"], t, 1070, '#ffffff', size=80)

def sc_hollow(img, d, t, D):
    bg(d, '#0f4c5c'); header(d, hexc('#b5edf5'))
    volcano(d, 270, 800, 170, 300, '#c9845a'); ctext_at(d, "volcan classique", 270, 850, '#b5edf5', 42)
    k = ease((t - .7) / .5)
    if k > 0:
        y = 640
        pts = [(540, y), (600, y), (655, y + 150 * k), (905, y + 150 * k), (960, y), (1020, y), (1020, 800), (540, 800)]
        d.polygon([(s(a), s(b)) for a, b in pts], fill=hexc('#ff9d5c'))
        for i, x in enumerate((700, 780, 860)): house(d, x, y + 136 * k, 46, 50, '#ffe6c0')
        ctext_at(d, "lui", 780, 850, '#ffc59a', 42)
    text_block(img, ["À Naples, on connaît le Vésuve. Mais son voisin n'a pas de montagne :",
                     ("c'est un creux géant, plus vaste que Paris.", 1.5)], t, 1040, '#ffffff', size=66)

def sc_people(img, d, t, D):
    bg(d, '#4b1d6b'); header(d, hexc('#e3c2ff'))
    cols = ['#f2c9a0', '#ffd98a', '#f6b8a0', '#ffe6c0']
    for i in range(24):
        k = ease((t - .1 - ((i * 7) % 24) * .05) / .25)
        if k > 0: house(d, 190 + (i % 6) * 140, 455 + (i // 6) * 95, 64 * k, 44 * k, cols[(i * 5 + i // 6) % 4])
    k = ease((t - .9) / .35)
    ctext(d, "500 000 habitants", 835, 88, '#ffd98a', FBK, k)
    text_block(img, ["Il s'appelle les Champs Phlégréens.", ("Et un demi-million de gens vivent dans sa zone la plus risquée.", 1.1)], t, 1040, '#ffffff', size=68)

def sc_dough(img, d, t, D):
    bg(d, '#8a2f1d'); header(d, hexc('#ffd0b8'))
    rrect(d, 120, 880, 960, 915, 12, '#5a1c10')
    k = ease((t - .4) / 2.4)
    w, h = 270 + 50 * k, 100 + 290 * k + 6 * math.sin(t * 4)
    d.pieslice([s(540 - w), s(880 - h), s(540 + w), s(880 + h)], 180, 360, fill=hexc(DOUGH))
    for i, (a, b) in enumerate([(-.45, .35), (.1, .62), (.5, .3), (-.1, .25), (.32, .5)]):
        circle(d, 540 + a * w, 880 - b * h, 12 + 14 * k, fill=hexc('#e6c88c'))
    for x in (-.75, .8): circle(d, 540 + x * 480, 868, 12, fill=hexc(DOUGH))
    text_block(img, ["Son comportement préféré ? Gonfler.", ("Comme une pâte à pizza.", 1.3)], t, 1070, '#ffffff', size=78)

def sc_rise(img, d, t, D):
    bg(d, '#0b3c7a'); header(d, hexc('#b8d8ff'))
    k = ease((t - .3) / 1.8); m = 1.7 * k
    U = 270   # pixels par metre
    y = 880 - m * U
    d.rectangle([s(90), s(880), s(560), s(950)], fill=hexc('#6b4632'))
    d.rectangle([s(90), s(y), s(560), s(890)], fill=hexc(DOUGH))
    rrect(d, 90, y - 10, 560, y + 12, 8, '#5cc77a')
    # règle
    rrect(d, 600, 380, 660, 880, 8, '#ffffff')
    for i in range(18):
        yy = 880 - i * 27
        line(d, [(600, yy), (600 + (36 if i % 5 == 0 else 20), yy)], '#0b3c7a', 4)
    d.polygon([(s(672), s(y)), (s(708), s(y - 22)), (s(708), s(y + 22))], fill=hexc('#ffd84d'))
    ctext_at(d, f"+{m:.2f} m".replace('.', ','), 868, max(380, y - 42), '#ffd84d', 72, FBK)
    ctext_at(d, "depuis 2005", 868, max(380, y - 42) + 90, '#b8d8ff', 44)
    text_block(img, ["À Pouzzoles, près de Naples, le sol est monté d'environ 1,70 m en vingt ans.",
                     ("La taille d'un adulte.", 1.9)], t, 1050, '#ffffff', size=68)

def sc_why(img, d, t, D):
    bg(d, '#24163d'); header(d, hexc('#d2b8ff'))
    h = 55 + 8 * math.sin(t * 2.5)
    ground(d, 560, h, '#7a5238', bottom=980, x0=0, x1=1080)
    town(d, 560, h)
    d.ellipse([s(220), s(850), s(860), s(970)], fill=hexc(LAVA)); d.ellipse([s(320), s(880), s(760), s(945)], fill=hexc('#ffc93c'))
    for i in range(16):
        p = (t * .45 + i * .137) % 1
        x = 540 + (i * 67 % 360 - 180) * (1 - .25 * p); y = 850 - 235 * p
        circle(d, x, y, 9 + (i % 3) * 5, fill=hexc('#e9dcff', int(230 * min(1, (1 - p) * 3))))
    text_block(img, ["Dessous, il y a du magma (de la roche fondue).", ("Et surtout des gaz brûlants, qui poussent vers le haut.", 1.3)], t, 1050, '#ffffff', size=68)

def sc_past(img, d, t, D):
    bg(d, '#e8b04a'); header(d, hexc('#5a3c08'))
    ctext(d, "– 40 000 ANS", 320, 104, '#7a2410', FBK, ease((t - .1) / .4))
    d.polygon([(s(x), s(y)) for x, y in ((90, 940), (270, 800), (400, 850), (680, 850), (810, 800), (990, 940))], fill=hexc('#8a4a24'))
    k = ease((t - .7) / 1.2)
    for i in range(9):
        circle(d, 540 + 14 * math.sin(i * 2 + t * 2), 850 - i * 32 * k, 52 + 5 * i * k, fill=hexc('#6b5a55'))
    for j in range(9):
        circle(d, 540 + (j - 4) * 78 * k, 580 + 10 * math.sin(t * 2 + j), 62 * k + 4, fill=hexc('#7d6c66'))
    text_block(img, ["Et un jour, il a vraiment explosé. Des cendres sont tombées jusqu'en Russie."], t, 1060, '#3a2604', size=72)

random.seed(21)
ASH = [(random.uniform(0, 1080), random.uniform(0, 660), random.uniform(4, 9), random.uniform(60, 140)) for _ in range(110)]
def sc_boom(img, d, t, D):
    bg(d, '#3a0a0e'); header(d, hexc('#ffc0b8'))
    sh = 8 * math.sin(t * 45) * max(0, 1 - t)
    k = ease(t / 1.2)
    circle(d, 540 + sh, 640, 250, fill=hexc('#3f8fe0'))
    for x, y, a, b in ((430, 560, 110, 80), (640, 700, 100, 85), (590, 480, 70, 40)):
        d.ellipse([s(x - a + sh), s(y - b), s(x + a + sh), s(y + b)], fill=hexc('#5cc77a'))
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(ov)
    R = 265 * ease(t / 2.6)
    dd.ellipse([s(540 + sh - 262), s(378), s(540 + sh + 262), s(902)], fill=(50, 40, 42, int(200 * ease(t / 2.8))))
    img.alpha_composite(ov); d = ImageDraw.Draw(img)
    for i in range(10):
        a = i * math.pi / 5 + t * .3
        circle(d, 515 + sh + R * .5 * math.cos(a), 540 + R * .35 * math.sin(a), 20 + 45 * k, fill=hexc('#75645f', 230))
    circle(d, 515 + sh, 540, 26 + 6 * math.sin(t * 9), fill=hexc(LAVA))
    for x, y, r, v in ASH:
        circle(d, x + 10 * math.sin(t * 2 + x), 300 + (y + v * t) % 660, r, fill=hexc('#b5a7a3', int(220 * k)))
    text_block(img, ["S'il recommençait aussi fort : ciel noir, cendres sur l'Europe…", ("et toute la planète qui se refroidit.", 1.5)], t, 1050, '#ffffff', size=72)

def sc_joke(img, d, t, D):
    bg(d, '#ffd9c2'); header(d, hexc('#8a3a20'))
    # four à pizza
    d.pieslice([s(230), s(330), s(850), s(1190)], 180, 360, fill=hexc('#b5573a'))
    rrect(d, 200, 745, 880, 800, 14, '#7a3320')
    d.pieslice([s(360), s(480), s(720), s(1010)], 180, 360, fill=hexc('#3a120a'))
    for i in range(5):
        hh = 55 + 28 * math.sin(t * 8 + i * 1.7); x = 420 + i * 60
        d.polygon([(s(x - 32), s(745)), (s(x), s(745 - hh * 1.7)), (s(x + 32), s(745))], fill=hexc(LAVA))
        d.polygon([(s(x - 16), s(745)), (s(x), s(745 - hh)), (s(x + 16), s(745))], fill=hexc('#ffc93c'))
    u = ease((t - .3) / .8)
    pizza(d, 540, 880 + 40 * (1 - u), 190 * (.5 + .5 * u), flat=.4, rot=t * .3)
    text_block(img, ["À Naples, normalement,", ("seule la pizza a le droit de gonfler au-dessus d'un feu.", .9)], t, 1060, '#4a1a0c', size=72)

def sc_1538(img, d, t, D):
    bg(d, '#123524'); header(d, hexc('#a8f0c0'))
    k = ease((t - .5) / 1.6)
    rrect(d, 90, 860, 990, 880, 6, '#5cc77a')
    volcano(d, 540, 862, 60 + 270 * k, 10 + 270 * k, '#4f9a5c', crater=.25)
    if k > .3:
        for i in range(4):
            p = (t * .5 + i / 4) % 1
            circle(d, 540 + 22 * math.sin(i * 2 + t), 862 - 270 * k - 100 * p, 18 + 24 * p, fill=hexc('#d7e6da', int(190 * (1 - p))))
    house(d, 170, 862, 62, 62, '#ffe6c0'); house(d, 910, 862, 62, 62, '#ffd98a')
    ctext(d, "1538", 310, 130, '#ffd84d', FBK, ease((t - .1) / .4))
    ctext(d, "colline : environ 130 m", 905, 44, '#a8f0c0', FM, ease((t - 1.3) / .4))
    text_block(img, ["Mais sa dernière éruption a duré une semaine… et laissé une colline.", ("Un village détruit, pas une civilisation.", 1.9)], t, 1040, '#ffffff', size=68)

def sc_science(img, d, t, D):
    bg(d, '#000000'); header(d, hexc('#9a9aa8'))
    rows = [("signe d'éruption imminente", "AUCUN", '#5cdb8a'), ("petite, un jour", "POSSIBLE", '#ffd84d'), ("fin du monde", "TRÈS PEU PROBABLE", '#5cdb8a')]
    for i, (a, b, c) in enumerate(rows):
        k = ease((t - .2 - i * .6) / .35); y = 350 + i * 205
        ctext(d, a, y, 46, '#b0b0bc', FM, k); ctext(d, b, y + 55, 84, c, FBK, k)
    text_block(img, [("S'il se réveille, les volcanologues s'attendent plutôt à une éruption comme en 1538.", 1.6)], t, 1060, '#ffffff', size=68)

def sc_alert(img, d, t, D):
    bg(d, '#2b2a5a'); header(d, hexc('#cfccff'))
    cols = [('#2ecc71', 'vert'), ('#ffd21f', 'jaune'), ('#ff8c1f', 'orange'), ('#ff4040', 'rouge')]
    for i, (c, n) in enumerate(cols):
        x = 195 + i * 230; on = i == 1
        r = 95 + (7 * math.sin(t * 5) if on else 0) if on else 72
        if on: circle(d, x, 600, r + 24, fill=hexc(c, 255)); circle(d, x, 600, r + 12, fill=hexc('#2b2a5a'))
        circle(d, x, 600, r, fill=hexc(c) if on else tuple(int(int(c[j:j+2], 16) * .35 + q * .65) for j, q in ((1, 43), (3, 42), (5, 90))) + (255,))
        ctext_at(d, n, x, 755, '#ffffff' if on else '#8d8bc0', 46)
    text_block(img, ["Le volcan est surveillé jour et nuit.", ("Niveau d'alerte : jaune, depuis 2012. Attention, mais pas panique.", 1.1)], t, 1050, '#ffffff', size=70)

sc_title = scene_title(["NAPLES", "GONFLE"], "Scénario d'extinction n°90", color='#b3381b')
sc_end = scene_end("Bref : le sol monte doucement. Et vos impôts, eux, tomberont quand même.", color='#b3381b')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_hollow, 4.4), (sc_people, 4.0), (sc_dough, 3.4), (sc_rise, 4.4),
    (sc_why, 4.0), (sc_past, 3.6), (sc_boom, 4.0), (sc_joke, 3.8), (sc_1538, 4.6),
    (sc_science, 4.4), (sc_alert, 4.2), (sc_end, 4.4),
]

