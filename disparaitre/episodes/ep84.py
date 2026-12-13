"""Épisode 84 — L'acidification des océans.
Sources :
- NOAA Ocean Service, « What is Ocean Acidification? » : l'océan absorbe environ 30 % du CO2 rejeté dans
  l'atmosphère ; moins d'ions carbonate = plus difficile pour huîtres, palourdes, oursins et coraux de construire
  leur coquille ou squelette calcaire.
- Scientific American (sept. 2025) et Stockholm Resilience Centre / Université de Stockholm (25 sept. 2025,
  Planetary Health Check 2025, PIK) : le pH de surface a baissé d'environ 0,1 depuis le début de l'ère industrielle,
  soit environ 30 à 40 % d'acidité en plus (échelle logarithmique) ; la limite planétaire « acidification des
  océans » est désormais franchie, la 7e sur 9 ; cause principale : les énergies fossiles ; ptéropodes (petits
  escargots de mer) avec des coquilles abîmées ; coraux et vie arctique particulièrement menacés.
- NOAA (30 avril 2014, Bednaršek et al., Proc. R. Soc. B) : campagne d'août 2011 sur la côte ouest des États-Unis,
  53 % des ptéropodes prélevés près de la côte avaient des coquilles gravement dissoutes ; ils nourrissent saumons
  roses, maquereaux et harengs.
- Forum économique mondial (2015) et GIEC AR4 (ch. 10.4.2) : pH moyen passé de 8,2 à 8,1 ; projection vers environ
  7,8 en 2100 si les émissions restent élevées.
"""
from engine import *

EPISODE = 84
BOOM_SCENE = 6
LEGENDE = """Épisode 84 : et si l'océan devenait trop acide ? 🌊🐚

L'océan avale environ 30 % du CO2 qu'on rejette (NOAA), et ça le rend plus acide : environ 30 % d'acidité en plus depuis l'ère industrielle. En septembre 2025, les scientifiques ont déclaré cette « limite planétaire » franchie. Pas de quoi rayer l'humanité, mais coraux, coquillages et poissons trinquent.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #ocean #acidification #climat #corail #science #vulgarisation #environnement"""

SHELL = '#f2d8b8'
SHELL_D = '#c89a70'

def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def shell(d, cx, cy, r, t=0, damage=0.0, a=255):
    """Le petit escargot de mer (ptéropode), fil rouge de l'épisode. damage 0..1 = coquille rongée."""
    bob = 8 * math.sin(t * 2.2)
    cy = cy + bob
    # deux petites « ailes »
    flap = 0.25 * math.sin(t * 5)
    for m in (-1, 1):
        d.ellipse([s(cx + m * r * (0.55 + flap) - r * 0.45), s(cy + r * 0.35), s(cx + m * r * (0.55 + flap) + r * 0.45),
                   s(cy + r * 0.85)], fill=hexc('#ffb0c8', a))
    # coquille en spirale (cercles emboîtés)
    for i in range(5):
        k = 1 - i * 0.18
        ox = r * 0.12 * i
        circle(d, cx + ox, cy - r * 0.08 * i, r * k, fill=hexc(SHELL if i % 2 == 0 else SHELL_D, a))
    # trous quand la coquille se dissout
    if damage > 0:
        holes = [(-0.5, -0.2, 0.22), (0.35, 0.4, 0.18), (0.1, -0.55, 0.15), (-0.3, 0.5, 0.2), (0.55, -0.25, 0.16), (-0.05, 0.05, 0.14)]
        n = int(len(holes) * min(1, damage) + 0.999)
        for (hx, hy, hr) in holes[:n]:
            circle(d, cx + hx * r, cy + hy * r, hr * r * min(1, damage * 1.3), fill=hexc('#1a2a3a', int(a * 0.85)))

def sea(d, top, col, t, amp=14):
    pts = [(0, H)]
    for x in range(0, W + 40, 40):
        pts.append((x, top + amp * math.sin(x / 90 + t * 2)))
    pts.append((W, H))
    d.polygon([(s(x), s(y)) for x, y in pts], fill=hexc(col))

def bubbles(d, t, x0, x1, ytop, ybot, col='#ffffff', n=14, a=140):
    for i in range(n):
        x = x0 + (x1 - x0) * ((i * 0.618) % 1) + 10 * math.sin(t * 3 + i)
        span = ybot - ytop
        y = ybot - ((t * 90 + i * span / n) % span)
        circle(d, x, y, 6 + (i % 4) * 3, outline=hexc(col, a), width=3)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#0a4a6a'); header(d, hexc('#b8ecff'))
    sea(d, 380, '#0d6a8e', t)
    bubbles(d, t, 160, 920, 420, 950)
    shell(d, 540, 680, 120, t)
    text_block(img, ["Et si la mer devenait trop acide pour les coquillages ?"], t, 1080, '#ffffff', size=74)

def sc_absorb(img, d, t, D):
    bg(d, '#5a6a7a'); header(d, hexc('#e8f0f8'))
    # usine qui fume
    d.rectangle([s(120), s(520), s(380), s(700)], fill=hexc('#3a4048'))
    d.rectangle([s(300), s(380), s(350), s(520)], fill=hexc('#3a4048'))
    for i in range(4):
        u = ((t * 0.5 + i * 0.25) % 1)
        circle(d, 325 + 420 * u, 340 + 340 * u ** 2, 34 + 20 * u, fill=hexc('#9aa4ae', int(200 * (1 - u * 0.6))))
    sea(d, 720, '#1a6a8e', t, amp=10)
    ctext_at(d, "≈ 30 %", 800, 800, 70, '#ffffff', FBK, ease((t - 1.4) / 0.4))
    text_block(img, ["Voitures, usines, centrales : on rejette du CO2 (gaz carbonique).",
                     ("Et l'océan en avale environ 30 %.", 1.4)], t, 1060, '#ffffff', size=62)

def sc_soda(img, d, t, D):
    bg(d, '#2a7a5a'); header(d, hexc('#c8f8e0'))
    # verre de soda
    d.polygon([(s(380), s(400)), (s(700), s(400)), (s(660), s(920)), (s(420), s(920))], fill=hexc('#e8fff4', 90),
              outline=hexc('#e8fff4'), width=s(6))
    d.polygon([(s(392), s(470)), (s(688), s(470)), (s(660), s(910)), (s(420), s(910))], fill=hexc('#7ad0e8', 160))
    bubbles(d, t, 430, 650, 480, 900, n=12, a=220)
    shell(d, 540, 820, 55, t)
    text_block(img, ["Dans l'eau, ce gaz se transforme en un peu d'acide.",
                     ("C'est le même principe que les bulles d'un soda.", 1.4)], t, 1060, '#ffffff', size=62)

def sc_ph(img, d, t, D):
    bg(d, '#6a3a7a'); header(d, hexc('#f0d8ff'))
    # règle du pH
    x0, x1, y = 140, 940, 640
    d.rounded_rectangle([s(x0), s(y - 30), s(x1), s(y + 30)], radius=s(30), fill=hexc('#ffffff'))
    for i, (v, lab) in enumerate([(7.6, "7,6"), (7.8, "7,8"), (8.0, "8,0"), (8.2, "8,2")]):
        x = x0 + (v - 7.5) / 0.8 * (x1 - x0)
        line(d, [(x, y + 40), (x, y + 70)], '#ffffff', 4)
        ctext_at(d, lab, x, y + 80, 40, '#f0d8ff', FM, 1)
    k = ease((t - 0.6) / 1.4)
    v = 8.2 - 0.1 * k
    xc = x0 + (v - 7.5) / 0.8 * (x1 - x0)
    shell(d, xc, y - 170, 70, t)
    d.polygon([(s(xc - 22), s(y - 70)), (s(xc + 22), s(y - 70)), (s(xc), s(y - 36))], fill=hexc('#ffcf5a'))
    ctext_at(d, ("%.2f" % v).replace('.', ','), xc, 320, 52, '#ffcf5a', FBK, 1)
    text_block(img, ["Depuis le début de l'ère industrielle, le pH de la mer est passé de 8,2 à 8,1.",
                     ("Ça paraît rien. C'est environ 30 % d'acidité en plus.", 1.8)], t, 1030, '#ffffff', size=58)

def sc_build(img, d, t, D):
    bg(d, '#8a5a2a'); header(d, hexc('#ffe8c8'))
    shell(d, 380, 660, 130, t)
    # briques de calcaire qui arrivent de plus en plus difficilement
    for i in range(4):
        u = ((t * 0.6 + i * 0.25) % 1)
        x = 900 - 340 * ease(u) + 30 * math.sin(t * 6 + i) * u
        d.rounded_rectangle([s(x - 34), s(520 + i * 70), s(x + 34), s(560 + i * 70)], radius=s(8), fill=hexc('#fff4e0', int(255 * (1 - u))))
    text_block(img, ["Coquillages et coraux bâtissent leur maison en calcaire.",
                     ("Dans une eau plus acide, les briques manquent. Construire devient épuisant.", 1.6)], t, 1040, '#ffffff', size=60)

def sc_boom(img, d, t, D):
    bg(d, '#1a2a3a'); header(d, hexc('#c8d8e8'))
    k = ease((t - 0.4) / 2.2)
    shell(d, 540, 660, 170, t, damage=k)
    # miettes qui tombent
    if k > 0.3:
        for i in range(10):
            u = ((t * 0.8 + i * 0.1) % 1)
            circle(d, 400 + i * 30, 760 + 200 * u, 7, fill=hexc(SHELL, int(220 * (1 - u))))
    ctext_at(d, "53 %", 860, 420, 76, '#ff7a6a', FBK, ease((t - 1.2) / 0.4))
    text_block(img, ["Côte ouest des États-Unis, 2011 : on pêche ces petits escargots de mer.",
                     ("Plus de la moitié ont la coquille gravement rongée.", 1.8)], t, 1040, '#ffffff', size=58)

def sc_food(img, d, t, D):
    bg(d, '#0a6a8a'); header(d, hexc('#c0f0ff'))
    # chaîne : escargot -> poisson -> gros poisson
    shell(d, 200, 700, 50, t)
    def fish(cx, cy, r, col):
        sw = 10 * math.sin(t * 4 + cx)
        d.ellipse([s(cx - r), s(cy - r * 0.55 + sw * 0.2), s(cx + r), s(cy + r * 0.55 + sw * 0.2)], fill=hexc(col))
        d.polygon([(s(cx - r * 0.9), s(cy)), (s(cx - r * 1.5), s(cy - r * 0.5 + sw)), (s(cx - r * 1.5), s(cy + r * 0.5 + sw))], fill=hexc(col))
        circle(d, cx + r * 0.55, cy - r * 0.1, r * 0.09, fill=hexc('#0a2a3a'))
    k1, k2 = ease((t - 0.4) / 0.5), ease((t - 1.2) / 0.5)
    if k1 > 0:
        line(d, [(270, 700), (270 + 90 * k1, 700)], '#ffffff', 5); fish(500, 700, 80 * k1 + 1, '#f0a0b0')
    if k2 > 0:
        line(d, [(610, 700), (610 + 70 * k2, 700)], '#ffffff', 5); fish(830, 690, 120 * k2 + 1, '#a0b8d8')
    text_block(img, ["Ces escargots nourrissent saumons, harengs et maquereaux.",
                     ("Si le bas du menu disparaît, tout le repas est en danger.", 1.6)], t, 1040, '#ffffff', size=60)

def sc_joke(img, d, t, D):
    bg(d, '#fff0b8'); header(d, hexc('#6a4a0a'))
    sea(d, 760, '#5ab8e0', t, amp=12)
    # deux pieds qui trempent, puis un citron
    for x in (430, 560):
        d.rounded_rectangle([s(x - 40), s(560), s(x + 40), s(800)], radius=s(40), fill=hexc('#f0c8a0'))
    k = ease((t - 1.4) / 0.5)
    if k > 0:
        cx, cy = 820, 520
        d.ellipse([s(cx - 90 * k), s(cy - 65 * k), s(cx + 90 * k), s(cy + 65 * k)], fill=hexc('#f8e030'))
        circle(d, cx + 85 * k, cy, 14 * k, fill=hexc('#f8e030'))
    text_block(img, ["Pas de panique à la plage : l'eau ne va pas vous ronger les orteils.",
                     ("Votre citronnade reste bien plus acide que la mer.", 1.6)], t, 1040, '#4a3008', size=60)

def sc_limit(img, d, t, D):
    bg(d, '#7a1a2a'); header(d, hexc('#ffd0d8'))
    # 9 voyants, 7 au rouge
    for i in range(9):
        x = 180 + (i % 5) * 180 + (90 if i >= 5 else 0)
        y = 480 if i < 5 else 700
        on = i < 7 and t > 0.3 + i * 0.18
        circle(d, x, y, 62, fill=hexc('#ff4a3a' if on else '#3aaa6a'))
        if i == 6 and on:
            circle(d, x, y, 62 + 14 * abs(math.sin(t * 4)), outline=hexc('#ffffff'), width=5)
    text_block(img, ["Septembre 2025 : les scientifiques déclarent cette limite franchie.",
                     ("C'est la 7e « limite planétaire » sur 9 à passer au rouge.", 1.6)], t, 1040, '#ffffff', size=60)

def sc_future(img, d, t, D):
    bg(d, '#3a3a8a'); header(d, hexc('#d8d8ff'))
    # courbe du pH qui descend
    line(d, [(150, 900), (930, 900)], '#d8d8ff', 5)
    n = int(40 * ease((t - 0.2) / 2.2))
    pts = [(170 + i * 19, 460 + 380 * (i / 40) ** 1.6) for i in range(n + 1)]
    if len(pts) > 1: line(d, pts, '#ffcf5a', 10)
    ctext_at(d, "8,2", 200, 380, 50, '#ffffff', FB, 1)
    ctext_at(d, "1800", 200, 920, 40, '#d8d8ff', FM, 1)
    ctext_at(d, "2100", 900, 920, 40, '#d8d8ff', FM, 1)
    ctext_at(d, "≈ 7,8 ?", 640, 790, 54, '#ffcf5a', FBK, ease((t - 2.2) / 0.4))
    text_block(img, ["Et si on continue à rejeter autant de CO2 ?",
                     ("Le pH pourrait descendre vers 7,8 d'ici 2100.", 1.4)], t, 1060, '#ffffff', size=62)

def sc_verdict(img, d, t, D):
    bg(d, '#1a5a3a'); header(d, hexc('#c8f0d8'))
    sea(d, 820, '#2a8a6a', t, amp=10)
    # corail qui repousse
    k = ease((t - 0.8) / 1.4)
    for i, x in enumerate((360, 540, 720)):
        h = 140 + 140 * k
        line(d, [(x, 820), (x, 820 - h)], '#ff8a7a', 26)
        line(d, [(x, 820 - h * 0.6), (x + 60 * (1 if i % 2 else -1), 820 - h * 0.85)], '#ff8a7a', 20)
    shell(d, 860, 560, 55, t)
    text_block(img, ["Fin de l'humanité ? Non.",
                     ("Mais coraux, coquillages et pêche sont menacés. Le remède est connu : moins de CO2.", 1.2)], t, 1040, '#ffffff', size=62)

sc_title = scene_title(["OCÉANS", "ACIDES"], "Scénario d'extinction n°84 · risque sérieux", color='#0a5a7a')
sc_end = scene_end("Bref : les coquillages souffrent, l'humanité survit. Et vos impôts, eux, ne se dissolvent jamais.", color='#0a5a7a')

SCENES = [
    (sc_hook, 3.4), (sc_title, 2.4), (sc_absorb, 4.2), (sc_soda, 4.0), (sc_ph, 4.6), (sc_build, 4.4),
    (sc_boom, 4.6), (sc_food, 4.2), (sc_joke, 4.2), (sc_limit, 4.2), (sc_future, 4.0), (sc_verdict, 4.4),
    (sc_end, 4.6),
]
