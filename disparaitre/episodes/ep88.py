"""Épisode 88 — L'étoile Gliese 710 qui frôlera le système solaire dans 1,3 million d'années.
Sources :
- Bailer-Jones 2022 (Gaia DR3, arXiv 2207.06258) : passage médian à 0,0636 parsec (0,0595-0,0678 à 90 %), soit
  environ 13 100 fois la distance Terre-Soleil, dans environ 1,3 million d'années.
- Berski & Dybczynski, A&A 2016 : 0,61 masse solaire ; éclat V = -2,7 au plus près (plus brillante que Jupiter et
  que toutes les planètes sauf Vénus, plus de 3 fois Sirius) ; une dizaine de comètes par an pendant 3-4 millions
  d'années, pic environ 1 million d'années après ; pas d'influence notable sur l'orbite des planètes.
- ESA, « Close encounters of the stellar kind » (2017) : 60 % de la masse du Soleil, 50 000 km/h ; traverse le
  nuage d'Oort ; pluie de comètes possible mais pas certaine, ni que la Terre soit sur leur chemin.
- Universe Today (2021 ; étude « stellar flybys and GJ 710 ») : naine orange, à 62 années-lumière, constellation du
  Serpent ; un passage plus proche que celui-là n'arrive qu'environ une fois tous les 50 millions d'années.
- Neptune : environ 30 fois la distance Terre-Soleil (donc 13 100 / 30 = plus de 400 fois plus loin).
"""
from engine import *

EPISODE = 88
BOOM_SCENE = 9
LEGENDE = """Épisode 88 : l'étoile qui nous fonce dessus ⭐☄️

Gliese 710 est une petite étoile orange, à 62 années-lumière d'ici. Dans environ 1,3 million d'années, elle traversera la bordure glacée du système solaire, à environ 13 000 fois la distance Terre-Soleil (mesures du satellite Gaia). Elle pourrait nous envoyer une dizaine de comètes par an, mais les planètes ne bougeront pas d'un poil, ou presque (Astronomy & Astrophysics, 2016 ; ESA).

On va tous disparaître… mais pas aujourd'hui.

#findumonde #gliese710 #etoile #espace #astronomie #comete #science #vulgarisation #scienceenfrançais"""

STAR = '#ff9a3c'   # l'étoile orange, fil rouge

# ---------- petits dessins ----------
def glow(d, cx, cy, r, t, col=STAR, a=1.0):
    """Étoile ronde avec halo opaque (le dessin PIL ne mélange pas la transparence)."""
    p = 1 + 0.04 * math.sin(t * 4)
    circle(d, cx, cy, r * 1.45 * p, outline=hexc(col), width=max(2, r * 0.05))
    circle(d, cx, cy, r, fill=hexc(col))
    circle(d, cx - r * 0.3, cy - r * 0.3, r * 0.25, fill=hexc('#ffe0b8'))

def sun(d, cx, cy, r, t):
    for i in range(12):
        an = i * math.pi / 6 + t * 0.4
        line(d, [(cx + r * 1.25 * math.cos(an), cy + r * 1.25 * math.sin(an)),
                 (cx + r * 1.6 * math.cos(an), cy + r * 1.6 * math.sin(an))], '#ffd84d', max(3, r * 0.12))
    circle(d, cx, cy, r, fill=hexc('#ffd84d'))

def earth(d, cx, cy, r):
    circle(d, cx, cy, r, fill=hexc('#3f8fe0'))
    d.ellipse([s(cx - r * .7), s(cy - r * .55), s(cx - r * .05), s(cy + r * .15)], fill=hexc('#5cc77a'))
    d.ellipse([s(cx + r * .05), s(cy + r * .05), s(cx + r * .65), s(cy + r * .6)], fill=hexc('#5cc77a'))

def comet(d, x, y, dx, dy, r, L=110):
    n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
    px, py = -uy * r * .9, ux * r * .9
    d.polygon([(s(x + px), s(y + py)), (s(x - px), s(y - py)), (s(x - ux * L), s(y - uy * L))], fill=hexc('#6fa8c9'))
    circle(d, x, y, r, fill=hexc('#e4f6ff'))

random.seed(21)
OORT = [(random.uniform(0, 2 * math.pi), random.uniform(215, 300), random.uniform(4, 9)) for _ in range(150)]
def oort(d, cx, cy, t, hole=None):
    for (an, r, q) in OORT:
        a = an + t * 0.04
        x, y = cx + r * 1.35 * math.cos(a), cy + r * math.sin(a)
        if hole:
            hx, hy = hole; dd = math.hypot(x - hx, y - hy)
            if dd < 110:
                x += (x - hx) / (dd + 1) * (110 - dd); y += (y - hy) / (dd + 1) * (110 - dd)
        circle(d, x, y, q, fill=hexc('#bfe6ff'))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#0e1030'); stars(d, t); header(d, hexc('#c8ccff'))
    k = min(1, t / D)
    earth(d, 270, 800, 70)
    r = 45 + 95 * k
    glow(d, 830 - 130 * k, 430 + 70 * k, r, t)
    text_block(img, ["Et si une étoile entière fonçait vers nous… en ce moment même ?"], t, 1080, '#ffffff', size=78)

def sc_who(img, d, t, D):
    bg(d, '#3d1c0a'); header(d, hexc('#ffd2a8'))
    sun(d, 310, 620, 150, t)
    glow(d, 780, 660, 100 * ease(t / 0.5) + 1, t)
    ctext_at(d, "Soleil", 310, 890, '#ffd84d'); ctext_at(d, "Gliese 710", 780, 890, STAR)
    text_block(img, ["Voici Gliese 710 : une étoile orange, plus petite et plus légère que notre Soleil."], t, 1060, '#ffffff', size=66)

def ctext_at(d, txt, cx, y, col, size=46):
    f = font(FB, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(col))

def sc_where(img, d, t, D):
    bg(d, '#0c3038'); header(d, hexc('#a8eef0'))
    earth(d, 190, 650, 60)
    k = ease((t - 0.3) / 1.2)
    for i in range(int(18 * k)):
        x = 290 + i * 29
        line(d, [(x, 650), (x + 14, 650)], '#a8eef0', 8)
    glow(d, 890, 650, 58, t)
    ctext(d, "62 années-lumière", 490, 56, '#a8eef0', FB, k)
    text_block(img, ["Aujourd'hui, elle est très loin.",
                     ("Mais elle vient presque droit sur nous, à environ 50 000 km/h.", 1.3)], t, 1050, '#ffffff', size=66)

def sc_when(img, d, t, D):
    bg(d, '#2c1248'); header(d, hexc('#dcc0ff'))
    k = ease((t - 0.2) / 1.6)
    ctext(d, f"{int(1300000 * k):,}".replace(',', ' '), 440, 150, '#ffffff', FBK)
    ctext(d, "ans avant le rendez-vous (environ)", 630, 46, '#dcc0ff', FM)
    d.rounded_rectangle([s(140), s(790), s(940), s(830)], radius=s(20), fill=hexc('#4a2a70'))
    x = 160 + 760 * (t / D)
    glow(d, x, 810, 40, t)
    text_block(img, ["Rendez-vous dans 1,3 million d'années. Pensez à le noter quelque part."], t, 1060, '#ffffff', size=68)

def sc_oort(img, d, t, D):
    bg(d, '#0a2350'); header(d, hexc('#b8d8ff'))
    oort(d, 540, 630, t)
    sun(d, 540, 630, 34, t)
    for r in (80, 115):
        circle(d, 540, 630, r, outline=hexc('#5f86c4'), width=3)
        circle(d, 540 + r * math.cos(t * 1.2 + r), 630 + r * math.sin(t * 1.2 + r), 11, fill=hexc('#7fd0ff'))
    text_block(img, ["Tout autour du système solaire flotterait une immense réserve de boules de glace (le nuage d'Oort)."], t, 1060, '#ffffff', size=64)

def sc_cross(img, d, t, D):
    bg(d, '#143c2e'); header(d, hexc('#b0f0d0'))
    k = t / D
    hx, hy = 1010 - 330 * k, 340 + 200 * k
    oort(d, 480, 630, t, hole=(hx, hy))
    sun(d, 480, 630, 34, t)
    glow(d, hx, hy, 48, t)
    text_block(img, ["Gliese 710 va passer en plein dedans.",
                     ("Comme une boule de bowling dans un magasin de glaçons.", 1.5)], t, 1060, '#ffffff', size=66)

def sc_bright(img, d, t, D):
    bg(d, '#0a1a3c'); stars(d, t); header(d, hexc('#c0d0ff'))
    k = ease((t - 0.3) / 0.8)
    cx, cy = 690, 480
    for i in range(4):
        an = i * math.pi / 4; L = (150 if i % 2 == 0 else 85) * k * (1 + .08 * math.sin(t * 5))
        line(d, [(cx - L * math.cos(an), cy - L * math.sin(an)), (cx + L * math.cos(an), cy + L * math.sin(an))], STAR, 7)
    circle(d, cx, cy, 34 * k + 1, fill=hexc('#ffe0b8'))
    d.ellipse([s(-300), s(850), s(1380), s(1500)], fill=hexc('#050d20')); d.rectangle([0, s(1170), s(W), s(H)], fill=hexc('#050d20'))
    # petite tente
    d.polygon([(s(230), s(905)), (s(330), s(740)), (s(430), s(905))], fill=hexc('#e0633c'))
    d.polygon([(s(300), s(905)), (s(330), s(800)), (s(360), s(905))], fill=hexc('#ffd84d'))
    text_block(img, ["Dans le ciel, elle brillera plus que Jupiter. Un superbe point orange."], t, 1060, '#ffffff', size=66)

random.seed(8)
RAIN = [(random.uniform(150, 1150), random.uniform(0, 1), random.uniform(10, 22), random.uniform(0.35, 0.6)) for _ in range(26)]
def rain(d, t, n):
    for (x0, ph, r, v) in RAIN[:n]:
        p = (ph + t * v) % 1
        y = 290 + 640 * p; x = x0 - 330 * p
        if y < 310 + r or x < 60 or x > 1020: continue
        comet(d, x, y, -330, 640, r, L=min(120, y - 280))

def sc_push(img, d, t, D):
    bg(d, '#4a1030'); header(d, hexc('#ffc0dc'))
    sun(d, 250, 790, 60, t)
    glow(d, 850, 420, 75, t)
    for i in range(5):
        p = ease((t - 0.5 - i * 0.22) / 2.2)
        x0, y0 = 620 + i * 75, 560 + (i % 3) * 55
        comet(d, x0 - (x0 - 400) * p, y0 + (760 + (i - 2) * 35 - y0) * p, -2.2, 1, 17, L=90)
    text_block(img, ["Au passage, elle bouscule les boules de glace.",
                     ("Certaines tombent vers le Soleil : ce sont des comètes.", 1.5)], t, 1050, '#ffffff', size=66)

def sc_boom(img, d, t, D):
    bg(d, '#5c0a10'); header(d, hexc('#ffc0b8'))
    earth(d, 400, 800, 120)
    rain(d, t, 26)
    if t % 0.9 < 0.25:
        circle(d, 440, 700, 60, fill=hexc('#ffd84d')); circle(d, 440, 700, 34, fill=hexc('#ffffff'))
    text_block(img, ["Le pire scénario : une pluie de comètes pendant des millions d'années… et l'une d'elles vise la Terre."], t, 1060, '#ffffff', size=64)

def sc_joke(img, d, t, D):
    bg(d, '#f6e7c8'); header(d, hexc('#7a5a2a'))
    d.rounded_rectangle([s(290), s(350), s(790), s(900)], radius=s(30), fill=hexc('#ffffff'), outline=hexc('#7a5a2a'), width=s(8))
    d.rounded_rectangle([s(290), s(350), s(790), s(470)], radius=s(30), fill=hexc('#d8432f'))
    d.rectangle([s(290), s(430), s(790), s(470)], fill=hexc('#d8432f'))
    ctext(d, "AGENDA", 375, 60, '#ffffff', FBK)
    for j in range(4):
        for i in range(5):
            x, y = 350 + i * 95, 535 + j * 95
            d.rounded_rectangle([s(x - 32), s(y - 32), s(x + 32), s(y + 32)], radius=s(10), fill=hexc('#efe3cc'))
    if t > 0.8: glow(d, 635, 820, 24, t)
    text_block(img, ["1,3 million d'années pour se préparer.",
                     ("Vous aurez peut-être même un rendez-vous chez l'ophtalmo avant.", 1.4)], t, 1050, '#3a2a10', size=66)

def sc_far(img, d, t, D):
    bg(d, '#0d3b3b'); header(d, hexc('#a8f0e8'))
    sun(d, 170, 620, 38, t)
    circle(d, 262, 620, 12, fill=hexc('#5f8dff')); ctext_at(d, "Neptune", 262, 680, '#a8c4ff', 36)
    k = ease((t - 0.4) / 1.3)
    line(d, [(290, 620), (290 + 520 * k, 620)], '#a8f0e8', 6)
    glow(d, 895, 620, 52, t)
    ctext(d, "400 fois plus loin", 470, 58, '#ffffff', FB, k)
    ctext(d, "(dessin pas du tout à l'échelle)", 820, 36, '#a8f0e8', FM)
    text_block(img, ["En vrai, « frôler » est un grand mot : elle passera 400 fois plus loin que Neptune."], t, 1060, '#ffffff', size=66)

def sc_science(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    k = ease((t - 0.2) / 0.4)
    ctext(d, "≈ 10 comètes", 400, 120, STAR, FBK, k)
    ctext(d, "de plus par an, selon une étude de 2016", 570, 44, '#b0b0bc', FM, k)
    ctext(d, "Extinction : pas au programme.", 720, 62, '#ffffff', FB, ease((t - 1.5) / 0.4))
    text_block(img, [("Rien ne dit que la Terre serait sur leur chemin. Et les planètes, elles, bougeront à peine.", 2.1)], t, 1060, '#ffffff', size=68)

sc_title = scene_title(["L'ÉTOILE", "QUI FONCE"], "Scénario d'extinction n°88", color='#b8500f')
sc_end = scene_end("Bref : l'étoile arrive dans 1,3 million d'années. Vos impôts, au printemps.", color='#b8500f')

SCENES = [
    (sc_hook, 3.0), (sc_title, 2.4), (sc_who, 3.6), (sc_where, 4.0), (sc_when, 3.6), (sc_oort, 4.0),
    (sc_cross, 4.0), (sc_bright, 3.4), (sc_push, 4.0), (sc_boom, 4.0), (sc_joke, 4.2), (sc_far, 4.0),
    (sc_science, 4.8), (sc_end, 4.4),
]
