"""Épisode 85 — La Grande Oxydation : quand l'oxygène a empoisonné la Terre.
Sources :
- Discover Magazine (« Earth's First Stable Dose of Oxygen Nearly Ended All Life ») et Space.com, d'après
  Poulton et al., Nature (29 mars 2021) : la Grande Oxydation commence vers 2,45 milliards d'années ; l'oxygène
  oscille jusqu'à environ 2,22 milliards d'années ; produit par les cyanobactéries (photosynthèse) ; toxique pour
  les microbes anaérobies ; Simon Poulton : « the biggest poisoning event of Earth's history » ; plusieurs
  glaciations pendant la période.
- HKUST Science Focus (« The Great Oxidation Event ») : atmosphère primitive sans oxygène (vapeur d'eau, CO2,
  méthane) ; l'oxygène a d'abord été absorbé par le fer dissous dans l'océan (formations de fer rubané, oxydes
  rouges) ; il remplace le méthane, la Terre se refroidit : glaciation huronienne ; mort de nombreux anaérobies,
  les survivants s'adaptent.
- D. Catling, « The Great Oxidation Event Transition » (Treatise on Geochemistry, 2014) : O2 < ~1 ppmv avant ;
  hausse vers 2,45-2,32 milliards d'années ; chute du méthane ; trois glaciations huroniennes (Canada).
- L'ampleur exacte de l'extinction des microbes reste discutée (peu de fossiles) : présentée comme telle.
- Aujourd'hui l'air contient environ 21 % d'oxygène.
"""
from engine import *

EPISODE = 85
BOOM_SCENE = 6
LEGENDE = """Épisode 85 : et si l'oxygène était un poison ? 🫁☠️

Il y a environ 2,4 milliards d'années, des bactéries vertes se sont mises à rejeter de l'oxygène. Pour les microbes de l'époque, c'était un gaz mortel : un géologue parle du « plus grand empoisonnement de l'histoire de la Terre » (Poulton et al., Nature, 2021). En bonus : des glaciations géantes. Et sans ça, nous ne serions pas là.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #oxygene #grandeoxydation #bacteries #histoiredelaterre #science #vulgarisation #evolution"""

ANA = '#b07ad8'     # le microbe d'avant (anaérobie), fil rouge
ANA_D = '#7a4aa8'
CYA = '#3ac87a'     # bactéries vertes

def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def microbe(d, cx, cy, r, t=0, sick=0.0, a=255, col=None):
    """Le petit microbe sans oxygène : une goutte qui ondule. sick 0..1 = il pâlit et se ratatine."""
    col = col or ANA
    k = 1 - 0.35 * sick
    r = r * k
    pts = []
    for i in range(28):
        ang = i / 28 * 2 * math.pi
        rr = r * (1 + 0.08 * math.sin(3 * ang + t * 4) * (1 - sick))
        pts.append((s(cx + rr * math.cos(ang)), s(cy + rr * 0.85 * math.sin(ang))))
    c = '#9a9aa8' if sick > 0.6 else col
    d.polygon(pts, fill=hexc(c, a))
    circle(d, cx - r * 0.25, cy - r * 0.15, r * 0.28, fill=hexc(ANA_D if sick < 0.6 else '#6a6a78', a))
    for i in range(5):  # petits cils
        ang = math.pi * (0.15 + i * 0.17)
        w = 0.25 * math.sin(t * 6 + i) * (1 - sick)
        x0, y0 = cx + r * math.cos(ang), cy + r * 0.85 * math.sin(ang)
        line(d, [(x0, y0), (x0 + r * 0.35 * math.cos(ang + w), y0 + r * 0.35 * math.sin(ang + w))], c, max(3, int(r * 0.06)))

def cyano(d, cx, cy, n, t, r=26, a=255):
    """Chaîne de bactéries vertes."""
    for i in range(n):
        x = cx + i * r * 1.8
        y = cy + 10 * math.sin(t * 2 + i * 0.8)
        circle(d, x, y, r, fill=hexc(CYA, a))
        circle(d, x - r * 0.3, y - r * 0.3, r * 0.3, fill=hexc('#9af0c0', a))

def o2(d, x, y, r=22, a=220):
    circle(d, x, y, r, outline=hexc('#ffffff', a), width=4)
    ctext_at(d, "O2", x, y - r * 0.6, int(r * 0.9), '#ffffff', FB, a / 255)

def water(d, top, col, t, amp=12):
    pts = [(0, 960)]
    for x in range(0, W + 40, 40):
        pts.append((x, top + amp * math.sin(x / 90 + t * 2)))
    pts.append((W, 960))
    d.polygon([(s(x), s(y)) for x, y in pts], fill=hexc(col))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#2a1a4a'); header(d, hexc('#e0c8ff'))
    microbe(d, 540, 620, 150, t)
    for i in range(6):
        u = (t * 0.35 + i / 6) % 1
        o2(d, 180 + i * 145, 940 - 560 * u, 24, int(200 * (1 - u)))
    text_block(img, ["Et si la pire pollution de l'histoire, c'était… l'oxygène ?"], t, 1080, '#ffffff', size=74)

def sc_early(img, d, t, D):
    bg(d, '#8a4a1a'); header(d, hexc('#ffe0c0'))
    # volcan + mer + microbes heureux
    d.polygon([(s(80), s(760)), (s(260), s(440)), (s(330), s(440)), (s(500), s(760))], fill=hexc('#4a2a10'))
    for i in range(3):
        u = (t * 0.5 + i / 3) % 1
        circle(d, 295 + 60 * u, 400 - 120 * u, 30 + 30 * u, fill=hexc('#c0a080', int(180 * (1 - u))))
    water(d, 760, '#3a6a6a', t)
    microbe(d, 640, 860, 55, t)
    microbe(d, 820, 880, 45, t + 1)
    ctext_at(d, "0 % d'oxygène", 760, 440, 56, '#ffe0c0', FBK, ease((t - 0.8) / 0.4))
    text_block(img, ["Il y a plus de 2,5 milliards d'années, l'air n'a pas d'oxygène.",
                     ("La Terre appartient à des microbes qui n'en ont pas besoin.", 1.6)], t, 1040, '#ffffff', size=60)

def sc_cyano(img, d, t, D):
    bg(d, '#1a6a4a'); header(d, hexc('#c8ffe0'))
    # soleil
    circle(d, 860, 400, 80 + 6 * math.sin(t * 3), fill=hexc('#ffd84a'))
    for i in range(8):
        ang = i / 8 * 2 * math.pi + t * 0.5
        line(d, [(860 + 100 * math.cos(ang), 400 + 100 * math.sin(ang)), (860 + 140 * math.cos(ang), 400 + 140 * math.sin(ang))], '#ffd84a', 8)
    k = ease((t - 0.2) / 0.8)
    cyano(d, 200, 720, int(1 + 5 * k), t, 34)
    if t > 1.6:
        for i in range(5):
            u = ((t - 1.6) * 0.5 + i / 5) % 1
            o2(d, 220 + i * 120, 680 - 300 * u, 22, int(230 * (1 - u)))
    microbe(d, 830, 800, 50, t)
    text_block(img, ["Puis des bactéries vertes apprennent à fabriquer leur énergie avec la lumière.",
                     ("Leur déchet ? L'oxygène (photosynthèse).", 1.8)], t, 1040, '#ffffff', size=58)

def sc_rust(img, d, t, D):
    bg(d, '#4a5a6a'); header(d, hexc('#e0ecf8'))
    # coupe de roche en bandes rouges et grises qui apparaissent
    n = int(1 + 8 * ease((t - 0.2) / 2.6))
    for i in range(n):
        y = 880 - i * 56
        d.rounded_rectangle([s(220), s(y - 50), s(860), s(y)], radius=s(12),
                            fill=hexc('#c0442a' if i % 2 == 0 else '#8a8a92'))
    microbe(d, 940, 400, 50, t)
    text_block(img, ["D'abord, cet oxygène fait rouiller le fer dissous dans les océans.",
                     ("On retrouve encore aujourd'hui ces roches rayées de rouille.", 1.6)], t, 1040, '#ffffff', size=60)

def sc_air(img, d, t, D):
    bg(d, '#2a5a9a'); header(d, hexc('#d0e4ff'))
    water(d, 820, '#1a3a6a', t)
    k = ease((t - 0.4) / 2.4)
    for i in range(int(4 + 22 * k)):
        x = 90 + (i * 137) % 900
        y = 360 + (i * 89) % 420 + 12 * math.sin(t * 2 + i)
        o2(d, x, y, 24, 220)
    microbe(d, 540, 880, 60, t, sick=0.2 * k)
    ctext_at(d, "-2,4 milliards d'années", 540, 300, 48, '#ffe58a', FBK, ease((t - 0.2) / 0.4))
    text_block(img, ["Vers -2,4 milliards d'années, le fer ne suffit plus à tout absorber.",
                     ("L'oxygène envahit l'air.", 1.6)], t, 1040, '#ffffff', size=62)

def sc_boom(img, d, t, D):
    bg(d, '#5a0a1a'); header(d, hexc('#ffc8d0'))
    k = ease((t - 0.4) / 2.6)
    for i in range(10):
        ang = i / 10 * 2 * math.pi + t * 0.6
        rr = 330 - 110 * k
        o2(d, 540 + rr * math.cos(ang), 640 + rr * 0.8 * math.sin(ang), 26, 230)
    microbe(d, 540, 640, 150, t, sick=k)
    ctext_at(d, "POISON", 540, 300, 64, '#ff8a8a', FBK, ease((t - 1.4) / 0.4))
    text_block(img, ["Pour les microbes d'avant, l'oxygène est un poison.",
                     ("Un géologue parle du « plus grand empoisonnement de l'histoire de la Terre ».", 1.6)], t, 1040, '#ffffff', size=58)

def sc_ice(img, d, t, D):
    bg(d, '#6aa8d0'); header(d, hexc('#0a2a4a'))
    # planète qui gèle
    k = ease((t - 1.0) / 2.4)
    circle(d, 540, 620, 260, fill=hexc('#2a6aa0'))
    cap = 260 * (0.25 + 0.6 * k)
    d.chord([s(280), s(360), s(800), s(880)], 270 - 90 * (0.25 + 0.6 * k) * 1.0, 270 + 90 * (0.25 + 0.6 * k) * 1.0, fill=hexc('#f4fbff'))
    d.chord([s(280), s(360), s(800), s(880)], 90 - 90 * (0.25 + 0.6 * k), 90 + 90 * (0.25 + 0.6 * k), fill=hexc('#f4fbff'))
    # méthane (bulles qui s'effacent)
    m = 1 - ease(t / 1.6)
    if m > 0.05:
        for i in range(5):
            circle(d, 180 + i * 180, 320 + 12 * math.sin(t * 3 + i), 28 * m, fill=hexc('#ff9a4a'))
    text_block(img, ["En prime, l'oxygène détruit le méthane, un gaz qui gardait la Terre au chaud.",
                     ("Résultat : des glaciations géantes.", 1.8)], t, 1040, '#0a2a4a', size=58)

def sc_joke(img, d, t, D):
    bg(d, '#f8e8a0'); header(d, hexc('#5a4008'))
    cyano(d, 260, 640, 4, t, 50)
    k = ease((t - 1.6) / 0.5)
    if k > 0:
        d.rounded_rectangle([s(640), s(480), s(900), s(800)], radius=s(20), fill=hexc('#ffffff'), outline=hexc('#5a4008'), width=s(5))
        ctext_at(d, "AMENDE", 770, 520, 46, '#c0442a', FBK, k)
        for j in range(4):
            line(d, [(680, 610 + j * 45), (860, 610 + j * 45)], '#c8b888', 6)
        ctext_at(d, "0 €", 770, 720, 50, '#5a4008', FB, ease((t - 2.4) / 0.4))
    text_block(img, ["Ces bactéries vertes : premières responsables d'une pollution mondiale.",
                     ("Elles n'ont jamais payé la moindre amende.", 1.6)], t, 1040, '#4a3008', size=60)

def sc_debate(img, d, t, D):
    bg(d, '#4a3a2a'); header(d, hexc('#f0dcc0'))
    # roche avec un tout petit fossile et une loupe
    d.rounded_rectangle([s(200), s(560), s(880), s(860)], radius=s(40), fill=hexc('#8a7058'))
    microbe(d, 560, 710, 26, 0, a=160)
    lx = 560 + 120 * math.sin(t * 1.2)
    circle(d, lx, 700, 110, outline=hexc('#ffffff'), width=10)
    line(d, [(lx + 78, 778), (lx + 170, 870)], '#ffffff', 18)
    ctext_at(d, "?", 760, 360, 110, '#ffd27a', FBK, ease((t - 1.6) / 0.4))
    text_block(img, ["Les scientifiques pensent qu'une foule de microbes a disparu.",
                     ("Mais combien ? Débat ouvert : les microbes laissent très peu de fossiles.", 1.6)], t, 1040, '#ffffff', size=58)

def sc_hide(img, d, t, D):
    bg(d, '#3a5a2a'); header(d, hexc('#e0f0c8'))
    # couche de vase où le microbe se cache, oxygène au-dessus
    for i in range(7):
        o2(d, 140 + i * 135, 420 + 20 * math.sin(t * 2 + i), 22, 200)
    d.rounded_rectangle([s(60), s(620), s(1020), s(940)], radius=s(30), fill=hexc('#5a3a1a'))
    k = ease((t - 0.3) / 1.2)
    microbe(d, 540, 560 + 230 * k, 70, t)
    text_block(img, ["Les survivants se sont cachés là où l'oxygène n'arrive pas.",
                     ("La vase, le fond des mers… et votre intestin.", 1.6)], t, 1040, '#ffffff', size=60)

def sc_verdict(img, d, t, D):
    bg(d, '#0a6a7a'); header(d, hexc('#c8f4ff'))
    # jauge d'oxygène qui monte jusqu'à 21 %
    k = ease((t - 0.4) / 2.0)
    d.rounded_rectangle([s(440), s(330), s(640), s(930)], radius=s(30), outline=hexc('#ffffff'), width=s(6))
    h = 560 * k
    d.rounded_rectangle([s(456), s(914 - h), s(624), s(914)], radius=s(20), fill=hexc('#7ae0ff'))
    ctext_at(d, "%d %%" % int(round(21 * k)), 820, 560, 76, '#ffffff', FBK, 1)
    cyano(d, 120, 880, 3, t, 24)
    text_block(img, ["Et nous ? Sans cette catastrophe, pas d'animaux, pas d'humains.",
                     ("Aujourd'hui, l'air contient 21 % d'oxygène. Merci les bactéries.", 1.6)], t, 1040, '#ffffff', size=60)

sc_title = scene_title(["GRANDE", "OXYDATION"], "Scénario d'extinction n°85 · c'est vraiment arrivé", color='#5a2a8a')
sc_end = scene_end("Bref : on respire le poison d'il y a 2,4 milliards d'années. Et vos impôts, eux, nous asphyxient toujours.", color='#5a2a8a')

SCENES = [
    (sc_hook, 3.4), (sc_title, 2.4), (sc_early, 4.4), (sc_cyano, 4.4), (sc_rust, 4.2), (sc_air, 4.2),
    (sc_boom, 4.6), (sc_ice, 4.4), (sc_joke, 4.0), (sc_debate, 4.4), (sc_hide, 4.2), (sc_verdict, 4.4),
    (sc_end, 4.6),
]
