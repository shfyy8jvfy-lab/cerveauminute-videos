"""Épisode 89 — Mythe : la Terre qui perd sa gravité.
Sources :
- Snopes (repris par Yahoo News) et Gizmodo, janv. 2026 : la rumeur (7 secondes sans gravité le 12 août 2026, faux
  document « Project Anchor » à 89 milliards de dollars) part d'un post Instagram du 31 décembre 2025 ; aucune trace
  d'un tel projet ; verdict : faux.
- NASA (citée par Snopes, Gizmodo et Newsweek, 12 août 2026) : la gravité de la Terre dépend de sa masse ; le seul
  moyen de la perdre serait que la Terre perde de la masse ; une éclipse totale n'a pas d'effet inhabituel dessus.
- Éclipse totale de Soleil du 12 août 2026 : NASA (Groenland, Islande, Espagne ; partielle dans une bonne partie de l'Europe).
- Live Science / Scientific American (J. Overduin, physicien) : sans gravité, l'air, les océans et la Terre elle-même
  se disperseraient.
- NASA Earth Fact Sheet : masse de la Terre 5,97 x 10^24 kg, soit environ 6 000 milliards de milliards de tonnes.
"""
from engine import *

EPISODE = 89
BOOM_SCENE = 8
LEGENDE = """Épisode 89 : et si la Terre perdait sa gravité ? 🍎🌍

La rumeur a fait le tour du monde : le 12 août 2026, la Terre devait perdre sa gravité pendant 7 secondes, d'après un prétendu document secret de la NASA. C'est faux (vérifié par Snopes, démenti par la NASA) : la gravité vient de la masse de la Terre, et elle ne s'éteint pas. Ce jour-là, il y avait juste une éclipse de Soleil.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #gravité #mythe #nasa #espace #physique #science #vulgarisation #scienceenfrançais"""

RED = '#ff4d4d'   # la pomme, fil rouge

# ---------- petits dessins ----------
def apple(d, cx, cy, r, tilt=0.0):
    def p(x, y):
        c, q = math.cos(tilt), math.sin(tilt)
        return cx + r * (x * c - y * q), cy + r * (x * q + y * c)
    for x in (-.36, .36):
        a = p(x, 0); circle(d, a[0], a[1], r * .72, fill=hexc(RED))
    a = p(0, .28); circle(d, a[0], a[1], r * .68, fill=hexc(RED))
    line(d, [p(0, -.45), p(.08, -1.05)], '#7a4a22', max(3, r * .13))
    d.polygon([(s(u), s(v)) for u, v in (p(.08, -.8), p(.4, -1.15), p(.8, -1.0), p(.45, -.72))], fill=hexc('#5cc77a'))
    a = p(-.5, -.2); circle(d, a[0], a[1], r * .15, fill=hexc('#ffc2c2'))

def earth(d, cx, cy, r):
    circle(d, cx, cy, r, fill=hexc('#3f8fe0'))
    d.ellipse([s(cx - r * .7), s(cy - r * .55), s(cx - r * .05), s(cy + r * .15)], fill=hexc('#5cc77a'))
    d.ellipse([s(cx + r * .05), s(cy + r * .05), s(cx + r * .65), s(cy + r * .6)], fill=hexc('#5cc77a'))

def arrow(d, x0, y0, x1, y1, col, w=10):
    line(d, [(x0, y0), (x1, y1)], col, w)
    a = math.atan2(y1 - y0, x1 - x0); L = w * 2.6
    d.polygon([(s(x1 + L * .8 * math.cos(a)), s(y1 + L * .8 * math.sin(a)))] +
              [(s(x1 + L * math.cos(a + k)), s(y1 + L * math.sin(a + k))) for k in (2.2, -2.2)], fill=hexc(col))

def ctext_at(d, txt, cx, y, col, size=46, fp=FB):
    f = font(fp, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(col))

def rrect(d, x0, y0, x1, y1, r, col):
    d.rounded_rectangle([s(x0), s(y0), s(x1), s(y1)], radius=s(r), fill=hexc(col))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#14213d'); header(d, hexc('#b8ccff'))
    rrect(d, 140, 900, 940, 925, 12, '#5cc77a')
    fall = min(t, 0.75)
    y = 340 + 430 * (fall / 0.75) ** 2
    tilt = 0
    if t > 0.75:
        u = t - 0.75
        y = 770 - 170 * ease(u / 2); tilt = 0.5 * math.sin(u * 1.4)
    apple(d, 540, y, 95, tilt)
    text_block(img, ["Et si la gravité s'arrêtait… d'un seul coup ?"], t, 1070, '#ffffff', size=82)

def sc_rumor(img, d, t, D):
    bg(d, '#4b1d6b'); header(d, hexc('#e3c2ff'))
    rrect(d, 350, 320, 730, 950, 50, '#17101f'); rrect(d, 372, 345, 708, 925, 34, '#fff4fb')
    apple(d, 540, 520 + 14 * math.sin(t * 2.5), 68, .3 * math.sin(t * 2))
    ctext(d, "ALERTE !", 640, 60, '#b3121b', FBK)
    for i in range(3): rrect(d, 410, 745 + i * 40, 670 - 60 * (i == 2), 763 + i * 40, 9, '#d9c6e6')
    k = ease((t - .5) / .4)
    if k > 0:
        rrect(d, 640, 840, 640 + 250 * k, 930, 45, RED)
        if k > .95: ctext_at(d, "partagé !", 765, 858, '#ffffff', 44)
    text_block(img, ["Fin 2025, un post Instagram l'annonce : la Terre va perdre sa gravité pendant 7 secondes."], t, 1050, '#ffffff', size=66)

def sc_date(img, d, t, D):
    bg(d, '#0f4c5c'); header(d, hexc('#b5edf5'))
    rrect(d, 150, 380, 500, 860, 30, '#ffffff'); rrect(d, 150, 380, 500, 500, 30, '#d8432f'); d.rectangle([s(150), s(465), s(500), s(500)], fill=hexc('#d8432f'))
    ctext_at(d, "AOÛT", 325, 402, '#ffffff', 62, FBK); ctext_at(d, "12", 325, 520, '#14303a', 190, FBK); ctext_at(d, "2026", 325, 755, '#7a8a90', 56)
    k = ease((t - 1.2) / .4)
    if k > 0:
        x = 1080 - 500 * k
        rrect(d, x, 440, x + 350, 860, 20, '#f2d9a0')
        ctext_at(d, "« SECRET »", x + 175, 475, '#b3121b', 50, FBK)
        for i in range(3): rrect(d, x + 40, 575 + i * 45, x + 310, 595 + i * 45, 8, '#c9ac6c')
        ctext_at(d, "89 milliards $", x + 175, 750, '#4a3a14', 44)
    text_block(img, ["Date prévue : le 12 août 2026.",
                     ("Avec, en prime, un faux document secret de la NASA.", 1.3)], t, 1050, '#ffffff', size=68)

def sc_what(img, d, t, D):
    bg(d, '#1f4d2b'); header(d, hexc('#bff2c8'))
    earth(d, 540, 640, 155)
    for i in range(8):
        a = i * math.pi / 4 + .39
        q = 8 * math.sin(t * 5)
        arrow(d, 540 + (315 + q) * math.cos(a), 640 + (315 + q) * math.sin(a), 540 + (205 + q) * math.cos(a), 640 + (205 + q) * math.sin(a), '#ffe27a')
    p = (t * .55) % 1
    apple(d, 540, 320 + 130 * p * p, 34)
    text_block(img, ["La gravité, c'est simple : plus une chose est massive, plus elle attire le reste.",
                     ("Et la Terre est très, très massive.", 1.7)], t, 1040, '#ffffff', size=64)

def sc_holds(img, d, t, D):
    bg(d, '#0b3c7a'); header(d, hexc('#b8d8ff'))
    items = [("nos pieds", 230), ("les océans", 540), ("l'air", 850)]
    for i, (l, x) in enumerate(items):
        k = ease((t - .2 - i * .45) / .35)
        if k <= 0: continue
        circle(d, x, 600, 135 * k, fill=hexc(['#f2a65a', '#1f78d1', '#8fd3f4'][i]))
        if k > .9:
            if i == 0:
                rrect(d, x - 55, 520, x - 5, 650, 14, '#5a3414'); rrect(d, x - 55, 615, x + 70, 665, 22, '#5a3414')
            elif i == 1:
                for j in range(3):
                    line(d, [(x - 80 + q * 8, 560 + j * 45 + 11 * math.sin(q * .9 + t * 4 + j)) for q in range(21)], '#d6ecff', 10)
            else:
                for j in range(3):
                    L = 70 - 18 * abs(j - 1); o = 14 * math.sin(t * 3 + j)
                    line(d, [(x - L + o, 555 + j * 45), (x + L + o, 555 + j * 45)], '#ffffff', 12)
            ctext_at(d, l, x, 770, '#ffffff', 48)
    text_block(img, ["C'est elle qui retient nos pieds au sol, l'eau des océans… et l'air qu'on respire."], t, 1060, '#ffffff', size=68)

def sc_float(img, d, t, D):
    bg(d, '#e8b04a'); header(d, hexc('#5a3c08'))
    rrect(d, 120, 925, 960, 945, 8, '#8a5a1c')
    u = ease(t / D * 1.1)
    def pos(x, y, v, sw): return x + 18 * math.sin(t * 1.3 + sw), y - v * u + 8 * math.sin(t * 2 + sw)
    # chaise
    x, y = pos(270, 800, 250, 0)
    rrect(d, x - 70, y, x + 70, y + 24, 8, '#7a3f1d'); rrect(d, x - 70, y - 130, x - 48, y + 120, 8, '#7a3f1d'); rrect(d, x + 48, y, x + 70, y + 120, 8, '#7a3f1d')
    # tasse
    x, y = pos(560, 850, 370, 2)
    circle(d, x + 62, y + 5, 34, outline=hexc('#ffffff'), width=12); rrect(d, x - 60, y - 55, x + 60, y + 65, 18, '#ffffff')
    for j in range(3): circle(d, x - 30 + j * 30, y - 90 - 22 * ((j + 1) % 2) - 25 * u, 13, fill=hexc('#6b3d1a'))
    # pomme + chaussette
    x, y = pos(830, 850, 330, 4); apple(d, x, y, 62, t * .7)
    x, y = pos(800, 890, 90, 1)
    rrect(d, x - 30, y - 70, x + 20, y + 25, 16, '#3a6ea5'); rrect(d, x - 30, y - 20, x + 75, y + 28, 22, '#3a6ea5')
    text_block(img, ["Imaginons quand même : on coupe.",
                     ("Plus de poids. Tout ce qui n'est pas attaché s'envole.", 1.2)], t, 1060, '#3a2604', size=68)

random.seed(12)
AIR = [(random.uniform(0, 2 * math.pi), random.uniform(0, 1), random.uniform(7, 15), random.random() < .45) for _ in range(90)]
def sc_air(img, d, t, D):
    bg(d, '#10162f'); stars(d, t); header(d, hexc('#b9c6ff'))
    for an, ph, q, w in AIR:
        p = (ph * .6 + t * .2)
        r = 190 + 260 * p
        x, y = 540 + r * 1.2 * math.cos(an + p * .6), 640 + r * .8 * math.sin(an + p * .6)
        if 290 < y < 985 and 40 < x < 1040: circle(d, x, y, q, fill=hexc('#3f8fe0' if w else '#cfeaff'))
    earth(d, 540, 640, 165)
    text_block(img, ["Sans rien pour le retenir, l'air s'échappe dans l'espace.", ("Les océans suivent.", 1.6)], t, 1060, '#ffffff', size=72)

random.seed(5)
def sc_boom(img, d, t, D):
    bg(d, '#5c0a10'); header(d, hexc('#ffc0b8'))
    e = 6 + 175 * ease(t / D * 1.1)
    sh = 6 * math.sin(t * 45) * max(0, 1 - t)
    circle(d, 540 + sh, 630, 60 + 16 * math.sin(t * 7), fill=hexc('#ffd84d'))
    n = 8
    for i in range(n):
        a0, a1 = i * 2 * math.pi / n, (i + 1) * 2 * math.pi / n; m = (a0 + a1) / 2
        ox, oy = 540 + sh + e * math.cos(m), 630 + e * .85 * math.sin(m)
        R = 165
        def P(r, a): return (s(ox + r * math.cos(a)), s(oy + r * math.sin(a)))
        arc = [a0 + (a1 - a0) * j / 8 for j in range(9)]
        d.polygon([P(30, m)] + [P(R, a) for a in arc], fill=hexc('#3f8fe0' if i % 3 else '#5cc77a'))
        d.polygon([P(30, m)] + [P(R * .72, a) for a in arc], fill=hexc('#ff8c3a'))
    text_block(img, ["Puis la Terre elle-même se disloque.", ("C'est sa propre gravité qui la tient en boule !", 1.5)], t, 1060, '#ffffff', size=72)

def sc_joke(img, d, t, D):
    bg(d, '#ffd9e0'); header(d, hexc('#8a3a50'))
    rrect(d, 250, 560, 830, 920, 60, '#ffffff'); rrect(d, 280, 590, 800, 890, 45, '#f3bcc9')
    rrect(d, 400, 620, 680, 750, 24, '#2b1a20')
    v = max(0, 72.4 * (1 - ease((t - .5) / 1.1)))
    ctext(d, f"{v:.1f} kg".replace('.', ','), 648, 62, '#8dffb0', FB)
    k = ease((t - .5) / 1.8)
    apple(d, 540, 500 - 110 * k, 62, .4 * math.sin(t * 2))
    text_block(img, ["Seul point positif :", ("la balance afficherait enfin le chiffre dont vous rêviez.", .9)], t, 1060, '#4a1626', size=70)

def sc_false(img, d, t, D):
    bg(d, '#123524'); header(d, hexc('#a8f0c0'))
    rrect(d, 430, 420, 650, 800, 40, '#e9f5ec'); rrect(d, 480, 480, 600, 740, 24, '#9fb8a8')
    y = 525 if t < .9 or int(t * 6) % 2 else 520
    rrect(d, 490, y - 30, 590, y + 110, 18, '#ffffff')
    k = ease((t - .9) / .25)
    if k > 0:
        line(d, [(330, 380), (330 + 420 * k, 380 + 460 * k)], RED, 34)
        if k > .95: line(d, [(750, 380), (330, 840)], RED, 34)
    text_block(img, ["En vrai ? C'est un mythe.", ("La gravité n'a pas d'interrupteur : elle vient de la masse de la Terre.", 1.2)], t, 1050, '#ffffff', size=70)

def sc_mass(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    k = ease((t - .2) / .4)
    ctext(d, "6 000", 380, 190, '#ffe27a', FBK, k)
    ctext(d, "milliards de milliards", 600, 70, '#ffe27a', FB, ease((t - .6) / .4))
    ctext(d, "de tonnes", 690, 70, '#ffe27a', FB, ease((t - .9) / .4))
    ctext(d, "(le poids de la planète, environ)", 810, 42, '#b0b0bc', FM, ease((t - 1.2) / .4))
    text_block(img, [("Pour perdre sa gravité, la Terre devrait perdre sa masse, explique la NASA. En 7 secondes, c'est ambitieux.", 1.3)], t, 1040, '#ffffff', size=66)

def sc_eclipse(img, d, t, D):
    bg(d, '#2b2a5a'); header(d, hexc('#cfccff'))
    for i in range(16):
        a = i * math.pi / 8 + t * .15; L = 265 + 18 * math.sin(t * 3 + i * 2)
        line(d, [(540 + 190 * math.cos(a), 590 + 190 * math.sin(a)), (540 + L * math.cos(a), 590 + L * math.sin(a))], '#ffd84d', 9)
    circle(d, 540, 590, 172, fill=hexc('#ffd84d'))
    k = ease(t / 1.8)
    circle(d, 900 - 360 * k, 440 + 150 * k, 160, fill=hexc('#0f0e28'))
    rrect(d, 140, 925, 940, 945, 10, '#5cc77a'); apple(d, 250, 875, 40)
    text_block(img, ["Et le 12 août 2026 ? Une éclipse de Soleil.", ("Les pommes, elles, sont restées par terre.", 1.6)], t, 1060, '#ffffff', size=70)

sc_title = scene_title(["GRAVITÉ", "COUPÉE"], "Scénario d'extinction n°89", color='#a3263f')
sc_end = scene_end("Bref : rien ne va s'envoler. Sauf votre argent, au moment des impôts.", color='#a3263f')

SCENES = [
    (sc_hook, 3.0), (sc_title, 2.4), (sc_rumor, 4.0), (sc_date, 4.0), (sc_what, 4.4), (sc_holds, 3.8),
    (sc_float, 3.8), (sc_air, 3.6), (sc_boom, 4.0), (sc_joke, 3.8), (sc_false, 4.0), (sc_mass, 4.6),
    (sc_eclipse, 4.0), (sc_end, 4.4),
]
