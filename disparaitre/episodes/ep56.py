"""Épisode 56 — Mythe : la fin du monde de Harold Camping (21 mai 2011).
Sources :
- Live Science (S. Pappas, « No Rapture, No Judgment: May 21 Doomsday Prediction Fails ») : Camping, président
  de Family Radio (Oakland, Californie) ; « interprétation mathématique de la Bible » ; séismes censés secouer
  le globe le 21 mai ; fin de l'univers prévue le 21 octobre 2011 ; prédiction ratée déjà en 1994.
- NPR (23/05/2011, « Doomsday Believers Cope With An Intact World ») : des fidèles ont quitté leur travail et
  donné leurs économies ; caravanes et panneaux publicitaires ; Camping « flabbergasted » (sidéré) ; déjà en 1994.
- Christian Post / Charisma News (2011) : des millions de dollars dépensés en publicité.
- CBS Sacramento (2011) : la prédiction reportée à octobre.
- ABC News (mars 2012) : Camping admet que sa prédiction était « une erreur ».
- UPI, Washington Times, KQED, Religion News (décembre 2013) : mort à 92 ans.
Choix prudents : pas de nombre exact de panneaux ni de montant précis (« des millions de dollars ») ; pas
d'heure précise pour le séisme annoncé ; pas de chiffre sur le nombre de « sauvés ».
"""
from engine import *

EPISODE = 56
BOOM_SCENE = 6
LEGENDE = """Épisode 56 : la fin du monde du 21 mai 2011 📅📻

En 2011, l'animateur de radio chrétienne Harold Camping annonce le Jugement dernier pour le 21 mai, calculé à partir de la Bible. Sa radio dépense des millions de dollars en panneaux publicitaires, des fidèles donnent leurs économies… et il ne se passe rien. Ni le 21 mai, ni le 21 octobre. En 2012, il reconnaît son erreur (ABC News).

On va tous disparaître… mais pas aujourd'hui.

#findumonde #mythe #apocalypse #haroldcamping #histoire #espritcritique #vulgarisation #science"""

# ---------- fil rouge : la page de calendrier ----------
def calendar(d, cx, cy, w, day, month, col='#ffffff', top='#e23b3b', a=255, angle_shake=0.0, cross=0.0):
    h = w * 1.1
    x0, y0 = cx - w / 2 + angle_shake, cy - h / 2
    d.rounded_rectangle([s(x0), s(y0), s(x0 + w), s(y0 + h)], radius=s(w * 0.08), fill=hexc(col, a))
    d.rounded_rectangle([s(x0), s(y0), s(x0 + w), s(y0 + h * 0.26)], radius=s(w * 0.08), fill=hexc(top, a))
    d.rectangle([s(x0), s(y0 + h * 0.15), s(x0 + w), s(y0 + h * 0.26)], fill=hexc(top, a))
    for rx in (0.28, 0.72):
        circle(d, x0 + w * rx, y0, w * 0.045, fill=hexc('#555555', a))
    fm = font(FBK, int(w * 0.16)); tw = fm.getlength(month) / S
    d.text((s(cx + angle_shake - tw / 2), s(y0 + h * 0.04)), month, font=fm, fill=hexc('#ffffff', a))
    fd = font(FBK, int(w * 0.46)); tw = fd.getlength(day) / S
    d.text((s(cx + angle_shake - tw / 2), s(y0 + h * 0.30)), day, font=fd, fill=hexc('#222222', a))
    if cross > 0:
        k = min(1, cross * 2)
        line(d, [(x0 - 20, y0 - 10), (x0 - 20 + (w + 40) * k, y0 - 10 + (h + 20) * k)], '#ff3b4d', w * 0.07)
        if cross > 0.5:
            k2 = min(1, (cross - 0.5) * 2)
            line(d, [(x0 + w + 20, y0 - 10), (x0 + w + 20 - (w + 40) * k2, y0 - 10 + (h + 20) * k2)], '#ff3b4d', w * 0.07)

def billboard(d, cx, cy, w, col, a=255):
    h = w * 0.55
    for px in (-0.3, 0.3):
        d.rectangle([s(cx + px * w - 10), s(cy + h / 2), s(cx + px * w + 10), s(cy + h / 2 + 140)], fill=hexc('#6b5b4b', a))
    d.rounded_rectangle([s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)], radius=s(14), fill=hexc(col, a))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#1c2b3a'); header(d, hexc('#9fd0ff'))
    billboard(d, 540, 560, 720, '#f6efe0')
    k = ease((t - 0.5) / 0.6)
    calendar(d, 540, 560 - 40 * (1 - k), 280, "21", "MAI", a=int(255 * k))
    text_block(img, ["Et si la fin du monde avait une date… affichée sur un panneau publicitaire ?"], t, 1070, '#ffffff', size=74)

def sc_radio(img, d, t, D):
    bg(d, '#3a2a14'); header(d, hexc('#ffd79a'))
    d.rounded_rectangle([s(330), s(560), s(750), s(860)], radius=s(40), fill=hexc('#c9813a'))
    circle(d, 450, 710, 80, fill=hexc('#5a3a1a'))
    for i in range(3):
        d.rounded_rectangle([s(580), s(640 + i * 50), s(700), s(665 + i * 50)], radius=s(10), fill=hexc('#5a3a1a'))
    line(d, [(640, 560), (720, 470)], '#c9813a', 10)
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1
        r = 50 + ph * 150
        d.arc([s(720 - r), s(470 - r), s(720 + r), s(470 + r)], 200, 340, fill=hexc('#ffd79a', int(255 * (1 - ph))), width=s(8))
    text_block(img, ["Harold Camping anime une radio chrétienne en Californie (Family Radio).",
                     ("Il fait des calculs… à partir de la Bible.", 1.6)], t, 1030, '#ffffff', size=64)

def sc_date(img, d, t, D):
    bg(d, '#14324a'); header(d, hexc('#a8dcff'))
    flip = int(min(6, t * 4))
    days = ["3", "9", "14", "17", "19", "20", "21"]
    calendar(d, 540, 620, 400, days[flip], "MAI")
    if flip == 6:
        k = ease((t - 1.6) / 0.4)
        circle(d, 540, 680, 175 * k, outline=hexc('#ff3b4d'), width=s(10))
    text_block(img, ["Son résultat : le 21 mai 2011, ce sera le Jugement dernier."], t, 1080, '#ffffff', size=74)

def sc_ads(img, d, t, D):
    bg(d, '#3b1f45'); header(d, hexc('#f0b8ff'))
    for i, (x, y) in enumerate([(260, 470), (800, 470), (540, 720)]):
        k = ease((t - 0.2 - i * 0.4) / 0.4)
        if k <= 0: continue
        billboard(d, x, y, 380, '#f6efe0', a=int(255 * k))
        calendar(d, x, y, 130, "21", "MAI", a=int(255 * k))
    text_block(img, ["Sa radio dépense des millions de dollars :",
                     ("panneaux publicitaires, convois de véhicules, affiches…", 1.4)], t, 1080, '#ffffff', size=64)

def sc_savings(img, d, t, D):
    bg(d, '#123b2a'); header(d, hexc('#a8f0c0'))
    d.ellipse([s(360), s(480), s(720), s(780)], fill=hexc('#ff9fc0'))
    circle(d, 400, 600, 50, fill=hexc('#ff9fc0'))
    for lx in (430, 650):
        d.rounded_rectangle([s(lx - 25), s(740), s(lx + 25), s(850)], radius=s(15), fill=hexc('#ff9fc0'))
    d.rounded_rectangle([s(500), s(470), s(580), s(490)], radius=s(8), fill=hexc('#7a3550'))
    for i in range(6):
        ph = (t * 0.7 + i / 6) % 1
        y = 470 - ph * 180; x = 540 + 30 * math.sin(i * 2 + t)
        circle(d, x, y, 34, fill=hexc('#f2c14e', int(255 * (1 - ph))))
    text_block(img, ["Certains fidèles y croient tellement…",
                     ("…qu'ils quittent leur travail et donnent leurs économies.", 1.4)], t, 1060, '#ffffff', size=64)

def sc_boom(img, d, t, D):
    bg(d, '#4a1010'); header(d, hexc('#ffb3b3'))
    k = ease((t - 0.4) / 1.5)
    shake = 14 * math.sin(t * 45) * k
    for i in range(5):
        x0 = 120 + i * 210
        pts = [(x0, 950), (x0 + 30 + shake, 880), (x0 - 20, 820), (x0 + 40, 760)]
        if k > i * 0.15: line(d, pts, '#ff6a4d', 10)
    calendar(d, 540, 560 + shake * 0.5, 380, "21", "MAI", angle_shake=shake)
    text_block(img, ["Le programme annoncé : un séisme géant secoue la planète…",
                     ("…les croyants montent au ciel. Puis la fin.", 1.8)], t, 1050, '#ffffff', size=64)

def sc_nothing(img, d, t, D):
    bg(d, '#2a3d4f'); header(d, hexc('#cfe6ff'))
    calendar(d, 540, 560, 380, "21", "MAI")
    x = -100 + (t / D) * 1300
    rot = t * 6
    circle(d, x, 880, 55, outline=hexc('#c9a36b'), width=s(8))
    for j in range(4):
        a = rot + j * math.pi / 2
        line(d, [(x, 880), (x + 50 * math.cos(a), 880 + 50 * math.sin(a))], '#c9a36b', 6)
    text_block(img, ["Le 21 mai arrive. Et… rien. Pas un seul tremblement.",
                     ("Camping se dit « sidéré ».", 1.8)], t, 1060, '#ffffff', size=68)

def sc_october(img, d, t, D):
    bg(d, '#4a3412'); header(d, hexc('#ffd79a'))
    k = ease((t - 0.3) / 0.5)
    calendar(d, 540, 590, 400, "21", "OCT", top='#e8862f', a=int(255 * k), cross=ease((t - 2.2) / 0.8))
    text_block(img, ["Nouvelle date : le 21 octobre 2011.",
                     ("Toujours rien.", 1.8)], t, 1090, '#ffffff', size=76)

def sc_joke(img, d, t, D):
    bg(d, '#f6e7c8'); header(d, hexc('#8a5a3c'))
    sh = 10 * math.sin(t * 40) if int(t * 2) % 2 == 0 else 0
    cx, cy = 540 + sh, 640
    circle(d, cx - 120, cy - 190, 60, fill=hexc('#c0392b'))
    circle(d, cx + 120, cy - 190, 60, fill=hexc('#c0392b'))
    circle(d, cx, cy, 220, fill=hexc('#c0392b'))
    circle(d, cx, cy, 180, fill=hexc('#fffaf0'))
    line(d, [(cx, cy), (cx, cy - 130)], '#2b1a10', 14)
    line(d, [(cx, cy), (cx + 90, cy + 40)], '#2b1a10', 14)
    line(d, [(cx - 140, cy + 200), (cx - 180, cy + 260)], '#c0392b', 18)
    line(d, [(cx + 140, cy + 200), (cx + 180, cy + 260)], '#c0392b', 18)
    text_block(img, ["Même votre réveil est plus fiable :",
                     ("lui, sa catastrophe arrive vraiment. Chaque lundi.", 1.6)], t, 1040, '#2b1a10', size=68)

def sc_admit(img, d, t, D):
    bg(d, '#1b2a4a'); header(d, hexc('#9fc2ff'))
    for i, (day, mon, top) in enumerate([("94", "1994", '#7f8c8d'), ("21", "MAI", '#e23b3b'), ("21", "OCT", '#e8862f')]):
        k = ease((t - 0.2 - i * 0.4) / 0.4)
        if k <= 0: continue
        calendar(d, 230 + i * 310, 620, 240, day, mon, top=top, a=int(255 * k), cross=ease((t - 1.6 - i * 0.3) / 0.5))
    text_block(img, ["Il avait déjà raté une fin du monde en 1994.",
                     ("En 2012, il reconnaît son erreur. Il meurt en 2013, à 92 ans.", 1.8)], t, 1030, '#ffffff', size=62)

def sc_science(img, d, t, D):
    bg(d, '#12301f'); header(d, hexc('#a8f0c0'))
    k = ease((t - 0.2) / 0.5)
    n = int(100 * ease(t / 1.4))
    ctext(d, f"{n} %", 470, 210, '#a8f0c0', FBK, k)
    ctext(d, "des dates de fin du monde annoncées ont raté", 740, 40, '#a8f0c0', FM, k)
    text_block(img, ["Pour les scientifiques, aucun calcul tiré d'un livre ancien ne peut dater la fin du monde.",
                     ("Ce n'est pas une prédiction : c'est un mythe.", 2.2)], t, 1030, '#ffffff', size=58)

sc_title = scene_title(["LE 21 MAI", "2011"], "Mythe à démonter · n°56", color='#8a1f2b')
sc_end = scene_end("Bref : la fin du monde n'a pas de date. Vos impôts, eux, en ont une. Chaque année.", color='#8a1f2b')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_radio, 4.6), (sc_date, 3.8), (sc_ads, 4.4),
    (sc_savings, 4.2), (sc_boom, 4.4), (sc_nothing, 4.4), (sc_october, 3.8), (sc_joke, 4.2),
    (sc_admit, 4.8), (sc_science, 5.2), (sc_end, 4.8),
]
