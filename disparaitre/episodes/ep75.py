"""Épisode 75 — La chute de l'astéroïde de Tcheliabinsk (2013) : et en plus gros ?
Sources :
- The Planetary Society, « What was the Chelyabinsk meteor event? » et NASA/JPL CNEOS (1er mars 2013) :
  15 février 2013 vers 9 h 20 heure locale, astéroïde d'environ 20 m, ~19 km/s, explosion à ~30 km d'altitude,
  ~500 kilotonnes de TNT (~30 fois Hiroshima), plus brillant que le Soleil un instant ; ~1 500 blessés soignés,
  surtout par le verre des vitres brisées (beaucoup s'étaient approchés des fenêtres après le flash) ;
  ~7 200 bâtiments endommagés ; non repéré à l'avance car arrivé du côté du Soleil. Aucun mort recensé (Wikipédia).
- NASA Ames, « Tunguska Revisited » (2019) : Toungouska, 30 juin 1908, objet de 50 à 80 m, environ 2 000 km²
  (500 000 acres) de forêt couchés ; ce type d'impact : en moyenne une fois tous les quelques millénaires.
  Objets comme Tcheliabinsk : en moyenne tous les 10 à 100 ans.
- NASA/JPL (NEOWISE, 2011) et CBS News : plus de 90 % des astéroïdes géocroiseurs de plus d'1 km sont repérés,
  aucun ne menace la Terre au cours du siècle à venir. Astéroïde des dinosaures : ~10 km, il y a 66 millions d'années.
"""
from engine import *

EPISODE = 75
BOOM_SCENE = 4
LEGENDE = """Épisode 75 : la boule de feu de Tcheliabinsk ☄️🇷🇺

Le 15 février 2013, un astéroïde d'environ 20 mètres a explosé au-dessus de la Russie : un flash plus brillant que le Soleil, environ 1 500 blessés… surtout par des vitres brisées (Planetary Society, NASA). Ce genre de caillou nous tombe dessus tous les 10 à 100 ans, mais les géants de plus d'1 km sont presque tous repérés, et aucun ne nous menace ce siècle.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #asteroide #meteorite #tcheliabinsk #espace #astronomie #science #vulgarisation #apocalypse"""

ORA = '#ff8a2a'

# ---------- petits dessins ----------
def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def rock(d, cx, cy, r, t=0.0, fire=0.0, ang=-0.6):
    """Le caillou, fil rouge de l'épisode. fire = 0 (froid) à 1 (en feu) ; ang = direction d'où il vient."""
    if fire > 0:
        for k in range(10, 0, -1):
            tx = cx + math.cos(ang) * r * k * 0.55 * (1 + fire)
            ty = cy + math.sin(ang) * r * k * 0.55 * (1 + fire)
            rr = r * (1 - k * 0.07) * (0.9 + 0.1 * math.sin(t * 12 + k))
            col = ORA if k < 5 else '#ffd84a'
            circle(d, tx, ty, rr, fill=hexc(col, int(150 * fire * (1 - k / 11))))
        circle(d, cx, cy, r * 1.35, fill=hexc('#ffd84a', int(120 * fire)))
    pts = []
    for i in range(9):
        a = i * 2 * math.pi / 9
        rr = r * (0.82 + 0.18 * math.sin(i * 2.7 + 1.3))
        pts.append((s(cx + rr * math.cos(a)), s(cy + rr * math.sin(a))))
    d.polygon(pts, fill=hexc('#8a7a6a'))
    for (dx, dy, cr) in ((-0.3, -0.2, 0.18), (0.35, 0.15, 0.14), (-0.05, 0.4, 0.11)):
        circle(d, cx + dx * r, cy + dy * r, cr * r, fill=hexc('#6a5c50'))

def building(d, x, y, w, h, col, win='#ffe9a0', broken=0.0):
    d.rectangle([s(x), s(y - h), s(x + w), s(y)], fill=hexc(col))
    for row in range(int((h - 30) // 60)):
        for c in range(int((w - 20) // 50)):
            wx, wy = x + 18 + c * 50, y - h + 25 + row * 60
            d.rectangle([s(wx), s(wy), s(wx + 28), s(wy + 34)], fill=hexc(win))
            if broken > 0 and (row + c) % 2 == 0:
                line(d, [(wx + 4, wy + 4), (wx + 24, wy + 30)], '#2a2a36', 3 * broken + 1)
                line(d, [(wx + 24, wy + 6), (wx + 6, wy + 26)], '#2a2a36', 3 * broken + 1)

def skyline(d, base=930, broken=0.0, win='#ffe9a0'):
    for (x, w, h, c) in ((90, 160, 260, '#3a4a6a'), (270, 130, 360, '#4a5a7a'), (420, 180, 220, '#33415e'),
                         (620, 140, 320, '#4a5a7a'), (780, 200, 250, '#3a4a6a')):
        building(d, x, base, w, h, c, win, broken)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#0e1630'); stars(d, t); header(d, hexc('#b8c8ff'))
    p = ease(t / 2.8)
    rock(d, 900 - 520 * p, 330 + 380 * p, 55, t, fire=min(1, t / 1.2), ang=-0.6)
    text_block(img, ["Et si un caillou tombait du ciel… un vendredi matin ?"], t, 1090, '#ffffff', size=80)

def sc_date(img, d, t, D):
    bg(d, '#2a5a8a'); header(d, hexc('#d0e6ff'))
    skyline(d, 930)
    ctext_at(d, "15 FÉVR. 2013 · 9 h 20", 540, 330, 66, '#ffffff', FBK, ease((t - 0.2) / 0.4))
    k = ease((t - 1.0) / 2.4)
    rock(d, 980 - 260 * k, 450 + 60 * k, 34, t, fire=ease((t - 1.0) / 0.4), ang=-0.3)
    text_block(img, ["En Russie, au-dessus de la ville de Tcheliabinsk, un astéroïde d'environ 20 mètres entre dans l'atmosphère."], t, 1030, '#ffffff', size=64)

def sc_speed(img, d, t, D):
    bg(d, '#5a2a6a'); header(d, hexc('#f0c8ff'))
    # Paris -> Marseille
    circle(d, 230, 520, 22, fill=hexc('#ffffff')); circle(d, 850, 800, 22, fill=hexc('#ffffff'))
    ctext_at(d, "Paris", 230, 410, 48, '#ffffff', FB, 1)
    ctext_at(d, "Marseille", 850, 850, 48, '#ffffff', FB, 1)
    line(d, [(230, 520), (850, 800)], '#ffffff', 4)
    p = ease((t - 0.6) / 1.6)
    rock(d, 230 + 620 * p, 520 + 280 * p, 30, t, fire=1.0, ang=math.atan2(-280, -620))
    ctext_at(d, "19 km/s", 680, 440, 76, '#ffd84a', FBK, ease((t - 0.3) / 0.4))
    text_block(img, ["Vitesse : 19 km par seconde.", ("Paris–Marseille en moins de 40 secondes.", 1.5)], t, 1060, '#ffffff', size=70)

def sc_boom(img, d, t, D):
    k = ease((t - 0.4) / 0.25)
    fade = 1 - ease((t - 1.2) / 1.6)
    flash = k * fade
    base = tuple(int(a + (b - a) * flash) for a, b in zip((20, 18, 40), (255, 244, 200)))
    d.rectangle([0, 0, W * S, H * S], fill=base + (255,))
    header(d, hexc('#6a6a78'))
    if t < 0.45:
        rock(d, 540, 520, 60, t, fire=1.0, ang=-0.6)
    else:
        for i in range(14):
            a = i * 2 * math.pi / 14
            rr = 40 + 380 * ease((t - 0.4) / 1.4)
            circle(d, 540 + rr * math.cos(a), 520 + rr * math.sin(a) * 0.7, 16, fill=hexc(ORA, int(255 * (1 - ease((t - 1.6) / 1.2)))))
        circle(d, 540, 520, 140 * k, fill=hexc('#ffffff', int(255 * fade)))
    tc = '#1a1020' if flash > 0.5 else '#ffffff'
    text_block(img, ["BOUM, à 30 km d'altitude.", ("Un flash plus brillant que le Soleil. Environ 30 fois la bombe d'Hiroshima.", 1.2)], t, 1040, tc, size=66)

def sc_windows(img, d, t, D):
    bg(d, '#1a3a4a'); header(d, hexc('#b8f0ff'))
    br = ease((t - 0.8) / 0.3)
    shake = 10 * math.sin(t * 50) * max(0, 1 - abs(t - 0.9) * 2)
    skyline(d, 900 + shake, broken=br, win='#bfe8ff')
    for i in range(16):
        random.seed(i)
        x0, y0 = random.uniform(150, 930), random.uniform(560, 760)
        fall = min(140, max(0, t - 0.9) * 260)
        if br > 0:
            d.polygon([(s(x0), s(y0 + fall)), (s(x0 + 16), s(y0 + fall + 6)), (s(x0 + 6), s(y0 + fall + 20))], fill=hexc('#e8f8ff', int(220 * br)))
    for i in range(3):
        r = 60 + 600 * ((t * 0.7 + i / 3) % 1)
        d.arc([s(540 - r), s(300 - r * 0.5), s(540 + r), s(300 + r * 0.5)], 0, 180, fill=hexc('#ffffff', 90), width=s(6))
    text_block(img, ["L'onde de choc arrive ensuite : des vitres brisées dans environ 7 200 bâtiments.", ("Environ 1 500 blessés, surtout par le verre.", 1.8)], t, 1030, '#ffffff', size=62)

def sc_sun(img, d, t, D):
    bg(d, '#ffb84a'); header(d, hexc('#6a3a10'))
    circle(d, 760, 560, 200 + 8 * math.sin(t * 3), fill=hexc('#fff4c0'))
    circle(d, 760, 560, 150, fill=hexc('#ffffff'))
    p = ease(t / 3.0)
    rock(d, 700 - 380 * p, 590 + 120 * p, 30, t, fire=0.3 * p, ang=0.3)
    text_block(img, ["Personne ne l'avait vu venir : il arrivait du côté du Soleil, caché dans son éblouissement."], t, 1040, '#2b1a08', size=66)

def sc_joke(img, d, t, D):
    bg(d, '#e8f0e0'); header(d, hexc('#4a5a3a'))
    # le vitrier ravi : une vitre + un compteur de commandes
    d.rounded_rectangle([s(330), s(380), s(750), s(820)], radius=s(16), outline=hexc('#4a5a3a'), width=s(16))
    line(d, [(540, 380), (540, 820)], '#4a5a3a', 10); line(d, [(330, 600), (750, 600)], '#4a5a3a', 10)
    for (x, y) in ((435, 490), (645, 490), (435, 710), (645, 710)):
        k = ease((t - 0.6 - (x + y) / 2000) / 0.3)
        d.rounded_rectangle([s(x - 90), s(y - 90), s(x + 90), s(y + 90)], radius=s(6), fill=hexc('#bfe8ff', int(255 * k)))
    n = int(min(999, 999 * ease((t - 0.3) / 2.0)))
    ctext_at(d, f"commandes : {n}", 540, 860, 48, '#4a5a3a', FB, 1)
    text_block(img, ["Ce jour-là, une seule personne a vraiment passé une bonne semaine…", ("…le vitrier.", 1.8)], t, 1030, '#1a2010', size=68)

def sc_tunguska(img, d, t, D):
    bg(d, '#1e4a2a'); header(d, hexc('#c8f0c8'))
    ctext_at(d, "30 JUIN 1908", 540, 330, 70, '#ffd84a', FBK, ease((t - 0.2) / 0.4))
    lay = ease((t - 1.2) / 0.8)
    for i in range(18):
        a = i * 2 * math.pi / 18
        ang = a * lay
        x0, y0 = 540 + 150 * math.cos(a), 680 + 110 * math.sin(a)
        if lay < 0.05:
            line(d, [(x0, y0), (x0, y0 - 90)], '#7ac27a', 12)
        else:
            line(d, [(x0, y0), (x0 + 110 * math.cos(a) * lay, y0 + 80 * math.sin(a) * lay - 90 * (1 - lay))], '#7ac27a', 12)
    rock(d, 540, 680, 40 * (1 - lay) + 1, t, fire=1.0 - lay, ang=-1.2)
    text_block(img, ["En plus gros ? À Toungouska, en Sibérie, un objet de 50 à 80 m a couché environ 2 000 km² de forêt."], t, 1040, '#ffffff', size=62)

def sc_dino(img, d, t, D):
    bg(d, '#3a1a10'); header(d, hexc('#ffc8a8'))
    # tailles comparées : 20 m, 60 m, 10 km
    rock(d, 200, 760, 10, t)
    rock(d, 300, 760, 22, t)
    k = ease((t - 0.6) / 1.2)
    rock(d, 680, 660, 30 + 230 * k, t)
    ctext_at(d, "20 m", 200, 820, 36, '#ffc8a8', FB, 1)
    ctext_at(d, "60 m", 300, 820, 36, '#ffc8a8', FB, 1)
    ctext_at(d, "10 km", 680, 340, 60, '#ffd84a', FBK, ease((t - 1.4) / 0.4))
    text_block(img, ["Et en beaucoup plus gros ? 10 km de large.", ("C'est ce qui a fini les dinosaures, il y a 66 millions d'années.", 1.3)], t, 1060, '#ffffff', size=66)

def sc_freq(img, d, t, D):
    bg(d, '#14325e'); header(d, hexc('#ffe9a0'))
    rows = [("20 m", "tous les 10 à 100 ans"), ("60 m", "tous les quelques millénaires"), ("10 km", "tous les ~100 millions d'années")]
    for i, (a, b) in enumerate(rows):
        k = ease((t - 0.3 - i * 0.6) / 0.4)
        y = 380 + i * 170
        d.rounded_rectangle([s(90), s(y), s(990), s(y + 130)], radius=s(30), fill=hexc('#24487e', int(255 * k)))
        ctext_at(d, a, 230, y + 30, 64, '#ffd84a', FBK, k)
        ctext_at(d, b, 650, y + 44, 40, '#ffffff', FM, k)
    text_block(img, ["Plus c'est gros, plus c'est rare. Heureusement."], t, 1080, '#ffffff', size=72)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "+ DE 90 %", 360, 140, '#7fffb0', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "des géants de plus d'1 km sont repérés", 560, 44, '#9a9aa8', FM, ease((t - 0.5) / 0.4))
    rock(d, 540, 790, 40 + 4 * math.sin(t * 2), t)
    d.arc([s(380), s(630), s(700), s(950)], 0, 360, fill=hexc('#7fffb0', 160), width=s(6))
    text_block(img, ["Aucun ne nous menace ce siècle. Et en 2022, la mission DART a déjà réussi à dévier un astéroïde."], t, 1030, '#ffffff', size=62)

sc_title = scene_title(["BOULE DE", "FEU RUSSE"], "Scénario d'extinction n°75", color='#8a2a10')
sc_end = scene_end("Bref : un astéroïde peut casser vos vitres. Pas annuler votre déclaration d'impôts.", color='#8a2a10')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_date, 4.4), (sc_speed, 3.8), (sc_boom, 4.4),
    (sc_windows, 4.8), (sc_sun, 4.0), (sc_joke, 4.0), (sc_tunguska, 4.8), (sc_dino, 4.4),
    (sc_freq, 4.0), (sc_verdict, 5.0), (sc_end, 4.6),
]
