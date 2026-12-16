"""Épisode 91 — La géo-ingénierie solaire qui tourne mal (le « choc de terminaison »).
Sources :
- Parker & Irvine 2018, Earth's Future (Harvard/UCL) : définition du choc de terminaison ; environ la moitié de la
  réponse à l'équilibre revient en dix ans ; aérosols : durée de vie ~1 an ; quelques mois pour redéployer ;
  risque « beaucoup moins probable » que supposé, mais pas à écarter ; meilleure protection = baisser les émissions.
- Carbon Brief (2018) sur cette étude : même définition, fenêtre de « quelques mois », avis critiques (Robock, Jones).
- Trisos et al. 2018, Nature Ecology & Evolution + Yale : après un arrêt brutal, les climats se déplacent
  d'environ 10 km par an sur les continents (médiane 10,4 ; plus de 4 fois le rythme récent).
- NASA Earth Observatory et USGS : Pinatubo 1991, 15-17 Mt de SO2, refroidissement d'environ 0,5-0,6 °C.
"""
from engine import *

EPISODE = 91
BOOM_SCENE = 8
LEGENDE = """Épisode 91 : le parasol géant qui casse ⛱️🌍

Pour refroidir la planète, certains imaginent de répandre de fines gouttes très haut dans le ciel, comme le fait un gros volcan. Le danger : si on arrêtait d'un coup, la chaleur cachée reviendrait très vite. C'est le « choc de terminaison ». Après un arrêt brutal, les climats se déplaceraient d'environ 10 km par an sur les continents (Trisos et al., Nature Ecology & Evolution, 2018). D'autres chercheurs jugent ce scénario évitable : il resterait quelques mois pour relancer le système (Parker et Irvine, 2018).

On va tous disparaître… mais pas aujourd'hui.

#findumonde #climat #géoingénierie #parasol #science #vulgarisation #scienceenfrançais"""

RED, CREAM, SUN = '#f0503c', '#fff3dc', '#ffc93c'

# ---------- petits dessins ----------
def rrect(d, x0, y0, x1, y1, r, col):
    d.rounded_rectangle([s(x0), s(y0), s(x1), s(y1)], radius=s(r), fill=hexc(col))

def ctext_at(d, txt, cx, y, col, size=46, fp=FB):
    f = font(fp, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(col))

def mix(a, b, k):
    k = max(0, min(1, k)); A, B = hexc(a), hexc(b)
    return tuple(int(x + (y - x) * k) for x, y in zip(A, B))

def earth(d, cx, cy, r, heat=0.0):
    circle(d, cx, cy, r, fill=mix('#3f8fe0', '#e0562f', heat))
    g = mix('#5cc77a', '#a8622a', heat)
    for x, y, a, b in ((-.42, -.28, .36, .26), (.36, .22, .34, .3), (.18, -.58, .26, .14), (-.3, .5, .2, .16)):
        d.ellipse([s(cx + (x - a) * r), s(cy + (y - b) * r), s(cx + (x + a) * r), s(cy + (y + b) * r)], fill=g)

def sun(d, cx, cy, r, t, col=SUN):
    for i in range(12):
        a = i * math.pi / 6 + t * .4; q = r * (1.55 + .1 * math.sin(t * 4 + i))
        line(d, [(cx + r * 1.22 * math.cos(a), cy + r * 1.22 * math.sin(a)), (cx + q * math.cos(a), cy + q * math.sin(a))], col, 11)
    circle(d, cx, cy, r, fill=hexc(col))

def parasol(d, cx, y, w, h, pole=0, c1=RED, c2=CREAM):
    """Toile bombée : y = bas de la toile, w = demi-largeur, h = hauteur."""
    if pole: rrect(d, cx - 8, y - h, cx + 8, y + pole, 6, '#c9b28a')
    for i, q in enumerate((1, .62, .22)):
        d.pieslice([s(cx - w * q), s(y - h), s(cx + w * q), s(y + h)], 180, 360, fill=hexc(c1 if i % 2 == 0 else c2))
    circle(d, cx, y - h - 6, 13, fill=hexc('#c9b28a'))

def plane(d, cx, cy, k=1.0, col='#ffffff'):
    d.polygon([(s(cx - 20 * k), s(cy)), (s(cx - 62 * k), s(cy + 56 * k)), (s(cx - 34 * k), s(cy + 56 * k)), (s(cx + 34 * k), s(cy))], fill=hexc('#c4d3e6'))
    rrect(d, cx - 100 * k, cy - 20 * k, cx + 100 * k, cy + 20 * k, 20 * k, col)
    d.polygon([(s(cx - 98 * k), s(cy)), (s(cx - 122 * k), s(cy - 58 * k)), (s(cx - 88 * k), s(cy - 58 * k)), (s(cx - 52 * k), s(cy - 8 * k))], fill=hexc(RED))
    for i in range(5): circle(d, cx + (-40 + i * 24) * k, cy - 3 * k, 6 * k, fill=hexc('#2b5f9e'))

def palm(d, x, y, h):
    line(d, [(x, y), (x + 10, y - h * .5), (x + 4, y - h)], '#8a5a2c', 16)
    for a in (-2.9, -2.3, -1.6, -.85, -.25):
        line(d, [(x + 4, y - h), (x + 4 + 52 * math.cos(a), y - h + 40 * math.sin(a)), (x + 4 + 88 * math.cos(a), y - h + 34 * math.sin(a) + 34)], '#2f9a56', 15)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#17305f'); header(d, hexc('#b8d4ff'))
    for i, (x, y, r, ph) in enumerate(STARS[:90]):
        if 260 < y < 980: circle(d, x, y, r, fill=hexc('#ffffff', int(130 + 90 * math.sin(t * 2 + ph * 6))))
    sun(d, 900, 385, 62, t)
    k = ease((t - .4) / .9)
    earth(d, 540, 780, 165)
    parasol(d, 540, 590 - 10 * math.sin(t * 2), 40 + 250 * k, 190 - 20 * k, pole=30)
    text_block(img, ["Et si on installait un parasol à la Terre…", ("puis qu'on le refermait d'un coup ?", 1.3)], t, 1050, '#ffffff', size=78)

def sc_shade(img, d, t, D):
    bg(d, '#c2541c'); header(d, hexc('#ffe0c2'))
    k = ease((t - .2) / 2)
    earth(d, 400, 640, 230); ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
    circle(ImageDraw.Draw(ov), 400, 640, 230, fill=(255, 70, 20, int(120 * k))); img.alpha_composite(ov); d = ImageDraw.Draw(img)
    rrect(d, 760, 360, 840, 830, 40, '#ffffff'); circle(d, 800, 850, 72, fill=hexc('#ffffff'))
    circle(d, 800, 850, 52, fill=hexc('#e02a2a')); rrect(d, 780, 720 - 300 * k, 820, 850, 20, '#e02a2a')
    for i in range(6): line(d, [(856, 420 + i * 62), (890, 420 + i * 62)], '#ffe0c2', 7)
    text_block(img, ["La Terre chauffe.", ("Alors des chercheurs étudient une idée folle : lui faire un peu d'ombre.", .9)], t, 1050, '#ffffff', size=72)

random.seed(9)
DROPS = [(random.uniform(0, 1), random.uniform(0, 1), random.uniform(5, 11)) for _ in range(90)]
def sc_planes(img, d, t, D):
    bg(d, '#0c6f94'); header(d, hexc('#bdf0ff'))
    sun(d, 540, 350, 52, t)
    x1, x2 = 180 + 190 * t, 20 + 190 * t
    for u, v, r in DROPS:
        row = 0 if v < .5 else 1
        head = (x1 if row == 0 else x2) - 110
        x = head * u
        if x > 0: circle(d, x, (565 if row == 0 else 735) + 34 * math.sin(v * 40) + 18 * math.sin(t + u * 9), r, fill=hexc('#fff0b0'))
    plane(d, x1, 560, 1.0); plane(d, x2, 730, .85)
    d.ellipse([s(-700), s(890), s(1780), s(3600)], fill=hexc('#0a5270'))
    text_block(img, ["Le plan : des avions répandent de fines gouttes, très haut.", ("Elles renvoient un peu de soleil vers l'espace.", 1.4)], t, 1050, '#ffffff', size=70)

def sc_pinatubo(img, d, t, D):
    bg(d, '#5a3a78'); header(d, hexc('#e6ccff'))
    d.polygon([(s(90), s(950)), (s(290), s(690)), (s(410), s(690)), (s(610), s(950))], fill=hexc('#3a2350'))
    k = ease((t - .2) / 1.2)
    for i in range(8): circle(d, 350 + 12 * math.sin(i * 2 + t * 2), 680 - i * 30 * k, 40 + 5 * i * k, fill=hexc('#b5a0c4'))
    for j in range(7): circle(d, 350 + (j - 3) * 62 * k, 430 + 8 * math.sin(t * 2 + j), 50 * k + 3, fill=hexc('#cdbcd8'))
    ctext_at(d, "Pinatubo, 1991", 800, 480, '#e6ccff', 44, FM)
    k2 = ease((t - 1.2) / .4)
    if k2 > 0: ctext_at(d, "–0,5 °C", 800, 560 + 30 * (1 - k2), '#8fe3ff', 100, FBK)
    text_block(img, ["Les gros volcans le font déjà.", ("En 1991, l'un d'eux a refroidi toute la planète d'environ un demi-degré.", 1.1)], t, 1050, '#ffffff', size=70)

def sc_hide(img, d, t, D):
    bg(d, '#1d6b4a'); header(d, hexc('#b8f5d4'))
    parasol(d, 540, 560, 400, 210, pole=370)
    rrect(d, 120, 925, 960, 945, 8, '#0f4630')
    n = int(3 + 9 * ease((t - .6) / 2.4))
    for i in range(n):
        x = 190 + (i % 6) * 140; y = 865 - (i // 6) * 115 + 4 * math.sin(t * 3 + i)
        circle(d, x, y, 54, fill=hexc('#2b2f36')); ctext_at(d, "CO₂", x, y - 23, '#ffffff', 38)
    text_block(img, ["Le piège : ce parasol n'enlève pas le CO₂.", ("Il cache la chaleur. Il ne la supprime pas.", 1.5)], t, 1050, '#ffffff', size=74)

def sc_refill(img, d, t, D):
    bg(d, '#d99a1e'); header(d, hexc('#4a3000'))
    # sablier
    cx = 540; p = min(1, t / D)
    rrect(d, 370, 330, 710, 368, 12, '#5a3a10'); rrect(d, 370, 902, 710, 940, 12, '#5a3a10')
    d.polygon([(s(400), s(368)), (s(680), s(368)), (s(552), s(635)), (s(680), s(902)), (s(400), s(902)), (s(528), s(635))], fill=hexc('#fff8e6'))
    top = 400 + 170 * p; hw = 140 * (635 - top) / 267 - 4
    d.polygon([(s(cx - hw), s(top)), (s(cx + hw), s(top)), (s(cx), s(632))], fill=hexc(RED))
    hb = 40 + 130 * p; w0 = 132; w1 = max(10, 132 - hb * .62)
    d.polygon([(s(cx - w0), s(900)), (s(cx - w1), s(900 - hb)), (s(cx + w1), s(900 - hb)), (s(cx + w0), s(900))], fill=hexc(RED))
    line(d, [(cx, 630), (cx, 900 - hb)], RED, 7)
    text_block(img, ["Et ces gouttes retombent en un an ou deux.", ("Il faut donc en remettre. Encore. Et encore. Pendant des décennies.", 1.3)], t, 1050, '#3a2600', size=70)

def sc_stop(img, d, t, D):
    bg(d, '#3c4657'); header(d, hexc('#cfd9ea'))
    rrect(d, 0, 820, 1080, 960, 0, '#252c38')
    for i in range(6): rrect(d, 40 + i * 180, 884, 140 + i * 180, 896, 4, '#e8ecf2')
    plane(d, 330, 760, 1.35, '#dfe5ee'); plane(d, 760, 760, 1.35, '#dfe5ee')
    for x in (290, 400, 720, 830): circle(d, x, 802, 20, fill=hexc('#11151c'))
    k = ease((t - .8) / .3)
    if k > 0:
        z = 1 + .6 * (1 - k)
        rrect(d, 540 - 240 * z, 400 - 65 * z, 540 + 240 * z, 400 + 65 * z, 18, '#e0342b')
        ctext_at(d, "ANNULÉ", 540, 400 - 54 * z, '#ffffff', 88 * z, FBK)
    text_block(img, ["Imaginez : une guerre, une crise géante…", ("et plus personne ne fait décoller les avions.", 1.4)], t, 1060, '#ffffff', size=74)

def sc_boom(img, d, t, D):
    bg(d, '#6e0d12'); header(d, hexc('#ffc0b8'))
    sh = 9 * math.sin(t * 45) * max(0, 1 - t)
    sun(d, 540, 375, 50 + 14 * ease(t / 1.5), t * 2, '#ffd23c')
    k = ease((t - .5) / 2)
    for i in range(7):
        x = 330 + i * 70; p = (t * 1.2 + i * .3) % 1
        line(d, [(540 + (x - 540) * .5, 510), (540 + (x - 540) * (.5 + .35 * p), 510 + 95 * p)], '#ffb03c', 12)
    earth(d, 540 + sh, 790, 160, k)
    # toile déchirée qui s'envole de chaque côté
    q = ease(t / 1.6)
    for sg in (-1, 1):
        cx, cy = 540 + sg * (150 + 240 * q), 560 - 40 * q + 12 * math.sin(t * 3 + sg)
        pts = [(-110, 60), (-70, -50), (20, -90), (110, -30), (60, 10), (80, 60), (10, 25), (-30, 70)]
        a = sg * (.3 + 1.1 * q)
        d.polygon([(s(cx + sg * (x * math.cos(a) - y * math.sin(a))), s(cy + x * math.sin(a) + y * math.cos(a))) for x, y in pts], fill=hexc(RED))
        line(d, [(cx - 40, cy - 30), (cx + 30, cy + 20)], CREAM, 16)
    text_block(img, ["Plus de parasol. Une grosse partie de la chaleur cachée revient en dix ans.", ("C'est le « choc de terminaison ».", 2.0)], t, 1050, '#ffffff', size=70)

def sc_move(img, d, t, D):
    bg(d, '#8fcf5a'); header(d, hexc('#1f4a10'))
    ctext(d, "10 km par an", 285, 104, '#1f4a10', FBK, ease((t - .1) / .4))
    rrect(d, 0, 900, 1080, 975, 0, '#4f8f2c')
    off = (t * 130) % 180
    for i in range(8): rrect(d, i * 180 - off, 930, i * 180 - off + 80, 940, 4, '#c5ec9c')
    # arbre à roulettes
    b = 8 * abs(math.sin(t * 7))
    rrect(d, 515, 660 - b, 565, 860 - b, 8, '#7a4a22')
    for x, y, r in ((470, 620, 80), (610, 620, 80), (540, 555, 95), (540, 660, 80)): circle(d, x, y - b, r, fill=hexc('#22763c'))
    rrect(d, 400, 845 - b, 680, 872 - b, 12, RED)
    for x in (450, 630):
        circle(d, x, 882, 24, fill=hexc('#26303a'))
        line(d, [(x - 16 * math.cos(t * 9), 882 - 16 * math.sin(t * 9)), (x + 16 * math.cos(t * 9), 882 + 16 * math.sin(t * 9))], '#ffffff', 5)
    for i in range(3): line(d, [(170 + i * 30, 590 + i * 80), (310 + i * 20 + 14 * math.sin(t * 8), 590 + i * 80)], '#ffffff', 9)
    text_block(img, ["Pour garder leur climat, plantes et animaux devraient déménager à cette vitesse.", ("Pas simple, quand on est un chêne.", 2.0)], t, 1040, '#17380b', size=68)

def sc_joke(img, d, t, D):
    bg(d, '#8fdcf2'); header(d, hexc('#0d4a60'))
    sun(d, 880, 390, 72, t)
    rrect(d, 0, 740, 1080, 850, 0, '#2a93c4')
    rrect(d, 0, 830, 1080, 985, 0, '#f4d898')
    palm(d, 160, 860, 330)
    u = ease((t - 1.1) / .35)
    w = 230 * (1 - u) + 34 * u
    rrect(d, 452, 520, 468, 900, 6, '#a88a5a')
    if u < .95: parasol(d, 460, 600, w, 150)
    else: d.polygon([(s(460), s(440)), (s(494), s(690)), (s(426), s(690))], fill=hexc(RED)); line(d, [(460, 470), (460, 688)], CREAM, 12)
    # serviette + glace qui fond
    d.polygon([(s(300), s(940)), (s(640), s(940)), (s(600), s(895)), (s(330), s(895))], fill=hexc('#e04f8a'))
    m = ease((t - 1.4) / 1.8)
    d.polygon([(s(760), s(790)), (s(850), s(790)), (s(805), s(920))], fill=hexc('#c98a45'))
    circle(d, 805, 765 + 20 * m, 52 - 12 * m, fill=hexc('#ff9ec4'))
    for i, x in enumerate((775, 805, 838)): rrect(d, x - 8, 775, x + 8, 790 + (40 + 45 * (i % 2)) * m, 8, '#ff9ec4')
    text_block(img, ["Comme à la plage :", ("c'est toujours quand le parasol s'envole qu'on découvre qu'on a oublié la crème.", .9)], t, 1050, '#08384a', size=70)

def sc_science(img, d, t, D):
    bg(d, '#000000'); header(d, hexc('#9a9aa8'))
    rows = [("le danger", "RÉEL", '#ffd84d'), ("l'arrêt brutal", "ÉVITABLE", '#5cdb8a'), ("pour relancer les avions", "QUELQUES MOIS", '#5cdb8a')]
    for i, (a, b, c) in enumerate(rows):
        k = ease((t - .2 - i * .6) / .35); y = 350 + i * 205
        ctext(d, a, y, 46, '#b0b0bc', FM, k); ctext(d, b, y + 55, 88, c, FBK, k)
    text_block(img, [("Une étude de 2018 juge ce choc bien moins probable qu'on le pensait. Mais pas impossible.", 1.7)], t, 1060, '#ffffff', size=68)

def sc_fix(img, d, t, D):
    bg(d, '#2a3f9e'); header(d, hexc('#cdd6ff'))
    earth(d, 540, 640, 215)
    k = ease((t - .5) / 2.2)
    for i in range(10):
        a = i * math.pi / 5 + t * .25; r = 46 * max(0, 1 - max(0, k * 1.5 - i * .05))
        if r > 3:
            circle(d, 540 + 310 * math.cos(a), 640 + 275 * math.sin(a), r, fill=hexc('#20242c'))
            if r > 30: ctext_at(d, "CO₂", 540 + 310 * math.cos(a), 640 + 275 * math.sin(a) - 20, '#ffffff', 32)
    text_block(img, ["Le plus sûr, disent ses auteurs ?", ("Émettre moins de CO₂. Et ne jamais avoir besoin du parasol.", 1.1)], t, 1050, '#ffffff', size=74)

sc_title = scene_title(["PARASOL", "CASSÉ"], "Scénario d'extinction n°91", color='#b3121b')
sc_end = scene_end("Bref : même à l'ombre, vous devrez quand même payer vos impôts.", color='#a81c3c')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_shade, 3.8), (sc_planes, 4.0), (sc_pinatubo, 4.0), (sc_hide, 4.0),
    (sc_refill, 4.0), (sc_stop, 3.6), (sc_boom, 4.6), (sc_move, 4.6), (sc_joke, 4.2),
    (sc_science, 4.6), (sc_fix, 4.0), (sc_end, 4.0),
]
