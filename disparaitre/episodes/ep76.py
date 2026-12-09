"""Épisode 76 — Mythe : le soleil noir et les trois jours de ténèbres
Sources :
- Wikipédia (en), « Three Days of Darkness » : prophétie catholique de trois jours et trois nuits de ténèbres
  sur toute la Terre ; seules des bougies bénies éclairent ; ne pas ouvrir les fenêtres ni sortir.
  Attribuée surtout à Anna Maria Taigi (morte en 1837), attribution douteuse ; lien avec Padre Pio = faux.
- Catholic Answers (Jimmy Akin), « Will There Be Three Days of Darkness? » : ce n'est pas un enseignement
  de l'Église (révélation privée, jamais approuvée) ; l'idée n'apparaît qu'en 1863-1864, des décennies après
  la mort d'Anna Maria Taigi ; preuves très faibles.
- EarthSky (1er déc. 2014) : rumeur « la NASA confirme des jours de noir total en décembre », partie d'un site
  satirique (Huzlers) ; démentie par NASA Earth Observatory ; aucune tempête solaire ne peut obscurcir la Terre,
  la Terre est toujours à moitié éclairée.
- PolitiFact (16 déc. 2020) et Check Your Fact : la rumeur revient (6 jours, 16-22 déc. 2020, « tempête solaire,
  poussière qui bloque 90 % du Soleil ») ; NASA : « aucune déclaration de ce genre » ; circule depuis près de 10 ans.
- Live Science / Scientific American : une éclipse totale de Soleil dure au maximum environ 7 min 30 ;
  IFLScience / IBTimes : le 2 août 2027, éclipse totale de plus de 6 minutes (la plus longue du siècle sur terre ferme).
"""
from engine import *

EPISODE = 76
BOOM_SCENE = 5
LEGENDE = """Épisode 76 : le soleil noir et les trois jours de ténèbres 🌑🕯️

Une vieille prophétie annonce trois jours de nuit totale sur toute la Terre, et depuis 2014 une fausse info « la NASA confirme 6 jours de noir » revient presque chaque année. La NASA a démenti : une tempête solaire fait des aurores, pas une panne de Soleil (EarthSky, PolitiFact). Le seul vrai « soleil noir », c'est l'éclipse totale : 7 min 30 au grand maximum.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #mythe #soleil #eclipse #fakenews #nasa #science #vulgarisation #apocalypse"""

SUN = '#ffd84a'

# ---------- petits dessins ----------
def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def sun(d, cx, cy, r, t=0.0, dark=0.0):
    """Le Soleil, fil rouge de l'épisode. dark = 0 (normal) à 1 (soleil noir)."""
    a = int(255 * (1 - dark))
    for i in range(12):
        ang = i * math.pi / 6 + t * 0.4
        r1, r2 = r * 1.25, r * (1.55 + 0.08 * math.sin(t * 4 + i))
        line(d, [(cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)), (cx + r2 * math.cos(ang), cy + r2 * math.sin(ang))], hexc('#ffb02a', a), 10)
    circle(d, cx, cy, r * 1.1, fill=hexc('#ffe9a0', int(120 * (1 - dark))))
    base = tuple(int(x + (y - x) * dark) for x, y in zip((255, 216, 74), (20, 18, 26)))
    circle(d, cx, cy, r, fill=base + (255,))
    if dark > 0.6:
        d.ellipse([s(cx - r - 6), s(cy - r - 6), s(cx + r + 6), s(cy + r + 6)], outline=hexc('#fff4d0', int(255 * (dark - 0.6) / 0.4)), width=s(6))

def candle(d, cx, base, t, h=200):
    d.rounded_rectangle([s(cx - 40), s(base - h), s(cx + 40), s(base)], radius=s(10), fill=hexc('#f4ecd8'))
    fl = 1 + 0.12 * math.sin(t * 13) + 0.06 * math.sin(t * 29)
    circle(d, cx, base - h - 40, 70 * fl, fill=hexc('#ffd84a', 60))
    d.ellipse([s(cx - 18), s(base - h - 70 * fl), s(cx + 18), s(base - h - 4)], fill=hexc('#ffb02a'))
    d.ellipse([s(cx - 8), s(base - h - 45 * fl), s(cx + 8), s(base - h - 8)], fill=hexc('#fff4c0'))

def earth(d, cx, cy, r, t, lit=True):
    circle(d, cx, cy, r, fill=hexc('#2a6ad0'))
    for (dx, dy, rr) in ((-0.3, -0.25, 0.32), (0.35, 0.2, 0.26), (-0.1, 0.45, 0.18)):
        x = cx + ((dx * r + t * 40) % (1.6 * r) - 0.8 * r)
        circle(d, x, cy + dy * r, rr * r, fill=hexc('#4ab86a'))
    if lit:
        # moitié nuit à droite
        d.pieslice([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], -90, 90, fill=hexc('#0a1028', 170))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#2a6ab0'); header(d, hexc('#d0e6ff'))
    sun(d, 540, 600, 170, t, dark=ease((t - 0.6) / 2.2))
    text_block(img, ["Et si demain matin, le Soleil restait noir… pendant trois jours ?"], t, 1080, '#ffffff', size=78)

def sc_prophecy(img, d, t, D):
    bg(d, '#4a2a6a'); header(d, hexc('#e8d0ff'))
    for i in range(3):
        k = ease((t - 0.4 - i * 0.5) / 0.4)
        x = 230 + i * 310
        d.rounded_rectangle([s(x - 120), s(420), s(x + 120), s(760)], radius=s(26), fill=hexc('#f4ecff', int(255 * max(0.2, k))))
        d.rectangle([s(x - 120), s(420), s(x + 120), s(490)], fill=hexc('#b3121b'))
        ctext_at(d, f"JOUR {i + 1}", x, 432, 40, '#ffffff', FB, 1)
        dk = ease((t - 1.6 - i * 0.4) / 0.6)
        d.rounded_rectangle([s(x - 100), s(520), s(x + 100), s(740)], radius=s(18), fill=hexc('#0a0612', int(255 * dk)))
        circle(d, x, 630, 50, fill=hexc(SUN, int(255 * (1 - dk))))
    text_block(img, ["Une vieille prophétie catholique annonce trois jours de nuit totale, sur toute la Terre."], t, 1060, '#ffffff', size=66)

def sc_candles(img, d, t, D):
    bg(d, '#14101e'); header(d, hexc('#c8b8e0'))
    # fenêtre fermée avec croix
    d.rounded_rectangle([s(560), s(380), s(940), s(820)], radius=s(12), outline=hexc('#5a5070'), width=s(14))
    line(d, [(750, 380), (750, 820)], '#5a5070', 10); line(d, [(560, 600), (940, 600)], '#5a5070', 10)
    k = ease((t - 1.6) / 0.4)
    line(d, [(600, 420), (900, 780)], hexc('#ff4a4a', int(255 * k)), 16)
    line(d, [(900, 420), (600, 780)], hexc('#ff4a4a', int(255 * k)), 16)
    candle(d, 300, 880, t)
    text_block(img, ["Seule lumière : des bougies bénies.", ("Et surtout, ne pas ouvrir la fenêtre.", 1.5)], t, 1060, '#ffffff', size=70)

def sc_origin(img, d, t, D):
    bg(d, '#6a4a2a'); header(d, hexc('#ffe0c0'))
    # un vieux parchemin
    d.rounded_rectangle([s(270), s(360), s(810), s(880)], radius=s(30), fill=hexc('#f0dcb0'))
    for i in range(6):
        w = 380 - (i % 3) * 60
        line(d, [(340, 470 + i * 60), (340 + w * ease((t - 0.2 - i * 0.12) / 0.4), 470 + i * 60)], '#8a6a40', 8)
    ctext_at(d, "1863", 540, 390, 56, '#6a3a10', FBK, 1)
    k = ease((t - 2.0) / 0.4)
    d.rounded_rectangle([s(560), s(760), s(900), s(850)], radius=s(16), fill=hexc('#b3121b', int(255 * k)))
    ctext_at(d, "PREUVES ?", 730, 775, 48, '#ffffff', FBK, k)
    text_block(img, ["On l'attribue à une mystique italienne morte en 1837…", ("…mais le texte n'apparaît qu'en 1863. Plutôt léger comme preuve.", 1.8)], t, 1030, '#ffffff', size=64)

def sc_boom(img, d, t, D):
    # la version Internet : le Soleil s'éteint d'un coup
    k = ease((t - 0.3) / 0.6)
    col = tuple(int(a + (b - a) * k) for a, b in zip((255, 180, 60), (44, 10, 22)))
    d.rectangle([0, 0, W * S, H * S], fill=col + (255,))
    header(d, hexc('#9a8a7a'))
    sun(d, 540, 520, 130, t, dark=k)
    # téléphone avec le titre choc
    p = ease((t - 1.0) / 0.5)
    y = 980 - 280 * p
    d.rounded_rectangle([s(220), s(y), s(860), s(y + 140)], radius=s(24), fill=hexc('#ffffff', int(255 * p)))
    ctext_at(d, "« LA NASA CONFIRME :", 540, y + 18, 40, '#b3121b', FBK, p)
    ctext_at(d, "6 JOURS DE NOIR TOTAL ! »", 540, y + 72, 40, '#1a1a1a', FBK, p)
    text_block(img, ["2014 : un site d'humour publie cette « info ».", ("Elle revient presque chaque année depuis. La NASA dément.", 1.8)], t, 1060, '#ffffff', size=64)

def sc_storm(img, d, t, D):
    bg(d, '#0e2a3a'); stars(d, t); header(d, hexc('#b8f0ff'))
    sun(d, 170, 600, 110, t)
    earth(d, 760, 640, 130, t, lit=False)
    # aurores autour des pôles
    for i in range(4):
        ph = t * 3 + i
        d.arc([s(760 - 150 - i * 6), s(470 - 30), s(760 + 150 + i * 6), s(470 + 40 + 6 * math.sin(ph))], 180, 360, fill=hexc(['#4aff9a', '#7affc8', '#a07aff', '#4aff9a'][i], 180), width=s(8))
    for i in range(6):
        x = 300 + ((t * 260 + i * 90) % 360)
        circle(d, x, 610 + 20 * math.sin(i), 8, fill=hexc('#ffb02a', 200))
    text_block(img, ["L'excuse : une tempête solaire qui cacherait le Soleil.", ("En vrai, une tempête solaire fait des aurores. Pas la nuit.", 1.8)], t, 1040, '#ffffff', size=64)

def sc_spin(img, d, t, D):
    bg(d, '#1a4a7a'); header(d, hexc('#d0e6ff'))
    sun(d, 150, 640, 90, t)
    earth(d, 680, 640, 230, t * 2.5, lit=True)
    text_block(img, ["La Terre tourne : il y a toujours une moitié en plein jour.", ("Pour tout éteindre, il faudrait éteindre le Soleil lui-même.", 1.8)], t, 1040, '#ffffff', size=64)

def sc_fuel(img, d, t, D):
    bg(d, '#c84a1a'); header(d, hexc('#ffe0c0'))
    sun(d, 360, 620, 160, t)
    # jauge de carburant presque pleine
    d.rounded_rectangle([s(680), s(380), s(840), s(860)], radius=s(30), outline=hexc('#ffffff'), width=s(10))
    k = ease((t - 0.4) / 1.4)
    top = 860 - 20 - 400 * k
    d.rounded_rectangle([s(700), s(top), s(820), s(840)], radius=s(20), fill=hexc('#7fffb0'))
    ctext_at(d, "PLEIN", 760, 300, 50, '#ffffff', FBK, ease((t - 1.2) / 0.4))
    text_block(img, ["Et il a encore environ 5 milliards d'années de carburant."], t, 1080, '#ffffff', size=70)

def sc_joke(img, d, t, D):
    k = ease((t - 1.8) / 0.3)
    bg(d, '#f0e6c8' if k < 0.5 else '#2a2620'); header(d, hexc('#6a5a3a'))
    circle(d, 540, 560, 150, fill=hexc('#ffe066' if k < 0.5 else '#5a5648'))
    d.rounded_rectangle([s(470), s(690), s(610), s(800)], radius=s(16), fill=hexc('#8a8a96'))
    if k < 0.5:
        for i in range(8):
            a = i * math.pi / 4
            line(d, [(540 + 190 * math.cos(a), 560 + 190 * math.sin(a)), (540 + 240 * math.cos(a), 560 + 240 * math.sin(a))], '#ffb02a', 10)
    tc = '#1a1408' if k < 0.5 else '#ffffff'
    text_block(img, ["Le seul vrai risque de passer trois jours dans le noir…", ("…c'est d'oublier de payer la facture d'électricité.", 1.9)], t, 1040, tc, size=66)

def sc_eclipse(img, d, t, D):
    bg(d, '#24104a'); stars(d, t); header(d, hexc('#b8c8ff'))
    p = ease(t / 2.2)
    sun(d, 540, 600, 160, t)
    circle(d, 180 + 360 * p, 600, 162, fill=hexc('#0a0a12'))
    if p > 0.97:
        d.ellipse([s(370), s(430), s(710), s(770)], outline=hexc('#fff4d0'), width=s(8))
    ctext_at(d, "max ≈ 7 min 30", 540, 262, 50, '#ffd84a', FBK, ease((t - 2.2) / 0.4))
    text_block(img, ["Le vrai « soleil noir », c'est l'éclipse totale : la Lune passe devant.", ("Quelques minutes, jamais trois jours.", 2.0)], t, 1040, '#ffffff', size=62)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "MYTHE", 360, 150, '#7fffb0', FBK, ease((t - 0.2) / 0.4))
    sun(d, 540, 760, 90, t)
    text_block(img, ["Aucune base scientifique. Et l'Église ne l'a jamais reconnue.", ("Prochaine vraie nuit en plein jour : l'éclipse du 2 août 2027. Plus de 6 minutes.", 1.6)], t, 1000, '#ffffff', size=60)

sc_title = scene_title(["SOLEIL", "NOIR"], "Scénario d'extinction n°76", color='#2a1a4a')
sc_end = scene_end("Bref : le Soleil ne s'éteindra pas trois jours. Vos impôts, eux, ne prennent jamais de pause.", color='#2a1a4a')

SCENES = [
    (sc_hook, 3.4), (sc_title, 2.4), (sc_prophecy, 4.2), (sc_candles, 4.2), (sc_origin, 4.6),
    (sc_boom, 4.8), (sc_storm, 4.8), (sc_spin, 4.4), (sc_fuel, 3.6), (sc_joke, 4.2),
    (sc_eclipse, 4.6), (sc_verdict, 5.0), (sc_end, 4.6),
]
