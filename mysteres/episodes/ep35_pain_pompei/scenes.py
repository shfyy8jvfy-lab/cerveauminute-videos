# Plans propres à l'épisode 35 : le pain carbonisé de Pompéi / Herculanum
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM, COPPER...)

EMBER = np.array([0.10, 0.30, 1.00])    # BGR : braise
ASH = np.array([0.55, 0.58, 0.62])
CRUST = np.array([0.18, 0.45, 0.85])
STONE = np.array([0.45, 0.60, 0.70])
R35 = np.random.default_rng(35)
ASHP = R35.uniform(-1, 1, (160, 3))


def loaf(sc, c=(0, 0, 0), R=1.0, col=CRUST, b=1.0, split=0.0, stamp=True, cuts=True):
    """Miche ronde aplatie, 8 parts (split écarte les parts), cordon à la base, sceau au centre."""
    c = np.asarray(c, float)
    H0 = 0.42 * R
    for k in range(8):
        a0 = k * math.pi / 4
        am = a0 + math.pi / 8
        off = np.array([math.cos(am), 0, math.sin(am)]) * split * R
        cc = c + off
        # méridiens dans la part
        for j in range(4):
            a = a0 + (j + 0.5) * math.pi / 16 * 2
            pts = [cc + [R * q * math.cos(a), H0 * (1 - q ** 2.4) ** 0.5, R * q * math.sin(a)] for q in np.linspace(0, 1, 16)]
            sc.add(pts, col * b * 0.55, 1)
        # parallèles
        for q in (0.35, 0.6, 0.82, 1.0):
            y = H0 * (1 - q ** 2.4) ** 0.5
            th = np.linspace(a0, a0 + math.pi / 4, 8)
            sc.add([cc + [R * q * math.cos(a), y, R * q * math.sin(a)] for a in th], col * b * (0.9 if q == 1.0 else 0.5), 2 if q == 1.0 else 1)
        if cuts:  # incisions (bords de la part)
            for a in (a0, a0 + math.pi / 4):
                pts = [cc + [R * q * math.cos(a), H0 * (1 - q ** 2.4) ** 0.5 + 0.01, R * q * math.sin(a)] for q in np.linspace(0.12, 1, 14)]
                sc.add(pts, WHITE * b * 0.75, 2)
        # base
        th = np.linspace(a0, a0 + math.pi / 4, 8)
        sc.add([cc + [R * math.cos(a), 0, R * math.sin(a)] for a in th], col * b * 0.6, 1)
    # cordon (trace de ficelle) un peu sous le bord
    if split < 0.02:
        sc.circle(c + [0, 0.08 * R, 0], R * 1.01, AMBER * b * 0.8, 2, 72)
    if stamp:
        r = 0.14 * R
        y = H0 + 0.02
        sc.circle(c + [0, y, 0], r, GOLD * b * 1.2, 2, 40)
        sc.circle(c + [0, y, 0], r * 0.75, GOLD * b * 0.8, 1, 40)


def glyphs(sc, c, w, h, n, col, seed=1, axis="z"):
    """Pseudo-lettres (traits) dans un rectangle, plan xy à z=c[2]."""
    r = np.random.default_rng(seed)
    c = np.asarray(c, float)
    cw = w / n
    for i in range(n):
        x0 = c[0] - w / 2 + i * cw + 0.15 * cw
        x1 = x0 + 0.7 * cw
        y0, y1 = c[1] - h / 2, c[1] + h / 2
        pts = [[x0, y0], [x0, y1], [x1, y1], [x1, y0], [x0, (y0 + y1) / 2], [x1, (y0 + y1) / 2]]
        for _ in range(3):
            a, b2 = r.choice(len(pts), 2, replace=False)
            sc.seg([pts[a][0], pts[a][1], c[2]], [pts[b2][0], pts[b2][1], c[2]], col, 2)


def ashfall(sc, t, b=0.6, box=3.0, y0=3.0):
    for p in ASHP:
        y = y0 - ((t * 0.25 + (p[1] + 1) * 3) % 6)
        q = np.array([p[0] * box, y, p[2] * box])
        sc.seg(q, q + [0.015, -0.04, 0], ASH * b, 1)


def oven_dome(sc, c=(0, 0, 0), R=1.6, col=STONE, b=0.8, glow_=0.0):
    c = np.asarray(c, float)
    for k in range(1, 7):
        phi = k / 7 * math.pi / 2
        th = np.linspace(-0.35, 2 * math.pi + 0.35 - 0.7, 60)  # ouverture vers +z
        th = np.linspace(math.pi / 2 + 0.45, math.pi / 2 + 2 * math.pi - 0.45, 60)
        sc.add([c + [R * math.cos(phi) * math.cos(a), R * math.sin(phi) * 0.7, R * math.cos(phi) * math.sin(a)] for a in th], col * b * 0.6, 1)
    for a in np.linspace(0, 2 * math.pi, 18, endpoint=False):
        if abs(((a - math.pi / 2 + math.pi) % (2 * math.pi)) - math.pi) < 0.45: continue
        sc.add([c + [R * math.cos(p) * math.cos(a), R * math.sin(p) * 0.7, R * math.cos(p) * math.sin(a)] for p in np.linspace(0, math.pi / 2, 10)], col * b * 0.55, 1)
    # bouche
    mouth = [c + [R * math.cos(math.pi / 2 + s) , 0, R * math.sin(math.pi / 2 + s)] for s in (-0.45, 0.45)]
    sc.add([mouth[0], mouth[0] + [0, 0.55, 0], mouth[1] + [0, 0.55, 0], mouth[1]], col * b, 2)
    # sole
    sc.circle(c, R, col * b * 0.8, 2, 64)
    if glow_ > 0:
        for rr in np.linspace(0.2, R * 0.9, 5):
            sc.circle(c + [0, 0.01, 0], rr, EMBER * glow_ * 0.5, 1, 48)


# ----------------------------------------------------------------- plans

def sh_hook_loaf(img, u, t, v, T):
    sc = Scene(); loaf(sc, R=1.0, b=lerp(0.4, 1.0, ease(u * 2))[()])
    ashfall(sc, T, 0.5)
    cam = look_at(*orbit([0, 0.15, 0], lerp(3.2, 2.3, ease(u)), 0.4 + 0.5 * u, 0.55))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(1, 12))


def sh_hook_stamp(img, u, t, v, T):
    sc = Scene(); loaf(sc, R=1.0)
    y = 0.44
    for k in range(5):  # lettres sur le sceau, couchées
        x0 = -0.1 + k * 0.042
        sc.seg([x0, y + 0.01, -0.02], [x0 + 0.025, y + 0.01, 0.02], WHITE, 2)
        sc.seg([x0, y + 0.01, 0.02], [x0 + 0.025, y + 0.01, 0.02], WHITE * 0.8, 2)
    cam = look_at(*orbit([0, 0.42, 0], lerp(2.0, 1.4, ease(u)), 0.6 + 0.3 * u, lerp(0.8, 1.0, u)))
    draw(img, sc, cam, fade=(0.5, 6))


def sh_vesuvius(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(6, 24, 0, GOLD * 0.12)
    c = np.array([0, 0, -1.0])
    for k in range(1, 9):  # cône
        r = 2.2 * (1 - k / 10); y = 1.6 * k / 10
        sc.circle(c + [0, y, 0], r, GOLD * (0.35 + 0.05 * k), 1, 56)
    for a in np.linspace(0, 2 * math.pi, 20, endpoint=False):
        sc.seg(c + [2.2 * math.cos(a), 0, 2.2 * math.sin(a)], c + [0.44 * math.cos(a), 1.28, 0.44 * math.sin(a)], GOLD * 0.35, 1)
    # panache
    grow = ease(u * 1.3)
    for k in range(18):
        h = 1.3 + 3.6 * k / 18 * grow
        r = 0.3 + 0.9 * (k / 18) ** 0.7 * grow + 0.05 * math.sin(t * 2 + k)
        sc.circle(c + [0.1 * math.sin(k + t), h, 0], r, EMBER * (0.9 - 0.035 * k), 1, 36)
    # deux villes
    for p, s in (([1.8, 0, 2.0], 0.5), ([-2.4, 0, 1.4], 0.4)):
        for i in range(4):
            for j in range(3):
                sc.box([p[0] + (i - 1.5) * s * 0.5, 0.06, p[2] + (j - 1) * s * 0.5], [s * 0.4, 0.12, s * 0.4], WHITE * 0.7, 1)
    ashfall(sc, T, 0.5 * grow, 4.0, 4.5)
    cam = look_at(*orbit([0, 1.5, 0], lerp(8.6, 7.4, u), -0.2 + 0.35 * u, 0.22))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 20))


def sh_oven(img, u, t, v, T):
    sc = Scene(); oven_dome(sc, R=1.8, glow_=0.6)
    for (x, z) in ((-0.6, -0.4), (0.5, -0.5), (0.0, 0.3), (-0.8, 0.5), (0.8, 0.4), (0.1, -1.1)):
        loaf(sc, [x, 0.02, z], R=0.38, b=0.85, stamp=False)
    ashfall(sc, T, 0.35, 3.0, 3.0)
    cam = look_at(*orbit([0, 0.3, 0], lerp(5.2, 4.2, ease(u)), 0.15 * math.sin(u * 2), lerp(0.75, 0.6, u)))
    draw(img, sc, cam, fade=(1, 12))


def sh_loaf_cut(img, u, t, v, T):
    sc = Scene(); loaf(sc, R=1.0, split=0.22 * ease((u - 0.2) * 2.5), stamp=True)
    cam = look_at(*orbit([0, 0.1, 0], lerp(3.6, 3.2, u), 0.3 + 0.8 * u, 0.85))
    draw(img, sc, cam, fade=(1, 10))


def sh_stags_house(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(4, 16, 0, GOLD * 0.12)
    # maison : murs, atrium, portique
    sc.box([0, 0.6, 0], [4.0, 1.2, 3.0], GOLD * 0.7, 2)
    sc.box([0, 0.6, 0], [1.4, 1.2, 1.0], GOLD * 0.45, 1)
    for i in range(6):
        x = -1.5 + i * 0.6
        sc.seg([x, 0, 1.5], [x, 1.2, 1.5], GOLD * 0.5, 1)
    # cerfs stylisés (bois en ramure) sur socles
    for sx in (-1.0, 1.0):
        b0 = np.array([sx, 0, 0.9])
        sc.box(b0 + [0, 0.15, 0], [0.3, 0.3, 0.3], STONE * 0.6, 1)
        hd = b0 + [0, 0.6, 0]
        sc.seg(b0 + [0, 0.3, 0], hd, WHITE * 0.6, 2)
        for k in (-1, 1):
            p = hd
            for j in range(3):
                q = p + [0.08 * k, 0.12, 0]
                sc.seg(p, q, WHITE * 0.7, 1); sc.seg(q, q + [0.07 * k, 0.03, 0], WHITE * 0.5, 1); p = q
    # four, pain qui sort
    oven_dome(sc, [1.2, 0, -0.8], R=0.5, b=0.9, glow_=0.4)
    out = ease((u - 0.3) * 2)
    loaf(sc, lerp([1.2, 0.05, -0.8], [1.2, 1.7, 0.3], out), R=0.28, b=0.6 + 0.6 * out, stamp=False)
    cam = look_at(*orbit([0.4, 0.6, 0], lerp(5.4, 4.2, ease(u)), 0.7 - 0.3 * u, 0.55))
    draw(img, sc, cam, fade=(1, 14))


def sh_stamp(img, u, t, v, T):
    sc = Scene()
    # sceau rond vu de face (plan xy), deux lignes d'inscription
    sc.circle([0, 0, 0], 1.0, GOLD, 3, 80, axis="z")
    sc.circle([0, 0, 0], 0.9, GOLD * 0.6, 1, 80, axis="z")
    sc.seg([-0.85, 0, 0], [0.85, 0, 0], GOLD * 0.5, 1)
    rev = ease(u * 1.6)
    n1 = max(1, int(5 * rev)); n2 = max(1, int(8 * ease(u * 1.6 - 0.4)))
    glyphs(sc, [-0.55 * (1 - n1 / 5) + 0, 0.32, 0.01], 1.1 * n1 / 5, 0.36, n1, WHITE, seed=11)
    if u > 0.25:
        glyphs(sc, [0, -0.32, 0.01], 1.4 * n2 / 8, 0.3, n2, WHITE * 0.85, seed=12)
    # croûte autour
    for k in range(30):
        a = k / 30 * 2 * math.pi
        sc.seg([1.15 * math.cos(a), 1.15 * math.sin(a), -0.1], [1.35 * math.cos(a + 0.05), 1.35 * math.sin(a + 0.05), -0.2], CRUST * 0.5, 1)
    cam = look_at([0.3 * math.sin(u * 2) , -0.2 + 0.3 * u, lerp(4.4, 3.6, ease(u))], [0, 0, 0])
    draw(img, sc, cam, fade=(1, 10))


def sh_name_time(img, u, t, v, T):
    sc = Scene()
    # tunnel d'anneaux = siècles, le sceau voyage
    for k in range(20):
        z = -k * 1.0 + (t * 1.4) % 1.0
        sc.circle([0, 0, z], 1.3, GOLD * (0.6 - 0.025 * k), 1, 48, axis="z")
    z = 0
    sc.circle([0, 0, 1.0], 0.45, WHITE, 3, 48, axis="z")
    glyphs(sc, [0, 0, 1.0], 0.5, 0.18, 5, WHITE, seed=11)
    cam = look_at([0.0, 0.0, 4.4], [0, 0, -3], roll=0.15 * math.sin(u * 3))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(1, 18))


def sh_bakeries_map(img, u, t, v, T):
    sc = Scene()
    # plan d'une ville en îlots, 39 points qui s'allument
    for x in np.linspace(-3, 3, 13):
        sc.seg([x, 0, -3], [x, 0, 3], GOLD * 0.18, 1)
    for z in np.linspace(-3, 3, 13):
        sc.seg([-3, 0, z], [3, 0, z], GOLD * 0.18, 1)
    pts = R35.uniform(-2.8, 2.8, (39, 2)) if not hasattr(sh_bakeries_map, "P") else sh_bakeries_map.P
    sh_bakeries_map.P = pts
    n = int(39 * ease(u * 1.4))
    for i, (x, z) in enumerate(pts):
        if i >= n: break
        sc.box([x, 0.12, z], [0.18, 0.24, 0.18], EMBER, 2)
        sc.seg([x, 0.24, z], [x, 0.24 + 0.25 * (0.5 + 0.5 * math.sin(t * 3 + i)), z], AMBER * 0.6, 1)
    # rempart
    sc.add([[-3.2, 0, -3], [3, 0, -3.3], [3.3, 0, 3], [-3, 0, 3.2]], GOLD * 0.6, 2, closed=True)
    cam = look_at(*orbit([0, 0, 0], lerp(9.0, 7.5, u), 0.4 + 0.4 * u, 0.85))
    draw(img, sc, cam, fade=(2, 20))


def prison_room(sc, b=1.0):
    sc.box([0, 1.0, 0], [3.6, 2.0, 3.0], GOLD * 0.7 * b, 2, grid=4)
    # fenêtres hautes à barreaux sur le mur du fond
    for x in (-1.0, 1.0):
        y0, y1 = 1.55, 1.85
        sc.add([[x - 0.25, y0, -1.5], [x + 0.25, y0, -1.5], [x + 0.25, y1, -1.5], [x - 0.25, y1, -1.5]], WHITE * b, 2, closed=True)
        for k in range(1, 5):
            xx = x - 0.25 + 0.1 * k
            sc.seg([xx, y0, -1.49], [xx, y1, -1.49], WHITE * 0.9 * b, 2)
    # meules
    for x in (-0.8, 0.8):
        mill(sc, [x, 0, 0.4], 0.0, 0.45, b * 0.8)


def mill(sc, c, rot=0.0, s=0.5, b=1.0):
    """Meule pompéienne : meta (cône) + catillus (sablier) + bras."""
    c = np.asarray(c, float)
    sc.box(c + [0, 0.15 * s, 0], [1.1 * s, 0.3 * s, 1.1 * s], STONE * b * 0.6, 1)
    for k in range(5):  # catillus : sablier
        y = 0.3 * s + k * 0.35 * s
        r = s * (0.45 - 0.25 * math.sin(k / 4 * math.pi))
        sc.circle(c + [0, y, 0], r, STONE * b, 1, 32)
    for a in np.linspace(0, 2 * math.pi, 8, endpoint=False) + rot:
        pts = []
        for k in np.linspace(0, 4, 9):
            y = 0.3 * s + k * 0.35 * s; r = s * (0.45 - 0.25 * math.sin(k / 4 * math.pi))
            pts.append(c + [r * math.cos(a), y, r * math.sin(a)])
        sc.add(pts, STONE * b * 0.7, 1)
    # bras de traction
    y = 0.3 * s + 2 * 0.35 * s
    d = np.array([math.cos(rot), 0, math.sin(rot)])
    sc.seg(c + [0, y, 0] - d * 1.4 * s, c + [0, y, 0] + d * 1.4 * s, COPPER * b, 3)


def sh_prison(img, u, t, v, T):
    sc = Scene(); prison_room(sc, lerp(0.5, 1.0, ease(u * 2))[()])
    cam = look_at(*orbit([0, 0.9, 0], lerp(7.0, 5.6, ease(u)), 0.5 + 0.35 * u, 0.4))
    draw(img, sc, cam, fade=(1, 14))


def sh_prison_window(img, u, t, v, T):
    sc = Scene(); prison_room(sc)
    # rais de lumière
    for k in range(6):
        x = -1.2 + 0.1 * k
        sc.seg([x + 0.2, 1.7, -1.5], [x + 0.6, 0.0, 0.2], WHITE * 0.18, 1)
        sc.seg([x + 2.2, 1.7, -1.5], [x + 2.6, 0.0, 0.2], WHITE * 0.18, 1)
    cam = look_at([lerp(-0.5, 0.5, u)[()], 0.7, 1.3], [0, 1.6, -1.5])
    draw(img, sc, cam, fade=(0.5, 10))


def sh_millstones(img, u, t, v, T):
    sc = Scene()
    rot = t * 0.9
    mill(sc, [0, 0, 0], rot, 1.0)
    # sillon circulaire usé
    for rr in (1.55, 1.65, 1.75):
        sc.circle([0, 0.005, 0], rr, AMBER * (0.9 if rr == 1.65 else 0.45), 2 if rr == 1.65 else 1, 90)
    sc.grid_plane(3, 12, 0, GOLD * 0.1)
    # deux marcheurs abstraits (traces de pas) qui tournent
    for ph in (0.0, math.pi):
        a = rot + ph
        p = np.array([1.65 * math.cos(a), 0, 1.65 * math.sin(a)])
        sc.box(p + [0, 0.35, 0], [0.25, 0.7, 0.25], WHITE * 0.55, 1)
        for k in range(1, 7):
            q = np.array([1.65 * math.cos(a - 0.12 * k), 0.01, 1.65 * math.sin(a - 0.12 * k)])
            sc.circle(q, 0.05, AMBER * (0.8 - 0.1 * k), 1, 10)
    cam = look_at(*orbit([0, 0.6, 0], lerp(5.0, 4.2, u), 0.3 + 0.5 * u, 0.6))
    draw(img, sc, cam, fade=(1, 14))


def sh_inscription(img, u, t, v, T):
    sc = Scene()
    # mur enduit, griffonnage au charbon, puis calendrier août -> octobre
    sc.add([[-2, -1.4, 0], [2, -1.4, 0], [2, 1.4, 0], [-2, 1.4, 0]], GOLD * 0.5, 2, closed=True)
    for k in range(1, 7):
        sc.seg([-2, -1.4 + 0.4 * k, -0.01], [2, -1.4 + 0.4 * k, -0.01], GOLD * 0.1, 1)
    glyphs(sc, [0, 0.6, 0.01], 2.6, 0.4, 7, WHITE * 0.9, seed=79)
    glyphs(sc, [-0.4, 0.05, 0.01], 1.8, 0.3, 6, WHITE * 0.6, seed=80)
    # calendrier : 3 mois, curseur qui glisse d'août à octobre
    for i in range(3):
        x = -1.2 + i * 1.2
        sc.add([[x - 0.5, -1.25, 0.02], [x + 0.5, -1.25, 0.02], [x + 0.5, -0.45, 0.02], [x - 0.5, -0.45, 0.02]], GOLD * 0.6, 1, closed=True)
        for r in range(3):
            for cc in range(5):
                sc.seg([x - 0.4 + cc * 0.2, -0.65 - r * 0.2, 0.02], [x - 0.33 + cc * 0.2, -0.65 - r * 0.2, 0.02], GOLD * 0.35, 1)
    m = ease((u - 0.35) * 2.2)
    x = lerp(-1.2, 1.2, m)[()]
    sc.add([[x - 0.56, -1.31, 0.05], [x + 0.56, -1.31, 0.05], [x + 0.56, -0.39, 0.05], [x - 0.56, -0.39, 0.05]], EMBER, 3, closed=True)
    cam = look_at([lerp(-0.6, 0.6, u)[()], 0.0, lerp(5.4, 4.8, u)[()]], [0, -0.2, 0])
    draw(img, sc, cam, fade=(1, 12))


def sh_final_loaf(img, u, t, v, T):
    sc = Scene(); loaf(sc, R=1.0, b=lerp(1.0, 0.75, u)[()])
    ashfall(sc, T, 0.6)
    cam = look_at(*orbit([0, 0.2, 0], lerp(2.4, 3.8, ease(u)), 0.9 + 0.6 * u, lerp(0.6, 0.35, u)))
    stars(img, cam, T, 0.8); draw(img, sc, cam, fade=(1, 14))
