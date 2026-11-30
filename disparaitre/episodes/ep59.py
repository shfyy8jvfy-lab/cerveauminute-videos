"""Épisode 59 — Le système solaire qui traverse un nuage interstellaire dense.
Sources :
- Boston University (The Brink, 10/06/2024), « The Solar System May Have Passed through Dense Interstellar
  Cloud 2 Million Years Ago, Altering Earth's Climate » : étude de Merav Opher (BU) et Avi Loeb (Harvard),
  Nature Astronomy ; il y a environ 2 millions d'années, traversée d'un nuage froid et dense ;
  l'héliosphère « protects us from radiation and galactic rays that could alter DNA » ; exposition
  possible de « a couple of hundred years to a million years » ; coïncide avec une période de
  refroidissement, effet exact impossible à connaître ; prochaine rencontre probable « in another
  million years or so ».
- Harvard Gazette (10/06/2024), « Earth exposed to interstellar medium millions of years ago, says study » :
  nuage « Local Lynx of Cold Clouds » ; héliosphère réduite à environ 0,2 unité astronomique (un
  cinquième de la distance Terre-Soleil) ; indices : fer 60 et plutonium 244 dans les fonds océaniques,
  sur la Lune et dans la glace de l'Antarctique ; bord de l'héliosphère à environ 11 milliards de
  miles (≈ 18 milliards de km) ; effet sur la vie à explorer, « there could be risks along the way ».
- ScienceDaily (10/06/2024) reprend le même communiqué.
Choix prudents : présenté comme une hypothèse ; aucun lien avec une extinction affirmé.
"""
from engine import *

EPISODE = 59
BOOM_SCENE = 7
LEGENDE = """Épisode 59 : et si le Système solaire fonçait dans un nuage glacé ? ☁️🌍

Notre Soleil souffle une immense bulle protectrice (l'héliosphère). Selon une étude parue dans Nature Astronomy en 2024, il y a environ 2 millions d'années, un nuage froid et dense l'aurait écrasée jusqu'à l'intérieur de l'orbite terrestre : la Terre se serait retrouvée sans bouclier. Les indices ? Du fer 60 et du plutonium 244 retrouvés au fond des océans et dans la glace.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #espace #astronomie #soleil #heliosphere #science #vulgarisation #hypothese"""

# ---------- fil rouge : Soleil, bulle, Terre ----------
CX, CY = 540, 630

def system(d, t, bubble=250, earth_r=150, a=255, glow='#ffd84d', bub='#6fb6ff', hit=0.0):
    """Soleil au centre, bulle (héliosphère) de rayon `bubble`, Terre en orbite de rayon `earth_r`."""
    # bulle
    if bubble > 0:
        for i in range(3):
            circle(d, CX, CY, bubble - i * 6, outline=hexc(bub, int(a * (0.9 - i * 0.25))), width=6)
    # orbite + Terre
    circle(d, CX, CY, earth_r, outline=hexc('#ffffff', int(a * 0.25)), width=3)
    ang = t * 0.9
    ex, ey = CX + earth_r * math.cos(ang), CY + earth_r * math.sin(ang)
    if hit > 0:
        circle(d, ex, ey, 34 + 8 * math.sin(t * 20), fill=hexc('#ff4d5a', int(120 * hit)))
    circle(d, ex, ey, 20, fill=hexc('#3a8ee8', a))
    circle(d, ex - 5, ey - 4, 8, fill=hexc('#4fc27a', a))
    # Soleil
    circle(d, CX, CY, 46 + 3 * math.sin(t * 4), fill=hexc(glow, int(a * 0.35)))
    circle(d, CX, CY, 36, fill=hexc(glow, a))

def particles(d, t, n=40, col='#ffffff', speed=120, xmin=120, xmax=960, ymin=320, ymax=940, a=200, r=5):
    for i in range(n):
        x = xmin + ((i * 97 + t * speed) % (xmax - xmin))
        y = ymin + (i * 53) % (ymax - ymin)
        circle(d, x, y, r, fill=hexc(col, a))

def cloud(d, x, y, k, col='#9aa7c7', a=230):
    for dx, dy, r in ((0, 0, 140), (-130, 30, 100), (130, 30, 110), (-60, -70, 95), (70, -60, 100)):
        circle(d, x + dx * k, y + dy * k, r * k, fill=hexc(col, a))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#0b1230'); stars(d, t); header(d, hexc('#9fb8ff'))
    k = ease(t / 2.4)
    system(d, t, bubble=250 - 90 * k)
    cloud(d, 960 - 300 * k, 560, 0.8, a=200)
    text_block(img, ["Et si le Système solaire fonçait dans un nuage glacé… qui écrase notre bouclier ?"], t, 1060, '#ffffff', size=70)

def sc_gas(img, d, t, D):
    bg(d, '#1a1440'); stars(d, t); header(d, hexc('#c8b8ff'))
    cloud(d, 360, 500, 0.7 + 0.03 * math.sin(t * 2), col='#7d6fc9', a=170)
    cloud(d, 760, 760, 0.6 + 0.03 * math.cos(t * 2), col='#5f8fc9', a=170)
    particles(d, t, n=30, col='#e0d8ff', speed=40, a=150, r=4)
    text_block(img, ["L'espace entre les étoiles n'est pas vide.",
                     ("Il y a du gaz et de la poussière, rassemblés en nuages.", 1.2)], t, 1060, '#ffffff', size=68)

def sc_bubble(img, d, t, D):
    bg(d, '#0d2a3a'); stars(d, t); header(d, hexc('#9fe0ff'))
    k = ease(t / 1.4)
    for i in range(16):
        ang = i * math.pi / 8
        r0 = 50 + ((t * 120 + i * 13) % 200) * k
        x, y = CX + r0 * math.cos(ang), CY + r0 * math.sin(ang)
        circle(d, x, y, 6, fill=hexc('#ffe58a', 200))
    system(d, t, bubble=280 * k, a=255)
    text_block(img, ["Le Soleil souffle un vent de particules.",
                     ("Ce vent gonfle une immense bulle autour de nous (l'héliosphère).", 1.3)], t, 1040, '#ffffff', size=64)

def sc_shield(img, d, t, D):
    bg(d, '#123a2e'); stars(d, t); header(d, hexc('#a8f0c0'))
    system(d, t, bubble=280, bub='#7cf0b0')
    # rayons cosmiques qui rebondissent sur la bulle
    for i in range(7):
        ang = i * 2 * math.pi / 7 + 0.3
        p = (t * 0.8 + i * 0.37) % 1.0
        dist = 470 - 190 * min(1, p * 2) if p < 0.5 else 280 + 190 * (p - 0.5) * 2
        x, y = CX + dist * math.cos(ang), CY + dist * math.sin(ang)
        circle(d, x, y, 9, fill=hexc('#ff6b6b'))
    text_block(img, ["Cette bulle est un bouclier.",
                     ("Elle arrête une bonne partie des rayons cosmiques, qui peuvent abîmer l'ADN.", 1.2)], t, 1040, '#ffffff', size=64)

def sc_size(img, d, t, D):
    bg(d, '#2b1d10'); header(d, hexc('#ffd9a0'))
    # règle : Soleil -> Terre -> Pluton -> bord de la bulle
    line(d, [(140, 640), (940, 640)], '#ffd9a0', 6)
    k = ease(t / 1.6)
    pts = [(160, 30, '#ffd84d', "SOLEIL"), (190, 12, '#3a8ee8', "TERRE"), (560, 10, '#c9b8a0', "PLUTON"), (920, 0, '#6fb6ff', "BORD")]
    f = font(FB, 30)
    for i, (x, r, col, lab) in enumerate(pts):
        kk = ease((t - i * 0.35) / 0.4)
        if kk <= 0: continue
        if r: circle(d, x, 640, r * kk, fill=hexc(col))
        else: line(d, [(x, 560), (x, 720)], col, 10)
        yy = 560 if i % 2 else 700
        d.text((s(x) - f.getlength(lab) / 2, s(yy) - (s(40) if i % 2 else 0)), lab, font=f, fill=hexc('#ffffff', int(255 * kk)))
    ctext(d, "≈ 18 milliards de km", 400, 62, '#ffd9a0', FBK, ease((t - 1.6) / 0.4))
    text_block(img, ["Aujourd'hui, elle s'étend bien au-delà de Pluton.",
                     ("Son bord est à environ 18 milliards de kilomètres.", 1.3)], t, 1060, '#ffffff', size=66)

def sc_cloud(img, d, t, D):
    bg(d, '#1c2a4a'); stars(d, t); header(d, hexc('#b8c8ff'))
    k = ease((t - 0.3) / 2.6)
    system(d, t, bubble=280)
    cloud(d, 1150 - 420 * k, 520, 1.1, col='#c8d4f0', a=210)
    for i in range(6):
        circle(d, 1150 - 420 * k - 150 + i * 50, 700 + 15 * math.sin(t * 3 + i), 6, fill=hexc('#ffffff', 180))
    text_block(img, ["Il y a environ 2 millions d'années, le Système solaire aurait traversé un nuage froid et très dense."],
               t, 1060, '#ffffff', size=62)

def sc_boom(img, d, t, D):
    bg(d, '#4a1018'); header(d, hexc('#ffb3bd'))
    k = ease((t - 0.6) / 0.6)
    b = 280 - 225 * k
    hit = 1.0 if t > 1.3 else 0.0
    # le nuage envahit tout
    particles(d, t, n=60, col='#c8d4f0', speed=-260, a=int(60 + 120 * k), r=7)
    system(d, t, bubble=b, earth_r=150, hit=hit, bub='#ffd0d6')
    if hit:
        for i in range(8):
            ang = i * math.pi / 4 + t
            dist = 420 - ((t * 300 + i * 50) % 260)
            circle(d, CX + dist * math.cos(ang), CY + dist * math.sin(ang), 8, fill=hexc('#ff6b6b'))
    text_block(img, ["Le nuage aurait écrasé la bulle jusqu'à 1/5 de la distance Terre-Soleil.",
                     ("BOUM : la Terre se retrouve dehors. Sans bouclier.", 1.8)], t, 1030, '#ffffff', size=62)

def sc_proof(img, d, t, D):
    bg(d, '#0f3a4a'); header(d, hexc('#9ff0ff'))
    # coupe d'océan avec couches de sédiments et atomes brillants
    d.rectangle([s(140), s(360), s(940), s(560)], fill=hexc('#2a6fb0'))
    for i, col in enumerate(['#8a6a4a', '#7a5c40', '#6b4f36', '#5c432d']):
        d.rectangle([s(140), s(560 + i * 90), s(940), s(650 + i * 90)], fill=hexc(col))
    for i in range(7):
        k = ease((t - 0.4 - i * 0.15) / 0.3)
        x = 200 + i * 110; y = 700 + (i % 2) * 40
        circle(d, x, y, 18 * k + 4 * math.sin(t * 6 + i) * k, fill=hexc('#ffe14d' if i % 2 else '#ff8a3d'))
    ctext(d, "fer 60 · plutonium 244", 300, 52, '#9ff0ff', FBK, ease((t - 0.2) / 0.4))
    text_block(img, ["Les indices : des atomes rares venus de l'espace (fer 60, plutonium 244).",
                     ("On les retrouve au fond des océans, sur la Lune et dans la glace de l'Antarctique.", 1.8)],
               t, 1020, '#ffffff', size=58)

def sc_effects(img, d, t, D):
    bg(d, '#26264f'); header(d, hexc('#c8c8ff'))
    # thermomètre qui descend
    k = ease((t - 0.8) / 1.6)
    d.rounded_rectangle([s(500), s(340), s(580), s(820)], radius=s(40), fill=hexc('#ffffff'))
    circle(d, 540, 850, 70, fill=hexc('#6fb6ff'))
    lvl = 420 + 300 * k
    d.rounded_rectangle([s(520), s(lvl), s(560), s(840)], radius=s(20), fill=hexc('#6fb6ff'))
    for i in range(5):
        line(d, [(600, 380 + i * 90), (640, 380 + i * 90)], '#c8c8ff', 6)
    text_block(img, ["Ça aurait pu durer de quelques siècles à un million d'années.",
                     ("Effet possible : un climat plus froid. Mais rien n'est sûr.", 1.8)], t, 1040, '#ffffff', size=62)

def sc_joke(img, d, t, D):
    bg(d, '#f4e8c8'); header(d, hexc('#8a6a2a'))
    # fenêtre ouverte avec flocons
    d.rounded_rectangle([s(300), s(360), s(780), s(900)], radius=s(20), fill=hexc('#bfe3ff'), outline=hexc('#8a6a2a'), width=s(14))
    sw = 0.5 + 0.5 * math.sin(t * 2)
    d.polygon([(s(300), s(360)), (s(300 - 140 * sw), s(400)), (s(300 - 140 * sw), s(860)), (s(300), s(900))], fill=hexc('#e8d6a8'))
    for i in range(14):
        x = 330 + (i * 37) % 420
        y = 380 + ((t * 90 + i * 61) % 500)
        circle(d, x, y, 8, fill=hexc('#ffffff'))
    text_block(img, ["C'est comme ouvrir la fenêtre en hiver pour « aérer cinq minutes »…",
                     ("…et la laisser ouverte un million d'années.", 1.6)], t, 1040, '#2b2010', size=64)

def sc_science(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    k = ease((t - 0.2) / 0.4)
    ctext(d, "HYPOTHÈSE", 420, 110, '#ffb347', FBK, k)
    ctext(d, "Nature Astronomy, 2024", 560, 46, '#9a9aa8', FM, k)
    ctext(d, "prochaine traversée : dans ~1 million d'années", 760, 40, '#9a9aa8', FM, ease((t - 1.6) / 0.4))
    text_block(img, [("Pour les scientifiques, c'est une hypothèse sérieuse, mais ses effets sur la vie restent inconnus.", 0.6)],
               t, 1040, '#ffffff', size=60)

sc_title = scene_title(["LE NUAGE", "GLACÉ"], "Hypothèse discutée · n°59", color='#23407a')
sc_end = scene_end("Bref : la bulle a tenu bon. Et votre avis d'imposition aussi est bien arrivé.", color='#23407a')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_gas, 3.6), (sc_bubble, 4.4), (sc_shield, 4.2),
    (sc_size, 4.0), (sc_cloud, 4.2), (sc_boom, 4.6), (sc_proof, 5.0), (sc_effects, 4.6),
    (sc_joke, 4.0), (sc_science, 4.6), (sc_end, 4.6),
]
