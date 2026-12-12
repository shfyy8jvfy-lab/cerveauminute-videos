"""Épisode 83 — Mythe : l'astéroïde 2024 YR4 qui devait frapper la Terre en 2032
Sources :
- Scientific American, « City-Killer Asteroid's Earth Impact Risk Rises to Highest Ever Recorded » : découvert le
  27 décembre 2024 par un télescope d'alerte au Chili (ATLAS) ; 3,1 % de risque pour le 22 décembre 2032 annoncé le
  18 février 2025 ; « la plus forte probabilité jamais vue pour un astéroïde de cette taille ou plus » (D. Farnocchia,
  JPL) ; un impact pourrait raser une ville.
- NASA Planetary Defense blog, 24 février 2025 : probabilité d'impact avec la Terre ramenée à 0,004 % ; « plus de
  menace significative en 2032 et au-delà ». NPR (25/02/2025) : la probabilité est tombée à quasiment zéro ; il est
  normal qu'elle monte puis s'effondre quand les observations s'affinent.
- The Weather Network / NASA (mars 2026) et Space.com relayé par Yahoo : le télescope James Webb a mesuré environ
  60 m de large ; risque d'impact lunaire jusqu'à 4,3 % en 2025 ; observations Webb des 18 et 26 février 2026 :
  impact avec la Lune exclu, passage à environ 21 000 km (13 200 miles) de la surface lunaire.
- Live Science (étude Fuentes-Muñoz et al., Astronomical Journal, 2022) : aucun astéroïde géocroiseur connu d'environ
  1 km ou plus ne devrait percuter la Terre dans les 1 000 prochaines années.
"""
from engine import *

EPISODE = 83
BOOM_SCENE = 6
LEGENDE = """Épisode 83 : l'astéroïde 2024 YR4 allait-il nous percuter en 2032 ? ☄️📅

En février 2025, cet astéroïde d'environ 60 mètres a atteint 3,1 % de risque de toucher la Terre, un record pour un objet de cette taille. Une semaine plus tard, c'était 0,004 % (NASA). Et en février 2026, le télescope James Webb a aussi écarté un impact sur la Lune.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #asteroide #2024YR4 #espace #nasa #mythe #science #vulgarisation"""

ROCK = '#8a7a6a'

def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def rock(d, cx, cy, r, t=0, tail=0.0, ang=math.pi * 0.75):
    """L'astéroïde, fil rouge de l'épisode. tail = longueur de la traînée (0..1)."""
    if tail > 0:
        for i in range(8):
            k = (i + 1) / 8
            circle(d, cx + math.cos(ang) * r * 1.2 * i * tail, cy - math.sin(ang) * r * 1.2 * i * tail,
                   r * (1 - 0.1 * i), fill=hexc('#ffb070', int(90 * (1 - k))))
    pts = []
    for i in range(10):
        a = i * math.pi / 5 + t * 0.6
        rr = r * (0.82 + 0.18 * math.sin(i * 2.3 + 1))
        pts.append((s(cx + rr * math.cos(a)), s(cy + rr * math.sin(a))))
    d.polygon(pts, fill=hexc(ROCK))
    circle(d, cx - r * 0.25, cy - r * 0.15, r * 0.18, fill=hexc('#6a5a4a'))
    circle(d, cx + r * 0.3, cy + r * 0.25, r * 0.12, fill=hexc('#6a5a4a'))

def earth(d, cx, cy, r):
    circle(d, cx, cy, r, fill=hexc('#2a6edc'))
    circle(d, cx - r * 0.3, cy - r * 0.2, r * 0.35, fill=hexc('#3caa5a'))
    circle(d, cx + r * 0.35, cy + r * 0.3, r * 0.28, fill=hexc('#3caa5a'))

def zone(d, cx, cy, rx, ry, col='#ffcf5a', a=90):
    d.ellipse([s(cx - rx), s(cy - ry), s(cx + rx), s(cy + ry)], fill=hexc(col, a), outline=hexc(col), width=s(5))

def badge(d, txt, cx, y, col_bg, col_txt, k, w=300, size=70):
    if k <= 0: return
    d.rounded_rectangle([s(cx - w / 2), s(y), s(cx + w / 2), s(y + size * 1.5)], radius=s(30), fill=hexc(col_bg, int(255 * k)))
    ctext_at(d, txt, cx, y + size * 0.2, size, col_txt, FBK, k)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#14143a'); stars(d, t); header(d, hexc('#c8c8f8'))
    earth(d, 700, 700, 150)
    p = ease(t / 3.0)
    rock(d, 220 + 200 * p, 420 + 120 * p, 55, t, tail=0.8)
    badge(d, "3,1 %", 300, 760, '#e0453a', '#ffffff', ease((t - 1.2) / 0.4), w=280, size=66)
    text_block(img, ["Et si un astéroïde avait 3 % de chances de nous tomber dessus… en 2032 ?"], t, 1060, '#ffffff', size=72)

def sc_found(img, d, t, D):
    bg(d, '#0a3a4a'); stars(d, t); header(d, hexc('#b8f0ff'))
    # télescope (dôme) sur une montagne
    d.polygon([(s(80), s(950)), (s(420), s(640)), (s(760), s(950))], fill=hexc('#1a5a6a'))
    d.pieslice([s(330), s(560), s(510), s(740)], 180, 360, fill=hexc('#e8f4f8'))
    d.rectangle([s(330), s(648), s(510), s(700)], fill=hexc('#e8f4f8'))
    line(d, [(440, 600), (560, 470)], '#1a5a6a', 22)
    # repère qui clignote autour du petit point
    rock(d, 800, 400, 18, t)
    if int(t * 3) % 2 == 0: circle(d, 800, 400, 50, outline=hexc('#ffcf5a'), width=5)
    ctext_at(d, "27 déc. 2024", 800, 480, 44, '#ffcf5a', FB, ease((t - 0.6) / 0.4))
    text_block(img, ["Il s'appelle 2024 YR4.", ("Un télescope au Chili l'a repéré le 27 décembre 2024.", 1.2)], t, 1060, '#ffffff', size=64)

def sc_size(img, d, t, D):
    bg(d, '#3a2a5a'); header(d, hexc('#e0d0ff'))
    # immeuble
    d.rounded_rectangle([s(620), s(380), s(820), s(940)], radius=s(10), fill=hexc('#c8b8e8'))
    for r_ in range(8):
        for c_ in range(3):
            d.rectangle([s(640 + c_ * 62), s(405 + r_ * 66), s(680 + c_ * 62), s(445 + r_ * 66)], fill=hexc('#5a4a7a'))
    k = ease((t - 0.2) / 0.8)
    rock(d, 360, 660, 280 * k / 2 + 10, t)
    line(d, [(220, 980), (500, 980)], '#ffcf5a', 6)
    ctext_at(d, "≈ 60 m", 360, 880, 56, '#ffcf5a', FBK, ease((t - 0.8) / 0.4))
    text_block(img, ["Environ 60 mètres de large, mesuré par le télescope James Webb.", ("Assez pour raser une ville. Pas pour rayer l'humanité.", 1.6)], t, 1060, '#ffffff', size=60)

def sc_zone(img, d, t, D):
    bg(d, '#0a2a5a'); stars(d, t); header(d, hexc('#b8d0ff'))
    zone(d, 560, 620, 420, 220 - 10 * math.sin(t * 2))
    earth(d, 600, 640, 70)
    rock(d, 160, 380, 36, t)
    line(d, [(200, 410), (330, 500)], '#ffffff', 4)
    text_block(img, ["Au début, on ne connaît pas sa route exacte.", ("Les astronomes dessinent une zone où il pourrait passer en 2032.", 1.4)], t, 1060, '#ffffff', size=62)

def sc_rise(img, d, t, D):
    bg(d, '#5a3a0a'); stars(d, t); header(d, hexc('#ffe0a8'))
    k = ease((t - 0.2) / 2.4)
    zone(d, 580 - 20 * k, 630, 420 - 250 * k, 220 - 120 * k)
    earth(d, 600, 640, 70)
    pct = 1.4 + 1.7 * k
    badge(d, f"{pct:.1f} %".replace('.', ','), 540, 830, '#e0453a', '#ffffff', 1, w=300, size=64)
    text_block(img, ["Plus on l'observe, plus la zone rétrécit… et la Terre est encore dedans.",
                     ("18 février 2025 : 3,1 %. Un record pour un astéroïde de cette taille.", 1.8)], t, 1040, '#ffffff', size=58)

def sc_boom(img, d, t, D):
    bg(d, '#2a0a0a'); header(d, hexc('#ffb8a8'))
    # ville
    for i, (x, h) in enumerate([(160, 220), (270, 320), (380, 180), (490, 380), (600, 260), (710, 340), (820, 200), (920, 280)]):
        d.rectangle([s(x - 45), s(940 - h), s(x + 45), s(940)], fill=hexc('#4a2a3a'))
    p = ease(t / 1.2)
    if t < 1.2:
        rock(d, 900 - 360 * p, 320 + 380 * p, 40, t, tail=1.0, ang=math.pi * 0.25 + math.pi / 2 - 0.5)
    else:
        k = ease((t - 1.2) / 0.8)
        circle(d, 540, 700, 270 * k, fill=hexc('#ff8a3a', int(220 * (1 - 0.4 * k))))
        circle(d, 540, 700, 150 * k, fill=hexc('#fff0b0', int(230 * (1 - 0.3 * k))))
    text_block(img, ["S'il tombait sur une ville : une explosion comparable à une bombe H.", ("Une ville rayée de la carte. Mais l'humanité, elle, survivrait.", 2.0)], t, 1040, '#ffffff', size=58)

def sc_joke(img, d, t, D):
    bg(d, '#e8f8e0'); header(d, hexc('#2a5a1a'))
    # calendrier
    d.rounded_rectangle([s(220), s(360), s(620), s(860)], radius=s(30), fill=hexc('#ffffff'))
    d.rounded_rectangle([s(220), s(360), s(620), s(470)], radius=s(30), fill=hexc('#d8323a'))
    d.rectangle([s(220), s(430), s(620), s(470)], fill=hexc('#d8323a'))
    ctext_at(d, "DÉC. 2032", 420, 385, 48, '#ffffff', FBK, 1)
    ctext_at(d, "22", 420, 540, 170, '#2a2a2a', FBK, 1)
    k = ease((t - 0.6) / 0.6)
    if k > 0: circle(d, 420, 640, 130 * k + 10, outline=hexc('#d8323a'), width=8)
    # cadeau qui saute
    y = 700 - 60 * abs(math.sin(t * 4))
    d.rounded_rectangle([s(700), s(y), s(900), s(y + 180)], radius=s(16), fill=hexc('#3a8ae0'))
    d.rectangle([s(785), s(y), s(815), s(y + 180)], fill=hexc('#ffcf5a'))
    d.rectangle([s(700), s(y + 70), s(900), s(y + 100)], fill=hexc('#ffcf5a'))
    text_block(img, ["Date prévue : le 22 décembre 2032.", ("Trois jours avant Noël. Certains ont dû espérer échapper aux cadeaux.", 1.4)], t, 1040, '#1a3a0a', size=62)

def sc_drop(img, d, t, D):
    bg(d, '#0a5a4a'); stars(d, t); header(d, hexc('#c0f8e8'))
    k = ease((t - 0.3) / 1.6)
    zone(d, 560 - 330 * k, 630 - 60 * k, 170 - 60 * k, 100 - 40 * k)
    earth(d, 600, 640, 70)
    pct = 3.1 * (1 - k) + 0.004 * k
    badge(d, (f"{pct:.1f} %" if k < 0.98 else "0,004 %").replace('.', ','), 540, 830, '#ffffff', '#0a5a4a', 1, w=380, size=64)
    text_block(img, ["Une semaine plus tard, nouvelles mesures : la zone glisse à côté de la Terre.", ("24 février 2025 : 0,004 %. Quasiment zéro (NASA).", 1.8)], t, 1030, '#ffffff', size=58)

def sc_normal(img, d, t, D):
    bg(d, '#6a1a4a'); header(d, hexc('#ffc8e8'))
    # courbe qui monte puis s'effondre
    pts = []
    n = int(60 * ease((t - 0.2) / 2.2))
    for i in range(n + 1):
        x = 160 + i * 12.5
        u = i / 60
        y = 900 - (600 * (u / 0.6) ** 2 if u < 0.6 else 600 * max(0, 1 - (u - 0.6) / 0.12))
        pts.append((x, y))
    line(d, [(150, 910), (930, 910)], '#ffc8e8', 5)
    if len(pts) > 1: line(d, pts, '#ffcf5a', 10)
    k = ease((t - 0.4) / 0.4)
    if k > 0:
        d.rounded_rectangle([s(260), s(380), s(820), s(470)], radius=s(45), fill=hexc('#ffffff', int(255 * k)))
        ctext_at(d, "MYTHE", 540, 388, 62, '#6a1a4a', FBK, k)
    text_block(img, ["Ce n'était pas une fausse alerte : c'est toujours comme ça.", ("Le risque monte, puis s'effondre quand on connaît mieux la trajectoire.", 1.6)], t, 1040, '#ffffff', size=58)

def sc_moon(img, d, t, D):
    bg(d, '#2a2a2a'); stars(d, t); header(d, hexc('#d8d8d8'))
    circle(d, 620, 640, 150, fill=hexc('#c8c8c0'))
    circle(d, 570, 600, 30, fill=hexc('#a8a8a0')); circle(d, 680, 700, 22, fill=hexc('#a8a8a0'))
    p = ease((t - 0.3) / 3.4)
    ax, ay = 140 + 840 * p, 340 + 40 * p
    rock(d, ax, ay, 28, t, tail=0.6, ang=math.pi)
    line(d, [(620, 490), (620, 400)], '#ffcf5a', 4)
    ctext_at(d, "≈ 21 000 km", 620, 860, 48, '#ffcf5a', FB, ease((t - 1.4) / 0.4))
    text_block(img, ["Restait la Lune : jusqu'à 4,3 % de risque en 2025.", ("Février 2026 : Webb l'a écarté. Il la frôlera à environ 21 000 km.", 1.6)], t, 1030, '#ffffff', size=58)

def sc_verdict(img, d, t, D):
    bg(d, '#0a1a3a'); stars(d, t); header(d, hexc('#b8d0ff'))
    earth(d, 540, 640, 170)
    # bouclier qui apparaît
    k = ease((t - 0.5) / 0.8)
    if k > 0: circle(d, 540, 640, 170 + 60 * k, outline=hexc('#7ae0b0', int(255 * k)), width=8)
    ctext_at(d, "1 000 ans", 540, 880, 56, '#7ae0b0', FBK, ease((t - 1.0) / 0.4))
    text_block(img, ["Et les vrais tueurs de planète, ceux de plus d'un kilomètre ?", ("Aucun astéroïde connu de cette taille ne devrait nous toucher d'ici 1 000 ans.", 1.6)], t, 1030, '#ffffff', size=58)

sc_title = scene_title(["2024 YR4", "EN 2032"], "Scénario d'extinction n°83 · mythe", color='#3a3a8a')
sc_end = scene_end("Bref : 2024 YR4 nous rate. Votre déclaration d'impôts, elle, ne vous ratera pas.", color='#3a3a8a')

SCENES = [
    (sc_hook, 3.4), (sc_title, 2.4), (sc_found, 4.2), (sc_size, 4.4), (sc_zone, 4.4), (sc_rise, 4.4),
    (sc_boom, 4.6), (sc_joke, 4.0), (sc_drop, 4.4), (sc_normal, 4.6), (sc_moon, 5.0), (sc_verdict, 4.6),
    (sc_end, 4.6),
]
