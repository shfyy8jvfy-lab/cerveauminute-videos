"""Épisode 63 — Mythe : Paco Rabanne, Nostradamus et la station Mir qui devait tomber sur Paris (11 août 1999).
Sources :
- The Irish Times, 12/08/1999, « Designer to shun augury as Paris fails to burn as predicted » : Paco Rabanne
  avait prédit que l'éclipse du 11 août 1999 ferait tomber la station Mir, Paris en flammes ; son livre
  « 1999, le feu du ciel » s'appuyait sur un quatrain obscur de Nostradamus (XVIe siècle) ; Paris a survécu ;
  sa boutique était fermée jusqu'au 24 août ; il promet de ne plus faire de prophéties.
- Digital Trends (2023) : prédiction faite notamment sur le plateau de Thierry Ardisson en 1999, date annoncée
  11 août 1999, livre « Le feu du ciel » ; Rabanne meurt le 3 février 2023.
- NASA History, « 20 years ago: space station Mir reenters Earth's atmosphere » + PBS NewsHour (23/03/2001) :
  lancée en 1986, Mir est désorbitée volontairement le 23 mars 2001, débris tombés dans le Pacifique Sud.
- Quatrain X.72 de Nostradamus (texte de 1568, domaine public) : « L'an mil neuf cens nonante neuf sept mois,
  Du ciel viendra un grand Roy d'effrayeur ».
Choix prudents : pas de chiffres non vérifiés (masse de Mir, admissions en psychiatrie) ; pas d'heure précise.
"""
from engine import *

EPISODE = 63
BOOM_SCENE = 6
LEGENDE = """Épisode 63 : la station Mir devait tomber sur Paris (1999) 🛰️🗼

En 1999, le couturier Paco Rabanne annonce, en s'appuyant sur un quatrain de Nostradamus, que l'éclipse du 11 août fera tomber la station spatiale Mir sur Paris. Résultat : rien. Mir a fini sa carrière en mars 2001, guidée volontairement vers le Pacifique Sud, loin de tout le monde (NASA).

On va tous disparaître… mais pas aujourd'hui.

#findumonde #mythe #nostradamus #éclipse #espace #histoire #science #vulgarisation"""

# ---------- fil rouge : la station Mir ----------
def station(d, cx, cy, sc=1.0, a=255, ang=0.0):
    def P(x, y):
        ca, sa = math.cos(ang), math.sin(ang)
        return (s(cx + (x * ca - y * sa) * sc), s(cy + (x * sa + y * ca) * sc))
    def rect(x0, y0, x1, y1, col):
        d.polygon([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=hexc(col, a))
    # panneaux solaires
    for sx in (-1, 1):
        rect(sx * 60, -150, sx * 200, -40, '#3d6fd9')
        rect(sx * 60, 40, sx * 200, 150, '#3d6fd9')
        for k in range(1, 4):
            xx = sx * (60 + 35 * k)
            d.line([P(xx, -150), P(xx, -40)], fill=hexc('#a9c4ff', a), width=s(3 * sc))
            d.line([P(xx, 40), P(xx, 150)], fill=hexc('#a9c4ff', a), width=s(3 * sc))
    # mâts
    rect(-200, -6, 200, 6, '#c9ced6')
    # modules
    rect(-150, -30, 150, 30, '#e8e8ec')
    rect(-40, -110, 40, -30, '#d5d8de')
    rect(-40, 30, 40, 110, '#d5d8de')
    circle(d, cx + math.cos(ang) * 150 * sc, cy + math.sin(ang) * 150 * sc, 34 * sc, fill=hexc('#f2f2f5', a))

def skyline(d, base, col, t=0.0):
    for (x, w, h) in ((90, 110, 150), (210, 90, 220), (310, 120, 120), (650, 120, 200), (780, 90, 140), (880, 110, 240)):
        d.rounded_rectangle([s(x), s(base - h), s(x + w), s(base)], radius=s(8), fill=hexc(col))
        for wy in range(int(base - h + 25), int(base - 20), 45):
            for wx in range(x + 18, x + w - 20, 34):
                d.rectangle([s(wx), s(wy), s(wx + 14), s(wy + 18)], fill=hexc('#ffe9a8', 200))
    # tour en treillis toute simple
    tx = 540
    d.polygon([(s(tx - 110), s(base)), (s(tx), s(base - 380)), (s(tx + 110), s(base))], fill=hexc(col))
    d.polygon([(s(tx - 55), s(base)), (s(tx), s(base - 120)), (s(tx + 55), s(base))], fill=hexc('#000000', 0))
    line(d, [(tx - 70, base - 130), (tx + 70, base - 130)], '#ffffff', 6)
    line(d, [(tx - 40, base - 250), (tx + 40, base - 250)], '#ffffff', 5)

def sun_eclipse(d, cx, cy, r, k):
    for i in range(3):
        circle(d, cx, cy, r + 30 + 22 * i + 6 * k, outline=hexc('#ffd84a', int(120 - 30 * i)), width=5)
    circle(d, cx, cy, r, fill=hexc('#ffd84a'))
    mx = cx + (1 - k) * 2.2 * r
    circle(d, mx, cy, r * 1.02, fill=hexc('#121220'))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#141a33'); stars(d, t); header(d, hexc('#a9c4ff'))
    fall = ease((t - 0.3) / 2.2)
    skyline(d, 950, '#2a3566')
    station(d, 330 + 260 * fall, 360 + 260 * fall, 0.75, ang=0.4 + t * 0.4)
    text_block(img, ["Et si une station spatiale tombait… sur Paris ?"], t, 1100, '#ffffff', size=82)

def sc_nostra(img, d, t, D):
    bg(d, '#3b2a14'); header(d, hexc('#f5d9a8'))
    k = ease((t - 0.1) / 0.6)
    w = 300 * k
    d.rounded_rectangle([s(540 - w - 20), s(380), s(540 + w + 20), s(880)], radius=s(30), fill=hexc('#f3e2bd'))
    for sx in (-1, 1):
        circle(d, 540 + sx * (w + 20), 630, 40, fill=hexc('#d9c08e'))
    if k > 0.8:
        f = font(FM, 38)
        for i, ln in enumerate(["L'an mil neuf cens", "nonante neuf sept mois,", "Du ciel viendra", "un grand Roy d'effrayeur"]):
            kk = ease((t - 0.7 - i * 0.35) / 0.3)
            ctext(d, ln, 450 + i * 95, 46, '#5a3a10', FM, kk)
    text_block(img, ["Tout part d'un poème de Nostradamus, un astrologue du 16e siècle.",
                     ("Il y parle de 1999 et d'un « roi » venu du ciel.", 1.8)], t, 1030, '#ffffff', size=62)

def sc_book(img, d, t, D):
    bg(d, '#5a1530'); header(d, hexc('#ffb8d2'))
    wob = 6 * math.sin(t * 3)
    d.rounded_rectangle([s(370), s(360 + wob), s(710), s(900 + wob)], radius=s(18), fill=hexc('#1c0a12'))
    d.rectangle([s(370), s(360 + wob), s(400), s(900 + wob)], fill=hexc('#ff6f61'))
    ctext(d, "1999", 450 + wob, 90, '#ffcf5a', FBK)
    ctext(d, "LE FEU", 600 + wob, 54, '#ffffff', FB)
    ctext(d, "DU CIEL", 670 + wob, 54, '#ffffff', FB)
    for i in range(5):
        fy = 860 + wob - (t * 120 + i * 50) % 160
        circle(d, 450 + i * 45, fy, 14, fill=hexc('#ff9a3d', 200))
    text_block(img, ["En 1999, le couturier Paco Rabanne en tire un livre",
                     ("« 1999, le feu du ciel ».", 1.6)], t, 1050, '#ffffff', size=66)

def sc_claim(img, d, t, D):
    bg(d, '#0e2430'); header(d, hexc('#9ee6ff'))
    sun_eclipse(d, 300, 520, 110, ease((t - 0.3) / 1.6))
    station(d, 760, 470 + 12 * math.sin(t * 2), 0.6, ang=-0.3)
    k = ease((t - 1.6) / 0.5)
    line(d, [(760, 600), (760, 600 + 230 * k)], '#ff6f61', 12)
    if k > 0.9:
        d.polygon([(s(720), s(820)), (s(800), s(820)), (s(760), s(880))], fill=hexc('#ff6f61'))
    text_block(img, ["Sa prédiction : le jour de l'éclipse du 11 août 1999, la station Mir tombera sur Paris."],
               t, 1050, '#ffffff', size=64)

def sc_mir(img, d, t, D):
    bg(d, '#0b0b1a'); stars(d, t); header(d, hexc('#c8c8ff'))
    circle(d, 540, 640, 170, fill=hexc('#2a6fd6'))
    for (x, y, rx, ry) in ((480, 590, 60, 40), (600, 690, 70, 45)):
        d.ellipse([s(x - rx), s(y - ry), s(x + rx), s(y + ry)], fill=hexc('#5cc47a'))
    d.ellipse([s(150), s(520), s(930), s(760)], outline=hexc('#c8c8ff', 90), width=s(3))
    a = t * 0.9
    station(d, 540 + 390 * math.cos(a + 3.6), 640 + 120 * math.sin(a + 3.6), 0.45, ang=a)
    ctext(d, "MIR", 860, 60, '#ffffff', FBK, ease((t - 0.5) / 0.4))
    text_block(img, ["Mir, c'est une station spatiale russe qui tourne autour de la Terre depuis 1986."],
               t, 1080, '#ffffff', size=64)

def sc_panic(img, d, t, D):
    bg(d, '#3a2a0a'); header(d, hexc('#ffe08a'))
    for i in range(6):
        x = 170 + i * 150; y = 620 + 25 * math.sin(t * 9 + i)
        circle(d, x, y - 70, 34, fill=hexc('#ffe08a'))
        d.rounded_rectangle([s(x - 40), s(y - 30), s(x + 40), s(y + 90)], radius=s(26), fill=hexc('#ffe08a'))
        k = ease((t - 0.6 - i * 0.15) / 0.3)
        if k > 0:
            ctext_x = x
            f = font(FBK, 70)
            d.text((s(ctext_x) - f.getlength("?") / 2, s(y - 220 - 20 * k)), "?", font=f, fill=hexc('#ffffff', int(255 * k)))
    text_block(img, ["Il le répète à la télé. Certains commencent vraiment à s'inquiéter."],
               t, 1060, '#ffffff', size=66)

def sc_boom(img, d, t, D):
    k = ease((t - 0.2) / 2.4)
    shade = int(40 + 30 * (1 - k))
    bg(d, '#%02x%02x%02x' % (shade, shade, shade + 30)); stars(d, t, col='#ffffff')
    header(d, hexc('#ffe08a'))
    sun_eclipse(d, 790, 470, 120, k)
    skyline(d, 950, '#1a1a2a')
    text_block(img, ["11 août 1999. La Lune passe devant le Soleil. Paris est dans la pénombre…"],
               t, 1060, '#ffffff', size=66)

def sc_nothing(img, d, t, D):
    bg(d, '#8fd3ff'); header(d, hexc('#0d3a5c'))
    circle(d, 860, 400, 70, fill=hexc('#ffe36b'))
    skyline(d, 950, '#3b5c8a')
    station(d, 300 + 40 * math.sin(t), 400, 0.4, ang=t * 0.3)
    text_block(img, ["…et rien. Aucun débris. Mir continue de tourner, tranquille."],
               t, 1060, '#0b2238', size=70)

def sc_shop(img, d, t, D):
    bg(d, '#2b1f3d'); header(d, hexc('#d8c2ff'))
    d.rounded_rectangle([s(260), s(400), s(820), s(920)], radius=s(20), fill=hexc('#4a3a66'))
    d.rectangle([s(320), s(520), s(760), s(920)], fill=hexc('#1a1226'))
    sw = 6 * math.sin(t * 3)
    line(d, [(540, 430), (440 + sw, 560)], '#d8c2ff', 5)
    line(d, [(540, 430), (640 + sw, 560)], '#d8c2ff', 5)
    d.rounded_rectangle([s(400 + sw), s(560), s(680 + sw), s(700)], radius=s(14), fill=hexc('#ffffff'))
    ctext(d, "FERMÉ", 595, 62, '#b3121b', FBK)
    text_block(img, ["Le lendemain, sa boutique est fermée jusqu'au 24 août.",
                     ("Il promet d'arrêter les prophéties.", 1.6)], t, 1050, '#ffffff', size=64)

def sc_end_mir(img, d, t, D):
    bg(d, '#0f3550'); header(d, hexc('#a8e0ff'))
    k = ease((t - 0.3) / 2.2)
    x = 260 + 400 * k; y = 380 + 420 * k
    for i in range(6):
        circle(d, x - 30 * i * (1 - 0.1 * i), y - 30 * i, 18 - 2 * i, fill=hexc('#ff9a3d', 200 - 30 * i))
    station(d, x, y, 0.35, ang=0.8 + t)
    for i in range(5):
        yy = 860 + i * 18
        line(d, [(60 + j * 40, yy + 8 * math.sin(j * 0.9 + t * 3 + i)) for j in range(25)], '#2f7fb8', 6)
    if k > 0.95:
        for r in (40, 80, 120):
            d.ellipse([s(660 - r), s(840 - r * 0.25), s(660 + r), s(840 + r * 0.25)], outline=hexc('#ffffff', 180), width=s(4))
    text_block(img, ["Mir est tombée… en mars 2001. Guidée exprès dans le Pacifique Sud, loin de tout le monde."],
               t, 1050, '#ffffff', size=62)

def sc_joke(img, d, t, D):
    bg(d, '#f3e6d3'); header(d, hexc('#8a5a3c'))
    for i in range(5):
        x = 140 + i * 200 - (t * 20) % 40
        d.rounded_rectangle([s(x - 80), s(580), s(x + 80), s(680)], radius=s(30), fill=hexc(['#e0533d', '#3d7be0', '#f2b134', '#3dbf7a', '#9b59d0'][i]))
        circle(d, x - 45, 690, 24, fill=hexc('#2b1a10'))
        circle(d, x + 45, 690, 24, fill=hexc('#2b1a10'))
    line(d, [(40, 730), (1040, 730)], '#8a5a3c', 8)
    text_block(img, ["Depuis, la seule prophétie fiable à Paris :",
                     ("« Demain matin, ça bouchonnera sur le périph. »", 1.5)], t, 1030, '#2b1a10', size=66)

def sc_science(img, d, t, D):
    bg(d, '#12301f'); header(d, hexc('#a8f0c0'))
    sun_eclipse(d, 540, 560, 140, 0.5 + 0.5 * math.sin(t * 0.8))
    ctext(d, "prévisible des siècles à l'avance", 820, 44, '#a8f0c0', FM, ease((t - 0.4) / 0.4))
    text_block(img, ["Une éclipse, c'est juste la Lune qui passe devant le Soleil. Ça ne fait rien tomber du ciel."],
               t, 1030, '#ffffff', size=62)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "MYTHE", 420, 150, '#ff6f61', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "0 débris sur Paris", 620, 52, '#9a9aa8', FM, ease((t - 0.7) / 0.4))
    text_block(img, [("Les poèmes de Nostradamus sont si flous qu'on peut leur faire dire n'importe quoi.", 1.0)],
               t, 1040, '#ffffff', size=62)

sc_title = scene_title(["PARIS", "1999"], "Mythe à démonter · n°63", color='#6b1f4a')
sc_end = scene_end("Bref : rien n'est tombé du ciel en 1999. Votre avis d'impôt, lui, tombe chaque année.", color='#6b1f4a')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_nostra, 4.4), (sc_book, 4.0), (sc_claim, 4.4),
    (sc_mir, 3.8), (sc_boom, 4.0), (sc_nothing, 3.4), (sc_shop, 4.2), (sc_end_mir, 4.4),
    (sc_joke, 4.2), (sc_science, 4.0), (sc_verdict, 4.0), (sc_end, 4.6),
]
