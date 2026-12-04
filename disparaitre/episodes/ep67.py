"""Épisode 67 — La sixième extinction de masse (la biodiversité qui s'effondre).
Sources :
- IPBES, Évaluation mondiale de la biodiversité (mai 2019), communiqué ONU / PNUE : environ 1 million
  d'espèces animales et végétales menacées d'extinction ; taux d'extinction actuel « au moins des dizaines
  à des centaines de fois » supérieur à la moyenne des 10 derniers millions d'années ; 5 causes principales :
  changement d'usage des terres et des mers, exploitation directe (chasse, pêche), climat, pollution,
  espèces exotiques envahissantes.
- WWF / ZSL, Rapport Planète Vivante 2024 (oct. 2024) : déclin moyen de 73 % de la taille des populations
  d'animaux sauvages suivies depuis 1970 (c'est une moyenne de populations, pas 73 % des animaux).
- Barnosky et al., Nature 2011 ; Live Science / Science News / The Conversation (« are we in a sixth mass
  extinction? ») : extinction de masse = perte d'environ 75 % des espèces en un temps géologiquement court ;
  5 grandes extinctions, la dernière il y a 66 millions d'années (fin des dinosaures non aviens) ;
  débat : les disparitions confirmées restent loin de ce seuil, mais la tendance pourrait y mener en
  quelques siècles si rien ne change.
Choix prudents : pas de pourcentage précis d'espèces déjà disparues ; humanité non menacée directement.
"""
from engine import *

EPISODE = 67
BOOM_SCENE = 8
LEGENDE = """Épisode 67 : la sixième extinction 🧱🐸

Selon l'IPBES (le « GIEC de la biodiversité »), environ 1 million d'espèces sont menacées d'extinction, et elles disparaissent des dizaines à des centaines de fois plus vite que la normale. Depuis 1970, les populations d'animaux sauvages suivies ont chuté de 73 % en moyenne (WWF, 2024). Bonne nouvelle : on est encore loin d'une vraie extinction de masse, et la tendance peut s'inverser.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #biodiversité #extinction #nature #écologie #science #vulgarisation #animaux"""

BLOCK = '#d9a066'; BLOCK2 = '#b97a3e'; RED = '#ff5a4f'

# ---------- fil rouge : la tour de blocs du vivant ----------
def rblock(d, cx, cy, w, h, rot, col, edge, a=255):
    cr, sr = math.cos(rot), math.sin(rot)
    pts = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    P = [(s(cx + x * cr - y * sr), s(cy + x * sr + y * cr)) for x, y in pts]
    d.polygon(P, fill=hexc(col, a), outline=hexc(edge, a), width=s(4))

def tower_blocks(cx, base, rows=9, bw=90, bh=46):
    """Liste de blocs (cx, cy, w, h) : rangées alternées 3 petits blocs / 1 long bloc (vue de face)."""
    out = []
    for r in range(rows):
        y = base - bh / 2 - r * bh
        if r % 2 == 0:
            for j in (-1, 0, 1):
                out.append((cx + j * bw, y, bw - 4, bh - 4))
        else:
            out.append((cx, y, 3 * bw - 4, bh - 4))
    return out

def tower(d, cx, base, rows=9, missing=(), red=(), fall=0.0, sc=1.0, t=0.0, wob=0.0):
    blocks = tower_blocks(cx, base, rows, 90 * sc, 46 * sc)
    random.seed(11)
    for i, (x, y, w, h) in enumerate(blocks):
        vx, rotv = random.uniform(-260, 260), random.uniform(-1.6, 1.6)
        if i in missing:
            continue
        hgt = (base - y)
        sway = wob * hgt / 400 * math.sin(t * 5)
        col = RED if i in red else BLOCK
        edge = '#8a2a22' if i in red else BLOCK2
        if fall > 0:
            fx = x + vx * fall
            fy = min(base - h / 2, y + (hgt * 0.2 + 500) * fall ** 2)
            rblock(d, fx, fy, w, h, rotv * fall, col, edge)
        else:
            rblock(d, x + sway, y, w, h, 0.02 * sway / 10, col, edge)

def nblocks(rows=9):
    return len(tower_blocks(0, 0, rows))

def side_blocks(rows=12):
    """Indices des petits blocs latéraux (ceux qu'on peut retirer sans faire flotter la tour)."""
    out, i = [], 0
    for r in range(rows):
        if r % 2 == 0:
            if r > 0: out += [i, i + 2]
            i += 3
        else:
            i += 1
    return out

def ground(d, y, col):
    d.rounded_rectangle([s(160), s(y), s(920), s(y + 22)], radius=s(10), fill=hexc(col))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#18301f'); header(d, hexc('#b8f0c0'))
    ground(d, 930, '#4f7a58')
    tower(d, 540, 930, rows=12, sc=1.0, t=t, wob=6)
    text_block(img, ["Et si une extinction de masse avait déjà commencé… sans faire de bruit ?"], t, 1060, '#ffffff', size=74)

def sc_five(img, d, t, D):
    bg(d, '#1d2a4a'); header(d, hexc('#a8c4ff'))
    line(d, [(120, 640), (960, 640)], '#a8c4ff', 8)
    for i in range(5):
        k = ease((t - 0.2 - i * 0.3) / 0.35)
        if k <= 0: continue
        x = 180 + i * 180
        circle(d, x, 640, 46 * k, fill=hexc('#ff8a7a'))
        line(d, [(x - 20, 620), (x + 20, 660)], '#1d2a4a', 9)
        line(d, [(x + 20, 620), (x - 20, 660)], '#1d2a4a', 9)
    k = ease((t - 1.9) / 0.4)
    ctext(d, "il y a 66 millions d'années", 740, 40, '#a8c4ff', FM, k)
    if k > 0:
        line(d, [(900, 700), (900, 728)], hexc('#a8c4ff', int(255 * k)), 5)
    ctext(d, "5", 380, 140, '#ffffff', FBK, ease(t / 0.4))
    text_block(img, ["La Terre a déjà connu 5 grandes extinctions.",
                     ("La dernière ? Celle des dinosaures.", 1.6)], t, 1050, '#ffffff', size=68)

def sc_def(img, d, t, D):
    bg(d, '#3a1d4a'); header(d, hexc('#e0c0ff'))
    cols = ['#7fe0a0', '#7fc8ff', '#ffd84a', '#ff9ad0']
    for i in range(4):
        k = 1.0 if i == 0 else 1 - ease((t - 1.2 - i * 0.35) / 0.4)
        x = 240 + i * 200
        if k > 0.02:
            circle(d, x, 620 - 30 * (1 - k), 70 * (0.6 + 0.4 * k), fill=hexc(cols[i], int(255 * k)))
            circle(d, x - 20, 600, 9 * k, fill=hexc('#000000', int(200 * k)))
            circle(d, x + 20, 600, 9 * k, fill=hexc('#000000', int(200 * k)))
    ctext(d, "3 sur 4", 790, 70, '#e0c0ff', FBK, ease((t - 2.2) / 0.4))
    text_block(img, ["Une extinction de masse, c'est quand au moins 3 espèces sur 4 disparaissent, en peu de temps."],
               t, 1040, '#ffffff', size=64)

def sc_tower(img, d, t, D):
    bg(d, '#4a3014'); header(d, hexc('#ffd8a8'))
    ground(d, 930, '#7a5428')
    n = nblocks(12)
    shown = int(n * ease(t / 1.4))
    tower(d, 540, 930, rows=12, missing=set(range(shown, n)))
    text_block(img, ["Imaginez le vivant comme une tour de blocs.",
                     ("Chaque bloc est une espèce : arbres, abeilles, poissons… et nous.", 1.3)], t, 1030, '#ffffff', size=64)

def sc_million(img, d, t, D):
    bg(d, '#143a3a'); header(d, hexc('#a8f0e8'))
    ground(d, 930, '#3a6a6a')
    random.seed(5)
    reds = set(random.sample(range(nblocks(11)), 6))
    shown = {i for i in reds if t > 0.6 + (i % 5) * 0.2}
    tower(d, 540, 930, rows=11, red=shown)
    ctext(d, "1 000 000", 290, 72, RED, FBK, ease((t - 0.2) / 0.4))
    text_block(img, ["Selon l'ONU (IPBES, 2019), environ 1 million d'espèces sont menacées de disparaître."],
               t, 1060, '#ffffff', size=64)

def sc_speed(img, d, t, D):
    bg(d, '#4a1d2a'); header(d, hexc('#ffc0d0'))
    ground(d, 930, '#7a3a4a')
    random.seed(8)
    order = random.sample(side_blocks(12), 8)
    gone = set(o for j, o in enumerate(order) if t > 0.5 + j * 0.3)
    tower(d, 540, 930, rows=12, missing=gone, t=t, wob=4)
    text_block(img, ["Et elles disparaissent des dizaines à des centaines de fois plus vite que la normale."],
               t, 1060, '#ffffff', size=64)

def sc_causes(img, d, t, D):
    bg(d, '#1e2e14'); header(d, hexc('#d8f0a8'))
    items = ["forêts rasées", "chasse et pêche", "climat qui change", "pollution", "espèces envahissantes"]
    for i, it in enumerate(items):
        k = ease((t - 0.5 - i * 0.35) / 0.3)
        if k <= 0: continue
        y = 360 + i * 115
        rblock(d, 290, y + 30, 70, 40, 0, RED, '#8a2a22', int(255 * k))
        f = font(FB, 52)
        d.text((s(360), s(y)), it, font=f, fill=hexc('#ffffff', int(255 * k)))
    text_block(img, ["Le coupable ?", ("Nous.", 0.5)], t, 1060, '#ffffff', size=84)

def sc_boom(img, d, t, D):
    bg(d, '#5a1010'); header(d, hexc('#ffb3b3'))
    ground(d, 930, '#8a2a2a')
    random.seed(8)
    gone = set(random.sample(side_blocks(12), 8))
    fall = ease((t - 0.7) / 1.4) if t > 0.7 else 0
    tower(d, 540, 930, rows=12, missing=gone, fall=fall, t=t, wob=18 if t < 0.7 else 0)
    text_block(img, ["Retirez trop de blocs…", ("…et toute la tour s'écroule. Nous compris.", 1.1)], t, 1090, '#ffffff', size=70)

def sc_joke(img, d, t, D):
    bg(d, '#ffe9c8'); header(d, hexc('#7a4a10'))
    ground(d, 930, '#c89a60')
    tower(d, 540, 930, rows=8, missing={6})
    k = ease((t - 0.3) / 1.2)
    rblock(d, 630 + 260 * k, 930 - 23 - 2 * 46, 86, 42, 0, BLOCK, BLOCK2)
    text_block(img, ["Comme au jeu de la tour en bois : chacun est sûr que ce n'est pas SON bloc qui fera tout tomber."],
               t, 1040, '#3a2205', size=62)

def sc_pop(img, d, t, D):
    bg(d, '#0f2a44'); header(d, hexc('#9fd0ff'))
    k = ease((t - 0.3) / 1.6)
    h0 = 420
    d.rounded_rectangle([s(260), s(900 - h0), s(440), s(900)], radius=s(16), fill=hexc('#7fc8ff'))
    hh = h0 * (1 - 0.73 * k)
    d.rounded_rectangle([s(640), s(900 - hh), s(820), s(900)], radius=s(16), fill=hexc(RED))
    ctext(d, "1970              2020", 920, 40, '#9fd0ff', FM, 1)
    f = font(FBK, 90)
    lab = f"-{int(73 * k)} %"
    d.text((s(730) - f.getlength(lab) / 2, s(900 - hh - 120)), lab, font=f, fill=hexc('#ffffff'))
    text_block(img, ["Depuis 1970, les populations d'animaux sauvages suivies ont fondu de 73 % en moyenne (WWF, 2024)."],
               t, 1060, '#ffffff', size=60)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "PAS ENCORE", 400, 120, '#ffd84a', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "une extinction de masse", 560, 48, '#9a9aa8', FM, ease((t - 0.6) / 0.4))
    text_block(img, ["Les disparitions confirmées sont encore loin de ce seuil.",
                     ("Mais à ce rythme, on pourrait y arriver en quelques siècles.", 1.5)], t, 1020, '#ffffff', size=62)

def sc_hope(img, d, t, D):
    bg(d, '#1e4a2a'); header(d, hexc('#b8f0c0'))
    ground(d, 930, '#4f8a5a')
    random.seed(8)
    order = random.sample(side_blocks(12), 8)
    back = set(o for j, o in enumerate(order) if t < 0.5 + j * 0.25)
    tower(d, 540, 930, rows=12, missing=back)
    text_block(img, ["La bonne nouvelle : les blocs, on peut encore les remettre.",
                     ("Zones protégées, espèces sauvées… ça marche.", 1.4)], t, 1040, '#ffffff', size=62)

sc_title = scene_title(["LE VIVANT", "S'EFFACE"], "Scénario d'extinction n°67", color='#1f6a3a')
sc_end = scene_end("Bref : la nature vacille, rien n'est joué. Vos impôts, eux, ne sont pas une espèce menacée.", color='#1f6a3a')

SCENES = [
    (sc_hook, 3.0), (sc_title, 2.4), (sc_five, 4.4), (sc_def, 4.0), (sc_tower, 3.8),
    (sc_million, 4.4), (sc_speed, 3.8), (sc_causes, 3.8), (sc_boom, 3.4),
    (sc_joke, 4.4), (sc_pop, 4.4), (sc_verdict, 4.6), (sc_hope, 4.0), (sc_end, 4.6),
]
