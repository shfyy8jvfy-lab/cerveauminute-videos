"""Épisode 81 — La fin du pétrole (et si on manquait d'énergie ?)
Sources :
- AIE (IEA), Oil 2025, résumé exécutif (juin 2025) : demande mondiale ≈ 103 millions de barils/jour en 2024,
  plateau vers 105,5 Mb/j à la fin de la décennie ; plus de 17 millions de voitures électriques vendues en 2024,
  plus de 20 millions attendues en 2025 (≈ 1 voiture vendue sur 4).
- AIE, Global Energy Review 2026 (pétrole) : croissance de la demande 2025 faible (+0,7 %), « décélération structurelle »,
  demande des transports qui plafonne.
- Encyclopædia Britannica, « Petroleum — Status of the world oil supply » : réserves prouvées ≈ 1 300 milliards de barils
  en 2007 (≈ 43 ans de consommation), passées à ≈ 1 700 milliards en 2015 grâce à l'exploration et aux pétroles
  non conventionnels.
- Christian Science Monitor (14 juil. 2014), d'après la BP Statistical Review : réserves = 53 ans de production.
- IEEE Spectrum (Vaclav Smil), « Peak Oil, a Specimen Case of Apocalyptic Thinking » : Hubbert prédit en 1956 un pic
  américain à la fin des années 1960 ; pic réel en 1970 ; la production américaine a ensuite dépassé ce record grâce
  au forage horizontal et à la fracturation (pétrole de schiste).
- Faits stables : 1 baril = 159 litres ; choc pétrolier de 1973 (embargo de l'OPEP, prix du baril multiplié par 4).
"""
from engine import *

EPISODE = 81
BOOM_SCENE = 8
LEGENDE = """Épisode 81 : la fin du pétrole 🛢️⛽

L'humanité brûle environ 100 millions de barils de pétrole par jour, et les réserves connues représentent « une cinquantaine d'années »… un chiffre qu'on répète depuis des décennies, car on en trouve toujours de nouvelles. Le pétrole ne s'arrêtera pas d'un coup : le vrai risque, c'est une pénurie brutale… ou le climat si on brûle tout.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #petrole #energie #picpetrolier #climat #science #vulgarisation #apocalypse"""

OIL = '#1a1a1a'

def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def barrel(d, cx, cy, sc, level=1.0, col='#2f6fd6', a=255, t=0):
    """Le baril, fil rouge de l'épisode. level = 0..1 (niveau de pétrole visible)."""
    w, h = 150 * sc, 210 * sc
    # contour
    d.rounded_rectangle([s(cx - w), s(cy - h), s(cx + w), s(cy + h)], radius=s(40 * sc), fill=hexc('#e8e8e8', int(a * 0.25)),
                        outline=hexc(col, a), width=s(12 * sc))
    # pétrole
    if level > 0.01:
        bot = cy + h - 14 * sc
        top = min(bot - 10 * sc, max(cy - h + 14 * sc, cy + h - 2 * h * level + 6 * sc * math.sin(t * 3)))
        d.rounded_rectangle([s(cx - w + 14 * sc), s(top), s(cx + w - 14 * sc), s(bot)],
                            radius=s(min(28 * sc, (bot - top) / 2)), fill=hexc(OIL, a))
    # cerclages
    for yy in (-0.45, 0.45):
        line(d, [(cx - w, cy + yy * h), (cx + w, cy + yy * h)], hexc(col, a), 12 * sc)

def drop(d, x, y, r, col=OIL, a=255):
    circle(d, x, y, r, fill=hexc(col, a))
    d.polygon([(s(x - r * 0.85), s(y - r * 0.5)), (s(x + r * 0.85), s(y - r * 0.5)), (s(x), s(y - r * 2.2))], fill=hexc(col, a))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#2a2a3a'); header(d, hexc('#d8d8f0'))
    barrel(d, 540, 640, 1.0, level=max(0, 0.8 - 0.8 * ease((t - 0.4) / 2.2)), t=t)
    # goutte qui tombe
    yy = 420 + ((t * 300) % 500)
    if t < 2.6: drop(d, 540, yy, 18, col='#ffcf5a')
    text_block(img, ["Et si un matin, il n'y avait plus une goutte de pétrole ?"], t, 1060, '#ffffff', size=74)

def sc_everywhere(img, d, t, D):
    bg(d, '#1f4a5a'); header(d, hexc('#c8ecf8'))
    barrel(d, 540, 640, 0.8, level=0.8, t=t)
    items = [("⛽", "carburant"), ("🧴", "plastique"), ("🌾", "engrais"), ("💊", "médicaments")]
    pos = [(230, 420), (850, 420), (230, 860), (850, 860)]
    for i, ((_, lab), (x, y)) in enumerate(zip(items, pos)):
        k = ease((t - 0.5 - i * 0.4) / 0.4)
        if k > 0:
            d.rounded_rectangle([s(x - 150), s(y - 45), s(x + 150), s(y + 45)], radius=s(45), fill=hexc('#ffcf5a', int(255 * k)))
            ctext_at(d, lab, x, y - 28, 44, '#1f2a30', FB, k)
            line(d, [(x + (-150 if x > 540 else 150), y), (540 + (x - 540) * 0.35, 640 + (y - 640) * 0.35)], hexc('#ffcf5a', int(160 * k)), 5)
    text_block(img, ["Le pétrole, ce n'est pas que l'essence.", ("Il sert aussi au plastique, aux engrais, aux médicaments…", 1.2)], t, 1060, '#ffffff', size=64)

def sc_conso(img, d, t, D):
    bg(d, '#5a2a1a'); header(d, hexc('#ffd8c8'))
    n = int(100 * ease((t - 0.2) / 1.6))
    ctext(d, f"{n} millions", 380, 120, '#ffcf5a', FBK, 1)
    ctext(d, "de barils par jour", 530, 56, '#ffd8c8', FB, ease((t - 0.4) / 0.4))
    for i in range(7):
        k = ease((t - 0.6 - i * 0.18) / 0.3)
        if k > 0: barrel(d, 150 + i * 130, 790, 0.24, level=0.9, col='#ffcf5a', a=int(255 * k))
    text_block(img, ["C'est ce que l'humanité consomme. Un baril, c'est 159 litres.", ("Imaginez la piscine.", 1.8)], t, 1040, '#ffffff', size=62)

def sc_reserves(img, d, t, D):
    bg(d, '#1a3a2a'); header(d, hexc('#c8f0d8'))
    barrel(d, 360, 640, 1.0, level=1 - 0.55 * ease((t - 0.6) / 2.6), t=t)
    ctext_at(d, "≈ 50 ans", 800, 560, 80, '#7fffb0', FBK, ease((t - 1.6) / 0.4))
    ctext_at(d, "au rythme actuel", 800, 670, 40, '#c8f0d8', FM, ease((t - 1.8) / 0.4))
    text_block(img, ["Réserves connues : environ 1 700 milliards de barils.", ("De quoi tenir une cinquantaine d'années.", 1.6)], t, 1060, '#ffffff', size=64)

def sc_twist(img, d, t, D):
    bg(d, '#3a2a5a'); header(d, hexc('#e0d0ff'))
    rows = [("2007", "43 ans"), ("2014", "53 ans"), ("2026", "≈ 50 ans")]
    for i, (yr, v) in enumerate(rows):
        k = ease((t - 0.3 - i * 0.5) / 0.4)
        y = 420 + i * 160
        if k > 0:
            d.rounded_rectangle([s(200), s(y), s(880), s(y + 120)], radius=s(30), fill=hexc('#5a4a8a', int(255 * k)))
            ctext_at(d, yr, 340, y + 30, 54, '#ffffff', FB, k)
            ctext_at(d, v, 680, y + 28, 58, '#ffe066', FBK, k)
    text_block(img, ["Sauf que ce « 50 ans » revient depuis des décennies.", ("On trouve de nouveaux gisements, et de meilleures techniques pour les exploiter.", 1.6)], t, 1010, '#ffffff', size=58)

def sc_hubbert(img, d, t, D):
    bg(d, '#0e2a3a'); header(d, hexc('#b8e8ff'))
    # axes
    line(d, [(160, 900), (920, 900)], '#b8e8ff', 6); line(d, [(160, 900), (160, 380)], '#b8e8ff', 6)
    p = ease((t - 0.2) / 2.2)
    pts = []
    for i in range(int(60 * p) + 1):
        x = 160 + i * 12.6
        u = (x - 540) / 170
        y = 900 - 380 * math.exp(-u * u)
        pts.append((x, y))
    if len(pts) > 1: line(d, pts, '#ffcf5a', 9)
    ctext_at(d, "1970", 540, 440, 46, '#ffcf5a', FB, ease((t - 1.2) / 0.3))
    # la remontée (schiste)
    k = ease((t - 2.4) / 1.0)
    if k > 0:
        q = [(700 + 200 * (i / 9) * k, 860 - 440 * ((i / 9) * k) ** 1.6) for i in range(10)]
        line(d, q, '#ff6f5a', 9)
        ctext_at(d, "schiste", 860, 360, 46, '#ff6f5a', FB, k)
    text_block(img, ["En 1956, le géologue Hubbert prédit le pic du pétrole américain. Il arrive en 1970…", ("…puis le pétrole de schiste a battu ce record.", 2.6)], t, 1010, '#ffffff', size=56)

def sc_shortage(img, d, t, D):
    bg(d, '#4a3a10'); header(d, hexc('#ffe8a8'))
    # pompe à essence
    d.rounded_rectangle([s(380), s(400), s(640), s(880)], radius=s(30), fill=hexc('#d8603a'))
    d.rounded_rectangle([s(420), s(450), s(600), s(580)], radius=s(16), fill=hexc('#ffffff'))
    price = 1 + 3 * ease((t - 0.4) / 1.8)
    ctext_at(d, f"x{price:.0f}" if price < 3.95 else "x4", 510, 480, 60, '#b3121b', FBK, 1)
    line(d, [(640, 520), (720, 520), (720, 760)], '#2a2a2a', 12)
    d.rounded_rectangle([s(700), s(740), s(760), s(800)], radius=s(10), fill=hexc('#2a2a2a'))
    ctext_at(d, "1973", 510, 640, 70, '#ffe8a8', FBK, ease((t - 0.2) / 0.4))
    text_block(img, ["En 1973, un embargo sur le pétrole a suffi à multiplier son prix par 4.", ("Files d'attente aux stations, économies d'énergie forcées.", 1.8)], t, 1030, '#ffffff', size=60)

def sc_boom(img, d, t, D):
    bg(d, '#200a10'); header(d, hexc('#ffb0b8'))
    barrel(d, 540, 520, 0.6, level=max(0, 0.5 - ease((t - 0.2) / 0.8)), col='#ff4d5a', t=t)
    # camion à l'arrêt + rayons vides
    k = ease((t - 1.0) / 0.5)
    d.rounded_rectangle([s(140), s(780), s(440), s(900)], radius=s(14), fill=hexc('#7a7a8a', int(255 * k)))
    d.rounded_rectangle([s(440), s(810), s(520), s(900)], radius=s(14), fill=hexc('#9a9aaa', int(255 * k)))
    for x in (200, 380, 480): circle(d, x, 910, 26, fill=hexc('#1a1a1a', int(255 * k)))
    k2 = ease((t - 1.6) / 0.5)
    for r in range(3):
        line(d, [(620, 780 + r * 60), (940, 780 + r * 60)], hexc('#c8a080', int(255 * k2)), 10)
    if k2 > 0: ctext_at(d, "VIDE", 780, 700, 44, '#ff4d5a', FBK, k2)
    text_block(img, ["Le vrai scénario catastrophe : une pénurie brutale.", ("Plus de camions, plus de tracteurs, plus d'engrais… plus de nourriture en rayon.", 1.6)], t, 1030, '#ffffff', size=60)

def sc_joke(img, d, t, D):
    bg(d, '#f6dff0'); header(d, hexc('#8a3a6a'))
    # vélo
    rot = t * 4
    for cx in (360, 720):
        circle(d, cx, 760, 120, outline=hexc('#3a0a2a'), width=10)
        for j in range(4):
            a = rot + j * math.pi / 4
            line(d, [(cx - 110 * math.cos(a), 760 - 110 * math.sin(a)), (cx + 110 * math.cos(a), 760 + 110 * math.sin(a))], '#8a3a6a', 4)
    line(d, [(360, 760), (500, 600), (720, 760)], '#d83a6a', 12)
    line(d, [(500, 600), (680, 600), (720, 760)], '#d83a6a', 12)
    line(d, [(500, 600), (470, 540)], '#3a0a2a', 10); line(d, [(440, 540), (510, 540)], '#3a0a2a', 12)
    line(d, [(680, 600), (690, 520)], '#3a0a2a', 10); line(d, [(660, 520), (730, 510)], '#3a0a2a', 12)
    k = ease((t - 1.6) / 0.3)
    if k > 0:
        for i in range(5):
            circle(d, 220 + i * 160, 420 + 20 * math.sin(t * 5 + i), 14 * k, fill=hexc('#ffcf5a'))
    text_block(img, ["Le grand gagnant de l'apocalypse :", ("le vieux vélo qui rouille au fond de votre garage.", 1.4)], t, 1030, '#3a0a2a', size=66)

def sc_science(img, d, t, D):
    bg(d, '#1a3a5a'); header(d, hexc('#c8e0ff'))
    # courbe de prix qui monte doucement
    line(d, [(180, 880), (900, 880)], '#c8e0ff', 6)
    p = ease((t - 0.2) / 2.0)
    pts = [(180 + i * 12, 860 - 330 * (i / 60) ** 2) for i in range(int(60 * p) + 1)]
    if len(pts) > 1: line(d, pts, '#ffcf5a', 9)
    ctext_at(d, "prix", 260, 420, 50, '#ffcf5a', FB, ease((t - 0.6) / 0.4))
    text_block(img, ["Mais il ne disparaîtra pas d'un coup.", ("Il deviendra plus cher et plus dur à extraire, petit à petit.", 1.4)], t, 1040, '#ffffff', size=64)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "1 sur 4", 360, 130, '#7fffb0', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "voitures neuves électriques (2025)", 520, 42, '#9a9aa8', FM, ease((t - 0.4) / 0.4))
    barrel(d, 540, 760, 0.45, level=0.5, col='#7fd88a', t=t)
    text_block(img, ["L'Agence internationale de l'énergie prévoit un plafond de la demande vers 2030.", ("Le vrai danger n'est pas d'en manquer : c'est le climat, si on brûle tout.", 2.0)], t, 1010, '#ffffff', size=56)

sc_title = scene_title(["LA FIN DU", "PÉTROLE"], "Scénario d'extinction n°81", color='#3a2a10')
sc_end = scene_end("Bref : il y aura peut-être moins de pétrole. Mais toujours des impôts. Sur l'essence, notamment.", color='#3a2a10')

SCENES = [
    (sc_hook, 3.4), (sc_title, 2.4), (sc_everywhere, 4.2), (sc_conso, 4.4), (sc_reserves, 4.4),
    (sc_twist, 4.6), (sc_hubbert, 4.8), (sc_shortage, 4.6), (sc_boom, 4.6), (sc_joke, 4.0),
    (sc_science, 4.2), (sc_verdict, 4.8), (sc_end, 4.6),
]
