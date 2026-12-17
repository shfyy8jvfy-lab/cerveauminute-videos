"""Épisode 92 — La peste noire (1347).
Sources :
- OMS, « Plague » (fiche) : bactérie transmise par piqûre de puces infectées, contact ou gouttelettes ; peste bubonique
  mortelle dans 30 à 60 % des cas ; antibiotiques efficaces si pris tôt ; cas récents surtout en RD Congo et à Madagascar.
- Institut Pasteur, « Plague » : bacille isolé par Alexandre Yersin en 1894 ; puces souvent portées par des rongeurs
  (rats) ; antibiotiques pleinement efficaces si donnés tôt ; aucun cas récent en Europe.
- History.com, « Black Death » : 12 navires à Messine en octobre 1347, la plupart des marins morts ou très malades ;
  Marseille, puis Paris et Londres au milieu de 1348 ; presque un tiers des Européens.
- Institut Max-Planck 2022 (Izdebski et al., Nature Ecology & Evolution) : 1347-1352, jusqu'à 50 % des Européens
  selon les historiens ; 1 634 échantillons de pollen, 261 sites, 19 pays ; impact très inégal selon les régions.
- Rapport de la faculté de médecine de Paris, octobre 1348 (trad. univ. du Wisconsin) : conjonction de trois planètes
  en mars 1345 + air corrompu.
- PMC3559069 (Emerging Infectious Diseases) et History.com : Raguse (Dubrovnik) 1377, isolement de 30 jours, étendu ensuite à 40 ;
  « quarantaine » vient de l'italien quaranta.
Choix prudents : fourchette « un tiers à la moitié » ; « surtout » les puces (le rôle exact des rats est discuté).
"""
from engine import *

EPISODE = 92
BOOM_SCENE = 7
LEGENDE = """Épisode 92 : la peste noire, la puce qui a vidé l'Europe 🐀🚢

Entre 1347 et 1352, la peste noire a tué entre un tiers et la moitié des Européens, selon les estimations. Mais pas partout pareil : une étude de 2022 sur des pollens anciens montre que certaines régions ont été presque épargnées (Nature Ecology & Evolution). La peste existe encore aujourd'hui, et prise tôt, elle se soigne avec des antibiotiques (OMS).

On va tous disparaître… mais pas aujourd'hui.

#findumonde #pestenoire #histoire #moyenage #science #vulgarisation #scienceenfrançais"""

FLEA = '#7a3b1e'

# ---------- petits dessins ----------
def rrect(d, x0, y0, x1, y1, r, col):
    d.rounded_rectangle([s(x0), s(y0), s(x1), s(y1)], radius=s(r), fill=hexc(col))

def ell(d, x0, y0, x1, y1, col):
    d.ellipse([s(x0), s(y0), s(x1), s(y1)], fill=hexc(col))

def at(d, txt, cx, y, col, size=46, fp=FB, a=1.0):
    f = font(fp, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(col, int(255 * max(0, min(1, a)))))

def flea(d, cx, cy, k=1.0, t=0.0, col=FLEA, dark='#4d2210', eye='#ffffff'):
    """Puce de profil, tête à gauche (largeur ~ 300 k)."""
    w = 5 * math.sin(t * 9) * k
    for x, l in ((-55, 70), (-20, 80)):
        line(d, [(cx + x * k, cy + 40 * k), (cx + (x - 28) * k, cy + 78 * k + w), (cx + (x - 12) * k, cy + (l + 52) * k)], dark, 13 * k)
    line(d, [(cx + 35 * k, cy + 40 * k), (cx + 120 * k, cy + 12 * k + w), (cx + 100 * k, cy + 92 * k), (cx + 150 * k, cy + 130 * k)], dark, 17 * k)
    line(d, [(cx - 118 * k, cy + 18 * k), (cx - 128 * k, cy + 62 * k)], dark, 9 * k)
    line(d, [(cx - 112 * k, cy - 34 * k), (cx - 142 * k, cy - 66 * k + w)], dark, 7 * k)
    ell(d, cx - 95 * k, cy - 78 * k, cx + 130 * k, cy + 74 * k, col)
    for i in range(3):
        x = cx + (-20 + i * 42) * k
        d.arc([s(x - 34 * k), s(cy - 66 * k), s(x + 34 * k), s(cy + 62 * k)], 285, 75, fill=hexc(dark), width=s(7 * k))
    ell(d, cx - 138 * k, cy - 48 * k, cx - 48 * k, cy + 42 * k, col)
    circle(d, cx - 104 * k, cy - 14 * k, 14 * k, fill=hexc(eye)); circle(d, cx - 108 * k, cy - 13 * k, 7 * k, fill=hexc('#1a0d06'))

def rat(d, cx, cy, k=1.0, t=0.0, col='#8b8f9c', dark='#666a78'):
    pts = [(cx + (190 + j * 14) * k, cy + 60 * k - 26 * k * math.sin(j * .35 + t * 3) - j * 3 * k) for j in range(14)]
    line(d, pts, '#e6a5a0', 13 * k)
    for x in (-110, 110): ell(d, cx + (x - 34) * k, cy + 72 * k, cx + (x + 34) * k, cy + 108 * k, '#e6a5a0')
    ell(d, cx - 190 * k, cy - 105 * k, cx + 210 * k, cy + 98 * k, col)
    d.polygon([(s(cx - 110 * k), s(cy - 62 * k)), (s(cx - 320 * k), s(cy + 44 * k)), (s(cx - 110 * k), s(cy + 82 * k))], fill=hexc(col))
    circle(d, cx - 135 * k, cy - 76 * k, 50 * k, fill=hexc(dark)); circle(d, cx - 135 * k, cy - 76 * k, 29 * k, fill=hexc('#e6a5a0'))
    circle(d, cx - 318 * k, cy + 42 * k, 17 * k, fill=hexc('#e6a5a0')); circle(d, cx - 215 * k, cy + 4 * k, 13 * k, fill=hexc('#16161c'))
    for a in (-18, 6, 30): line(d, [(cx - 290 * k, cy + 48 * k), (cx - 365 * k, cy + (52 + a) * k)], '#d8dae2', 4 * k)

def ship(d, cx, cy, k=1.0, sail='#f3e3c0', hull='#6b3f1f'):
    line(d, [(cx, cy), (cx, cy - 250 * k)], '#4a2a14', 13 * k)
    d.polygon([(s(cx - 105 * k), s(cy - 225 * k)), (s(cx + 105 * k), s(cy - 225 * k)), (s(cx + 125 * k), s(cy - 55 * k)), (s(cx - 125 * k), s(cy - 55 * k))], fill=hexc(sail))
    d.polygon([(s(cx - 190 * k), s(cy - 50 * k)), (s(cx - 150 * k), s(cy - 15 * k)), (s(cx + 150 * k), s(cy - 15 * k)), (s(cx + 190 * k), s(cy - 50 * k)), (s(cx + 130 * k), s(cy + 70 * k)), (s(cx - 130 * k), s(cy + 70 * k))], fill=hexc(hull))

def waves(d, y, t, col, h=12):
    pts = [(x, y + h * math.sin(x * .018 + t * 2.4)) for x in range(-20, 1121, 20)]
    d.polygon([(s(a), s(b)) for a, b in pts] + [(s(1100), s(980)), (s(-20), s(980))], fill=hexc(col))

def person(d, cx, cy, col, k=1.0, a=255):
    circle(d, cx, cy - 46 * k, 26 * k, fill=hexc(col, a))
    d.rounded_rectangle([s(cx - 34 * k), s(cy - 14 * k), s(cx + 34 * k), s(cy + 60 * k)], radius=s(26 * k), fill=hexc(col, a))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#f0b429'); header(d, hexc('#5a3a00'))
    z = ease((t - .5) / .9)
    line(d, [(700, 800), (850, 950)], '#5a3a00', 46)
    circle(d, 540, 620, 285, fill=hexc('#5a3a00')); circle(d, 540, 620, 250, fill=hexc('#fff6dc'))
    flea(d, 545, 600 - 12 * abs(math.sin(t * 4)), .12 + 1.2 * z, t)
    text_block(img, ["L'une des pires catastrophes d'Europe…", ("…a voyagé avec ça.", 1.4)], t, 1060, '#3a2500', size=80)

def sc_ships(img, d, t, D):
    bg(d, '#123a5e'); header(d, hexc('#a8d4ff'))
    circle(d, 850, 400, 60, fill=hexc('#f3e9c8'))
    x = 40 * ease(t / D)
    for i, (sx, sy, k) in enumerate(((220, 600, .5), (540, 575, .5), (850, 610, .5))): ship(d, sx + x, sy + 6 * math.sin(t * 2 + i), k, '#b8ab8a', '#4a2c18')
    waves(d, 630, t, '#1c5a8c')
    ship(d, 480 + x * 2, 800 + 9 * math.sin(t * 2), 1.1)
    waves(d, 850, t + 1, '#2a78b4')
    text_block(img, ["Octobre 1347 : douze navires arrivent en Sicile.", ("À bord, la plupart des marins sont morts. Les autres sont très malades.", 1.6)], t, 1040, '#ffffff', size=68)

def sc_rat(img, d, t, D):
    bg(d, '#2f6b4f'); header(d, hexc('#bff0d6'))
    rrect(d, 0, 880, 1080, 975, 0, '#1f4a36')
    rat(d, 520, 770, 1.0, t)
    j = (t * 1.1) % 1
    for i in range(3):
        p = (j + i / 3) % 1
        flea(d, 440 + i * 100, 620 - 130 * math.sin(p * math.pi), .28, t + i, '#f0b429', '#8a5a00')
    text_block(img, ["Le coupable : une bactérie.", ("Elle passe surtout par les puces, souvent portées par des rats.", 1.1)], t, 1060, '#ffffff', size=72)

def sc_bite(img, d, t, D):
    bg(d, '#e8794a'); header(d, hexc('#4a1a08'))
    for i in range(10):
        red = i in (1, 3, 5, 8) and t > 1.5 + .25 * (i % 4)
        person(d, 160 + (i % 5) * 190, 660 + (i // 5) * 195, '#5a1020' if red else '#fff0dc', 1.2)
    p = min(1, t / 1.3); flea(d, 1150 - 610 * p, 445 - 120 * abs(math.sin(p * math.pi * 2)), .75, t)
    text_block(img, ["Une puce infectée pique, et la maladie s'installe.", ("Sans traitement, elle tue 3 à 6 malades sur 10.", 1.5)], t, 1040, '#3a1204', size=72)

CITIES = [("Messine", 800, 880, 'L'), ("Marseille", 520, 690, 'R'), ("Paris", 420, 525, 'R'), ("Londres", 300, 375, 'R')]
def sc_spread(img, d, t, D):
    bg(d, '#4b2e83'); header(d, hexc('#dccbff'))
    for i, (n, x, y, side) in enumerate(CITIES):
        st = .2 + i * .6; k = ease((t - st) / .35)
        if i < 3:
            x2, y2 = CITIES[i + 1][1:3]; q = max(0, min(1, (t - st - .2) / .5))
            for j in range(int(14 * q)):
                u = j / 14; circle(d, x + (x2 - x) * u, y + (y2 - y) * u, 7, fill=hexc('#ff8a5c'))
        if k > 0:
            pr = 30 + 26 * ((t * .9 + i * .3) % 1)
            circle(d, x, y, pr * k, outline=hexc('#ff8a5c'), width=5)
            circle(d, x, y, 27 * k, fill=hexc('#ff5a3c'))
            f = font(FB, 56); w = f.getlength(n) / S
            at(d, n, x + (70 + w / 2 if side == 'R' else -70 - w / 2), y - 36, '#ffffff', 56, a=k)
    text_block(img, ["Elle suit les routes du commerce.", ("En un an environ, elle est à Paris et à Londres.", 1.6)], t, 1060, '#ffffff', size=74)

def sc_planets(img, d, t, D):
    bg(d, '#0b1030'); stars(d, t); header(d, hexc('#a8b4ff'))
    k = ease((t - .2) / 1.6)
    for i, (x, r, c) in enumerate(((540 - 330 + 120 * k, 78, '#e0583c'), (540, 105, '#e0b070'), (540 + 330 - 90 * k, 70, '#d8c890'))):
        y = 620 + 10 * math.sin(t * 1.6 + i)
        if i == 2: d.ellipse([s(x - 130), s(y - 26), s(x + 130), s(y + 26)], outline=hexc('#f0e4b8'), width=s(11))
        circle(d, x, y, r, fill=hexc(c))
        if i == 1:
            for q in (-35, 20): rrect(d, x - 92, y + q, x + 92, y + q + 18, 9, '#b98048')
        if i == 2:
            d.arc([s(x - 130), s(y - 26), s(x + 130), s(y + 26)], 0, 180, fill=hexc('#f0e4b8'), width=s(11))
    at(d, "« C'est elles ! »", 540, 390, '#ffd84d', 72, FB, ease((t - 1.5) / .3))
    text_block(img, ["Les grands médecins de Paris cherchent la cause.", ("Leur verdict : trois planètes trop proches, et de l'air pourri.", 1.5)], t, 1050, '#ffffff', size=70)

def sc_boom(img, d, t, D):
    bg(d, '#5c0a12'); header(d, hexc('#ffc0b8'))
    order = [7, 2, 16, 11, 20, 5, 13, 0, 22, 9, 18, 3]
    for i in range(24):
        x = 120 + (i % 8) * 120; y = 450 + (i // 8) * 185
        a = 1.0
        if i in order:
            n = order.index(i); lim = .35 + n * .17
            a = 1 - ease((t - lim) / .4)
            if n >= 8: a = max(a, .35)   # zone d'incertitude : entre 1/3 et 1/2
        if a > .02:
            b = tuple(int(p + (q - p) * a) for p, q in zip(hexc('#5c0a12'), hexc('#ffe9dc')))
            person(d, x, y, '#%02x%02x%02x' % b[:3], 1.15)
        if a < .6: person(d, x, y, '#7d1a22', 1.15)
    text_block(img, ["En cinq ans, la peste tue entre un tiers et la moitié des Européens.", ("Des dizaines de millions de morts.", 2.0)], t, 1050, '#ffffff', size=74)

def sc_quar(img, d, t, D):
    bg(d, '#1aa39a'); header(d, hexc('#003f3b'))
    rrect(d, 340, 330, 740, 600, 30, '#ffffff'); d.rounded_rectangle([s(340), s(330), s(740), s(400)], radius=s(30), fill=hexc('#e0483c')); rrect(d, 340, 370, 740, 400, 0, '#e0483c')
    at(d, "JOURS", 540, 340, '#ffffff', 44)
    n = int(30 * ease(t / 1.1)) if t < 2.1 else int(30 + 10 * ease((t - 2.1) / .6))
    at(d, str(n), 540, 400, '#003f3b', 160, FBK)
    waves(d, 830, t, '#0f7d90')
    ship(d, 330, 830 + 8 * math.sin(t * 2), .78)
    ell(d, 640, 790, 1060, 960, '#f0d28a'); rrect(d, 790, 720, 900, 830, 6, '#b5703a')
    d.polygon([(s(770), s(725)), (s(845), s(655)), (s(920), s(725))], fill=hexc('#7a3b1e'))
    waves(d, 905, t + 1, '#0c6676')
    text_block(img, ["Plus tard, des ports isolent les voyageurs. 30 jours…", ("puis 40. « Quaranta », en italien : la quarantaine est née.", 2.1)], t, 1040, '#002b28', size=70)

def sc_joke(img, d, t, D):
    bg(d, '#ffd3dc'); header(d, hexc('#8a2f48'))
    rrect(d, 0, 900, 1080, 975, 0, '#e89bb0')
    sh = 5 * math.sin(t * 28) if t > 1.2 else 0
    c, k2 = '#3a3a48', '#55556a'
    for j in range(60):
        u = j / 59; circle(d, 640 + 210 * math.sin(u * 2.2), 880 - 230 * u ** 1.6 + 14 * u * math.sin(t * 3), 21, fill=hexc(c))
    ell(d, 370, 590, 710, 915, c)
    d.polygon([(s(400 + sh), s(470)), (s(400 + sh), s(330)), (s(510 + sh), s(400))], fill=hexc(c))
    d.polygon([(s(680 + sh), s(470)), (s(680 + sh), s(330)), (s(570 + sh), s(400))], fill=hexc(c))
    ell(d, 385 + sh, 375, 695 + sh, 650, c)
    for ex in (475, 605):
        ell(d, ex - 34 + sh, 465, ex + 34 + sh, 533, '#ffe27a'); ell(d, ex - 10 + sh, 472, ex + 10 + sh, 526, '#16161c')
    d.polygon([(s(522 + sh), s(558)), (s(558 + sh), s(558)), (s(540 + sh), s(580))], fill=hexc('#ff8fa8'))
    for sg in (-1, 1):
        for a in (-14, 10): line(d, [(540 + sg * 60 + sh, 575), (540 + sg * 200 + sh, 575 + a)], '#ffffff', 5)
    if t > 1.2: # patte qui gratte
        q = 24 * math.sin(t * 28); line(d, [(650, 800), (755, 700 + q), (690 + q * .4, 600 + q * .5)], k2, 42)
    p = (t * .9) % 1; flea(d, 200 + 60 * p, 800 - 220 * math.sin(p * math.pi), .42, t)
    text_block(img, ["En 1348, la puce vidait des villes.", ("Aujourd'hui, elle vide surtout votre portefeuille chez le vétérinaire.", 1.2)], t, 1050, '#4a1022', size=70)

def sc_pollen(img, d, t, D):
    bg(d, '#8cc152'); header(d, hexc('#1f3d08'))
    for i, (x, h0, c) in enumerate(((230, 110, '#c0392b'), (437, 360, '#f7d13d'), (643, 150, '#c0392b'), (850, 400, '#f7d13d'))):
        h = h0 * ease((t - .2 - i * .2) / .7) + 20; y = 910 - h; sw = 8 * math.sin(t * 2 + i)
        line(d, [(x, 915), (x + sw, y)], '#2f6b1c', 18)
        for a in range(6): circle(d, x + sw + 44 * math.cos(a * math.pi / 3 + t * .3), y + 44 * math.sin(a * math.pi / 3 + t * .3), 29, fill=hexc(c))
        circle(d, x + sw, y, 29, fill=hexc('#6b3f1f'))
    for x, y, r, ph in STARS[:40]:
        yy = 340 + (y * .3 - t * 30) % 480; circle(d, x, yy, 5 + r, fill=hexc('#fff3a8'))
    rrect(d, 0, 910, 1080, 975, 0, '#5c3a1c')
    text_block(img, ["En 2022, des chercheurs ont étudié des pollens de l'époque.", ("Certaines régions se sont effondrées. D'autres ont été presque épargnées.", 1.7)], t, 1040, '#16300a', size=68)

def sc_cure(img, d, t, D):
    bg(d, '#2450c8'); header(d, hexc('#c8d6ff'))
    k = ease((t - .5) / .5)
    flea(d, 540, 660, 1.35, t * (1 - k), '#8fa4d8', '#5c74b8')
    x = 540; y = 250 + 190 * k
    if k > 0: # gélule
        rrect(d, x - 190, y - 50 + 10, x + 190, y + 60, 55, '#ffffff')
        d.rounded_rectangle([s(x - 190), s(y - 40), s(x + 20), s(y + 60)], radius=s(50), fill=hexc('#ff5a5a')); rrect(d, x - 40, y - 40, x + 20, y + 60, 0, '#ff5a5a')
    text_block(img, ["La peste existe encore, mais elle est rare.", ("Et prise tôt, elle se soigne avec des antibiotiques.", 1.4)], t, 1050, '#ffffff', size=76)

sc_title = scene_title(["LA PESTE", "NOIRE"], "Scénario d'extinction n°92", color='#1c1c24')
sc_end = scene_end("Bref : l'humanité a survécu à la peste. Vos impôts aussi.", color='#a3162a')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_ships, 4.6), (sc_rat, 4.0), (sc_bite, 4.2), (sc_spread, 4.2),
    (sc_planets, 4.6), (sc_boom, 4.6), (sc_quar, 4.8), (sc_joke, 4.4), (sc_pollen, 4.8), (sc_cure, 4.2), (sc_end, 4.2),
]
