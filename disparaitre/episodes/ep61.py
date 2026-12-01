"""Épisode 61 — Les prions : des maladies presque impossibles à détruire.
Sources :
- CDC, « About variant Creutzfeldt-Jakob disease » (maj. 13/05/2024) : maladie cérébrale rare et mortelle causée
  par un prion (« misfolded proteins that clump together in brain tissue ») ; liée à la consommation de viande de
  vaches atteintes d'ESB (« maladie de la vache folle ») ; 233 cas dans le monde depuis sa découverte, la grande
  majorité au Royaume-Uni ; toujours mortelle une fois les symptômes apparus ; incubation de plusieurs années.
- National CJD Research & Surveillance Unit (Université d'Édimbourg), « Current data on variant CJD cases
  worldwide » : 230 cas primaires + 3 secondaires (transfusion) ; Royaume-Uni 178 ; France 29.
- CDC, « About Chronic Wasting Disease » (maj. 21/01/2026) : touche cerfs, élans, orignaux ; signalée chez des
  cerfs sauvages dans 36 États américains ; « CWD infections in people have never been reported ».
- Washington State Dept. of Health, « Prion Infection Control » (2026) : prions « highly resistant to standard
  decontamination and sterilization methods » ; certains instruments doivent être jetés / incinérés ; « no
  evidence that normal social or routine contact with a CJD patient represents a risk ».
Choix prudents : pas de taux d'incidence chiffré ; pas de détail de protocole de stérilisation.
"""
from engine import *

EPISODE = 61
BOOM_SCENE = 8
LEGENDE = """Épisode 61 : les prions, l'ennemi qui n'est même pas vivant 🧠🌀

Un prion, c'est une simple protéine mal pliée, sans ADN, qui pousse les protéines normales à se plier de travers. Il résiste aux méthodes de stérilisation habituelles. La « vache folle » a causé 233 cas humains dans le monde, dont 29 en France (CDC, Université d'Édimbourg). Mais ça ne s'attrape pas par simple contact, et ça reste très rare.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #prions #vachefolle #cerveau #biologie #science #vulgarisation #santé"""

# ---------- fil rouge : la protéine (un collier de perles plié) ----------
def protein(d, cx, cy, mis, t, scale=1.0, good='#7fd0ff', bad='#ff4d6a', a=255, n=12):
    """mis = 0 : protéine bien pliée (vague régulière) ; 1 : pelote tordue."""
    mis = max(0.0, min(1.0, mis))
    pts = []
    for i in range(n):
        x0 = cx + (i - (n - 1) / 2) * 30 * scale
        y0 = cy + 45 * scale * math.sin(i * 1.05 + t * 1.5)
        ang = i * 2.39 + t * 0.8
        r = (14 + 5.5 * i) * scale
        x1 = cx + r * math.cos(ang)
        y1 = cy + r * math.sin(ang)
        pts.append((x0 + (x1 - x0) * mis, y0 + (y1 - y0) * mis))
    gc, bc = hexc(good), hexc(bad)
    col = tuple(int(gc[j] + (bc[j] - gc[j]) * mis) for j in range(3)) + (a,)
    line(d, pts, col, 8 * scale)
    for (x, y) in pts:
        circle(d, x, y, 13 * scale, fill=col)

def brain(d, cx, cy, col='#f5a3b8', holes=0.0, t=0.0):
    c = hexc(col)
    d.ellipse([s(cx - 300), s(cy - 210), s(cx + 300), s(cy + 210)], fill=c)
    dark = hexc('#c86a85')
    line(d, [(cx, cy - 200), (cx, cy + 200)], dark, 8)
    for k in range(4):
        y = cy - 130 + k * 85
        for side in (-1, 1):
            pts = [(cx + side * (30 + j * 26), y + 18 * math.sin(j * 1.3 + k)) for j in range(10)]
            line(d, pts, dark, 7)
    rng = random.Random(7)
    nh = int(18 * holes)
    for i in range(nh):
        hx = cx + rng.uniform(-230, 230); hy = cy + rng.uniform(-150, 150)
        circle(d, hx, hy, rng.uniform(16, 32), fill=hexc('#3a0a18'))

def cow(d, cx, cy, a=255):
    w = hexc('#f4f1ea', a); k = hexc('#2a2a2a', a)
    d.rounded_rectangle([s(cx - 220), s(cy - 110), s(cx + 160), s(cy + 90)], radius=s(60), fill=w)
    for (x, y, r) in ((-120, -30, 50), (40, 20, 40), (100, -60, 30)):
        circle(d, cx + x, cy + y, r, fill=k)
    for x in (-180, -100, 60, 130):
        d.rounded_rectangle([s(cx + x - 18), s(cy + 60), s(cx + x + 18), s(cy + 220)], radius=s(12), fill=w)
    d.rounded_rectangle([s(cx + 140), s(cy - 190), s(cx + 290), s(cy - 40)], radius=s(50), fill=w)
    d.rounded_rectangle([s(cx + 200), s(cy - 110), s(cx + 300), s(cy - 30)], radius=s(35), fill=hexc('#f7b6c2', a))
    circle(d, cx + 190, cy - 140, 12, fill=k)
    line(d, [(cx + 150, cy - 185), (cx + 120, cy - 230)], '#e8d9b0', 14)
    line(d, [(cx + 260, cy - 185), (cx + 290, cy - 230)], '#e8d9b0', 14)

def deer(d, cx, cy, col='#c98a4a'):
    c = hexc(col)
    d.ellipse([s(cx - 170), s(cy - 70), s(cx + 150), s(cy + 70)], fill=c)
    for x in (-130, -80, 80, 120):
        line(d, [(cx + x, cy + 40), (cx + x, cy + 230)], col, 18)
    line(d, [(cx + 120, cy - 30), (cx + 190, cy - 170)], col, 40)
    d.ellipse([s(cx + 160), s(cy - 220), s(cx + 270), s(cy - 150)], fill=c)
    ant = '#e8d9b0'
    line(d, [(cx + 190, cy - 215), (cx + 160, cy - 320), (cx + 120, cy - 360)], ant, 10)
    line(d, [(cx + 166, cy - 300), (cx + 210, cy - 350)], ant, 10)
    line(d, [(cx + 225, cy - 215), (cx + 250, cy - 320), (cx + 300, cy - 360)], ant, 10)
    line(d, [(cx + 246, cy - 300), (cx + 210, cy - 340)], ant, 10)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#160b1e'); header(d, hexc('#ff9ab0'))
    pulse = 1.0 + 0.08 * math.sin(t * 5)
    protein(d, 540, 630, 1.0, t, scale=2.4 * pulse)
    text_block(img, ["Et si le pire danger…", ("…n'était même pas vivant ?", 1.0)], t, 1080, '#ffffff', size=82)

def sc_fold(img, d, t, D):
    bg(d, '#13294a'); header(d, hexc('#9fc2ff'))
    for i, y in enumerate((440, 640, 840)):
        k = ease((t - 0.2 - i * 0.3) / 0.5)
        if k > 0: protein(d, 540, y, 0.0, t + i, scale=1.6 * k)
    text_block(img, ["Votre corps est plein de protéines.",
                     ("Comme des origamis : c'est leur forme qui fait leur travail.", 1.2)], t, 1050, '#ffffff', size=68)

def sc_prion(img, d, t, D):
    bg(d, '#2a1640'); header(d, hexc('#d2b8ff'))
    k = ease((t - 0.8) / 1.4)
    protein(d, 540, 600, k, t, scale=2.2)
    ctext(d, "pas de virus · pas de bactérie · pas d'ADN", 880, 42, '#d2b8ff', FM, ease((t - 2.0) / 0.4))
    text_block(img, ["Un prion, c'est une protéine… mal pliée.",
                     ("Juste une forme de travers.", 1.6)], t, 1060, '#ffffff', size=74)

def sc_chain(img, d, t, D):
    bg(d, '#3a1430'); header(d, hexc('#ffb3d6'))
    for i in range(4):
        x = 180 + i * 240
        mis = ease((t - 0.3 - i * 0.75) / 0.6) if i > 0 else 1.0
        protein(d, x, 520 + (i % 2) * 220, mis, t + i, scale=0.95)
    text_block(img, ["Elle touche une protéine normale… et la plie de travers.",
                     ("Qui en plie une autre. Puis une autre.", 1.6)], t, 1060, '#ffffff', size=66)

def sc_brain(img, d, t, D):
    bg(d, '#2b0f1a'); header(d, hexc('#ffb3c4'))
    brain(d, 540, 640, holes=ease((t - 0.8) / 2.6), t=t)
    text_block(img, ["Ces protéines tordues s'entassent dans le cerveau…",
                     ("…qui finit troué comme une éponge.", 1.6)], t, 1060, '#ffffff', size=68)

def sc_sterile(img, d, t, D):
    bg(d, '#103a3a'); header(d, hexc('#a0f0e0'))
    d.rounded_rectangle([s(260), s(380), s(820), s(900)], radius=s(40), outline=hexc('#cfe9ec'), width=s(14))
    for i in range(5):
        x = 330 + i * 105
        pts = [(x + 14 * math.sin(j * 0.9 + t * 7 + i), 860 - j * 30) for j in range(9)]
        line(d, pts, '#ff9a5a', 7)
    protein(d, 540, 560 + 15 * math.sin(t * 3), 1.0, t, scale=1.5)
    text_block(img, ["Le pire : les prions résistent aux méthodes de stérilisation habituelles.",
                     ("À l'hôpital, certains instruments finissent… incinérés.", 1.7)], t, 1030, '#ffffff', size=62)

def sc_cow(img, d, t, D):
    bg(d, '#3d5a1e'); header(d, hexc('#d8f0a0'))
    d.rectangle([s(100), s(860), s(980), s(900)], fill=hexc('#2c4214'))
    cow(d, 470 + 6 * math.sin(t * 2), 650)
    k = ease((t - 1.2) / 0.4)
    if k > 0: protein(d, 820, 420, 1.0, t, scale=0.8 * k)
    text_block(img, ["Années 1990 : la « vache folle ».",
                     ("Des gens ont mangé du bœuf contaminé par un prion.", 1.2)], t, 1060, '#ffffff', size=68)

def sc_boom(img, d, t, D):
    bg(d, '#5a0f18'); header(d, hexc('#ffb3a0'))
    rng = random.Random(3)
    for i in range(10):
        x = rng.choice((rng.uniform(90, 190), rng.uniform(890, 990))); y = rng.uniform(340, 940)
        protein(d, x, y, 1.0, t + i, scale=0.5, a=70)
    k = ease(t / 1.6)
    ctext(d, str(int(233 * k)), 440, 230, '#ffd0c0', FBK, ease(t / 0.3))
    ctext(d, "cas humains dans le monde", 720, 48, '#ffd0c0', FM, ease((t - 0.4) / 0.4))
    ctext(d, "dont 29 en France", 800, 48, '#ffffff', FB, ease((t - 1.4) / 0.4))
    text_block(img, ["BOUM : une maladie toujours mortelle,",
                     ("qui peut dormir des années avant de se réveiller.", 1.8)], t, 1050, '#ffffff', size=66)

def sc_deer(img, d, t, D):
    bg(d, '#4a3018'); header(d, hexc('#ffd9a0'))
    deer(d, 330, 720)
    k = ease((t - 0.3) / 0.4)
    f1, f2 = font(FBK, 160), font(FM, 40)
    d.text((s(800) - f1.getlength("36") / 2, s(480)), "36", font=f1, fill=hexc('#ffd9a0', int(255 * k)))
    d.text((s(800) - f2.getlength("États") / 2, s(690)), "États", font=f2, fill=hexc('#ffd9a0', int(255 * k)))
    d.text((s(800) - f2.getlength("américains") / 2, s(740)), "américains", font=f2, fill=hexc('#ffd9a0', int(255 * k)))
    text_block(img, ["Aujourd'hui, une maladie à prions touche les cerfs aux États-Unis.",
                     ("Aucun humain contaminé à ce jour.", 1.8)], t, 1060, '#ffffff', size=64)

def sc_joke(img, d, t, D):
    bg(d, '#f3e6d3'); header(d, hexc('#8a5a3c'))
    wob = lambda i: 30 * math.sin(t * 3 + i * 1.7)
    pts = [(300 + wob(0), 400), (560, 350 + wob(1)), (800 + wob(2), 420), (760, 640 + wob(3)),
           (820 + wob(4), 860), (540, 820 + wob(5)), (270 + wob(6), 880), (330, 620 + wob(7))]
    d.polygon([(s(x), s(y)) for x, y in pts], fill=hexc('#9fc8e8'))
    for (x, y) in pts[::2]:
        circle(d, x, y, 22, fill=hexc('#ffffff'))
    line(d, [(400, 520), (520, 600), (660, 540), (600, 720), (460, 700)], '#6a9ac0', 8)
    text_block(img, ["Une forme pliée de travers qui gâche tout…",
                     ("…ah non, ça c'est mon drap-housse.", 1.6)], t, 1040, '#2b1a10', size=68)

def sc_science(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    k = ease((t - 0.2) / 0.4)
    ctext(d, "TRÈS RARE", 430, 130, '#7ff0b0', FBK, k)
    ctext(d, "ne s'attrape pas en serrant la main", 620, 44, '#9a9aa8', FM, ease((t - 0.8) / 0.4))
    ctext(d, "ni en toussant", 690, 44, '#9a9aa8', FM, ease((t - 1.0) / 0.4))
    text_block(img, [("Une maladie terrible… mais pas de quoi faire disparaître l'humanité.", 1.4)],
               t, 1060, '#ffffff', size=66)

sc_title = scene_title(["LES", "PRIONS"], "Risque réel mais rare · n°61", color='#7a1240')
sc_end = scene_end("Bref : vos protéines sont bien pliées. Votre déclaration d'impôts, beaucoup moins.", color='#7a1240')

SCENES = [
    (sc_hook, 3.0), (sc_title, 2.4), (sc_fold, 4.2), (sc_prion, 4.4), (sc_chain, 4.6),
    (sc_brain, 4.4), (sc_sterile, 4.6), (sc_cow, 4.2), (sc_boom, 5.0), (sc_deer, 4.4),
    (sc_joke, 4.6), (sc_science, 4.8), (sc_end, 4.4),
]
