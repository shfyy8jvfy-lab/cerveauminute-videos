# Plans propres à l'épisode 29 : le réacteur nucléaire naturel d'Oklo (Gabon)
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM, COPPER...)

URAN = np.array([0.45, 1.00, 0.55])     # BGR : vert uranium
WATER = np.array([0.95, 0.70, 0.35])    # bleu eau
ROCK = GOLD * 0.32
CLAY = np.array([0.30, 0.45, 0.70])
R29 = np.random.default_rng(29)


# ---------------------------------------------------------------- outils
def sphere(sc, c, r, col, w=1, nlat=7, nlon=10, rot=0.0):
    c = np.asarray(c, float)
    for k in range(1, nlat):
        la = -math.pi / 2 + math.pi * k / nlat
        sc.circle(c + [0, r * math.sin(la), 0], r * math.cos(la), col, w, n=48)
    th = np.linspace(-math.pi / 2, math.pi / 2, 30)
    for k in range(nlon):
        lo = rot + math.pi * k / nlon
        P = np.stack([c[0] + r * np.cos(th) * math.cos(lo), c[1] + r * np.sin(th), c[2] + r * np.cos(th) * math.sin(lo)], 1)
        sc.add(P, col, w); sc.add(P * [-1, 1, -1] + [2 * c[0], 0, 2 * c[2]], col, w)


def ll(lon, lat, r, rot=0.0, c=(0, 0, 0)):
    lo, la = math.radians(lon) + rot, math.radians(lat)
    return np.asarray(c, float) + r * np.array([math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)])


AFRICA = [(-17, 21), (-16, 28), (-10, 30), (-6, 36), (10, 37), (11, 33), (20, 31), (32, 31), (35, 28), (43, 12),
          (51, 12), (43, 0), (40, -15), (35, -25), (27, -34), (20, -35), (17, -29), (12, -17), (13, -6), (9, -1),
          (9, 4), (5, 5), (-5, 5), (-8, 4), (-13, 8), (-17, 14)]
OKLO = (13.2, -1.4)


def lens(sc, c, rx, ry, rz, col, w=2, n=6):
    """Lentille de minerai (ellipsoïde en fil de fer)."""
    c = np.asarray(c, float)
    th = np.linspace(0, 2 * math.pi, 40)
    for k in range(1, n):
        f = -1 + 2 * k / n; s = math.sqrt(1 - f * f)
        sc.add(np.stack([c[0] + rx * s * np.cos(th), np.full_like(th, c[1] + ry * f), c[2] + rz * s * np.sin(th)], 1),
               col * (0.5 + 0.5 * s), w if abs(f) < 0.4 else 1, closed=False)
    for a in (0, math.pi / 3, 2 * math.pi / 3):
        sc.add(np.stack([c[0] + rx * np.cos(th) * math.cos(a), c[1] + ry * np.sin(th), c[2] + rz * np.cos(th) * math.sin(a)], 1),
               col * 0.6, 1)


def strata(sc, b=1.0, size=4.5, ys=(-2.2, -1.5, -0.8, 0.9, 1.6, 2.3), depth=2.0, col=None):
    col = ROCK if col is None else col
    xs = np.linspace(-size, size, 50)
    for j, y in enumerate(ys):
        for z in (-depth, depth):
            sc.add(np.stack([xs, y + 0.12 * np.sin(xs * 0.9 + j), np.full_like(xs, z)], 1), col * b, 1)
        for x in (-size, size):
            sc.seg([x, y + 0.12 * math.sin(x * 0.9 + j), -depth], [x, y + 0.12 * math.sin(x * 0.9 + j), depth], col * b * 0.7, 1)


def nucleus(sc, c, r, col, b=1.0):
    c = np.asarray(c, float)
    for ax in ("y", "z", "x"):
        sc.circle(c, r, col * b, 2, n=20, axis=ax)


def neutrons(sc, c, T, n=14, R=2.6, col=None, b=1.0, speed=0.7):
    col = WHITE if col is None else col
    c = np.asarray(c, float)
    D = np.random.default_rng(7).normal(size=(n, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True)
    for k, d in enumerate(D):
        f = (T * speed + k / n) % 1
        p = c + d * R * f
        sc.seg(p, p + d * 0.22, col * b * (1 - f), 2)


def glow_pulse(T, per=2.2):
    return 0.55 + 0.45 * (0.5 + 0.5 * math.sin(T * 2 * math.pi / per))


# ---------------------------------------------------------------- plans
def sh_hook_reactor(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    strata(sc, 1.0)
    g = glow_pulse(T)
    lens(sc, [0, 0, 0], 2.0, 0.6, 1.3, URAN * g, 2)
    lens(sc, [0, 0, 0], 0.9, 0.28, 0.6, WHITE * g, 2, 4)
    neutrons(sc, [0, 0, 0], T, 18, 2.2, URAN, g)
    cams = [orbit([0, 0, 0], lerp(8.5, 5.2, e), 0.3 + 0.4 * u, lerp(0.5, 0.25, e)),
            orbit([0, 0, 0], 5.2, 1.4 + 0.3 * u, 0.15),
            orbit([0, 0, 0], 7.0, -0.6 + 0.3 * u, 0.45)]
    cam = look_at(*cams[v % 3]); stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 18))


def cyl(sc, c, r, h, col, w=2, n=20):
    c = np.asarray(c, float)
    sc.circle(c, r, col, w, n=n); sc.circle(c + [0, h, 0], r, col, w, n=n)
    for a in np.linspace(0, 2 * math.pi, 6, endpoint=False):
        sc.seg(c + [r * math.cos(a), 0, r * math.sin(a)], c + [r * math.cos(a), h, r * math.sin(a)], col * 0.6, 1)


def sh_pierrelatte(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    for i in range(3):
        for j in range(3):
            x, z = -1.6 + i * 1.6, -1.6 + j * 1.6
            cyl(sc, [x, 0, z], 0.45, 2.2, GOLD, 2)
            if i < 2: sc.seg([x + 0.45, 1.8, z], [x + 1.15, 1.8, z], GOLD * 0.6, 1)
            if j < 2: sc.seg([x, 0.4, z + 0.45], [x, 0.4, z + 1.15], GOLD * 0.6, 1)
    # échantillon contrôlé
    p = np.array([2.9, 0, 1.6])
    cyl(sc, p, 0.22, 0.6, URAN, 2, 14)
    a = 0.5 + 0.5 * math.sin(T * 6)
    sc.circle(p + [0, 0.3, 0], 0.4 + 0.15 * a, AMBER * (0.5 + 0.5 * a), 2, n=24)
    yscan = 0.05 + ((T * 0.6) % 1) * 2.2
    sc.add([[-2.3, yscan, -2.3], [2.3, yscan, -2.3], [2.3, yscan, 2.3], [-2.3, yscan, 2.3]], WHITE * 0.35, 1, closed=True)
    sc.grid_plane(4.5, 18, 0, ROCK)
    cam = look_at(*orbit(lerp([0, 1.0, 0], [1.2, 0.6, 0.8], e), lerp(9.0, 7.0, e), 0.4 + 0.3 * u, 0.42))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 18))


def sh_map_gabon(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    R = 2.2; rot = math.radians(-13.2) + 0.25 * (1 - e)
    sphere(sc, [0, 0, 0], R, GOLD * 0.35, 1, 9, 12, rot)
    sc.add([ll(lo, la, R * 1.005, rot) for lo, la in AFRICA], GOLD, 2, closed=True)
    p = ll(*OKLO, R * 1.01, rot)
    for k in range(3):
        r = 0.05 + ((T * 0.6 + k / 3) % 1) * 0.35
        nrm = p / np.linalg.norm(p)
        q1 = np.cross(nrm, [0, 1, 0]); q1 /= np.linalg.norm(q1); q2 = np.cross(nrm, q1)
        th = np.linspace(0, 2 * math.pi, 24)
        sc.add(p + r * (np.cos(th)[:, None] * q1 + np.sin(th)[:, None] * q2), URAN * (1 - (r - 0.05) / 0.35), 2)
    sc.seg(p, p * 1.35, WHITE, 2)
    cam = look_at(*orbit(lerp([0, 0, 0], p * 0.5, e), lerp(8.5, 5.2, e), 0.0, math.radians(-1.4) + 0.1))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 14))


ROCKV = R29.normal(size=(14, 3))


def sh_earth_moon(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    sphere(sc, [0, -0.4, 0], 1.5, GOLD * 0.8, 1, 7, 10, T * 0.2)
    sphere(sc, [1.6, 1.9, -0.6], 0.5, WHITE * 0.7, 1, 5, 6, T * 0.3)
    m = np.array([-1.7, 1.6 + 0.1 * math.sin(T), 0.4])
    V = ROCKV / np.linalg.norm(ROCKV, axis=1, keepdims=True) * (0.45 + 0.1 * np.abs(ROCKV[:, :1]))
    c, s = math.cos(T * 0.7), math.sin(T * 0.7)
    V = V @ np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]).T + m
    for i in range(len(V)):
        d = np.linalg.norm(V - V[i], axis=1);
        for j in np.argsort(d)[1:4]:
            if j > i: sc.seg(V[i], V[j], COPPER, 2)
    for cc in ([0, -0.4, 0], [1.6, 1.9, -0.6], m):  # même teneur partout
        nucleus(sc, cc, 0.18, URAN, 0.9)
    cam = look_at(*orbit([0, 0.4, 0], lerp(8.6, 7.6, e), -0.2 + 0.3 * u, 0.12))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 16))


def sh_gauge_drop(img, u, t, v, T):
    sc = Scene(); e = ease(min(1, u * 1.4))
    lo_, hi_ = 0.700, 0.725      # échelle très dilatée
    H_ = 3.6
    hval = lambda x: (x - lo_) / (hi_ - lo_) * H_
    for k in range(6):            # graduations
        y = H_ * k / 5 - 1.8
        sc.seg([-1.9, y, 0], [1.9, y, 0], WHITE * 0.18, 1)
    sc.box([-0.8, -1.8 + hval(0.720) / 2, 0], [0.9, hval(0.720), 0.9], GOLD, 2, grid=4)
    h2 = hval(lerp(0.720, 0.717, e)[()])
    sc.box([0.8, -1.8 + h2 / 2, 0], [0.9, h2, 0.9], URAN, 2, grid=4)
    yref = -1.8 + hval(0.720)
    sc.seg([-1.6, yref, 0.5], [1.6, yref, 0.5], AMBER * (0.6 + 0.4 * math.sin(T * 5)), 2)
    cam = look_at(*orbit([0, 0.1, 0], 5.6, -0.35 + 0.35 * u, 0.15))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


_MISS = R29.permutation(64)[:12]


def sh_missing_mass(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    n_miss = int(round(12 * e))
    gone = set(_MISS[:n_miss].tolist())
    for k in range(64):
        i, j, l = k % 4, (k // 4) % 4, k // 16
        c = np.array([i - 1.5, l - 1.5, j - 1.5]) * 0.9
        if k in gone:
            fl = 0.4 + 0.6 * (0.5 + 0.5 * math.sin(T * 5 + k))
            sc.box(c, [0.8, 0.8, 0.8], AMBER * fl * 1.2, 3)
        else:
            sc.box(c, [0.8, 0.8, 0.8], URAN * 0.35, 1)
    cams = [orbit([0, 0, 0], lerp(9.0, 7.4, e), 0.6 + 0.5 * u, 0.5),
            orbit([0, 0, 0], 6.8, 2.2 + 0.4 * u, 0.25)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


def sh_sample_core(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    r = 0.55; th = np.linspace(0, math.pi, 20)
    for x in np.linspace(-3, 3, 25):          # demi-carotte
        sc.add(np.stack([np.full_like(th, x), r * np.sin(th) - 0.2, r * np.cos(th)], 1), GOLD * 0.55, 1)
    for a in np.linspace(0, math.pi, 7):
        sc.seg([-3, r * math.sin(a) - 0.2, r * math.cos(a)], [3, r * math.sin(a) - 0.2, r * math.cos(a)], GOLD, 2 if a in (0, math.pi) else 1)
    # tronçon appauvri
    for x in np.linspace(0.3, 1.5, 7):
        sc.add(np.stack([np.full_like(th, x), r * np.sin(th) * 0.98 - 0.2, r * np.cos(th) * 0.98], 1), URAN * (0.6 + 0.4 * e), 2)
    xs = lerp(-3, 3, (T * 0.25) % 1)[()]
    sc.add(np.stack([np.full(30, xs), 0.8 * np.sin(np.linspace(0, 2 * math.pi, 30)) - 0.2,
                     0.8 * np.cos(np.linspace(0, 2 * math.pi, 30))], 1), WHITE * 0.6, 2)
    cam = look_at(*orbit(lerp([0, 0, 0], [0.9, 0, 0], e), lerp(7.0, 4.8, e), 0.25 + 0.2 * u, 0.4))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 14))


def sh_fission_split(img, u, t, v, T):
    sc = Scene()
    ph = (u * 2.2) % 1 if u < 0.9 else 0.95
    gen = int(u * 2.2)
    base = [np.array([0.0, 0, 0])]
    # neutron incident
    if ph < 0.3:
        p = lerp([-3.5, 0.6, 0], [0, 0, 0], ph / 0.3)
        sc.circle(p, 0.08, WHITE, 2, n=10, axis="z"); sc.seg(p, p + [-0.5, 0.08, 0], WHITE * 0.5, 2)
        nucleus(sc, [0, 0, 0], 0.8, URAN)
    else:
        f = ease((ph - 0.3) / 0.7)
        d = np.array([0.5, 0.8, 0.2]); d /= np.linalg.norm(d)
        nucleus(sc, d * 2.0 * f, 0.55, AMBER)
        nucleus(sc, -d * 2.0 * f, 0.55, AMBER)
        for k in range(3):
            a = 2 * math.pi * k / 3 + 0.4
            q = np.array([math.cos(a), -0.3, math.sin(a)]) * 3.2 * f
            sc.circle(q, 0.08, WHITE, 2, n=10, axis="z"); sc.seg(q * 0.85, q, WHITE * 0.6, 2)
            nucleus(sc, np.array([math.cos(a), -0.3, math.sin(a)]) * 3.6, 0.3, URAN * (0.4 + 0.6 * f))
    for k in range(10):   # noyaux voisins (la chaîne)
        a = 2 * math.pi * k / 10
        nucleus(sc, [5 * math.cos(a), 0.5 * math.sin(3 * a), 5 * math.sin(a)], 0.25, URAN * (0.3 + 0.3 * gen), 0.8)
    cam = look_at(*orbit([0, 0, 0], lerp(6.0, 7.5, u), 0.3 + 0.5 * u, 0.35))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 18))


def sh_enrich_past(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    hot = {7, 42, 77}
    for k in range(100):
        i, j = k % 10, k // 10
        c = [(i - 4.5) * 0.42, (j - 4.5) * 0.42, 0]
        if k in hot:
            sc.circle(c, 0.16, URAN * (0.6 + 0.4 * glow_pulse(T + k)), 2, n=14, axis="z")
            sc.circle(c, 0.08, WHITE, 1, n=10, axis="z")
        else:
            sc.circle(c, 0.1, GOLD * 0.45, 1, n=10, axis="z")
    # crayon de combustible moderne, à droite
    if e > 0.4:
        a = (e - 0.4) / 0.6
        cyl(sc, [3.0, -2.0, 0], 0.18, 4.0 * a, WHITE * 0.8, 2, 12)
        for k in range(int(10 * a)):
            sc.circle([3.0, -1.8 + k * 0.4, 0], 0.18, URAN * 0.7, 1, n=12)
    cam = look_at(*orbit(lerp([0, 0, 0], [0.8, 0, 0], e), lerp(6.0, 7.2, e), -0.25 + 0.4 * u, 0.1))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


def sh_water_cycle(img, u, t, v, T):
    sc = Scene()
    per = 4.0; ph = (T % per) / per
    wet = ph < 0.45
    g = (math.sin(ph / 0.45 * math.pi) if wet else 0.0)
    strata(sc, 0.8)
    lens(sc, [0, 0, 0], 2.0, 0.6, 1.3, URAN * (0.35 + 0.65 * g), 2)
    xs = np.linspace(-1.8, 1.8, 40)
    if wet:   # eau : lignes ondulées
        for k in range(5):
            y = -0.4 + k * 0.2
            sc.add(np.stack([xs * math.sqrt(max(0, 1 - (y / 0.6) ** 2)), y + 0.04 * np.sin(xs * 5 + T * 3), np.zeros_like(xs)], 1), WATER, 2)
        neutrons(sc, [0, 0, 0], T, 14, 1.8, URAN, g)
    else:     # vapeur : bulles qui montent
        for k in range(14):
            f = ((T * 0.8 + k / 14) % 1)
            x = -1.6 + 3.2 * (k * 0.37 % 1)
            sc.circle([x, 0.2 + f * 2.6, 0.3 * math.sin(k)], 0.08 + 0.1 * f, WHITE * 0.7 * (1 - f), 1, n=12, axis="z")
    cams = [orbit([0, 0.3, 0], 6.6, 0.2 + 0.25 * u, 0.25), orbit([0, 0.3, 0], 5.6, -0.5 + 0.25 * u, 0.1)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


def sh_geyser(img, u, t, v, T):
    sc = Scene()
    per = 3.0; ph = (T % per) / per; on = ph < 0.2
    g = 1.0 if on else 0.25
    lens(sc, [0, 1.4, 0], 1.6, 0.5, 1.0, URAN * g, 2)
    if on: neutrons(sc, [0, 1.4, 0], T, 14, 1.6, URAN, 1.0)
    # signal créneau qui défile : ON 0,5 h / OFF 2,5 h (à l'échelle)
    xs, ys = [], []
    for x in np.linspace(-3, 3, 400):
        q = ((x * 0.5 - T * 0.5 / per * 1.0) % 1 + 1) % 1
        xs.append(x); ys.append(-1.2 + (0.9 if q < 1 / 6 else 0.0))
    P = np.stack([xs, ys, np.zeros(len(xs))], 1)
    sc.add(P, URAN * 0.9, 2)
    sc.seg([-3, -1.3, 0], [3, -1.3, 0], WHITE * 0.3, 1)
    sc.seg([0, -1.5, 0], [0, -0.1, 0], WHITE * 0.6, 1)
    cam = look_at(*orbit([0, 0.2, 0], 6.0, 0.15 + 0.2 * u, 0.18))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


ZONES = [(-2.4 + 4.8 * k / 16 + R29.uniform(-0.1, 0.1), R29.uniform(-0.3, 0.3), R29.uniform(-1.0, 1.0)) for k in range(17)]


def sh_zones(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    sc.box([0, 0, 0], [6.0, 3.0, 3.0], ROCK * 1.4, 1)
    xs = np.linspace(-3, 3, 30)
    for z in (-1.5, 1.5):  # couche minéralisée inclinée
        sc.add(np.stack([xs, 0.35 - xs * 0.12, np.full_like(xs, z)], 1), GOLD * 0.6, 1)
        sc.add(np.stack([xs, -0.35 - xs * 0.12, np.full_like(xs, z)], 1), GOLD * 0.6, 1)
    n = int(1 + 16 * e)
    for k, (x, y, z) in enumerate(ZONES):
        far = k == 16
        c = [x if not far else 2.6, y - x * 0.12, z]
        if k < n:
            g = glow_pulse(T + k * 0.37)
            lens(sc, c, 0.3, 0.12, 0.25, (AMBER if far else URAN) * g, 2, 3)
    cams = [orbit([0, 0, 0], lerp(7.6, 5.8, e), 0.5 + 0.35 * u, 0.45), orbit([0, 0, 0], 5.6, -0.4 + 0.3 * u, 0.3)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


_P = R29.uniform(-1, 1, (40, 3))


def sh_waste_trapped(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    xs = np.linspace(-3, 3, 50)
    for k in range(14):   # argile feuilletée
        y = -1.6 + k * 0.25 + (0.6 if k >= 7 else 0.0)
        for z in (-1.0, 1.0):
            sc.add(np.stack([xs, y + 0.05 * np.sin(xs * 2 + k), np.full_like(xs, z)], 1), CLAY * (0.6 + 0.2 * (k % 2)), 1)
    lens(sc, [0, 0.1, 0], 1.6, 0.3, 0.9, URAN * 0.7, 2, 4)
    for k, p in enumerate(_P):   # produits de fission qui s'agitent sans sortir
        q = np.array([p[0] * 1.4, p[1] * 0.22 + 0.1, p[2] * 0.8]) + 0.04 * np.sin(T * 3 + k)
        sc.circle(q, 0.05, AMBER, 2, n=8, axis="z")
    cam = look_at(*orbit([0, 0.1, 0], lerp(6.8, 4.8, e), 0.35 + 0.25 * u, lerp(0.35, 0.15, e)))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


def sh_mine_out(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    for k in range(7):   # fosse à gradins
        s = 3.4 - k * 0.42; y = -k * 0.35
        sc.add([[-s, y, -s * 0.7], [s, y, -s * 0.7], [s, y, s * 0.7], [-s, y, s * 0.7]], GOLD * (0.9 - 0.08 * k), 2, closed=True)
        if k:
            for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                sc.seg([sx * (s + 0.42), y + 0.35, sz * (s + 0.42) * 0.7], [sx * s, y, sz * s * 0.7], GOLD * 0.35, 1)
    for k, (x, y, z) in enumerate(ZONES[:16]):   # réacteurs qui s'éteignent
        a = max(0.0, 1 - e * 1.6 + k * 0.03)
        if a > 0.02:
            lens(sc, [x * 0.8, -2.5 + y, z * 0.6], 0.28, 0.1, 0.22, URAN * a, 2, 3)
        else:
            sc.circle([x * 0.8, -2.5 + y, z * 0.6], 0.12, WHITE * 0.15, 1, n=10)
    sc.grid_plane(5, 20, 0.0, ROCK * 0.6)
    cam = look_at(*orbit([0, -1.4, 0], lerp(8.0, 6.6, e), 0.3 + 0.35 * u, 0.5))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 18))


def sh_final_reactor(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    strata(sc, 0.8)
    g = glow_pulse(T, 3.0) * lerp(1.0, 0.55, e)[()]
    lens(sc, [0, 0, 0], 2.0, 0.6, 1.3, URAN * g, 2)
    lens(sc, [0, 0, 0], 0.9, 0.28, 0.6, WHITE * g, 2, 4)
    neutrons(sc, [0, 0, 0], T, 18, 2.2, URAN, g, 0.5)
    cam = look_at(*orbit([0, 0, 0], lerp(5.6, 10.5, e), 1.0 + 0.5 * u, lerp(0.2, 0.55, e)))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 18))
