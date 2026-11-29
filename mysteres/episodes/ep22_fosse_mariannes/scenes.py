# Plans propres à l'épisode 22 : la fosse des Mariannes
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM...)

SEA = np.array([0.85, 0.55, 0.18])     # BGR : bleu océan
CYAN = np.array([1.00, 0.85, 0.30])
DEEP = np.array([0.55, 0.30, 0.10])
RED = np.array([0.25, 0.25, 1.00])
PALE = np.array([0.85, 0.80, 0.95])     # chair translucide
R22 = np.random.default_rng(22)
PART = R22.uniform(-1, 1, (900, 3))


def _rx(a):
    c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def _ry(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def _rz(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def particles(sc, c, size, n=250, col=SEA, drift=0.0, T=0.0, w=1):
    c = np.asarray(c, float)
    for k in range(n):
        p = PART[k].copy()
        p[1] = ((p[1] + 1 + drift * T * (0.6 + 0.4 * abs(PART[k + 1, 0]))) % 2) - 1
        q = c + p * size
        sc.seg(q, q + [0, 0.03 * size[1] / 3, 0], col * (0.4 + 0.4 * abs(PART[k + 2, 2])), w)


# ---------------------------------------------------------------- relief de la fosse
def trench_y(x, z, depth=3.0, w=1.3):
    """profil en V arrondi, axe de la fosse le long de z, légèrement courbé."""
    xc = 0.6 * math.sin(z * 0.35)
    d = depth * math.exp(-((x - xc) / w) ** 2)
    return -0.4 - d - 0.12 * math.sin(3 * z + x) * math.exp(-((x - xc) / (2 * w)) ** 2)


def trench(sc, depth=3.0, nx=34, nz=34, sx=5.0, sz=6.0, b=1.0, c=(0, 0, 0)):
    c = np.asarray(c, float)
    xs = np.linspace(-sx, sx, nx); zs = np.linspace(-sz, sz, nz)
    def pl(P, f, w):
        for a, bb in zip(P[:-1], P[1:]):
            dd = min(1.0, max(0.0, (-(a[1] - c[1]) - 0.4) / depth))
            sc.seg(a, bb, (DEEP * 1.2 * (1 - dd) + CYAN * 0.85 * dd) * f * b, w)
    for z in zs:
        pl(np.array([[x, trench_y(x, z, depth), z] for x in xs]) + c, 1.0, 1)
    for x in xs[::2]:
        pl(np.array([[x, trench_y(x, z, depth), z] for z in zs]) + c, 0.7, 1)


def surface(sc, y=0.0, size=6, n=20, b=1.0, c=(0, 0)):
    sc.grid_plane(size, n, y, SEA * 0.32 * b, c)


# ---------------------------------------------------------------- bathyscaphe Trieste
def trieste(sc, pos=(0, 0, 0), s=1.0, b=1.0, crack=0.0, window=True):
    p = np.asarray(pos, float)
    col = GOLD * b
    # flotteur : fuseau le long de x
    xs = np.linspace(-1.0, 1.0, 11)
    for x in xs:
        r = 0.32 * math.sqrt(max(0.0, 1 - (x / 1.05) ** 2)) + 0.02
        sc.circle(p + [x * s, 0.0, 0], r * s, col * 0.6, 1, n=24, axis="x")
    for k in range(8):
        a = k * math.pi / 4
        P = [p + [x * s, (0.32 * math.sqrt(max(0, 1 - (x / 1.05) ** 2)) + 0.02) * s * math.cos(a),
                  (0.32 * math.sqrt(max(0, 1 - (x / 1.05) ** 2)) + 0.02) * s * math.sin(a)] for x in xs]
        sc.add(P, col * 0.8, 2)
    # kiosque
    sc.box(p + [0.1 * s, 0.42 * s, 0], [0.3 * s, 0.18 * s, 0.2 * s], col * 0.8, 2)
    # sphère d'observation (gondole) sous le flotteur
    g = p + [0.05 * s, -0.55 * s, 0]
    R = 0.2 * s
    for k in range(5):
        y = -R + 2 * R * (k + 0.5) / 5
        sc.circle(g + [0, y, 0], math.sqrt(R * R - y * y), WHITE * 0.8 * b, 1, n=24)
    for ax in ("x", "z"):
        sc.circle(g, R, WHITE * b, 2, n=32, axis=ax)
    sc.seg(p + [0.05 * s, -0.3 * s, 0], g + [0, R, 0], col * 0.7, 2)
    if window:
        sc.circle(g + [0, 0, R * 1.01], R * 0.28, CYAN * b, 2, n=18, axis="z")
    if crack > 0:
        wc = g + [0, 0, R * 1.02]
        for k in range(6):
            a = k * 1.05 + 0.3
            L = R * 0.28 * crack * (0.6 + 0.4 * (k % 2))
            q1 = wc + [L * 0.5 * math.cos(a), L * 0.5 * math.sin(a), 0]
            q2 = wc + [L * math.cos(a + 0.25), L * math.sin(a + 0.25), 0]
            sc.add([wc, q1, q2], RED * 1.2, 2)
    return g


def depth_ticks(sc, x, y0, y1, step, col, z=0.0, w=0.15):
    k = math.ceil(y1 / step)
    y = k * step
    while y <= y0 + 1e-6:
        sc.seg([x - w, y, z], [x + w, y, z], col, 2)
        y += step


# ---------------------------------------------------------------- animaux
def fish(sc, pos, s=1.0, yaw=0.0, ph=0.0, col=PALE, b=1.0):
    """poisson-limace : grosse tête ronde, corps effilé, longues nageoires dorsale et anale."""
    p = np.asarray(pos, float); Ry = _ry(yaw)
    xs = np.linspace(-0.5, 0.55, 14)
    def half(x):  # demi-hauteur
        return 0.17 * math.exp(-((x + 0.25) / 0.45) ** 2) + 0.02
    def bend(x):
        return 0.08 * math.sin(ph + 4 * x) * max(0.0, x + 0.2)
    secs = []
    for x in xs:
        h = half(x); w = h * 0.75
        th = np.linspace(0, 2 * math.pi, 16, endpoint=False)
        S = np.stack([np.full(16, x), h * np.sin(th), w * np.cos(th) + bend(x)], 1)
        secs.append(S)
        sc.add((S @ Ry.T) * s + p, col * 0.45 * b, 1, closed=True)
    for j in range(0, 16, 4):
        sc.add((np.array([S[j] for S in secs]) @ Ry.T) * s + p, col * 0.8 * b, 2)
    # nageoires (dorsale + anale) jusqu'à la queue
    for sg in (1, -1):
        F = [[x, sg * (half(x) + 0.06 * (1 - abs(x - 0.15))), bend(x)] for x in np.linspace(-0.2, 0.6, 9)]
        sc.add((np.array(F) @ Ry.T) * s + p, col * 0.7 * b, 1)
    # oeil
    e = np.array([-0.42, 0.06, 0.09])
    th = np.linspace(0, 2 * math.pi, 12)
    E = np.stack([np.full(12, e[0]), e[1] + 0.025 * np.sin(th), e[2] + 0.025 * np.cos(th)], 1)
    sc.add((E @ Ry.T) * s + p, CYAN * b, 2)


def amphipod(sc, pos, s=1.0, yaw=0.0, T=0.0, b=1.0, col=None):
    """petit crustacé courbé : segments arqués, pattes, antennes."""
    col = AMBER if col is None else col
    p = np.asarray(pos, float); Ry = _ry(yaw)
    n = 11
    tf = lambda P: (np.asarray(P) @ Ry.T) * s + p
    prev = None
    for k in range(n):
        a = math.pi * (0.15 + 0.7 * k / (n - 1))
        cx, cy = -0.5 * math.cos(a), 0.22 * math.sin(a) - 0.1
        r = 0.15 * (1 - 0.5 * abs(k - 4) / 6)
        th = np.linspace(0, 2 * math.pi, 14, endpoint=False)
        tx, ty = 0.5 * math.sin(a), 0.22 * math.cos(a); L = math.hypot(tx, ty)
        nx, ny = -ty / L, tx / L
        S = np.stack([cx + r * np.cos(th) * nx, cy + r * np.cos(th) * ny, r * np.sin(th) * 0.6], 1)
        sc.add(tf(S), col * 0.7 * b, 1, closed=True)
        if prev is not None:
            for j in (0, 4, 7, 10):
                sc.seg(tf(prev[j]), tf(S[j]), col * 0.9 * b, 2)
        prev = S
        if 1 <= k <= 8:  # pattes
            ph = math.sin(T * 6 + k)
            sc.add(tf([[cx, cy - r * 0.8, 0.05], [cx + 0.04 * ph, cy - r - 0.14, 0.12], [cx + 0.06 + 0.03 * ph, cy - r - 0.24, 0.1]]), col * 0.8 * b, 1)
            sc.add(tf([[cx, cy - r * 0.8, -0.05], [cx - 0.04 * ph, cy - r - 0.14, -0.12], [cx + 0.06 - 0.03 * ph, cy - r - 0.24, -0.1]]), col * 0.8 * b, 1)
    # antennes depuis la tête (k=0)
    hx, hy = -0.5 * math.cos(math.pi * 0.15), 0.22 * math.sin(math.pi * 0.15) - 0.1
    for sg in (1, -1):
        A = [[hx - 0.05 - 0.12 * i, hy + 0.05 + 0.06 * i + 0.02 * math.sin(T * 3 + i), sg * 0.03 * i] for i in range(6)]
        sc.add(tf(A), col * b, 1)


def benzene(sc, c, r, rot, col, b=1.0):
    pts = []
    for k in range(6):
        a = k * math.pi / 3 + math.pi / 6
        pts.append(np.asarray(c) + (np.array([r * math.cos(a), r * math.sin(a), 0]) @ rot.T))
    sc.add(pts, col * b, 3, closed=True)
    inner = [np.asarray(c) + (np.array([0.65 * r * math.cos(k * math.pi / 3 + math.pi / 6), 0.65 * r * math.sin(k * math.pi / 3 + math.pi / 6), 0]) @ rot.T) for k in range(6)]
    for k in (0, 2, 4):
        sc.seg(inner[k], inner[(k + 1) % 6], col * 0.7 * b, 2)
    return pts


def factory(sc, c, s=1.0, b=1.0):
    c = np.asarray(c, float)
    sc.box(c + [0, 0.25 * s, 0], [1.0 * s, 0.5 * s, 0.6 * s], GOLD * 0.7 * b, 2, grid=3)
    for k in range(3):  # toit en dents de scie
        x = -0.5 * s + k * 0.333 * s
        sc.add([c + [x, 0.5 * s, -0.3 * s], c + [x, 0.75 * s, -0.3 * s], c + [x + 0.333 * s, 0.5 * s, -0.3 * s]], GOLD * 0.7 * b, 2)
        sc.add([c + [x, 0.5 * s, 0.3 * s], c + [x, 0.75 * s, 0.3 * s], c + [x + 0.333 * s, 0.5 * s, 0.3 * s]], GOLD * 0.7 * b, 2)
    for x in (0.3, 0.45):
        sc.box(c + [x * s, 0.8 * s, 0], [0.08 * s, 0.6 * s, 0.08 * s], GOLD * 0.8 * b, 2)


def car(sc, c, s=1.0, col=WHITE, b=1.0):
    c = np.asarray(c, float)
    sc.box(c + [0, 0.18 * s, 0], [1.6 * s, 0.3 * s, 0.75 * s], col * b, 2)
    sc.add([c + [-0.45 * s, 0.33 * s, -0.36 * s], c + [-0.25 * s, 0.6 * s, -0.36 * s], c + [0.35 * s, 0.6 * s, -0.36 * s], c + [0.55 * s, 0.33 * s, -0.36 * s]], col * b, 2)
    sc.add([c + [-0.45 * s, 0.33 * s, 0.36 * s], c + [-0.25 * s, 0.6 * s, 0.36 * s], c + [0.35 * s, 0.6 * s, 0.36 * s], c + [0.55 * s, 0.33 * s, 0.36 * s]], col * b, 2)
    sc.seg(c + [-0.25 * s, 0.6 * s, -0.36 * s], c + [-0.25 * s, 0.6 * s, 0.36 * s], col * b, 2)
    sc.seg(c + [0.35 * s, 0.6 * s, -0.36 * s], c + [0.35 * s, 0.6 * s, 0.36 * s], col * b, 2)
    for x in (-0.5, 0.5):
        for z in (-0.38, 0.38):
            sc.circle(c + [x * s, 0.05 * s, z * s], 0.14 * s, col * 0.8 * b, 2, n=16, axis="z")


def arrow(sc, a, b_, col, w=2, head=0.12):
    a = np.asarray(a, float); b_ = np.asarray(b_, float)
    d = b_ - a; L = np.linalg.norm(d) + 1e-9; d /= L
    o = np.cross(d, [0, 0, 1]);
    if np.linalg.norm(o) < 1e-3: o = np.cross(d, [1, 0, 0])
    o /= np.linalg.norm(o)
    sc.seg(a, b_, col, w)
    sc.seg(b_, b_ - d * head + o * head * 0.6, col, w); sc.seg(b_, b_ - d * head - o * head * 0.6, col, w)


# ---------------------------------------------------------------- plans
def sh_hook_crush(img, u, t, v, T):
    sc = Scene()
    # un centimètre carré (tuile) sous une voiture qui l'écrase
    k = ease(min(1, u * 1.6))
    tile = 0.5
    sc.box([0, 0.1, 0], [tile, 0.2, tile], CYAN, 3, grid=2)
    ycar = lerp(2.6, 0.2, k)[()]
    car(sc, [0, ycar, 0], 1.0, WHITE, 0.95)
    for j in range(8):  # flèches de pression
        a = j * math.pi / 4
        r0, r1 = 1.6, 0.45
        sc_y = 0.1
        arrow(sc, [r0 * math.cos(a), sc_y, r0 * math.sin(a)], [r1 * math.cos(a), sc_y, r1 * math.sin(a)], SEA * (0.6 + 0.6 * k), 2)
    particles(sc, [0, 1.5, 0], [3.5, 3.0, 3.5], 260, SEA, 0.08, T)
    surface(sc, -0.01, 4, 16, 0.6)
    cam = look_at(*orbit([0, 0.5, 0], lerp(4.2, 3.3, ease(u)), 0.7 + 0.5 * u + 0.6 * v, lerp(0.45, 0.3, u)))
    draw(img, sc, cam, fade=(2, 14))


def sh_trench(img, u, t, v, T):
    sc = Scene()
    trench(sc, 3.0)
    surface(sc, 0.0, 6, 24, 0.7)
    # point le plus profond
    z0 = 0.8; x0 = 0.6 * math.sin(z0 * 0.35); y0 = trench_y(x0, z0)
    pul = 0.5 + 0.5 * math.sin(T * 4)
    sc.circle([x0, y0 + 0.05, z0], 0.25 + 0.15 * pul, CYAN, 2, n=28)
    sc.seg([x0, y0, z0], [x0, 0, z0], CYAN * 0.7, 2)
    cam = look_at(*orbit([0, -1.5, 0], lerp(10.5, 8.5, ease(u)), 0.9 - 0.5 * u + 1.2 * v, lerp(0.5, 0.35, u)))
    draw(img, sc, cam, fade=(3, 22))


def sh_gauge(img, u, t, v, T):
    sc = Scene()
    D = 5.5  # 11 km -> 5,5 unités
    sc.seg([0, 0, 0], [0, -D, 0], GOLD, 3)
    for km in range(12):
        y = -km * D / 11
        L = 0.3 if km % 5 == 0 else 0.15
        sc.seg([-L, y, 0], [L, y, 0], GOLD * 0.8, 2)
    surface(sc, 0, 3, 12, 0.8)
    yb = -10.935 * D / 11
    k = ease(u * 1.2)
    ym = lerp(0, yb, k)[()]
    sc.circle([0, ym, 0], 0.22, CYAN, 3, n=24, axis="z")
    sc.seg([-0.8, yb, 0], [0.8, yb, 0], RED, 2)
    trench(sc, 2.5, 22, 18, 3.0, 2.5, 0.5, c=(0, -2.6, 0))
    tgt = [0, ym * 0.8 - 0.4, 0]
    cam = look_at(*orbit(tgt, 5.5, 0.5 + 0.2 * u, 0.1))
    particles(sc, [0, ym, 0], [3, 2.5, 3], 160, SEA, 0.1, T)
    draw(img, sc, cam, fade=(2, 16))


def mountain(sc, h, base, top_y, col, n=9):
    """pyramide irrégulière façon montagne, sommet à top_y."""
    th = np.linspace(0, 2 * math.pi, n, endpoint=False)
    rr = base * (1 + 0.15 * np.sin(3 * th))
    B = np.stack([rr * np.cos(th), np.full(n, top_y - h), rr * np.sin(th)], 1)
    apex = np.array([0.08, top_y, 0.0])
    sc.add(B, col * 0.7, 2, closed=True)
    for k in range(n):
        mid = (B[k] + apex) / 2 + [0.08 * math.sin(k * 2.3), 0.05 * math.cos(k), 0]
        sc.add([B[k], mid, apex], col, 2)
    for f in (0.33, 0.66):
        sc.add([B[k] + (apex - B[k]) * f for k in range(n)], col * 0.45, 1, closed=True)


def sh_everest(img, u, t, v, T):
    sc = Scene()
    D = 5.5
    # coupe transversale de la fosse
    xs = np.linspace(-4, 4, 60)
    prof = [[x, -0.6 - (D - 0.6) * math.exp(-(x / 2.6) ** 2), 0] for x in xs]
    sc.add(prof, DEEP * 1.6, 3)
    for dz in (-1.0, -2.0, 1.0):
        sc.add([[x, y, dz] for x, y, _ in prof], DEEP * 0.8, 1)
    sc.seg([-4.5, 0, 0], [4.5, 0, 0], SEA, 3)
    surface(sc, 0, 4.5, 14, 0.5)
    k = ease(min(1, u * 1.5))
    h = 8.85 * D / 11  # Everest à la même échelle
    bottom = -D + 0.05
    top = lerp(bottom + h + 3.0, bottom + h, k)[()]
    mountain(sc, h, 1.3, top, WHITE * 0.9)
    # écart sommet - surface
    if k > 0.8:
        sc.seg([0.5, top, 0], [0.5, 0, 0], CYAN, 3)
        sc.seg([0.35, top, 0], [0.65, top, 0], CYAN, 2); sc.seg([0.35, 0, 0], [0.65, 0, 0], CYAN, 2)
    cam = look_at(*orbit([0, -2.6, 0], lerp(9.5, 8.8, ease(u)), 0.15 + 0.25 * u + 0.4 * v, 0.08))
    draw(img, sc, cam, fade=(3, 20))


def sh_pressure(img, u, t, v, T):
    sc = Scene()
    R = 1.0 - 0.12 * ease(u)
    for k in range(7):
        y = -R + 2 * R * (k + 0.5) / 7
        sc.circle([0, y, 0], math.sqrt(R * R - y * y), CYAN * 0.7, 1, n=32)
    for ax in ("x", "z"):
        sc.circle([0, 0, 0], R, CYAN, 2, n=40, axis=ax)
    # flèches entrantes de tous côtés (Fibonacci)
    N = int(20 + 60 * ease(u))
    for i in range(N):
        zz = 1 - 2 * (i + 0.5) / 80; r = math.sqrt(1 - zz * zz); a = i * 2.39996
        d = np.array([r * math.cos(a), zz, r * math.sin(a)])
        ph = (T * 1.3 + i * 0.37) % 1.0
        arrow(sc, d * (2.6 - 0.6 * ph), d * (R + 0.08), GOLD * (0.5 + 0.5 * ph), 2, 0.1)
    cam = look_at(*orbit([0, 0, 0], 6.0, 0.3 + 0.6 * u + 1.1 * v, 0.25))
    particles(sc, [0, 0, 0], [4, 4, 4], 200, SEA, 0.05, T)
    draw(img, sc, cam, fade=(2, 14))


def sh_trieste(img, u, t, v, T):
    sc = Scene()
    surface(sc, 0.35, 5, 22, 0.9)
    y = lerp(0.2, -0.3, ease(u))[()]
    trieste(sc, [0, y, 0], 1.6)
    cam = look_at(*orbit([0, -0.2, 0], lerp(5.2, 4.4, ease(u)), 0.6 + 0.6 * u + 1.4 * v, lerp(0.35, 0.15, u)))
    draw(img, sc, cam, fade=(2, 14))


def sh_descent(img, u, t, v, T):
    sc = Scene()
    # le décor défile vers le haut : graduations et particules
    off = (t * 0.9) % 1.0
    for k in range(-4, 6):
        y = -k + off
        sc.seg([-2.2, y, -0.5], [-1.7, y, -0.5], GOLD * 0.6, 2)
    sc.seg([-1.95, 5, -0.5], [-1.95, -5, -0.5], GOLD * 0.3, 1)
    particles(sc, [0, 0, 0], [3.5, 4, 3.5], 300, SEA * 0.9, 0.25, T)
    trieste(sc, [0, 0.1 * math.sin(T), 0], 1.5)
    cam = look_at(*orbit([0, -0.2, 0], 4.6, 1.0 + 0.4 * u - 1.6 * v, lerp(0.05, -0.12, u)))
    draw(img, sc, cam, fade=(2, 12))


def sh_crack(img, u, t, v, T):
    sc = Scene()
    k = ease(min(1, max(0, (u - 0.15) * 2.5)))
    shake = 0.03 * math.sin(T * 47) * math.exp(-max(0, u - 0.2) * 6) if u > 0.15 else 0
    g = trieste(sc, [shake, 0, 0], 2.2, 0.9, crack=k)
    particles(sc, [0, 0, 0], [3, 3, 3], 200, SEA * 0.7, 0.2, T)
    tgt = lerp([0, -0.5, 0], g + [0, 0, 0.3], ease(u))
    cam = look_at(*orbit(tgt, lerp(4.5, 1.6, ease(u)), 0.15 + 0.15 * v, 0.05))
    if k > 0 and u < 0.45:
        img[:] += np.array(RED, np.float32) * 0.06 * (1 - u / 0.45)
    draw(img, sc, cam, fade=(0.5, 10))


def sh_sediment(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(4, 20, -0.95, DEEP * 0.9, (0, 0))
    trieste(sc, [0, 0.0, 0], 1.2, 0.85)
    # nuage de vase qui enfle
    k = ease(u)
    for i in range(int(120 + 380 * k)):
        p = PART[i]
        r = (0.4 + 2.2 * k) * (0.3 + 0.7 * abs(p[0]))
        a = p[2] * math.pi + T * 0.2
        q = np.array([r * math.cos(a), -0.9 + abs(p[1]) * (0.3 + 1.4 * k), r * math.sin(a)])
        sc.seg(q, q + [0.04, 0.02, 0], np.array([0.55, 0.7, 0.8]) * (0.5 + 0.5 * abs(p[0])), 2)
    cam = look_at(*orbit([0, -0.4, 0], lerp(4.2, 5.0, u), 0.8 + 0.4 * u + 1.2 * v, 0.18))
    draw(img, sc, cam, fade=(2, 12))


def sh_life(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(5, 20, -1.3, DEEP * 0.6, (0, 0))
    # points bioluminescents
    for i in range(70):
        p = PART[i + 300] * [3, 1.5, 3]
        f = 0.5 + 0.5 * math.sin(T * 2 + i)
        sc.circle(p, 0.03 + 0.02 * f, CYAN * (0.3 + 0.7 * f), 2, n=8, axis="z")
    x = lerp(2.5, -0.2, ease(u))[()]
    fish(sc, [x, 0.0, 0.0], 1.6, 0.0, T * 3, b=lerp(0.2, 1.0, ease(u * 1.3))[()])
    cam = look_at(*orbit([0, 0, 0], 4.5, 0.25 + 0.3 * u, 0.08))
    draw(img, sc, cam, fade=(2, 12))


def sh_snailfish(img, u, t, v, T):
    sc = Scene()
    fish(sc, [0, 0, 0], 2.4, 0.3 * math.sin(T * 0.6), T * 3)
    fish(sc, [1.5, 0.9, -2.0], 1.4, 0.4, T * 3 + 1, b=0.5)
    fish(sc, [-1.8, -0.8, -2.5], 1.2, -0.3, T * 3 + 2, b=0.4)
    sc.grid_plane(5, 20, -1.4, DEEP * 0.6, (0, 0))
    particles(sc, [0, 0, 0], [3.5, 3, 3.5], 150, SEA * 0.7, 0.05, T)
    cam = look_at(*orbit([0, 0.05, 0], lerp(3.6, 3.0, u), 0.9 - 0.6 * u + 1.3 * v, 0.15))
    draw(img, sc, cam, fade=(1.5, 12))


def sh_limit(img, u, t, v, T):
    sc = Scene()
    D = 5.5
    sc.seg([0, 0, 0], [0, -D, 0], GOLD * 0.7, 2)
    for km in range(12):
        sc.seg([-0.15, -km * D / 11, 0], [0.15, -km * D / 11, 0], GOLD * 0.7, 2)
    yl = -8.2 * D / 11
    # ligne limite rouge en pointillés
    for k in range(16):
        x = -3 + k * 0.4
        sc.seg([x, yl, 0], [x + 0.22, yl, 0], RED * (0.8 + 0.4 * math.sin(T * 5)), 3)
    for i in range(6):  # poissons au-dessus de la limite
        y = yl + 0.4 + 1.4 * abs(PART[i, 0])
        x = -2.4 + i * 0.95
        fish(sc, [x, y, 0.3 * PART[i, 2]], 0.7, math.pi * (i % 2), T * 3 + i, b=0.8)
    trench(sc, 1.3, 22, 14, 3.5, 2.0, 0.45, c=(0, -D + 1.7, 0))
    cam = look_at(*orbit([0, lerp(-2.8, -3.6, ease(u)), 0], 6.2, 0.2 + 0.3 * u + 0.5 * v, 0.06))
    draw(img, sc, cam, fade=(3, 18))


def sh_amphipod(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(4, 20, -0.9, DEEP * 0.8, (0, 0))
    amphipod(sc, [0, 0.0, 0], 2.0, 0.3 * math.sin(T * 0.5), T)
    for i in range(5):
        amphipod(sc, [PART[i, 0] * 2.5, -0.65, -1.5 + PART[i, 2]], 0.7, i * 1.3, T + i, b=0.45)
    particles(sc, [0, 0, 0], [3, 2.5, 3], 140, SEA * 0.6, 0.05, T)
    cam = look_at(*orbit([0, -0.05, 0], lerp(3.4, 2.9, u), -0.3 + 0.5 * u + 0.35 * v, 0.15))
    draw(img, sc, cam, fade=(1.5, 12))


def sh_pcb(img, u, t, v, T):
    sc = Scene()
    rot = _ry(T * 0.5) @ _rx(0.3)
    r = 0.6
    c1 = np.array([-0.72, 0, 0]) @ rot.T; c2 = np.array([0.72, 0, 0]) @ rot.T
    p1 = benzene(sc, c1, r, rot, GOLD); p2 = benzene(sc, c2, r, rot @ _rz(0.0), GOLD)
    sc.seg(p1[0], p2[3], GOLD, 3)  # liaison entre les cycles
    # atomes de chlore
    for pts, idx in ((p1, (1, 2, 4)), (p2, (5, 1, 0))):
        for j in idx:
            d = pts[j] - (sum(pts) / 6); d = d / np.linalg.norm(d)
            q = pts[j] + d * 0.45
            sc.seg(pts[j], q, AMBER, 2)
            sc.circle(q + d * 0.12, 0.12, RED * 1.1, 2, n=16, axis="z")
            sc.circle(q + d * 0.12, 0.12, RED * 0.8, 1, n=16, axis="x")
    particles(sc, [0, 0, 0], [3, 4, 3], 160, SEA * 0.6, 0.06, T)
    cam = look_at(*orbit([0, 0, 0], lerp(5.0, 4.0, ease(u)), 0.2 * v, 0.1))
    draw(img, sc, cam, fade=(2, 12))


def sh_bay(img, u, t, v, T):
    sc = Scene()
    # usines sur la côte, polluants qui descendent jusqu'au fond de la fosse
    sc.grid_plane(2, 8, 2.0, GOLD * 0.25, (-2.2, 0))
    for k, (x, z) in enumerate(((-2.7, -0.8), (-1.6, 0.6), (-2.5, 1.2))):
        factory(sc, [x, 2.0, z], 0.9)
    surface(sc, 1.6, 4, 16, 0.6, (1.0, 0))
    trench(sc, 3.0, 26, 18, 3.0, 2.5, 0.6, c=(1.6, 0.4, 0))
    for i in range(140):  # chute des particules polluantes
        p = PART[i + 500]
        ph = (p[0] * 0.5 + 0.5 + T * 0.12) % 1.0
        a = lerp([-1.4, 1.6, p[2] * 1.2], [1.6 + 0.4 * p[1], -2.9, p[2] * 1.2], ph)
        sc.seg(a, a + [0.03, -0.06, 0], RED * (0.5 + 0.6 * ph), 2)
    amphipod(sc, [1.6, -2.7, 0.4], 0.9, 0.8, T)
    cam = look_at(*orbit([-0.3, -0.4, 0], lerp(10.5, 9.5, u), -0.05 + 0.25 * u + 0.4 * v, 0.2))
    draw(img, sc, cam, fade=(3, 22))


def sh_final(img, u, t, v, T):
    sc = Scene()
    trench(sc, 3.0)
    surface(sc, 0.0, 6, 24, lerp(0.7, 0.3, u)[()])
    z0 = 0.8; x0 = 0.6 * math.sin(z0 * 0.35); y0 = trench_y(x0, z0)
    pul = 0.5 + 0.5 * math.sin(T * 3)
    sc.circle([x0, y0 + 0.05, z0], 0.2 + 0.1 * pul, CYAN, 2, n=28)
    particles(sc, [x0, y0 + 1.5, z0], [3, 2.0, 3], 200, RED * 0.7, 0.04, T)
    tgt = lerp([0, -1.0, 0], [x0, y0 + 0.2, z0], ease(u))
    cam = look_at(*orbit(tgt, lerp(10.0, 5.5, ease(u)), 0.6 + 0.5 * u + 0.5 * v, lerp(0.55, 0.75, u)))
    draw(img, sc, cam, fade=(1.5, 20))
