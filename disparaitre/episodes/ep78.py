"""Épisode 78 — La disparition des insectes.
(Angle différent de l'épisode 19 sur les pollinisateurs : déclin global des insectes, chaîne alimentaire, chiffres discutés.)
Sources :
- Hallmann et al., PLOS ONE, 18 oct. 2017, « More than 75 percent decline over 27 years in total flying insect
  biomass in protected areas » (PubMed 29045418) ; Yale e360 : 63 réserves naturelles en Allemagne, pièges Malaise,
  27 ans, -76 % de biomasse d'insectes volants en moyenne, -82 % en été. Causes probables : agriculture intensive,
  pesticides, peut-être le climat.
- van Klink et al., Science, avril 2020 (PubMed 32327596 ; communiqué EurekAlert) : 166 études longues, 1 676 sites ;
  insectes terrestres : environ -9 % par décennie ; insectes d'eau douce : environ +11 % par décennie. Grande variation
  selon les endroits. (L'article a ensuite reçu une « expression of concern » : chiffres à prendre comme ordre de grandeur.)
- Sánchez-Bayo & Wyckhuys, Biological Conservation, 2019 : biomasse en baisse de 2,5 % par an, « les insectes pourraient
  disparaître d'ici un siècle » (Engadget, Guardian, Fortune, fév. 2019). Critiques : la recherche bibliographique utilisait
  le mot-clé « declin* » (biais vers les études en déclin), données surtout d'Europe et d'Amérique du Nord, extrapolation
  mondiale contestée (Gizmodo, mars 2019 ; Thomas et al., lettre, univ. de York ; Komonen et al., Rethinking Ecology 2019).
- « Effet pare-brise » : les pare-brise beaucoup moins couverts d'insectes qu'autrefois ; explications partielles :
  voitures plus aérodynamiques, bords de route plus entretenus (Wikipedia, « Decline in insect populations », qui cite
  les études de terrain).
- Environ 1 million d'espèces d'insectes décrites, environ 5,5 millions estimées (Live Science ; Stork 2018).
- Rôles : nourriture des oiseaux, poissons, chauves-souris ; pollinisation ; recyclage des déchets et du sol
  (Wikipedia / IPBES).
Retiré faute de source sûre : un nombre d'années avant une « fin » des insectes.
"""
from engine import *

EPISODE = 78
BOOM_SCENE = 7
LEGENDE = """Épisode 78 : et si les insectes disparaissaient ? 🐞📉

En Allemagne, des chercheurs ont pesé les insectes volants pris dans des pièges pendant 27 ans : -76 % (PLOS ONE, 2017), et c'était dans des réserves naturelles. Une grande étude de 2020 (Science) parle plutôt de -9 % tous les dix ans sur terre, et de +11 % dans l'eau douce. Le déclin est réel, mais « tous les insectes disparus dans 100 ans », c'est une exagération critiquée par beaucoup de chercheurs.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #insectes #biodiversite #ecologie #science #vulgarisation #apocalypse #nature"""

BUG = '#e8463a'

# ---------- fil rouge : le petit insecte ----------
def bug(d, cx, cy, t, sc=1.0, col=BUG, a=255, ang=0.0, wings=False):
    """Petit insecte rond vu de dessus (corps, tête, 6 pattes, 2 antennes, points)."""
    c = hexc(col, a); dark = hexc('#1a1a1a', a)
    ca, sa = math.cos(ang), math.sin(ang)
    def P(x, y):
        return (cx + (x * ca - y * sa) * sc, cy + (x * sa + y * ca) * sc)
    # pattes
    for side in (-1, 1):
        for i, yy in enumerate((-25, 5, 35)):
            wig = 8 * math.sin(t * 14 + i * 2 + side)
            x0, y0 = P(side * 40, yy); x1, y1 = P(side * 85, yy + wig + (i - 1) * 18)
            d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=dark, width=max(2, s(7 * sc)))
    # antennes
    for side in (-1, 1):
        x0, y0 = P(side * 12, -75); x1, y1 = P(side * 40, -120 + 5 * math.sin(t * 6 + side))
        d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=dark, width=max(2, s(5 * sc)))
    if wings:
        for side in (-1, 1):
            fl = 0.6 + 0.4 * math.sin(t * 40 + side)
            wx, wy = P(side * 55, -20)
            r = 50 * sc * fl
            d.ellipse([s(wx - r), s(wy - r * 0.6), s(wx + r), s(wy + r * 0.6)], fill=hexc('#ffffff', int(a * 0.55)))
    # corps et tête
    bx, by = P(0, 5); hx, hy = P(0, -62)
    r = 55 * sc
    d.ellipse([s(bx - r), s(by - r), s(bx + r), s(by + r)], fill=c)
    rh = 26 * sc
    d.ellipse([s(hx - rh), s(hy - rh), s(hx + rh), s(hy + rh)], fill=dark)
    for (px, py) in ((-22, -10), (22, -10), (-18, 28), (18, 28)):
        x, y = P(px, py); rr = 11 * sc
        d.ellipse([s(x - rr), s(y - rr), s(x + rr), s(y + rr)], fill=dark)
    x0, y0 = P(0, -50); x1, y1 = P(0, 58)
    d.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=dark, width=max(2, s(4 * sc)))

def bird(d, cx, cy, sc, col, t, a=255, open_beak=False):
    c = hexc(col, a)
    d.ellipse([s(cx - 70 * sc), s(cy - 50 * sc), s(cx + 70 * sc), s(cy + 50 * sc)], fill=c)
    circle(d, cx + 60 * sc, cy - 45 * sc, 38 * sc, fill=c)
    flap = 25 * sc * math.sin(t * 8)
    d.polygon([(s(cx - 30 * sc), s(cy - 10 * sc)), (s(cx + 30 * sc), s(cy - 10 * sc)), (s(cx - 20 * sc), s(cy - 70 * sc - flap))], fill=hexc('#ffffff', int(a * 0.35)))
    beak = 18 * sc if open_beak else 4 * sc
    d.polygon([(s(cx + 92 * sc), s(cy - 55 * sc)), (s(cx + 130 * sc), s(cy - 45 * sc - beak / 2)), (s(cx + 92 * sc), s(cy - 38 * sc))], fill=hexc('#ffb02e', a))
    d.polygon([(s(cx + 92 * sc), s(cy - 40 * sc)), (s(cx + 125 * sc), s(cy - 40 * sc + beak / 2)), (s(cx + 92 * sc), s(cy - 30 * sc))], fill=hexc('#ffb02e', a))
    circle(d, cx + 72 * sc, cy - 55 * sc, 7 * sc, fill=hexc('#1a1a1a', a))
    d.line([(s(cx - 10 * sc), s(cy + 48 * sc)), (s(cx - 10 * sc), s(cy + 85 * sc))], fill=hexc('#ffb02e', a), width=s(5 * sc))
    d.line([(s(cx + 20 * sc), s(cy + 48 * sc)), (s(cx + 20 * sc), s(cy + 85 * sc))], fill=hexc('#ffb02e', a), width=s(5 * sc))

# ---------- scènes ----------
random.seed(78)
SWARM = [(random.uniform(120, 960), random.uniform(360, 900), random.uniform(0, 6.28), random.choice([BUG, '#ffcf3a', '#5ad17a', '#6fb7ff'])) for _ in range(9)]

def sc_hook(img, d, t, D):
    bg(d, '#16322a'); header(d, hexc('#a8f0c8'))
    for (x, y, ph, col) in SWARM:
        bug(d, x + 30 * math.sin(t * 1.5 + ph), y + 20 * math.cos(t * 1.2 + ph), t + ph, sc=0.5, col=col, ang=0.4 * math.sin(t + ph), wings=True)
    text_block(img, ["Et si tous les insectes disparaissaient ?", ("Bon débarras… vraiment ?", 1.3)], t, 1080, '#ffffff', size=76)

random.seed(7)
GRID = [(140 + (i % 8) * 114, 360 + (i // 8) * 105, random.choice([BUG, '#ffcf3a', '#5ad17a', '#6fb7ff', '#c58bff'])) for i in range(48)]
def sc_count(img, d, t, D):
    bg(d, '#2b2350'); header(d, hexc('#d6c8ff'))
    n = int(len(GRID) * ease(t / 2.0))
    for i, (x, y, col) in enumerate(GRID[:n]):
        bug(d, x, y, t + i, sc=0.32, col=col)
    text_block(img, ["Environ un million d'espèces d'insectes connues.", ("Et sans doute plus de cinq millions en tout.", 1.4)], t, 1060, '#ffffff', size=68)

def windshield(d, x0, y0, x1, y1):
    d.polygon([(s(x0 + 80), s(y0)), (s(x1 - 80), s(y0)), (s(x1), s(y1)), (s(x0), s(y1))], fill=hexc('#bfe3f2'), outline=hexc('#2a3a44'), width=s(16))

random.seed(11)
SPLATS = [(random.uniform(220, 860), random.uniform(440, 780), random.uniform(8, 20)) for _ in range(26)]
def sc_windshield(img, d, t, D):
    bg(d, '#f2c14e'); header(d, hexc('#5a3a00'))
    windshield(d, 140, 400, 940, 820)
    clean = ease((t - 2.0) / 0.8)
    for i, (x, y, r) in enumerate(SPLATS):
        k = ease((t - 0.2 - i * 0.05) / 0.15)
        a = int(230 * k * (1 - clean))
        if a > 0:
            circle(d, x, y, r, fill=hexc('#3a2a1a', a))
            circle(d, x + r * 0.9, y - r * 0.6, r * 0.4, fill=hexc('#6b8a2a', a))
    if clean > 0:
        ang = -1.2 + 2.4 * clean
        line(d, [(540, 815), (540 + 330 * math.sin(ang), 815 - 330 * math.cos(ang))], '#2a3a44', 12)
    text_block(img, ["Avant, l'été, le pare-brise était couvert d'insectes.", ("Aujourd'hui, il reste souvent propre.", 2.0)], t, 1040, '#2b1a00', size=68)

def trap(d, cx, cy, col):
    d.polygon([(s(cx - 200), s(cy + 220)), (s(cx), s(cy - 220)), (s(cx + 200), s(cy + 220))], fill=hexc(col, 120), outline=hexc(col), width=s(8))
    line(d, [(cx, cy - 220), (cx, cy + 220)], col, 6)
    d.rounded_rectangle([s(cx - 45), s(cy - 300), s(cx + 45), s(cy - 210)], radius=s(18), fill=hexc('#ffffff'), outline=hexc(col), width=s(6))

def sc_krefeld(img, d, t, D):
    bg(d, '#1f3b5c'); header(d, hexc('#a8d4ff'))
    trap(d, 540, 680, '#e8f4ff')
    for i in range(5):
        ph = ((t * 0.5 + i / 5) % 1)
        x = 200 + 340 * ph if i % 2 else 880 - 340 * ph
        bug(d, x, 520 + i * 70, t + i, sc=0.28, col=BUG, wings=True, a=int(255 * (1 - ph ** 4)))
    ctext(d, "27 ANS · 63 RÉSERVES", 930, 44, '#a8d4ff', FB, ease((t - 0.4) / 0.4))
    text_block(img, [("En Allemagne, des chercheurs ont piégé et pesé les insectes volants pendant 27 ans.", 0.3)], t, 1060, '#ffffff', size=66)

def sc_drop(img, d, t, D):
    bg(d, '#4a1520'); header(d, hexc('#ffc2c8'))
    k = ease((t - 0.3) / 1.4)
    h0 = 440
    h = h0 * (1 - 0.76 * k)
    d.rounded_rectangle([s(230), s(930 - h0), s(450), s(930)], radius=s(20), fill=hexc('#ffc2c8', 90))
    d.rounded_rectangle([s(630), s(930 - h), s(850), s(930)], radius=s(20), fill=hexc(BUG))
    f = font(FB, 40)
    for x, lab in ((340, "1989"), (740, "2016")):
        d.text((s(x) - f.getlength(lab) / 2, s(945)), lab, font=f, fill=hexc('#ffc2c8'))
    ctext(d, f"-{int(76 * k)} %", 330, 120, '#ffffff', FBK, ease((t - 0.2) / 0.3))
    text_block(img, [("Résultat : trois quarts d'insectes volants en moins.", 0.8), ("Et c'était dans des zones protégées !", 2.0)], t, 1050, '#ffffff', size=68)

def sc_chain(img, d, t, D):
    bg(d, '#183a2e'); header(d, hexc('#b8f0d0'))
    k1 = ease((t - 0.2) / 0.4); k2 = ease((t - 0.9) / 0.4); k3 = ease((t - 1.6) / 0.4)
    bug(d, 220, 660, t, sc=0.8, col=BUG, a=int(255 * k1))
    if k2 > 0:
        line(d, [(330, 660), (330 + 90 * k2, 660)], '#b8f0d0', 10)
        bird(d, 560, 680, 1.0, '#6fb7ff', t, a=int(255 * k2), open_beak=True)
    if k3 > 0:
        line(d, [(720, 660), (720 + 60 * k3, 660)], '#b8f0d0', 10)
        # poisson simple
        d.ellipse([s(800), s(610), s(960), s(710)], fill=hexc('#ffcf3a', int(255 * k3)))
        d.polygon([(s(800), s(660)), (s(760), s(620)), (s(760), s(700))], fill=hexc('#ffcf3a', int(255 * k3)))
        circle(d, 930, 645, 9, fill=hexc('#1a1a1a', int(255 * k3)))
    text_block(img, ["Or les insectes nourrissent les oiseaux, les poissons, les chauves-souris…", ("…et recyclent feuilles mortes et crottes.", 1.8)], t, 1040, '#ffffff', size=64)

def sc_boom(img, d, t, D):
    flash = max(0, 1 - t / 0.6)
    bg(d, '#2a0f0a')
    if flash > 0:
        d.rectangle([0, 0, W * S, H * S], fill=hexc('#ffe0c0', int(200 * flash)))
    header(d, hexc('#ffb8a0'))
    k = ease((t - 0.2) / 1.6)
    # la chaîne se brise : les éléments tombent
    bug(d, 220, 640 + 220 * k * k, t, sc=0.8, col=BUG, a=int(255 * (1 - k)), ang=2 * k)
    bird(d, 560, 660 + 120 * k, 1.0, '#6fb7ff', t * (1 - k), a=int(255 * (1 - 0.6 * k)))
    for i in range(3):
        circle(d, 560 + 140 + i * 30, 520 - 30 * math.sin(t * 3 + i), 8 + 4 * i, outline=hexc('#ffb8a0', int(255 * k)), width=4)
    d.rounded_rectangle([s(780), s(700 + 60 * (1 - k)), s(980), s(900)], radius=s(30), fill=hexc('#7a5a3a', int(255 * k)))
    ctext(d, "CRAC", 330, 130, '#ffffff', FBK, ease((t - 0.1) / 0.3))
    text_block(img, [("Sans eux : oiseaux affamés, moins de fruits, déchets qui s'entassent.", 0.6), ("La nature se grippe.", 2.0)], t, 1040, '#ffffff', size=66)

def sc_headline(img, d, t, D):
    bg(d, '#e9e4da'); header(d, hexc('#5a4a3a'))
    d.rounded_rectangle([s(200), s(340), s(880), s(900)], radius=s(16), fill=hexc('#ffffff'), outline=hexc('#5a4a3a'), width=s(6))
    ctext(d, "2019", 380, 40, '#5a4a3a', FM)
    ctext(d, "LES INSECTES", 450, 64, '#1a1a1a', FBK)
    ctext(d, "DISPARUS DANS", 530, 64, '#1a1a1a', FBK)
    ctext(d, "100 ANS ?!", 610, 64, BUG, FBK)
    for i in range(4):
        line(d, [(260, 730 + i * 40), (820 - (i % 2) * 120, 730 + i * 40)], '#c8c0b0', 10)
    k = ease((t - 2.2) / 0.4)
    if k > 0:
        d.rounded_rectangle([s(560), s(780 - 40 * k), s(900), s(880 - 40 * k)], radius=s(20), fill=hexc('#ff4d5a', int(240 * k)))
        f = font(FBK, 46); txt = "EXAGÉRÉ"
        d.text((s(730) - f.getlength(txt) / 2, s(803 - 40 * k)), txt, font=f, fill=hexc('#ffffff', int(255 * k)))
    text_block(img, ["Une étude de 2019 a fait ce gros titre.", ("Beaucoup de chercheurs l'ont critiquée : elle ne cherchait que les études qui parlaient de « déclin ».", 1.8)], t, 1000, '#1a1a1a', size=58)

def sc_joke(img, d, t, D):
    bg(d, '#0f1530'); header(d, hexc('#a8b4ff'))
    # chambre la nuit : lune, lit, moustique
    circle(d, 860, 400, 55, fill=hexc('#f5f0c8'))
    circle(d, 885, 385, 50, fill=hexc('#0f1530'))
    d.rounded_rectangle([s(160), s(760), s(920), s(880)], radius=s(30), fill=hexc('#3a4a8a'))
    d.rounded_rectangle([s(190), s(700), s(380), s(780)], radius=s(30), fill=hexc('#e8e8f5'))
    mx = 540 + 180 * math.sin(t * 2.3); my = 560 + 80 * math.sin(t * 3.7)
    bug(d, mx, my, t, sc=0.55, col='#8a8a9a', wings=True, ang=0.5 * math.sin(t * 2))
    ctext(d, "03:00", 360, 56, '#a8b4ff', FBK)
    text_block(img, ["Un insecte, lui, ne semble jamais en déclin…", ("…le moustique de votre chambre à 3 h du matin.", 1.5)], t, 1030, '#ffffff', size=66)

def sc_study(img, d, t, D):
    bg(d, '#123d3a'); header(d, hexc('#9fe8d8'))
    rows = [("Sur terre", -0.09, '#ff6a5a', "-9 % / 10 ans"), ("Eau douce", 0.11, '#4fd18a', "+11 % / 10 ans")]
    for i, (lab, v, col, txt) in enumerate(rows):
        y = 420 + i * 250
        k = ease((t - 0.4 - i * 0.7) / 0.7)
        f = font(FB, 48)
        d.text((s(120), s(y)), lab, font=f, fill=hexc('#ffffff', int(255 * ease((t - 0.2 - i * 0.7) / 0.3))))
        line(d, [(540, y + 90), (540, y + 170)], '#9fe8d8', 4)
        wbar = 3000 * abs(v) * k
        x0, x1 = (540 - wbar, 540) if v < 0 else (540, 540 + wbar)
        if k > 0:
            d.rounded_rectangle([s(x0), s(y + 100), s(x1), s(y + 160)], radius=s(16), fill=hexc(col))
        ctext(d, txt, y + 180, 40, col, FB, k)
    text_block(img, [("Une grande étude de 2020 (1 676 sites) : le déclin est réel, mais plus lent que prévu, et très variable selon les endroits.", 1.6)], t, 1030, '#ffffff', size=56)

def sc_verdict(img, d, t, D):
    bg(d, '#2b2140'); header(d, hexc('#d9c8ff'))
    rows = [("Fin de l'humanité", 0.04, '#2ecc71', "pas prévue"), ("Déclin des insectes", 0.7, '#ff4d5a', "bien réel")]
    for i, (lab, v, col, word) in enumerate(rows):
        y = 380 + i * 260
        k = ease((t - 0.3 - i * 0.6) / 0.8)
        ctext(d, lab, y, 48, '#ffffff', FB, ease((t - 0.2 - i * 0.6) / 0.3))
        d.rounded_rectangle([s(170), s(y + 80), s(910), s(y + 140)], radius=s(30), outline=hexc('#d9c8ff'), width=s(5))
        if k > 0:
            d.rounded_rectangle([s(178), s(y + 88), s(178 + max(44, 724 * v * k)), s(y + 132)], radius=s(22), fill=hexc(col))
        ctext(d, word, y + 160, 36, col, FB, k)
    text_block(img, [("Ce que disent les scientifiques : on peut freiner ça. Moins de pesticides, plus de haies et de fleurs sauvages.", 1.4)], t, 1030, '#ffffff', size=58)

sc_title = scene_title(["INSECTES", "EN CHUTE"], "Scénario d'extinction n°78", color='#8a1f17')
sc_end = scene_end("Bref : les insectes ne disparaîtront pas tous demain. Vos impôts non plus.", color='#8a1f17')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_count, 3.8), (sc_windshield, 4.2), (sc_krefeld, 4.0),
    (sc_drop, 3.8), (sc_chain, 4.4), (sc_boom, 4.2), (sc_headline, 5.0), (sc_joke, 4.2),
    (sc_study, 5.0), (sc_verdict, 4.8), (sc_end, 4.4),
]
