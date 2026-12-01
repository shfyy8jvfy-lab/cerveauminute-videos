"""Épisode 60 — Le pic du phosphore (plus d'engrais, plus de nourriture ?).
Sources :
- USGS, Mineral Commodity Summaries 2025, « Phosphate rock » : réserves mondiales ≈ 74 milliards de tonnes,
  dont ≈ 50 milliards au Maroc ; production minière mondiale 2024 ≈ 240 millions de tonnes ;
  « There are no substitutes for phosphorus in agriculture » ; « World resources of phosphate rock are
  more than 300 billion tons. There are no imminent shortages of phosphate rock. »
- American Scientist (2010), « Does Peak Phosphorus Loom? » : le phosphore est « essential […] to all living
  things », composant de l'ADN, acteur du transport d'énergie dans les cellules, des membranes et des os ;
  Cordell et al. (2009) : la quantité consommée dans l'alimentation n'est qu'environ un cinquième de celle
  extraite.
- Resilience / UTS (28/09/2010) : estimation controversée d'un pic de production « between 2030 and 2040 »
  (Global Environmental Change, 2009) ; le rapport IFDC 2010 conclut qu'il reste des centaines d'années de
  phosphate ; le pic n'est pas « l'année où on n'en a plus » mais le moment où la production ne suit plus
  la demande.
Choix prudents : pas de chiffre de prix ; le pic présenté comme une estimation contestée.
"""
from engine import *

EPISODE = 60
BOOM_SCENE = 8
LEGENDE = """Épisode 60 : et si l'humanité tombait en panne… d'un caillou ? 🪨🌾

Le phosphore est dans notre ADN, nos os, et dans tous les engrais. Selon l'institut géologique américain (USGS), il n'a aucun substitut en agriculture, et environ deux tiers des réserves connues de roche phosphatée sont au Maroc. Une étude de 2009 prédisait un pic de production vers 2030-2040… mais d'autres estimations parlent de plusieurs siècles de réserves.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #phosphore #agriculture #engrais #alimentation #science #vulgarisation #environnement"""

# ---------- fil rouge : le tas de roche phosphatée et l'épi de blé ----------
def rock_pile(d, cx, base, k=1.0, col='#c9b28a', a=255):
    """Tas de cailloux ; k = taille relative (1 = plein)."""
    if k <= 0.02: return
    w, h = 300 * k, 200 * k
    d.polygon([(s(cx - w), s(base)), (s(cx - w * 0.35), s(base - h)), (s(cx + w * 0.3), s(base - h * 0.95)), (s(cx + w), s(base))],
              fill=hexc(col, a))
    rng = random.Random(4)
    for i in range(int(14 * k) + 2):
        x = cx + rng.uniform(-0.7, 0.7) * w
        y = base - rng.uniform(0.05, 0.6) * h
        circle(d, x, y, rng.uniform(10, 22) * k, fill=hexc('#a8916a', a))

def wheat(d, x, base, h=300, t=0.0, wilt=0.0, col='#f2c14e'):
    sway = 8 * math.sin(t * 2 + x * 0.01)
    top_x = x + sway + 120 * wilt
    top_y = base - h + 140 * wilt
    line(d, [(x, base), ((x + top_x) / 2, (base + top_y) / 2 - 20 * (1 - wilt)), (top_x, top_y)], '#9bbf5a' if wilt < 0.5 else '#a08a5a', 8)
    for i in range(5):
        yy = top_y - 18 + i * 22 * (1 - 0.3 * wilt)
        xx = top_x + i * 4 * wilt * 6
        d.ellipse([s(xx - 26), s(yy - 12), s(xx - 4), s(yy + 12)], fill=hexc(col))
        d.ellipse([s(xx + 4), s(yy - 12), s(xx + 26), s(yy + 12)], fill=hexc(col))
    circle(d, top_x, top_y - 30, 12, fill=hexc(col))

def p_badge(d, cx, cy, r, col='#ff8a3d', a=255):
    circle(d, cx, cy, r, fill=hexc(col, a))
    f = font(FBK, int(r * 1.3))
    tw = f.getlength("P") / S
    d.text((s(cx - tw / 2), s(cy - r * 0.85)), "P", font=f, fill=hexc('#ffffff', a))

def bag(d, cx, cy, col='#e8e0cc', a=255):
    d.rounded_rectangle([s(cx - 110), s(cy - 150), s(cx + 110), s(cy + 150)], radius=s(40), fill=hexc(col, a))
    d.polygon([(s(cx - 110), s(cy - 130)), (s(cx - 80), s(cy - 185)), (s(cx + 80), s(cy - 185)), (s(cx + 110), s(cy - 130))], fill=hexc(col, a))
    p_badge(d, cx, cy + 10, 60, a=a)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#2b2418'); header(d, hexc('#f2c14e'))
    d.rectangle([s(100), s(900), s(980), s(940)], fill=hexc('#5c4026'))
    rock_pile(d, 540, 900, 1.0)
    for i, (x, b) in enumerate(((190, 900), (540, 720), (890, 900))):
        kk = ease((t - 0.3 - i * 0.2) / 0.6)
        if kk > 0: wheat(d, x, b, 330 * kk, t)
    text_block(img, ["Et si l'humanité tombait en panne… d'un caillou ?"], t, 1080, '#ffffff', size=80)

def sc_life(img, d, t, D):
    bg(d, '#1d2b4a'); header(d, hexc('#9fc2ff'))
    # double hélice (ADN)
    for j in range(24):
        y = 360 + j * 22
        a1 = j * 0.5 + t * 2
        x1, x2 = 330 + 80 * math.sin(a1), 330 - 80 * math.sin(a1)
        line(d, [(x1, y), (x2, y)], '#4a6aa0', 4)
        circle(d, x1, y, 10, fill=hexc('#7fb2ff'))
        circle(d, x2, y, 10, fill=hexc('#ff8a3d'))
    # os
    bx, by = 760, 620
    d.rounded_rectangle([s(bx - 30), s(by - 180), s(bx + 30), s(by + 180)], radius=s(25), fill=hexc('#f4efe2'))
    for dy in (-180, 180):
        circle(d, bx - 32, by + dy, 40, fill=hexc('#f4efe2'))
        circle(d, bx + 32, by + dy, 40, fill=hexc('#f4efe2'))
    p_badge(d, 540, 420 + 10 * math.sin(t * 3), 50, a=int(255 * ease((t - 1.0) / 0.4)))
    text_block(img, ["Le phosphore est dans tout le vivant :",
                     ("votre ADN, vos os, et l'énergie de vos cellules.", 1.1)], t, 1060, '#ffffff', size=68)

def sc_plants(img, d, t, D):
    bg(d, '#1f3d22'); header(d, hexc('#b8f0a0'))
    d.rectangle([s(100), s(880), s(980), s(940)], fill=hexc('#5c4026'))
    for i in range(7):
        x = 160 + i * 127
        kk = ease((t - 0.2 - i * 0.12) / 1.2)
        if kk > 0: wheat(d, x, 880, 420 * kk, t)
    text_block(img, ["Les plantes en ont besoin pour pousser.",
                     ("Sans phosphore : pas de blé, pas de riz, pas de pain.", 1.2)], t, 1060, '#ffffff', size=68)

def sc_rock(img, d, t, D):
    bg(d, '#4a3420'); header(d, hexc('#ffd9a0'))
    rock_pile(d, 330, 880, 0.75)
    k = ease((t - 0.8) / 0.8)
    line(d, [(560, 640), (560 + 120 * k, 640)], '#ffd9a0', 10)
    if k > 0.9:
        line(d, [(660, 615), (690, 640), (660, 665)], '#ffd9a0', 10)
    bag(d, 830, 660, a=int(255 * ease((t - 1.4) / 0.5)))
    text_block(img, ["Pour nourrir 8 milliards d'humains, on l'extrait de roches (le phosphate)…",
                     ("…pour fabriquer des engrais.", 1.6)], t, 1040, '#ffffff', size=64)

def sc_mine(img, d, t, D):
    bg(d, '#3a2a4a'); header(d, hexc('#d9c2ff'))
    k = ease(t / 1.6)
    n = int(240 * k)
    ctext(d, f"{n} millions", 470, 120, '#ffb36b', FBK, ease(t / 0.3))
    ctext(d, "de tonnes par an", 620, 52, '#d9c2ff', FM, ease((t - 0.3) / 0.4))
    for i in range(10):
        x = 150 + ((t * 160 + i * 95) % 780)
        circle(d, x, 800 + 15 * math.sin(i), 16, fill=hexc('#c9b28a'))
    line(d, [(120, 830), (960, 830)], '#6a5a7a', 10)
    text_block(img, ["Chaque année, on en sort des mines environ 240 millions de tonnes."], t, 1080, '#ffffff', size=68)

def sc_morocco(img, d, t, D):
    bg(d, '#0f3a3a'); header(d, hexc('#a0f0e0'))
    k = ease((t - 0.3) / 1.4)
    cx, cy, r = 540, 630, 260
    circle(d, cx, cy, r, fill=hexc('#2f6f6a'))
    ext = 360 * (50 / 74) * k
    if ext > 1:
        d.pieslice([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], -90, -90 + ext, fill=hexc('#ff8a3d'))
    ctext(d, "≈ 2/3", cy - 50, 110, '#ffffff', FBK, ease((t - 1.6) / 0.4))
    text_block(img, ["Environ deux tiers des réserves connues sont…",
                     ("…dans un seul pays : le Maroc.", 1.6)], t, 1060, '#ffffff', size=72)

def sc_nosub(img, d, t, D):
    bg(d, '#4a1a2a'); header(d, hexc('#ffb3c8'))
    p_badge(d, 540, 620, 150)
    k = ease((t - 0.8) / 0.4)
    if k > 0:
        circle(d, 760, 450, 60 * k, fill=hexc('#ffffff'))
        f = font(FBK, int(80 * k) + 1)
        tw = f.getlength("?") / S
        d.text((s(760 - tw / 2), s(450 - 55 * k)), "?", font=f, fill=hexc('#4a1a2a'))
    text_block(img, ["Et il n'a aucun remplaçant.",
                     ("Aucune autre substance ne fait son travail.", 1.0)], t, 1060, '#ffffff', size=74)

def sc_boom(img, d, t, D):
    bg(d, '#5a1414'); header(d, hexc('#ffb3a0'))
    k = ease((t - 1.2) / 2.0)
    d.rectangle([s(100), s(760), s(980), s(800)], fill=hexc('#3a1a0a'))
    rock_pile(d, 540, 940, 1.0 - 0.8 * k)
    for i, x in enumerate((180, 360, 600, 780)):
        wheat(d, x, 760, 340, t, wilt=k)
    text_block(img, ["En 2009, une étude a estimé que la production pourrait plafonner entre 2030 et 2040.",
                     ("BOUM : moins d'engrais, moins de récoltes.", 2.0)], t, 1020, '#ffffff', size=60)

def sc_leak(img, d, t, D):
    bg(d, '#203a5a'); header(d, hexc('#a0d0ff'))
    # entonnoir : 5 billes entrent, 1 arrive dans l'assiette
    d.polygon([(s(300), s(360)), (s(780), s(360)), (s(580), s(560)), (s(500), s(560))], fill=hexc('#6a8ab0'))
    d.ellipse([s(400), s(820), s(680), s(900)], fill=hexc('#ffffff'))
    for i in range(5):
        p = (t * 0.6 + i * 0.2) % 1.0
        if i == 2:
            circle(d, 540, 380 + 480 * p, 16, fill=hexc('#ff8a3d'))
        else:
            side = -1 if i < 2 else 1
            circle(d, 540 + side * (60 + 300 * p), 560 + 260 * p, 14, fill=hexc('#ff8a3d', int(255 * (1 - p))))
    text_block(img, ["Le pire : seulement 1/5 du phosphore extrait finit dans nos assiettes.",
                     ("Le reste se perd en chemin.", 1.6)], t, 1060, '#ffffff', size=64)

def sc_joke(img, d, t, D):
    bg(d, '#f3ead6'); header(d, hexc('#6a5a3a'))
    # toilettes stylisées
    d.rounded_rectangle([s(420), s(360), s(660), s(520)], radius=s(20), fill=hexc('#ffffff'), outline=hexc('#6a5a3a'), width=s(8))
    d.ellipse([s(360), s(540), s(720), s(700)], fill=hexc('#ffffff'), outline=hexc('#6a5a3a'), width=s(8))
    d.rounded_rectangle([s(450), s(660), s(630), s(880)], radius=s(30), fill=hexc('#ffffff'), outline=hexc('#6a5a3a'), width=s(8))
    k = ease((t - 1.5) / 0.4)
    for i in range(3):
        sp = 0.5 + 0.5 * math.sin(t * 5 + i * 2)
        circle(d, 760 + i * 60, 420 - i * 40, (14 + 8 * sp) * k, fill=hexc('#f2c14e'))
    text_block(img, ["Bonne nouvelle : on sait en récupérer… dans les eaux usées.",
                     ("Votre pipi est une ressource stratégique.", 1.6)], t, 1030, '#2b2010', size=66)

def sc_science(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    k = ease((t - 0.2) / 0.4)
    ctext(d, "DES SIÈCLES", 420, 110, '#7ff0b0', FBK, k)
    ctext(d, "de réserves selon d'autres estimations", 560, 42, '#9a9aa8', FM, k)
    ctext(d, "USGS : « pas de pénurie imminente »", 760, 42, '#9a9aa8', FM, ease((t - 1.4) / 0.4))
    text_block(img, [("Ce pic 2030-2040 est très contesté. Le vrai défi : moins gaspiller, et recycler.", 0.6)],
               t, 1040, '#ffffff', size=64)

sc_title = scene_title(["LE PIC DU", "PHOSPHORE"], "Risque discuté · n°60", color='#6a4a14')
sc_end = scene_end("Bref : il reste du phosphore pour longtemps. Et des impôts pour toujours.", color='#6a4a14')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_life, 4.2), (sc_plants, 4.0), (sc_rock, 4.4),
    (sc_mine, 3.8), (sc_morocco, 4.4), (sc_nosub, 3.4), (sc_boom, 5.0), (sc_leak, 4.6),
    (sc_joke, 4.6), (sc_science, 5.0), (sc_end, 4.6),
]
