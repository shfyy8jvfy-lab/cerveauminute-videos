"""Épisode 66 — La maladie qui rase une culture : la banane Cavendish et le champignon TR4.
Sources :
- Wikipedia « Panama disease » + APS (apsnet.org, « Panama Disease: An Old Nemesis Rears Its Ugly Head ») :
  la fusariose (maladie de Panama, champignon Fusarium) a détruit les plantations de Gros Michel ;
  dans les années 1950-60 l'industrie est passée à la Cavendish, résistante à la race 1.
- ASM, « Clone Wars: How Fusarium Fungi Control the Banana Industry » (2021) : les bananes d'export
  sont stériles et multipliées par clonage (rejets), donc génétiquement identiques et vulnérables.
- FAO (fao.org, bananes / TR4) : la race tropicale 4 (TR4) tue la Cavendish ; les spores survivent
  des décennies dans le sol ; aucun fongicide efficace. Cavendish ≈ la quasi-totalité des bananes exportées.
- National Geographic (2019) / IICA : TR4 confirmé en Colombie en 2019 (première fois en Amérique latine),
  après l'Asie (années 1990), l'Australie et l'Afrique (Mozambique) ; Pérou en 2021.
- FSANZ / OGTR (Australie), 2024 : banane Cavendish génétiquement modifiée QCAV-4, résistante au TR4,
  autorisée en Australie.
Choix prudents : pas de chiffre exact de population dépendante (« des millions de familles ») ;
pas d'affirmation sur le goût « bonbon » de la Gros Michel.
"""
from engine import *

EPISODE = 66
BOOM_SCENE = 8
LEGENDE = """Épisode 66 : la banane en voie de disparition 🍌🍄

Presque toutes les bananes qu'on exporte sont des clones d'une seule variété, la Cavendish. Problème : un champignon du sol, le TR4, la tue, survit des décennies dans la terre et a atteint l'Amérique latine en 2019 (FAO). C'est déjà arrivé à la banane d'avant, la Gros Michel, dans les années 1950.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #banane #agriculture #biodiversité #champignon #science #vulgarisation #alimentation"""

YEL, YEL2, BRN, SICK = '#ffd84a', '#e8b820', '#5a3a1a', '#8a7a3a'

# ---------- fil rouge : la banane ----------
def banana(d, cx, cy, sc=1.0, col=YEL, edge=YEL2, spots=0, rot=0.0):
    """Banane = croissant épais (arc de cercle), petite queue brune, taches optionnelles."""
    R = 230 * sc
    outer, inner = [], []
    n = 28
    a0, a1 = math.radians(200), math.radians(340)
    for i in range(n + 1):
        u = i / n
        a = a0 + (a1 - a0) * u
        th = 70 * sc * math.sin(math.pi * u) ** 0.7 + 6 * sc
        ox, oy = R * math.cos(a), -R * math.sin(a)
        ix, iy = (R - th) * math.cos(a), -(R - th) * math.sin(a)
        outer.append((ox, oy)); inner.append((ix, iy))
    pts = outer + inner[::-1]
    cr, sr = math.cos(rot), math.sin(rot)
    def tr(p):
        x, y = p
        return (s(cx + x * cr - y * sr), s(cy - 0.55 * R + x * sr + y * cr))
    d.polygon([tr(p) for p in pts], fill=hexc(col), outline=hexc(edge), width=s(5))
    # queue
    sx, sy = outer[-1]
    d.polygon([tr((sx - 4 * sc, sy - 6 * sc)), tr((sx + 30 * sc, sy - 30 * sc)),
               tr((sx + 40 * sc, sy - 18 * sc)), tr((sx + 6 * sc, sy + 10 * sc))], fill=hexc(BRN))
    circle(d, *[v / S for v in tr(outer[0])], 9 * sc, fill=hexc(BRN))
    random.seed(7)
    for k in range(spots):
        u = random.uniform(0.15, 0.85)
        a = a0 + (a1 - a0) * u
        r = R - random.uniform(15, 45) * sc
        x, y = tr((r * math.cos(a), -r * math.sin(a)))
        circle(d, x / S, y / S, random.uniform(7, 14) * sc, fill=hexc(BRN, 220))

def plant(d, x, base, h, col='#3fae5a', droop=0.0):
    d.rounded_rectangle([s(x - 18), s(base - h), s(x + 18), s(base)], radius=s(14), fill=hexc('#6b8f3a' if droop < 0.5 else '#8a7a4a'))
    c = hexc(col)
    for sgn in (-1, 1):
        for j, L in enumerate((150, 120)):
            yy = base - h + 10 + j * 30
            tip = (x + sgn * L, yy - 60 + 160 * droop)
            d.polygon([(s(x), s(yy)), (s(x + sgn * L * 0.5), s(yy - 60 + 60 * droop)),
                       (s(tip[0]), s(tip[1])), (s(x + sgn * L * 0.5), s(yy - 20 + 80 * droop))], fill=c)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#16301e'); header(d, hexc('#b8f0c0'))
    wob = 0.08 * math.sin(t * 3)
    banana(d, 540, 680, 1.7, rot=wob)
    k = ease((t - 1.2) / 0.4)
    ctext(d, "?", 330, 120, '#ffd84a', FBK, k)
    text_block(img, ["Et si votre fruit préféré était en train de disparaître ?"], t, 1060, '#ffffff', size=80)

def sc_clones(img, d, t, D):
    bg(d, '#2a2350'); header(d, hexc('#cfc4ff'))
    for i in range(4):
        k = ease((t - 0.2 - i * 0.35) / 0.4)
        if k > 0:
            banana(d, 180 + i * 240, 640 + 30 * (1 - k), 0.55)
    ctext(d, "copie · copie · copie · copie", 800, 44, '#cfc4ff', FM, ease((t - 1.6) / 0.4))
    text_block(img, ["Les bananes du commerce n'ont pas de vraies graines. On les replante par bouture :",
                     ("ce sont des clones.", 1.6)], t, 1020, '#ffffff', size=64)

def sc_weak(img, d, t, D):
    bg(d, '#3a2a12'); header(d, hexc('#ffe0a0'))
    for i in range(4):
        sick = ease((t - 1.6 - i * 0.2) / 0.5)
        banana(d, 180 + i * 240, 640, 0.55, col=YEL if sick < 0.5 else SICK, spots=int(8 * sick))
    text_block(img, ["Mêmes gènes, mêmes faiblesses.",
                     ("Une maladie qui en tue une… peut toutes les tuer.", 1.4)], t, 1040, '#ffffff', size=68)

def sc_grosmichel(img, d, t, D):
    bg(d, '#1d3a4a'); header(d, hexc('#a8e0ff'))
    k = ease((t - 1.8) / 1.2)
    banana(d, 540, 700, 1.4, col=YEL if k < 0.4 else SICK, spots=int(14 * k), rot=0.5 * k)
    ctext(d, "Gros Michel", 360, 58, '#ffffff', FB, ease((t - 0.3) / 0.4))
    ctext(d, "1950", 860, 64, '#a8e0ff', FBK, ease((t - 0.6) / 0.4))
    text_block(img, ["C'est déjà arrivé ! Dans les années 1950, un champignon a ravagé la banane star de l'époque : la Gros Michel."],
               t, 1030, '#ffffff', size=62)

def sc_cavendish(img, d, t, D):
    bg(d, '#4a1d3a'); header(d, hexc('#ffc0e0'))
    # rayon de supermarché
    d.rounded_rectangle([s(140), s(780), s(940), s(820)], radius=s(10), fill=hexc('#c8a0b8'))
    for i in range(3):
        k = ease((t - 0.2 - i * 0.3) / 0.4)
        if k > 0:
            banana(d, 300 + i * 240, 760 - 40 * (1 - k), 0.6)
    ctext(d, "Cavendish", 380, 58, '#ffffff', FB, ease((t - 0.3) / 0.4))
    text_block(img, ["On l'a remplacée par la Cavendish…", ("…celle de votre supermarché.", 1.4)], t, 1040, '#ffffff', size=68)

def sc_tr4(img, d, t, D):
    bg(d, '#2e3a14'); header(d, hexc('#e0f0a0'))
    d.rectangle([s(0), s(780), s(1080), s(950)], fill=hexc('#5a3e22'))
    banana(d, 540, 640, 1.2)
    for i in range(9):
        ph = (t * 0.35 + i / 9) % 1
        x = 160 + i * 95
        circle(d, x, 900 - ph * 120, 10, fill=hexc('#d6e86a', int(230 * (1 - ph))))
    ctext(d, "TR4", 330, 90, '#d6e86a', FBK, ease((t - 0.8) / 0.4))
    text_block(img, ["Mais un nouveau champignon s'attaque à elle : le TR4 (fusariose, ou maladie de Panama)."],
               t, 1040, '#ffffff', size=64)

def sc_soil(img, d, t, D):
    bg(d, '#3a2a1a'); header(d, hexc('#f0d0a0'))
    d.rectangle([s(0), s(860), s(1080), s(950)], fill=hexc('#5a3e22'))
    for i in range(5):
        dr = ease((t - 0.8 - i * 0.25) / 0.8)
        plant(d, 140 + i * 200, 860, 260, col='#3fae5a' if dr < 0.5 else '#9a8a4a', droop=dr)
    for i in range(14):
        circle(d, 60 + i * 75, 905 + 15 * math.sin(i * 1.7 + t), 7, fill=hexc('#d6e86a', 200))
    text_block(img, ["Il tue le bananier par les racines. Ses spores restent dans le sol pendant des décennies.",
                     ("Et aucun produit ne l'arrête.", 1.8)], t, 1030, '#ffffff', size=62)

def sc_boom(img, d, t, D):
    bg(d, '#5a1414'); header(d, hexc('#ffb3b3'))
    sh = 10 * math.sin(t * 45) * max(0, 1 - t / 1.0)
    k = ease(t / 1.4)
    banana(d, 540 + sh, 680, 1.6, col=YEL if k < 0.3 else SICK, spots=int(20 * k), rot=0.6 * k)
    text_block(img, ["Champ touché ?", ("Perdue. Pour longtemps.", 1.2)], t, 1080, '#ffffff', size=80)

def sc_map(img, d, t, D):
    bg(d, '#0f2a44'); header(d, hexc('#9fd0ff'))
    spots = [("Asie", 800, 500, 0.2), ("Australie", 850, 830, 0.8), ("Afrique", 540, 700, 1.4), ("Colombie 2019", 230, 560, 2.0)]
    f = font(FB, 40)
    for name, x, y, ap in spots:
        k = ease((t - ap) / 0.4)
        if k > 0:
            circle(d, x, y, 45 * k + 8 * math.sin(t * 4) * k, fill=hexc('#ff5f5f', 90))
            circle(d, x, y, 18 * k, fill=hexc('#ff5f5f'))
            d.text((s(x) - f.getlength(name) / 2, s(y - 110)), name, font=f, fill=hexc('#ffffff', int(255 * k)))
    text_block(img, ["Parti d'Asie, il a gagné l'Australie, l'Afrique…", ("…puis l'Amérique latine en 2019.", 2.0)],
               t, 1060, '#ffffff', size=66)

def sc_joke(img, d, t, D):
    bg(d, '#ffe9a8'); header(d, hexc('#7a5a10'))
    # bol de compote
    d.chord([s(340), s(520), s(740), s(820)], 0, 180, fill=hexc('#ffffff'), outline=hexc('#7a5a10'), width=s(8))
    d.ellipse([s(350), s(640), s(730), s(700)], fill=hexc('#e0b060'))
    circle(d, 540 + 40 * math.sin(t * 2), 600, 30, fill=hexc('#c0392b'))
    line(d, [(540 + 40 * math.sin(t * 2), 570), (548 + 40 * math.sin(t * 2), 545)], '#5a3a1a', 6)
    text_block(img, ["Plan B pour le goûter : la compote de pommes.", ("Personne n'est prêt.", 1.8)], t, 1050, '#3a2a05', size=68)

def sc_science(img, d, t, D):
    bg(d, '#14384a'); header(d, hexc('#a8e8ff'))
    for i in range(6):
        k = ease((t - 0.2 - i * 0.12) / 0.4)
        if k > 0:
            banana(d, 220 + (i % 3) * 320, 520 + (i // 3) * 250 + 20 * (1 - k), 0.6)
    text_block(img, ["L'humanité ? Pas menacée.",
                     ("Mais pour des millions de familles, la banane, c'est le repas de base… et le salaire.", 1.2)],
               t, 1020, '#ffffff', size=62)

def sc_hope(img, d, t, D):
    bg(d, '#1e4a2a'); header(d, hexc('#b8f0c0'))
    banana(d, 540, 660, 1.3)
    k = ease((t - 0.8) / 0.5)
    circle(d, 540, 620, 300, outline=hexc('#7fe0a0', int(255 * k)), width=10)
    ctext(d, "résistante", 940, 54, '#7fe0a0', FB, k)
    text_block(img, ["La parade : de nouvelles variétés résistantes.",
                     ("Une banane modifiée contre le TR4 a été autorisée en Australie en 2024.", 1.5)],
               t, 1030, '#ffffff', size=60)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "RÉEL", 420, 170, '#ffd84a', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "mais pas la fin du monde", 640, 48, '#9a9aa8', FM, ease((t - 0.6) / 0.4))
    text_block(img, [("Le vrai danger : tout miser sur une seule variété.", 0.9)], t, 1040, '#ffffff', size=66)

sc_title = scene_title(["LA BANANE", "EN DANGER"], "Scénario d'extinction n°66", color='#7a5a00')
sc_end = scene_end("Bref : la banane est menacée, pas l'humanité. Vos impôts, eux, jamais en rupture.", color='#7a5a00')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_clones, 4.0), (sc_weak, 4.0), (sc_grosmichel, 4.4),
    (sc_cavendish, 3.6), (sc_tr4, 4.0), (sc_soil, 4.6), (sc_boom, 3.2), (sc_map, 4.2),
    (sc_joke, 3.8), (sc_science, 4.2), (sc_hope, 4.4), (sc_end, 4.6),
]
