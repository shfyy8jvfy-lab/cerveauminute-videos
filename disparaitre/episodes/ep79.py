"""Épisode 79 — Mythe : la comète Elenin (2011)
Sources :
- Live Science (oct. 2011), « 'Doomsday' Comet Elenin Is Dead, NASA Says » : découverte en décembre 2010 par
  Leonid Elenin (Russie) avec un observatoire piloté à distance aux États-Unis ; passage au plus près de la Terre
  le 16 oct. 2011 à environ 35,4 millions de km ; s'est brisée (fading dès août, périhélie le 10 sept. 2011) ;
  Don Yeomans (NASA/JPL) : « ma petite voiture exerce une plus grande influence gravitationnelle sur la Terre
  que cette comète » ; rumeurs : séismes catastrophiques, Elenin = Nibiru ; débris de retour dans ~12 000 ans.
- Space.com (oct. 2011), « Debris of 'Doomsday' Comet Elenin to Pass by Earth Sunday » : rumeurs d'alignement
  provoquant séismes et tsunamis ; nom lu comme acronyme « Extinction-Level Event: Nibiru Is Nigh » ;
  Yeomans : séismes forts chaque jour quelque part, corrélation statistiquement sans valeur ;
  « comète de second ordre, chétive ».
- Futura-Sciences (juil. 2011), « Non, la comète Elenin n'annonce pas la fin du monde » : découverte le 10 déc. 2010
  avec un télescope automatisé au Nouveau-Mexique ; plus de 30 millions de km ; rumeurs (séisme au Japon, etc.).
- Distance Terre-Lune ≈ 384 400 km → 35,4 millions de km ≈ 92 fois la distance de la Lune.
"""
from engine import *

EPISODE = 79
BOOM_SCENE = 8
LEGENDE = """Épisode 79 : la comète Elenin, la « comète de la fin du monde » de 2011 ☄️

En 2011, Internet jurait que la comète Elenin allait provoquer des séismes géants, voire qu'elle était la planète Nibiru déguisée. Elle est passée à 35 millions de km de nous… en miettes, après s'être brisée près du Soleil. Pour la NASA, une voiture citadine attire plus la Terre que cette comète (Live Science, Space.com).

On va tous disparaître… mais pas aujourd'hui.

#findumonde #mythe #comete #elenin #nibiru #astronomie #nasa #science #vulgarisation"""

ICE = '#bff4ff'

# ---------- petits dessins ----------
def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def comet(d, cx, cy, r, t, ang=math.pi * 0.85, tail=420, col=ICE, a=255):
    """La comète, fil rouge de l'épisode. ang = direction de la queue."""
    for i in range(7, 0, -1):
        k = i / 7
        w = r * (0.35 + 1.1 * k)
        L = tail * k * (1 + 0.04 * math.sin(t * 5 + i))
        ex, ey = cx + L * math.cos(ang), cy + L * math.sin(ang)
        px, py = -math.sin(ang), math.cos(ang)
        pts = [(cx + px * w, cy + py * w), (ex + px * w * 0.25, ey + py * w * 0.25),
               (ex - px * w * 0.25, ey - py * w * 0.25), (cx - px * w, cy - py * w)]
        d.polygon([(s(x), s(y)) for x, y in pts], fill=hexc(col, int(a * 0.13)))
    circle(d, cx, cy, r * 1.6, fill=hexc('#ffffff', int(a * 0.25)))
    circle(d, cx, cy, r, fill=hexc('#ffffff', a))

def earth(d, cx, cy, r, t):
    circle(d, cx, cy, r, fill=hexc('#2a6ad0'))
    for (dx, dy, rr) in ((-0.3, -0.25, 0.32), (0.35, 0.2, 0.26), (-0.1, 0.45, 0.18)):
        x = cx + ((dx * r + t * 30) % (1.6 * r) - 0.8 * r)
        circle(d, x, cy + dy * r, rr * r, fill=hexc('#4ab86a'))

def car(d, cx, cy, col, sc=1.0):
    d.rounded_rectangle([s(cx - 150 * sc), s(cy - 40 * sc), s(cx + 150 * sc), s(cy + 50 * sc)], radius=s(30 * sc), fill=hexc(col))
    d.rounded_rectangle([s(cx - 80 * sc), s(cy - 110 * sc), s(cx + 70 * sc), s(cy - 20 * sc)], radius=s(30 * sc), fill=hexc(col))
    d.rounded_rectangle([s(cx - 60 * sc), s(cy - 95 * sc), s(cx + 50 * sc), s(cy - 40 * sc)], radius=s(16 * sc), fill=hexc('#d8f0ff'))
    for wx in (-90, 90):
        circle(d, cx + wx * sc, cy + 55 * sc, 38 * sc, fill=hexc('#222222'))
        circle(d, cx + wx * sc, cy + 55 * sc, 15 * sc, fill=hexc('#bbbbbb'))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#0b1530'); stars(d, t); header(d, hexc('#a8c8ff'))
    p = ease(t / 3.0)
    earth(d, 760, 760, 120, t)
    comet(d, 220 + 300 * p, 420 + 180 * p, 30, t, ang=math.pi * 1.2, tail=330)
    text_block(img, ["En 2011, une comète devait détruire la Terre. Alors… pourquoi vous êtes encore là ?"], t, 1060, '#ffffff', size=70)

def sc_discovery(img, d, t, D):
    bg(d, '#1d3a5a'); header(d, hexc('#cfe6ff'))
    # télescope sur pied, incliné vers le ciel
    line(d, [(420, 700), (340, 880)], '#cfe6ff', 10); line(d, [(420, 700), (500, 880)], '#cfe6ff', 10)
    line(d, [(420, 700), (420, 880)], '#cfe6ff', 10)
    ang = -0.6; L = 320; px, py = -math.sin(ang), math.cos(ang)
    x0, y0 = 300, 760; x1, y1 = x0 + L * math.cos(ang), y0 + L * math.sin(ang)
    pts = [(x0 + px * 34, y0 + py * 34), (x1 + px * 50, y1 + py * 50), (x1 - px * 50, y1 - py * 50), (x0 - px * 34, y0 - py * 34)]
    d.polygon([(s(x), s(y)) for x, y in pts], fill=hexc('#e8eef6'))
    k = ease((t - 0.8) / 0.6)
    comet(d, 820, 400, 22, t, ang=-math.pi * 0.15, tail=200, a=int(255 * k))
    for i in range(3):
        rr = 60 + i * 40 + 20 * ((t * 1.5) % 1)
        d.arc([s(820 - rr), s(400 - rr), s(820 + rr), s(400 + rr)], 110, 200, fill=hexc('#ffe066', int(150 * k)), width=s(5))
    text_block(img, ["Décembre 2010 : un astronome russe, Leonid Elenin, repère une nouvelle comète.", ("Avec un télescope piloté à distance, au Nouveau-Mexique.", 1.8)], t, 1030, '#ffffff', size=62)

def sc_rumors(img, d, t, D):
    bg(d, '#3a1a4a'); header(d, hexc('#f0c8ff'))
    msgs = ["SÉISMES GÉANTS !!", "ALIGNEMENT FATAL", "C'EST NIBIRU !!!"]
    for i, m in enumerate(msgs):
        k = ease((t - 0.3 - i * 0.6) / 0.35)
        if k <= 0: continue
        y = 360 + i * 190
        x = 540 + (60 if i % 2 else -60)
        d.rounded_rectangle([s(x - 300), s(y), s(x + 300), s(y + 130)], radius=s(40), fill=hexc('#ffffff', int(255 * k)))
        ctext_at(d, m, x, y + 38, 50, '#b3121b', FBK, k)
    text_block(img, ["Sur Internet, ça s'emballe : elle va provoquer des séismes… ou c'est la planète Nibiru déguisée."], t, 1060, '#ffffff', size=62)

def sc_acronym(img, d, t, D):
    bg(d, '#5a1020'); header(d, hexc('#ffc8d0'))
    letters = "ELENIN"
    for i, c in enumerate(letters):
        x = 165 + i * 150
        k = ease((t - 0.2 - i * 0.12) / 0.3)
        d.rounded_rectangle([s(x - 62), s(420), s(x + 62), s(560)], radius=s(18), fill=hexc('#ffffff', int(255 * k)))
        hl = i in (0, 1, 2) and t > 1.4
        ctext_at(d, c, x, 440, 84, '#b3121b' if hl else '#2a0810', FBK, k)
    k2 = ease((t - 1.6) / 0.4)
    ctext_at(d, "Extinction Level Event:", 540, 640, 50, '#ffd0d8', FB, k2)
    ctext_at(d, "Nibiru Is Nigh", 540, 710, 50, '#ffd0d8', FB, k2)
    text_block(img, ["Certains lisent même son nom comme un code :", ("« Événement d'extinction : Nibiru est proche ». Très subtil.", 1.6)], t, 1030, '#ffffff', size=62)

def sc_distance(img, d, t, D):
    bg(d, '#0e2a3a'); stars(d, t); header(d, hexc('#b8f0ff'))
    earth(d, 140, 640, 60, t)
    circle(d, 230, 600, 14, fill=hexc('#dddddd'))
    k = ease((t - 0.3) / 1.6)
    line(d, [(210, 720), (210 + 700 * k, 720)], '#ffe066', 8)
    comet(d, 920, 640, 26, t, ang=math.pi * 0.25, tail=160)
    ctext_at(d, "35 millions de km", 560, 760, 52, '#ffe066', FBK, ease((t - 1.6) / 0.4))
    text_block(img, ["Le 16 octobre 2011, elle passe au plus près de nous.", ("À 35 millions de km : environ 90 fois la distance de la Lune.", 1.6)], t, 1030, '#ffffff', size=62)

def sc_size(img, d, t, D):
    bg(d, '#1a5a5a'); header(d, hexc('#c8fff0'))
    comet(d, 300, 560, 40, t, ang=math.pi * 0.9, tail=220)
    ctext_at(d, "quelques km", 300, 680, 46, '#c8fff0', FB, 1)
    earth(d, 760, 580, 190, t)
    text_block(img, ["Et c'est un petit caillou de glace de quelques kilomètres.", ("La Terre, elle, en fait près de 13 000 de large.", 1.6)], t, 1040, '#ffffff', size=64)

def sc_car(img, d, t, D):
    bg(d, '#f0d070'); header(d, hexc('#6a4a10'))
    car(d, 330, 640, '#d0402a', 1.2)
    k = ease((t - 0.8) / 0.4)
    ctext_at(d, ">", 590, 560, 140, '#2a1a00', FBK, k)
    comet(d, 860, 600, 24, t, ang=math.pi * 0.85, tail=160, col='#7a9aff', a=int(255 * k))
    text_block(img, ["Un chercheur de la NASA résume :", ("« Ma petite voiture attire plus la Terre que cette comète. »", 1.2)], t, 1040, '#2a1a00', size=64)

def sc_boom(img, d, t, D):
    bg(d, '#2a0a10'); stars(d, t); header(d, hexc('#ffb0a0'))
    # le Soleil à gauche
    circle(d, 80, 640, 260, fill=hexc('#ffb02a'))
    circle(d, 80, 640, 300, fill=hexc('#ffb02a', 60))
    k = ease((t - 0.8) / 1.2)
    if k < 0.05:
        comet(d, 640, 620, 30, t, ang=0.0, tail=300)
    else:
        random.seed(79)
        for i in range(14):
            a = random.uniform(-1.0, 1.0); v = random.uniform(60, 260)
            x = 640 + v * k * math.cos(a) + 80 * k; y = 620 + v * k * math.sin(a)
            r = random.uniform(5, 14) * (1 - 0.4 * k)
            circle(d, x, y, r, fill=hexc(ICE, int(255 * (1 - 0.5 * k))))
            line(d, [(x, y), (x + 40 * k, y)], hexc(ICE, int(90 * (1 - k))), 4)
    text_block(img, ["Sauf que… en frôlant le Soleil, en août-septembre 2011, la comète se brise en morceaux."], t, 1060, '#ffffff', size=64)

def sc_joke(img, d, t, D):
    bg(d, '#f6e8d0'); header(d, hexc('#8a5a2a'))
    # un croissant qui part en miettes
    k = ease((t - 1.6) / 0.6)
    for i in range(9):
        a = math.pi * (1.1 + 0.8 * i / 8)
        rr = 70 - 40 * abs(i - 4) / 4
        circle(d, 540 + 200 * math.cos(a), 760 + 200 * math.sin(a), rr, fill=hexc('#e0a050' if i % 2 else '#c88a3a'))
    random.seed(3)
    for i in range(16):
        x = random.uniform(380, 700); y = 700 + random.uniform(0, 160) * k
        circle(d, x, y, random.uniform(5, 10), fill=hexc('#c88a3a', int(255 * k)))
    text_block(img, ["La comète de l'apocalypse a fini comme un croissant au fond d'un sac :", ("en miettes.", 1.8)], t, 1030, '#2a1808', size=66)

def sc_quakes(img, d, t, D):
    bg(d, '#4a3a2a'); header(d, hexc('#f0dcc0'))
    pts = []
    for i in range(60):
        x = 120 + i * 14
        amp = 30 + 140 * max(0, math.sin(i * 0.5 + t * 2)) * (0.5 + 0.5 * math.sin(i * 0.13))
        pts.append((x, 640 + amp * math.sin(i * 1.7 + t * 9) * 0.9))
    line(d, pts, '#ffcc66', 6)
    ctext_at(d, "tous les jours", 540, 380, 52, '#ffcc66', FBK, ease((t - 0.6) / 0.4))
    text_block(img, ["Et les séismes ? De gros tremblements de terre, il y en a sans arrêt sur la planète.", ("Aucun lien avec la comète.", 1.8)], t, 1040, '#ffffff', size=62)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "MYTHE", 360, 150, '#7fffb0', FBK, ease((t - 0.2) / 0.4))
    random.seed(12)
    for i in range(10):
        x = 400 + i * 30 + 10 * math.sin(t + i); y = 760 + random.uniform(-30, 30)
        circle(d, x, y, random.uniform(4, 9), fill=hexc(ICE, 200))
    text_block(img, ["Pour la NASA, Elenin est une « ex-comète ».", ("Ses débris s'éloignent, et ne repasseront pas avant environ 12 000 ans.", 1.4)], t, 1000, '#ffffff', size=60)

sc_title = scene_title(["COMÈTE", "ELENIN"], "Scénario d'extinction n°79", color='#13305a')
sc_end = scene_end("Bref : la comète a fini en miettes. Vos impôts, eux, arrivent toujours en un seul morceau.", color='#13305a')

SCENES = [
    (sc_hook, 3.6), (sc_title, 2.4), (sc_discovery, 4.6), (sc_rumors, 4.4), (sc_acronym, 4.6),
    (sc_distance, 4.6), (sc_size, 4.2), (sc_car, 4.2), (sc_boom, 4.4), (sc_joke, 4.0),
    (sc_quakes, 4.4), (sc_verdict, 4.6), (sc_end, 4.6),
]
