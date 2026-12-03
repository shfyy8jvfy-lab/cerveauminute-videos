"""Épisode 64 — Les éruptions limniques : le lac Nyos (Cameroun, 21 août 1986).
Sources :
- Britannica, « Lake Nyos disaster » : 21 août 1986, lac de cratère volcanique au Cameroun ; nuage de CO2
  d'origine magmatique ; 1 746 morts ; environ 3 000 bovins ; déclencheur possible : glissement de terrain,
  petite éruption ou petit séisme ; lac Monoun (1984) : 37 morts.
- Eos (AGU), « Cameroon's Lake Nyos gas burst: 30 years later » : 1 746 morts, plus de 3 000 têtes de bétail ;
  éruption limnique (le CO2 dissous sort brutalement de l'eau) ; tuyaux de dégazage installés par une équipe
  française ; lac jugé relativement sûr aujourd'hui.
- NASA Earth Observatory, « Lake Nyos, Cameroon » : CO2 venu du magma, accumulé au fond du lac ; gaz qui dévale
  les collines vers les vallées ; premier tuyau de dégazage en 2001, deux autres en 2011.
- Live Science, « Lake Kivu: the ticking time bomb » : environ 2 millions de riverains ; ~300 km³ de CO2 et
  ~60 km³ de méthane dissous ; extraction du méthane côté Rwanda depuis 2016.
Choix prudents : pas de vitesse ni de distance précises pour le nuage ; bilan arrondi « près de 1 750 ».
"""
from engine import *

EPISODE = 64
BOOM_SCENE = 6
LEGENDE = """Épisode 64 : le lac qui a relâché un nuage mortel 🏞️💨

Le 21 août 1986, le lac Nyos, au Cameroun, libère d'un coup le gaz carbonique accumulé au fond de ses eaux. Plus lourd que l'air, le nuage dévale les vallées : près de 1 750 personnes meurent (Britannica, Eos). Depuis 2001, des tuyaux dégazent le lac doucement, et le lac Kivu est surveillé de près.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #lacnyos #cameroun #volcan #géologie #catastrophe #science #vulgarisation"""

# ---------- fil rouge : le lac vu en coupe ----------
random.seed(64)
DOTS = [(random.uniform(-1, 1), random.uniform(0, 1), random.random()) for _ in range(70)]

def lake(d, t, gas=1.0, top_col='#4fa3d9', deep_col='#1d3f6e', hill='#3f6b3a', y_surf=520, y_bot=900, shake=0.0):
    """Coupe d'un lac de cratère : collines, eau claire en haut, eau lourde chargée de gaz en bas."""
    dx = shake
    # collines
    d.polygon([(s(0), s(y_surf - 140)), (s(170 + dx), s(y_surf)), (s(180 + dx), s(980)), (s(0), s(980))], fill=hexc(hill))
    d.polygon([(s(1080), s(y_surf - 140)), (s(910 + dx), s(y_surf)), (s(900 + dx), s(980)), (s(1080), s(980))], fill=hexc(hill))
    # cuvette
    basin = [(170 + dx, y_surf), (910 + dx, y_surf), (800 + dx, y_bot), (280 + dx, y_bot)]
    d.polygon([(s(x), s(y)) for x, y in basin], fill=hexc(top_col))
    ym = y_surf + (y_bot - y_surf) * 0.45
    xl = 170 + (280 - 170) * 0.45; xr = 910 - (910 - 800) * 0.45
    d.polygon([(s(xl + dx), s(ym)), (s(xr + dx), s(ym)), (s(800 + dx), s(y_bot)), (s(280 + dx), s(y_bot))], fill=hexc(deep_col))
    # gaz dissous (petits points)
    n = int(len(DOTS) * max(0, min(1, gas)))
    for (u, v, ph) in DOTS[:n]:
        y = ym + 20 + v * (y_bot - ym - 40)
        half = (xr - xl) / 2 - 40 - (y - ym) * 0.25
        x = 540 + dx + u * half + 6 * math.sin(t * 3 + ph * 6)
        circle(d, x, y, 7, fill=hexc('#cfe9ff', 200))
    # surface
    for i in range(6):
        x0 = 200 + i * 120 + (t * 30) % 120
        if x0 < 870:
            line(d, [(x0, y_surf + 2), (x0 + 50, y_surf + 2)], '#bfe3ff', 5)
    return ym

def house(d, x, y, col='#f2e0c0', roof='#a04a2a', a=255):
    d.rectangle([s(x - 45), s(y - 60), s(x + 45), s(y)], fill=hexc(col, a))
    d.polygon([(s(x - 60), s(y - 60)), (s(x), s(y - 110)), (s(x + 60), s(y - 60))], fill=hexc(roof, a))
    d.rectangle([s(x - 12), s(y - 35), s(x + 12), s(y)], fill=hexc('#5a3a20', a))

def bottle(d, cx, cy, t, shake=0.0, col='#7fd18a'):
    x = cx + shake
    d.rounded_rectangle([s(x - 90), s(cy - 150), s(x + 90), s(cy + 230)], radius=s(50), fill=hexc(col, 170))
    d.rectangle([s(x - 35), s(cy - 260), s(x + 35), s(cy - 140)], fill=hexc(col, 170))
    d.rectangle([s(x - 45), s(cy - 300), s(x + 45), s(cy - 255)], fill=hexc('#e0533d'))
    for i in range(14):
        ph = (t * 0.6 + i * 0.13) % 1
        bx = x - 60 + (i * 37) % 120 + 6 * math.sin(t * 5 + i)
        by = cy + 210 - ph * 340
        circle(d, bx, by, 8 + (i % 3) * 3, fill=hexc('#ffffff', 190))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#0f1f2b'); header(d, hexc('#9fd3ff'))
    circle(d, 820, 360, 60, fill=hexc('#f5efc8'))
    lake(d, t, gas=0.0, top_col='#2f6f9a', deep_col='#2f6f9a', hill='#21402a')
    text_block(img, ["Et si un lac tout calme pouvait vider un village… en une seule nuit ?"], t, 1060, '#ffffff', size=76)

def sc_soda(img, d, t, D):
    bg(d, '#2a1d4a'); header(d, hexc('#d2b8ff'))
    bottle(d, 540, 640, t)
    text_block(img, ["Au fond de certains lacs, l'eau ressemble à une bouteille de soda bien fermée.",
                     ("Pleine de bulles qui attendent.", 1.6)], t, 1040, '#ffffff', size=64)

def sc_magma(img, d, t, D):
    bg(d, '#3a1e2e'); header(d, hexc('#ffc2d8'))
    ym = lake(d, t, gas=ease(t / 3.0), y_surf=440, y_bot=780)
    d.rounded_rectangle([s(300), s(870), s(780), s(950)], radius=s(40), fill=hexc('#e0533d'))
    ctext(d, "magma", 885, 40, '#ffffff', FB)
    for i in range(5):
        ph = (t * 0.7 + i * 0.2) % 1
        circle(d, 420 + i * 60, 860 - ph * 90, 9, fill=hexc('#cfe9ff', int(255 * (1 - ph))))
    text_block(img, ["Au lac Nyos, au Cameroun, du gaz carbonique (CO2) monte du magma et se dissout dans l'eau du fond."], t, 1040, '#ffffff', size=62)

def sc_layers(img, d, t, D):
    bg(d, '#0e3a3a'); header(d, hexc('#8ff0d8'))
    lake(d, t, gas=1.0, top_col='#5cc0c8', deep_col='#123f5a', hill='#2c5a3a')
    k = ease((t - 0.4) / 2.5)
    d.rounded_rectangle([s(860), s(300), s(1010), s(440)], radius=s(20), fill=hexc('#ffffff'))
    a = math.pi * (1.1 - 0.9 * k)
    line(d, [(935, 400), (935 + 55 * math.cos(a), 400 - 55 * math.sin(a))], '#e0533d', 8)
    ctext(d, "pression", 455, 34, '#8ff0d8', FM)
    text_block(img, ["L'eau lourde du fond ne remonte jamais. Le gaz s'y accumule, année après année."], t, 1050, '#ffffff', size=66)

def sc_trigger(img, d, t, D):
    bg(d, '#3a2a12'); header(d, hexc('#ffd9a0'))
    k = ease((t - 0.4) / 0.9)
    shake = 8 * math.sin(t * 40) if 1.2 < t < 2.0 else 0
    lake(d, t, gas=1.0, top_col='#4f8fb0', deep_col='#1d3f6e', hill='#6b5a2a', shake=shake)
    rx, ry = 120 + 110 * k, 330 + 200 * k
    d.polygon([(s(rx - 50), s(ry)), (s(rx + 10), s(ry - 60)), (s(rx + 60), s(ry - 10)), (s(rx + 20), s(ry + 40))], fill=hexc('#8a7a6a'))
    text_block(img, ["21 août 1986. Quelque chose (peut-être un glissement de terrain) bouscule le lac."], t, 1050, '#ffffff', size=66)

def sc_boom(img, d, t, D):
    bg(d, '#4a0f14'); header(d, hexc('#ffb3bd'))
    k = ease((t - 0.3) / 0.8)
    lake(d, t, gas=1.0 - k, top_col='#7a9fb8', deep_col='#3a4f6e', hill='#3a2a2a', shake=6 * math.sin(t * 50) * (1 - k))
    for i in range(26):
        ph = (t * 1.3 + i * 0.07) % 1
        x = 540 + (i % 9 - 4) * 38 + 30 * math.sin(i * 2.1 + t * 4)
        y = 520 - ph * 260 * k
        circle(d, x, y, (14 + (i % 4) * 6) * k, fill=hexc('#e8eef5', int(220 * (1 - ph) * k)))
    text_block(img, ["Tout le gaz sort d'un coup.", ("Comme un soda secoué qu'on ouvre.", 1.2)], t, 1060, '#ffffff', size=72)

def sc_cloud(img, d, t, D):
    bg(d, '#2b2f38'); header(d, hexc('#c8ccd6'))
    d.polygon([(s(0), s(420)), (s(1080), s(880)), (s(1080), s(980)), (s(0), s(980))], fill=hexc('#3f6b3a'))
    for i, hx in enumerate((620, 760, 900)):
        house(d, hx, 420 + (hx / 1080) * 460 + 10)
    k = ease(t / 3.2)
    for i in range(18):
        x = -60 + k * 900 * (0.5 + 0.5 * ((i * 37) % 10) / 10) + 40 * math.sin(t * 2 + i)
        y = 420 + (x / 1080) * 460 - 30 - (i % 4) * 22
        circle(d, x, y, 55 + (i % 3) * 15, fill=hexc('#d8dce6', 90))
    text_block(img, ["Ce gaz est plus lourd que l'air. Un nuage invisible dévale les collines vers les villages."], t, 1050, '#ffffff', size=64)

def sc_toll(img, d, t, D):
    bg(d, '#111111'); header(d, hexc('#9a9aa8'))
    k = ease((t - 0.2) / 0.4)
    n = int(min(1746, 1746 * ease(t / 1.4)))
    ctext(d, f"{n:,}".replace(',', ' '), 430, 190, '#ff6f61', FBK, k)
    ctext(d, "victimes en une nuit", 650, 46, '#9a9aa8', FM, k)
    ctext(d, "+ de 3 000 têtes de bétail", 740, 46, '#9a9aa8', FM, ease((t - 1.0) / 0.4))
    text_block(img, [("Près de 1 750 personnes meurent, souvent dans leur sommeil.", 1.2)], t, 1060, '#ffffff', size=68)

def sc_joke(img, d, t, D):
    bg(d, '#f3e6d3'); header(d, hexc('#8a5a3c'))
    bottle(d, 540, 640, t, shake=0, col='#e0a03d')
    text_block(img, ["Depuis, on ouvre son soda avec un peu plus de respect.",
                     ("Doucement. Au-dessus de l'évier.", 1.6)], t, 1040, '#2b1a10', size=66)

def sc_pipes(img, d, t, D):
    bg(d, '#12301f'); header(d, hexc('#a8f0c0'))
    lake(d, t, gas=0.6 - 0.3 * ease(t / 4), top_col='#5cb0c8', deep_col='#2a5a7a', hill='#2c5a3a')
    for px in (420, 540, 660):
        d.rectangle([s(px - 9), s(380), s(px + 9), s(860)], fill=hexc('#e8e8ec'))
        for j in range(7):
            ph = (t * 1.2 + j / 7 + px * 0.01) % 1
            circle(d, px + 40 * math.sin(j * 2.3) * ph, 380 - 110 * math.sin(math.pi * ph), 10, fill=hexc('#ffffff', int(230 * (1 - ph))))
    text_block(img, ["La parade : des tuyaux qui remontent l'eau du fond. Le gaz s'échappe tout doucement.",
                     ("Un en 2001, deux de plus en 2011.", 2.2)], t, 1020, '#ffffff', size=60)

def sc_kivu(img, d, t, D):
    bg(d, '#2a1238'); header(d, hexc('#e3b8ff'))
    lake(d, t, gas=1.0, top_col='#6a7fd0', deep_col='#2a2a6e', hill='#4a3a6a', y_surf=560, y_bot=880)
    for i, hx in enumerate((50, 125, 955, 1030)):
        hy = 420 + 140 * (hx / 170 if hx < 540 else (1080 - hx) / 170) + 8
        house(d, hx, hy, a=int(255 * ease((t - 0.3 - i * 0.15) / 0.3)))
    ctext(d, "≈ 2 millions de riverains", 300, 44, '#e3b8ff', FM, ease((t - 0.3) / 0.4))
    text_block(img, ["Le lac qu'on surveille le plus : le Kivu, entre Rwanda et Congo. Beaucoup plus grand, et plein de gaz."], t, 1040, '#ffffff', size=60)

def sc_verdict(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    ctext(d, "LOCAL", 420, 160, '#7ff0e0', FBK, ease((t - 0.2) / 0.4))
    ctext(d, "pas la fin de l'humanité", 640, 48, '#9a9aa8', FM, ease((t - 0.6) / 0.4))
    text_block(img, [("Très peu de lacs au monde sont concernés. On les connaît, on les mesure, et on les dégaze.", 1.0)], t, 1040, '#ffffff', size=62)

sc_title = scene_title(["LAC", "NYOS"], "Scénario d'extinction n°64", color='#1f4a6b')
sc_end = scene_end("Bref : aucun lac ne rayera l'humanité de la carte. Vos impôts, eux, ne s'évaporent jamais.", color='#1f4a6b')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_soda, 3.6), (sc_magma, 4.4), (sc_layers, 3.8),
    (sc_trigger, 3.6), (sc_boom, 3.6), (sc_cloud, 4.2), (sc_toll, 4.2), (sc_joke, 4.0),
    (sc_pipes, 4.8), (sc_kivu, 4.4), (sc_verdict, 4.2), (sc_end, 4.6),
]
