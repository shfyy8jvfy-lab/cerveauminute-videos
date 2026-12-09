"""Épisode 77 — L'éruption du Krakatoa (1883) et le bruit le plus fort de l'histoire
Sources :
- Nautilus, « The Sound So Loud That It Circled the Earth Four Times » : explosion le 27 août 1883 à 10 h 02 ;
  entendue à environ 3 000 milles (≈ 4 800 km), sur l'île Rodrigues ; ≈ 172 dB mesurés à 100 milles (≈ 160 km,
  usine à gaz de Batavia) ; tympans crevés chez plus de la moitié de l'équipage du Norham Castle à 40 milles
  (≈ 64 km) ; l'onde de pression a fait 3 à 4 fois le tour de la Terre, enregistrée par les baromètres du monde entier.
- History.com (« Krakatau explodes ») : entendue à 3 000 milles ; environ 36 000 morts, dont au moins 31 000 par
  les tsunamis ; couchers de soleil spectaculaires dans le monde.
- NOAA NCEI (« The day of the historic Krakatau eruption of 1883 ») : environ 36 000 morts, plus de 34 000 par les
  tsunamis ; vague jusqu'à 41 m ; les deux tiers nord de l'île s'effondrent dans la mer ; températures mondiales
  en baisse jusqu'à 0,5 °C l'année suivante, retour à la normale en 1888 ; Anak Krakatau (né dans les années
  1920) : tsunami du 22 déc. 2018, au moins 437 morts.
- Natural History Museum (Londres), « A year of blue moons » : Lune bleue, refroidissement ≈ 0,6 °C ;
  force comparée à une bombe de 200 mégatonnes.
- Live Science, « The 12 biggest volcanic eruptions » : Krakatoa 1883 et Pinatubo 1991 = indice VEI 6 ;
  autres VEI 6 : Santa María (1902), Novarupta (1912) ; Tambora 1815 = VEI 7.
Retiré faute de source sûre : les pompiers de New York appelés à cause du ciel rouge.
"""
from engine import *

EPISODE = 77
BOOM_SCENE = 4
LEGENDE = """Épisode 77 : Krakatoa, le bruit le plus fort de l'histoire 🌋🔊

Le 27 août 1883, le volcan Krakatoa (Indonésie) explose : on l'entend à 4 800 km, et l'onde de choc fait 3 à 4 fois le tour de la Terre (Nautilus, NOAA). Le vrai drame, ce sont les tsunamis : environ 36 000 morts. Terrible, mais ce genre d'éruption arrive plusieurs fois par siècle, et l'humanité est toujours là.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #krakatoa #volcan #histoire #science #vulgarisation #apocalypse #tsunami"""

LAVA = '#ff6a2a'
ROCK = '#5a4636'

# ---------- fil rouge : l'île-volcan ----------
def island(d, cx, cy, sc=1.0, collapse=0.0, smoke_t=None, sea='#2f7fb5'):
    """Petite île volcanique. collapse : 0 = entière, 1 = 2/3 effondrés."""
    w, h = 260 * sc, 230 * sc
    left = (cx - w, cy); right = (cx + w, cy); top_l = (cx - 40 * sc, cy - h); top_r = (cx + 40 * sc, cy - h)
    if collapse <= 0:
        pts = [left, top_l, top_r, right]
    else:
        # la partie droite (deux tiers) s'enfonce
        k = collapse
        cut = cx - w + 2 * w / 3
        pts = [left, top_l, (cut, cy - h * (1 - 0.85 * k)), (cut + 30 * sc, cy + 10 * sc * k)]
    d.polygon([(s(x), s(y)) for x, y in pts], fill=hexc(ROCK))
    if collapse <= 0:
        d.polygon([(s(cx - 40 * sc), s(cy - h)), (s(cx + 40 * sc), s(cy - h)), (s(cx + 25 * sc), s(cy - h + 25 * sc)), (s(cx - 25 * sc), s(cy - h + 25 * sc))], fill=hexc(LAVA))
    # mer
    d.rectangle([0, s(cy), W * S, s(cy + 30 * sc + 40)], fill=hexc(sea))
    for i in range(6):
        x0 = 60 + i * 180 + (0 if smoke_t is None else 20 * math.sin(smoke_t * 2 + i))
        line(d, [(x0, cy + 20 * sc + 10), (x0 + 60, cy + 20 * sc + 10)], '#ffffff', 5)
    if smoke_t is not None and collapse <= 0:
        for j in range(5):
            ph = (smoke_t * 0.5 + j / 5) % 1
            r = 25 * sc + 45 * sc * ph
            circle(d, cx + 30 * sc * math.sin(ph * 5 + j), cy - h - 30 * sc - 260 * sc * ph, r, fill=hexc('#9a9a9a', int(200 * (1 - ph))))

def rings(d, cx, cy, t, col, maxr=600, n=4, speed=0.45, width=8):
    for i in range(n):
        ph = (t * speed + i / n) % 1
        circle(d, cx, cy, 20 + maxr * ph, outline=hexc(col, int(255 * (1 - ph))), width=width)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#141a2e'); header(d, hexc('#ffc59a'))
    rings(d, 540, 640, t, '#ffc59a', maxr=330, n=5)
    circle(d, 540, 640, 28, fill=hexc(LAVA))
    text_block(img, ["Et si un seul « BOUM » s'entendait… à l'autre bout de la planète ?"], t, 1080, '#ffffff', size=76)

def sc_island(img, d, t, D):
    bg(d, '#8fd3e8'); header(d, hexc('#1d4b63'))
    circle(d, 860, 380, 60, fill=hexc('#fff1a8'))
    island(d, 540, 820, 1.0, smoke_t=t)
    text_block(img, ["27 août 1883, en Indonésie.", ("Une petite île volcanique entre Java et Sumatra : le Krakatoa.", 0.9)], t, 1040, '#0e2a38', size=66)

def sc_rumble(img, d, t, D):
    bg(d, '#3b2a4f'); header(d, hexc('#e2c8ff'))
    sh = 6 * math.sin(t * 35)
    island(d, 540 + sh, 820, 1.0, smoke_t=t * 2, sea='#28507a')
    for i in range(3):
        k = ease((t - 0.5 - i * 0.4) / 0.3)
        if k > 0:
            f = font(FBK, 50 + i * 12)
            d.text((s(700 + i * 20), s(380 + i * 90)), "GRRR", font=f, fill=hexc('#e2c8ff', int(255 * k)))
    text_block(img, ["Le volcan gronde et crache des cendres depuis des semaines.", ("Puis tout s'emballe.", 1.6)], t, 1040, '#ffffff', size=68)

def sc_boom(img, d, t, D):
    flash = max(0, 1 - t / 0.7)
    base = '#2a0d08'
    bg(d, base)
    if flash > 0:
        d.rectangle([0, 0, W * S, H * S], fill=hexc('#fff3c4', int(255 * flash)))
    header(d, hexc('#ffb38a'))
    k = ease((t - 0.3) / 1.4)
    island(d, 540, 820, 1.0, collapse=k, sea='#1f3d5a')
    rings(d, 540, 620, t, LAVA, maxr=300, n=4, speed=0.7, width=12)
    ctext(d, "BOUM", 290, 130, '#ffffff', FBK, ease((t - 0.1) / 0.3))
    text_block(img, [("Une explosion géante. Les deux tiers de l'île s'effondrent dans la mer.", 0.7)], t, 1060, '#ffffff', size=70)

def sc_distance(img, d, t, D):
    bg(d, '#123d3a'); header(d, hexc('#9fe8d8'))
    x0, x1, y = 860, 220, 680
    circle(d, x0, y, 34, fill=hexc(LAVA))
    circle(d, x1, y, 26, fill=hexc('#9fe8d8'))
    f = font(FB, 38)
    d.text((s(x0) - f.getlength("Krakatoa") / 2, s(y + 100)), "Krakatoa", font=f, fill=hexc('#ffc59a'))
    d.text((s(x1) - f.getlength("Rodrigues") / 2, s(y + 100)), "Rodrigues", font=f, fill=hexc('#9fe8d8'))
    k = ease((t - 0.3) / 2.0)
    for j in range(1, int(30 * k)):
        xx = x0 - 40 - (x0 - x1 - 80) * j / 30
        if j % 2 == 0:
            line(d, [(xx, y), (xx - 14, y)], '#ffffff', 6)
    if k > 0.98:
        rings(d, x1, y, t, "#ffffff", maxr=70, n=3, speed=1.2, width=5)
    ctext(d, "4 800 km", 430, 120, '#ffffff', FBK, ease((t - 0.2) / 0.4))
    text_block(img, [("Le bruit est entendu jusqu'à 4 800 km, sur l'île Rodrigues, dans l'océan Indien.", 1.0)], t, 1060, '#ffffff', size=66)

def sc_ears(img, d, t, D):
    bg(d, '#5b1630'); header(d, hexc('#ffc2d4'))
    # jauge de décibels
    k = ease((t - 0.2) / 1.4)
    d.rounded_rectangle([s(200), s(560), s(880), s(660)], radius=s(50), outline=hexc('#ffc2d4'), width=s(8))
    d.rounded_rectangle([s(212), s(572), s(212 + 656 * k), s(648)], radius=s(40), fill=hexc('#ff4d5a'))
    n = int(172 * k)
    ctext(d, f"{n} dB", 360, 120, '#ffffff', FBK, ease(t / 0.3))
    ctext(d, "mesurés à 160 km du volcan", 700, 40, '#ffc2d4', FM, ease((t - 0.4) / 0.3))
    text_block(img, [("À 64 km, des marins ont eu les tympans crevés.", 1.2)], t, 1060, '#ffffff', size=72)

def sc_globe(img, d, t, D):
    bg(d, '#0b0f24'); stars(d, t)
    header(d, hexc('#a8c4ff'))
    circle(d, 540, 630, 260, fill=hexc('#2f6fb5'))
    for (ex, ey, er) in [(450, 540, 70), (620, 700, 90), (560, 520, 40)]:
        circle(d, ex, ey, er, fill=hexc('#3fae6a'))
    ph = (t / 1.1) % 1
    rx = 260 * abs(math.cos(ph * math.pi))
    d.ellipse([s(540 - rx), s(370), s(540 + rx), s(890)], outline=hexc('#ffffff', 230), width=s(8))
    laps = min(4, int(t / 1.1) + 1)
    ctext(d, f"tour n°{laps}", 920, 44, '#a8c4ff', FB)
    text_block(img, [("L'onde de choc fait 3 à 4 fois le tour de la Terre. Les baromètres du monde entier l'enregistrent.", 0.4)], t, 1060, '#ffffff', size=64)

def sc_tsunami(img, d, t, D):
    bg(d, '#0f2f4a'); header(d, hexc('#9fd4ff'))
    k = ease((t - 0.2) / 1.6)
    pts = [(0, 900)]
    for i in range(0, 1081, 30):
        x = i
        crest = 900 - 380 * math.exp(-((x - (1180 - 900 * k)) / 160) ** 2)
        pts.append((x, crest + 10 * math.sin(i / 40 + t * 4)))
    pts.append((1080, 960)); pts.append((0, 960))
    d.polygon([(s(x), s(y)) for x, y in pts], fill=hexc('#2f8fd5'))
    d.rectangle([0, s(900), W * S, s(960)], fill=hexc('#2f8fd5'))
    ctext(d, "jusqu'à 40 m", 380, 70, '#ffffff', FBK, ease((t - 0.8) / 0.4))
    text_block(img, ["Le vrai drame, ce sont les vagues géantes (tsunamis) qui frappent les côtes.", ("Environ 36 000 morts.", 1.6)], t, 1060, '#ffffff', size=66)

def sc_sky(img, d, t, D):
    bg(d, '#e86a3a'); header(d, hexc('#4a1408'))
    for i in range(6):
        d.rectangle([0, s(300 + i * 110), W * S, s(410 + i * 110)], fill=hexc('#b3122b', 30 + i * 25))
    sun_y = 620 + 120 * ease(t / D)
    circle(d, 540, sun_y, 110, fill=hexc('#ffd07a'))
    d.rectangle([0, s(820), W * S, s(960)], fill=hexc('#4a1a2a'))
    circle(d, 860, 380, 50, fill=hexc('#8fc8ff', int(255 * ease((t - 1.2) / 0.5))))
    text_block(img, ["Les cendres voilent le ciel : couchers de soleil rouges, Lune bleue…", ("…et environ un demi-degré de moins sur la planète l'année suivante.", 1.5)], t, 1030, '#2a0a04', size=62)

def sc_joke(img, d, t, D):
    bg(d, '#f2ead8'); header(d, hexc('#6b4b2a'))
    # mur + perceuse stylisée
    d.rectangle([s(140), s(330), s(400), s(920)], fill=hexc('#d9c7a6'))
    for r in range(6):
        for c in range(2):
            d.rectangle([s(150 + c * 125 + (60 if r % 2 else 0)), s(345 + r * 95), s(250 + c * 125 + (60 if r % 2 else 0)), s(420 + r * 95)], outline=hexc('#b89e76'), width=s(4))
    sh = 5 * math.sin(t * 50)
    d.rounded_rectangle([s(520 + sh), s(560), s(820 + sh), s(660)], radius=s(25), fill=hexc('#e05a2a'))
    d.rounded_rectangle([s(680 + sh), s(640), s(760 + sh), s(820)], radius=s(20), fill=hexc('#3a3a3a'))
    line(d, [(520 + sh, 610), (410, 610)], '#8a8a8a', 16)
    for i in range(3):
        rings(d, 410, 610, t + i * 0.1, '#6b4b2a', maxr=120, n=2, speed=1.4, width=4)
    ctext(d, "DIMANCHE 8 H", 380, 48, '#6b4b2a', FBK)
    text_block(img, ["Le bruit le plus fort de l'histoire…", ("…votre voisin et sa perceuse du dimanche essaient encore de battre le record.", 1.5)], t, 1010, '#2b1a10', size=64)

def sc_century(img, d, t, D):
    bg(d, '#1d3b24'); header(d, hexc('#bdf0b0'))
    line(d, [(120, 640), (960, 640)], '#bdf0b0', 8)
    marks = [(1883, 'Krakatoa'), (1902, 'Santa María'), (1912, 'Novarupta'), (1991, 'Pinatubo')]
    for i, (yr, name) in enumerate(marks):
        x = 200 + i * 227
        k = ease((t - 0.3 - i * 0.35) / 0.3)
        if k <= 0: continue
        circle(d, x, 640, 26 * k, fill=hexc(LAVA))
        f = font(FB, 44); f2 = font(FM, 34)
        up = i % 2 == 0
        d.text((s(x) - f.getlength(str(yr)) / 2, s(530 if up else 690)), str(yr), font=f, fill=hexc('#ffffff', int(255 * k)))
        d.text((s(x) - f2.getlength(name) / 2, s(475 if up else 750)), name, font=f2, fill=hexc('#bdf0b0', int(255 * k)))
    text_block(img, [("Des éruptions de cette taille, il y en a plusieurs par siècle. L'humanité est toujours là.", 1.6)], t, 1060, '#ffffff', size=66)

def sc_verdict(img, d, t, D):
    bg(d, '#2b2140'); header(d, hexc('#d9c8ff'))
    rows = [("Fin de l'humanité", 0.04, '#2ecc71', "quasi nul"), ("Danger sur place", 0.8, '#ff4d5a', "bien réel")]
    for i, (lab, v, col, word) in enumerate(rows):
        y = 400 + i * 260
        k = ease((t - 0.3 - i * 0.6) / 0.8)
        ctext(d, lab, y, 48, '#ffffff', FB, ease((t - 0.2 - i * 0.6) / 0.3))
        d.rounded_rectangle([s(170), s(y + 80), s(910), s(y + 140)], radius=s(30), outline=hexc('#d9c8ff'), width=s(5))
        if k > 0:
            d.rounded_rectangle([s(178), s(y + 88), s(178 + max(44, 724 * v * k)), s(y + 132)], radius=s(22), fill=hexc(col))
        ctext(d, word, y + 160, 36, col, FB, k)
    text_block(img, [("Même Tambora (1815), bien plus puissant, ne nous a pas fait disparaître. Mais le « petit » Anak Krakatau a encore causé un tsunami en 2018.", 1.4)], t, 1030, '#ffffff', size=56)

sc_title = scene_title(["KRAKATOA", "1883"], "Scénario d'extinction n°77", color='#7a1f0e')
sc_end = scene_end("Bref : même le plus gros BOUM de l'histoire n'a pas suffi. Vos impôts, eux, vous entendent toujours.", color='#7a1f0e')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_island, 3.8), (sc_rumble, 3.4), (sc_boom, 4.0),
    (sc_distance, 4.2), (sc_ears, 3.6), (sc_globe, 4.2), (sc_tsunami, 4.4), (sc_sky, 4.4),
    (sc_joke, 4.2), (sc_century, 4.0), (sc_verdict, 5.0), (sc_end, 4.2),
]
