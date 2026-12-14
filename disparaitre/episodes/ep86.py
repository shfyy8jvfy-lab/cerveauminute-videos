"""Épisode 86 — Mythe : HAARP qui contrôlerait la météo.
Sources :
- HAARP / University of Alaska Fairbanks, FAQ (haarp.gi.alaska.edu/faq) : émetteur radio haute fréquence pour
  étudier l'ionosphère, à Gakona (Alaska) ; 180 antennes sur 33 acres ; ~3,6 MW rayonnés (~10 MW consommés) ;
  ionosphère à partir de 60-80 km ; financé par l'US Air Force et la Navy de 1990 à 2014, géré par l'UAF depuis
  2015 ; « HAARP cannot control or manipulate weather » : ses fréquences ne sont pas absorbées dans la troposphère
  ni la stratosphère ; les effets disparaissent en moins d'une seconde à 10 minutes ; journées portes ouvertes.
- UAF News, « An attempt to demystify the mysterious » : un chercheur la décrit comme « the world's largest ham
  radio » ; rumeurs (séismes, caribous qui marchent à reculons…) ; en 2012, environ 250 000 $ par an de
  chauffage l'hiver, l'armée voulait s'en débarrasser ; portes ouvertes.
- Full Fact (2025), fact-check « Hurricane Melissa HAARP » : affirmation fausse ; 10 MW maximum, l'équivalent
  d'une ou deux éoliennes modernes ; un gros ouragan dépense des centaines de fois plus de puissance que toute la
  capacité de production électrique de la planète (Dr Ciarán Beggan).
- Science Feedback et USA Today (fact-checks) : HAARP ne peut pas créer de catastrophes naturelles.
- La météo se joue dans la troposphère, sous ~10-15 km d'altitude (fait de base).
"""
from engine import *

EPISODE = 86
BOOM_SCENE = 7
LEGENDE = """Épisode 86 : HAARP, la machine à ouragans ? 📡🌀

Sur internet, on accuse ces 180 antennes d'Alaska de fabriquer ouragans et séismes. En vrai, c'est un émetteur radio qui étudie le haut du ciel (l'ionosphère), à plus de 60 km, bien au-dessus de la météo. Sa puissance maximale : environ une ou deux éoliennes. Un gros ouragan dépense des centaines de fois plus que toutes les centrales du monde (Full Fact, 2025). C'est un mythe.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #haarp #mythe #complot #meteo #ouragan #science #vulgarisation"""

ANT = '#e8e8f0'     # les antennes, fil rouge
WAVE = '#ffd84a'

def ctext_at(d, txt, cx, y, size, color, fpath=FB, alpha=1.0):
    f = font(fpath, size)
    d.text((s(cx) - f.getlength(txt) / 2, s(y)), txt, font=f, fill=hexc(color, int(255 * max(0, min(1, alpha)))))

def antenna(d, x, y, h, col=ANT, a=255):
    """Une antenne : un mât et une croix en haut."""
    w = max(2, int(h * 0.06))
    line(d, [(x, y), (x, y - h)], hexc(col, a), w)
    line(d, [(x - h * 0.35, y - h * 0.95), (x + h * 0.35, y - h * 0.75)], hexc(col, a), w)
    line(d, [(x - h * 0.35, y - h * 0.75), (x + h * 0.35, y - h * 0.95)], hexc(col, a), w)

def field(d, cx, by, rows=4, cols=7, h=70, n=None, col=ANT, ground='#3a4a3a'):
    """Le champ d'antennes en légère perspective."""
    d.polygon([(s(cx - 420), s(by + 20)), (s(cx + 420), s(by + 20)), (s(cx + 300), s(by - rows * 42)), (s(cx - 300), s(by - rows * 42))], fill=hexc(ground))
    k = 0
    for r in range(rows - 1, -1, -1):
        sc = 0.6 + 0.4 * (r + 1) / rows
        y = by - (rows - 1 - r) * 42
        span = 300 + 100 * (r + 1) / rows
        for c in range(cols):
            if n is not None and k >= n:
                return
            x = cx - span + c * (2 * span / (cols - 1))
            antenna(d, x, y, h * sc, col)
            k += 1

def waves(d, cx, by, t, top=320, col=WAVE, a=230, speed=0.6):
    """Ondes radio qui montent (arcs)."""
    for i in range(4):
        u = (t * speed + i / 4) % 1
        y = by - (by - top) * u
        r = 60 + 200 * u
        d.arc([s(cx - r), s(y - r * 0.4), s(cx + r), s(y + r * 0.4)], 200, 340, fill=hexc(col, int(a * (1 - u))), width=s(7))

def iono(d, y, t, col='#7af0d0', a=200):
    pts = [(x, y + 14 * math.sin(x / 70 + t * 2)) for x in range(0, W + 30, 30)]
    for k in range(3):
        line(d, [(px, py + k * 16) for px, py in pts], hexc(col, int(a * (1 - k * 0.3))), 8)

def cloud(d, x, y, r, col='#ffffff', a=255):
    for dx, dy, rr in ((-1.0, 0.2, 0.7), (0, 0, 1), (1.0, 0.2, 0.75), (0.5, -0.4, 0.7)):
        circle(d, x + dx * r, y + dy * r, rr * r, fill=hexc(col, a))

def hurricane(d, cx, cy, R, t, col='#e8f4ff'):
    for arm in range(4):
        pts = []
        for i in range(40):
            u = i / 39
            ang = arm * math.pi / 2 + u * 3.2 - t * 1.5
            rr = R * (0.12 + 0.88 * u)
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        line(d, pts, hexc(col), max(6, int(R * 0.12)))
    circle(d, cx, cy, R * 0.12, fill=hexc('#2a4a6a'))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#1a2a4a'); header(d, hexc('#c8dcff'))
    field(d, 540, 900, h=80)
    waves(d, 540, 760, t, 330)
    cloud(d, 260, 400, 60, '#8a9ab8'); cloud(d, 820, 360, 70, '#8a9ab8')
    text_block(img, ["Et si une forêt d'antennes en Alaska fabriquait les ouragans ?"], t, 1080, '#ffffff', size=74)

def sc_rumor(img, d, t, D):
    bg(d, '#5a1a3a'); header(d, hexc('#ffd0e4'))
    field(d, 540, 900, h=70, ground='#3a1a2a')
    labels = ["OURAGANS ?", "SÉISMES ?", "SÉCHERESSE ?", "MELISSA ?"]
    for i, l in enumerate(labels):
        k = ease((t - 0.3 - i * 0.6) / 0.3)
        if k > 0:
            x = 260 + (i % 2) * 560; y = 360 + (i // 2) * 150 + 6 * math.sin(t * 3 + i)
            d.rounded_rectangle([s(x - 230), s(y - 50), s(x + 230), s(y + 50)], radius=s(24), fill=hexc('#ffffff', int(240 * k)))
            ctext_at(d, l, x, y - 30, 48, '#8a1a4a', FBK, k)
    text_block(img, ["Sur internet, on accuse HAARP de tout : ouragans, séismes, sécheresses…",
                     ("En 2025, même l'ouragan Melissa, en Jamaïque.", 1.8)], t, 1040, '#ffffff', size=58)

def sc_what(img, d, t, D):
    bg(d, '#2a5a3a'); header(d, hexc('#d0f4dc'))
    n = int(1 + 27 * ease((t - 0.2) / 2.2))
    field(d, 540, 880, h=90, n=n, ground='#1a3a24')
    ctext_at(d, "180 antennes", 540, 360, 70, '#ffffff', FBK, ease((t - 0.6) / 0.4))
    text_block(img, ["En vrai, HAARP, c'est 180 antennes plantées dans un champ en Alaska.",
                     ("Surnom : « la plus grosse radio amateur du monde ».", 1.8)], t, 1040, '#ffffff', size=58)

def sc_up(img, d, t, D):
    bg(d, '#2a1a6a'); header(d, hexc('#dcd0ff'))
    iono(d, 420, t)
    ctext_at(d, "60 km et plus", 540, 300, 50, '#7af0d0', FB, ease((t - 0.6) / 0.4))
    field(d, 540, 930, rows=3, h=60)
    waves(d, 540, 820, t, 470, speed=0.8)
    text_block(img, ["Elle envoie des ondes radio tout en haut du ciel, à plus de 60 km.",
                     ("Dans l'ionosphère (une couche d'air électrisée).", 1.8)], t, 1040, '#ffffff', size=60)

def sc_weather(img, d, t, D):
    bg(d, '#3a7ab8'); header(d, hexc('#e0f0ff'))
    iono(d, 320, t, '#ffffff', 150)
    # zone météo en bas
    d.rounded_rectangle([s(40), s(540), s(1040), s(760)], radius=s(30), fill=hexc('#5c98cc'))
    ctext_at(d, "MÉTÉO : sous 15 km", 540, 460, 44, '#ffffff', FBK, ease((t - 0.4) / 0.4))
    cloud(d, 230, 660, 50); cloud(d, 850, 650, 55)
    field(d, 540, 930, rows=3, h=50, ground='#1a4a2a')
    # ondes qui traversent sans s'arrêter
    waves(d, 540, 870, t, 340, col='#ffd84a', speed=0.7)
    text_block(img, ["Problème : la météo se passe beaucoup plus bas, sous 15 km.",
                     ("Et ces ondes traversent cette couche sans la chauffer.", 1.6)], t, 1040, '#ffffff', size=60)

def sc_power(img, d, t, D):
    bg(d, '#4a6a2a'); header(d, hexc('#ecf8d0'))
    # deux éoliennes
    for i, x in enumerate((360, 720)):
        line(d, [(x, 900), (x, 520)], '#ffffff', 14)
        for b in range(3):
            ang = t * 3 + b * 2 * math.pi / 3 + i
            line(d, [(x, 520), (x + 170 * math.cos(ang), 520 + 170 * math.sin(ang))], '#ffffff', 12)
        circle(d, x, 520, 18, fill=hexc('#ffffff'))
    ctext_at(d, "= HAARP à fond", 540, 300, 58, '#ffe58a', FBK, ease((t - 1.6) / 0.4))
    text_block(img, ["Sa puissance maximale : environ 10 mégawatts.",
                     ("Autant qu'une ou deux éoliennes modernes.", 1.4)], t, 1040, '#ffffff', size=62)

def sc_boom(img, d, t, D):
    bg(d, '#0a2a4a'); header(d, hexc('#c8e4ff'))
    k = ease((t - 0.3) / 2.0)
    hurricane(d, 600, 660, 110 + 170 * k, t)
    antenna(d, 160, 900, 50, '#ffd84a')
    ctext_at(d, "HAARP", 160, 920, 30, '#ffd84a', FB, 1)
    ctext_at(d, "des centaines de fois plus", 540, 280, 50, '#ff9a8a', FBK, ease((t - 1.6) / 0.4))
    text_block(img, ["Un gros ouragan, lui, dépense des centaines de fois plus d'énergie…",
                     ("…que toutes les centrales électriques de la planète réunies.", 1.8)], t, 1040, '#ffffff', size=58)

def sc_fade(img, d, t, D):
    bg(d, '#6a3a8a'); header(d, hexc('#f0dcff'))
    k = ease((t - 0.6) / 2.4)
    iono(d, 420, t, '#ffd84a', int(230 * (1 - k)))
    iono(d, 420, t, '#7af0d0', int(200 * k))
    field(d, 540, 900, h=70, ground='#3a1a4a')
    ctext_at(d, "10 min max", 540, 560, 60, '#ffffff', FBK, ease((t - 1.2) / 0.4))
    text_block(img, ["Et son effet sur l'ionosphère s'efface vite.",
                     ("De moins d'une seconde à 10 minutes, selon l'altitude.", 1.4)], t, 1040, '#ffffff', size=62)

def sc_joke(img, d, t, D):
    bg(d, '#d8eef8'); header(d, hexc('#1a3a5a'))
    # neige + radiateur
    for i in range(24):
        x = (i * 97) % 1040 + 20
        y = 300 + ((t * 120 + i * 53) % 600)
        circle(d, x, y, 7, fill=hexc('#ffffff'))
    d.rounded_rectangle([s(340), s(560), s(740), s(860)], radius=s(30), fill=hexc('#c84a3a'))
    for j in range(5):
        line(d, [(390 + j * 75, 590), (390 + j * 75, 830)], '#e87a6a', 16)
    ctext_at(d, "250 000 $ / an", 540, 420, 64, '#1a3a5a', FBK, ease((t - 0.8) / 0.4))
    text_block(img, ["En 2012, chauffer le site l'hiver coûtait environ 250 000 dollars par an.",
                     ("Pour une machine à météo, c'est raté.", 1.8)], t, 1040, '#1a3a5a', size=58)

def sc_real(img, d, t, D):
    bg(d, '#7a5a1a'); header(d, hexc('#fff0c8'))
    field(d, 540, 880, h=70, ground='#4a3a10')
    # petit chapeau d'université (losange) au-dessus
    k = ease((t - 1.6) / 0.5)
    y = 420 - 20 * math.sin(t * 2)
    d.polygon([(s(540), s(y - 60)), (s(700), s(y)), (s(540), s(y + 60)), (s(380), s(y))], fill=hexc('#1a1a2a', int(255 * k)))
    line(d, [(700, y), (700, y + 90)], hexc('#ffd84a', int(255 * k)), 6)
    text_block(img, ["Ce qui est vrai : l'armée américaine l'a financé jusqu'en 2014, pour étudier la radio.",
                     ("Depuis 2015, c'est une université qui le gère.", 2.0)], t, 1040, '#ffffff', size=56)

def sc_open(img, d, t, D):
    bg(d, '#b84a2a'); header(d, hexc('#ffe0d0'))
    field(d, 540, 900, h=70, ground='#6a2a10')
    k = ease((t - 0.4) / 0.6)
    d.rounded_rectangle([s(260), s(330), s(820), s(500)], radius=s(30), fill=hexc('#ffffff', int(250 * k)))
    ctext_at(d, "PORTES OUVERTES", 540, 380, 56, '#b84a2a', FBK, k)
    text_block(img, ["Et le « secret » est très mal gardé :",
                     ("HAARP organise des journées portes ouvertes.", 1.2)], t, 1040, '#ffffff', size=62)

def sc_verdict(img, d, t, D):
    bg(d, '#0a5a5a'); header(d, hexc('#c8fff4'))
    field(d, 540, 900, h=70, ground='#0a3a3a')
    waves(d, 540, 760, t, 360, col='#7af0d0')
    k = ease((t - 1.2) / 0.4)
    ctext_at(d, "MYTHE", 540, 330, 90, '#ffd84a', FBK, k)
    text_block(img, ["Verdict des scientifiques : impossible.",
                     ("HAARP observe le ciel. Il ne le commande pas.", 1.4)], t, 1040, '#ffffff', size=64)

sc_title = scene_title(["MYTHE :", "HAARP"], "Scénario d'extinction n°86 · théorie farfelue", color='#2a3a8a')
sc_end = scene_end("Bref : aucune antenne ne pilote la pluie. Vos impôts, eux, tombent sans prévenir.", color='#2a3a8a')

SCENES = [
    (sc_hook, 3.4), (sc_title, 2.4), (sc_rumor, 4.6), (sc_what, 4.4), (sc_up, 4.4), (sc_weather, 4.4),
    (sc_power, 3.8), (sc_boom, 4.8), (sc_fade, 4.0), (sc_joke, 4.6), (sc_real, 4.6), (sc_verdict, 3.8),
    (sc_end, 4.6),
]
