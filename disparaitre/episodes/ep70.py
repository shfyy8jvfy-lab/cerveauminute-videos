"""Épisode 70 — Mythe : un séisme assez fort pour casser la Terre en deux.
Sources :
- USGS FAQ « Can megaquakes really happen? Like a magnitude 10 or larger? » : non ; la magnitude dépend de la
  longueur de la faille ; aucune faille assez longue pour un M10 n'est connue (elle devrait faire le tour
  d'une grande partie de la planète) ; record : M9,5 au Chili le 22 mai 1960, sur une faille de près de
  1 000 miles (~1 600 km).
- USGS « Earthquakes, Megaquakes, and the Movies » : aucune faille connue capable d'un M10.
- Britannica / National Geographic Education : séisme de Valdivia (Chili), 22 mai 1960, magnitude 9,5,
  le plus puissant jamais enregistré.
- USGS « Earthquake Magnitude, Energy Release, and Shaking Intensity » + Michigan Tech (UPSeis) :
  un cran de magnitude ≈ 32 fois plus d'énergie.
- USGS FAQ « At what depth do earthquakes occur? » : de la surface jusqu'à environ 700 km de profondeur
  (rayon terrestre ≈ 6 371 km).
- USGS FAQ « Can the ground open up during an earthquake? » : les failles ne s'ouvrent pas, elles glissent ;
  seules de petites crevasses superficielles peuvent se former (glissements de terrain…).
"""
from engine import *

EPISODE = 70
BOOM_SCENE = 8
LEGENDE = """Épisode 70 : le séisme qui casse la Terre en deux 🌍💥

Mythe ! Le plus puissant séisme jamais mesuré (magnitude 9,5, Chili, 1960) a frappé une faille d'environ 1 600 km. Pour un séisme de magnitude 10, il faudrait une faille qui fasse presque le tour du globe : selon l'USGS, elle n'existe pas. Et les séismes restent dans les 700 premiers kilomètres, sur une planète de 6 371 km de rayon.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #apocalypse #science #seisme #tremblementdeterre #geologie #mythe #vulgarisation #scienceenfrançais"""

# ---------- petits dessins ----------
def earth(d, cx, cy, r, t, cut=False, dx=0.0):
    """La Terre, fil rouge de l'épisode. cut=True : vue en coupe (croûte, manteau, noyau)."""
    cx += dx
    if cut:
        circle(d, cx, cy, r, fill=hexc('#8a5a3a'))
        circle(d, cx, cy, r * 0.94, fill=hexc('#e2702e'))
        circle(d, cx, cy, r * 0.55, fill=hexc('#ffb33b'))
        circle(d, cx, cy, r * 0.19 + 3 * math.sin(t * 4), fill=hexc('#fff1a8'))
    else:
        circle(d, cx, cy, r, fill=hexc('#2f7fd8'))
        for (ax, ay, ar) in ((-0.35, -0.3, 0.32), (0.3, 0.15, 0.38), (-0.1, 0.5, 0.2), (0.45, -0.45, 0.16)):
            x = cx + r * (ax + 0.03 * math.sin(t * 0.8))
            circle(d, x, cy + r * ay, r * ar, fill=hexc('#4cb86a'))

def earth_bg(d, cx, cy, r, t, bgcol, cut=False, dx=0.0):
    earth(d, cx, cy, r, t, cut, dx)
    # on recouvre ce qui dépasse du disque (continents) avec la couleur de fond
    cx += dx
    for k in range(3):
        rr = r + 40 + k * 40
        d.ellipse([s(cx - rr), s(cy - rr), s(cx + rr), s(cy + rr)], outline=hexc(bgcol), width=s(84))
    circle(d, cx, cy, r, outline=hexc('#ffffff', 90), width=6)

def arc_on(d, cx, cy, r, a0, a1, col, w=22):
    d.arc([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], a0, a1, fill=hexc(col), width=s(w))

def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * alpha)))

def big_x(d, cx, cy, k, size=110):
    if k <= 0: return
    a = size * k
    line(d, [(cx - a, cy - a), (cx + a, cy + a)], '#ff4d5a', 26)
    line(d, [(cx + a, cy - a), (cx - a, cy + a)], '#ff4d5a', 26)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    BG = '#0b1630'
    bg(d, BG); stars(d, t); header(d, hexc('#a8c8ff'))
    sh = 10 * math.sin(t * 38) * ease((t - 1.0) / 0.5)
    earth_bg(d, 540, 630, 270, t, BG, dx=sh)
    k = ease((t - 1.4) / 0.6)
    if k > 0:
        pts = [(540 + sh, 360), (510 + sh, 470), (570 + sh, 560), (515 + sh, 660), (565 + sh, 760), (540 + sh, 900)]
        n = max(2, int(len(pts) * k))
        line(d, pts[:n], '#111111', 12)
    text_block(img, ["Et si un tremblement de terre pouvait casser la planète… en deux ?"], t, 1090, '#ffffff', size=78)

def sc_movies(img, d, t, D):
    bg(d, '#3a1f4a'); header(d, hexc('#e3c2ff'))
    gap = 70 * ease((t - 0.6) / 1.4)
    # sol qui s'ouvre (cliché de film)
    d.polygon([(s(80), s(620)), (s(540 - gap), s(620)), (s(500 - gap), s(700)), (s(560 - gap), s(790)), (s(510 - gap), s(950)), (s(80), s(950))], fill=hexc('#9a7a5a'))
    d.polygon([(s(1000), s(620)), (s(540 + gap), s(620)), (s(500 + gap), s(700)), (s(560 + gap), s(790)), (s(510 + gap), s(950)), (s(1000), s(950))], fill=hexc('#9a7a5a'))
    # petites maisons
    for x, off in ((200, -gap), (860, gap)):
        d.rectangle([s(x - 60 + off * 0.2), s(520), s(x + 60 + off * 0.2), s(620)], fill=hexc('#ffd28a'))
        d.polygon([(s(x - 80 + off * 0.2), s(520)), (s(x + off * 0.2), s(450)), (s(x + 80 + off * 0.2), s(520))], fill=hexc('#c94f4f'))
    # pop-corn
    for i in range(5):
        circle(d, 470 + i * 35, 360 + 8 * math.sin(t * 5 + i), 22, fill=hexc('#fff4c8'))
    text_block(img, ["Dans les films catastrophe, le sol s'ouvre en deux…",
                     ("…et la Terre craque comme une noix.", 1.5)], t, 1040, '#ffffff', size=70)

def sc_record(img, d, t, D):
    bg(d, '#4a1a12'); header(d, hexc('#ffc2b0'))
    k = ease((t - 0.2) / 0.5)
    ctext(d, "9,5", 330, 230, '#ffc2b0', FBK, k)
    # sismogramme
    pts = []
    for i in range(90):
        x = 100 + i * 10
        amp = 120 * math.exp(-((i - 45) / 14) ** 2) * ease((t - 0.6) / 0.8)
        pts.append((x, 780 + amp * math.sin(i * 1.7 + t * 9)))
    line(d, pts, '#ffffff', 6)
    text_block(img, ["Le plus fort séisme jamais mesuré : magnitude 9,5, au Chili, en 1960."], t, 1060, '#ffffff', size=72)

def sc_energy(img, d, t, D):
    bg(d, '#123a3a'); header(d, hexc('#a8f0e8'))
    k1 = ease((t - 0.3) / 0.4)
    k2 = ease((t - 1.2) / 0.8)
    circle(d, 300, 640, 40 * k1, fill=hexc('#a8f0e8'))
    ctext_at(d, "9", 300, 720, 60, '#a8f0e8', FB, k1)
    circle(d, 720, 620, 40 + 180 * k2, fill=hexc('#ffd36b', int(255 * min(1, k2 * 2))) if k2 > 0 else None)
    if k2 > 0:
        ctext_at(d, "10", 720, 590, 70, '#123a3a', FBK, k2)
        ctext_at(d, "× 32", 720, 350, 60, '#ffd36b', FBK, ease((t - 1.8) / 0.4))
    text_block(img, ["Chaque cran de magnitude, c'est environ 32 fois plus d'énergie."], t, 1060, '#ffffff', size=72)

def sc_fault(img, d, t, D):
    BG = '#1a2a50'
    bg(d, BG); header(d, hexc('#b8d0ff'))
    earth_bg(d, 540, 640, 270, t, BG)
    k = ease((t - 0.6) / 0.8)
    if k > 0:
        arc_on(d, 540, 640, 270, 160, 160 + 14 * k, '#ff4d5a', 26)
    ctext_at(d, "1 600 km", 240, 360, 52, '#ffffff', FB, ease((t - 1.2) / 0.4))
    text_block(img, ["La force d'un séisme dépend de la longueur de la faille (la fissure qui glisse).",
                     ("Au Chili : environ 1 600 km.", 1.8)], t, 1030, '#ffffff', size=64)

def sc_mag10(img, d, t, D):
    BG = '#2a1a3e'
    bg(d, BG); header(d, hexc('#d8c0ff'))
    earth_bg(d, 540, 640, 270, t, BG)
    k = ease((t - 0.3) / 1.6)
    arc_on(d, 540, 640, 270, 160, 160 + 300 * k, '#ff4d5a', 26)
    big_x(d, 540, 640, ease((t - 2.4) / 0.3))
    text_block(img, ["Pour une magnitude 10, il faudrait une faille qui fasse presque le tour de la Terre.",
                     ("Elle n'existe pas.", 2.4)], t, 1030, '#ffffff', size=64)

def sc_depth(img, d, t, D):
    BG = '#3a3012'
    bg(d, BG); header(d, hexc('#ffe9a8'))
    earth(d, 540, 640, 290, t, cut=True)
    k = ease((t - 0.8) / 0.5)
    if k > 0:
        circle(d, 540, 640, 290, outline=hexc('#7fffb0', int(255 * k)), width=10)
        circle(d, 540, 640, 290 * (1 - 700 / 6371), outline=hexc('#7fffb0', int(255 * k)), width=6)
        ctext_at(d, "zone des séismes", 540, 300, 44, '#7fffb0', FB, k)
    text_block(img, ["Et les séismes restent près de la surface : jamais plus bas que 700 km environ.",
                     ("Le centre de la Terre, lui, est à 6 371 km.", 2.0)], t, 1030, '#ffffff', size=62)

def sc_slide(img, d, t, D):
    bg(d, '#0f3a22'); header(d, hexc('#b0f0c0'))
    slip = 60 * ease((t - 0.8) / 0.6) + 6 * math.sin(t * 30) * max(0, 1 - abs(t - 1.1) * 3)
    d.rounded_rectangle([s(140), s(380 - slip), s(530), s(920 - slip)], radius=s(24), fill=hexc('#9a7a5a'))
    d.rounded_rectangle([s(550), s(380 + slip), s(940), s(920 + slip * 0)], radius=s(24), fill=hexc('#b8946a'))
    for y in (500, 660, 820):
        line(d, [(140, y - slip), (530, y - slip)], '#7a5a3a', 6)
        line(d, [(550, y + slip), (940, y + slip)], '#8a6a46', 6)
    line(d, [(335, 640), (335, 520)], '#ffffff', 14); d.polygon([(s(305), s(530)), (s(365), s(530)), (s(335), s(470))], fill=hexc('#ffffff'))
    line(d, [(745, 640), (745, 760)], '#ffffff', 14); d.polygon([(s(715), s(750)), (s(775), s(750)), (s(745), s(810))], fill=hexc('#ffffff'))
    text_block(img, ["Autre cliché : le sol qui s'ouvre et avale tout. En vrai, les failles ne s'ouvrent pas.",
                     ("Elles glissent.", 2.0)], t, 1040, '#ffffff', size=62)

def sc_boom(img, d, t, D):
    BG = '#300a0a'
    bg(d, BG); stars(d, t, col='#ffb0a0'); header(d, hexc('#ffb0a0'))
    amp = 22 * ease((t - 0.3) / 0.6) * (1 - ease((t - 3.0) / 1.0))
    sh = amp * math.sin(t * 45)
    earth_bg(d, 540, 640, 270, t, BG, dx=sh)
    # ondes
    for i in range(3):
        ph = (t * 0.9 + i / 3) % 1
        if t > 0.4:
            circle(d, 540 + sh, 640, 280 + 160 * ph, outline=hexc('#ff6a4a', int(200 * (1 - ph))), width=6)
    if t > 2.6:
        kk = ease((t - 2.6) / 0.4)
        line(d, [(380, 650), (480, 740), (700, 520)], '#7fffb0', int(26 * kk) or 1)
    text_block(img, ["Imaginons quand même le pire : un séisme monstre secoue toute la planète…",
                     ("…ça ferait des dégâts terribles. Mais la Terre resterait d'un seul morceau.", 2.0)], t, 1030, '#ffffff', size=60)

def sc_gravity(img, d, t, D):
    BG = '#10203a'
    bg(d, BG); header(d, hexc('#a8d0ff'))
    earth_bg(d, 540, 640, 200, t, BG)
    for i in range(8):
        a = i * math.pi / 4 + 0.2 * math.sin(t)
        r0 = 330 - 25 * ((t * 1.5 + i * 0.1) % 1)
        x0, y0 = 540 + r0 * math.cos(a), 640 + r0 * math.sin(a)
        x1, y1 = 540 + 235 * math.cos(a), 640 + 235 * math.sin(a)
        line(d, [(x0, y0), (x1, y1)], '#ffd36b', 12)
        circle(d, x1, y1, 12, fill=hexc('#ffd36b'))
    text_block(img, ["Sa propre gravité la tient serrée comme une boule.",
                     ("Même l'astéroïde des dinosaures ne l'a pas cassée.", 1.6)], t, 1040, '#ffffff', size=66)

def sc_joke(img, d, t, D):
    bg(d, '#f4e6cf'); header(d, hexc('#8a5a3c'))
    # tasse
    d.rounded_rectangle([s(360), s(580), s(700), s(900)], radius=s(40), fill=hexc('#ffffff'), outline=hexc('#8a5a3c'), width=s(10))
    d.arc([s(650), s(640), s(800), s(820)], -90, 90, fill=hexc('#8a5a3c'), width=s(18))
    d.rectangle([s(375), s(600), s(685), s(640)], fill=hexc('#6b3e1e'))
    # biscuit qui se casse
    br = ease((t - 1.4) / 0.4)
    d.rounded_rectangle([s(480), s(330), s(580), s(470)], radius=s(16), fill=hexc('#e0a85a'))
    d.rounded_rectangle([s(480), s(470 + 260 * br), s(580), s(620 + 260 * br)], radius=s(16), fill=hexc('#c98a3e'))
    for i in range(3):
        circle(d, 530, 365 + i * 35, 6, fill=hexc('#a06a2a'))
    text_block(img, ["Le seul truc qui se casse vraiment en deux chez vous…",
                     ("…c'est le biscuit trempé trop longtemps dans le café.", 1.6)], t, 1010, '#2b1a10', size=66)

def sc_verdict(img, d, t, D):
    bg(d, '#0d0d14'); stars(d, t); header(d, hexc('#9a9aa8'))
    k = ease((t - 0.2) / 0.4)
    ctext(d, "MYTHE", 400, 190, '#7fffb0', FBK, k)
    ctext(d, "probabilité : zéro", 640, 60, '#ffffff', FB, ease((t - 0.9) / 0.4))
    text_block(img, ["Pour les géologues, c'est clair : un séisme peut abîmer des villes, jamais casser la planète."], t, 1060, '#ffffff', size=64)

sc_title = scene_title(["LA TERRE", "EN DEUX ?"], "Scénario d'extinction n°70", color='#8a2a12')
sc_end = scene_end("Bref : la Terre restera en un seul morceau. Votre avis d'impôt aussi.", color='#8a2a12')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_movies, 3.8), (sc_record, 3.6), (sc_energy, 3.4),
    (sc_fault, 4.6), (sc_mag10, 4.6), (sc_depth, 4.6), (sc_boom, 5.0), (sc_joke, 4.4),
    (sc_slide, 3.8), (sc_gravity, 3.8), (sc_verdict, 3.6), (sc_end, 4.2),
]
