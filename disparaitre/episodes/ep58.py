"""Épisode 58 — Mythe : le « Big One » qui détache la Californie du continent.
Sources :
- USGS, FAQ « Will California eventually fall into the ocean? » : « No, California is not going to fall
  into the ocean » ; la faille de San Andreas est la frontière entre plaque Pacifique et plaque
  nord-américaine ; la plaque Pacifique se déplace vers le nord-ouest d'environ 46 mm par an
  (« the rate your fingernails grow ») ; Los Angeles et San Francisco seront un jour voisines.
- USGS, « Earthquake Facts & Earthquake Fantasy » : « FICTION: California will eventually fall into the
  ocean » (« absolutely impossible ») ; ~46 mm (2 pouces) par an ; LA et SF voisines dans environ
  15 millions d'années, puis 70 millions d'années de plus pour un « code postal en Alaska » ; faille
  d'environ 1 300 km (800 miles) : séismes de plus de magnitude 8,3 « extrêmement improbables ».
- USGS, communiqué UCERF3 (10/03/2015) : probabilité d'un séisme de magnitude 8 ou plus en Californie
  dans les 30 ans ≈ 7 %.
- NBC Los Angeles, « Will California Fall Into the Ocean? » (reprend l'explication de l'USGS).
Choix prudents : pas de date de séisme, pas de chiffre de victimes, pas de titre de film cité.
"""
from engine import *

EPISODE = 58
BOOM_SCENE = 6
LEGENDE = """Épisode 58 : la Californie va-t-elle tomber dans l'océan ? 🌊🏝️

Mythe ! La faille de San Andreas ne s'ouvre pas sur la mer : deux plaques glissent côte à côte, d'environ 46 mm par an, la vitesse de pousse de vos ongles (USGS). Dans environ 15 millions d'années, Los Angeles et San Francisco seront voisines. Le vrai risque, ce sont les secousses : environ 7 % de chances d'un séisme de magnitude 8+ en Californie en 30 ans.

On va tous disparaître… mais pas aujourd'hui.

#findumonde #mythe #sanandreas #seisme #californie #geologie #science #vulgarisation"""

# ---------- fil rouge : les deux plaques ----------
def plates(d, t, shift=0.0, quake=0.0, cities=True, top=360, bot=900, a=255):
    """Bloc gauche = plaque Pacifique (glisse vers le haut de `shift`), bloc droit = plaque nord-américaine."""
    sh = quake * 14 * math.sin(t * 45)
    # plaque Pacifique
    d.rounded_rectangle([s(140 + sh), s(top), s(536 + sh), s(bot)], radius=s(28), fill=hexc('#3b78c9', a))
    y = top + 20 - (shift % 70)
    while y < bot - 10:
        if y > top + 10:
            line(d, [(180 + sh, y), (500 + sh, y)], hexc('#5f97e0', a), 6)
        y += 70
    # plaque nord-américaine
    d.rounded_rectangle([s(544 - sh), s(top), s(940 - sh), s(bot)], radius=s(28), fill=hexc('#c99a5b', a))
    y = top + 20
    while y < bot - 10:
        line(d, [(580 - sh, y), (900 - sh, y)], hexc('#d9b27c', a), 6)
        y += 70
    # la faille (ligne en zigzag)
    pts = [(540 + (8 if i % 2 else -8), top + i * (bot - top) / 12) for i in range(13)]
    line(d, pts, hexc('#ff4d5a', a), 6)
    f = font(FB, 30)
    for txt, cx in (("PACIFIQUE", 338 + sh), ("AMÉRIQUE DU N.", 742 - sh)):
        d.text((s(cx) - f.getlength(txt) / 2, s(bot - 55)), txt, font=f, fill=hexc('#ffffff', int(a * 0.85)))
    if cities:
        la_y = max(top + 60, 760 - shift)
        sf_y = 470
        for (x, yy, lab) in ((400 + sh, la_y, "LA"), (680 - sh, sf_y, "SF")):
            circle(d, x, yy, 24, fill=hexc('#ffffff', a))
            circle(d, x, yy, 11, fill=hexc('#1a1a1a', a))
            ff = font(FBK, 40)
            d.text((s(x) - ff.getlength(lab) / 2, s(yy + 30)), lab, font=ff, fill=hexc('#ffffff', a))

def arrow(d, x, y0, y1, col, w=14):
    line(d, [(x, y0), (x, y1)], col, w)
    sg = 1 if y1 > y0 else -1
    d.polygon([(s(x - 28), s(y1 - sg * 30)), (s(x + 28), s(y1 - sg * 30)), (s(x), s(y1 + sg * 12))], fill=hexc(col))

# ---------- scènes ----------
def sc_hook(img, d, t, D):
    bg(d, '#0e2a40'); header(d, hexc('#9fd0ff'))
    # océan + bande de terre qui se détache et dérive
    for i in range(6):
        y = 380 + i * 95 + 8 * math.sin(t * 3 + i)
        line(d, [(120, y), (300, y - 15), (480, y)], '#2a5d85', 8)
    k = ease((t - 0.6) / 2.0)
    d.rounded_rectangle([s(640), s(360), s(940), s(920)], radius=s(30), fill=hexc('#c99a5b'))
    d.rounded_rectangle([s(520 - 260 * k), s(380 + 40 * k), s(632 - 260 * k), s(900 + 40 * k)], radius=s(30), fill=hexc('#e0b878'))
    text_block(img, ["Et si un séisme géant détachait la Californie… pour l'envoyer dériver dans l'océan ?"], t, 1060, '#ffffff', size=70)

def sc_movies(img, d, t, D):
    bg(d, '#2a1640'); header(d, hexc('#d7b8ff'))
    # écran de cinéma
    d.rounded_rectangle([s(170), s(360), s(910), s(800)], radius=s(24), fill=hexc('#111018'), outline=hexc('#d7b8ff'), width=s(10))
    k = ease((t - 0.4) / 1.6)
    d.rectangle([s(190), s(640), s(890), s(780)], fill=hexc('#2a6fb0'))
    d.rounded_rectangle([s(560), s(560 + 140 * k), s(870), s(700 + 140 * k)], radius=s(16), fill=hexc('#e0b878'))
    for i in range(3):
        circle(d, 300 + i * 70, 860, 22, fill=hexc('#d7b8ff', 160))
    text_block(img, ["Dans les films catastrophe, la Californie se casse en deux…",
                     ("…et coule dans le Pacifique.", 1.4)], t, 1060, '#ffffff', size=68)

def sc_two(img, d, t, D):
    bg(d, '#123047'); header(d, hexc('#a8d8ff'))
    plates(d, t, shift=0, cities=False, a=int(255 * ease(t / 0.6)))
    text_block(img, ["En vrai, la Californie est posée sur deux plaques (d'immenses morceaux de la croûte terrestre).",
                     ("Leur frontière : la faille de San Andreas.", 2.0)], t, 1030, '#ffffff', size=60)

def sc_slide(img, d, t, D):
    bg(d, '#183a2c'); header(d, hexc('#a8f0c0'))
    sft = 60 * t
    plates(d, t, shift=sft, cities=False)
    arrow(d, 338, 700, 500, '#ffffff')
    arrow(d, 742, 500, 700, '#ffffff')
    text_block(img, ["Ces plaques ne s'écartent pas.",
                     ("Elles glissent l'une contre l'autre, côte à côte.", 1.3)], t, 1060, '#ffffff', size=70)

def sc_speed(img, d, t, D):
    bg(d, '#3a2a14'); header(d, hexc('#ffd9a0'))
    # un doigt avec un ongle qui pousse
    d.rounded_rectangle([s(400), s(470), s(680), s(940)], radius=s(140), fill=hexc('#f0c39a'))
    g = 30 * ease(t / D)
    d.rounded_rectangle([s(450), s(430 - g), s(630), s(620)], radius=s(70), fill=hexc('#ffe9dd'))
    d.line([(s(455), s(470 - g)), (s(625), s(470 - g))], fill=hexc('#ffffff'), width=s(8))
    ctext(d, "≈ 46 mm / an", 340 - g, 64, '#ffd9a0', FBK, ease((t - 0.3) / 0.4))
    text_block(img, ["Vitesse : environ 46 millimètres par an.",
                     ("À peu près la vitesse à laquelle poussent vos ongles.", 1.4)], t, 1060, '#ffffff', size=68)

def sc_boom(img, d, t, D):
    bg(d, '#4a1018'); header(d, hexc('#ffb3bd'))
    q = 1.0 if 0.6 < t < 2.8 else 0.0
    plates(d, t, shift=40 * ease((t - 0.6) / 0.3), quake=q)
    if q:
        for i in range(3):
            r = ((t * 260 + i * 120) % 360) + 40
            circle(d, 540, 630, r, outline=hexc('#ffd0d6', int(200 * (1 - r / 400))), width=6)
    text_block(img, ["Mais la faille se coince. La tension monte… puis tout lâche d'un coup.",
                     ("BOUM : le « Big One », un très gros séisme. Ça, c'est possible.", 1.6)], t, 1030, '#ffffff', size=60)

def sc_nohole(img, d, t, D):
    bg(d, '#0f3a4a'); header(d, hexc('#9ff0ff'))
    plates(d, t, shift=40, cities=False)
    k = ease((t - 0.5) / 0.4)
    circle(d, 540, 630, 120 * k, fill=hexc('#ff4d5a'))
    if k > 0.6:
        line(d, [(495, 585), (585, 675)], '#ffffff', 18)
        line(d, [(585, 585), (495, 675)], '#ffffff', 18)
    text_block(img, ["Mais il n'y a pas de trou dessous : la terre ne s'ouvre pas sur la mer, et rien ne coule.",
                     ("Pour l'USGS (le service géologique américain) : « absolument impossible ».", 2.2)], t, 1020, '#ffffff', size=58)

def sc_limit(img, d, t, D):
    bg(d, '#26264f'); header(d, hexc('#c8c8ff'))
    # jauge de magnitude
    for i in range(10):
        x = 170 + i * 76; h = 40 + i * 42
        on = i < 8
        col = '#ffb347' if on else '#55557a'
        k = ease((t - 0.2 - i * 0.12) / 0.3)
        if k > 0:
            d.rounded_rectangle([s(x), s(900 - h * k), s(x + 56), s(900)], radius=s(10), fill=hexc(col))
    ctext(d, "8,3", 340, 90, '#ffb347', FBK, ease((t - 1.2) / 0.4))
    text_block(img, ["Et la faille n'est pas assez grande pour un séisme « de fin du monde ».",
                     ("Au-delà de magnitude 8,3 : extrêmement improbable.", 1.8)], t, 1050, '#ffffff', size=62)

def sc_future(img, d, t, D):
    bg(d, '#1d4a3a'); header(d, hexc('#b0f5d0'))
    plates(d, t, shift=290 * ease((t - 0.4) / (D - 1.2)))
    text_block(img, ["Le vrai destin : dans environ 15 millions d'années, Los Angeles et San Francisco seront voisines.",
                     ("Et plus tard, Los Angeles filera vers l'Alaska.", 2.2)], t, 1020, '#ffffff', size=58)

def sc_joke(img, d, t, D):
    bg(d, '#f4e8c8'); header(d, hexc('#8a6a2a'))
    # route avec des voitures à l'arrêt
    d.rectangle([s(120), s(560), s(960), s(760)], fill=hexc('#555566'))
    for x in range(140, 960, 90):
        d.rectangle([s(x), s(655), s(x + 45), s(665)], fill=hexc('#ffffff'))
    for i, col in enumerate(['#e05a47', '#3b78c9', '#3aa76d', '#e0a030', '#8a5ac9']):
        x = 170 + i * 160 + 3 * math.sin(t * 2 + i)
        d.rounded_rectangle([s(x), s(590), s(x + 120), s(650)], radius=s(16), fill=hexc(col))
        circle(d, x + 30, 652, 14, fill=hexc('#222222')); circle(d, x + 90, 652, 14, fill=hexc('#222222'))
    text_block(img, ["Bonne nouvelle pour les bouchons entre LA et San Francisco…",
                     ("…le trajet va raccourcir. Patience : 15 millions d'années.", 1.6)], t, 1040, '#2b2010', size=64)

def sc_risk(img, d, t, D):
    bg(d, '#000000'); stars(d, t); header(d, hexc('#9a9aa8'))
    k = ease((t - 0.2) / 0.4)
    n = int(min(7, 7 * ease(t / 1.0)))
    ctext(d, f"{n} %", 430, 220, '#ffb347', FBK, k)
    ctext(d, "séisme de magnitude 8+ en Californie", 700, 42, '#9a9aa8', FM, k)
    ctext(d, "dans les 30 prochaines années (USGS, 2015)", 760, 42, '#9a9aa8', FM, k)
    text_block(img, [("Le vrai risque, ce sont les secousses. Pas une Californie qui part à la dérive.", 1.0)], t, 1040, '#ffffff', size=62)

def sc_prep(img, d, t, D):
    bg(d, '#123b2a'); header(d, hexc('#a8f0c0'))
    # table + petit bonhomme stylisé (cercle + rectangle) abrité dessous
    d.rounded_rectangle([s(260), s(520), s(820), s(570)], radius=s(16), fill=hexc('#c99a5b'))
    for x in (290, 760):
        d.rectangle([s(x), s(570), s(x + 30), s(880)], fill=hexc('#c99a5b'))
    bob = 6 * math.sin(t * 5)
    circle(d, 540, 700 + bob, 50, fill=hexc('#a8f0c0'))
    d.rounded_rectangle([s(470), s(750 + bob), s(610), s(870)], radius=s(30), fill=hexc('#a8f0c0'))
    text_block(img, ["Les scientifiques conseillent donc de se préparer : en cas de séisme, se baisser, s'abriter, s'accrocher."],
               t, 1040, '#ffffff', size=60)

sc_title = scene_title(["LE BIG", "ONE"], "Mythe à démonter · n°58", color='#8a1f2b')
sc_end = scene_end("Bref : la Californie ne coulera pas. Vos impôts, eux, ne partent jamais à la dérive.", color='#8a1f2b')

SCENES = [
    (sc_hook, 3.2), (sc_title, 2.4), (sc_movies, 3.4), (sc_two, 4.4), (sc_slide, 3.4),
    (sc_speed, 3.8), (sc_boom, 4.2), (sc_nohole, 4.8), (sc_limit, 4.0), (sc_future, 4.6),
    (sc_joke, 4.0), (sc_risk, 4.4), (sc_prep, 3.8), (sc_end, 4.6),
]
