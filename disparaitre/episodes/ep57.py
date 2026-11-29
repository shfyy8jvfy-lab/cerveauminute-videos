"""Épisode 57 — La Terre boule de neige (quand la glace recouvrait presque tout).
Sources :
- Harvard SEAS (29/04/2026, « A new explanation for Snowball Earth ») : glaciation sturtienne d'environ
  717 à 660 millions d'années, durée 56 millions d'années ; alternance possible avec des phases chaudes.
- ConnectSci (29/04/2025, résumé d'une étude PNAS) : Cryogénien 720-635 Ma ; Sturtien 56 Ma ; Marinoen
  commencé vers 639 Ma, durée d'environ 4 millions d'années ; premiers fossiles de vie complexe après
  les deux épisodes (lien suggéré, non prouvé).
- LibreTexts, Historical Geology (Bentley et al.), 20.7 : la glace de mer renvoie ~92 % de la lumière
  (océan ~8 %) ; emballement au-delà d'environ 33° de latitude ; volcans sous la glace émettant du CO2,
  qui s'accumule faute d'altération des roches ; fonte rapide ; ~-50 °C de moyenne ; refuges (sources
  hydrothermales, polynies) ; modèle « slushball » préféré par une partie des géologues.
- Big Think (11/04/2023) : emballement par la glace claire ; débat boule dure / « slushball » ; refuges
  (mares de fonte, poches d'eau, sources hydrothermales) ; « pas d'extinction de masse » dans les fossiles.
Choix prudents : pas d'auteur du terme, pas de multiple de CO2, pas de durée chiffrée de la fonte,
« jusqu'à l'équateur (ou presque) » pour refléter le débat.
"""
from engine import *

EPISODE = 57
BOOM_SCENE = 5
LEGENDE = """Épisode 57 : quand la Terre était une boule de neige ❄️🌍

Il y a environ 717 millions d'années, la glace a recouvert la Terre presque jusqu'à l'équateur, pendant environ 56 millions d'années (Harvard). La glace renvoyait la lumière du Soleil, ce qui refroidissait encore plus la planète. Ce sont les volcans, avec leur CO₂, qui ont fini par tout faire fondre.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #snowballearth #glaciation #geologie #climat #science #vulgarisation #histoiredelaterre"""

# ---------- fil rouge : la Terre ----------
def earth(d, cx, cy, r, ice=0.0, a=255, cracks=0.0):
    """ice : 0 = calottes polaires seulement, 1 = entièrement gelée."""
    circle(d, cx, cy, r, fill=hexc('#2f7fd6', a))
    # continents simples
    for (dx, dy, rr) in [(-0.35, -0.1, 0.28), (0.3, 0.2, 0.22), (0.1, -0.35, 0.15)]:
        circle(d, cx + dx * r, cy + dy * r, rr * r, fill=hexc('#5fae5a', a))
    # glace depuis les pôles : bande blanche descendant de chaque côté
    lim = 0.12 + 0.88 * ice  # fraction du rayon couverte depuis chaque pôle
    ys = r * lim
    for sign in (-1, 1):
        y_edge = cy + sign * (r - ys)
        top, bot = (cy - r, y_edge) if sign < 0 else (y_edge, cy + r)
        # dessiner le disque blanc découpé : on approxime avec des tranches
        y = top
        while y < bot:
            hw = math.sqrt(max(0, r * r - (y - cy) ** 2))
            d.rectangle([s(cx - hw), s(y), s(cx + hw), s(y + 4)], fill=hexc('#f4fbff', a))
            y += 4
    if cracks > 0:
        for i in range(5):
            ang = i * 1.25
            ln = r * 0.6 * cracks
            line(d, [(cx, cy), (cx + ln * math.cos(ang), cy + ln * math.sin(ang))], '#2f7fd6', 8)

def sun(d, cx, cy, r, t, a=255):
    circle(d, cx, cy, r, fill=hexc('#ffd23f', a))
    for i in range(10):
        ang = i * math.pi / 5 + t * 0.6
        line(d, [(cx + (r + 12) * math.cos(ang), cy + (r + 12) * math.sin(ang)),
                 (cx + (r + 40) * math.cos(ang), cy + (r + 40) * math.sin(ang))], '#ffd23f', 8)

def volcano(d, cx, base, w, col='#6b4a3a'):
    d.polygon([(s(cx - w / 2), s(base)), (s(cx - w * 0.12), s(base - w * 0.6)),
               (s(cx + w * 0.12), s(base - w * 0.6)), (s(cx + w / 2), s(base))], fill=hexc(col))
    return base - w * 0.6

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#0f2238'); header(d, hexc('#9fd0ff'))
    earth(d, 540, 620, 260, ice=min(1, t / D * 1.1))
    text_block(img, ["Et si la Terre entière devenait une boule de glace ?"], t, 1080, '#ffffff', size=76)

def sc_cool(img, d, t, D):
    bg(d, '#183a5c'); header(d, hexc('#b8e0ff'))
    earth(d, 540, 620, 260, ice=0.05 + 0.3 * ease(t / D))
    text_block(img, ["Il y a environ 717 millions d'années, la Terre se refroidit.",
                     ("La glace avance depuis les pôles…", 1.6)], t, 1050, '#ffffff', size=66)

def sc_albedo(img, d, t, D):
    bg(d, '#28304f'); header(d, hexc('#ffe08a'))
    sun(d, 200, 400, 80, t)
    earth(d, 640, 700, 220, ice=0.45)
    for i in range(3):
        ph = (t * 0.7 + i / 3) % 1
        # rayon qui part du soleil, touche la glace, et repart
        if ph < 0.5:
            k = ph / 0.5
            x, y = 260 + (560 - 260) * k, 450 + (520 - 450) * k
        else:
            k = (ph - 0.5) / 0.5
            x, y = 560 + (980 - 560) * k, 520 - (520 - 330) * k
        circle(d, x, y, 16, fill=hexc('#ffd23f', int(255 * (1 - abs(ph - 0.5)))))
    text_block(img, ["La glace est blanche : elle renvoie la lumière du Soleil dans l'espace.",
                     ("Plus de glace → plus de froid → encore plus de glace.", 1.8)], t, 1040, '#ffffff', size=62)

def sc_equator(img, d, t, D):
    bg(d, '#1d4d5e'); header(d, hexc('#a8f0ff'))
    earth(d, 540, 620, 260, ice=0.5 + 0.42 * ease(t / D))
    line(d, [(240, 620), (840, 620)], '#ff6a4d', 5)
    text_block(img, ["La glace descend jusqu'à l'équateur…",
                     ("…ou presque : les géologues en débattent encore.", 1.6)], t, 1060, '#ffffff', size=66)

def sc_boom(img, d, t, D):
    bg(d, '#3a4a6a'); header(d, hexc('#dfefff'))
    sh = 6 * math.sin(t * 40) * ease(t / 1.0)
    earth(d, 440 + sh, 620, 250, ice=1.0)
    # thermomètre
    d.rounded_rectangle([s(800), s(380), s(860), s(820)], radius=s(30), fill=hexc('#ffffff'))
    circle(d, 830, 850, 55, fill=hexc('#4aa3ff'))
    lvl = 780 - 360 * (1 - ease(t / 2.0))
    d.rounded_rectangle([s(815), s(lvl), s(845), s(840)], radius=s(15), fill=hexc('#4aa3ff'))
    for i in range(14):
        x = (i * 83 + t * 60) % 1080; y = (i * 157 + t * 220) % 650 + 300
        circle(d, x, y, 7, fill=hexc('#ffffff', 200))
    text_block(img, ["Boule de neige complète.",
                     ("Température moyenne : environ −50 °C. Et ça dure des millions d'années.", 1.2)], t, 1050, '#ffffff', size=66)

def sc_life(img, d, t, D):
    bg(d, '#0d2a3a'); header(d, hexc('#8ff0d0'))
    d.rectangle([s(140), s(380), s(940), s(440)], fill=hexc('#f4fbff'))
    d.rectangle([s(140), s(440), s(940), s(920)], fill=hexc('#14476a'))
    # source chaude au fond
    d.polygon([(s(480), s(920)), (s(520), s(820)), (s(560), s(820)), (s(600), s(920))], fill=hexc('#3a2a24'))
    for i in range(5):
        ph = (t * 0.6 + i / 5) % 1
        circle(d, 540 + 20 * math.sin(i + t * 2), 810 - ph * 300, 14 + 10 * ph, fill=hexc('#ffb27a', int(220 * (1 - ph))))
    for i in range(6):
        x = 250 + i * 110 + 15 * math.sin(t * 2 + i); y = 700 + 30 * math.cos(t * 1.5 + i)
        circle(d, x, y, 12, fill=hexc('#7cf2a0'))
    text_block(img, ["Et la vie ? Elle s'accroche : sources chaudes au fond de l'océan, mares de fonte…",
                     ("Les fossiles ne montrent pas d'extinction de masse.", 2.0)], t, 1030, '#ffffff', size=60)

def sc_volcano(img, d, t, D):
    bg(d, '#4a2a1a'); header(d, hexc('#ffc59a'))
    earth(d, 230, 440, 110, ice=1.0, a=255)
    top = volcano(d, 540, 950, 420)
    for i in range(7):
        ph = (t * 0.5 + i / 7) % 1
        x = 540 + 60 * math.sin(i * 1.7) * ph; y = top - ph * 230
        circle(d, x, y, 30 + 40 * ph, fill=hexc('#8a8a8a', int(230 * (1 - ph))))
    text_block(img, ["Le sauveur : les volcans. Sous la glace, ils continuent de cracher du CO₂ (dioxyde de carbone)."],
               t, 1060, '#ffffff', size=62)

def sc_melt(img, d, t, D):
    bg(d, '#5a3a0f'); header(d, hexc('#ffe08a'))
    k = ease((t - 0.8) / (D - 1.0))
    earth(d, 540, 620, 260, ice=1.0 - 0.88 * k)
    text_block(img, ["Sans pluie ni roches pour l'absorber, le CO₂ s'accumule pendant des millions d'années.",
                     ("Effet de serre : la glace finit par fondre, et vite.", 2.0)], t, 1040, '#ffffff', size=60)

def sc_joke(img, d, t, D):
    bg(d, '#e8f4f8'); header(d, hexc('#2a6f8a'))
    d.rounded_rectangle([s(380), s(340), s(700), s(940)], radius=s(30), fill=hexc('#ffffff'), outline=hexc('#99aabb'), width=s(6))
    line(d, [(380, 560), (700, 560)], '#99aabb', 6)
    d.rounded_rectangle([s(650), s(420), s(670), s(500)], radius=s(8), fill=hexc('#99aabb'))
    d.rounded_rectangle([s(650), s(620), s(670), s(720)], radius=s(8), fill=hexc('#99aabb'))
    for i in range(4):
        y = 360 + i * 40 + 6 * math.sin(t * 3 + i)
        d.rounded_rectangle([s(400), s(y), s(630), s(y + 22)], radius=s(10), fill=hexc('#cfefff'))
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1
        circle(d, 450 + i * 70, 950 + ph * 60, 12, fill=hexc('#4aa3ff', int(255 * (1 - ph))))
    text_block(img, ["Vous trouvez long de dégivrer votre congélateur ?",
                     ("La Terre a mis 56 millions d'années.", 1.6)], t, 1060, '#12313d', size=64)

def sc_again(img, d, t, D):
    bg(d, '#1e2a5a'); header(d, hexc('#b8c8ff'))
    for i, x in enumerate((320, 760)):
        k = ease((t - 0.2 - i * 0.9) / 0.5)
        if k <= 0: continue
        earth(d, x, 620, 170, ice=1.0, a=int(255 * k))
        lab = ["1er : 56 M d'ans", "2e : ≈ 4 M d'ans"][i]
        f = font(FBK, 46); tw = f.getlength(lab) / S
        d.text((s(x - tw / 2), s(820)), lab, font=f, fill=hexc('#ffffff', int(255 * k)))
    text_block(img, ["Et ça a recommencé : vers 639 millions d'années, un deuxième épisode, plus court (environ 4 millions d'années)."],
               t, 1040, '#ffffff', size=58)

def sc_science(img, d, t, D):
    bg(d, '#123b2a'); header(d, hexc('#a8f0c0'))
    earth(d, 540, 600, 220, ice=0.1)
    for i in range(5):
        ang = t * 0.8 + i * 1.256
        circle(d, 540 + 290 * math.cos(ang), 600 + 290 * math.sin(ang), 22, fill=hexc('#7cf2a0'))
    text_block(img, ["Pour les scientifiques, c'est un épisode bien réel… du passé, pas une menace actuelle.",
                     ("Et juste après, les premiers fossiles de vie complexe apparaissent.", 2.2)], t, 1030, '#ffffff', size=58)

sc_title = scene_title(["BOULE DE", "NEIGE"], "Ça s'est vraiment passé · n°57", color='#1f5f8a')
sc_end = scene_end("Bref : la Terre a déjà gelé entièrement. Vos impôts, eux, ne gèlent jamais.", color='#1f5f8a')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_cool, 4.2), (sc_albedo, 4.8), (sc_equator, 4.0),
    (sc_boom, 4.4), (sc_life, 4.8), (sc_volcano, 4.4), (sc_melt, 4.8), (sc_joke, 3.8),
    (sc_again, 4.6), (sc_science, 5.0), (sc_end, 4.6),
]
