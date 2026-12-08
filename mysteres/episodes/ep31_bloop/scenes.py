# Plans propres à l'épisode 31 : le Bloop (Pacifique, 1997)
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM, COPPER...)

SEA = np.array([0.85, 0.62, 0.20])      # BGR : bleu océan
ICE = np.array([1.00, 0.92, 0.70])      # bleu glace
RED31 = np.array([0.25, 0.25, 1.00])
R31 = np.random.default_rng(31)


def _ry(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def waves(sc, T, y=2.0, size=5.0, n=18, col=None, b=1.0, amp=0.08):
    col = SEA if col is None else col
    xs = np.linspace(-size, size, 40)
    for z in np.linspace(-size, size, n):
        sc.add(np.stack([xs, y + amp * np.sin(1.4 * xs + 0.9 * z + T * 1.5) + amp * 0.6 * np.cos(2.1 * z - T), np.full_like(xs, z)], 1), col * b, 1)


def seafloor(sc, y=-2.0, size=5.0, n=16, col=None, b=1.0):
    col = GOLD * 0.35 if col is None else col
    xs = np.linspace(-size, size, 36)
    for z in np.linspace(-size, size, n):
        sc.add(np.stack([xs, y + 0.18 * np.sin(0.7 * xs + 0.4 * z) + 0.12 * np.cos(1.3 * z + 0.5 * xs), np.full_like(xs, z)], 1), col * b, 1)


def hydrophone(sc, p, h=1.2, col=None, b=1.0, lit=1.0):
    """Ancre au fond + câble + flotteur + capteur."""
    col = GOLD if col is None else col
    p = np.asarray(p, float)
    sc.box(p, [0.28, 0.12, 0.28], col * 0.7 * b, 1)
    top = p + [0, h, 0]
    sc.seg(p, top, col * 0.6 * b, 1)
    th = np.linspace(0, 2 * math.pi, 14)
    for k in (-1, 0, 1):
        r = 0.16 * math.sqrt(1 - (k * 0.6) ** 2)
        sc.add(np.stack([top[0] + r * np.cos(th), np.full_like(th, top[1] + 0.1 * k), top[2] + r * np.sin(th)], 1), col * b, 2, closed=True)
    sc.circle(p + [0, h * 0.55, 0], 0.07, WHITE * lit * b, 2, n=10, axis="z")


def ring(sc, c, r, col, w=2, axis="y", n=72):
    if r > 0.01: sc.circle(c, r, col, w, n=n, axis=axis)


def pulse_rings(sc, c, T, rmax=4.0, k=4, speed=0.35, col=None, b=1.0, axis="y", w=2):
    col = WHITE if col is None else col
    for i in range(k):
        f = (T * speed + i / k) % 1.0
        ring(sc, c, f * rmax, col * b * (1 - f) * 1.3, w, axis)


def sub(sc, c, yaw=0.0, s=1.0, col=None, b=1.0):
    col = GOLD if col is None else col
    c = np.asarray(c, float); R = _ry(yaw)
    th = np.linspace(0, 2 * math.pi, 16, endpoint=False)
    xs = np.linspace(-2.0, 2.0, 15)
    prof = np.sqrt(np.clip(1 - (xs / 2.05) ** 4, 0, 1)) * 0.38
    rings = []
    for x, r in zip(xs, prof):
        P = np.stack([np.full_like(th, x), r * np.cos(th), r * np.sin(th)], 1)
        rings.append(P); sc.add(c + s * P @ R.T, col * b * 0.7, 1, closed=True)
    for j in range(0, 16, 2):
        sc.add(c + s * np.array([rg[j] for rg in rings]) @ R.T, col * b, 1)
    tower = np.array([[0.2, 0.35, -0.12], [0.8, 0.35, -0.12], [0.7, 0.8, -0.1], [0.3, 0.8, -0.1]])
    for zz in (0, 0.24):
        sc.add(c + s * (tower + [0, 0, zz]) @ R.T, col * b, 2, closed=True)
    sc.add(c + s * np.array([[-2.0, 0, 0], [-2.35, 0.4, 0], [-2.35, -0.4, 0], [-2.0, 0, 0]]) @ R.T, col * b, 2)


def globe(sc, R=2.0, col=None, b=1.0, rot=0.0):
    col = SEA if col is None else col
    th = np.linspace(0, 2 * math.pi, 64)
    for lat in np.radians(np.arange(-75, 80, 15)):
        r = R * math.cos(lat)
        sc.add(np.stack([r * np.cos(th), np.full_like(th, R * math.sin(lat)), r * np.sin(th)], 1), col * b * 0.45, 1)
    ph = np.linspace(-math.pi / 2, math.pi / 2, 40)
    for lon in np.radians(np.arange(0, 180, 20)) + rot:
        sc.add(np.stack([R * np.cos(ph) * math.cos(lon), R * np.sin(ph), R * np.cos(ph) * math.sin(lon)], 1), col * b * 0.45, 1)
        sc.add(np.stack([-R * np.cos(ph) * math.cos(lon), R * np.sin(ph), -R * np.cos(ph) * math.sin(lon)], 1), col * b * 0.45, 1)


def ll(lat, lon, R=2.0, rot=0.0):
    la, lo = math.radians(lat), math.radians(lon) + rot
    return np.array([R * math.cos(la) * math.sin(lo), R * math.sin(la), R * math.cos(la) * math.cos(lo)])


# contours grossiers (lat, lon)
SAM = [(12, -72), (10, -62), (5, -52), (-5, -35), (-10, -37), (-23, -42), (-34, -54), (-40, -62), (-52, -68), (-55, -68),
       (-53, -74), (-42, -74), (-30, -71), (-18, -70), (-15, -76), (-5, -81), (1, -80), (8, -77), (12, -72)]
ANT = [(-65, lo) for lo in range(-180, 181, 15)]
NAM = [(8, -77), (15, -92), (20, -105), (30, -115), (40, -124), (50, -127), (58, -137)]
BLOOP = (-50, -100)
RLYEH = (-47.15, -126.72)


def poly_ll(sc, pts, col, w=2, R=2.0, rot=0.0):
    sc.add(np.array([ll(a, o, R * 1.003, rot) for a, o in pts]), col, w)


def arc_ll(sc, p, q, col, w=2, R=2.0, rot=0.0, frac=1.0, lift=0.25):
    A, B = ll(*p, R, rot), ll(*q, R, rot)
    n = 40; m = max(2, int(n * frac))
    pts = []
    for i in range(m):
        f = i / (n - 1)
        x = A * (1 - f) + B * f
        x = x / np.linalg.norm(x) * (R + lift * math.sin(math.pi * f))
        pts.append(x)
    sc.add(np.array(pts), col, w)


def iceberg(sc, c, s=1.0, col=None, b=1.0, seed=4, top=1.0):
    col = ICE if col is None else col
    rg = np.random.default_rng(seed)
    c = np.asarray(c, float)
    n = 9
    th = np.linspace(0, 2 * math.pi, n, endpoint=False)
    rt = rg.uniform(0.8, 1.15, n) * 1.2
    rb = rt * rg.uniform(1.05, 1.3, n)
    T_ = np.stack([rt * np.cos(th), np.full(n, 0.6 * top), rt * np.sin(th)], 1)
    B_ = np.stack([rb * np.cos(th), np.full(n, -1.6), rb * np.sin(th)], 1)
    M_ = np.stack([rb * 1.05 * np.cos(th), np.full(n, -0.4), rb * 1.05 * np.sin(th)], 1)
    for P, k in ((T_, 1.0), (M_, 0.55), (B_, 0.4)):
        sc.add(c + s * P, col * b * k, 2 if k == 1.0 else 1, closed=True)
    for i in range(n):
        sc.seg(c + s * T_[i], c + s * M_[i], col * b * 0.8, 1)
        sc.seg(c + s * M_[i], c + s * B_[i], col * b * 0.4, 1)


def shelf(sc, x0=-4.0, x1=4.0, z=0.0, y=0.6, col=None, b=1.0, depth=2.5):
    col = ICE if col is None else col
    xs = np.linspace(x0, x1, 30)
    front = np.stack([xs, np.full_like(xs, y) + 0.05 * np.sin(3 * xs), z + 0.15 * np.sin(2.3 * xs)], 1)
    sc.add(front, col * b, 2)
    sc.add(front - [0, y + 1.2, 0], col * b * 0.4, 1)
    sc.add(front - [0, 0, depth], col * b * 0.5, 1)
    for i in range(0, 30, 3):
        sc.seg(front[i], front[i] - [0, y + 1.2, 0], col * b * 0.45, 1)
        sc.seg(front[i], front[i] - [0, 0, depth], col * b * 0.35, 1)


def spectro_curve(f):
    """Tracé « upsweep » : fréquence qui monte sur ~1 minute."""
    return 0.3 + 2.3 * f ** 1.6


def whale(sc, c, s=1.0, col=None, b=1.0, yaw=0.0, T=0.0):
    col = SEA if col is None else col
    c = np.asarray(c, float); R = _ry(yaw)
    P = np.array([[-1.0, 0.0], [-0.85, 0.12], [-0.3, 0.2], [0.3, 0.17], [0.7, 0.1], [0.95, 0.0], [0.75, -0.08], [0.2, -0.17],
                  [-0.4, -0.15], [-0.8, -0.06], [-1.0, 0.0]])
    fl = 0.12 * math.sin(T * 1.5)
    tail = np.array([[0.95, 0.0], [1.15, 0.15 + fl], [1.05, 0.0], [1.15, -0.15 + fl], [0.95, 0.0]])
    for z in (-0.15, 0.0, 0.15):
        k = 1 - abs(z) * 2.5
        Q = np.stack([P[:, 0], P[:, 1] * k * 1.7, np.full(len(P), z * 1.5)], 1)
        sc.add(c + s * Q @ R.T, col * b * (1.0 if z == 0 else 0.5), 2 if z == 0 else 1)
    sc.add(c + s * np.stack([tail[:, 0], tail[:, 1], np.zeros(len(tail))], 1) @ R.T, col * b, 2)
    sc.add(c + s * np.array([[-0.3, -0.12, 0.15], [-0.15, -0.35, 0.3], [-0.05, -0.15, 0.15]]) @ R.T, col * b * 0.7, 1)


# ---------------------------------------------------------------- plans
def sh_hook_ocean(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    waves(sc, T, y=2.6, size=6, b=0.7)
    seafloor(sc, y=-1.8, size=6)
    hydrophone(sc, [0.8, -1.8, 1.5], 2.6, lit=0.6 + 0.6 * abs(math.sin(T * 3)))
    src = [-3.5, -0.8, -4.5]
    for i in range(5):
        f = (T * 0.3 + i / 5) % 1.0
        sc.circle(src, 0.3 + f * 7.5, WHITE * (1 - f) * 1.2 * (0.3 + 0.7 * e), 2, n=90, axis="z")
        sc.circle(src, 0.3 + f * 7.5, SEA * (1 - f) * 0.8, 1, n=90, axis="y")
    cam = look_at(*orbit([0.3, -0.4, 0.5], lerp(7.0, 5.0, e)[()] - 0.5 * v, 0.6 - 0.4 * u - 0.5 * v, 0.12))
    draw(img, sc, cam, fade=(2, 18))


HPOS = [[-2.2, -1.5, -1.0], [1.8, -1.5, -2.2], [0.3, -1.5, 1.8], [2.6, -1.5, 1.0], [-1.5, -1.5, 2.6]]


def sh_hydrophone_net(img, u, t, v, T):
    sc = Scene(); e = ease(min(1, u * 1.3))
    seafloor(sc, y=-1.5, size=5)
    waves(sc, T, y=2.8, size=5, b=0.5)
    n = int(1 + e * (len(HPOS) - 1) + 0.999)
    for k, p in enumerate(HPOS[:n]):
        hydrophone(sc, p, 1.3, lit=0.7 + 0.5 * abs(math.sin(T * 2 + k)))
        for q in HPOS[:k]:
            sc.seg(np.array(p) + [0, 0.65, 0], np.array(q) + [0, 0.65, 0], GOLD * 0.25, 1)
    cam = look_at(*orbit([0, -0.4, 0], 7.5 - 0.8 * v, 0.3 + 0.5 * u + 0.8 * v, 0.35))
    draw(img, sc, cam, fade=(2, 18))


def sh_sub_sonar(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    sub(sc, [lerp(1.5, -1.0, e)[()], 0.3, 0], yaw=0.15, s=1.0, col=GOLD * 0.9)
    pulse_rings(sc, [0.2, 0.3, 0], T, rmax=5, k=4, speed=0.4, col=RED31, axis="y")
    seafloor(sc, y=-2.2, size=5, b=0.8)
    for p in HPOS[:3]:
        hydrophone(sc, np.array(p) + [0, -0.7, 0], 1.0, b=0.7)
    cam = look_at(*orbit([-0.2, 0, 0], 7.5, -0.6 + 0.4 * u, 0.25 + 0.1 * v))
    draw(img, sc, cam, fade=(2, 16))


def sh_spectro(img, u, t, v, T):
    sc = Scene(); e = ease(min(1, u * 1.2))
    for i in range(7):                       # cadre / axes
        y = -1.0 + i * 0.5
        sc.seg([-2.0, y, 0], [2.0, y, 0], GOLD * 0.18, 1)
    sc.seg([-2.0, -1.0, 0], [2.0, -1.0, 0], GOLD * 0.6, 2); sc.seg([-2.0, -1.0, 0], [-2.0, 2.2, 0], GOLD * 0.6, 2)
    n = 60; m = max(2, int(n * e))
    fs = np.linspace(0, 1, n)[:m]
    for dz, k in ((0, 1.0), (-0.25, 0.5), (0.25, 0.5)):
        P = np.stack([-2.0 + 4 * fs, -1.0 + spectro_curve(fs) * (1 + 0.05 * dz) + 0.03 * np.sin(40 * fs + T * 6), np.full(m, dz)], 1)
        sc.add(P, WHITE * k, 3 if k == 1 else 1)
    for i in range(0, m, 3):                 # « énergie » sous la courbe
        f = fs[i]
        sc.seg([-2 + 4 * f, -1.0, 0], [-2 + 4 * f, -1.0 + spectro_curve(f), 0], SEA * 0.35, 1)
    cam = look_at(*orbit([0, 0.5, 0], 6.2, -0.35 + 0.5 * u, 0.1))
    draw(img, sc, cam, fade=(2, 16))


def sh_speedup(img, u, t, v, T):
    sc = Scene(); e = ease(min(1, u * 1.4))
    k = 1 + 15 * e
    xs = np.linspace(-2.2, 2.2, 400)
    for row, (amp, col) in enumerate(((0.6, GOLD), (0.6, WHITE))):
        y = 1.2 - row * 2.4
        kk = 1 if row == 0 else k
        env = np.exp(-((xs / 2.2) ** 2) * (1 if row == 0 else 1))
        P = np.stack([xs, y + amp * env * np.sin(xs * 3 * kk + T * 2), np.zeros_like(xs)], 1)
        sc.add(P, col, 2)
        sc.seg([-2.3, y, 0], [2.3, y, 0], col * 0.2, 1)
    sc.add(np.array([[-0.2, 0.15, 0], [0, -0.2, 0], [0.2, 0.15, 0]]), AMBER, 3)
    pulse_rings(sc, [0, -1.2, 0], T, rmax=2.5, k=3, speed=0.6 * e, col=SEA, axis="z", w=2)
    cam = look_at(*orbit([0, 0, 0], 6.4, 0.25 * math.sin(T * 0.4), 0.05))
    draw(img, sc, cam, fade=(2, 16))


ROT = math.radians(95)  # amène le Pacifique Sud face caméra


def sh_globe_arc(img, u, t, v, T):
    sc = Scene(); e = ease(min(1, u * 1.3))
    rot = ROT + 0.15 * u
    globe(sc, rot=rot)
    poly_ll(sc, SAM, GOLD, 2, rot=rot); poly_ll(sc, ANT, ICE * 0.7, 2, rot=rot); poly_ll(sc, NAM, GOLD * 0.8, 2, rot=rot)
    sens = [(0, -110), (-8, -150)]
    for s in sens:
        p = ll(*s, rot=rot)
        sc.circle(p * 1.01, 0.07, WHITE, 2, n=10, axis="z")
    arc_ll(sc, BLOOP, sens[0], WHITE, 2, rot=rot, frac=e)
    arc_ll(sc, BLOOP, sens[1], WHITE, 2, rot=rot, frac=e)
    arc_ll(sc, sens[0], sens[1], AMBER, 2, rot=rot, frac=e, lift=0.4)
    sc.circle(ll(*BLOOP, rot=rot) * 1.01, 0.12 + 0.05 * math.sin(T * 5), RED31, 3, n=14, axis="z")
    cam = look_at(*orbit([0, -0.3, 0], 6.2 - 0.6 * e, 0.0, -0.45))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 14))


def sh_whale_rings(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    whale(sc, [0, 0, 0], 1.5, b=1.0, yaw=0.5, T=T)
    r = 1.2 * e
    for k in range(3):
        ring(sc, [0, -0.3, 0], max(0.01, r * (1 - 0.25 * k)), SEA * (1 - 0.3 * k), 2)
    sc.grid_plane(4, 12, -0.6, GOLD * 0.12)
    cam = look_at(*orbit([0, 0, 0], 6.0, 0.3 - 0.3 * u, 0.18))
    draw(img, sc, cam, fade=(2, 16))


def sh_bloop_rings(img, u, t, v, T):
    sc = Scene(); e = ease(min(1, u * 1.3))
    sc.grid_plane(6, 16, -0.6, GOLD * 0.12)
    whale(sc, [0, 0, 0], 0.6, b=0.6, yaw=0.3, T=T)
    ring(sc, [0, -0.3, 0], 1.2, SEA * 0.9, 2)
    ring(sc, [0, -0.3, 0], max(0.01, 3.6 * e), WHITE * 1.1, 3)
    for k in range(3):
        f = (T * 0.5 + k / 3) % 1
        ring(sc, [0, -0.3, 0], 3.6 * e * f, WHITE * 0.5 * (1 - f), 1)
    cam = look_at(*orbit([0, 0, 0], lerp(6.0, 10.5, e)[()], 0.2, 0.75))
    draw(img, sc, cam, fade=(2, 18))


def sh_source_map(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    rot = ROT - 0.05 + 0.1 * u
    globe(sc, rot=rot)
    poly_ll(sc, SAM, GOLD, 3, rot=rot); poly_ll(sc, ANT, ICE * 0.7, 2, rot=rot)
    p = ll(*BLOOP, rot=rot)
    for k in range(3):
        f = (T * 0.5 + k / 3) % 1
        sc.circle(p * 1.01, 0.05 + 0.5 * f, RED31 * (1 - f) * 1.3, 2, n=24, axis="z")
    sc.circle(p * 1.01, 0.08, WHITE, 3, n=10, axis="z")
    target = p * lerp(0.0, 0.85, e)
    cam = look_at(target + np.array([0, -0.3, 1]) / 1.044 * lerp(6.3, 4.6, e)[()] + [0.1 * math.sin(T * 0.4), 0, 0], target)
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(1, 12))


def ruins(sc, b=1.0, seed=7):
    rg = np.random.default_rng(seed)
    for i in range(9):
        x, z = rg.uniform(-2.5, 2.5), rg.uniform(-2.5, 2.0)
        h = rg.uniform(0.8, 2.6); wdt = rg.uniform(0.35, 0.8)
        tilt = rg.uniform(-0.25, 0.25)
        c = np.array([x, -1.5, z])
        P = np.array([[-wdt, 0, -wdt * 0.6], [wdt, 0, -wdt * 0.6], [wdt * 0.8, h, -wdt * 0.4], [-wdt * 0.7, h * 1.08, -wdt * 0.5]])
        Q = P * [1, 1, -1]
        Rz = np.array([[math.cos(tilt), -math.sin(tilt), 0], [math.sin(tilt), math.cos(tilt), 0], [0, 0, 1]])
        P = c + P @ Rz.T; Q = c + Q @ Rz.T
        col = (SEA * 0.5 + GOLD * 0.5) * b
        sc.add(P, col, 2, closed=True); sc.add(Q, col * 0.6, 1, closed=True)
        for a, b2 in zip(P, Q): sc.seg(a, b2, col * 0.7, 1)


def sh_sunken_city(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    seafloor(sc, y=-1.5, size=5, b=0.8)
    ruins(sc)
    waves(sc, T, y=3.2, size=5, b=0.4)
    bp = np.array([4.5, -0.5, -3.5])
    sc.seg([0, 0.5, 0], lerp([0, 0.5, 0], bp, e), WHITE * 0.8, 2)
    pulse_rings(sc, bp, T, rmax=2.0, k=3, speed=0.5, col=RED31, axis="z")
    cam = look_at(*orbit([0.5, -0.3, -0.5], 8.0 - 1.0 * e, -0.5 + 0.4 * u, 0.3))
    draw(img, sc, cam, fade=(2, 18))


def sh_sunken_close(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    seafloor(sc, y=-1.5, size=5, b=0.6)
    ruins(sc, b=1.1)
    for k in range(12):                       # bulles
        f = (T * 0.25 + k / 12) % 1
        x = math.sin(k * 2.3) * 2; z = math.cos(k * 1.7) * 1.5
        sc.circle([x, -1.3 + 4 * f, z], 0.05, WHITE * (1 - f), 1, n=8, axis="z")
    z = lerp(4.0, 1.5, e)[()]
    cam = look_at([0.6 * math.sin(T * 0.3), -0.6, z], [0, 0.2, -1.5], roll=0.05 * math.sin(T * 0.5))
    draw(img, sc, cam, fade=(1, 12))


SQ = R31.uniform(0, 1, (8, 3))


def sh_squid(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    c = np.array([0, 1.2 - 0.4 * e, 0])
    th = np.linspace(0, 2 * math.pi, 16, endpoint=False)
    rings = []
    for i, y in enumerate(np.linspace(0, 2.2, 9)):          # manteau
        r = 0.55 * math.sin(math.pi * (0.15 + 0.85 * (1 - y / 2.2) ** 0.6) / 1.0) if y < 2.2 else 0.02
        r = 0.55 * (1 - (y / 2.25) ** 2) ** 0.5
        P = c + np.stack([r * np.cos(th), np.full_like(th, y), r * np.sin(th)], 1)
        rings.append(P); sc.add(P, SEA * 0.8, 1, closed=True)
    for j in range(0, 16, 2):
        sc.add(np.array([rg[j] for rg in rings]), SEA * 0.8, 1)
    for k in range(8):                                       # tentacules
        a = 2 * math.pi * k / 8
        pts = []
        for s in np.linspace(0, 1, 20):
            sw = 0.35 * math.sin(T * 1.8 + s * 4 + SQ[k, 0] * 6) * s
            pts.append(c + [0.35 * math.cos(a) * (1 + s * 1.5) + sw, -s * (2.6 + SQ[k, 1]), 0.35 * math.sin(a) * (1 + s * 1.5) + sw * 0.5])
        sc.add(np.array(pts), GOLD * 0.9, 2)
    for z in (-0.3, 0.3):
        sc.circle(c + [0.0, 0.2, z * 1.5 + (0.0)], 0.12, WHITE, 2, n=12, axis="x")
    cam = look_at(*orbit([0, 0.2, 0], 7.0 - 0.8 * e, 0.6 * math.sin(T * 0.25) + 0.5 * v, 0.1))
    draw(img, sc, cam, fade=(2, 16))


def sh_antarctic(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    shelf(sc, -4, 4, z=-1.5, y=0.8)
    waves(sc, T, y=0.0, size=5, b=0.4, amp=0.04)
    iceberg(sc, [1.5, 0, 1.0], 0.7, seed=3)
    iceberg(sc, [-2.0, 0, 1.6], 0.5, seed=9)
    # deux spectres côte à côte (Bloop / glace)
    for k, (x0, col) in enumerate(((-2.2, WHITE), (0.4, ICE))):
        f = np.linspace(0, 1, 40)[:max(2, int(40 * min(1, e * 1.4)))]
        P = np.stack([x0 + 1.8 * f, 2.0 + 0.7 * spectro_curve(f) / 2.6 + 0.04 * np.sin(30 * f + k), np.full_like(f, 1.5)], 1)
        sc.add(P, col, 2)
        sc.add(np.array([[x0, 2.0, 1.5], [x0 + 1.8, 2.0, 1.5], [x0 + 1.8, 2.8, 1.5], [x0, 2.8, 1.5]]), col * 0.3, 1, closed=True)
    cam = look_at(*orbit([0, 0.8, 0], 8.5 - 0.8 * e, 0.3 - 0.4 * u, 0.2))
    draw(img, sc, cam, fade=(2, 18))


def crack(sc, a, b, frac, col, seed=1, w=3):
    rg = np.random.default_rng(seed)
    n = 14; m = max(2, int(n * frac))
    P = [lerp(a, b, i / (n - 1)) + np.r_[rg.normal(0, 0.12), 0, rg.normal(0, 0.06)] * (0 < i < n - 1) for i in range(n)]
    sc.add(np.array(P[:m]), col, w)


def sh_icequake(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    shelf(sc, -4, 4, z=0.0, y=0.9, depth=3.0)
    waves(sc, T, y=0.0, size=5, b=0.35, amp=0.04)
    crack(sc, [0.6, 0.92, 0.1], [1.1, 0.92, -3.0], min(1, e * 1.5), WHITE * 1.2, seed=2)
    crack(sc, [0.6, 0.9, 0.12], [0.7, -0.3, 0.15], min(1, e * 1.5), WHITE, seed=5, w=2)
    jit = 0.03 * math.sin(T * 40) * (e > 0.3)
    for k in range(4):
        f = (T * 0.6 + k / 4) % 1
        ring(sc, [0.7 + jit, -0.6, 0.4], f * 4.5, WHITE * (1 - f) * 1.2 * e, 2, axis="y")
    cam = look_at(*orbit([0.3, 0.0, -0.5], 7.0 - 0.8 * e, 0.6 + 0.2 * u, 0.3))
    draw(img, sc, cam, fade=(2, 18))


def sh_ice_split(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    shelf(sc, -4, 0.6, z=0.0, y=0.9, depth=3.0)
    waves(sc, T, y=0.0, size=5, b=0.35, amp=0.05)
    d = 1.6 * e; tilt = 0.25 * e
    off = np.array([d, -0.4 * e, d * 0.6])
    iceberg(sc, np.array([2.2, 0.2, -1.2]) + off, 1.0, seed=11)
    for k in range(4):
        f = (T * 0.5 + k / 4) % 1
        ring(sc, [1.0, 0.0, 0.5], 0.2 + f * 4.0, ICE * (1 - f) * 1.1, 2, axis="y")
        ring(sc, [1.0, -0.6, 0.5], 0.2 + f * 5.0, WHITE * (1 - f) * 0.7, 1, axis="y")
    cam = look_at(*orbit([3.4, -0.6, -0.4], 9.5, 0.9 - 0.3 * u, 0.35 + 0.1 * math.sin(T * 0.3)))
    draw(img, sc, cam, fade=(2, 20))


def sh_final_deep(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    waves(sc, T, y=3.0, size=6, b=0.5)
    seafloor(sc, y=-1.8, size=6)
    hydrophone(sc, [0.5, -1.8, 1.0], 2.6, lit=0.6 + 0.6 * abs(math.sin(T * 2)))
    iceberg(sc, [-2.5, 2.8, -5.0], 0.8, seed=11, b=0.5)
    srcs = [[-3.5, -0.8, -4.5], [4.0, 0.0, -6.0], [-1.0, 0.5, -8.0]]
    for j, sp in enumerate(srcs):
        for i in range(3):
            f = (T * 0.25 + i / 3 + j * 0.37) % 1.0
            sc.circle(sp, 0.2 + f * 6, (WHITE if j == 0 else SEA) * (1 - f) * (1.1 if j == 0 else 0.7), 2 if j == 0 else 1, n=80, axis="z")
    cam = look_at(*orbit([0.2, -0.5, 0.3], lerp(5.5, 9.0, e)[()] + 0.0 * v, 0.4 - 0.3 * u + 0.4 * v, 0.1 + 0.1 * e))
    draw(img, sc, cam, fade=(2, 20))
