# Plans propres à l'épisode 30 : la grotte Chauvet (Ardèche)
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM, COPPER...)

OCHRE = np.array([0.22, 0.38, 0.95])    # BGR : ocre rouge
RED = np.array([0.20, 0.22, 1.00])
CHAR = np.array([0.55, 0.55, 0.60])     # charbon
ROCK = GOLD * 0.30
R30 = np.random.default_rng(30)

# ---------------------------------------------------------------- silhouettes (profils 2D, x vers la droite, y vers le haut)
ANIMALS = {
    "lion": [[(-1.0, 0.15), (-0.7, 0.3), (-0.2, 0.32), (0.3, 0.3), (0.55, 0.38), (0.7, 0.47), (0.85, 0.44), (0.98, 0.3),
              (1.02, 0.2), (0.92, 0.12), (0.78, 0.1), (0.66, 0.0), (0.62, -0.45), (0.5, -0.45), (0.48, -0.06), (0.1, -0.1),
              (-0.5, -0.08), (-0.58, -0.45), (-0.7, -0.45), (-0.76, -0.05), (-0.92, 0.05), (-1.0, 0.15)],
             [(-1.0, 0.15), (-1.25, 0.0), (-1.35, -0.25)], [(0.86, 0.3), (0.9, 0.3)]],
    "rhino": [[(-1.0, 0.1), (-0.8, 0.42), (-0.2, 0.52), (0.3, 0.46), (0.55, 0.3), (0.85, 0.05), (1.0, -0.1), (0.95, -0.2),
               (0.75, -0.2), (0.55, -0.1), (0.5, -0.45), (0.38, -0.45), (0.35, -0.15), (-0.5, -0.15), (-0.55, -0.45),
               (-0.68, -0.45), (-0.72, -0.1), (-0.95, -0.05), (-1.0, 0.1)],
              [(0.9, -0.05), (1.14, 0.32), (0.98, -0.14)], [(0.72, 0.12), (0.82, 0.34), (0.8, 0.06)]],
    "mammoth": [[(-0.9, -0.05), (-0.85, 0.35), (-0.4, 0.5), (0.2, 0.65), (0.45, 0.8), (0.65, 0.75), (0.8, 0.5), (0.85, 0.2),
                 (0.9, -0.2), (0.95, -0.5), (0.85, -0.55), (0.75, -0.2), (0.65, 0.05), (0.55, -0.6), (0.4, -0.6),
                 (0.38, -0.15), (-0.45, -0.15), (-0.5, -0.6), (-0.65, -0.6), (-0.7, -0.15), (-0.9, -0.05)],
                [(0.75, 0.12), (1.05, -0.12), (1.15, 0.12)]],
    "bear": [[(-0.9, 0.0), (-0.8, 0.35), (-0.3, 0.5), (0.2, 0.45), (0.5, 0.3), (0.75, 0.25), (0.95, 0.12), (1.0, 0.0),
              (0.8, -0.05), (0.6, -0.05), (0.55, -0.45), (0.42, -0.45), (0.4, -0.15), (-0.5, -0.15), (-0.55, -0.45),
              (-0.7, -0.45), (-0.75, -0.1), (-0.9, 0.0)], [(0.7, 0.25), (0.72, 0.36), (0.79, 0.27)]],
    "horse": [[(-0.9, 0.2), (-0.4, 0.25), (0.2, 0.25), (0.45, 0.4), (0.65, 0.7), (0.75, 0.75), (0.95, 0.45), (1.0, 0.3),
               (0.9, 0.28), (0.7, 0.45), (0.55, 0.15), (0.5, -0.55), (0.4, -0.55), (0.38, -0.1), (-0.5, -0.1),
               (-0.6, -0.55), (-0.7, -0.55), (-0.75, -0.05), (-0.9, 0.2)], [(-0.9, 0.2), (-1.1, -0.2)],
              [(0.45, 0.4), (0.6, 0.75), (0.72, 0.8)]],
    "panther": [[(-1.0, 0.1), (-0.6, 0.22), (0.0, 0.2), (0.5, 0.24), (0.7, 0.32), (0.88, 0.3), (0.98, 0.2), (0.9, 0.1),
                 (0.7, 0.06), (0.62, -0.4), (0.52, -0.4), (0.5, -0.05), (-0.5, -0.05), (-0.58, -0.4), (-0.68, -0.4),
                 (-0.75, 0.0), (-1.0, 0.1)], [(-1.0, 0.1), (-1.3, 0.0), (-1.5, 0.15), (-1.55, 0.3)]],
    "owl": [[(0.0, 0.7), (0.25, 0.6), (0.35, 0.3), (0.38, -0.2), (0.25, -0.6), (0.0, -0.7), (-0.25, -0.6), (-0.38, -0.2),
             (-0.35, 0.3), (-0.25, 0.6), (0.0, 0.7)], [(-0.25, 0.6), (-0.3, 0.85), (-0.12, 0.66)],
            [(0.25, 0.6), (0.3, 0.85), (0.12, 0.66)], [(-0.15, 0.35), (-0.08, 0.3), (-0.15, 0.25), (-0.22, 0.3), (-0.15, 0.35)],
            [(0.15, 0.35), (0.22, 0.3), (0.15, 0.25), (0.08, 0.3), (0.15, 0.35)], [(0.0, 0.25), (0.0, 0.12)]],
}
KINDS = ["lion", "rhino", "mammoth", "bear", "horse", "panther", "owl"]


def animal(sc, kind, c, s, col, w=2, ex=(1, 0, 0), ey=(0, 1, 0), frac=1.0, flip=False):
    """Silhouette posée sur un plan (ex, ey) ; frac < 1 : tracé partiel."""
    c = np.asarray(c, float); ex = np.asarray(ex, float); ey = np.asarray(ey, float)
    for k, poly in enumerate(ANIMALS[kind]):
        P = np.array(poly, float)
        if flip: P[:, 0] *= -1
        n = len(P)
        if frac < 1:
            if k > 0 and frac < 0.85: continue
            i = int(frac * (n - 1)) if k == 0 else n - 1
            if i < 1: continue
            P = P[:i + 1]
        Q = c + s * (P[:, :1] * ex + P[:, 1:2] * ey)
        sc.add(Q, col, w if k == 0 else max(1, w - 1))


def tunnel(sc, z0=4.0, z1=-14.0, n=16, R=2.2, col=None, b=1.0, seed=5):
    col = ROCK if col is None else col
    rg = np.random.default_rng(seed)
    th = np.linspace(0, 2 * math.pi, 26, endpoint=False)
    noise = rg.uniform(0.82, 1.15, (n, len(th)))
    rings = []
    for i in range(n):
        z = z0 + (z1 - z0) * i / (n - 1)
        r = R * noise[i]
        P = np.stack([r * np.cos(th) * 1.15, r * np.sin(th) * 0.85 + 0.2, np.full_like(th, z)], 1)
        P[:, 1] = np.maximum(P[:, 1], -1.4)          # sol plat
        rings.append(P)
        sc.add(P, col * b, 1, closed=True)
    for j in range(0, len(th), 2):
        sc.add(np.array([rg_[j] for rg_ in rings]), col * b * 0.7, 1)
    return rings


def cliff(sc, col=None, b=1.0, hole=(0.0, -0.6), hw=0.55, hh=0.7, closed_frac=0.0):
    """Falaise verticale (plan z = 0) avec une ouverture."""
    col = ROCK if col is None else col
    xs = np.linspace(-4, 4, 41)
    for y in np.linspace(-2.2, 3.4, 15):
        pts = []
        for x in xs:
            inside = abs(x - hole[0]) < hw and abs(y - hole[1]) < hh
            if inside:
                if len(pts) > 1: sc.add(np.array(pts), col * b, 1)
                pts = []; continue
            pts.append([x, y, 0.15 * math.sin(1.3 * x + y) + 0.1 * math.sin(3.1 * y)])
        if len(pts) > 1: sc.add(np.array(pts), col * b, 1)
    hx, hy = hole
    th = np.linspace(0, 2 * math.pi, 30)
    sc.add(np.stack([hx + hw * np.cos(th), hy + hh * np.sin(th), np.full_like(th, 0.2)], 1), GOLD * b, 2)


def skull(sc, c, s, yaw, col, w=1):
    """Crâne d'ours stylisé : ellipsoïde allongé + museau + orbites."""
    c = np.asarray(c, float); cy, sy = math.cos(yaw), math.sin(yaw)
    Rm = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    th = np.linspace(0, 2 * math.pi, 22)
    for f in np.linspace(-0.9, 0.9, 5):
        rr = math.sqrt(1 - f * f)
        rx = 0.5 * rr if f < 0 else 0.5 * rr * (1 - 0.45 * f)
        P = np.stack([np.full_like(th, f * 1.0), 0.32 * rr * np.sin(th) * (1 - 0.3 * max(f, 0)), rx * np.cos(th)], 1)
        P[:, 1] = np.maximum(P[:, 1], -0.12)
        sc.add(c + s * P @ Rm.T, col, w)
    prof = np.array([[-1.0, 0.0, 0], [-0.7, 0.3, 0], [-0.2, 0.36, 0], [0.3, 0.22, 0], [0.75, 0.12, 0], [1.0, 0.02, 0], [1.0, -0.12, 0]])
    sc.add(c + s * prof @ Rm.T, col, w + 1)
    for z in (-0.18, 0.18):
        sc.add(c + s * np.stack([0.25 + 0.08 * np.cos(th), 0.2 + 0.06 * np.sin(th), np.full_like(th, z * 1.3)], 1) @ Rm.T, col, w)


def block(sc, c, size, col, w=2):
    c = np.asarray(c, float); hx, hy, hz = size
    top = np.array([[-hx, hy, -hz], [hx * 0.9, hy * 1.05, -hz * 1.1], [hx * 1.05, hy * 0.95, hz * 0.8], [-hx * 0.8, hy, hz]])
    bot = top * [1.1, -1, 1.1]
    sc.add(c + top, col, w, closed=True); sc.add(c + bot, col * 0.6, w, closed=True)
    for a, b2 in zip(top, bot): sc.seg(c + a, c + b2, col * 0.8, w)
    for f in (0.33, 0.66):
        sc.add(c + top * [1, 1 - 2 * f, 1] * [1 + 0.1 * f, 1, 1 + 0.1 * f], col * 0.35, 1, closed=True)


def jet(sc, c, col, T, n=14, L=1.3, seed=0, b=1.0, spread=0.55):
    rg = np.random.default_rng(seed)
    A = rg.uniform(-spread, spread, n); Ls = rg.uniform(0.6, 1.0, n) * L
    c = np.asarray(c, float)
    for a, l in zip(A, Ls):
        d = np.array([math.sin(a), math.cos(a), 0.0])
        sc.seg(c, c + d * l, col * b, 2)
        sc.seg(c + d * l * 1.05, c + d * l * 1.15, col * b * 0.6, 2)


# ---------------------------------------------------------------- plans
def sh_hook_cave(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    tunnel(sc, 4.0, -14.0, 18)
    for k, (kind, z) in enumerate([("lion", -3.0), ("lion", -5.6), ("lion", -8.4)]):
        g = ease((u * 1.6 - k * 0.25))
        animal(sc, kind, [-2.2, 0.4, z], 1.3, OCHRE * (0.4 + 0.9 * g), 3, ex=(0, 0, 1), flip=True)
    animal(sc, "rhino", [2.2, 0.3, -6.5], 0.9, GOLD * 0.6 * e, 2, ex=(0, 0, -1))
    z = lerp(3.5, -0.5, e)[()] - 1.5 * v
    cam = look_at([0.9, 0.0, z], [-2.0, 0.3, z - 5.5], roll=0.04 * math.sin(T * 0.7))
    draw(img, sc, cam, fade=(1, 14))


def sh_cliff_entry(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    cliff(sc, hw=0.75, hh=0.95)
    sc.grid_plane(4, 12, -2.3, ROCK * 0.6, c=(0, 3))
    for k in range(3):                       # trois lampes qui entrent
        f = min(1, max(0, e * 1.3 - k * 0.15))
        p = lerp([-1.5 + k * 0.6, -1.0, 3.0], [-0.1 + k * 0.1, -0.7, -0.6], f)
        sc.circle(p, 0.1, WHITE, 3, n=10, axis="z")
        for a in (-0.25, 0.25):
            sc.seg(p, p + [math.sin(a) * 0.9, 0.05, -0.9], WHITE * 0.35, 1)
    cam = look_at(*orbit([0, -0.3, 0], lerp(7.5, 5.0, e) - 0.8 * v, 0.35 - 0.25 * u - 0.5 * v, 0.12))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 18))


WALL = [("lion", [-1.3, 1.6], 0.9), ("horse", [1.2, 1.9], 0.8), ("rhino", [0.6, 0.2], 1.0), ("mammoth", [-1.2, -1.0], 0.8),
        ("bear", [1.2, -1.9], 0.8), ("owl", [-1.4, -2.8], 0.5), ("panther", [0.0, 3.2], 0.7)]


def wall_z(x, y):
    return 0.25 * math.sin(0.8 * x + 0.5) + 0.2 * math.cos(0.6 * y)


def sh_lamps_reveal(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    for y in np.linspace(-3.8, 4.2, 22):     # paroi
        xs = np.linspace(-2.8, 2.8, 30)
        sc.add(np.array([[x, y, wall_z(x, y)] for x in xs]), ROCK * 0.6, 1)
    bx = 1.8 * math.sin(T * 0.9); by = lerp(3.2, -3.0, e)[()]
    for kind, (x, y), s in WALL:
        d = math.hypot(x - bx, (y - by) * 0.7)
        g = max(0.15, min(1.2, 1.6 - d * 0.7)) if d < 2.2 else 0.15
        g = max(g, 0.15 + 0.9 * ease((by < y) * 1.0) * 0.6)
        animal(sc, kind, [x, y, wall_z(x, y) + 0.05], s, OCHRE * g if kind in ("lion", "rhino", "bear") else GOLD * g, 2)
    th = np.linspace(0, 2 * math.pi, 30)
    sc.add(np.stack([bx + 1.3 * np.cos(th), by + 1.0 * np.sin(th), np.full_like(th, 0.4)], 1), WHITE * 0.45, 1)
    cam = look_at([0.4 * math.sin(T * 0.3), 0.2, 9.5 - 1.2 * e], [0, 0.2, 0])
    draw(img, sc, cam, fade=(2, 18))


def sh_count_grid(img, u, t, v, T):
    sc = Scene(); e = ease(min(1, u * 1.25))
    nc, nr = 7, 12
    N = nc * nr; shown = int(N * e)
    for k in range(N):
        i, j = k % nc, k // nc
        kind = KINDS[(k * 3 + j) % len(KINDS)]
        c = [(i - (nc - 1) / 2) * 0.8, (nr - 1) / 2 * 0.72 - j * 0.72, 0]
        if k < shown:
            col = OCHRE if kind in ("lion", "rhino") else GOLD
            animal(sc, kind, c, 0.28, col * (1.2 if k > shown - 4 else 0.8), 1)
        else:
            sc.circle(c, 0.03, GOLD * 0.25, 1, n=6, axis="z")
    cam = look_at(*orbit([0, 0, 0], 8.0, 0.25 * math.sin(T * 0.4), 0.05))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


def sh_bestiary(img, u, t, v, T):
    sc = Scene(); e = ease(min(1, u * 1.5))
    sets = [[("lion", [0, 1.0, 0], 1.5, OCHRE), ("lion", [0.3, -1.1, -0.5], 1.2, OCHRE * 0.7)],
            [("rhino", [0, 1.1, 0], 1.4, OCHRE), ("mammoth", [0, -1.3, -0.3], 1.4, GOLD)],
            [("bear", [0, 1.8, 0], 1.1, GOLD), ("panther", [0.2, 0.0, 0], 1.0, OCHRE), ("owl", [0, -1.9, 0], 0.9, WHITE * 0.9)]]
    for kind, c, s, col in sets[v % 3]:
        animal(sc, kind, c, s, col, 3, frac=0.15 + 0.85 * e)
    for y in np.linspace(-3.2, 3.2, 14):
        sc.add(np.array([[x, y, -0.6 + 0.15 * math.sin(x + y)] for x in np.linspace(-2.6, 2.6, 20)]), ROCK * 0.5, 1)
    cam = look_at(*orbit([0, 0, 0], 6.8, -0.25 + 0.4 * u, 0.06 * math.sin(T * 0.5)))
    draw(img, sc, cam, fade=(2, 16))


LUMP = R30.normal(size=(18, 3)) * [1.0, 0.7, 0.8]
ATOMS = R30.uniform(0, 1, (36, 4))


def sh_carbon_dating(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    c, s = math.cos(T * 0.5), math.sin(T * 0.5)
    V = LUMP / np.linalg.norm(LUMP, axis=1, keepdims=True) * 1.2 @ np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]).T
    for i in range(len(V)):
        d = np.linalg.norm(V - V[i], axis=1)
        for j in np.argsort(d)[1:4]:
            if j > i: sc.seg(V[i], V[j], CHAR, 2)
    for k, (a, b, r, ph) in enumerate(ATOMS):
        alive = ph > e * 0.85           # les atomes de carbone 14 disparaissent peu à peu
        p = np.array([math.cos(2 * math.pi * a + T * 0.4) * (1.6 + r), (b - 0.5) * 3.4, math.sin(2 * math.pi * a + T * 0.4) * (1.6 + r)])
        if alive: sc.circle(p, 0.09, AMBER, 2, n=10, axis="z")
        else: sc.circle(p, 0.05, GOLD * 0.2, 1, n=6, axis="z")
    for k in range(3):
        r = 1.5 + ((T * 0.5 + k / 3) % 1) * 2.0
        sc.circle([0, 0, 0], r, WHITE * 0.4 * (1 - (r - 1.5) / 2.0), 1, n=48, axis="z")
    cam = look_at(*orbit([0, 0, 0], lerp(7.5, 6.0, e), 0.2 + 0.3 * u, 0.18))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 16))


def sh_timeline(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    X = lambda ka: -ka / 10.0           # 10 000 ans = 1 unité
    sc.seg([X(40), 0, 0], [X(0) + 0.3, 0, 0], GOLD, 2)
    for ka in range(0, 41, 2):
        h = 0.25 if ka % 10 == 0 else 0.1
        sc.seg([X(ka), -h, 0], [X(ka), h, 0], GOLD * (0.9 if ka % 10 == 0 else 0.4), 2 if ka % 10 == 0 else 1)
    animal(sc, "lion", [X(36), 0.9, 0], 0.55, OCHRE, 2)
    sc.seg([X(36), 0.3, 0], [X(36), 0.0, 0], OCHRE, 2)
    animal(sc, "horse", [X(18), 0.9, 0], 0.5, GOLD, 2)
    sc.seg([X(18), 0.3, 0], [X(18), 0.0, 0], GOLD, 2)
    sc.circle([X(0), 0, 0], 0.15, WHITE, 2, n=16, axis="z")
    f = ease(min(1, u * 1.6))
    th = np.linspace(0, math.pi * f, 40)
    xm, rr = (X(36) + X(18)) / 2, (X(18) - X(36)) / 2
    sc.add(np.stack([xm - rr * np.cos(th), -0.4 - 0.9 * np.sin(th), np.zeros_like(th)], 1), AMBER, 3)
    cam = look_at([lerp(-3.6, -2.2, e)[()], 0.2, 5.0], [lerp(-3.2, -2.4, e)[()], 0.0, 0])
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


FALL = R30.uniform(0, 1, (26, 5))


def sh_rockfall(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    cliff(sc, hole=(0.0, -1.3), hw=0.7, hh=0.8)
    sc.grid_plane(4, 12, -2.3, ROCK * 0.6, c=(0, 3))
    for k, (a, b, c, d, w) in enumerate(FALL):
        t0 = k / len(FALL) * 0.75
        f = min(1, max(0, (u - t0) / 0.22))
        y_end = -2.0 + 0.45 * (k // 6) + 0.2 * b
        x_end = (a - 0.5) * 2.0
        y = lerp(3.8 + c, y_end, f * f)[()]
        p = [x_end, y, 0.6 + 0.6 * d]
        s = 0.35 + 0.3 * w
        if f > 0:
            sc.box(p, [s, s * 0.8, s], GOLD * (1.1 if f < 1 else 0.7), 2)
    cam = look_at(*orbit([0, -0.6, 0], 8.8, 0.45 - 0.2 * u, 0.15))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 18))


SKULLS = R30.uniform(0, 1, (24, 4))


def sh_bear_skulls(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    sc.grid_plane(5, 20, -0.2, ROCK * 0.7)
    for k, (a, b, c, d) in enumerate(SKULLS):
        if k / len(SKULLS) > 0.25 + e: continue
        p = [(a - 0.5) * 8, 0.0, (b - 0.5) * 8]
        skull(sc, p, 0.55, c * 6.28, GOLD * (0.6 + 0.5 * d), 1)
    for x in np.linspace(-0.4, 0.4, 4):        # griffures d'ours sur la paroi
        sc.add([[x - 1.0, 2.8, -4.2], [x - 0.7, 1.4, -4.2], [x - 0.6, 1.0, -4.2]], OCHRE * 0.9, 2)
    cam = look_at(*orbit([0, 0, -0.5], lerp(7.0, 5.6, e), 0.4 + 0.35 * u, 0.6))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 18))


CHARF = R30.uniform(-1, 1, (16, 3))


def sh_skull_block(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    sc.grid_plane(4, 16, -1.2, ROCK * 0.6)
    block(sc, [0, -0.6, 0], (1.3, 0.6, 1.0), GOLD, 2)
    skull(sc, [0.45, 0.32, 0.1], 0.75, 0.4, WHITE * (0.8 + 0.2 * math.sin(T * 2)), 2)
    for a, b, c in CHARF:
        p = [a * 1.1, 0.02, b * 0.8]
        sc.box(p, [0.07, 0.04, 0.07], CHAR * (0.6 + 0.4 * abs(c)), 1)
    for k in range(5):                         # autres crânes autour
        a = k * 1.3 + 0.5
        skull(sc, [3.0 * math.cos(a), -1.0, 3.0 * math.sin(a)], 0.35, a, GOLD * 0.35, 1)
    cams = [orbit([0.2, -0.2, 0], lerp(7.0, 5.6, e), 0.5 + 0.5 * u, 0.45),
            orbit([0.3, 0.0, 0.1], lerp(4.6, 3.9, e), 2.0 + 0.4 * u, 0.42)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 14))


def sh_spray_signs(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    for y in np.linspace(-3.6, 3.6, 20):
        sc.add(np.array([[x, y, wall_z(x, y)] for x in np.linspace(-2.8, 2.8, 30)]), ROCK * 0.55, 1)
    g = ease(min(1, u * 1.5))
    jet(sc, [-0.6, -1.6, 0.3], RED, T, 16, 2.4, 1, g, 0.5)
    jet(sc, [0.9, -0.6, 0.3], WHITE, T, 12, 1.8, 2, g * 0.9, 0.45)
    jet(sc, [-0.1, 0.8, 0.3], RED, T, 10, 1.4, 3, g * 0.8, 0.4)
    animal(sc, "mammoth", [1.0, 2.6, 0.25], 0.7, GOLD * 0.5, 1)
    cam = look_at([0.6 * math.sin(T * 0.35), 0.3, lerp(8.8, 7.4, e)[()]], [0, 0.2, 0])
    draw(img, sc, cam, fade=(2, 18))


def sh_volcano(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    th = np.linspace(0, 2 * math.pi, 40)
    for k in range(9):                        # cône
        f = k / 8; r = lerp(2.6, 0.45, f)[()]; y = -1.6 + 2.4 * f
        sc.add(np.stack([r * np.cos(th), np.full_like(th, y) + 0.05 * np.sin(5 * th + k), r * np.sin(th)], 1), GOLD * (0.4 + 0.4 * f), 1, closed=True)
    for a in np.linspace(0, 2 * math.pi, 12, endpoint=False):
        sc.seg([2.6 * math.cos(a), -1.6, 2.6 * math.sin(a)], [0.45 * math.cos(a), 0.8, 0.45 * math.sin(a)], GOLD * 0.5, 1)
    rg = np.random.default_rng(4)
    for k in range(26):                        # projections
        ang = rg.uniform(-0.6, 0.6); az = rg.uniform(0, 6.28); sp = rg.uniform(0.6, 1.0)
        f = (T * 0.6 * sp + k / 26) % 1
        d = np.array([math.sin(ang) * math.cos(az), math.cos(ang), math.sin(ang) * math.sin(az)])
        p = np.array([0, 0.8, 0]) + d * 3.2 * f - [0, 1.6 * f * f, 0]
        col = RED if k % 3 else WHITE
        sc.seg(p, p + d * 0.3, col * (1.1 - f), 2)
    if v % 2:
        cave = np.array([5.5, -1.6, 1.5])       # la grotte, à distance
        sc.circle(cave, 0.25, OCHRE, 2, n=16)
        jet(sc, cave + [0, 0.1, 0], RED, T, 8, 0.8, 1, 1.0, 0.5)
        arc = [lerp([0, 0.8, 0], cave, s_)[()] + [0, 2.5 * math.sin(math.pi * s_), 0] for s_ in np.linspace(0, ease(u * 1.4), 30)]
        if len(arc) > 1: sc.add(np.array(arc), WHITE * 0.6, 2)
        cam = look_at(*orbit([2.6, -0.6, 0.5], lerp(10.0, 9.0, e), 0.2 + 0.2 * u, 0.3))
    else:
        cam = look_at(*orbit([0, -0.2, 0], lerp(7.4, 6.4, e), -0.4 + 0.3 * u, 0.2))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 18))


def sh_sealed_gate(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    tunnel(sc, 0.0, -10.0, 12, b=0.8)
    f = ease(min(1, u * 1.4))
    for x in np.linspace(-1.9, 1.9, 9):        # barreaux qui descendent
        sc.seg([x, 2.4, 0.3], [x, lerp(2.4, -1.4, f)[()], 0.3], GOLD, 3)
    for y in (2.3, lerp(2.3, 0.4, f)[()], lerp(2.3, -1.3, f)[()]):
        sc.seg([-2.0, y, 0.3], [2.0, y, 0.3], GOLD, 2)
    sc.box([0.9, lerp(2.3, 0.0, f)[()], 0.4], [0.3, 0.35, 0.15], AMBER, 2)
    animal(sc, "lion", [-2.2, 0.4, -5.0], 1.0, OCHRE * 0.6, 2, ex=(0, 0, 1), flip=True)
    cam = look_at([0.3 * math.sin(T * 0.4), 0.2, lerp(5.5, 4.5, e)[()]], [0, 0.1, -4])
    draw(img, sc, cam, fade=(2, 16))


def sh_final_cave(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    tunnel(sc, 4.0, -14.0, 18)
    for k, z in enumerate((-3.0, -5.6, -8.4)):
        animal(sc, "lion", [-2.2, 0.4, z], 1.0, OCHRE * (0.9 - 0.25 * k), 2, ex=(0, 0, 1), flip=True)
    block(sc, [0.4, -1.1, -6.0], (0.6, 0.3, 0.5), GOLD * 0.8, 2)
    skull(sc, [0.6, -0.6, -6.0], 0.3, 0.6, WHITE * (0.7 + 0.3 * math.sin(T * 2)), 2)
    z = lerp(-1.0, 4.5, e)[()]
    cam = look_at([0.2, 0.0, z], [-0.3, -0.2, z - 7])
    k = 1 - 0.75 * ease(max(0, (u - 0.6) / 0.4))
    tmp = np.zeros_like(img); draw(tmp, sc, cam, fade=(1, 14)); img += tmp * k


def sh_bestiary_cats(img, u, t, v, T): sh_bestiary(img, u, t, 0, T)
def sh_bestiary_giants(img, u, t, v, T): sh_bestiary(img, u, t, 1, T)
def sh_bestiary_more(img, u, t, v, T): sh_bestiary(img, u, t, 2, T)
def sh_skull_wide(img, u, t, v, T): sh_skull_block(img, u, t, 0, T)
def sh_skull_close(img, u, t, v, T): sh_skull_block(img, u, t, 1, T)
def sh_volcano_close(img, u, t, v, T): sh_volcano(img, u, t, 0, T)
def sh_volcano_wide(img, u, t, v, T): sh_volcano(img, u, t, 1, T)
