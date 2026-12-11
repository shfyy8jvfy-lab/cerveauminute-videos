"""Épisode 80 — Le champignon qui tue les amphibiens (chytride) : une extinction en direct
Sources :
- National Geographic (mars 2019), « Amphibian 'apocalypse' caused by most destructive pathogen ever », sur l'étude
  Scheele et al., Science, 29 mars 2019 : au moins 501 espèces de grenouilles et salamandres en déclin (≈ 1 sur 16),
  dont 90 éteintes ou présumées éteintes dans la nature ; le champignon dégrade la peau (respiration, eau),
  jusqu'à l'arrêt cardiaque ; se transmet par contact et par l'eau, survit des semaines à des mois hors d'un hôte ;
  « le pathogène le plus destructeur jamais décrit par la science » (Wendy Palen) ; 60 espèces montrent des signes
  de reprise.
- Imperial College London / UCL (mai 2018), sur O'Hanlon et al., Science 2018 : origine en Asie de l'Est, lignée
  ancestrale en Corée ; expansion mondiale il y a 50 à 120 ans, avec l'essor du commerce intercontinental
  (dont le commerce d'animaux de compagnie) ; maladie de peau qui dérègle l'eau et les sels → insuffisance cardiaque.
- Forrest & Schlaepfer, PLoS ONE 2011 (PMC3244395), citant les cultures de laboratoire : croissance entre 4 et 25 °C,
  arrêt au-dessus de 28 °C ; à 37 °C, toutes les cultures meurent en 4 heures.
"""
from engine import *

EPISODE = 80
BOOM_SCENE = 8
LEGENDE = """Épisode 80 : le champignon qui tue les grenouilles 🐸🍄

Une extinction se déroule en ce moment : un champignon microscopique, le chytride, a fait décliner au moins 501 espèces d'amphibiens, dont 90 ont disparu ou sont présumées éteintes (Science, 2019). Nous, on ne risque rien : il ne supporte pas la chaleur de notre corps.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #grenouille #amphibiens #biodiversite #champignon #extinction #science #vulgarisation"""

FROG = '#5ccf6a'

# ---------- petits dessins ----------
def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def frog(d, cx, cy, sc, t, col=FROG, a=255, spots=0.0):
    """La grenouille, fil rouge de l'épisode. spots = 0..1, taches du champignon."""
    c = hexc(col, a); bob = 6 * sc * math.sin(t * 3)
    cy = cy + bob
    # pattes arrière
    d.ellipse([s(cx - 150 * sc), s(cy + 10 * sc), s(cx - 40 * sc), s(cy + 90 * sc)], fill=c)
    d.ellipse([s(cx + 40 * sc), s(cy + 10 * sc), s(cx + 150 * sc), s(cy + 90 * sc)], fill=c)
    # corps
    d.ellipse([s(cx - 120 * sc), s(cy - 80 * sc), s(cx + 120 * sc), s(cy + 80 * sc)], fill=c)
    # yeux
    for ex in (-60, 60):
        circle(d, cx + ex * sc, cy - 80 * sc, 38 * sc, fill=c)
        circle(d, cx + ex * sc, cy - 82 * sc, 24 * sc, fill=hexc('#ffffff', a))
        circle(d, cx + ex * sc, cy - 80 * sc, 11 * sc, fill=hexc('#1a1a1a', a))
    # sourire
    d.arc([s(cx - 60 * sc), s(cy - 40 * sc), s(cx + 60 * sc), s(cy + 20 * sc)], 20, 160, fill=hexc('#1f5a28', a), width=s(6 * sc))
    if spots > 0:
        random.seed(80)
        for i in range(int(14 * spots)):
            x = cx + random.uniform(-100, 100) * sc; y = cy + random.uniform(-55, 60) * sc
            circle(d, x, y, random.uniform(8, 16) * sc, fill=hexc('#8a6a3a', int(a * 0.9)))

def spore(d, x, y, r, col='#ffcf5a', a=255, t=0):
    circle(d, x, y, r, fill=hexc(col, a))
    L = r * 2.2
    pts = [(x - r + -j * 6, y + 6 * math.sin(j * 0.9 + t * 8)) for j in range(int(L / 6))]
    if len(pts) > 1: line(d, pts, hexc(col, a), max(2, int(r / 4)))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#0f2a1c'); header(d, hexc('#a8f0b8'))
    # une mare
    d.ellipse([s(160), s(720), s(920), s(900)], fill=hexc('#2a6a8a'))
    k = 1 - ease((t - 1.6) / 1.2)
    frog(d, 540, 640, 1.0, t, a=int(255 * k))
    text_block(img, ["Une extinction a lieu en ce moment.", ("Et vous ne l'avez sans doute pas remarquée.", 1.2)], t, 1060, '#ffffff', size=70)

def sc_skin(img, d, t, D):
    bg(d, '#1d4a6a'); header(d, hexc('#c8e8ff'))
    frog(d, 540, 640, 1.3, t)
    # petites bulles d'air qui entrent dans la peau
    for i in range(8):
        ph = (t * 0.7 + i / 8) % 1
        a = 2 * math.pi * i / 8
        r = 300 - 130 * ph
        circle(d, 540 + r * math.cos(a), 640 + r * math.sin(a) * 0.8, 12, fill=hexc('#ffffff', int(200 * (1 - ph))))
    text_block(img, ["Les grenouilles ont un super-pouvoir : elles respirent et boivent en partie…", ("…par la peau.", 1.6)], t, 1040, '#ffffff', size=64)

def sc_fungus(img, d, t, D):
    bg(d, '#3a2a5a'); header(d, hexc('#e0d0ff'))
    # loupe
    d.ellipse([s(250), s(330), s(830), s(910)], outline=hexc('#e0d0ff'), width=s(18))
    line(d, [(780, 860), (900, 980)], '#e0d0ff', 30)
    random.seed(5)
    for i in range(12):
        k = ease((t - 0.2 - i * 0.12) / 0.4)
        x = random.uniform(360, 720); y = random.uniform(440, 800)
        spore(d, x + 10 * math.sin(t * 2 + i), y, 22 * k, a=int(255 * k), t=t + i)
    text_block(img, ["Problème : un champignon microscopique (le chytride) se nourrit justement de cette peau."], t, 1060, '#ffffff', size=64)

def sc_heart(img, d, t, D):
    bg(d, '#5a1a2a'); header(d, hexc('#ffc8d0'))
    k = ease((t - 0.2) / 1.4)
    frog(d, 330, 640, 1.0, t * (1 - 0.8 * k), spots=k)
    # cœur qui ralentit
    beat = 1 + 0.12 * max(0, math.sin(t * (9 - 7 * k)))
    hx, hy, r = 800, 600, 70 * beat
    circle(d, hx - r * 0.5, hy, r * 0.6, fill=hexc('#ff4d5a'))
    circle(d, hx + r * 0.5, hy, r * 0.6, fill=hexc('#ff4d5a'))
    d.polygon([(s(hx - r * 1.08), s(hy + r * 0.15)), (s(hx + r * 1.08), s(hy + r * 0.15)), (s(hx), s(hy + r * 1.3))], fill=hexc('#ff4d5a'))
    text_block(img, ["La peau n'arrive plus à gérer l'eau et les sels du corps.", ("Le cœur finit par s'arrêter.", 1.6)], t, 1040, '#ffffff', size=66)

def sc_origin(img, d, t, D):
    bg(d, '#2a4a3a'); header(d, hexc('#c8f0d8'))
    # bateau cargo qui avance
    p = ease(t / 3.8)
    bx = 220 + 600 * p
    for i in range(16):
        x = 100 + i * 60
        line(d, [(x, 820 + 10 * math.sin(t * 3 + i)), (x + 50, 820 + 10 * math.sin(t * 3 + i + 1))], '#7ab8d8', 8)
    d.polygon([(s(bx - 170), s(740)), (s(bx + 170), s(740)), (s(bx + 130), s(810)), (s(bx - 130), s(810))], fill=hexc('#d8603a'))
    for j, col in enumerate(('#f0c040', '#4a9ad8', '#e0e0e0')):
        d.rounded_rectangle([s(bx - 130 + j * 90), s(660), s(bx - 50 + j * 90), s(740)], radius=s(8), fill=hexc(col))
    frog(d, bx + 10, 590, 0.35, t)
    ctext_at(d, "il y a 50 à 120 ans", 540, 400, 54, '#ffe066', FBK, ease((t - 0.4) / 0.4))
    text_block(img, ["Il viendrait d'Asie de l'Est, sans doute de Corée.", ("Il a fait le tour du monde avec le commerce d'amphibiens.", 1.4)], t, 1030, '#ffffff', size=62)

random.seed(11)
DOTS = [(random.uniform(150, 930), random.uniform(380, 900), random.uniform(0, 3.0)) for _ in range(46)]
def sc_spread(img, d, t, D):
    bg(d, '#0e2a3a'); header(d, hexc('#b8e8ff'))
    # planète simplifiée
    circle(d, 540, 640, 290, fill=hexc('#2a6ad0'))
    for (dx, dy, rr) in ((-90, -120, 110), (110, 40, 120), (-60, 150, 80), (150, -150, 60)):
        circle(d, 540 + dx, 640 + dy, rr, fill=hexc('#4ab86a'))
    for (x, y, b) in DOTS:
        if (x - 540) ** 2 + (y - 640) ** 2 < 270 ** 2 and t > b:
            k = ease((t - b) / 0.3)
            circle(d, x, y, 12 * k, fill=hexc('#ffcf5a'))
    text_block(img, ["Aujourd'hui, il est sur presque tous les continents.", ("Il voyage par l'eau et par le contact, et survit des semaines hors d'une grenouille.", 1.4)], t, 1020, '#ffffff', size=60)

def sc_count(img, d, t, D):
    bg(d, '#4a3a10'); header(d, hexc('#ffe8a8'))
    n = int(min(501, 501 * ease((t - 0.2) / 1.4)))
    ctext(d, str(n), 430, 220, '#ffcf5a', FBK, 1)
    ctext(d, "espèces en déclin", 690, 50, '#ffe8a8', FB, ease((t - 0.4) / 0.4))
    text_block(img, ["Bilan publié en 2019 dans la revue Science : grenouilles, crapauds, salamandres…", ("Environ une espèce d'amphibien sur 16.", 1.6)], t, 1020, '#ffffff', size=60)

def sc_boom(img, d, t, D):
    bg(d, '#200a10'); header(d, hexc('#ffb0b8'))
    for row in range(3):
        for col in range(4):
            i = row * 4 + col
            x = 200 + col * 230; y = 420 + row * 190
            gone = i < 7 and t > 0.8 + i * 0.25
            k = 1 - ease((t - 0.8 - i * 0.25) / 0.4) if gone else 1
            if k > 0.02:
                frog(d, x, y, 0.42, t + i, col='#7fd88a', a=int(255 * k))
            if gone:
                circle(d, x, y - 10, 70, outline=hexc('#ff4d5a', int(200 * (1 - k))), width=s(5))
    text_block(img, ["Et 90 espèces ont disparu, ou sont présumées éteintes.", ("Pour toujours.", 1.8)], t, 1060, '#ffffff', size=68)

def sc_joke(img, d, t, D):
    bg(d, '#f6dff0'); header(d, hexc('#8a3a6a'))
    # couronne + grenouille
    frog(d, 540, 700, 1.0, t)
    cy = 540 + 8 * math.sin(t * 4)
    d.polygon([(s(460), s(cy)), (s(480), s(cy - 80)), (s(510), s(cy - 30)), (s(540), s(cy - 100)), (s(570), s(cy - 30)),
               (s(600), s(cy - 80)), (s(620), s(cy))], fill=hexc('#f0c030'))
    k = ease((t - 1.4) / 0.3)
    if k > 0:
        circle(d, 760, 420, 40 * k, fill=hexc('#ff6fa0'))
        circle(d, 820, 420, 40 * k, fill=hexc('#ff6fa0'))
        d.polygon([(s(720), s(430)), (s(860), s(430)), (s(790), s(430 + 80 * k))], fill=hexc('#ff6fa0'))
    text_block(img, ["Mauvaise nouvelle pour les contes de fées :", ("il y a de moins en moins de grenouilles à embrasser.", 1.4)], t, 1030, '#3a0a2a', size=66)

def sc_humans(img, d, t, D):
    bg(d, '#1a3a5a'); header(d, hexc('#c8e0ff'))
    # thermomètre
    d.rounded_rectangle([s(500), s(340), s(580), s(820)], radius=s(40), outline=hexc('#ffffff'), width=s(10))
    circle(d, 540, 860, 70, fill=hexc('#ff4d5a'))
    lvl = ease((t - 0.3) / 1.4)
    top = 800 - 400 * lvl
    d.rounded_rectangle([s(520), s(top), s(560), s(820)], radius=s(20), fill=hexc('#ff4d5a'))
    ctext_at(d, "28 °C", 760, 560, 50, '#ffe066', FBK, ease((t - 0.6) / 0.3))
    line(d, [(590, 590), (680, 590)], '#ffe066', 6)
    ctext_at(d, "37 °C", 300, 380, 60, '#ff8a8a', FBK, ease((t - 1.6) / 0.3))
    line(d, [(400, 410), (490, 410)], '#ff8a8a', 6)
    text_block(img, ["Et nous ? Au-dessus de 28 °C, ce champignon ne pousse plus.", ("Notre corps est à 37 °C. Trop chaud pour lui.", 1.6)], t, 1040, '#ffffff', size=62)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "0 RISQUE", 360, 130, '#7fffb0', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "pour l'humanité", 520, 48, '#9a9aa8', FM, ease((t - 0.4) / 0.4))
    frog(d, 540, 800, 0.6, t, col='#7fd88a')
    text_block(img, ["Mais pour la nature, c'est la maladie la plus destructrice jamais décrite.", ("Bonne nouvelle : 60 espèces touchées commencent à remonter.", 1.8)], t, 1010, '#ffffff', size=58)

sc_title = scene_title(["LE", "CHYTRIDE"], "Scénario d'extinction n°80", color='#1f5a28')
sc_end = scene_end("Bref : les grenouilles disparaissent, pas vous. Donc vos impôts non plus.", color='#1f5a28')

SCENES = [
    (sc_hook, 3.4), (sc_title, 2.4), (sc_skin, 4.2), (sc_fungus, 4.2), (sc_heart, 4.4),
    (sc_origin, 4.6), (sc_spread, 4.6), (sc_count, 4.6), (sc_boom, 4.4), (sc_joke, 4.2),
    (sc_humans, 4.6), (sc_verdict, 4.8), (sc_end, 4.6),
]
