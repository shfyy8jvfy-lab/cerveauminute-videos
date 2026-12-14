"""Épisode 87 — Le champignon Candida auris (et les champignons qui s'habituent à la chaleur).
Sources :
- CDC, Clinical Alert (juin 2016) : décrit pour la première fois en 2009, dans l'oreille (écoulement) d'un
  patient au Japon ; souvent multirésistant ; certaines souches résistent aux trois grandes familles
  d'antifongiques.
- CDC, « About C. auris » : touche surtout des patients très malades, à l'hôpital, avec des dispositifs
  invasifs ; les personnes en bonne santé ne le portent généralement pas et ne tombent pas malades ; survit
  longtemps sur les surfaces (barrières de lit, poignées de porte).
- Casadevall, Kontoyiannis & Robert, mBio 2019 (« On the Emergence of Candida auris : Climate Change, Azoles,
  Swamps, and Birds », article OPINION/HYPOTHÈSE) + communiqué Johns Hopkins (2019) : apparu presque en même
  temps sur trois continents, en groupes génétiquement différents ; seule une petite part des espèces de
  champignons pousse à 37 °C (« barrière thermique ») ; plus d'un million d'espèces de champignons, quelques
  centaines pathogènes pour l'humain ; HYPOTHÈSE que le réchauffement l'ait aidé à s'adapter à la chaleur,
  difficile à prouver et sans doute pas la seule explication.
- OMS, 25/10/2022 : première liste des champignons dangereux ; C. auris dans le groupe « critique » (4 espèces,
  NPR 26/10/2022) ; seulement quatre familles de médicaments antifongiques disponibles.
"""
from engine import *

EPISODE = 87
BOOM_SCENE = 9
LEGENDE = """Épisode 87 : le champignon qui aime la chaleur 🍄🌡️

Nos 37 °C nous protègent : la plupart des champignons ne supportent pas une telle chaleur. Mais Candida auris, découvert en 2009 au Japon, y arrive très bien, et résiste souvent aux médicaments. Des chercheurs se demandent si le réchauffement l'a aidé à s'habituer à la chaleur (une hypothèse, pas une certitude). Rassurez-vous : il menace surtout des patients déjà très malades, à l'hôpital (CDC, OMS).

On va tous disparaître… mais pas aujourd'hui.

#findumonde #champignon #candidaauris #sante #science #vulgarisation #rechauffementclimatique #scienceenfrançais"""

YEAST = '#f2c94c'   # la levure, fil rouge

# ---------- petits dessins ----------
def yeast(d, cx, cy, r, t, col=YEAST, a=255, bud=True):
    c = hexc(col, a)
    wob = 1 + 0.04 * math.sin(t * 5 + cx * 0.01)
    circle(d, cx, cy, r * wob, fill=c)
    if bud:
        circle(d, cx + r * 0.85, cy - r * 0.7, r * 0.45 * wob, fill=c)
    circle(d, cx - r * 0.3, cy - r * 0.25, r * 0.22, fill=hexc('#ffffff', int(a * 0.45)))

def thermo(d, cx, top, h, level, col='#ff4d5a', glass='#ffffff'):
    """Thermomètre : tube de hauteur h, level de 0 à 1."""
    w = 44
    d.rounded_rectangle([s(cx - w / 2), s(top), s(cx + w / 2), s(top + h)], radius=s(w / 2), outline=hexc(glass), width=s(8))
    circle(d, cx, top + h + 30, 52, fill=hexc(col), outline=hexc(glass), width=8)
    fill_top = top + h - (h - 20) * level
    d.rounded_rectangle([s(cx - 11), s(fill_top), s(cx + 11), s(top + h + 10)], radius=s(11), fill=hexc(col))
    for i in range(5):
        y = top + 30 + i * (h - 60) / 4
        line(d, [(cx + w / 2 + 6, y), (cx + w / 2 + 30, y)], glass, 5)

def mushroom(d, cx, cy, sc, col, a=255):
    c = hexc(col, a)
    d.rounded_rectangle([s(cx - 14 * sc), s(cy - 5 * sc), s(cx + 14 * sc), s(cy + 40 * sc)], radius=s(10 * sc), fill=hexc('#f4ead8', a))
    d.pieslice([s(cx - 42 * sc), s(cy - 38 * sc), s(cx + 42 * sc), s(cy + 30 * sc)], 180, 360, fill=c)

def pill(d, cx, cy, col, ang=0.0):
    dx, dy = 70 * math.cos(ang), 70 * math.sin(ang)
    line(d, [(cx - dx, cy - dy), (cx, cy)], col, 60)
    line(d, [(cx, cy), (cx + dx, cy + dy)], '#ffffff', 60)
    circle(d, cx - dx, cy - dy, 30, fill=hexc(col)); circle(d, cx + dx, cy + dy, 30, fill=hexc('#ffffff'))

def cross(d, cx, cy, k):
    if k <= 0: return
    r = 90 * k
    line(d, [(cx - r, cy - r), (cx + r, cy + r)], '#ff4d5a', 16)
    line(d, [(cx + r, cy - r), (cx - r, cy + r)], '#ff4d5a', 16)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#1a1230'); header(d, hexc('#d9c8ff'))
    thermo(d, 540, 340, 470, 0.75 + 0.03 * math.sin(t * 4))
    for i, ang in enumerate((0.4, 2.2, 3.9, 5.3)):
        k = ease((t - 0.3 - i * 0.25) / 0.4)
        r = 300 - 40 * math.sin(t * 2 + i)
        yeast(d, 540 + r * math.cos(ang), 640 + 0.8 * r * math.sin(ang), 36, t, a=int(255 * k), bud=False)
    text_block(img, ["Et si votre meilleure armure… c'était simplement d'avoir chaud ?"], t, 1090, '#ffffff', size=78)

def sc_million(img, d, t, D):
    bg(d, '#183a2a'); header(d, hexc('#b8f0c8'))
    random.seed(3)
    for i in range(36):
        x = 150 + (i % 6) * 156; y = 370 + (i // 6) * 100
        k = ease((t - 0.1 - i * 0.03) / 0.3)
        bad = i in (8, 27)
        mushroom(d, x, y + 4 * math.sin(t * 3 + i), 0.9 * k + 0.001, '#ff4d5a' if bad and t > 1.8 else '#c9a27a', int(255 * k))
    text_block(img, ["Il existe plus d'un million d'espèces de champignons.",
                     ("Seules quelques centaines peuvent nous rendre malades.", 1.6)], t, 1040, '#ffffff', size=64)

def sc_barrier(img, d, t, D):
    bg(d, '#3a1414'); header(d, hexc('#ffc2b0'))
    thermo(d, 760, 340, 470, 0.75)
    f37 = font(FBK, 60); d.text((s(820), s(860)), "37 °C", font=f37, fill=hexc('#ffc2b0'))
    # levures qui rebondissent contre le mur de chaleur
    for i in range(3):
        ph = (t * 0.9 + i * 0.33) % 1
        x = 150 + 380 * math.sin(ph * math.pi)
        yeast(d, x, 450 + i * 160, 42, t, bud=False)
    line(d, [(600, 360), (600, 900)], '#ff8a5c', 10)
    text_block(img, ["Notre secret : nos 37 °C. La plupart des champignons ne supportent pas une telle chaleur."], t, 1060, '#ffffff', size=64)

def sc_2009(img, d, t, D):
    bg(d, '#14304a'); header(d, hexc('#a8d4ff'))
    # oreille stylisée
    d.arc([s(330), s(420), s(730), s(950)], 270, 110, fill=hexc('#ffd6a8'), width=s(50))
    d.arc([s(440), s(560), s(650), s(820)], 270, 100, fill=hexc('#e8a878'), width=s(26))
    k = ease((t - 0.8) / 0.5)
    yeast(d, 470, 690, 55 * k + 1, t, a=int(255 * k))
    ctext(d, "2009", 270, 80, '#a8d4ff', FBK, ease(t / 0.4))
    text_block(img, ["En 2009, au Japon, on découvre un nouveau champignon dans l'oreille d'un patient : Candida auris."], t, 1060, '#ffffff', size=64)

def sc_continents(img, d, t, D):
    bg(d, '#2b1d0e'); header(d, hexc('#ffd9a0'))
    spots = [(250, 520, '#7ec8e3'), (560, 760, '#9be37e'), (840, 500, '#e37ec8')]
    for i, (x, y, c) in enumerate(spots):
        d.rounded_rectangle([s(x - 120), s(y - 85), s(x + 120), s(y + 85)], radius=s(70), fill=hexc('#4a3520'), outline=hexc(c), width=s(6))
        k = ease((t - 0.5 - i * 0.45) / 0.35)
        if k > 0:
            yeast(d, x, y, 60 * k, t, col=c)
    text_block(img, ["Puis il surgit presque en même temps sur trois continents.",
                     ("Trois familles différentes, nées chacune de leur côté.", 1.8)], t, 1060, '#ffffff', size=64)

def sc_hypo(img, d, t, D):
    bg(d, '#4a2a0a'); header(d, hexc('#ffe0a0'))
    lvl = 0.45 + 0.35 * ease((t - 0.3) / 2.0)
    thermo(d, 300, 340, 470, lvl, col='#ff8a2a')
    # la levure s'habitue : elle grossit tranquillement au chaud
    k = ease((t - 1.0) / 1.2)
    yeast(d, 700, 620, 70 + 40 * k, t)
    circle(d, 700, 620, 150 + 30 * k, outline=hexc('#ff8a2a', 120), width=6)
    text_block(img, ["Une hypothèse : dans un monde qui se réchauffe, il se serait habitué à la chaleur… jusqu'à supporter nos 37 °C."], t, 1060, '#ffffff', size=62)

def sc_drugs(img, d, t, D):
    bg(d, '#0f2c2c'); header(d, hexc('#a8f0e8'))
    for i, (x, c) in enumerate(((240, '#5aa9ff'), (540, '#ff9f43'), (840, '#a66bff'))):
        pill(d, x, 560, c, -0.6)
        cross(d, x, 560, ease((t - 1.0 - i * 0.4) / 0.3))
    yeast(d, 540, 830, 50, t)
    text_block(img, ["Il résiste souvent aux médicaments. Certaines souches résistent aux trois grandes familles de traitements."], t, 1060, '#ffffff', size=62)

def sc_surfaces(img, d, t, D):
    bg(d, '#22283a'); header(d, hexc('#c8d2ff'))
    # barrière de lit + poignée de porte
    for x in range(160, 560, 80):
        line(d, [(x, 560), (x, 760)], '#c8d2ff', 12)
    line(d, [(140, 560), (580, 560)], '#c8d2ff', 18); line(d, [(140, 760), (580, 760)], '#c8d2ff', 18)
    d.rounded_rectangle([s(700), s(380), s(940), s(900)], radius=s(16), outline=hexc('#c8d2ff'), width=s(10))
    line(d, [(750, 650), (850, 650)], '#c8d2ff', 22); circle(d, 750, 650, 22, fill=hexc('#c8d2ff'))
    for i, (x, y) in enumerate(((220, 548), (420, 548), (330, 748), (800, 630), (500, 748))):
        k = ease((t - 0.5 - i * 0.3) / 0.3)
        yeast(d, x, y, 24 * k + 0.5, t, a=int(255 * k), bud=False)
    text_block(img, ["Il s'accroche aux barrières de lit et aux poignées de porte… et y survit longtemps."], t, 1060, '#ffffff', size=64)

random.seed(11)
FLOOD = [(random.uniform(80, 1000), random.uniform(330, 950), random.uniform(0, 3.0), random.uniform(16, 40)) for _ in range(70)]
def sc_boom(img, d, t, D):
    bg(d, '#2a0b12'); header(d, hexc('#ffb3bd'))
    for (x, y, birth, r) in FLOOD:
        if t > birth:
            k = ease((t - birth) / 0.35)
            yeast(d, x, y, r * k, t + birth, col='#f2c94c' if r > 28 else '#e98a5a', a=int(235 * k))
    thermo(d, 540, 380, 420, 0.8, glass='#ffffff')
    text_block(img, ["Le cauchemar : que des dizaines d'autres champignons franchissent à leur tour la barrière des 37 °C."], t, 1060, '#ffffff', size=62)

def sc_joke(img, d, t, D):
    bg(d, '#e8f1f5'); header(d, hexc('#3b5a6a'))
    d.rounded_rectangle([s(330), s(320), s(750), s(950)], radius=s(30), outline=hexc('#3b5a6a'), width=s(14))
    line(d, [(330, 520), (750, 520)], '#3b5a6a', 10)
    line(d, [(700, 560), (700, 660)], '#3b5a6a', 14)
    # pot de yaourt oublié
    d.rounded_rectangle([s(430), s(760), s(580), s(900)], radius=s(14), fill=hexc('#ffffff'), outline=hexc('#3b5a6a'), width=s(6))
    for i in range(6):
        circle(d, 445 + i * 26, 755 - 8 * math.sin(t * 3 + i), 22, fill=hexc('#7fae5a'))
    text_block(img, ["Pour l'instant, le champignon le plus menaçant de votre vie…",
                     ("…c'est le yaourt oublié au fond du frigo.", 1.7)], t, 1040, '#1a2a33', size=64)

def sc_good(img, d, t, D):
    bg(d, '#12301f'); header(d, hexc('#a8f0c0'))
    k = ease((t - 0.2) / 0.5)
    circle(d, 540, 620, 200 * k + 1, fill=hexc('#2ecc71', 60))
    if k > 0.6:
        line(d, [(460, 625), (520, 690), (630, 560)], '#a8f0c0', 26)
    text_block(img, ["Rassurez-vous : il menace surtout des patients déjà très malades, à l'hôpital.",
                     ("Les gens en bonne santé ne tombent en général pas malades.", 2.0)], t, 1000, '#ffffff', size=60)

def sc_science(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    k = ease((t - 0.2) / 0.4)
    ctext(d, "OMS 2022", 400, 110, YEAST, FBK, k)
    ctext(d, "l'un des 4 champignons les plus inquiétants", 560, 40, '#9a9aa8', FM, k)
    ctext(d, "Extinction : non.", 700, 70, '#ffffff', FB, ease((t - 1.6) / 0.4))
    text_block(img, [("Le lien avec le réchauffement reste une hypothèse. Mais les chercheurs surveillent de près.", 2.2)], t, 1060, '#ffffff', size=62)

sc_title = scene_title(["CANDIDA", "AURIS"], "Scénario d'extinction n°87", color='#5a2a7a')
sc_end = scene_end("Bref : ce champignon ne vous aura pas. Vos impôts, eux, vous trouvent même à 37 °C.", color='#5a2a7a')

SCENES = [
    (sc_hook, 3.0), (sc_title, 2.4), (sc_million, 3.8), (sc_barrier, 3.8), (sc_2009, 4.0),
    (sc_continents, 4.0), (sc_hypo, 4.4), (sc_drugs, 3.8), (sc_surfaces, 3.4), (sc_boom, 3.8),
    (sc_joke, 4.2), (sc_good, 4.4), (sc_science, 4.4), (sc_end, 4.4),
]
