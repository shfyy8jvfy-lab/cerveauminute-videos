"""Épisode 55 — L'hypothèse Médée (et si la vie s'autodétruisait ?).
Sources :
- Peter Ward, « The Medea Hypothesis: Is Life on Earth Ultimately Self-Destructive? », Princeton University
  Press, 2009 ; communiqué de l'Université de Washington (20/05/2009) : « c'est l'opposé de Gaïa » ; la vie
  aurait plusieurs fois rendu la Terre moins habitable ; dans le futur, les plantes feraient baisser le CO2
  jusqu'à ~10 ppm, seuil sous lequel elles ne survivent plus.
- Wikipedia (« Medea hypothesis ») : conteste l'hypothèse Gaïa (Lovelock) ; exemples : Grande Oxydation
  (~2,4 milliards d'années, empoisonnement de microbes anaérobies, glaciation huronienne liée à la baisse du
  méthane), Terres boules de neige, euxinie du Permien ; changement climatique humain cité comme épisode récent ;
  fin de la vie complexe dans ~500 à 900 millions d'années.
- The Conversation / PNAS (2020) : la hausse de l'oxygène a probablement fait baisser le méthane et déclenché
  une glaciation majeure il y a environ 2,4 milliards d'années.
- Scientific American (blog Observations, 2009) : présentation de l'idée de Ward, provocante et discutée.
Choix prudents : « environ 2,4 milliards d'années » ; « beaucoup de microbes » (pas tous) ; « presque
entièrement gelée » ; futur « dans plusieurs centaines de millions d'années » ; idée présentée comme débattue,
pas comme un consensus.
"""
from engine import *

EPISODE = 55
BOOM_SCENE = 6
LEGENDE = """Épisode 55 : l'hypothèse Médée 🦠🌍

En 2009, le paléontologue Peter Ward propose l'inverse de l'hypothèse Gaïa : la vie aurait tendance à rendre sa propre planète invivable. Exemple : il y a environ 2,4 milliards d'années, des bactéries ont rempli l'air d'oxygène, un poison pour beaucoup de microbes, et la Terre a presque entièrement gelé. Une idée provocante… et très débattue.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #hypothesemedee #gaia #biologie #geologie #science #vulgarisation #apocalypse"""

# ---------- fil rouge : la petite Terre et ses microbes ----------
MICROBES = [(math.cos(i * 2.4) * (0.25 + 0.6 * ((i * 37) % 10) / 10),
             math.sin(i * 2.4) * (0.25 + 0.6 * ((i * 53) % 10) / 10)) for i in range(18)]

def earth(d, cx, cy, r, t, sea='#2f7fd1', land='#3fa86b', ice=0.0, n_mic=0, mic='#7dff6a', a=255):
    circle(d, cx, cy, r + 10, fill=hexc('#ffffff', int(a * 0.15)))
    circle(d, cx, cy, r, fill=hexc(sea, a))
    blobs = [(-0.35, -0.25, 0.32), (0.3, 0.1, 0.28), (-0.1, 0.45, 0.2)]
    for bx, by, br in blobs:
        circle(d, cx + bx * r, cy + by * r, br * r, fill=hexc(land, a))
    if ice > 0:
        circle(d, cx, cy, r, fill=hexc('#eaf6ff', int(a * min(1, ice))))
    for i in range(min(n_mic, len(MICROBES))):
        mx, my = MICROBES[i]
        x = cx + mx * r + 4 * math.sin(t * 3 + i); y = cy + my * r + 4 * math.cos(t * 2.5 + i)
        circle(d, x, y, r * 0.06, fill=hexc(mic, a))

def bubble(d, x, y, r, label, col='#ffffff', a=255):
    circle(d, x, y, r, outline=hexc(col, a), width=s(5))
    f = font(FB, int(r * 0.8)); tw = f.getlength(label) / S
    d.text((s(x - tw / 2), s(y - r * 0.55)), label, font=f, fill=hexc(col, a))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#13233a'); header(d, hexc('#9fd0ff'))
    earth(d, 540, 680, 230, t, n_mic=10)
    k = ease((t - 1.0) / 0.5)
    if k > 0:
        ctext(d, "?", 290, 110, '#ffd36b', FBK, k)
    text_block(img, ["Et si la vie était… sa propre pire ennemie ?"], t, 1080, '#ffffff', size=80)

def sc_gaia(img, d, t, D):
    bg(d, '#123b2a'); header(d, hexc('#a8f0c0'))
    earth(d, 540, 600, 240, t, n_mic=12)
    pulse = 1 + 0.06 * math.sin(t * 4)
    circle(d, 540, 600, 290 * pulse, outline=hexc('#a8f0c0', 160), width=s(6))
    text_block(img, ["Dans les années 1970, James Lovelock imagine Gaïa :",
                     ("la vie régulerait la Terre pour qu'elle reste vivable.", 1.6)], t, 1040, '#ffffff', size=64)

def sc_ward(img, d, t, D):
    bg(d, '#3a1838'); header(d, hexc('#f0b8ff'))
    k = ease((t - 0.8) / 0.8)
    rot = k * math.pi
    earth(d, 540, 600 + 20 * math.sin(rot), 240, t, n_mic=12, mic='#ff6ad5')
    ctext(d, "MÉDÉE", 300, 70, '#f0b8ff', FBK, k)
    text_block(img, ["En 2009, le paléontologue Peter Ward propose l'inverse :",
                     ("l'hypothèse Médée : la vie rendrait sa planète invivable.", 1.6)], t, 1040, '#ffffff', size=62)

def sc_cyano(img, d, t, D):
    bg(d, '#0f3446'); header(d, hexc('#9ff0e0'))
    earth(d, 540, 700, 210, t, n_mic=18)
    for i in range(5):
        ph = (t * 0.5 + i / 5) % 1
        x = 300 + i * 120 + 10 * math.sin(t * 3 + i)
        y = 440 - ph * 110
        bubble(d, x, y, 46, "O₂", '#ffffff', int(255 * (1 - ph * 0.7)))
    text_block(img, ["Il y a environ 2,4 milliards d'années, des bactéries (cyanobactéries)…",
                     ("…remplissent l'air d'oxygène.", 1.8)], t, 1040, '#ffffff', size=62)

def sc_poison(img, d, t, D):
    bg(d, '#2a1f4d'); header(d, hexc('#c8b8ff'))
    earth(d, 540, 620, 230, t, n_mic=18)
    for i in range(6):
        k = ease((t - 0.8 - i * 0.3) / 0.3)
        if k <= 0: continue
        x = 300 + i * 96; y = 340
        circle(d, x, y, 34, fill=hexc('#7a6b9e'))
        line(d, [(x - 16, y - 16), (x + 16, y + 16)], '#ff5c6a', 8)
        line(d, [(x + 16, y - 16), (x - 16, y + 16)], '#ff5c6a', 8)
    text_block(img, ["Problème : pour beaucoup de microbes de l'époque, l'oxygène est un poison."],
               t, 1060, '#ffffff', size=66)

def sc_boom(img, d, t, D):
    bg(d, '#1d3b5c'); header(d, hexc('#d6ecff'))
    k = ease((t - 0.6) / 2.2)
    shake = 5 * math.sin(t * 40) * (1 - k) * ease(t / 0.4)
    earth(d, 540 + shake, 620, 240, t, ice=0.92 * k, n_mic=int(18 * (1 - k)))
    for i in range(14):
        x = (i * 83 + t * 40) % 1080; y = (i * 137 + t * 160) % 900 + 280
        circle(d, x, y, 7, fill=hexc('#ffffff', int(200 * k)))
    text_block(img, ["L'oxygène détruit le méthane qui gardait la chaleur…",
                     ("…et la Terre gèle presque entièrement.", 1.6)], t, 1040, '#ffffff', size=66)

def sc_repeat(img, d, t, D):
    bg(d, '#3d1b1b'); header(d, hexc('#ffb3b3'))
    for i in range(4):
        k = ease((t - 0.3 - i * 0.5) / 0.4)
        if k <= 0: continue
        x = 210 + i * 220
        earth(d, x, 620, 90, t + i, ice=0.8 if i % 2 == 0 else 0, n_mic=6, a=int(255 * k))
    text_block(img, ["Pour Ward, la vie a recommencé plusieurs fois :",
                     ("glaciations, océans empoisonnés, extinctions massives.", 1.6)], t, 1040, '#ffffff', size=62)

def sc_joke(img, d, t, D):
    bg(d, '#f6e7c8'); header(d, hexc('#8a5a3c'))
    d.rounded_rectangle([s(340), s(620), s(740), s(860)], radius=s(40), fill=hexc('#8a5a3c'))
    d.rounded_rectangle([s(370), s(580), s(710), s(640)], radius=s(20), fill=hexc('#f2c14e'))
    for i in range(4):
        ph = (t * 0.6 + i / 4) % 1
        x = 420 + i * 80 + 20 * math.sin(t * 2 + i); y = 540 - ph * 220
        circle(d, x, y, 26 + 20 * ph, fill=hexc('#d9c9a8', int(220 * (1 - ph))))
    text_block(img, ["Un peu comme le coloc qui fait tellement de raclette…",
                     ("…que plus personne ne peut respirer dans l'appart.", 1.8)], t, 1010, '#2b1a10', size=64)

def sc_us(img, d, t, D):
    bg(d, '#2b2b2b'); header(d, hexc('#ffd36b'))
    earth(d, 540, 700, 210, t, n_mic=4)
    for i in range(4):
        ph = (t * 0.5 + i / 4) % 1
        bubble(d, 300 + i * 160, 440 - ph * 110, 58, "CO₂", '#bdbdbd', int(255 * (1 - ph * 0.7)))
    text_block(img, ["Et nous ? Notre CO₂ serait le dernier épisode « Médée »…",
                     ("…mais Ward pense qu'on peut aussi réparer les dégâts.", 1.8)], t, 1040, '#ffffff', size=60)

def sc_future(img, d, t, D):
    bg(d, '#2e3d12'); header(d, hexc('#d8f08a'))
    k = ease((t - 0.3) / 2.5)
    k = 0.9 * k
    d.rounded_rectangle([s(440), s(400), s(640), s(920)], radius=s(30), outline=hexc('#d8f08a'), width=s(8))
    top = 420 + (480 * k)
    d.rounded_rectangle([s(460), s(top), s(620), s(900)], radius=s(20), fill=hexc('#7dbf3a'))
    ctext(d, "CO₂", 300, 64, '#d8f08a', FBK, 1)
    text_block(img, ["Dans plusieurs centaines de millions d'années, les plantes pourraient pomper presque tout le CO₂…",
                     ("…et mourir de faim.", 2.2)], t, 1020, '#ffffff', size=58)

def sc_science(img, d, t, D):
    bg(d, '#1b2a4a'); header(d, hexc('#9fc2ff'))
    a = 0.25 * math.sin(t * 1.5)
    cx, cy = 540, 560
    line(d, [(cx, cy - 60), (cx, cy + 300)], '#9fc2ff', 12)
    dx, dy = 300 * math.cos(a), 300 * math.sin(a)
    line(d, [(cx - dx, cy - 60 - dy), (cx + dx, cy - 60 + dy)], '#9fc2ff', 10)
    f = font(FBK, 50)
    for lab, sx, col in (("GAÏA", -1, '#a8f0c0'), ("MÉDÉE", 1, '#f0b8ff')):
        x = cx + sx * dx; y = cy - 60 + sx * dy
        circle(d, x, y + 70, 60, fill=hexc(col))
        tw = f.getlength(lab) / S
        d.text((s(x - tw / 2), s(y + 150)), lab, font=f, fill=hexc(col))
    text_block(img, ["Pour les scientifiques : une idée provocante, très débattue.",
                     ("Aucun danger à notre échelle : on parle de millions d'années.", 1.8)], t, 1060, '#ffffff', size=60)

sc_title = scene_title(["HYPOTHÈSE", "MÉDÉE"], "Hypothèse discutée · n°55", color='#5a1f5c')
sc_end = scene_end("Bref : la vie se sabote peut-être. Vous devrez quand même payer vos impôts.", color='#5a1f5c')

SCENES = [
    (sc_hook, 3.0), (sc_title, 2.4), (sc_gaia, 4.4), (sc_ward, 4.6),
    (sc_cyano, 4.4), (sc_poison, 3.8), (sc_boom, 4.4), (sc_repeat, 4.2), (sc_joke, 4.4),
    (sc_us, 4.6), (sc_future, 4.8), (sc_science, 4.8), (sc_end, 4.8),
]
