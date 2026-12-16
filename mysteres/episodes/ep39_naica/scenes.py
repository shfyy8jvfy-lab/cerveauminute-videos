# Plans propres à l'épisode 39 : la grotte aux cristaux géants de Naica (1 unité = 1 m dans la grotte)
ICE = np.array([1.00, 0.90, 0.66]); PALE = np.array([0.80, 0.95, 1.00])
WATER = np.array([0.90, 0.58, 0.18]); HOT = np.array([0.12, 0.28, 1.00]); ROCK = np.array([0.12, 0.34, 0.62])
TAU = 2 * math.pi


def faces(img, polys, cam, fov=0.8, near=0.15):
    """Facettes translucides : liste de (points, couleur), additives, basse définition."""
    eye, M = cam; f = (W / 2) / math.tan(fov / 2); k = 4
    lay = np.zeros((H // k, W // k, 3), np.float32)
    for pts, col in polys:
        P = (np.asarray(pts, float) - eye) @ M.T
        if P[:, 2].min() < near: continue
        q = np.stack([W / 2 + f * P[:, 0] / P[:, 2], H / 2 - f * P[:, 1] / P[:, 2]], 1) / k
        lo = np.floor(q.min(0)).astype(int); hi = np.ceil(q.max(0)).astype(int) + 1
        x0, y0 = max(lo[0], 0), max(lo[1], 0); x1, y1 = min(hi[0], W // k), min(hi[1], H // k)
        if x1 <= x0 or y1 <= y0: continue
        m = np.zeros((y1 - y0, x1 - x0), np.float32)
        cv2.fillConvexPoly(m, np.clip(q - [x0, y0], -9000, 9000).astype(np.int32), 1.0)
        lay[y0:y1, x0:x1] += m[..., None] * np.asarray(col, np.float32)
    img += cv2.resize(np.minimum(lay, 0.5), (W, H), interpolation=cv2.INTER_LINEAR)


def crystal(sc, polys, a, b, w, col=ICE, k=1.0, fill=0.07, roll=0.0, lw=2):
    """Poutre de gypse : prisme aplati à 6 faces, pointes biseautées, stries."""
    a, b = np.asarray(a, float), np.asarray(b, float); L = np.linalg.norm(b - a); d = (b - a) / (L + 1e-9)
    s = np.cross(d, [0.13, 1, 0.21]); s /= np.linalg.norm(s); r = np.cross(s, d)
    s, r = s * math.cos(roll) + r * math.sin(roll), -s * math.sin(roll) + r * math.cos(roll)
    sec = [(1, 0), (.55, .5), (-.55, .5), (-1, 0), (-.55, -.5), (.55, -.5)]
    tip = min(w * 1.1, L * .25)
    A = [a + d * tip * .9 + (s * x + r * y) * w / 2 for x, y in sec]
    B = [b - d * tip * (1 - .35 * x) + (s * x + r * y) * w / 2 for x, y in sec]
    ra = [a + s * w * .25, a - s * w * .25]; rb = [b + s * w * .25, b - s * w * .25]
    sc.add(A, col * k * .8, lw, True); sc.add(B, col * k, lw, True)
    sc.seg(*ra, col * k, lw); sc.seg(*rb, WHITE * k * 1.1, lw + 1)
    for i in range(6):
        sc.seg(A[i], B[i], (WHITE if i in (0, 2) else col) * k * (1 if i % 2 == 0 else .7), lw)
        sc.seg(A[i], ra[0 if i in (0, 1, 5) else 1], col * k * .7, 1); sc.seg(B[i], rb[0 if i in (0, 1, 5) else 1], col * k, 1)
    for e in (-.25, .1, .35):
        sc.seg(a + d * tip + (s * e + r * .5) * w / 2 * 1.0, b - d * tip + (s * e + r * .5) * w / 2, col * k * .3, 1)
    if polys is not None and fill:
        for i, m in ((1, 1.0), (0, .55), (4, .7)):
            j = (i + 1) % 6; polys.append(([A[i], A[j], B[j], B[i]], col * fill * k * m))


def cave_r(z, a):
    e = max(0.0, 1 - (z / 17.0) ** 2) ** .5
    n = .35 * math.sin(3 * a + z * .7) + .25 * math.sin(5 * a - z * 1.1) + .2 * math.sin(8 * a + z * 2.1)
    return np.array([(5.6 * e + n) * math.cos(a), max(-2.6 + .2 * math.sin(a * 9 + z), (4.3 * e + n) * math.sin(a)) + .4, z])


def cavern(sc, k=1.0, col=ROCK):
    zs = np.linspace(-16.5, 16.5, 23); al = np.linspace(0, TAU, 40)
    for z in zs: sc.add([cave_r(z, a) for a in al], col * k * .75, 1)
    for a in al[:-1:2]: sc.add([cave_r(z, a) for z in zs], col * k * .5, 1)


def beams():
    rg = np.random.default_rng(77); out = []
    for i in range(46):  # parois : on laisse un couloir central
        z = rg.uniform(-14, 13); side = -1 if i % 2 else 1; L = rg.uniform(3.5, 9.5)
        base = np.array([side * rg.uniform(1.5, 4.6), -2.2, z])
        d = np.array([-side * rg.uniform(-.5, .75), rg.uniform(.35, 1.0), rg.uniform(-.9, .9)]); d /= np.linalg.norm(d)
        tip = base + d * L; tip[1] = min(tip[1], 4.2); tip[0] = np.clip(tip[0], -4.8, 4.8)
        out.append((base, tip, rg.uniform(.35, .95), rg.uniform(0, 3)))
    out += [(np.array([-4.3, -2.1, -3.0]), np.array([3.6, 3.6, -8.2]), 1.05, .4), (np.array([4.4, -2.1, -1.0]), np.array([-3.4, 3.4, -5.5]), 1.0, 1.0),
            (np.array([-3.8, -2.0, 4.0]), np.array([2.2, 4.2, -1.5]), .9, 2.0)]
    return out


BEAMS = beams()
TUFT = [(np.array([x, -2.2, z]), np.array([x, -2.2, z]) + np.array([dx, h, dz])) for x, z, dx, h, dz in
        np.random.default_rng(4).uniform([-4.5, -14, -.5, .3, -.5], [4.5, 13, .5, 1.1, .5], (110, 5))]


def cave_full(sc, polys, k=1.0, col=ICE, grow=1.0, rock=ROCK, fill=.07, zmax=99):
    cavern(sc, k, rock)
    for a, b, w, r in BEAMS:
        if max(a[2], b[2]) < zmax: crystal(sc, polys, a, a + (b - a) * grow, w * (.35 + .65 * grow), col, k, fill, r)
    for a, b in TUFT:
        if a[2] < zmax: sc.add([a + [-.06, 0, 0], a + (b - a) * grow, a + [.06, 0, 0]], col * k * .5, 1)


def person(sc, c, h=1.75, yaw=0.0, col=GOLD, k=1.0, suit=False, t=0.0, arm=0.0):
    """Silhouette filaire casquée (volumes simples, sans visage)."""
    c = np.asarray(c, float); R = np.array([[math.cos(yaw), 0, math.sin(yaw)], [0, 1, 0], [-math.sin(yaw), 0, math.cos(yaw)]])
    P = lambda q: (np.asarray(q, float) * h) @ R.T + c
    th = np.linspace(0, TAU, 14 if not suit else 22)
    def limb(p, q, r0, r1, n=4, m=1.0):
        p, q = np.asarray(p, float), np.asarray(q, float); d = (q - p) / np.linalg.norm(q - p)
        s = np.cross(d, [0, 0, 1.0]); s /= np.linalg.norm(s); r = np.cross(s, d); n = n * (2 if suit else 1)
        for j in range(n + 1):
            f = j / n; rr = r0 + (r1 - r0) * f
            sc.add(P([p + (q - p) * f + (s * math.cos(a) + r * math.sin(a)) * rr for a in th]), col * k * .7 * m, 1)
        for a in th[:-1:2]: sc.add(P([p + (s * math.cos(a) + r * math.sin(a)) * r0, q + (s * math.cos(a) + r * math.sin(a)) * r1]), col * k * m, 1 if suit else 2)
    g = 1.25 if suit else 1.0
    for s in (-1, 1):
        limb([s * .06, .5, 0], [s * .075, .27, .015], .055 * g, .042 * g); limb([s * .075, .27, .015], [s * .08, .03, 0], .042 * g, .032 * g)
        sc.add(P([[s * .05, 0, -.04], [s * .11, 0, -.04], [s * .11, 0, .1], [s * .05, 0, .1]]), WHITE * k, 2, True)
        e = [s * .165, .62 + .05 * arm, .04 + .05 * arm]; limb([s * .125, .8, 0], e, .036 * g, .03 * g, 3); limb(e, [s * .15, .48 + .22 * arm, .1 + .12 * arm], .03 * g, .022 * g, 3)
    n = 12 if suit else 7
    for j in range(n + 1):
        f = j / n; y = .48 + .35 * f; rx = (.095 + .035 * f) * g; rz = .07 * g
        sc.add(P([[rx * math.cos(a), y, rz * math.sin(a)] for a in th]), col * k * .8, 2 if j in (0, n) else 1)
    for a in th[:-1:2]: sc.add(P([[.095 * g * math.cos(a), .48, .07 * g * math.sin(a)], [.13 * g * math.cos(a), .83, .07 * g * math.sin(a)]]), col * k * .8, 1)
    for el in np.linspace(-1.2, 1.4, 7 if suit else 5):
        sc.add(P([[.075 * math.cos(el) * math.cos(a), .925 + .08 * math.sin(el), .072 * math.cos(el) * math.sin(a)] for a in th]), col * k * 1.1, 2)
    sc.add(P([[.082 * math.cos(a), .95, .085 * math.sin(a)] for a in th]), WHITE * k, 2)
    sc.add(P([[-.02, .98, .07], [.02, .98, .07], [.02, .955, .08], [-.02, .955, .08]]), WHITE * k * 1.2, 3, True)
    return P


def lamp(sc, p, d, L=6, r=1.3, k=.35):
    p = np.asarray(p, float); d = np.asarray(d, float); d = d / np.linalg.norm(d); s = np.cross(d, [0, 1, 0]); s /= np.linalg.norm(s); q = np.cross(s, d)
    for a in np.linspace(0, TAU, 12, endpoint=False): sc.seg(p, p + d * L + (s * math.cos(a) + q * math.sin(a)) * r, PALE * k * .5, 1)


def bus(sc, c, L=11.0, col=AMBER, k=1.0):
    c = np.asarray(c, float); sc.box(c + [0, 1.65, 0], [L, 2.6, 2.4], col * k, 2)
    for s in (-1.2, 1.2):
        for i in range(8): x = -L / 2 + .5 + i * (L - .6) / 8; sc.add([c + [x, 1.6, s], c + [x + 1.05, 1.6, s], c + [x + 1.05, 2.6, s], c + [x, 2.6, s]], col * k * .9, 1, True)
        sc.seg(c + [-L / 2, 1.2, s], c + [L / 2, 1.2, s], col * k * .6, 1)
        for x in (-L * .3, L * .32):
            for r in (.5, .28): sc.circle(c + [x, .5, s], r, WHITE * k * .9, 2, 26, axis="z")


def drops(img, cam, t, n, col, up=1, box=(4.5, 3, 12), c=(0, .6, 0), seed=2, sp=.4, r=2):
    rg = np.random.default_rng(seed); P = rg.uniform(-1, 1, (n, 3)); P[:, 1] = (P[:, 1] + up * t * sp * (.5 + .5 * np.abs(P[:, 0])) + 1) % 2 - 1
    eye, M = cam; Q = (P * box + np.asarray(c) - eye) @ M.T; f = (W / 2) / math.tan(.4)
    for q in Q[Q[:, 2] > .5]:
        x, y = int(W / 2 + f * q[0] / q[2]), int(H / 2 - f * q[1] / q[2])
        if 0 <= x < W and 0 <= y < H: cv2.circle(img, (x, y), r + (2 if q[2] < 5 else 0), np.asarray(col).tolist(), 1 if r > 2 else -1, cv2.LINE_AA)


def waterplane(sc, polys, y, t, sx=5.2, z0=-15, z1=14, k=.8, n=26):
    xs = np.linspace(-sx, sx, 44)
    for z in np.linspace(z0, z1, n): sc.add(np.stack([xs, y + .06 * np.sin(xs * 2 + t * 2 + z), np.full(44, z)], 1), WATER * k, 1)
    polys.append(([[-sx, y, z0], [sx, y, z0], [sx, y, z1], [-sx, y, z1]], WATER * .06))


def finish(img, sc, polys, cam, fade, fov=.8):
    faces(img, polys, cam, fov); draw(img, sc, cam, fade=fade, fov=fov)


# ------------------------------------------------------------------ plans
def sh_hook_cave(img, u, t, v, T):
    sc, po = Scene(), []; cave_full(sc, po, 1.1)
    person(sc, (.2, -2.2, 1.5), yaw=3.14, col=AMBER, k=1.5); lamp(sc, (.2, -.5, 1.4), (-.1, .3, -1))
    if v == 0: cam = look_at([.9 - .5 * u, -.5 + .5 * u, lerp(15, 10.5, ease(u))], [0, .55, -2])
    else: cam = look_at([-1.6 + .9 * u, .3, 8.6 - 1.2 * u], [.2, .5, -2])
    finish(img, sc, po, cam, (3, 24))


def sh_hook_heat(img, u, t, v, T):
    sc, po = Scene(), []; h = ease(u * 1.6)
    col = lerp(ICE, HOT * 1.1, h); cave_full(sc, po, 1.0, col, rock=lerp(ROCK, HOT * .7, h))
    person(sc, (0, -2.2, 2.0), yaw=.3 + .2 * v, col=PALE, k=1.3)
    for j in range(3):
        r = .6 + ((t * .5 + j / 3) % 1) * 2.4; sc.circle((0, -1.3, 2), r, HOT * (1.3 - r * .35), 2, 48, axis="z")
    cam = look_at([.5 - .6 * u + .6 * v, -.6, lerp(9.2, 6.6, u)], [0, -.6, 1])
    finish(img, sc, po, cam, (3, 20)); drops(img, cam, t, 90, HOT * .9)


def mountain(sc, k=1.0, t=0):
    g = lambda x, z: 2.3 * math.exp(-((x * .55) ** 2 + (z * .6) ** 2)) + .12 * math.sin(x * 3 + z) * math.exp(-(x * x + z * z) * .08) + .1 * math.cos(z * 2.4 - x)
    xs = np.linspace(-5, 5, 46)
    for s in np.linspace(-5, 5, 30):
        sc.add([[x, g(x, s), s] for x in xs], GOLD * k * .55, 1); sc.add([[s, g(s, x), x] for x in xs], GOLD * k * .35, 1)


def minicave(sc, po, c, s=1.0, k=1.0):
    c = np.asarray(c, float); rg = np.random.default_rng(6)
    for a in np.linspace(0, math.pi, 7): sc.add([c + s * np.array([1.0 * math.cos(b), .5 * math.sin(b) * math.cos(a), .6 * math.sin(b) * math.sin(a)]) for b in np.linspace(0, TAU, 40)], ICE * k * .6, 1)
    for i in range(16):
        x = -.72 + i * .096; p = c + s * np.array([x, -.3, rg.uniform(-.3, .3)]); d = np.array([-x * .5 + rg.uniform(-.25, .25), rg.uniform(.35, .68), rg.uniform(-.15, .15)])
        crystal(sc, po, p, p + d * s, .09 * s, ICE, k, .12, i, 1)


def mine(sc, po, k=1.0, depth=-3.4):
    for x in (1.4, 1.62): sc.seg([x, 1.0, 0], [x, depth - .25, 0], WHITE * k, 2)
    for y in np.arange(.8, depth - .2, -.22): sc.seg([1.4, y, 0], [1.62, y, 0], GOLD * k * .6, 1)
    for y, x0 in ((-1.1, -1.6), (-2.2, -.6), (depth, .95)):
        for dy in (0, .2): sc.seg([x0, y + dy, 0], [1.4, y + dy, 0], GOLD * k, 2)
        for x in np.arange(x0, 1.4, .2): sc.seg([x, y, 0], [x, y + .2, 0], GOLD * k * .5, 1)
    sc.add([[1.25, 1.0, 0], [1.51, 1.9, 0], [1.77, 1.0, 0]], WHITE * k, 2); sc.circle([1.51, 1.85, 0], .12, WHITE * k, 2, 20, axis="z")
    minicave(sc, po, [-.1, depth + .1, 0], 1.0, k)


def sh_mountain(img, u, t, v, T):
    sc, po = Scene(), []; mountain(sc, 1.5 if v == 0 else .9); mine(sc, po, 1.0 if v else .7)
    y = lerp(1.4, -3.3, ease(u * 1.1 if v else 0))
    sc.box([1.51, y, 0], [.18, .18, .12], WHITE * 1.2, 3)
    if v == 0: cam = look_at(*orbit([.3, -.5, 0], lerp(8.6, 7.2, ease(u)), -.5 + .35 * u, .2))
    else: cam = look_at(*orbit(lerp([.4, -.6, 0], [.3, -2.8, 0], ease(u)), lerp(8.5, 6.4, u), -.15 + .2 * u, .06))
    stars(img, cam, T, .6); finish(img, sc, po, cam, (4, 18))


def sh_drill(img, u, t, v, T):
    sc, po = Scene(), []; k0 = ease((u - .35) * 2)
    for z in np.arange(-1, 9, .9):  # galerie
        sc.add([[1.9 * math.cos(a), max(-1.3, 1.9 * math.sin(a)) + .2, z] for a in np.linspace(0, TAU, 30)], GOLD * .6, 1)
    for a in np.linspace(0, TAU, 15): sc.add([[1.9 * math.cos(a), max(-1.3, 1.9 * math.sin(a)) + .2, z] for z in (-1, 8)], GOLD * .3, 1)
    rg = np.random.default_rng(3)  # front de taille : le trou s'ouvre
    for i in range(170):
        a, r = rg.uniform(0, TAU), 1.9 * math.sqrt(rg.uniform(0, 1)); p = np.array([r * math.cos(a), max(-1.1, r * math.sin(a)) + .2, -1])
        if r > 1.25 * k0: sc.add([p + rg.uniform(-.16, .16, 3) * [1, 1, .4] for _ in range(4)], ROCK * 1.5, 1, True)
    if k0 > 0:
        sc.add([[1.25 * k0 * (1 + .12 * math.sin(a * 5)) * math.cos(a), 1.1 * k0 * (1 + .1 * math.cos(a * 7)) * math.sin(a) + .2, -1] for a in np.linspace(0, TAU, 40)], WHITE, 3)
        for i in range(12): crystal(sc, po, [rg.uniform(-2, 2), -1.2, rg.uniform(-7, -2.5)], [rg.uniform(-1.8, 1.8), rg.uniform(.8, 2), rg.uniform(-7, -2.5)], .35, ICE, k0 * 1.2, .1, i)
    for s in (-1, 1): person(sc, (s * .85, -1.1, .9 + .2 * s), yaw=3.14 - .25 * s, col=AMBER, k=1.4, arm=1.0)
    j = .04 * math.sin(t * 60) * (u < .5)
    for s in (-1, 1): sc.seg([s * .65, -.02 + j, .6], [s * .3, .1 + j, -.95 + .4 * k0], WHITE, 4)
    cam = look_at([.5 - .9 * u, .5, lerp(6.6, 4.9, ease(u))], [0, .1, -1.5])
    finish(img, sc, po, cam, (2, 13))


def sh_forest(img, u, t, v, T):
    sc, po = Scene(), []; cave_full(sc, po, 1.1, fill=.085)
    if v == 0: cam = look_at([-1.2 + 1.4 * u, .2 + .6 * u, lerp(11.5, 7.5, u)], [.3 * u, .7, -4])
    else: cam = look_at([1.5 - .8 * u, 1.5, 7 - 2.5 * u], [-.6, .4, -5], roll=.06)
    finish(img, sc, po, cam, (2.5, 22))


def sh_beam_scale(img, u, t, v, T):
    sc, po = Scene(), []; sc.grid_plane(9, 18, -2.6, DIM * .7); g = ease(u * 1.5 + v)
    crystal(sc, po, [-5.5, 1.6, 0], [5.5, 1.6, 0], 1.0, ICE, 1.2, .16, .5, 3)
    bus(sc, (0, -2.6, 0), k=1.1); person(sc, (6.4, -2.6, 0), yaw=0, col=GOLD, k=1.3)
    sc.seg([-5.5, 2.9, 0], [-5.5 + 11 * g, 2.9, 0], WHITE, 3)
    for i in range(12):
        if i <= 11 * g: sc.seg([-5.5 + i, 2.9, 0], [-5.5 + i, 3.15 + .15 * (i % 11 == 0), 0], WHITE, 2)
    cam = look_at(*orbit([0, .1, 0], lerp(17.5, 16, u) if v == 0 else 16 - u, (.95 if v == 0 else -.55) - .3 * u * (1 if v == 0 else -1), .16))
    finish(img, sc, po, cam, (8, 34))


def thermo(sc, c, s, lvl, k=1.0):
    c = np.asarray(c, float); r = .16
    for dz in (0,):
        sc.add([c + s * np.array(p) for p in [(-r, .25, 0), (-r, 2.2, 0), (-.08, 2.34, 0), (.08, 2.34, 0), (r, 2.2, 0), (r, .25, 0)]], WHITE * k, 3)
        sc.add([c + s * np.array([.3 * math.cos(a), .3 * math.sin(a), 0]) for a in np.linspace(math.pi / 2 - .55, math.pi / 2 + .55 - TAU, 40)], WHITE * k, 3)
        for x in np.linspace(-.1, .1, 7): sc.seg(c + s * np.array([x, 0, 0]), c + s * np.array([x, .25 + 1.85 * lvl, 0]), HOT * 1.2 * k, 4)
        for q in (.06, .12, .18, .24): sc.circle(c, q * s, HOT * 1.2 * k, 4, 26, axis="z")
        for i in range(11): sc.seg(c + s * np.array([r + .04, .3 + i * .18, 0]), c + s * np.array([r + (.2 if i % 5 == 0 else .12), .3 + i * .18, 0]), WHITE * k * .8, 2)


def sh_heat(img, u, t, v, T):
    sc, po = Scene(), []; cave_full(sc, po, .5, lerp(ICE, HOT, .75), rock=HOT * .5, fill=.05)
    lv = .25 + .6 * ease(u * 1.3 + v); thermo(sc, (1.25, -1.9, 4), 1.15, min(lv, .85)); person(sc, (-.75, -2.1, 4), h=2.1, yaw=.4, col=PALE, k=1.3)
    for j in range(7):
        y = np.linspace(-1.8, 1.2, 30); x = -1.75 + j * .33
        sc.add(np.stack([x + .07 * np.sin(y * 5 - t * 5 + j), y + .2, np.full(30, 3.6)], 1), HOT * .55, 2)
    cam = look_at([.35 * math.sin(u * 2 + v), -.5, 10 - .7 * u - .5 * v], [.15, -.65, 3])
    finish(img, sc, po, cam, (3, 18)); drops(img, cam, t, 130, WATER * 1.1, -1, sp=.25, r=3)


def sh_clock(img, u, t, v, T):
    sc = Scene(); p = ease(u); red = lerp(GOLD, HOT * 1.2, p)
    for r, w in ((1.5, 4), (1.38, 1), (1.6, 1)): sc.circle([0, 0, 0], r, red, w, 100, axis="z")
    for i in range(60):
        a = TAU * i / 60; L = .2 if i % 5 == 0 else .08; sc.seg([1.36 * math.sin(a), 1.36 * math.cos(a), 0], [(1.36 - L) * math.sin(a), (1.36 - L) * math.cos(a), 0], WHITE if i <= 10 else red * .6, 4 if i <= 10 and i % 5 == 0 else 2)
    a1 = TAU / 6 * min(1, u * 1.15)  # dix minutes sur soixante
    for a in np.linspace(0, a1, 46): sc.seg([0, 0, -.02], [1.12 * math.sin(a), 1.12 * math.cos(a), -.02], HOT * .75, 3)
    sc.seg([0, 0, .05], [1.2 * math.sin(a1), 1.2 * math.cos(a1), .05], WHITE, 6); s = t * 1.5; sc.seg([0, 0, .08], [1.3 * math.sin(s), 1.3 * math.cos(s), .08], AMBER, 2)
    for z in (-.15, -.3): sc.circle([0, 0, z], 1.5, red * .4, 1, 80, axis="z")
    cam = look_at(*orbit([0, 0, 0], lerp(6.0, 5.2, u), -.35 + .5 * u, .12)); draw(img, sc, cam, fade=(2, 12)); drops(img, cam, t, 60, HOT * .6, box=(3, 4, 3), c=(0, 0, -1))


def sh_suit(img, u, t, v, T):
    sc, po = Scene(), []; P = person(sc, (0, -1.05, 0), h=2.2, yaw=.5 + 1.1 * (u + v) / 2, col=GOLD, k=1.0, suit=True)
    n = ease(u * 1.8 + v); sp = 0
    R = [(x, y, z) for z in (.092, -.092) for y in (.53, .61, .69, .77) for x in (-.055, .055)]
    for i, (x, y, z) in enumerate(R):  # poches de glace
        if i / len(R) > n: continue
        q = [P([x + dx, y + dy, z * g]) for g in (1, 1.28) for dx, dy in ((-.042, -.032), (.042, -.032), (.042, .032), (-.042, .032))]
        for o in (0, 4): sc.add(q[o:o + 4], ICE * 1.1, 2, True)
        for j in range(4): sc.seg(q[j], q[j + 4], ICE, 1)
        po.append((q[4:8], ICE * .2))
    for k in range(40):
        a = k * 2.4 + t * .3; r = .65 + .25 * math.sin(k * 1.7); y = -1.1 + ((k * .137 + t * .12) % 1) * 2.3
        c = np.array([r * math.cos(a), y, r * math.sin(a)])
        for b in (0, math.pi / 3, 2 * math.pi / 3): e = .035 * np.array([math.cos(b), math.sin(b), 0]); sc.seg(c - e, c + e, ICE * .8, 1)
    sc.circle([0, -1.05, 0], .9, GOLD * .6, 2); sc.circle([0, -1.05, 0], 1.1, GOLD * .3, 1)
    cam = look_at(*orbit([0, .05, 0], lerp(4.6, 4.0, u) if v == 0 else 3.4 - .3 * u, .0, .08)); finish(img, sc, po, cam, (2, 9))


def sh_flooded(img, u, t, v, T):
    if v in (0, 2):
        sc, po = Scene(), []; cave_full(sc, po, .95, lerp(ICE, WATER, .3), rock=WATER * .6, grow=.75 + .25 * v / 2 * u if v else .6 + .15 * u)
        if v == 0: cam = look_at([-.6 + u, .4, 11.5 - 2 * u], [0, .5, -3])
        else: cam = look_at([1.2 - 1.6 * u, .9 - .5 * u, 8.5 - 1.5 * u], [0, .5, -4])
        for j in range(9):
            xs = np.linspace(-5, 5, 50); sc.add(np.stack([xs, 3.6 + .12 * np.sin(xs * 1.7 + t * 1.6 + j), np.full(50, -10. + 2 * j)], 1), WATER * .8, 1)
        finish(img, sc, po, cam, (2.5, 22)); drops(img, cam, t, 110, WATER * 1.2, 1, sp=.2, r=3); return
    sc, po = Scene(), []; minicave(sc, po, [0, 1.3, 0], 1.7, 1.1)
    for k in range(14):  # magma
        y = -3.4 + .13 * k; xs = np.linspace(-3, 3, 60)
        top = -1.7 - .22 * xs ** 2 * .6
        sc.add(np.stack([xs, np.minimum(y, top) + .05 * np.sin(xs * 4 + t * 2 + k), np.full(60, (k % 5) * .25 - .5)], 1), HOT * (.7 + .4 * math.sin(k + t)), 2)
    for j in range(9):
        x = -1.6 + .4 * j; ys = np.linspace(-1.6, .4, 26); f = (t * .7 + j * .23) % 1
        sc.add(np.stack([x + .09 * np.sin(ys * 5 - t * 4 + j), ys, np.zeros(26)], 1), lerp(HOT, AMBER, f) * .8, 2)
    cam = look_at(*orbit([0, -.4, 0], lerp(8.2, 7.4, u), -.2 + .4 * u, .1)); finish(img, sc, po, cam, (3, 14)); drops(img, cam, t, 60, WATER, 1, (1.5, .7, .8), (0, 1.3, 0), sp=.4)


def sh_lattice(img, u, t, v, T):
    sc, po = Scene(), []; n = 7; g = u * 1.2
    for i in range(n):
        for j in range(5):
            for k in range(3):
                p = np.array([(i - 3) * .42 + .12 * (j % 2), (j - 2.6) * .42, (k - 1) * .42]); d = 0
                if j == 4: d = max(0, 1 - ease(g * 2.2 - (i * 3 + k) / 21 * 1.2)); p = p + np.array([math.sin(i * 3 + k), 2.2, math.cos(i + k * 2)]) * d
                c = AMBER if (i + j + k) % 2 else ICE
                for ax in "xyz": sc.circle(p, .085, (WHITE if j == 4 else c) * (1 - .3 * d), 2, 12, axis=ax)
                if i < n - 1 and d < .01 and j < 4: sc.seg(p, p + [.42, 0, 0], ICE * .55, 1)
                if 0 < j and d < .01: sc.seg(p, p - [.12 * (1 if j % 2 else -1), .42, 0], ICE * .55, 1)
                if k < 2 and d < .01 and j < 4: sc.seg(p, p + [0, 0, .42], ICE * .4, 1)
    cam = look_at(*orbit([0, .1, 0], lerp(5.8, 5.0, u), .4 + .4 * u + .5 * v, .28)); draw(img, sc, cam, fade=(2, 10))


def sh_hair(img, u, t, v, T):
    sc, po = Scene(), []; th = np.linspace(0, TAU, 40); ys = np.linspace(-2.1, 2.1, 22)
    for y in ys:  # cheveu agrandi, écailles
        sc.add([[-.85 + (.62 + .03 * math.sin(a * 4 + y * 3)) * math.cos(a), y + .07 * math.sin(a * 3 + y * 5), .62 * math.sin(a)] for a in th], AMBER * .95, 1 if y < 2 else 3)
    for a in th[:-1:3]: sc.seg([-.85 + .62 * math.cos(a), -2.1, .62 * math.sin(a)], [-.85 + .62 * math.cos(a), 2.1, .62 * math.sin(a)], AMBER * .6, 1)
    w = .62 * ease(u * 1.15 + .05 + v)  # couche déposée en un siècle (≈ 0,04 mm contre ≈ 0,07 mm)
    sc.box([.55, 0, 0], [.22, 4.2, 1.2], ICE * .6, 1, grid=6); sc.box([.66 + w / 2, 0, 0], [w, 4.2, 1.2], WHITE, 3)
    for q in np.linspace(0, w, max(2, int(w * 14))): sc.seg([.66 + q, -2.1, .6], [.66 + q, 2.1, .6], ICE * .9, 1)
    po.append(([[.66, -2.1, .6], [.66 + w, -2.1, .6], [.66 + w, 2.1, .6], [.66, 2.1, .6]], ICE * .2))
    for a, b in ((-1.47, -.23), (.66, .66 + w)):
        sc.seg([a, -2.45, .6], [b, -2.45, .6], WHITE, 3)
        for x in (a, b): sc.seg([x, -2.6, .6], [x, -2.3, .6], WHITE, 3)
    cam = look_at(*orbit([.05, -.1, 0], lerp(7.6, 7.0, u), -.3 + .4 * u, .1)); finish(img, sc, po, cam, (3, 13))


def sh_million(img, u, t, v, T):
    sc, po = Scene(), []; g = .12 + .88 * ease(u * 1.15 if v == 0 else 1)
    sc.circle([0, -2.3, 0], 1.7, GOLD * .5, 2); sc.circle([0, -2.3, 0], 2.0, GOLD * .3, 1)
    rg = np.random.default_rng(15)
    for i in range(15):
        a = i * 2.4; r = rg.uniform(.2, 1.2); d = np.array([math.cos(a) * .75, 1.1 if i % 3 else 2.0, math.sin(a) * .75]); L = (1.5 + rg.uniform(0, 1.2)) * g
        p = np.array([r * math.cos(a), -2.3, r * math.sin(a)]); crystal(sc, po, p, p + d * L, .34 * g, ICE, .8, .08, i)
    crystal(sc, po, [0, -2.3, 0], [.5 * g, -2.3 + 5 * g, 0], .85 * g, ICE, 1.25, .16, .6, 3)
    for i in range(34):  # spirale du temps
        a = i * .35 - t * .8; f = i / 34
        if f < g: sc.seg([(2.2) * math.cos(a), -2.3 + 4.8 * f, 2.2 * math.sin(a)], [2.2 * math.cos(a + .25), -2.3 + 4.8 * (f + .02), 2.2 * math.sin(a + .25)], AMBER, 3)
    cam = look_at(*orbit([.1, .0, 0], 8.4 - .4 * u, .3 + .5 * u + .6 * v, .14)); finish(img, sc, po, cam, (4, 16))


def germ(sc, c, s, yaw, pit, t, col, k=1.0, big=False):
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pit), math.sin(pit)
    R = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[cp, -sp, 0], [sp, cp, 0], [0, 0, 1]]); P = lambda q: np.asarray(q, float) @ R.T * s + np.asarray(c, float)
    f = lambda x: .42 * math.sqrt(max(0, 1 - max(0, abs(x) - .65) ** 2 / .1764)); xs = np.linspace(-1.07, 1.07, 23)
    for a in np.linspace(0, TAU, 16 if big else 6, endpoint=False): sc.add(P([[x, f(x) * math.cos(a), f(x) * math.sin(a)] for x in xs]), col * k * .8, 1)
    for x in np.linspace(-1, 1, 13 if big else 5): sc.add(P([[x, f(x) * math.cos(a), f(x) * math.sin(a)] for a in np.linspace(0, TAU, 22 if big else 10)]), col * k * .8, 1)
    if big:
        L = np.linspace(0, 1, 90); sc.add(P([[.6 * math.cos(l * TAU), .16 * math.sin(l * 2 * TAU) + .06 * math.sin(l * 70), .16 * math.sin(l * TAU) + .06 * math.cos(l * 70)] for l in L]), WHITE * k, 2)
        for j in range(4): a = j * 1.57; sc.add(P([[-1 - l, (.2 + .1 * l) * math.cos(a) + .12 * math.sin(l * 6 - t * 5 + j) * min(1, 2 * l), (.2 + .1 * l) * math.sin(a)] for l in np.linspace(0, 1.8, 30)]), WHITE * k * .6, 2)


def sh_inclusion(img, u, t, v, T):
    sc, po = Scene(), []; crystal(sc, po, [-.6, -5, 0], [.6, 5, 0], 3.6, ICE, .9, .07, .3, 3)
    for i in range(3):  # bulle de fluide piégée
        for a in np.linspace(0, math.pi, 7): sc.add([[(.95 - .02 * i) * math.cos(b) * (1 + .15 * math.cos(2 * b)), .6 * math.sin(b) * math.cos(a), .6 * math.sin(b) * math.sin(a)] for b in np.linspace(0, TAU, 44)], WATER * (1.1 if i == 0 else .4), 2 if i == 0 else 1)
    for i in range(9): germ(sc, [.6 * math.cos(i * 2.4) * (.3 + .08 * i), .28 * math.sin(i * 1.9), .25 * math.sin(i * 2.4)], .1, i + .05 * t, .5 * math.sin(i), t, AMBER, 1.3)
    cam = look_at(*orbit([0, 0, 0], lerp(9.5, 5.0, ease(u)) if v == 0 else 4.6 - 1.0 * u, .5 - .4 * u + .3 * v, .1)); finish(img, sc, po, cam, (2, 13))


def sh_microbes(img, u, t, v, T):
    sc = Scene(); w = ease(u * 1.8 + v)
    germ(sc, [0, .1, 0], 1.0, .4 + .25 * math.sin(t * .6) * w, .35 + .1 * math.sin(t), t * w, lerp(WATER * .6, AMBER * 1.2, w), 1.0, True)
    rg = np.random.default_rng(5)
    for i in range(22): p = rg.uniform(-1, 1, 3) * [2.0, 3.2, 2.0]; germ(sc, p + [0, 0, -1.6] + .12 * w * np.array([math.sin(t * 2 + i), math.cos(t * 1.7 + i), 0]), .2, i + t * .4 * w, math.sin(i * 2), t, lerp(WATER * .5, AMBER, w), .8)
    cam = look_at(*orbit([0, 0, 0], 5.6 - .5 * u, -.3 + .4 * u + .4 * v, .12)); draw(img, sc, cam, fade=(2, 11))


def section(sc, po, lvl, t, k=1.0):
    mountain(sc, .3 * k); mine(sc, po, k); xs = np.linspace(-2.9, 2.9, 70)
    for j, y in enumerate(np.arange(-5.2, lvl, .17)): sc.add(np.stack([xs, y + .03 * np.sin(xs * 3 + t * 2 + j), np.full(70, .1)], 1), WATER * .55, 1)
    sc.add(np.stack([xs, lvl + .05 * np.sin(xs * 3 + t * 2), np.full(70, .1)], 1), WATER * 1.3, 4)
    po.append(([[-2.9, -5.2, .1], [2.9, -5.2, .1], [2.9, lvl, .1], [-2.9, lvl, .1]], WATER * .10))


def sh_pump(img, u, t, v, T):
    sc, po = Scene(), []; section(sc, po, lerp(-3.0, -4.15, ease(u + v * .6)), t)
    sc.seg([2.0, -4.4, .2], [2.0, 1.0, .2], WHITE, 3); sc.seg([2.14, -4.4, .2], [2.14, 1.0, .2], WHITE, 3); sc.box([2.07, -4.4, .2], [.5, .36, .3], WHITE * 1.2, 3, 3)
    for i in range(12): y = -4.3 + ((i / 12 + t * .25) % 1) * 5.2; sc.add([[2.02, y, .2], [2.07, y + .12, .2], [2.12, y, .2]], WATER * 1.5, 3)
    cam = look_at(*orbit([.2, -2.1, 0], 9.0 - .6 * u, -.12 + .2 * u, .05)); finish(img, sc, po, cam, (4, 17))


def sh_rising(img, u, t, v, T):
    sc, po = Scene(), []; section(sc, po, lerp(-4.4, -3.75, ease(u)) if v == 0 else -3.75 + .25 * u, t)
    for i in range(16):  # jet de la fuite
        f = (i / 16 + t * .8) % 1; p = np.array([-2.0 + 1.1 * f, -2.9 - 1.0 * f ** 2, .2]); sc.seg(p, p + [.09, -.1 * f - .02, 0], WHITE, 4)
    sc.circle([-2.0, -2.9, .2], .12 + .05 * math.sin(t * 8), HOT * 1.2, 4, 24, axis="z")
    cam = look_at(*orbit([-.2, -3.0, 0], lerp(6.8, 5.9, u), .12 - .2 * u, .05)); finish(img, sc, po, cam, (3, 14))


def sh_final_water(img, u, t, v, T):
    sc, po = Scene(), []; k = 1.05 - .12 * v; cave_full(sc, po, k, lerp(ICE, WATER, .12 * v))
    waterplane(sc, po, -2.2 + 1.3 * (u + v), t, k=1.3)
    cam = look_at([.7 - .5 * u - .5 * v, 1.5, 12.2 - 1.4 * (u + v)], [0, .3, -3]); finish(img, sc, po, cam, (3, 24))


def sh_final_mountain(img, u, t, v, T):
    sc, po = Scene(), []; g = ease(u * 1.1) if v == 0 else 1.0; mountain(sc, .6 + 1.0 * g); minicave(sc, po, [0, -2.2, 0], 1.6, 1.25 + .2 * math.sin(t * 2))
    cam = look_at(*orbit(lerp([0, -2.1, 0], [0, -.6, 0], g), lerp(4.8, 9.2 + v * u, g), -.4 + .5 * g, .1 + .1 * g)); stars(img, cam, T, .8); finish(img, sc, po, cam, (4, 20))
