"""Épisode 73 — Mythe : la fin du monde du 6 juin 2006 (666).
Sources :
- Britannica, « number of the beast » : 666 vient de l'Apocalypse (Révélation 13:18), dernier livre de la Bible,
  écrit vers la fin du Ier siècle ; lecture la plus courante par la guématria (lettres = chiffres) : « Néron César »
  écrit en hébreu = 666 ; Néron a persécuté les chrétiens. La plus vieille copie connue (papyrus d'Oxyrhynque,
  IIIe-IVe siècle) donne 616. Recoupé par Wikipédia « Number of the beast » et « Papyrus 115 » (Ashmolean Museum,
  Oxford ; IIIe siècle ; 616).
- Fox News / Associated Press, 7 juin 2006 : le remake du film d'horreur « La Malédiction » (The Omen) sort exprès le
  mardi 6 juin 2006 ; 12,6 millions de dollars, le plus gros démarrage un mardi de l'histoire du cinéma selon Fox.
- NPR, 5 juin 2006 « Dodging a 'Baby of the Beast' Birthdate » : des futures mères voulaient éviter d'accoucher le
  6/6/06. Press Democrat (juin 2006) : peu de signes d'une vraie panique ; des religieux de tous bords disent que la
  date n'a aucune signification particulière ; marketing de studios, éditeurs et concerts.
"""
from engine import *

EPISODE = 73
BOOM_SCENE = 7
LEGENDE = """Épisode 73 : le 6 juin 2006, jour de la fin du monde ? 😈📅

Le 6/6/06 ressemblait à 666, le « nombre de la Bête » de l'Apocalypse. Résultat : des futures mamans voulaient éviter d'accoucher ce jour-là… et un film d'horreur est sorti exprès à cette date. Il ne s'est rien passé. Bonus : le plus vieux manuscrit connu de ce passage de la Bible donne 616 (Britannica).

On va tous disparaître… mais pas aujourd'hui.

#findumonde #apocalypse #mythe #666 #histoire #superstition #vulgarisation #science"""

RED = '#ff4d5a'

# ---------- petits dessins ----------
def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def calendar(d, cx, cy, top, big, bottom, sc=1.0, col=RED, alpha=255, tilt=0):
    """La page de calendrier, fil rouge de l'épisode."""
    w, h = 220 * sc, 270 * sc
    cy = cy + tilt
    d.rounded_rectangle([s(cx - w), s(cy - h), s(cx + w), s(cy + h)], radius=s(34 * sc), fill=hexc('#ffffff', alpha))
    d.rounded_rectangle([s(cx - w), s(cy - h), s(cx + w), s(cy - h + 120 * sc)], radius=s(34 * sc), fill=hexc(col, alpha))
    d.rectangle([s(cx - w), s(cy - h + 80 * sc), s(cx + w), s(cy - h + 120 * sc)], fill=hexc(col, alpha))
    for k in (-1, 1):
        d.rounded_rectangle([s(cx + k * 110 * sc - 14 * sc), s(cy - h - 40 * sc), s(cx + k * 110 * sc + 14 * sc), s(cy - h + 30 * sc)],
                            radius=s(10 * sc), fill=hexc('#3a3a46', alpha))
    a = alpha / 255
    ctext_at(d, top, cx, cy - h + 22 * sc, 64 * sc, '#ffffff', FBK, a)
    ctext_at(d, big, cx, cy - 110 * sc, 230 * sc, '#1a1a22', FBK, a)
    ctext_at(d, bottom, cx, cy + 150 * sc, 60 * sc, '#55556a', FB, a)

def book(d, cx, cy, t, col='#7a4a2a'):
    open_k = ease(t / 0.8)
    w = 300 * open_k + 40
    d.rounded_rectangle([s(cx - w - 20), s(cy - 200), s(cx + w + 20), s(cy + 220)], radius=s(24), fill=hexc(col))
    d.rounded_rectangle([s(cx - w), s(cy - 180), s(cx - 6), s(cy + 200)], radius=s(14), fill=hexc('#f6ecd4'))
    d.rounded_rectangle([s(cx + 6), s(cy - 180), s(cx + w), s(cy + 200)], radius=s(14), fill=hexc('#f6ecd4'))
    if open_k > 0.7:
        for i in range(7):
            ww = 200 - (i % 3) * 30
            line(d, [(cx - 40 - ww, cy - 140 + i * 45), (cx - 40, cy - 140 + i * 45)], '#c8b89a', 8)
            if i not in (2, 3, 4):
                line(d, [(cx + 40, cy - 140 + i * 45), (cx + 40 + ww, cy - 140 + i * 45)], '#c8b89a', 8)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#1a1030'); header(d, hexc('#d8c0ff'))
    sw = 12 * math.sin(t * 2.5)
    calendar(d, 540, 650, "JUIN", "6", "2006", sc=1.0, tilt=sw)
    g = ease((t - 1.2) / 0.6)
    if g > 0:
        for k in (-1, 1):
            d.polygon([(s(540 + k * 150), s(380 + sw)), (s(540 + k * 230), s(300 + sw)), (s(540 + k * 200), s(400 + sw))], fill=hexc(RED, int(255 * g)))
    text_block(img, ["Et si une simple date annonçait la fin du monde ?"], t, 1090, '#ffffff', size=80)

def sc_date(img, d, t, D):
    bg(d, '#0f3a4a'); header(d, hexc('#a8e0f0'))
    k = ease((t - 0.3) / 0.6)
    ctext(d, "06/06/06", 420, 150, '#ffffff', FBK, k)
    m = ease((t - 1.6) / 0.6)
    if m > 0:
        line(d, [(540, 620), (540, 620 + 70 * m)], '#ffd36b', 12)
        d.polygon([(s(505), s(620 + 70 * m)), (s(575), s(620 + 70 * m)), (s(540), s(660 + 70 * m))], fill=hexc('#ffd36b', int(255 * m)))
        ctext(d, "666", 760, 170, RED, FBK, m)
    text_block(img, ["Le 6 juin 2006 s'écrivait 6/6/06.", ("Lu un peu vite : 666.", 1.6)], t, 1080, '#ffffff', size=72)

def sc_bible(img, d, t, D):
    bg(d, '#3a2410'); header(d, hexc('#ffe0b0'))
    book(d, 540, 640, t)
    k = ease((t - 1.0) / 0.5)
    ctext_at(d, "666", 680, 590, 110, RED, FBK, k)
    text_block(img, ["666, c'est le « nombre de la Bête », dans l'Apocalypse, le dernier livre de la Bible."], t, 1070, '#ffffff', size=68)

def sc_nero(img, d, t, D):
    bg(d, '#4a3a0a'); header(d, hexc('#fff0a8'))
    # pièce de monnaie avec une couronne de laurier
    r = 190 + 6 * math.sin(t * 3)
    circle(d, 540, 560, r, fill=hexc('#e8c050'))
    circle(d, 540, 560, r - 28, outline=hexc('#b08a20'), width=10)
    for side in (-1, 1):
        for i in range(5):
            a = math.pi / 2 + side * (0.5 + i * 0.32)
            x, y = 540 + 110 * math.cos(a), 580 - 110 * math.sin(a) * -1
            d.ellipse([s(x - 22), s(y - 12), s(x + 22), s(y + 12)], fill=hexc('#6a8a20'))
    ctext_at(d, "NÉRON", 540, 520, 70, '#5a4010', FBK, 1)
    # lettres -> chiffres
    vals = ["50", "200", "6", "50", "100", "60", "200"]
    for i, v in enumerate(vals):
        kk = ease((t - 1.0 - i * 0.18) / 0.3)
        ctext_at(d, v, 150 + i * 130, 820, 50, '#ffffff', FB, kk)
    z = ease((t - 2.6) / 0.4)
    ctext_at(d, "= 666", 540, 900, 60, '#ffd36b', FBK, z)
    text_block(img, ["Pour beaucoup d'historiens, c'est un code : en hébreu, les lettres de « Néron César » valent 666."], t, 1030, '#ffffff', size=62)

def sc_616(img, d, t, D):
    bg(d, '#5a4a30'); header(d, hexc('#fff0d0'))
    # vieux papyrus abîmé
    pts = [(260, 380), (500, 350), (820, 390), (800, 620), (840, 900), (560, 930), (250, 890), (290, 640)]
    d.polygon([(s(x), s(y)) for x, y in pts], fill=hexc('#e8d4a0'))
    for i in range(8):
        line(d, [(320, 440 + i * 60), (760 - (i % 3) * 50, 440 + i * 60)], '#b89a60', 7)
    k = ease((t - 0.9) / 0.5)
    d.rounded_rectangle([s(380), s(560), s(700), s(730)], radius=s(20), fill=hexc('#e8d4a0', int(255 * k)))
    ctext_at(d, "616", 540, 570, 130, '#3a2a10', FBK, k)
    q = ease((t - 2.0) / 0.4)
    ctext_at(d, "?!", 800, 360, 90, RED, FBK, q)
    text_block(img, ["Petit détail : la plus vieille copie connue de ce passage donne… 616."], t, 1070, '#ffffff', size=68)

def sc_mothers(img, d, t, D):
    bg(d, '#2a4a7a'); header(d, hexc('#c0d8ff'))
    # berceau
    sway = 0.12 * math.sin(t * 2.4)
    cx, cy = 540, 660
    d.chord([s(cx - 230), s(cy - 180), s(cx + 230), s(cy + 180)], 0, 180, fill=hexc('#ffd0e0'))
    circle(d, cx - 60, cy - 10 + 20 * sway, 60, fill=hexc('#ffe8d0'))
    line(d, [(cx - 200, cy + 175), (cx - 230 + 40 * sway, cy + 250)], '#ffd0e0', 14)
    line(d, [(cx + 200, cy + 175), (cx + 230 + 40 * sway, cy + 250)], '#ffd0e0', 14)
    k = ease((t - 1.0) / 0.4)
    calendar(d, 840, 420, "JUIN", "6", "2006", sc=0.4, alpha=int(255 * k))
    if k > 0.5:
        line(d, [(760, 330), (920, 520)], RED, 14); line(d, [(920, 330), (760, 520)], RED, 14)
    text_block(img, ["En 2006, des futures mamans ont même voulu éviter d'accoucher ce jour-là."], t, 1070, '#ffffff', size=68)

def sc_boom(img, d, t, D):
    bg(d, '#200008'); header(d, hexc('#ffb0b8'))
    n = 3 - int(t / 0.6)
    if n > 0:
        ctext(d, str(n), 470, 260, '#ffffff', FBK, 1)
        txt = ["Minuit approche…"]
    else:
        k = ease((t - 1.8) / 0.3)
        pulse = 1 + 0.06 * math.sin(t * 12)
        circle(d, 540, 640, 330 * k * pulse, fill=hexc(RED, int(200 * k)))
        calendar(d, 540, 660, "JUIN", "6", "2006", sc=0.8 * k + 0.01)
        txt = ["Minuit approche…", ("6 juin 2006. On y est.", 1.8)]
    text_block(img, txt, t, 1110, '#ffffff', size=76)

def sc_nothing(img, d, t, D):
    bg(d, '#0d0d14'); header(d, hexc('#9a9aa8'))
    # pellicule de cinéma
    d.rounded_rectangle([s(180), s(420), s(900), s(760)], radius=s(20), fill=hexc('#2a2a36'))
    off = (t * 120) % 90
    for i in range(10):
        x = 160 + i * 90 - off
        if 190 < x < 870:
            d.rounded_rectangle([s(x), s(440), s(x + 40), s(470)], radius=s(6), fill=hexc('#0d0d14'))
            d.rounded_rectangle([s(x), s(710), s(x + 40), s(740)], radius=s(6), fill=hexc('#0d0d14'))
    k = ease((t - 0.8) / 0.4)
    ctext_at(d, "12,6 M$", 540, 520, 120, '#ffd36b', FBK, k)
    text_block(img, ["Et… rien. La seule chose sortie ce jour-là : un film d'horreur sur le diable, lancé exprès à cette date.",
                     ("Un record de recettes. Le vrai démon, c'était le marketing.", 2.6)], t, 1000, '#ffffff', size=58)

def sc_joke(img, d, t, D):
    bg(d, '#f2e6d0'); header(d, hexc('#6a5a3a'))
    days = ["LUN", "MAR"]
    for i, dd in enumerate(days):
        x = 330 + i * 420
        k = ease((t - 0.3 - i * 0.4) / 0.4)
        d.rounded_rectangle([s(x - 150), s(420), s(x + 150), s(820)], radius=s(30), fill=hexc('#ffffff', int(255 * k)), outline=hexc('#6a5a3a', int(255 * k)), width=s(8))
        ctext_at(d, dd, x, 470, 80, '#6a5a3a', FBK, k)
    # cornes sur lundi
    g = ease((t - 1.8) / 0.4)
    if g > 0:
        for k2 in (-1, 1):
            d.polygon([(s(330 + k2 * 90), s(430)), (s(330 + k2 * 140), s(330 - 10 * math.sin(t * 5))), (s(330 + k2 * 40), s(430))], fill=hexc(RED, int(255 * g)))
    ctext_at(d, "6/6/06", 750, 620, 70, '#6a5a3a', FB, ease((t - 0.8) / 0.4))
    text_block(img, ["Le 6/6/06 tombait un mardi.", ("Tout le monde sait que le vrai diable… c'est le lundi matin.", 1.6)], t, 1040, '#2b2010', size=66)

def sc_logic(img, d, t, D):
    bg(d, '#12403a'); header(d, hexc('#a8f0d8'))
    # Terre qui tourne, indifférente
    circle(d, 540, 640, 230, fill=hexc('#2f7fd0'))
    for i in range(3):
        x = 540 + ((t * 80 + i * 170) % 520) - 260
        if abs(x - 540) < 200:
            d.ellipse([s(x - 60), s(560 + i * 50), s(x + 60), s(620 + i * 50)], fill=hexc('#5ac070'))
    k = ease((t - 1.0) / 0.4)
    calendar(d, 820, 400, "JUIN", "6", "06", sc=0.32, alpha=int(255 * k), tilt=6 * math.sin(t * 4))
    ctext_at(d, "?", 820, 520, 70, '#ffffff', FBK, k)
    text_block(img, ["Une date, c'est une invention humaine.", ("Et « 06 », c'est juste 2006 raccourci. L'univers, lui, ne lit pas nos calendriers.", 1.6)], t, 1040, '#ffffff', size=62)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "MYTHE", 360, 150, '#7fffb0', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "risque : zéro", 560, 64, '#ffd36b', FB, ease((t - 0.8) / 0.4))
    text_block(img, ["Aucun lien entre une date et la fin du monde. Même des religieux interrogés en 2006 disaient que ce jour n'avait rien de spécial."], t, 1000, '#ffffff', size=60)

sc_title = scene_title(["LE 6/6/06", "MAUDIT ?"], "Scénario d'extinction n°73", color='#7a1020')
sc_end = scene_end("Bref : la Bête n'est jamais venue. Les impôts, eux, passent tous les ans.", color='#7a1020')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_date, 4.0), (sc_bible, 4.2), (sc_nero, 5.0),
    (sc_616, 4.2), (sc_mothers, 4.2), (sc_boom, 3.4), (sc_nothing, 5.4), (sc_joke, 4.4),
    (sc_logic, 4.8), (sc_verdict, 4.6), (sc_end, 4.4),
]
