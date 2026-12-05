"""Épisode 69 — Les sols agricoles qui s'épuisent (érosion).
Sources :
- FAO / ONU Info (« Soil erosion must be stopped 'to save our future' », déc. 2019) : le sol fournit environ
  95 % de notre nourriture ; il faut jusqu'à 1 000 ans pour former 1 cm de sol, qu'une seule grosse pluie
  peut emporter si le sol n'est pas protégé ; les mauvaises pratiques peuvent accélérer l'érosion jusqu'à 1 000 fois.
- FAO, Status of the World's Soil Resources (communiqué du 4/12/2015) : 33 % des terres sont moyennement
  à fortement dégradées ; l'érosion emporte 25 à 40 milliards de tonnes de sol par an.
- Evans et al., Environmental Research Letters (2020), Université de Lancaster : 255 sites dans 38 pays ;
  plus de 90 % des sols cultivés de façon classique s'amincissent ; 16 % ont une durée de vie de moins de
  100 ans ; avec des mesures de conservation (couverts végétaux, terrasses, reboisement) seuls 7 % sont
  sous 100 ans et certains s'épaississent.
- Our World in Data (H. Ritchie, « Soil lifespans ») et Farmers Weekly : l'affirmation « il ne reste que
  60 récoltes » n'a pas de base scientifique ; plus de 90 % des sols classiques durent plus de 60 ans.
- National Weather Service (Dodge City) / PBS American Experience : « Black Sunday », 14 avril 1935,
  Dust Bowl : sécheresse + labours profonds, un nuage de poussière plonge les Grandes Plaines dans le noir.
- FAO : Journée mondiale des sols le 5 décembre.
"""
from engine import *

EPISODE = 69
BOOM_SCENE = 6
LEGENDE = """Épisode 69 : les sols qui s'épuisent 🌱🟫

Il faut jusqu'à 1 000 ans pour fabriquer 1 cm de sol… et une seule grosse pluie peut l'emporter (FAO). Un tiers des terres du monde sont déjà abîmées. Mais le fameux « il ne reste que 60 récoltes » est faux : couvrir les sols, faire des terrasses ou planter des arbres les fait durer bien plus longtemps. Pile pour la Journée mondiale des sols, le 5 décembre.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #apocalypse #science #agriculture #sol #environnement #vulgarisation #scienceenfrançais"""

# ---------- petits dessins ----------
def soil(d, cx, top, w, top_h, t, plant=True, top_col='#6b4226', grain_k=1.0):
    """Coupe de sol : terre fertile (top_h px) / sous-sol / roche. Le fil rouge de l'épisode."""
    x0, x1 = cx - w / 2, cx + w / 2
    bottom = 950
    d.rounded_rectangle([s(x0), s(top), s(x1), s(bottom)], radius=s(26), fill=hexc('#8c8c96'))
    sub_top = top + top_h
    d.rectangle([s(x0), s(sub_top), s(x1), s(sub_top + 110)], fill=hexc('#c08a52'))
    for i in range(7):
        rx = x0 + 50 + i * (w - 100) / 6
        circle(d, rx, bottom - 70 + 18 * math.sin(i * 2.1), 26, fill=hexc('#6f6f78'))
    if top_h > 0:
        d.rounded_rectangle([s(x0), s(top), s(x1), s(sub_top + 2)], radius=s(26), fill=hexc(top_col))
        d.rectangle([s(x0), s(top + 26), s(x1), s(sub_top + 2)], fill=hexc(top_col))
        random.seed(3)
        for _ in range(int(26 * grain_k)):
            gx = random.uniform(x0 + 20, x1 - 20); gy = random.uniform(top + 15, sub_top - 10)
            if gy < sub_top - 5:
                circle(d, gx, gy, random.uniform(5, 10), fill=hexc('#3e2614'))
    if plant:
        for px in (cx - w * 0.28, cx, cx + w * 0.28):
            sw = 6 * math.sin(t * 2.5 + px)
            line(d, [(px, top), (px + sw, top - 110)], '#4caf50', 10)
            d.ellipse([s(px + sw - 50), s(top - 110), s(px + sw), s(top - 80)], fill=hexc('#66d16c'))
            d.ellipse([s(px + sw), s(top - 85), s(px + sw + 50), s(top - 55)], fill=hexc('#66d16c'))
            if top_h > 0:
                for r in (-1, 0, 1):
                    line(d, [(px, top), (px + r * 25, top + min(top_h - 10, 70))], '#e8d9b0', 4)

def drop(d, x, y, col='#7fc8ff'):
    d.polygon([(s(x), s(y - 26)), (s(x - 12), s(y)), (s(x + 12), s(y))], fill=hexc(col))
    circle(d, x, y + 2, 12, fill=hexc(col))

def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * alpha)))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#2b1a10'); header(d, hexc('#e8c39e'))
    shrink = 120 * ease((t - 1.0) / 1.6)
    soil(d, 540, 520 + shrink, 640, 160 - shrink, t, plant=True)
    text_block(img, ["Et si la fin du monde, c'était… de la terre qui s'en va ?"], t, 1090, '#ffffff', size=80)

def sc_food(img, d, t, D):
    bg(d, '#1e3b22'); header(d, hexc('#b8f0b0'))
    k = ease((t - 0.2) / 0.5)
    ctext(d, "95 %", 330, 200, '#b8f0b0', FBK, k)
    items = [('#ff6b5a', 300), ('#ffd36b', 440), ('#9ad86a', 580), ('#ffa24c', 720)]
    for i, (c, x) in enumerate(items):
        kk = ease((t - 0.5 - i * 0.25) / 0.3)
        if kk > 0:
            y = 720 + 12 * math.sin(t * 3 + i)
            circle(d, x + 30, y, 55 * kk, fill=hexc(c))
            line(d, [(x + 30, y - 55 * kk), (x + 40, y - 80 * kk)], '#3e2614', 8)
    text_block(img, ["Environ 95 % de ce qu'on mange pousse grâce au sol.",
                     ("Pas au supermarché. Au sol.", 1.6)], t, 1030, '#ffffff', size=70)

def sc_slow(img, d, t, D):
    bg(d, '#3b2a4a'); header(d, hexc('#e0c8ff'))
    grow = 70 * ease(t / D)
    soil(d, 470, 560 - grow, 520, 60 + grow, t, plant=False)
    # règle
    d.rounded_rectangle([s(790), s(420), s(870), s(940)], radius=s(10), fill=hexc('#ffe9a8'))
    for i in range(14):
        yy = 440 + i * 35
        line(d, [(790, yy), (820 if i % 2 else 840, yy)], '#7a5a1a', 4)
    ctext_at(d, "1 cm", 830, 340, 50, '#ffe9a8')
    text_block(img, ["Le sol se fabrique très lentement : jusqu'à 1 000 ans pour un seul centimètre."], t, 1060, '#ffffff', size=68)

random.seed(11)
RAIN = [(random.uniform(250, 830), random.uniform(0, 1)) for _ in range(40)]
def sc_rain(img, d, t, D):
    bg(d, '#16324a'); header(d, hexc('#a8d8ff'))
    loss = 90 * ease((t - 0.8) / 2.2)
    soil(d, 540, 620 + loss, 640, 130 - loss, t, plant=False, top_col='#7a4a2a')
    for (x, ph) in RAIN:
        y = 300 + ((t * 1.4 + ph) % 1) * (600 + loss)
        drop(d, x, y)
    # terre qui part sur le côté
    for i in range(10):
        k = ((t * 0.8 + i / 10) % 1)
        circle(d, 860 + 160 * k, 640 + loss + 220 * k * k, 14, fill=hexc('#7a4a2a', int(255 * (1 - k))))
    text_block(img, ["Mais quand la terre est nue (labourée, sans plantes), une grosse pluie peut l'emporter d'un coup."], t, 1060, '#ffffff', size=64)

def sc_third(img, d, t, D):
    bg(d, '#4a3a12'); header(d, hexc('#ffe39a'))
    cx, cy, r = 540, 620, 260
    circle(d, cx, cy, r, fill=hexc('#7fb86a'))
    k = ease((t - 0.4) / 0.9)
    if k > 0:
        d.pieslice([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], -90, -90 + 120 * k, fill=hexc('#a8703c'))
    ctext(d, "1/3", 560, 110, '#ffffff', FBK, ease((t - 1.2) / 0.3))
    text_block(img, ["Résultat : environ un tiers des terres du monde sont déjà abîmées."], t, 1060, '#ffffff', size=70)

def sc_boom(img, d, t, D):
    k = ease((t - 1.0) / 3.0)
    base = (int(0xe8 - 0x70 * k), int(0xc8 - 0x70 * k), int(0x8a - 0x50 * k))
    d.rectangle([0, 0, W * S, H * S], fill=base + (255,))
    header(d, hexc('#ffe0b8'))
    # champ + ferme
    d.rectangle([s(0), s(860), s(W), s(960)], fill=hexc('#8a6a3a'))
    d.rectangle([s(640), s(720), s(820), s(860)], fill=hexc('#7a2a1a'))
    d.polygon([(s(620), s(720)), (s(730), s(640)), (s(840), s(720))], fill=hexc('#4a1a10'))
    # mur de poussière qui avance (lentement, de gauche à droite)
    front = -250 + 1450 * max(0, (t - 0.3)) / 4.2
    if front > -200:
        d.rectangle([s(-50), s(380), s(max(-50, front)), s(960)], fill=hexc('#3a2414', 240))
        for i in range(6):
            yy = 430 + i * 88
            r = 95 + 20 * math.sin(i * 2.3)
            circle(d, front + 25 * math.sin(i * 1.7 + t * 4), yy, r, fill=hexc('#3a2414', 240))
        for j in range(8):
            px = front - 80 - j * 150
            if px > -150:
                circle(d, px, 380 + 15 * math.sin(j + t * 3), 90, fill=hexc('#3a2414', 240))
    text_block(img, ["14 avril 1935, aux États-Unis : après des années de labours et de sécheresse…",
                     ("…le vent soulève les champs. Un mur de poussière plonge la région dans le noir.", 1.7)],
               t, 1030, '#ffffff', size=60)

def sc_joke(img, d, t, D):
    bg(d, '#f2e6d8'); header(d, hexc('#8a5a3c'))
    d.rounded_rectangle([s(180), s(700), s(900), s(900)], radius=s(30), fill=hexc('#c94f4f'))
    for i in range(8):
        line(d, [(220 + i * 85, 700), (220 + i * 85, 900)], '#b03e3e', 6)
    # empreintes de pas boueuses qui apparaissent
    for i in range(5):
        kk = ease((t - 0.3 - i * 0.35) / 0.2)
        if kk > 0:
            x = 250 + i * 140; y = 800 + (25 if i % 2 else -25)
            d.ellipse([s(x - 30), s(y - 45), s(x + 30), s(y + 45)], fill=hexc('#5a3a20', int(255 * kk)))
    text_block(img, ["La seule terre qui ne disparaît jamais…",
                     ("…c'est celle que vos enfants ramènent sur le tapis.", 1.6)], t, 1030, '#2b1a10', size=70)

def sc_myth(img, d, t, D):
    bg(d, '#1a1a2e'); header(d, hexc('#c8c8ff'))
    k = ease((t - 0.2) / 0.4)
    d.rounded_rectangle([s(170), s(400), s(910), s(700)], radius=s(40), fill=hexc('#ffffff', int(255 * k)))
    d.polygon([(s(300), s(700)), (s(360), s(700)), (s(280), s(790))], fill=hexc('#ffffff', int(255 * k)))
    ctext(d, "« Plus que", 450, 70, '#1a1a2e', FB, k)
    ctext(d, "60 récoltes ! »", 550, 80, '#1a1a2e', FBK, k)
    kk = ease((t - 1.6) / 0.3)
    if kk > 0:
        line(d, [(200, 430), (200 + 680 * kk, 430 + 240 * kk)], '#ff4d5a', 18)
        line(d, [(880, 430), (880 - 680 * kk, 430 + 240 * kk)], '#ff4d5a', 18)
    text_block(img, ["On entend souvent qu'il ne reste que 60 récoltes.",
                     ("Les chercheurs ont vérifié : c'est faux.", 1.6)], t, 1060, '#ffffff', size=70)

def sc_study(img, d, t, D):
    bg(d, '#3a1418'); header(d, hexc('#ffb8bd'))
    for i in range(25):
        col, row = i % 5, i // 5
        x = 300 + col * 120; y = 380 + row * 110
        k = ease((t - 0.2 - i * 0.04) / 0.2)
        bad = i in (3, 12, 21, 7)
        c = '#ff5a6a' if (bad and t > 1.6) else '#e8c39e'
        if k > 0:
            d.rounded_rectangle([s(x - 45), s(y - 40), s(x + 45), s(y + 40)], radius=s(14), fill=hexc(c, int(255 * k)))
    text_block(img, ["Une étude de 2020 sur 255 sites : dans les champs cultivés de façon classique, 16 % pourraient perdre leur sol en moins de 100 ans."],
               t, 1010, '#ffffff', size=60)

def sc_fix(img, d, t, D):
    bg(d, '#123a30'); header(d, hexc('#a8f0d8'))
    grow = 40 * ease((t - 0.8) / 2.5)
    soil(d, 540, 600 - grow, 640, 90 + grow, t, plant=True, top_col='#5a3820')
    # petits arbres
    for x in (250, 830):
        kk = ease((t - 0.4) / 0.6)
        line(d, [(x, 600 - grow), (x, 600 - grow - 120 * kk)], '#6b4226', 14)
        circle(d, x, 600 - grow - 150 * kk, 70 * kk, fill=hexc('#3fae5a'))
    text_block(img, ["La bonne nouvelle : couvrir la terre de plantes, faire des terrasses ou planter des arbres la protège.",
                     ("Certains sols s'épaississent même !", 2.0)], t, 1030, '#ffffff', size=60)

def sc_verdict(img, d, t, D):
    bg(d, '#0d0d14'); stars(d, t); header(d, hexc('#9a9aa8'))
    k = ease((t - 0.2) / 0.4)
    ctext(d, "LENT", 430, 190, '#e8c39e', FBK, k)
    ctext(d, "mais réparable", 680, 60, '#a8f0d8', FB, ease((t - 0.9) / 0.4))
    text_block(img, ["Pas une fin du monde express. Un vrai problème, lent… qu'on sait déjà soigner."], t, 1060, '#ffffff', size=68)

sc_title = scene_title(["SOLS", "ÉPUISÉS"], "Scénario d'extinction n°69", color='#7a3e12')
sc_end = scene_end("Bref : le sol tiendra encore des siècles. Vos impôts aussi, hélas.", color='#7a3e12')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_food, 4.0), (sc_slow, 4.2), (sc_rain, 4.6),
    (sc_third, 3.8), (sc_boom, 4.8), (sc_joke, 4.4), (sc_myth, 4.2), (sc_study, 5.0),
    (sc_fix, 5.0), (sc_verdict, 4.0), (sc_end, 4.4),
]
