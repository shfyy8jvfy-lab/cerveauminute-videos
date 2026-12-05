"""Épisode 68 — Mythe : le nouveau « petit âge glaciaire » causé par un minimum solaire.
Sources :
- NASA Science, « There Is No Impending 'Mini Ice Age' » et « What Is the Sun's Role in Climate Change? » :
  minimum de Maunder 1645-1715 ; il chevauche le petit âge glaciaire mais n'en est pas la seule cause,
  les aérosols volcaniques ont probablement joué le premier rôle (avec océans et usage des terres) ;
  un nouveau grand minimum refroidirait au plus d'environ 0,3 °C ; l'effet serait compensé par environ
  3 ans de hausse actuelle du CO2 ; l'énergie du Soleil a varié de moins de 0,1 % en plus de 40 ans de
  mesures par satellite ; cycle d'environ 11 ans.
- Feulner & Rahmstorf, Geophys. Res. Lett. 37, L05707 (2010) : un nouveau grand minimum ne
  ralentirait le réchauffement que de quelques dixièmes de degré.
- Washington Times (12/07/2015), Snopes, The Conversation (« The mini ice age hoopla is a giant failure
  of science communication », 2015) : en 2015, des médias annoncent un « mini âge glaciaire » vers 2030-2040
  après une présentation de V. Zharkova (Northumbria) ; critiqué par les climatologues.
- ScienceAlert (05/03/2020) / RealClimate : un article de Zharkova (Scientific Reports, 2019) liant le Soleil
  au climat a été rétracté pour erreur (distance Terre-Soleil mal calculée).
- NASA / NOAA (15/10/2024) : le Soleil a atteint le maximum de son cycle n°25.
- Petit âge glaciaire : Tamise gelée à Londres, foires sur la glace (« frost fairs ») aux XVIIe-XVIIIe s.
"""
from engine import *

EPISODE = 68
BOOM_SCENE = 7
LEGENDE = """Épisode 68 : le mini âge glaciaire du Soleil 🌞🥶

Depuis 2015, des articles annoncent qu'un Soleil « en veille » va nous congeler dans les années 2030. Selon la NASA, un nouveau minimum solaire refroidirait la Terre de 0,3 °C au maximum, et environ 3 ans de CO₂ humain suffiraient à l'effacer. Le petit âge glaciaire, lui, était surtout dû aux volcans. Verdict : mythe.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #soleil #climat #âgeglaciaire #mythe #science #vulgarisation #astronomie"""

SUN = '#ffcf3a'; SUN2 = '#ff9a1f'; SPOT = '#6a3a10'

# ---------- fil rouge : le Soleil et ses taches ----------
random.seed(21)
SPOTS = [(random.uniform(-0.55, 0.55), random.uniform(-0.5, 0.5), random.uniform(0.06, 0.12)) for _ in range(12)]

def sun(d, cx, cy, r, t, nspots=0, dim=0.0, rays=True, face=None):
    """Soleil dessiné ; dim = 0 (normal) à 1 (pâle). nspots = nombre de taches visibles."""
    def mix(a, b, k):
        A, B = hexc(a), hexc(b)
        return tuple(int(A[i] + (B[i] - A[i]) * k) for i in range(3)) + (255,)
    c1 = mix(SUN2, '#c9d6e0', dim); c2 = mix(SUN, '#eef4f8', dim)
    if rays:
        for i in range(12):
            a = i * math.pi / 6 + t * 0.4
            r1, r2 = r * 1.15, r * (1.38 + 0.05 * math.sin(t * 4 + i))
            d.line([(s(cx + r1 * math.cos(a)), s(cy + r1 * math.sin(a))), (s(cx + r2 * math.cos(a)), s(cy + r2 * math.sin(a)))],
                   fill=c1, width=s(16))
    circle(d, cx, cy, r, fill=c1)
    circle(d, cx, cy, r * 0.88, fill=c2)
    for i in range(min(nspots, len(SPOTS))):
        x, y, rr = SPOTS[i]
        circle(d, cx + x * r, cy + y * r, rr * r, fill=hexc(SPOT, 220))
    if face == 'sleep':
        for ex in (-0.3, 0.3):
            d.arc([s(cx + ex * r - 0.14 * r), s(cy - 0.12 * r), s(cx + ex * r + 0.14 * r), s(cy + 0.12 * r)], 20, 160,
                  fill=hexc('#5a4a40'), width=s(7))
        z = (t * 0.8) % 1
        ctext_at(d, "z", cx + r * 0.8 + 40 * z, cy - r * 0.9 - 80 * z, 60, '#ffffff', 1 - z)

def ctext_at(d, txt, x, y, size, color, alpha=1.0):
    f = font(FBK, size)
    d.text((s(x) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def flake(d, cx, cy, r, col, a=255):
    for i in range(3):
        ang = i * math.pi / 3
        d.line([(s(cx - r * math.cos(ang)), s(cy - r * math.sin(ang))), (s(cx + r * math.cos(ang)), s(cy + r * math.sin(ang)))],
               fill=hexc(col, a), width=s(max(2, r / 5)))

random.seed(5)
FLAKES = [(random.uniform(60, 1020), random.uniform(0, 1), random.uniform(10, 26), random.uniform(60, 140)) for _ in range(40)]
def snow(d, t, col='#ffffff', top=280, bottom=980, a=230):
    for x, ph, r, v in FLAKES:
        y = top + ((ph * (bottom - top) + v * t) % (bottom - top))
        flake(d, x + 15 * math.sin(t * 2 + ph * 9), y, r, col, a)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#14233a'); header(d, hexc('#a8d0ff'))
    dim = ease((t - 0.6) / 1.6)
    sun(d, 540, 620, 200, t, nspots=0, dim=dim)
    if t > 1.2:
        snow(d, t - 1.2, a=int(220 * ease((t - 1.2) / 0.6)))
    text_block(img, ["Et si le Soleil se mettait en veille… et nous transformait tous en glaçons ?"], t, 1070, '#ffffff', size=74)

def sc_spots(img, d, t, D):
    bg(d, '#3a1f08'); header(d, hexc('#ffd8a0'))
    n = int(12 * ease((t - 0.4) / 1.6))
    sun(d, 540, 630, 230, t, nspots=n)
    text_block(img, ["Le Soleil a des taches sombres.",
                     ("Plus il y en a, plus il est actif.", 1.4)], t, 1060, '#ffffff', size=72)

def sc_cycle(img, d, t, D):
    bg(d, '#123a3a'); header(d, hexc('#a8f0e8'))
    k = ease((t - 0.2) / 2.0)
    pts = []
    for i in range(int(200 * k) + 1):
        x = 130 + i * 4.1
        y = 760 - 230 * (0.5 - 0.5 * math.cos(i / 200 * 2 * math.pi * 3))
        pts.append((x, y))
    line(d, [(120, 790), (960, 790)], '#a8f0e8', 6)
    if len(pts) > 1:
        line(d, pts, SUN, 12)
        x, y = pts[-1]
        sun(d, x, y, 34, t, nspots=int(6 * (760 - y) / 230), rays=False)
    for j in range(3):
        xa, xb = 130 + j * 273, 130 + (j + 1) * 273
        kk = ease((t - 0.6 - j * 0.6) / 0.3)
        if kk > 0:
            ctext_at(d, "11 ans", (xa + xb) / 2, 820, 40, '#a8f0e8', kk)
    text_block(img, ["Leur nombre monte et redescend, en gros tous les 11 ans."], t, 1060, '#ffffff', size=70)

def sc_maunder(img, d, t, D):
    bg(d, '#2a1a3a'); header(d, hexc('#e0c8ff'))
    n = int(12 * (1 - ease((t - 0.3) / 1.2)))
    sun(d, 540, 660, 190, t, nspots=n, face='sleep' if t > 1.6 else None)
    ctext(d, "1645 → 1715", 290, 64, '#e0c8ff', FBK, ease((t - 0.2) / 0.4))
    text_block(img, ["Pendant 70 ans, les taches ont presque disparu.",
                     ("(on appelle ça le « minimum de Maunder »)", 1.4)], t, 1060, '#ffffff', size=66)

def sc_thames(img, d, t, D):
    bg(d, '#6a8aa8'); header(d, hexc('#eaf4ff'))
    d.rounded_rectangle([s(80), s(640), s(1000), s(900)], radius=s(30), fill=hexc('#dfeef8'))
    for i in range(6):
        x = 150 + i * 150
        line(d, [(x, 700 + (i % 2) * 60), (x + 70, 740 + (i % 2) * 60)], '#b8d0e0', 6)
    for i in range(3):
        x = 260 + i * 280
        d.polygon([(s(x - 80), s(640)), (s(x), s(520)), (s(x + 80), s(640))], fill=hexc(['#ff6f6f', '#ffd84a', '#7fd0ff'][i]))
    for i in range(4):
        x = 180 + ((i * 230 + t * 90) % 760)
        circle(d, x, 760 + 20 * (i % 2), 26, fill=hexc('#28405a'))
        d.rounded_rectangle([s(x - 22), s(780 + 20 * (i % 2)), s(x + 22), s(860 + 20 * (i % 2))], radius=s(14), fill=hexc('#28405a'))
    snow(d, t, a=200, top=280, bottom=640)
    text_block(img, ["Au même moment, l'Europe grelotte.",
                     ("À Londres, on organise des fêtes foraines… sur la Tamise gelée.", 1.3)], t, 1040, '#ffffff', size=64)

def sc_headline(img, d, t, D):
    bg(d, '#e8e2d4'); header(d, hexc('#5a4a30'))
    k = ease((t - 0.1) / 0.5)
    rot = (1 - k) * 0.5
    y0 = 360 + 200 * (1 - k)
    d.rounded_rectangle([s(140), s(y0), s(940), s(y0 + 520)], radius=s(12), fill=hexc('#ffffff'), outline=hexc('#3a3020'), width=s(5))
    ctext(d, "LE JOURNAL", y0 + 30, 44, '#3a3020', FBK)
    line(d, [(180, y0 + 100), (900, y0 + 100)], '#3a3020', 4)
    ctext(d, "MINI ÂGE", y0 + 140, 96, '#c0201a', FBK)
    ctext(d, "GLACIAIRE", y0 + 245, 96, '#c0201a', FBK)
    ctext(d, "DÈS 2030 !", y0 + 350, 72, '#3a3020', FBK)
    for j in range(2):
        line(d, [(200, y0 + 460 + j * 26), (880, y0 + 460 + j * 26)], '#c8c0b0', 8)
    text_block(img, ["2015 : des journaux annoncent un Soleil en panne… et un grand froid dans les années 2030."],
               t, 1060, '#2a2010', size=64)

def sc_boom(img, d, t, D):
    k = ease((t - 0.3) / 1.6)
    A, B = hexc('#2a5a8a'), hexc('#dff2ff')
    bgc = '#%02x%02x%02x' % tuple(int(A[i] + (B[i] - A[i]) * k) for i in range(3))
    bg(d, bgc); header(d, hexc('#0a2a4a'))
    sun(d, 870, 380, 90, t, nspots=0, dim=k)
    circle(d, 480, 680, 230, fill=hexc('#2f7fd0'))
    for (x, y, r) in [(-90, -60, 80), (60, 40, 95), (-20, 140, 60)]:
        circle(d, 480 + x, 680 + y, r, fill=hexc('#3fae5a'))
    ice = int(255 * k)
    circle(d, 480, 680, 230 * (0.25 + 0.75 * k), fill=hexc('#f4fbff', ice))
    if k > 0.6:
        circle(d, 480, 680, 236, outline=hexc('#9fd4ff'), width=10)
    snow(d, t, col='#7fb0d8', a=200)
    text_block(img, ["Le Soleil baisse d'un cran…", ("…et la Terre entière devient un glaçon ?", 1.2)], t, 1080, '#0a2030', size=72)

def sc_joke(img, d, t, D):
    bg(d, '#2a6a3a'); header(d, hexc('#d8ffd8'))
    sw = 5 * math.sin(t * 3)
    cx, cy = 540, 640
    col = '#c0201a'
    d.rounded_rectangle([s(cx - 200), s(cy - 220 + sw), s(cx + 200), s(cy + 230 + sw)], radius=s(50), fill=hexc(col))
    for side in (-1, 1):
        d.polygon([(s(cx + side * 180), s(cy - 200 + sw)), (s(cx + side * 340), s(cy + 80 + sw)),
                   (s(cx + side * 270), s(cy + 130 + sw)), (s(cx + side * 180), s(cy - 20 + sw))], fill=hexc(col))
    d.rounded_rectangle([s(cx - 70), s(cy - 240 + sw), s(cx + 70), s(cy - 190 + sw)], radius=s(20), fill=hexc('#ffffff'))
    for i in range(6):
        x = cx - 150 + i * 60
        flake(d, x, cy - 60 + sw, 22, '#ffffff')
        d.polygon([(s(x - 22), s(cy + 90 + sw)), (s(x), s(cy + 60 + sw)), (s(x + 22), s(cy + 90 + sw)), (s(x), s(cy + 120 + sw))], fill=hexc('#2a8a3a'))
    for i in range(3):
        circle(d, cx - 60 + i * 60, cy + 180 + sw, 12, fill=hexc('#ffd84a'))
    text_block(img, ["Le vrai danger du grand froid\u00a0?",
                     ("Devoir enfin porter le pull moche offert à Noël.", 1.2)], t, 1060, '#ffffff', size=64)

def sc_volcano(img, d, t, D):
    bg(d, '#4a2a1a'); header(d, hexc('#ffd0b0'))
    d.polygon([(s(220), s(920)), (s(470), s(560)), (s(610), s(560)), (s(860), s(920))], fill=hexc('#6a4a3a'))
    for i in range(7):
        ph = (t * 0.5 + i / 7) % 1
        circle(d, 540 + 60 * math.sin(i * 2.1) * ph * 3, 540 - 200 * ph, 35 + 50 * ph, fill=hexc('#8a8a90', int(220 * (1 - ph))))
    d.polygon([(s(480), s(565)), (s(540), s(600)), (s(600), s(565))], fill=hexc('#ff6a2a'))
    text_block(img, ["En fait, ce grand froid venait surtout… des volcans.",
                     ("Leurs poussières faisaient de l'ombre à la Terre.", 1.4)], t, 1050, '#ffffff', size=64)

def sc_numbers(img, d, t, D):
    bg(d, '#102040'); header(d, hexc('#a8c4ff'))
    sun(d, 300, 560, 140, t, nspots=0, dim=0.3, face='sleep')
    k = ease((t - 0.3) / 0.5)
    tx, ty = 760, 360
    d.rounded_rectangle([s(tx - 40), s(ty), s(tx + 40), s(ty + 440)], radius=s(40), fill=hexc('#ffffff'))
    circle(d, tx, ty + 480, 75, fill=hexc('#ffffff'))
    lvl = 300 - 40 * k
    d.rounded_rectangle([s(tx - 20), s(ty + 440 - lvl), s(tx + 20), s(ty + 460)], radius=s(20), fill=hexc('#ff5a4f'))
    circle(d, tx, ty + 480, 55, fill=hexc('#ff5a4f'))
    ctext_at(d, "-0,3 °C", tx, 250, 72, '#7fd0ff', k)
    text_block(img, ["Un Soleil « en veille » refroidirait la Terre de 0,3 °C au maximum (NASA)."],
               t, 1080, '#ffffff', size=66)

def sc_balance(img, d, t, D):
    bg(d, '#3a1030'); header(d, hexc('#ffc0e0'))
    k = ease((t - 0.6) / 1.2)
    ang = -0.28 * k
    cx, cy = 540, 520
    line(d, [(cx, cy), (cx, 900)], '#ffc0e0', 14)
    d.rounded_rectangle([s(cx - 120), s(890), s(cx + 120), s(920)], radius=s(10), fill=hexc('#ffc0e0'))
    L = 330
    lx, ly = cx - L * math.cos(ang), cy - L * math.sin(ang)
    rx, ry = cx + L * math.cos(ang), cy + L * math.sin(ang)
    line(d, [(lx, ly), (rx, ry)], '#ffc0e0', 14)
    for (x, y) in ((lx, ly), (rx, ry)):
        line(d, [(x, y), (x, y + 110)], '#ffc0e0', 5)
        d.rounded_rectangle([s(x - 110), s(y + 110), s(x + 110), s(y + 130)], radius=s(8), fill=hexc('#ffc0e0'))
    flake(d, lx, ly + 70, 40, '#7fd0ff')
    for j in range(3):
        circle(d, rx - 60 + j * 60, ry + 80 - (j % 2) * 30, 34, fill=hexc('#9a9aa8'))
    ctext_at(d, "froid du Soleil", lx, ly - 70, 36, '#7fd0ff')
    ctext_at(d, "3 ans de CO₂", rx, ry - 70, 36, '#ffb0b0')
    text_block(img, ["Et à peine 3 ans de CO₂ humain suffiraient à effacer ce petit rafraîchissement."],
               t, 1060, '#ffffff', size=64)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    sun(d, 540, 640, 120, t, nspots=10)
    k = ease((t - 0.3) / 0.3)
    if k > 0:
        f = font(FBK, int(150 + 60 * (1 - k)))
        lab = "MYTHE"
        d.text(((W * S - f.getlength(lab)) / 2, s(290)), lab, font=f, fill=hexc('#ff4d5a', int(255 * k)))
    text_block(img, ["D'ailleurs, en 2024, le Soleil était au sommet de son cycle. Pas vraiment en veille.",
                     ("Un minimum solaire, un jour, c'est possible. Un âge glaciaire, non.", 1.8)], t, 960, '#ffffff', size=58)

sc_title = scene_title(["MINI ÂGE", "GLACIAIRE"], "Scénario d'extinction n°68", color='#1f4a8a')
sc_end = scene_end("Bref : le Soleil ne nous congèlera pas. Vos impôts, eux, ne gèlent jamais.", color='#1f4a8a')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_spots, 3.6), (sc_cycle, 3.4), (sc_maunder, 4.0),
    (sc_thames, 4.2), (sc_headline, 4.2), (sc_boom, 3.6), (sc_joke, 4.0),
    (sc_volcano, 4.2), (sc_numbers, 4.0), (sc_balance, 4.4), (sc_verdict, 5.4), (sc_end, 4.4),
]
