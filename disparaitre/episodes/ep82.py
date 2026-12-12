"""Épisode 82 — Mythe : le Soleil qui s'éteint d'un coup
Sources :
- Live Science, « What would happen to Earth if the sun suddenly vanished? » : 8 min 20 s avant de s'en rendre compte ;
  refroidissement d'environ 20 °C par 24 h au début, presque toute la planète sous zéro en 2-3 jours ; mort des
  organismes photosynthétiques ; survie possible de microbes près des sources hydrothermales ; les planètes partiraient
  tout droit ; « aucune raison de croire que le Soleil va disparaître en un clin d'œil » ; fin de l'hydrogène dans ≈ 5 Ga,
  géante rouge.
- IFLScience, « If The Sun Suddenly Vanished, It Would Take Earth 8 Minutes And 20 Seconds… » : lumière et gravité
  voyagent à la même vitesse (confirmé par les ondes gravitationnelles) ; Terre en ligne droite après 8 min 20 s ;
  le Soleil = 99,86 % de la masse du système solaire ; sous zéro en quelques jours.
- NASA, « Why the Sun Won't Become a Black Hole » : le Soleil est trop petit pour exploser en supernova ; il deviendra
  une naine blanche dans ≈ 6 milliards d'années.
- Arizona State University (Ask an Expert, « Will the Sun ever stop shining? ») : Soleil âgé de ≈ 4,6 milliards d'années,
  hydrogène épuisé dans ≈ 5 milliards d'années, géante rouge puis naine blanche, mort lente.
- ScienceAlert (d'après Mitalas & Sills, 1992) : ≈ 170 000 ans pour que l'énergie du cœur atteigne la surface ;
  National Geographic (S. Odenwald, NASA) : estimations de quelques milliers à plusieurs centaines de milliers d'années.
  → formulé prudemment : « des milliers, voire des centaines de milliers d'années ».
"""
from engine import *

EPISODE = 82
BOOM_SCENE = 6
LEGENDE = """Épisode 82 : et si le Soleil s'éteignait d'un coup ? ☀️🔌

Si le Soleil disparaissait, on ne le saurait qu'au bout de 8 minutes 20, puis la Terre gèlerait en quelques jours. Mais c'est un mythe : un Soleil ne s'éteint pas comme une ampoule. L'énergie de son cœur met des milliers d'années (voire bien plus) à sortir, et il est trop petit pour exploser (NASA). Il a encore environ 5 milliards d'années devant lui.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #soleil #astronomie #espace #mythe #science #vulgarisation #apocalypse"""

SUN = '#ffc93a'

def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def sun(d, cx, cy, r, t, glow=1.0, col=SUN, a=255):
    """Le Soleil, fil rouge de l'épisode. glow = 0..1 (0 = éteint)."""
    if glow > 0.02:
        for i in range(12):
            ang = i * math.pi / 6 + t * 0.4
            r1, r2 = r * 1.18, r * (1.45 + 0.08 * math.sin(t * 4 + i))
            line(d, [(cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)), (cx + r2 * math.cos(ang), cy + r2 * math.sin(ang))],
                 hexc(col, int(a * glow)), 12 * r / 160)
        circle(d, cx, cy, r * 1.08, fill=hexc(col, int(70 * glow * a / 255)))
    c = tuple(int(x * glow + y * (1 - glow)) for x, y in zip(hexc(col)[:3], (70, 70, 80)))
    circle(d, cx, cy, r, fill=c + (a,))

def earth(d, cx, cy, r, frozen=0.0):
    blue = tuple(int(x * (1 - frozen) + y * frozen) for x, y in zip((40, 110, 220), (220, 235, 250)))
    green = tuple(int(x * (1 - frozen) + y * frozen) for x, y in zip((60, 170, 90), (245, 250, 255)))
    circle(d, cx, cy, r, fill=blue + (255,))
    circle(d, cx - r * 0.3, cy - r * 0.2, r * 0.35, fill=green + (255,))
    circle(d, cx + r * 0.35, cy + r * 0.3, r * 0.28, fill=green + (255,))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#2a2a4a'); header(d, hexc('#d8d8f8'))
    off = t > 1.9
    sun(d, 540, 560, 190, t, glow=0.0 if off else 1.0)
    # interrupteur
    d.rounded_rectangle([s(840), s(760), s(960), s(940)], radius=s(20), fill=hexc('#e8e8f0'))
    ky = 870 if off else 790
    d.rounded_rectangle([s(865), s(ky), s(935), s(ky + 50)], radius=s(12), fill=hexc('#4a4a6a'))
    ctext_at(d, "CLIC", 900, 700, 40, '#ffcf5a', FBK, ease((t - 1.9) / 0.2) * (1 - ease((t - 2.6) / 0.4)))
    text_block(img, ["Et si demain matin, le Soleil s'éteignait d'un coup, comme une ampoule ?"], t, 1060, '#ffffff', size=72)

def sc_what(img, d, t, D):
    bg(d, '#5a3a0a'); header(d, hexc('#ffe8b0'))
    sun(d, 540, 620, 230, t)
    # petits noyaux qui fusionnent au centre
    k = (t * 0.8) % 1
    circle(d, 480 + 60 * k, 620, 26, fill=hexc('#ffffff'))
    circle(d, 600 - 60 * k, 620, 26, fill=hexc('#ffffff'))
    if k > 0.85: circle(d, 540, 620, 50 * (k - 0.85) / 0.15 + 20, fill=hexc('#ffffff', 160))
    text_block(img, ["Le Soleil est une énorme boule de gaz brûlant.", ("Dans son cœur, l'hydrogène se transforme en énergie (fusion nucléaire).", 1.4)], t, 1040, '#ffffff', size=62)

def sc_delay(img, d, t, D):
    bg(d, '#0a1a3a'); stars(d, t); header(d, hexc('#b8d0ff'))
    sun(d, 200, 600, 110, t)
    earth(d, 900, 600, 60)
    p = ease((t - 0.3) / 2.6)
    for i in range(6):
        x = 320 + (520 * p - i * 40)
        if 320 < x < 840: circle(d, x, 600, 12, fill=hexc('#fff3b0', 255 - i * 35))
    ctext_at(d, "8 min 20 s", 550, 760, 80, '#ffcf5a', FBK, ease((t - 0.8) / 0.4))
    ctext_at(d, "150 millions de km", 550, 870, 42, '#b8d0ff', FM, ease((t - 1.1) / 0.4))
    text_block(img, ["Sa lumière met 8 minutes 20 à nous arriver.", ("S'il disparaissait, on ne s'en apercevrait qu'après.", 1.6)], t, 1060, '#ffffff', size=64)

def sc_cold(img, d, t, D):
    bg(d, '#1a4a6a'); header(d, hexc('#c8ecff'))
    sun(d, 260, 520, 90, t, glow=0.0)
    # thermomètre
    d.rounded_rectangle([s(600), s(330), s(680), s(860)], radius=s(40), fill=hexc('#ffffff'))
    circle(d, 640, 880, 70, fill=hexc('#ffffff'))
    lvl = 0.85 - 0.75 * ease((t - 0.3) / 2.8)
    col = '#e0453a' if lvl > 0.45 else '#3a8ae0'
    top = 840 - 480 * lvl
    d.rounded_rectangle([s(618), s(top), s(662), s(860)], radius=s(22), fill=hexc(col))
    circle(d, 640, 880, 52, fill=hexc(col))
    for i in range(5): line(d, [(690, 400 + i * 100), (730, 400 + i * 100)], '#c8ecff', 6)
    ctext_at(d, "-20 °C", 860, 560, 70, '#c8ecff', FBK, ease((t - 0.6) / 0.4))
    ctext_at(d, "par jour", 860, 650, 42, '#c8ecff', FM, ease((t - 0.8) / 0.4))
    text_block(img, ["Ensuite, il ferait environ 20 °C de moins chaque jour.", ("Presque toute la Terre sous zéro en deux ou trois jours.", 1.6)], t, 1040, '#ffffff', size=62)

def sc_orbit(img, d, t, D):
    bg(d, '#2a1a4a'); stars(d, t); header(d, hexc('#e0d0ff'))
    sun(d, 540, 640, 80, t, glow=0.0)
    # orbite en pointillés
    for i in range(36):
        a = i * math.pi / 18
        circle(d, 540 + 260 * math.cos(a), 640 + 260 * math.sin(a), 5, fill=hexc('#8a7ab8'))
    # la Terre part tout droit (tangente)
    if t < 1.0:
        a = -math.pi / 2 - 1.2 + t * 1.2
        ex, ey = 540 + 260 * math.cos(a), 640 + 260 * math.sin(a)
    else:
        u = ease((t - 1.0) / 2.6) * 360
        ex, ey = 540 + u, 380
        line(d, [(540, 380), (ex - 50, 380)], '#ffcf5a', 6)
    earth(d, ex, ey, 46)
    text_block(img, ["Et sans sa gravité, la Terre ne tournerait plus autour de rien.", ("Elle filerait tout droit dans le noir.", 1.6)], t, 1040, '#ffffff', size=62)

def sc_boom(img, d, t, D):
    bg(d, '#0a0a14'); header(d, hexc('#a8b0c8'))
    fr = ease((t - 0.2) / 1.6)
    earth(d, 540, 620, 260, frozen=fr)
    # flocons
    for i in range(14):
        x = 120 + (i * 67) % 860
        y = 320 + ((t * 120 + i * 53) % 620)
        circle(d, x, y, 7, fill=hexc('#ffffff', int(220 * fr)))
    text_block(img, ["Les plantes meurent, les lacs gèlent, puis l'humanité avec.", ("Seuls quelques microbes, près des sources chaudes au fond des océans, tiendraient.", 1.6)], t, 1010, '#ffffff', size=58)

def sc_joke(img, d, t, D):
    bg(d, '#ffe0e8'); header(d, hexc('#8a2a4a'))
    # tube de crème solaire qui part à la poubelle
    k = ease((t - 1.2) / 1.0)
    x, y = 420 + 220 * k, 520 + 220 * k * k
    d.rounded_rectangle([s(x - 70), s(y - 170), s(x + 70), s(y + 170)], radius=s(30), fill=hexc('#ff8a3a'))
    d.rounded_rectangle([s(x - 40), s(y - 210), s(x + 40), s(y - 160)], radius=s(10), fill=hexc('#ffffff'))
    ctext_at(d, "SPF 50", x, y - 30, 40, '#ffffff', FBK, 1)
    # poubelle
    d.rounded_rectangle([s(570), s(760), s(800), s(950)], radius=s(18), fill=hexc('#6a6a7a'))
    d.rounded_rectangle([s(550), s(735), s(820), s(770)], radius=s(12), fill=hexc('#4a4a5a'))
    text_block(img, ["Point positif : vous pouvez ranger la crème solaire.", ("Pour toujours.", 1.8)], t, 1040, '#3a0a1a', size=66)

def sc_myth(img, d, t, D):
    bg(d, '#0a5a4a'); header(d, hexc('#c0f8e8'))
    sun(d, 540, 600, 210, t)
    k = ease((t - 0.5) / 0.4)
    if k > 0:
        d.rounded_rectangle([s(260), s(840), s(820), s(940)], radius=s(50), fill=hexc('#ffffff', int(255 * k)))
        ctext_at(d, "MYTHE", 540, 852, 64, '#0a5a4a', FBK, k)
    text_block(img, ["Sauf que c'est impossible.", ("Une étoile ne s'éteint pas comme une lampe.", 1.0)], t, 1060, '#ffffff', size=68)

def sc_slow(img, d, t, D):
    bg(d, '#6a2a0a'); header(d, hexc('#ffd8b8'))
    sun(d, 540, 620, 270, t)
    circle(d, 540, 620, 70, fill=hexc('#fff3c0'))
    # trajet en zigzag de l'énergie
    rnd = random.Random(7)
    pts = [(540, 620)]
    n = int(60 * ease((t - 0.3) / 3.0))
    for i in range(n):
        x, y = pts[-1]
        nx, ny = x + rnd.uniform(-34, 40), y + rnd.uniform(-40, 34)
        if math.hypot(nx - 540, ny - 620) > 255: nx, ny = x - (nx - x), y - (ny - y)
        pts.append((nx, ny))
    if len(pts) > 1: line(d, pts, '#7a1a0a', 6)
    text_block(img, ["L'énergie de son cœur met des milliers d'années, voire bien plus, à remonter jusqu'à la surface.",
                     ("Même si le cœur s'arrêtait, il brillerait encore très longtemps.", 2.2)], t, 1010, '#ffffff', size=56)

def sc_noboom(img, d, t, D):
    bg(d, '#3a3a0a'); header(d, hexc('#f0f0b8'))
    sun(d, 330, 640, 90, t)
    # grosse étoile à côté
    circle(d, 760, 600, 230, fill=hexc('#7ab0ff', 120))
    circle(d, 760, 600, 190, fill=hexc('#a8ccff'))
    ctext_at(d, "supernova", 760, 870, 46, '#f0f0b8', FB, ease((t - 0.6) / 0.4))
    ctext_at(d, "le Soleil", 330, 760, 46, '#f0f0b8', FB, ease((t - 0.4) / 0.4))
    text_block(img, ["Et il est bien trop petit pour exploser (supernova).", ("Ça, c'est réservé aux étoiles beaucoup plus lourdes, selon la NASA.", 1.4)], t, 1030, '#ffffff', size=60)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    # frise : aujourd'hui → géante rouge → naine blanche
    line(d, [(140, 720), (940, 720)], '#5a5a6a', 6)
    sun(d, 220, 720, 50, t)
    ctext_at(d, "aujourd'hui", 220, 820, 36, '#ffcf5a', FB, 1)
    k = ease((t - 0.8) / 0.6)
    if k > 0:
        circle(d, 560, 720, 120 * k, fill=hexc('#e0503a'))
        ctext_at(d, "géante rouge", 560, 870, 38, '#ff8a6a', FB, k)
    k2 = ease((t - 1.6) / 0.5)
    if k2 > 0:
        circle(d, 860, 720, 22, fill=hexc('#ffffff', int(255 * k2)))
        ctext_at(d, "naine blanche", 860, 780, 34, '#ffffff', FM, k2)
    ctext(d, "la moitié de sa vie", 400, 64, '#ffffff', FBK, ease((t - 0.2) / 0.4))
    text_block(img, ["Le Soleil a 4,6 milliards d'années.", ("Dans environ 5 milliards d'années : géante rouge, puis naine blanche. Tout doucement.", 1.6)], t, 1010, '#ffffff', size=58)

sc_title = scene_title(["LE SOLEIL", "S'ÉTEINT"], "Scénario d'extinction n°82 · mythe", color='#b35a0a')
sc_end = scene_end("Bref : le Soleil ne s'éteindra pas demain. Votre avis d'impôts, lui, arrivera bien à l'heure.", color='#b35a0a')

SCENES = [
    (sc_hook, 3.4), (sc_title, 2.4), (sc_what, 4.2), (sc_delay, 4.6), (sc_cold, 4.4), (sc_orbit, 4.2),
    (sc_boom, 4.8), (sc_joke, 4.0), (sc_myth, 3.8), (sc_slow, 5.2), (sc_noboom, 4.4), (sc_verdict, 5.2),
    (sc_end, 4.6),
]
