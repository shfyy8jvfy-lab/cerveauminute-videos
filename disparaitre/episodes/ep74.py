"""Épisode 74 — La cyberattaque géante qui coupe l'électricité partout.
Sources :
- CISA, alerte IR-ALERT-H-16-056-01 (25 févr. 2016) et Wikipédia « 2015 Ukraine power grid hack » / CFR Cyber Operations
  Tracker : le 23 décembre 2015, des pirates prennent le contrôle à distance de systèmes de trois distributeurs ukrainiens ;
  environ 225 000 clients privés de courant pendant plusieurs heures ; le courant est rétabli en passant en mode manuel.
  Première cyberattaque confirmée ayant provoqué une panne d'électricité.
- Lloyd's & Cambridge Centre for Risk Studies, « Business Blackout » (juillet 2015), recoupé par NBC News et
  Insurance Journal : scénario imaginaire d'une cyberattaque sur le réseau du nord-est des États-Unis ; 15 États +
  Washington, 93 millions de personnes sans courant ; coût de 243 milliards à plus de 1 000 milliards de dollars.
- Euronews (17 juin 2025), NBC News, rapport final ENTSO-E (2026) : la panne géante de l'Espagne et du Portugal du
  28 avril 2025 vient d'une surtension et d'une réaction en chaîne techniques ; le gouvernement espagnol a écarté
  la piste d'une cyberattaque.
- Les réseaux électriques sont organisés par pays / grandes zones séparées (pas de réseau mondial unique).
"""
from engine import *

EPISODE = 74
BOOM_SCENE = 7
LEGENDE = """Épisode 74 : et si des pirates éteignaient la lumière partout ? 💡💻

Ce n'est pas que de la science-fiction : le 23 décembre 2015, des pirates ont coupé le courant à environ 225 000 clients en Ukraine, pendant quelques heures (CISA). Mais il n'existe pas d'interrupteur mondial : chaque pays a ses réseaux, et on sait rallumer à la main.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #cybersecurite #blackout #electricite #piratage #science #vulgarisation #apocalypse"""

YEL = '#ffd84a'

# ---------- petits dessins ----------
def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def bulb(d, cx, cy, sc=1.0, on=1.0, glow=True, t=0.0):
    """L'ampoule, fil rouge de l'épisode. on = 0 (éteinte) à 1 (allumée)."""
    r = 150 * sc
    if glow and on > 0.05:
        for k in range(4, 0, -1):
            rr = r + k * 45 * sc + 10 * sc * math.sin(t * 4)
            circle(d, cx, cy, rr, fill=hexc(YEL, int(28 * on)))
    lit = tuple(int(a + (b - a) * on) for a, b in zip((90, 90, 104), (255, 216, 74)))
    col = '#%02x%02x%02x' % lit
    circle(d, cx, cy, r, fill=hexc(col))
    d.rounded_rectangle([s(cx - 70 * sc), s(cy + r - 30 * sc), s(cx + 70 * sc), s(cy + r + 50 * sc)], radius=s(12 * sc), fill=hexc(col))
    for i in range(3):
        y = cy + r + 60 * sc + i * 36 * sc
        d.rounded_rectangle([s(cx - 64 * sc), s(y), s(cx + 64 * sc), s(y + 26 * sc)], radius=s(10 * sc), fill=hexc('#9a9aa8'))
    # filament
    fc = '#ff8a2a' if on > 0.5 else '#55556a'
    line(d, [(cx - 50 * sc, cy + 40 * sc), (cx - 25 * sc, cy - 20 * sc), (cx, cy + 30 * sc), (cx + 25 * sc, cy - 20 * sc), (cx + 50 * sc, cy + 40 * sc)], fc, max(4, 9 * sc))

def pylon(d, x, y, h=260, col='#dfe6f0'):
    line(d, [(x - 50, y), (x, y - h), (x + 50, y)], col, 9)
    line(d, [(x - 70, y - h + 60), (x + 70, y - h + 60)], col, 9)
    line(d, [(x - 55, y - h + 120), (x + 55, y - h + 120)], col, 9)
    line(d, [(x - 32, y - 70), (x + 32, y - 70)], col, 7)

def screen(d, cx, cy, w=230, h=160, col='#1a1a22', fr='#cfd6e0'):
    d.rounded_rectangle([s(cx - w), s(cy - h), s(cx + w), s(cy + h)], radius=s(24), fill=hexc(fr))
    d.rounded_rectangle([s(cx - w + 22), s(cy - h + 22), s(cx + w - 22), s(cy + h - 22)], radius=s(14), fill=hexc(col))
    d.rounded_rectangle([s(cx - 30), s(cy + h), s(cx + 30), s(cy + h + 50)], radius=s(6), fill=hexc(fr))
    d.rounded_rectangle([s(cx - 110), s(cy + h + 45), s(cx + 110), s(cy + h + 65)], radius=s(8), fill=hexc(fr))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#14122a'); header(d, hexc('#c8c0ff'))
    flick = 1.0 if t < 1.5 else (0.25 if int(t * 9) % 3 == 0 else 1.0)
    bulb(d, 540, 520, 0.85, on=flick, t=t)
    k = ease((t - 1.3) / 0.4)
    for i, ch in enumerate("01101"):
        ctext_at(d, ch, 250 + i * 145, 900 - 20 * math.sin(t * 3 + i), 54, '#7fffb0', FBK, k * 0.9)
    text_block(img, ["Et si des pirates éteignaient la lumière… partout ?"], t, 1090, '#ffffff', size=80)

def sc_grid(img, d, t, D):
    bg(d, '#0f3a5a'); header(d, hexc('#a8d8ff'))
    # centrale -> pylônes -> ampoule
    d.rounded_rectangle([s(90), s(640), s(260), s(860)], radius=s(16), fill=hexc('#cfd6e0'))
    d.rounded_rectangle([s(130), s(520), s(180), s(650)], radius=s(10), fill=hexc('#cfd6e0'))
    circle(d, 160, 480 - 30 * ((t * 0.8) % 1), 30 + 20 * ((t * 0.8) % 1), fill=hexc('#ffffff', int(160 * (1 - (t * 0.8) % 1))))
    pylon(d, 420, 860); pylon(d, 640, 860)
    line(d, [(260, 680), (350, 660), (420, 660), (570, 680), (640, 660), (760, 670)], '#ffd84a', 5)
    # petite lueur qui voyage le long de la ligne
    p = (t * 0.6) % 1
    circle(d, 260 + 500 * p, 672 - 8 * math.sin(p * 9), 14, fill=hexc(YEL))
    bulb(d, 880, 560, 0.55, on=ease((t - 0.8) / 0.6), t=t)
    text_block(img, ["Le courant voyage dans un réseau : centrales, lignes, transformateurs."], t, 1080, '#ffffff', size=70)

def sc_computers(img, d, t, D):
    bg(d, '#1d4a2a'); header(d, hexc('#b8f0c8'))
    screen(d, 540, 560)
    bulb(d, 540, 555, 0.45, on=1.0, glow=False)
    k = ease((t - 1.6) / 0.4)
    if k > 0:
        d.rounded_rectangle([s(640), s(380), s(860), s(470)], radius=s(20), fill=hexc('#ff4d5a', int(255 * k)))
        ctext_at(d, "PIRATÉ", 750, 395, 50, '#ffffff', FBK, k)
    text_block(img, ["Ce réseau est piloté par des ordinateurs.", ("Et un ordinateur… ça se pirate.", 1.5)], t, 1080, '#ffffff', size=72)

def sc_ukraine(img, d, t, D):
    bg(d, '#14325e'); header(d, hexc('#ffe9a0'))
    # rangée de maisons qui s'éteignent une à une
    for i in range(5):
        x = 170 + i * 185
        off = ease((t - 1.4 - i * 0.25) / 0.3)
        d.polygon([(s(x - 70), s(640)), (s(x), s(570)), (s(x + 70), s(640))], fill=hexc('#e0e6f0'))
        d.rectangle([s(x - 60), s(640), s(x + 60), s(780)], fill=hexc('#e0e6f0'))
        wc = tuple(int(a + (b - a) * off) for a, b in zip((255, 216, 74), (40, 44, 60)))
        d.rectangle([s(x - 30), s(670), s(x + 30), s(720)], fill=wc + (255,))
    ctext_at(d, "23 DÉC. 2015", 540, 400, 80, YEL, FBK, ease((t - 0.2) / 0.4))
    text_block(img, ["Ça s'est déjà produit : en Ukraine, des pirates ont coupé le courant à environ 225 000 clients."], t, 1040, '#ffffff', size=66)

def sc_manual(img, d, t, D):
    bg(d, '#5a3a14'); header(d, hexc('#ffe0b0'))
    # gros levier qu'on remonte à la main
    d.rounded_rectangle([s(330), s(380), s(750), s(900)], radius=s(30), fill=hexc('#3a2a14'))
    k = ease((t - 0.8) / 0.8)
    ang = math.radians(-60 + 120 * k)
    x2, y2 = 540 + 220 * math.sin(ang), 640 + 220 * math.cos(ang)
    line(d, [(540, 640), (x2, y2)], '#cfd6e0', 30)
    circle(d, x2, y2, 46, fill=hexc('#ff4d5a'))
    circle(d, 540, 640, 36, fill=hexc('#9a9aa8'))
    bulb(d, 860, 440, 0.38, on=ease((t - 1.6) / 0.4), t=t)
    text_block(img, ["Le courant est revenu en quelques heures.", ("Des techniciens ont tout rallumé… à la main.", 1.6)], t, 1060, '#ffffff', size=70)

def sc_lloyds(img, d, t, D):
    bg(d, '#4a1438'); header(d, hexc('#ffc0e0'))
    # carte de points lumineux qui s'éteignent
    random.seed(7)
    pts = [(random.uniform(160, 920), random.uniform(380, 900)) for _ in range(70)]
    for i, (x, y) in enumerate(pts):
        off = ease((t - 1.0 - (x - 160) / 760 * 1.6) / 0.3)
        a = int(255 * (1 - off * 0.85))
        circle(d, x, y, 12, fill=hexc(YEL, a))
    kk = ease((t - 2.4) / 0.4)
    if kk > 0:
        d.rounded_rectangle([s(150), s(560), s(930), s(720)], radius=s(30), fill=hexc('#2a0820', int(235 * kk)))
    ctext_at(d, "93 MILLIONS", 540, 570, 110, '#ffffff', FBK, kk)
    text_block(img, ["Des assureurs ont imaginé pire : 93 millions d'Américains sans courant.", ("(Un scénario de Lloyd's, en 2015.)", 2.2)], t, 1040, '#ffffff', size=64)

def sc_boom(img, d, t, D):
    bg(d, '#050508'); header(d, hexc('#6a6a78'))
    k = ease((t - 0.5) / 0.3)
    bulb(d, 540, 600, 1.0, on=1 - k, t=t)
    if k > 0.9:
        for i in range(8):
            a = i * math.pi / 4
            r1, r2 = 250 + 40 * ((t * 3) % 1), 300 + 40 * ((t * 3) % 1)
            line(d, [(540 + r1 * math.cos(a), 600 + r1 * math.sin(a)), (540 + r2 * math.cos(a), 600 + r2 * math.sin(a))], '#ff4d5a', 10)
    text_block(img, ["Clic.", ("Plus de lumière. Plus de frigo. Plus de wifi.", 1.0)], t, 1090, '#ffffff', size=76)

def sc_joke(img, d, t, D):
    bg(d, '#f2e6d0'); header(d, hexc('#6a5a3a'))
    # téléphone à 3 %
    d.rounded_rectangle([s(380), s(330), s(700), s(930)], radius=s(50), fill=hexc('#2a2a36'))
    d.rounded_rectangle([s(405), s(380), s(675), s(880)], radius=s(30), fill=hexc('#ffffff'))
    d.rounded_rectangle([s(470), s(560), s(610), s(650)], radius=s(12), outline=hexc('#2a2a36'), width=s(8))
    d.rectangle([s(610), s(590), s(625), s(620)], fill=hexc('#2a2a36'))
    blink = 1 if int(t * 3) % 2 == 0 else 0.3
    d.rectangle([s(480), s(570), s(486), s(640)], fill=hexc('#ff4d5a', int(255 * blink)))
    ctext_at(d, "3 %", 540, 680, 70, '#ff4d5a', FBK, 1)
    text_block(img, ["Le vrai drame : votre téléphone à 3 %.", ("Et le chargeur qui ne sert plus à rien.", 1.6)], t, 1060, '#2b2010', size=70)

def sc_noswitch(img, d, t, D):
    bg(d, '#0e3a3a'); header(d, hexc('#a8f0e0'))
    # îlots séparés, chacun avec sa petite ampoule
    isl = [(260, 520, 130), (560, 470, 110), (820, 560, 120), (380, 800, 120), (720, 820, 100)]
    for i, (x, y, r) in enumerate(isl):
        k = ease((t - 0.2 - i * 0.2) / 0.4)
        d.ellipse([s(x - r * 1.3 * k), s(y - r * k), s(x + r * 1.3 * k), s(y + r * k)], fill=hexc('#2f9a7a'))
        if k > 0.8:
            bulb(d, x, y - 20, 0.22, on=1.0, glow=False)
    k = ease((t - 2.0) / 0.4)
    if k > 0:
        d.rounded_rectangle([s(440), s(270), s(640), s(340)], radius=s(16), fill=hexc('#ff4d5a', int(230 * k)))
        line(d, [(430, 260), (650, 350)], '#ffffff', 10)
    text_block(img, ["Mais il n'existe pas d'interrupteur mondial.", ("Chaque pays a ses réseaux, séparés en grandes zones.", 1.4)], t, 1060, '#ffffff', size=68)

def sc_iberia(img, d, t, D):
    bg(d, '#5a1a14'); header(d, hexc('#ffc8b0'))
    ctext_at(d, "28 AVRIL 2025", 540, 360, 72, YEL, FBK, ease((t - 0.2) / 0.4))
    # deux blocs : Espagne + Portugal qui s'éteignent puis se rallument
    off = ease((t - 0.8) / 0.4) * (1 - ease((t - 3.2) / 0.6))
    c = tuple(int(a + (b - a) * off) for a, b in zip((255, 216, 74), (60, 40, 40)))
    d.rounded_rectangle([s(260), s(520), s(400), s(860)], radius=s(26), fill=c + (255,))
    d.rounded_rectangle([s(420), s(500), s(820), s(860)], radius=s(30), fill=c + (255,))
    ctext_at(d, "PT", 330, 650, 56, '#ffffff', FBK, 1)
    ctext_at(d, "ES", 620, 640, 80, '#ffffff', FBK, 1)
    text_block(img, ["Espagne et Portugal plongés dans le noir.", ("Pas un piratage : une surtension en chaîne. Courant revenu en moins d'une journée.", 1.8)], t, 1040, '#ffffff', size=62)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "PANNE : POSSIBLE", 330, 80, '#ffb070', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "EXTINCTION : NON", 470, 80, '#7fffb0', FBK, ease((t - 0.9) / 0.4))
    bulb(d, 540, 760, 0.5, on=0.6 + 0.4 * math.sin(t * 3) ** 2, t=t)
    text_block(img, ["Une cyberattaque peut priver des millions de gens de courant pendant des heures ou des jours. Pas éteindre l'humanité."], t, 1030, '#ffffff', size=60)

sc_title = scene_title(["LE GRAND", "BLACKOUT"], "Scénario d'extinction n°74", color='#1a2a6a')
sc_end = scene_end("Bref : même en pleine panne, l'avis d'impôt trouvera votre boîte aux lettres.", color='#1a2a6a')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_grid, 4.0), (sc_computers, 3.8), (sc_ukraine, 4.6),
    (sc_manual, 4.2), (sc_lloyds, 4.8), (sc_boom, 3.2), (sc_joke, 4.0), (sc_noswitch, 4.4),
    (sc_iberia, 5.2), (sc_verdict, 5.0), (sc_end, 4.4),
]
