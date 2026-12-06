"""Épisode 71 — La pénurie d'eau douce.
Sources :
- USGS Water Science School « Where is Earth's Water? » : environ 96,5 % de l'eau de la Terre est dans les océans,
  ~2,5 % est douce ; de cette eau douce, ~68,7 % est dans la glace et les glaciers, ~30 % sous terre,
  lacs et rivières : à peine plus de 1 %. Recoupé par U.S. Bureau of Reclamation « Water Facts – Worldwide Water Supply ».
- Nations unies, rapport ODD 2025 (objectif 6) : l'agriculture représente 72 % des prélèvements d'eau douce (2022) ;
  ONU « Global issues : Water » : environ 70 %.
- OMS / UNICEF (JMP), 26 août 2025 : « 1 personne sur 4 dans le monde n'a toujours pas accès à une eau potable sûre »
  (2,1 milliards ; le rapport ODD 2025 de l'ONU donne 2,2 milliards).
- Mekonnen & Hoekstra, Science Advances, 2016 (« Four billion people facing severe water scarcity ») + communiqué
  de l'Université de Twente : ~4 milliards de personnes subissent une pénurie d'eau sévère au moins un mois par an.
- NOAA Climate.gov « Day Zero water shut-off deferred in Cape Town » + National Geographic Education
  « Why Cape Town is running out of water » : Le Cap (~4 millions d'habitants), 3 ans de sécheresse, coupure des
  robinets annoncée pour 2018 (25 L/pers./jour aux points de distribution), limite fixée à 50 L/pers./jour,
  chasse d'eau limitée, réutilisation de l'eau de douche ; « Jour zéro » évité grâce aux économies et à la pluie.
- USGS « The Water Cycle » : l'eau de la planète n'est pas détruite, elle circule (évaporation, nuages, pluie).
"""
from engine import *

EPISODE = 71
BOOM_SCENE = 8
LEGENDE = """Épisode 71 : et si on manquait d'eau à boire ? 💧🏜️

Sur toute l'eau de la Terre, seulement 2,5 % est douce, et les deux tiers sont gelés (USGS). Environ 4 milliards de personnes manquent déjà gravement d'eau au moins un mois par an. En 2018, Le Cap (4 millions d'habitants) a frôlé le « Jour zéro » : robinets coupés. Une vraie crise possible… mais pas une extinction : l'eau ne disparaît pas, c'est son partage qui coince.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #apocalypse #science #eau #secheresse #climat #environnement #vulgarisation #scienceenfrançais"""

# ---------- petits dessins ----------
def drop_mask(cx, cy, r):
    """Masque (taille image) d'une goutte : rond en bas, pointe en haut."""
    m = Image.new('L', (W * S, H * S), 0)
    md = ImageDraw.Draw(m)
    md.ellipse([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], fill=255)
    a = math.radians(40)
    md.polygon([(s(cx - r * math.cos(a)), s(cy - r * math.sin(a))), (s(cx), s(cy - 2.05 * r)),
                (s(cx + r * math.cos(a)), s(cy - r * math.sin(a)))], fill=255)
    return m

def drop(img, cx, cy, r, bands, t=0.0, wave_amp=0.0, outline='#ffffff'):
    """La goutte, fil rouge de l'épisode. bands = [(fraction_de_hauteur, couleur), ...] du bas vers le haut."""
    top, bot = cy - 2.05 * r, cy + r
    h = bot - top
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    y = bot
    for frac, col in bands:
        y1 = y - frac * h
        if frac > 0:
            pts = [(s(cx - r - 10), s(y + 2))]
            for i in range(21):
                x = cx - r - 10 + i * (2 * r + 20) / 20
                pts.append((s(x), s(y1 + wave_amp * math.sin(t * 4 + i * 0.7))))
            pts.append((s(cx + r + 10), s(y + 2)))
            ld.polygon(pts, fill=hexc(col))
        y = y1
    m = drop_mask(cx, cy, r)
    out = Image.new('RGBA', img.size, (0, 0, 0, 0))
    out.paste(layer, (0, 0), m)
    img.alpha_composite(out)
    d = ImageDraw.Draw(img)
    if outline:
        a = math.radians(40)
        d.arc([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], -40, 220, fill=hexc(outline), width=s(8))
        line(d, [(cx - r * math.cos(a), cy - r * math.sin(a)), (cx, cy - 2.05 * r), (cx + r * math.cos(a), cy - r * math.sin(a))], outline, 8)

def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * alpha)))

def person(d, cx, cy, col, sc=1.0):
    circle(d, cx, cy - 34 * sc, 16 * sc, fill=hexc(col))
    d.rounded_rectangle([s(cx - 18 * sc), s(cy - 14 * sc), s(cx + 18 * sc), s(cy + 40 * sc)], radius=s(12 * sc), fill=hexc(col))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#123a5c'); header(d, hexc('#a8dcff'))
    lvl = 0.75 * (1 - ease((t - 0.6) / 2.0))
    # verre
    d.polygon([(s(380), s(400)), (s(700), s(400)), (s(660), s(900)), (s(420), s(900))], fill=hexc('#ffffff', 40))
    if lvl > 0.01:
        ytop = 900 - 500 * lvl
        xl, xr = 420 - 40 * (900 - ytop) / 500, 660 + 40 * (900 - ytop) / 500
        d.polygon([(s(xl), s(ytop)), (s(xr), s(ytop)), (s(660), s(900)), (s(420), s(900))], fill=hexc('#4fb3ff'))
    line(d, [(380, 400), (420, 900), (660, 900), (700, 400)], '#ffffff', 10)
    text_block(img, ["Et si un jour, il n'y avait plus une goutte d'eau à boire ?"], t, 1090, '#ffffff', size=80)

def sc_ocean(img, d, t, D):
    bg(d, '#0e2a4a'); header(d, hexc('#9fd0ff'))
    k = ease((t - 0.3) / 0.6)
    drop(img, 540, 760, 200 * (0.6 + 0.4 * k), [(0.975, '#1f6fd0'), (0.025, '#7fe0ff')], t, 6)
    d = ImageDraw.Draw(img)
    ctext_at(d, "97,5 % salée", 540, 720, 52, '#ffffff', FB, ease((t - 1.2) / 0.4))
    text_block(img, ["Imaginez toute l'eau de la Terre dans une goutte géante.",
                     ("Presque tout est salé : imbuvable.", 1.8)], t, 1060, '#ffffff', size=70)

def sc_fresh(img, d, t, D):
    bg(d, '#1d4a3a'); header(d, hexc('#a8f0d0'))
    k = ease((t - 0.5) / 0.8)
    drop(img, 540, 760, 200, [(0.31, '#4fb3ff'), (0.69 * k, '#e8f6ff')], t, 4)
    d = ImageDraw.Draw(img)
    ctext_at(d, "glace", 540, 520, 52, '#2a5a7a', FB, ease((t - 1.3) / 0.4))
    text_block(img, ["Il reste 2,5 % d'eau douce.",
                     ("Et les deux tiers sont gelés dans les glaciers.", 1.5)], t, 1060, '#ffffff', size=70)

def sc_rivers(img, d, t, D):
    bg(d, '#4a3a1a'); header(d, hexc('#ffe0a8'))
    drop(img, 540, 760, 200, [(0.30, '#8a6a46'), (0.012, '#4fb3ff'), (0.688, '#e8f6ff')], t, 2)
    d = ImageDraw.Draw(img)
    k = ease((t - 1.2) / 0.4)
    ctext_at(d, "sous terre", 540, 860, 46, '#ffffff', FB, k)
    if k > 0:
        line(d, [(720, 772), (850, 772)], '#7fe0ff', 8)
        ctext_at(d, "lacs et", 930, 680, 40, '#7fe0ff', FB, k)
        ctext_at(d, "rivières", 930, 715, 40, '#7fe0ff', FB, k)
    text_block(img, ["Le reste est surtout caché sous terre.",
                     ("Lacs et rivières ? Une miette.", 1.6)], t, 1060, '#ffffff', size=72)

def sc_farm(img, d, t, D):
    bg(d, '#3e5a12'); header(d, hexc('#e0ffa8'))
    drop(img, 300, 640, 120, [(1.0, '#4fb3ff')], t, 3)
    d = ImageDraw.Draw(img)
    k = ease((t - 0.6) / 1.0)
    for i in range(6):
        x = 560 + i * 70
        hgt = 40 + 180 * k * (0.8 + 0.2 * math.sin(i))
        line(d, [(x, 900), (x + 6 * math.sin(t * 2 + i), 900 - hgt)], '#ffd36b', 12)
        circle(d, x + 6 * math.sin(t * 2 + i), 900 - hgt, 18 * k + 1, fill=hexc('#ffd36b'))
    line(d, [(520, 905), (1000, 905)], '#7a5a2a', 14)
    ctext_at(d, "70 %", 300, 820, 90, '#ffffff', FBK, ease((t - 0.3) / 0.4))
    text_block(img, ["Et 70 % de l'eau qu'on pompe sert… à faire pousser notre nourriture."], t, 1060, '#ffffff', size=70)

def sc_four(img, d, t, D):
    bg(d, '#5a2a12'); header(d, hexc('#ffc8a8'))
    ctext(d, "4 milliards", 330, 120, '#ffc8a8', FBK, ease((t - 0.2) / 0.4))
    for i in range(16):
        x = 190 + (i % 8) * 100
        y = 640 + (i // 8) * 150
        on = ease((t - 0.9 - i * 0.05) / 0.3)
        person(d, x, y, '#ffb070' if i < 8 else '#ffffff', 1.1)
        if i < 8 and on > 0:
            circle(d, x, y - 34 * 1.1, 26, outline=hexc('#ff4d3a', int(255 * on)), width=6)
    text_block(img, ["Déjà aujourd'hui, environ 4 milliards de personnes manquent gravement d'eau au moins un mois par an."], t, 1040, '#ffffff', size=64)

def sc_tap(img, d, t, D):
    bg(d, '#2a1a4a'); header(d, hexc('#d0b8ff'))
    for i in range(4):
        x = 255 + i * 190
        d.rounded_rectangle([s(x - 30), s(420), s(x + 60), s(460)], radius=s(12), fill=hexc('#c0c0d8'))
        d.rounded_rectangle([s(x - 20), s(440), s(x + 10), s(520)], radius=s(10), fill=hexc('#c0c0d8'))
        if i < 3:
            for j in range(3):
                yy = 540 + ((t * 300 + j * 110) % 330)
                circle(d, x - 5, yy, 14, fill=hexc('#4fb3ff'))
        else:
            yy = 540 + ((t * 120) % 120)
            circle(d, x - 5, 540, 10, fill=hexc('#9a7a5a'))
            big = ease((t - 1.2) / 0.4)
            if big > 0:
                line(d, [(x - 70, 700), (x + 60, 830)], '#ff4d5a', 18)
                line(d, [(x + 60, 700), (x - 70, 830)], '#ff4d5a', 18)
    ctext(d, "1 sur 4", 880, 70, '#ffffff', FBK, ease((t - 0.8) / 0.4))
    text_block(img, ["Et 1 personne sur 4 n'a pas d'eau potable vraiment sûre (OMS, 2025)."], t, 1080, '#ffffff', size=68)

def sc_boom(img, d, t, D):
    bg(d, '#4a0e0e'); header(d, hexc('#ffb0a0'))
    # barrage qui se vide puis remonte un peu
    lvl = 0.9 - 0.75 * ease((t - 0.2) / 1.6) + 0.25 * ease((t - 3.0) / 1.2)
    d.rounded_rectangle([s(200), s(380), s(880), s(900)], radius=s(30), outline=hexc('#ffb0a0'), width=s(10))
    ytop = 890 - 500 * lvl
    d.rectangle([s(210), s(ytop), s(870), s(890)], fill=hexc('#4fb3ff'))
    ctext_at(d, "JOUR ZÉRO", 540, 560, 80, '#ffffff', FBK, ease((t - 1.4) / 0.3) * (1 - ease((t - 3.0) / 0.4)))
    if t > 3.0:
        for i in range(6):
            x = 260 + i * 110
            y = 300 + ((t * 400 + i * 70) % 90)
            line(d, [(x, y), (x - 8, y + 30)], '#a8dcff', 6)
    text_block(img, ["Le Cap, 2018 : 4 millions d'habitants, trois ans de sécheresse… les robinets allaient être coupés.",
                     ("Sauvés de justesse : 50 litres par jour chacun, et enfin un peu de pluie.", 2.6)], t, 1010, '#ffffff', size=58)

def sc_joke(img, d, t, D):
    bg(d, '#f2ead8'); header(d, hexc('#6a5a3a'))
    # chasse d'eau
    d.rounded_rectangle([s(400), s(380), s(680), s(560)], radius=s(24), fill=hexc('#ffffff'), outline=hexc('#6a5a3a'), width=s(8))
    d.rounded_rectangle([s(380), s(600), s(700), s(700)], radius=s(40), fill=hexc('#ffffff'), outline=hexc('#6a5a3a'), width=s(8))
    d.rounded_rectangle([s(440), s(700), s(640), s(900)], radius=s(30), fill=hexc('#ffffff'), outline=hexc('#6a5a3a'), width=s(8))
    k = ease((t - 0.8) / 0.4)
    d.rounded_rectangle([s(600), s(400), s(660), s(430)], radius=s(8), fill=hexc('#6a5a3a'))
    if k > 0:
        d.rounded_rectangle([s(720), s(330), s(960), s(450)], radius=s(20), fill=hexc('#ff4d5a', int(255 * k)))
        ctext_at(d, "1×/jour", 840, 360, 48, '#ffffff', FBK, k)
    text_block(img, ["Là-bas, on ne tirait la chasse qu'une fois par jour.",
                     ("Votre colocataire, lui, s'entraîne depuis des années.", 1.8)], t, 1030, '#2b2010', size=66)

def sc_cycle(img, d, t, D):
    bg(d, '#0f3a4a'); header(d, hexc('#a8f0ff'))
    # mer, nuage, pluie, autour de la goutte
    drop(img, 540, 700, 130, [(1.0, '#4fb3ff')], t, 3)
    d = ImageDraw.Draw(img)
    a0 = t * 1.6
    for i, (lab, col) in enumerate((("mer", '#1f6fd0'), ("nuage", '#ffffff'), ("pluie", '#7fe0ff'))):
        a = a0 + i * 2 * math.pi / 3
        x, y = 540 + 330 * math.cos(a), 620 + 260 * math.sin(a)
        circle(d, x, y, 44, fill=hexc(col))
    d.arc([s(210), s(360), s(870), s(880)], 0, 360, fill=hexc('#ffffff', 90), width=s(4))
    text_block(img, ["Bonne nouvelle : l'eau ne disparaît pas.",
                     ("Elle tourne en boucle : mer, nuages, pluie… depuis des milliards d'années.", 1.4)], t, 1040, '#ffffff', size=64)

def sc_verdict(img, d, t, D):
    bg(d, '#0d0d14'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "RISQUE RÉEL", 330, 120, '#ffd36b', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "extinction : non", 520, 64, '#7fffb0', FB, ease((t - 0.9) / 0.4))
    text_block(img, ["Pour les scientifiques, la pénurie d'eau peut causer des crises, des famines, des conflits.",
                     ("Mais pas la fin de l'humanité. Le vrai problème : le partage.", 2.2)], t, 1010, '#ffffff', size=60)

sc_title = scene_title(["LA TERRE", "À SEC ?"], "Scénario d'extinction n°71", color='#0e5a8a')
sc_end = scene_end("Bref : on ne mourra pas de soif. Et vos impôts, eux, ne s'évaporeront pas.", color='#0e5a8a')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_ocean, 4.2), (sc_fresh, 4.2), (sc_rivers, 4.0),
    (sc_farm, 4.2), (sc_four, 4.6), (sc_tap, 4.0), (sc_boom, 5.2), (sc_joke, 4.4),
    (sc_cycle, 4.2), (sc_verdict, 4.6), (sc_end, 4.2),
]
