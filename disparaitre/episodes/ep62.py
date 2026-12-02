"""Épisode 62 — Le retour de la variole.
Sources :
- CDC, « History of Smallpox » : environ 3 malades sur 10 en mouraient ; la 33e Assemblée mondiale de la santé
  déclare le monde libéré de la variole le 8 mai 1980 ; dernier cas naturel : Ali Maow Maalin, cuisinier
  d'hôpital à Merca (Somalie), octobre 1977 ; seuls deux sites conservent officiellement le virus sous
  supervision de l'OMS : le CDC à Atlanta (États-Unis) et l'institut VECTOR à Koltsovo (Russie).
- OMS, page « Smallpox » : seule maladie infectieuse humaine éradiquée (1980) ; mortelle dans jusqu'à 30 % des
  cas ; dernier cas naturel en Somalie en 1977 ; stocks dans deux laboratoires (États-Unis, Russie) ;
  l'Assemblée avait décidé en 1996 de les détruire en 1999, conservation « temporaire » maintenue pour la
  recherche ; inspections tous les deux ans ; stock d'urgence de vaccins de l'OMS.
- Our World in Data, « Smallpox » (d'après D. A. Henderson) : environ 300 millions de morts au XXe siècle.
- CDC, communiqué du 8 juillet 2014 + NPR (8/07/2014) : fioles étiquetées « variola », semblant dater des
  années 1950, trouvées dans une partie inutilisée d'un local de stockage d'un labo de la FDA sur le campus
  des NIH à Bethesda (près de Washington) ; ADN de variole confirmé ; aucune exposition identifiée.
- Sénat, réponse ministérielle (2005) : loi du 2 juillet 1979 supprimant la primo-vaccination antivariolique
  en France ; loi du 30 mai 1984 supprimant totalement l'obligation.
- Science News / FDA : tecovirimat (TPOXX), premier médicament contre la variole approuvé par la FDA le
  13 juillet 2018.
Choix prudents : aucun détail technique sur le virus ou sa fabrication ; pas de chiffre de probabilité.
"""
from engine import *

EPISODE = 62
BOOM_SCENE = 7
LEGENDE = """Épisode 62 : et si la variole revenait ? 🧪❄️

La variole a tué environ 300 millions de personnes au XXe siècle, avant d'être déclarée éradiquée en 1980 (OMS). Mais le virus dort encore dans deux labos ultra-surveillés, aux États-Unis et en Russie… et en 2014, des fioles oubliées depuis les années 1950 ont été retrouvées dans un local de stockage près de Washington (CDC). Bonne nouvelle : vaccins en stock et médicament approuvé en 2018.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #variole #virus #santé #histoire #science #vulgarisation #OMS"""

# ---------- fil rouge : la fiole ----------
def vial(d, cx, cy, sc=1.0, liquid='#9be36b', glow=0.0, a=255, label=None, t=0.0):
    w, h = 70 * sc, 200 * sc
    if glow > 0:
        for r in range(1, 4):
            circle(d, cx, cy, (100 + 28 * r) * sc, outline=hexc(liquid, 255), width=max(2, 5 * sc * glow))
    # bouchon
    d.rounded_rectangle([s(cx - w * 0.62), s(cy - h / 2 - 44 * sc), s(cx + w * 0.62), s(cy - h / 2 + 6 * sc)],
                        radius=s(10 * sc), fill=hexc('#d94f4f', a))
    # verre
    d.rounded_rectangle([s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)], radius=s(w / 2),
                        fill=hexc('#e9f4f7', int(a * 0.35)), outline=hexc('#e9f4f7', a), width=s(max(3, 6 * sc)))
    lv = cy - h * 0.05 + 6 * sc * math.sin(t * 3)
    d.rounded_rectangle([s(cx - w / 2 + 7 * sc), s(lv), s(cx + w / 2 - 7 * sc), s(cy + h / 2 - 7 * sc)],
                        radius=s(w / 2 - 7 * sc), fill=hexc(liquid, a))
    if label:
        f = font(FB, int(30 * sc))
        d.rounded_rectangle([s(cx - w / 2 - 4), s(cy - h * 0.32), s(cx + w / 2 + 4), s(cy - h * 0.12)],
                            fill=hexc('#fff6d8', a))
        d.text((s(cx) - f.getlength(label) / 2, s(cy - h * 0.31)), label, font=f, fill=hexc('#5a3a10', a))

def person(d, cx, cy, col, sc=1.0):
    circle(d, cx, cy - 46 * sc, 26 * sc, fill=hexc(col))
    d.rounded_rectangle([s(cx - 34 * sc), s(cy - 14 * sc), s(cx + 34 * sc), s(cy + 70 * sc)], radius=s(26 * sc),
                        fill=hexc(col))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#0f1a14'); header(d, hexc('#b8f0a0'))
    vial(d, 540, 620 + 10 * math.sin(t * 2), 1.9, glow=0.6 + 0.4 * math.sin(t * 4), t=t)
    text_block(img, ["Et si une maladie disparue…", ("…revenait ?", 1.0)], t, 1100, '#ffffff', size=84)

def sc_killer(img, d, t, D):
    bg(d, '#3a1418'); header(d, hexc('#ffb3b3'))
    for i in range(10):
        x = 160 + (i % 5) * 190; y = 470 + (i // 5) * 230
        red = i in (1, 5, 8) and t > 0.9 + 0.35 * (i % 3)
        person(d, x, y, '#ff5a5a' if red else '#f2d7c4', 1.3)
    k = ease((t - 2.2) / 0.4)
    ctext(d, "3 malades sur 10", 860, 52, '#ffb3b3', FB, k)
    text_block(img, ["La variole : un virus terrible qui tuait environ 3 malades sur 10.",
                     ("Au 20e siècle : environ 300 millions de morts.", 1.8)], t, 1050, '#ffffff', size=64)

def sc_eradic(img, d, t, D):
    bg(d, '#0f3b5c'); header(d, hexc('#a8dcff'))
    circle(d, 540, 620, 250, fill=hexc('#2f86c4'))
    for (x, y, rx, ry) in ((450, 540, 90, 60), (620, 650, 110, 80), (500, 740, 60, 40)):
        d.ellipse([s(x - rx), s(y - ry), s(x + rx), s(y + ry)], fill=hexc('#5cc47a'))
    k = ease((t - 0.8) / 0.5)
    if k > 0:
        circle(d, 760, 420, 85 * k, fill=hexc('#ffffff'))
        line(d, [(720, 420), (750, 452), (805, 388)], '#2f9e57', 18 * k + 1)
    text_block(img, ["1980 : l'OMS déclare la variole éradiquée.",
                     ("La première maladie humaine vaincue. Champagne !", 1.6)], t, 1060, '#ffffff', size=68)

def sc_last(img, d, t, D):
    bg(d, '#5c3a12'); header(d, hexc('#ffd9a0'))
    d.rounded_rectangle([s(290), s(380), s(790), s(880)], radius=s(36), fill=hexc('#fff6e6'))
    d.rounded_rectangle([s(290), s(380), s(790), s(500)], radius=s(36), fill=hexc('#d94f4f'))
    d.rectangle([s(290), s(460), s(790), s(500)], fill=hexc('#d94f4f'))
    for x in (380, 700):
        d.rounded_rectangle([s(x - 14), s(340), s(x + 14), s(420)], radius=s(10), fill=hexc('#3a2a1a'))
    ctext(d, "OCT.", 405, 56, '#ffffff', FB)
    ctext(d, "1977", 560, 150, '#5c3a12', FBK, ease((t - 0.3) / 0.4))
    text_block(img, ["Le dernier cas naturel ? Un cuisinier en Somalie, en 1977.",
                     ("Il a guéri. Le virus, lui, a disparu… presque.", 1.7)], t, 1060, '#ffffff', size=66)

def sc_labs(img, d, t, D):
    bg(d, '#123f4a'); header(d, hexc('#a0f0f0'))
    for i, (x, lab) in enumerate(((330, "USA"), (750, "RUSSIE"))):
        d.rounded_rectangle([s(x - 170), s(360), s(x + 170), s(900)], radius=s(30), fill=hexc('#d8eef2'))
        d.rounded_rectangle([s(x - 140), s(390), s(x + 140), s(870)], radius=s(20), fill=hexc('#7fb8c8'))
        for j in range(4):
            fy = 420 + j * 110 + 8 * math.sin(t * 3 + j + i)
            circle(d, x - 100 + 25 * j, fy, 6, fill=hexc('#ffffff', 180))
        vial(d, x, 650, 1.1, t=t + i, glow=0.4)
        ctext_x(d, lab, x, 920, 42, '#a0f0f0', ease((t - 0.5 - i * 0.4) / 0.4))
    text_block(img, ["Mais le virus existe encore…",
                     ("…congelé dans deux labos ultra-sécurisés.", 1.2)], t, 1060, '#ffffff', size=70)

def ctext_x(d, txt, cx, y, size, color, alpha=1.0, fpath=FB):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, alpha))))

def sc_debate(img, d, t, D):
    bg(d, '#2e2a5a'); header(d, hexc('#c9c2ff'))
    vial(d, 540, 640, 1.6, t=t)
    for i, (x, y) in enumerate(((300, 470), (790, 520), (330, 800), (770, 830))):
        k = ease((t - 0.4 - i * 0.35) / 0.3)
        ctext_x(d, "?", x, y - 60 + 10 * math.sin(t * 3 + i), 120, '#ffd36b', k, FBK)
    text_block(img, ["1996 : on décide de détruire ces stocks en 1999.",
                     ("Résultat ? On les garde toujours… pour la recherche.", 1.6)], t, 1050, '#ffffff', size=64)

def sc_boom(img, d, t, D):
    bg(d, '#6a1414'); header(d, hexc('#ffc0a0'))
    shake = 8 * math.sin(t * 40) * max(0, 1 - t / 0.6)
    bx, by = 540 + shake, 700
    # carton
    d.rectangle([s(bx - 280), s(by - 80), s(bx + 280), s(by + 220)], fill=hexc('#c48a4a'))
    d.polygon([(s(bx - 280), s(by - 80)), (s(bx - 340), s(by - 190)), (s(bx - 40), s(by - 190)), (s(bx), s(by - 80))],
              fill=hexc('#a8723a'))
    d.polygon([(s(bx + 280), s(by - 80)), (s(bx + 340), s(by - 190)), (s(bx + 40), s(by - 190)), (s(bx), s(by - 80))],
              fill=hexc('#a8723a'))
    for i, x in enumerate((-150, -50, 50, 150)):
        k = ease((t - 0.2 - i * 0.15) / 0.4)
        vial(d, bx + x, by - 40 - 90 * k, 0.75, label="1950" if i == 1 else None, t=t + i)
    d.rectangle([s(bx - 280), s(by), s(bx + 280), s(by + 220)], fill=hexc('#c48a4a'))
    ctext(d, "2014", 900, 80, '#ffd36b', FBK, ease(t / 0.3))
    text_block(img, ["BOUM : en 2014, des fioles de variole oubliées depuis les années 1950…",
                     ("…dans un local de stockage, près de Washington.", 1.9)], t, 1030, '#ffffff', size=62)

def sc_vaccine(img, d, t, D):
    bg(d, '#1d4a2a'); header(d, hexc('#b8f0c0'))
    for i in range(10):
        x = 160 + (i % 5) * 190; y = 470 + (i // 5) * 230
        prot = i < 3 or t < 0.9
        col = '#7fe0a0' if prot else '#f2d7c4'
        person(d, x, y, col, 1.3)
        if prot:
            d.arc([s(x - 55), s(y - 100), s(x + 55), s(y + 90)], 200, 340, fill=hexc('#ffffff'), width=s(6))
    text_block(img, ["En France, on a arrêté de vacciner en 1979.",
                     ("Pourquoi vacciner contre une maladie disparue ? Logique…", 1.6)], t, 1050, '#ffffff', size=64)

def sc_joke(img, d, t, D):
    bg(d, '#f2ecd8'); header(d, hexc('#7a5a30'))
    d.rounded_rectangle([s(270), s(330), s(810), s(940)], radius=s(30), fill=hexc('#ffffff'),
                        outline=hexc('#c8c0a8'), width=s(8))
    line(d, [(290, 640), (790, 640)], '#c8c0a8', 6)
    open_k = ease((t - 0.2) / 0.6)
    d.rounded_rectangle([s(320), s(700), s(440), s(890)], radius=s(16), fill=hexc('#a0c860'))
    for j in range(3):
        circle(d, 380, 750 + j * 45, 16, fill=hexc('#6a8a30'))
    d.rounded_rectangle([s(470), s(760), s(760), s(890)], radius=s(16), fill=hexc('#e0c890'))
    for i in range(5):
        y = 380 + i * 50 + 10 * math.sin(t * 4 + i)
        circle(d, 600 + 60 * math.sin(i * 1.7), y + 360 * (1 - open_k) * 0, 10, fill=hexc('#9aa07a', 150))
    text_block(img, ["Un truc oublié au fond depuis des décennies…",
                     ("…chez moi, c'est le bocal de cornichons au fond du frigo.", 1.6)], t, 1040, '#2b1a10', size=64)

def sc_science(img, d, t, D):
    bg(d, '#0c2340'); header(d, hexc('#9fc2ff'))
    # bouclier
    k = ease((t - 0.2) / 0.5)
    pts = [(540, 380), (760, 450), (740, 700), (540, 900), (340, 700), (320, 450)]
    d.polygon([(s(540 + (x - 540) * k), s(640 + (y - 640) * k)) for x, y in pts], fill=hexc('#3f8fe0'))
    if k > 0.5:
        line(d, [(460, 640), (520, 710), (640, 560)], '#ffffff', 26)
    text_block(img, ["Bonne nouvelle : l'OMS garde des vaccins en stock…",
                     ("…et un médicament contre la variole existe depuis 2018.", 1.6)], t, 1050, '#ffffff', size=64)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    k = ease((t - 0.2) / 0.4)
    ctext(d, "RISQUE FAIBLE", 420, 112, '#7ff0b0', FBK, k)
    ctext(d, "mais surveillé de très près", 580, 46, '#9a9aa8', FM, ease((t - 0.7) / 0.4))
    ctext(d, "(inspections tous les 2 ans)", 650, 42, '#9a9aa8', FM, ease((t - 1.0) / 0.4))
    text_block(img, [("Un vrai sujet de sécurité… mais pas de quoi rayer l'humanité de la carte.", 1.4)],
               t, 1060, '#ffffff', size=66)

sc_title = scene_title(["VARIOLE", "LE RETOUR"], "Risque faible mais surveillé · n°62", color='#2f6b2a')
sc_end = scene_end("Bref : la variole dort au congélateur. Vos impôts, eux, ne dorment jamais.", color='#2f6b2a')

SCENES = [
    (sc_hook, 3.0), (sc_title, 2.4), (sc_killer, 4.6), (sc_eradic, 4.2), (sc_last, 4.4),
    (sc_labs, 4.2), (sc_debate, 4.4), (sc_boom, 5.0), (sc_vaccine, 4.4),
    (sc_joke, 4.4), (sc_science, 4.4), (sc_verdict, 4.4), (sc_end, 4.4),
]
