"""Épisode 72 — Les microplastiques partout (jusque dans notre corps).
Sources :
- NOAA Ocean Service « What are microplastics? » : morceaux de plastique de moins de 5 mm (« la taille d'une gomme
  de crayon »). Recoupé par la fiche NOAA NCEI « Marine Microplastics » (nov. 2024).
- Science News, 20 nov. 2020 (étude Napper et al., One Earth) + National Geographic : microplastiques (surtout des
  fibres de polyester, vêtements et matériel des alpinistes) trouvés jusqu'à ~8 440 m sur l'Everest ;
  microfibres dans l'intestin d'un petit crustacé à 10 890 m dans la fosse des Mariannes ; National Geographic :
  jusqu'à ~2 000 morceaux par litre d'eau dans la fosse des Mariannes.
- OCDE, Global Plastics Outlook, communiqué du 22 févr. 2022 : deux fois plus de déchets plastiques qu'il y a
  20 ans, seulement 9 % recyclés. Recoupé par PNUE (UNEP) « Plastic recycling: an underperforming sector ».
- Leslie et al., Environment International, 2022 (communiqué VU Amsterdam + Smithsonian Magazine) : particules
  de plastique détectées dans le sang de 17 donneurs sur 22 ; effets sur la santé inconnus.
- Marfella et al., New England Journal of Medicine, 2024 (Scientific American, Healio) : 257 patients opérés d'une
  artère du cou ; plastique dans la plaque de ~60 % (150) ; risque d'infarctus, d'AVC ou de décès 4,5 fois plus
  élevé en ~34 mois. Association, pas preuve de cause.
- Carte bancaire par semaine : chiffre (5 g) popularisé par le WWF en 2019 ; jugé très exagéré (Full Fact ;
  Université du Queensland « Mythbusters : microplastics » ; The Tyee, juil. 2026, entretien avec C. Rauert, UQ).
- The Tyee, 13 juil. 2026 (C. Rauert, Université du Queensland) : contamination par le plastique des labos, et des
  graisses du sang peuvent être confondues avec du polyéthylène → certaines mesures sont peut-être surestimées ;
  pas de consensus sur les effets des particules elles-mêmes.
"""
from engine import *

EPISODE = 72
BOOM_SCENE = 7
LEGENDE = """Épisode 72 : et si le plastique nous envahissait… de l'intérieur ? 🧴🔬

Les microplastiques (moins de 5 mm) sont partout : près du sommet de l'Everest, au fond de la fosse des Mariannes, et même dans le sang de 17 personnes testées sur 22 (Environment International, 2022). Une étude de 2024 (NEJM) les relie à plus d'infarctus et d'AVC, mais un lien n'est pas une preuve. Et non, on ne mange pas une carte bancaire par semaine.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #apocalypse #science #microplastiques #plastique #sante #environnement #vulgarisation"""

PLAST = ['#ff6b6b', '#4fd1ff', '#ffd36b', '#7fffb0', '#ff9ff3']

# ---------- petits dessins ----------
def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def bottle(d, cx, cy, sc=1.0, col='#4fd1ff', alpha=255):
    """La bouteille, fil rouge de l'épisode (centre du corps en cx, cy)."""
    c = hexc(col, alpha)
    d.rounded_rectangle([s(cx - 70 * sc), s(cy - 110 * sc), s(cx + 70 * sc), s(cy + 150 * sc)], radius=s(34 * sc), fill=c)
    d.polygon([(s(cx - 70 * sc), s(cy - 80 * sc)), (s(cx - 26 * sc), s(cy - 170 * sc)),
               (s(cx + 26 * sc), s(cy - 170 * sc)), (s(cx + 70 * sc), s(cy - 80 * sc))], fill=c)
    d.rounded_rectangle([s(cx - 30 * sc), s(cy - 210 * sc), s(cx + 30 * sc), s(cy - 168 * sc)], radius=s(8 * sc), fill=hexc('#ffffff', alpha))
    d.rounded_rectangle([s(cx - 70 * sc), s(cy - 20 * sc), s(cx + 70 * sc), s(cy + 40 * sc)], radius=s(4), fill=hexc('#ffffff', int(alpha * 0.55)))

random.seed(72)
BITS = [(random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(5, 14), random.choice(PLAST), random.random()) for _ in range(90)]

def bits(d, cx, cy, spread, t, n=90, alpha=255, rx=1.0, ry=1.0):
    for i, (x, y, r, col, ph) in enumerate(BITS[:n]):
        px = cx + spread * rx * x + 10 * math.sin(t * 1.5 + ph * 6)
        py = cy + spread * ry * y + 10 * math.cos(t * 1.3 + ph * 6)
        d.rounded_rectangle([s(px - r), s(py - r * 0.6), s(px + r), s(py + r * 0.6)], radius=s(3), fill=hexc(col, alpha))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#1a2a4a'); header(d, hexc('#a8c8ff'))
    bottle(d, 540, 640, 1.3 + 0.03 * math.sin(t * 3), '#4fd1ff')
    k = ease((t - 0.8) / 1.2)
    bits(d, 540, 640, 330 * k, t, n=40, alpha=int(255 * k))
    text_block(img, ["Et si le plastique finissait par nous envahir… de l'intérieur ?"], t, 1090, '#ffffff', size=80)

def sc_break(img, d, t, D):
    bg(d, '#0e3a5a'); header(d, hexc('#a8dcff'))
    circle(d, 860, 380, 60 + 4 * math.sin(t * 3), fill=hexc('#ffd36b'))
    k = ease((t - 1.4) / 1.4)
    if k < 1:
        bottle(d, 540, 680 + 10 * math.sin(t * 2), 1.0, '#4fd1ff', int(255 * (1 - k)))
    bits(d, 540, 690, 40 + 220 * k, t, n=int(12 + 60 * k), alpha=int(255 * k))
    for i in range(3):
        pts = [(80 + j * 46, 900 + i * 22 + 12 * math.sin(t * 3 + j * 0.8 + i)) for j in range(21)]
        line(d, pts, '#7fc8ff', 8)
    text_block(img, ["Une bouteille ne disparaît pas vraiment.",
                     ("Le soleil et les vagues la cassent en miettes… de plus en plus petites.", 1.5)], t, 1060, '#ffffff', size=66)

def sc_size(img, d, t, D):
    bg(d, '#3a1a5a'); header(d, hexc('#d8b8ff'))
    # règle
    d.rounded_rectangle([s(140), s(720), s(940), s(840)], radius=s(16), fill=hexc('#f2e6d0'))
    for i in range(41):
        h = 50 if i % 10 == 0 else (34 if i % 5 == 0 else 20)
        line(d, [(170 + i * 18.5, 720), (170 + i * 18.5, 720 + h)], '#3a2a1a', 4)
    k = ease((t - 0.5) / 0.6)
    # morceau de 5 mm = 5 graduations
    y = 640 - 30 * (1 - k)
    d.rounded_rectangle([s(355), s(y - 40), s(447), s(y + 20)], radius=s(10), fill=hexc('#ff6b6b', int(255 * k)))
    line(d, [(355, 700), (447, 700)], '#ffffff', 5)
    ctext_at(d, "5 mm", 401, 540, 52, '#ffffff', FB, ease((t - 1.0) / 0.4))
    # gomme de crayon
    g = ease((t - 1.6) / 0.5)
    if g > 0:
        d.rounded_rectangle([s(640), s(560), s(900), s(640)], radius=s(12), fill=hexc('#ffd36b', int(255 * g)))
        d.rounded_rectangle([s(590), s(560), s(650), s(640)], radius=s(12), fill=hexc('#ff9ff3', int(255 * g)))
        ctext_at(d, "≈ une gomme", 745, 470, 44, '#ffd36b', FB, g)
    text_block(img, ["En dessous de 5 millimètres, on les appelle des microplastiques."], t, 1060, '#ffffff', size=70)

def sc_everywhere(img, d, t, D):
    bg(d, '#12403a'); header(d, hexc('#a8f0d8'))
    # montagne et fosse
    d.polygon([(s(90), s(640)), (s(330), s(330)), (s(570), s(640))], fill=hexc('#e8f6ff'))
    d.polygon([(s(250), s(435)), (s(330), s(330)), (s(410), s(435))], fill=hexc('#ffffff'))
    d.rectangle([s(60), s(640), s(1020), s(960)], fill=hexc('#1f6fd0'))
    d.polygon([(s(640), s(640)), (s(760), s(950)), (s(840), s(950)), (s(960), s(640))], fill=hexc('#0a2a4a'))
    k1 = ease((t - 0.6) / 0.5); k2 = ease((t - 2.0) / 0.5)
    for i in range(6):
        if k1 > 0:
            circle(d, 300 + (i % 3) * 30 + 6 * math.sin(t * 2 + i), 380 + (i // 3) * 28, 8, fill=hexc(PLAST[i % 5], int(255 * k1)))
        if k2 > 0:
            circle(d, 780 + (i % 3) * 22 + 6 * math.sin(t * 2 + i), 880 + (i // 3) * 26, 8, fill=hexc(PLAST[i % 5], int(255 * k2)))
    ctext_at(d, "8 440 m", 330, 260, 46, '#ffffff', FB, k1)
    ctext_at(d, "−10 890 m", 800, 560, 46, '#ffffff', FB, k2)
    text_block(img, ["On en a trouvé près du sommet de l'Everest…",
                     ("…et tout au fond de l'océan, dans la fosse des Mariannes.", 1.9)], t, 1060, '#ffffff', size=66)

def sc_production(img, d, t, D):
    bg(d, '#5a3a12'); header(d, hexc('#ffe0a8'))
    k = ease((t - 0.4) / 1.0)
    for i, (lab, h) in enumerate((("il y a 20 ans", 220), ("aujourd'hui", 440))):
        x = 290 + i * 300
        hh = h * k
        d.rounded_rectangle([s(x), s(900 - hh), s(x + 200), s(900)], radius=s(18), fill=hexc('#ffd36b' if i else '#c8a878'))
        ctext_at(d, lab, x + 100, 920, 38, '#ffe0a8', FB, k)
    ctext_at(d, "×2", 690, 400 - 10, 70, '#ffffff', FBK, ease((t - 1.3) / 0.4))
    r = ease((t - 2.2) / 0.4)
    if r > 0:
        d.rounded_rectangle([s(110), s(330), s(390), s(420)], radius=s(20), fill=hexc('#7fffb0', int(255 * r)))
        ctext_at(d, "9 % recyclé", 250, 345, 44, '#1a3a12', FBK, r)
    text_block(img, ["On jette deux fois plus de plastique qu'il y a 20 ans.",
                     ("Et seulement 9 % est recyclé (OCDE).", 2.2)], t, 1060, '#ffffff', size=68)

def sc_blood(img, d, t, D):
    bg(d, '#5a1222'); header(d, hexc('#ffb8c8'))
    ctext(d, "17 sur 22", 330, 110, '#ffb8c8', FBK, ease((t - 0.2) / 0.4))
    for i in range(22):
        x = 215 + (i % 8) * 93
        y = 560 + (i // 8) * 120
        on = ease((t - 0.9 - i * 0.05) / 0.3)
        # petite goutte de sang
        circle(d, x, y, 34, fill=hexc('#e8344a'))
        d.polygon([(s(x - 24), s(y - 24)), (s(x), s(y - 64)), (s(x + 24), s(y - 24))], fill=hexc('#e8344a'))
        if i < 17 and on > 0:
            for j in range(3):
                circle(d, x - 12 + j * 12, y + 4 * math.sin(t * 3 + i + j), 5, fill=hexc(PLAST[(i + j) % 5], int(255 * on)))
    text_block(img, ["Et dans notre corps ? En 2022, des chercheurs en ont détecté dans le sang de 17 personnes testées sur 22."], t, 1040, '#ffffff', size=62)

def sc_boom(img, d, t, D):
    bg(d, '#3a0a0a'); header(d, hexc('#ffb0a0'))
    # artère (tube) avec plaque et particules
    d.rounded_rectangle([s(90), s(470), s(990), s(790)], radius=s(160), fill=hexc('#c8343a'))
    d.rounded_rectangle([s(90), s(530), s(990), s(730)], radius=s(100), fill=hexc('#ff8a8a'))
    k = ease((t - 0.3) / 1.2)
    d.ellipse([s(420), s(530 - 10), s(660), s(530 + 80 * k + 10)], fill=hexc('#ffe0a0'))
    d.ellipse([s(440), s(730 - 70 * k - 10), s(640), s(740)], fill=hexc('#ffe0a0'))
    bits(d, 540, 630, 120, t, n=int(10 + 25 * k), rx=0.9, ry=0.6)
    for i in range(5):
        x = 120 + ((t * 260 + i * 180) % 860)
        if not 400 < x < 680:
            circle(d, x, 630 + 30 * math.sin(i), 18, fill=hexc('#a8101a'))
    z = ease((t - 1.4) / 0.3)
    if z > 0:
        sz = int(120 + 40 * (1 - z))
        ctext(d, "×4,5", 300, sz, '#ffd36b', FBK, z)
    text_block(img, ["2024 : chez 257 malades, ceux qui avaient du plastique dans les artères ont eu 4,5 fois plus d'infarctus, d'AVC ou de décès.",
                     ("Attention : c'est un lien, pas une preuve.", 3.0)], t, 1000, '#ffffff', size=56)

def sc_joke(img, d, t, D):
    bg(d, '#f2e6d0'); header(d, hexc('#6a5a3a'))
    # assiette + carte bancaire
    circle(d, 540, 680, 230, fill=hexc('#ffffff'), outline=hexc('#6a5a3a'), width=8)
    circle(d, 540, 680, 160, outline=hexc('#d8ccb8'), width=6)
    k = ease((t - 0.5) / 0.5)
    cy = 680 - 60 * (1 - k)
    d.rounded_rectangle([s(420), s(cy - 75), s(660), s(cy + 75)], radius=s(18), fill=hexc('#3a6ad0', int(255 * k)))
    d.rounded_rectangle([s(450), s(cy - 40), s(500), s(cy)], radius=s(6), fill=hexc('#ffd36b', int(255 * k)))
    line(d, [(450, cy + 35), (630, cy + 35)], '#ffffff', 8) if k > 0.5 else None
    f = ease((t - 2.0) / 0.3)
    if f > 0:
        line(d, [(330, 470), (750, 890)], '#ff4d5a', 22)
        line(d, [(750, 470), (330, 890)], '#ff4d5a', 22)
    text_block(img, ["On répète qu'on mange une carte bancaire de plastique par semaine.",
                     ("Très exagéré, disent les chercheurs. Votre carte, elle, se vide toute seule.", 2.0)], t, 1030, '#2b2010', size=60)

def sc_measure(img, d, t, D):
    bg(d, '#1a4a5a'); header(d, hexc('#a8e8f8'))
    # loupe qui balaie des particules
    bits(d, 540, 660, 260, t, n=30, rx=1.2, ry=0.8)
    x = 540 + 180 * math.sin(t * 1.2)
    circle(d, x, 620, 120, fill=hexc('#ffffff', 60), outline=hexc('#ffffff'), width=14)
    line(d, [(x + 85, 705), (x + 190, 810)], '#ffffff', 26)
    q = ease((t - 1.2) / 0.4)
    ctext_at(d, "?", x, 560, 110, '#ffd36b', FBK, q)
    text_block(img, ["Et les mesurer, c'est dur : le plastique du labo peut polluer les échantillons.",
                     ("Certains chiffres sont peut-être surestimés.", 2.3)], t, 1040, '#ffffff', size=62)

def sc_verdict(img, d, t, D):
    bg(d, '#0d0d14'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "À SURVEILLER", 330, 110, '#ffd36b', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "extinction : non", 500, 64, '#7fffb0', FB, ease((t - 0.9) / 0.4))
    text_block(img, ["Pour les scientifiques, les effets sur la santé restent incertains et très étudiés.",
                     ("Mais aucune étude ne prédit la fin de l'humanité.", 2.2)], t, 1010, '#ffffff', size=62)

sc_title = scene_title(["PLASTIQUE", "EN NOUS ?"], "Scénario d'extinction n°72", color='#1f6a8a')
sc_end = scene_end("Bref : le plastique ne nous effacera pas. Il durera longtemps… comme vos impôts.", color='#1f6a8a')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_break, 4.4), (sc_size, 4.0), (sc_everywhere, 5.0),
    (sc_production, 4.6), (sc_blood, 4.6), (sc_boom, 5.4), (sc_joke, 4.8), (sc_measure, 4.8),
    (sc_verdict, 4.6), (sc_end, 4.2),
]
