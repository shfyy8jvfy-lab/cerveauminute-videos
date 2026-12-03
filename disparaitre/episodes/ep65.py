"""Épisode 65 — Mythe : la bombe d'antimatière du CERN.
Sources :
- CERN, « Antimatter » (home.cern/science/physics/antimatter) : l'usine à antimatière livre environ
  400 millions d'antiprotons par heure ; en un an, l'énergie correspondante serait d'environ 500 joules,
  « de quoi allumer une ampoule de 100 W pendant cinq secondes ».
- Live Science, « Will Antimatter Destroy the World? » : toute l'antimatière jamais produite au CERN ne ferait
  même pas bouillir une tasse de thé / allumerait une ampoule quelques minutes ; Rolf Landua (CERN) : fabriquer
  1 gramme prendrait environ 100 millions d'années ; une bombe H serait des milliers de fois plus puissante.
- Physics Today, « Are antimatter bombs for real? » : bombes d'antimatière façon Anges et Démons irréalistes ;
  production cumulée du CERN de l'ordre de 10 milliardièmes de gramme ; 1 livre ≈ 19 mégatonnes
  (donc 1 g ≈ 40 kilotonnes, environ 3 fois Hiroshima, ~15 kt) ; conservation dans le vide, loin des parois.
- Physics World / CERN (BASE-STEP), mars 2026 : 92 antiprotons transportés par camion dans un piège
  pendant 30 minutes, une première mondiale.
- Tomographie par émission de positons (TEP) : examen médical qui utilise des positons (anti-électrons),
  courant pour détecter des cancers.
Choix prudents : délai pour 1 gramme donné comme « plus de 100 millions d'années » (estimation la plus basse) ;
énergie d'1 g présentée comme « plus forte que Hiroshima ».
"""
from engine import *

EPISODE = 65
BOOM_SCENE = 6
LEGENDE = """Épisode 65 : la bombe d'antimatière du CERN 💣🔬

Dans le roman Anges et Démons, quelques miettes d'antimatière volées au CERN menacent le Vatican. En vrai, un an de production du CERN suffirait à peine à allumer une ampoule de 100 W pendant 5 secondes (CERN), et fabriquer 1 gramme prendrait plus de 100 millions d'années (Live Science). Mythe démonté.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #antimatière #cern #physique #mythe #science #vulgarisation #angesetdemons"""

BLUE, PINK = '#4fa3ff', '#ff5fa8'

# ---------- fil rouge : le piège à antimatière ----------
def particle(d, x, y, r, col, a=255):
    circle(d, x, y, r * 1.5, fill=hexc(col, int(a * 0.25)))
    circle(d, x, y, r, fill=hexc(col, a))
    circle(d, x - r * 0.3, y - r * 0.3, r * 0.3, fill=hexc('#ffffff', int(a * 0.7)))

def trap(d, cx, cy, t, n=5, w=360, h=220, glow=1.0, box='#d6dbe6'):
    """Capsule en verre avec deux aimants ; des points roses flottent au centre sans toucher les parois."""
    d.rounded_rectangle([s(cx - w / 2), s(cy - h / 2), s(cx + w / 2), s(cy + h / 2)], radius=s(h / 2),
                        outline=hexc(box), width=s(8))
    for sy in (-1, 1):
        d.rounded_rectangle([s(cx - w / 2 + 50), s(cy + sy * (h / 2 + 18) - 18), s(cx + w / 2 - 50), s(cy + sy * (h / 2 + 18) + 18)],
                            radius=s(12), fill=hexc('#8a93a6'))
    for i in range(n):
        x = cx + 60 * math.sin(t * 1.7 + i * 1.3)
        y = cy + 30 * math.sin(t * 2.3 + i * 2.1)
        particle(d, x, y, 12, PINK, int(255 * glow))

def bulb(d, cx, cy, on):
    circle(d, cx, cy, 170 + 60 * on, fill=hexc('#ffe680', int(110 * on)))
    circle(d, cx, cy, 130, fill=hexc('#fff2b0' if on > 0.5 else '#5a5a4a'))
    d.rounded_rectangle([s(cx - 60), s(cy + 110), s(cx + 60), s(cy + 220)], radius=s(14), fill=hexc('#9aa0aa'))
    for j in range(3):
        line(d, [(cx - 60, cy + 140 + j * 28), (cx + 60, cy + 140 + j * 28)], '#6a707a', 6)
    line(d, [(cx - 35, cy + 40), (cx - 15, cy - 20), (cx + 15, cy + 30), (cx + 35, cy - 10)], '#c08a30', 6)

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#101828'); header(d, hexc('#a9c3ff'))
    d.polygon([(s(0), s(950)), (s(260), s(620)), (s(470), s(950))], fill=hexc('#2a3a5a'))
    d.polygon([(s(380), s(950)), (s(700), s(560)), (s(1080), s(950))], fill=hexc('#22304c'))
    d.polygon([(s(640), s(630)), (s(700), s(560)), (s(760), s(630))], fill=hexc('#e8eef8'))
    trap(d, 540, 420, t, n=3, w=260, h=150, glow=0.6 + 0.4 * math.sin(t * 4) ** 2)
    text_block(img, ["Et si un labo, en Suisse, cachait de quoi faire sauter le monde ?"], t, 1060, '#ffffff', size=78)

def sc_mirror(img, d, t, D):
    bg(d, '#1d2f5a'); header(d, hexc('#b8ccff'))
    for y in range(330, 900, 40):
        line(d, [(540, y), (540, y + 20)], '#ffffff', 5)
    k = ease((t - 0.2) / 0.6)
    yy = 600 + 20 * math.sin(t * 2)
    particle(d, 330, yy, 70, BLUE, int(255 * k))
    particle(d, 750, yy, 70, PINK, int(255 * ease((t - 0.6) / 0.6)))
    f = font(FB, 44)
    d.text((s(330) - f.getlength("matière") / 2, s(720)), "matière", font=f, fill=hexc(BLUE, int(255 * k)))
    k2 = ease((t - 0.6) / 0.6)
    d.text((s(750) - f.getlength("antimatière") / 2, s(720)), "antimatière", font=f, fill=hexc(PINK, int(255 * k2)))
    text_block(img, ["L'antimatière, c'est le reflet de la matière : les mêmes particules, mais avec la charge électrique inversée."],
               t, 1040, '#ffffff', size=62)

def sc_flash(img, d, t, D):
    bg(d, '#3a1240'); header(d, hexc('#f0b8ff'))
    k = ease(t / 1.6)
    if t < 1.6:
        particle(d, 200 + 340 * k, 600, 60, BLUE)
        particle(d, 880 - 340 * k, 600, 60, PINK)
    else:
        f2 = ease((t - 1.6) / 0.5)
        fade = max(0, 1 - (t - 1.6) / 2.2)
        circle(d, 540, 600, 60 + 180 * f2, fill=hexc('#fff6d0', int(230 * fade)))
        for i in range(12):
            a = i * math.pi / 6 + t * 0.4
            r1, r2 = 100 + 120 * f2, 170 + 150 * f2
            line(d, [(540 + r1 * math.cos(a), 600 + r1 * math.sin(a)), (540 + r2 * math.cos(a), 600 + r2 * math.sin(a))],
                 hexc('#ffe680', int(255 * fade)), 10)
    text_block(img, ["Quand les deux se touchent, elles disparaissent…",
                     ("…et deviennent pure énergie (annihilation).", 1.7)], t, 1050, '#ffffff', size=66)

def sc_novel(img, d, t, D):
    bg(d, '#2b2418'); header(d, hexc('#ffdca0'))
    trap(d, 540, 560, t, n=4)
    sec = max(0, 59 - int(t * 3))
    ctext(d, f"00:{sec:02d}", 770, 90, '#ff5f5f', FBK, 0.6 + 0.4 * abs(math.sin(t * 3)))
    text_block(img, ["Dans le roman Anges et Démons, on vole un peu d'antimatière au CERN pour faire sauter le Vatican."],
               t, 1050, '#ffffff', size=64)

def sc_gram(img, d, t, D):
    bg(d, '#123a2a'); header(d, hexc('#a8f0c8'))
    trap(d, 300, 560, t, n=2, w=260, h=160)
    f = font(FB, 46)
    d.text((s(300) - f.getlength("1 gramme") / 2, s(700)), "1 gramme", font=f, fill=hexc('#ffffff'))
    k = ease((t - 0.6) / 0.6)
    line(d, [(470, 560), (470 + 120 * k, 560)], '#ffffff', 10)
    if k > 0.9:
        d.polygon([(s(600), s(530)), (s(640), s(560)), (s(600), s(590))], fill=hexc('#ffffff'))
    k2 = ease((t - 1.1) / 0.5)
    circle(d, 820, 560, 130 * k2, fill=hexc('#ffb347', int(200 * k2)))
    circle(d, 820, 560, 80 * k2, fill=hexc('#fff2b0', int(230 * k2)))
    ctext(d, "≈ 3 × Hiroshima", 830, 56, '#ffd27a', FBK, k2)
    text_block(img, ["Sur le papier, 1 gramme d'antimatière ferait une explosion plus forte que la bombe d'Hiroshima."],
               t, 1050, '#ffffff', size=64)

def sc_boom(img, d, t, D):
    bg(d, '#5a0f12'); header(d, hexc('#ffb3bd'))
    k = ease((t - 0.1) / 0.7)
    sh = 10 * math.sin(t * 50) * max(0, 1 - t / 1.2)
    for i, (r, c) in enumerate(((300, '#ff6a3d'), (210, '#ffb347'), (130, '#fff2b0'))):
        circle(d, 540 + sh, 620, r * k, fill=hexc(c, 220))
    text_block(img, ["BOUM.", ("Ça, c'est dans le roman.", 1.3)], t, 1100, '#ffffff', size=84)

def sc_bulb(img, d, t, D):
    bg(d, '#2a2a12'); header(d, hexc('#fff0a0'))
    on = 1.0 if 1.0 < t < 3.0 else 0.0
    bulb(d, 540, 560, on)
    if 1.0 < t < 3.0:
        ctext(d, f"{min(5, int((t - 1.0) * 2.5) + 1)} s", 330, 60, '#fff0a0', FBK)
    text_block(img, ["En vrai, un an de production du CERN suffit à allumer une ampoule…",
                     ("…pendant 5 secondes.", 1.6)], t, 1050, '#ffffff', size=66)

def sc_time(img, d, t, D):
    bg(d, '#0f2a3a'); header(d, hexc('#9fd8ff'))
    d.rounded_rectangle([s(140), s(560), s(940), s(640)], radius=s(40), outline=hexc('#9fd8ff'), width=s(6))
    w = 6 + 6 * ease(t / 3)
    d.rounded_rectangle([s(150), s(570), s(150 + w), s(630)], radius=s(30), fill=hexc(PINK))
    ctext(d, "0,000001 %", 680, 52, '#9fd8ff', FB, ease((t - 0.3) / 0.4))
    ctext(d, "objectif : 1 gramme", 460, 48, '#ffffff', FM, ease((t - 0.1) / 0.4))
    text_block(img, ["Pour fabriquer 1 seul gramme, il faudrait plus de 100 millions d'années."], t, 1050, '#ffffff', size=68)

def sc_truck(img, d, t, D):
    bg(d, '#1f3a1f'); header(d, hexc('#b8f0b8'))
    x = -200 + 260 * t
    x = min(x, 540) if t < 3.0 else 540 + (t - 3.0) * 220
    d.rectangle([s(0), s(860), s(1080), s(880)], fill=hexc('#3a5a3a'))
    d.rounded_rectangle([s(x - 300), s(560), s(x + 140), s(800)], radius=s(20), fill=hexc('#e8e8ec'))
    d.rounded_rectangle([s(x + 150), s(640), s(x + 290), s(800)], radius=s(24), fill=hexc('#f2b632'))
    d.rectangle([s(x + 190), s(660), s(x + 270), s(720)], fill=hexc('#bfe3ff'))
    for wx in (x - 220, x - 40, x + 220):
        circle(d, wx, 820, 45, fill=hexc('#222222')); circle(d, wx, 820, 18, fill=hexc('#888888'))
    trap(d, x - 80, 680, t, n=3, w=260, h=110)
    text_block(img, ["Et la garder ? Il faut un piège magnétique, dans le vide.",
                     ("En mars 2026, 92 particules d'antimatière ont fait 30 minutes de camion. Une première !", 1.8)],
               t, 1020, '#ffffff', size=60)

def sc_joke(img, d, t, D):
    bg(d, '#f3e6d3'); header(d, hexc('#8a5a3c'))
    d.rounded_rectangle([s(370), s(560), s(710), s(840)], radius=s(60), fill=hexc('#ffffff'), outline=hexc('#8a5a3c'), width=s(8))
    d.ellipse([s(690), s(620), s(800), s(760)], outline=hexc('#8a5a3c'), width=s(14))
    d.ellipse([s(380), s(560), s(700), s(610)], fill=hexc('#c98a4a'))
    for i in range(3):
        ph = (t * 0.5 + i * 0.33) % 1
        x0 = 460 + i * 80
        line(d, [(x0, 540 - ph * 120), (x0 + 20, 500 - ph * 120), (x0, 460 - ph * 120)], hexc('#b0a090', int(200 * (1 - ph))), 8)
    text_block(img, ["Toute l'antimatière jamais fabriquée ne ferait même pas bouillir l'eau d'un thé.",
                     ("Votre bouilloire est plus dangereuse.", 2.0)], t, 1020, '#2b1a10', size=62)

def sc_hospital(img, d, t, D):
    bg(d, '#123048'); header(d, hexc('#a8d8ff'))
    circle(d, 540, 600, 260, fill=hexc('#e8eef5'))
    circle(d, 540, 600, 150, fill=hexc('#123048'))
    d.rounded_rectangle([s(220), s(580), s(860), s(640)], radius=s(20), fill=hexc('#7fa8c8'))
    for i in range(6):
        a = i * math.pi / 3 + t * 1.5
        particle(d, 540 + 205 * math.cos(a), 600 + 205 * math.sin(a), 12, PINK)
    text_block(img, ["Bonus : l'antimatière sert déjà… à l'hôpital !",
                     ("Certains scanners s'en servent pour repérer les cancers.", 1.6)], t, 1040, '#ffffff', size=64)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "MYTHE", 420, 170, '#ff5fa8', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "aucune bombe cachée au CERN", 640, 48, '#9a9aa8', FM, ease((t - 0.6) / 0.4))
    text_block(img, [("Les physiciens sont formels : on en fabrique des millions de fois trop peu pour faire une bombe.", 1.0)],
               t, 1040, '#ffffff', size=62)

sc_title = scene_title(["LA BOMBE", "DU CERN"], "Scénario d'extinction n°65", color='#5a1f6e')
sc_end = scene_end("Bref : l'antimatière ne fera pas sauter la planète. Votre avis d'impôt, lui, arrivera pile à l'heure.", color='#5a1f6e')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_mirror, 4.0), (sc_flash, 4.0), (sc_novel, 4.4),
    (sc_gram, 4.0), (sc_boom, 3.2), (sc_bulb, 4.4), (sc_time, 3.8), (sc_truck, 5.0),
    (sc_joke, 4.0), (sc_hospital, 4.0), (sc_verdict, 4.0), (sc_end, 4.6),
]
