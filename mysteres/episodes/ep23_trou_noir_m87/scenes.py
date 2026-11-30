# Plans propres à l'épisode 23 : la première image d'un trou noir (M87*)
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM...)

FIRE = np.array([0.10, 0.40, 1.00])     # BGR : orange incandescent
HOT = np.array([0.55, 0.85, 1.00])      # jaune presque blanc
BLUE = np.array([0.95, 0.60, 0.25])
CYAN = np.array([1.00, 0.85, 0.30])
RED = np.array([0.25, 0.25, 1.00])
R23 = np.random.default_rng(23)
PART = R23.uniform(-1, 1, (3000, 3))


def _rx(a):
    c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def _ry(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def _rz(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


# ---------------------------------------------------------------- l'anneau (image EHT stylisée)
def ring(sc, c=(0, 0, 0), R=1.0, b=1.0, hot=-math.pi / 2, T=0.0, M=None, n_r=9, fuzz=1.0):
    """anneau de lumière vu de face (plan z), plus brillant autour de l'angle `hot`."""
    c = np.asarray(c, float)
    M = np.eye(3) if M is None else M
    N = 96
    for k in range(n_r):
        f = k / (n_r - 1)
        r = R * (0.82 + 0.42 * f)
        prof = math.exp(-((f - 0.35) / 0.32) ** 2)
        for j in range(N):
            a0, a1 = 2 * math.pi * j / N, 2 * math.pi * (j + 1) / N
            am = 0.5 * (a0 + a1)
            asy = 0.35 + 0.65 * (0.5 + 0.5 * math.cos(am - hot)) ** 1.5
            fl = 1 + 0.12 * fuzz * math.sin(5 * am + 2.3 * T + k)
            r0 = r * (1 + 0.02 * fuzz * math.sin(7 * a0 + T + k))
            r1 = r * (1 + 0.02 * fuzz * math.sin(7 * a1 + T + k))
            p0 = c + M @ np.array([r0 * math.cos(a0), r0 * math.sin(a0), 0])
            p1 = c + M @ np.array([r1 * math.cos(a1), r1 * math.sin(a1), 0])
            col = lerp(FIRE, HOT, asy * prof)
            sc.seg(p0, p1, col * b * prof * asy * fl * 1.1, 2 if prof > 0.6 else 1)


def disk(sc, c=(0, 0, 0), R=1.0, b=1.0, T=0.0, tilt=1.25):
    """disque d'accrétion incliné, en rotation."""
    c = np.asarray(c, float)
    M = _rx(tilt)
    for k in range(7):
        r = R * (1.4 + 0.35 * k)
        n = 72
        for j in range(n):
            if (j + k) % 3 == 0: continue
            a0 = 2 * math.pi * j / n + T * (0.6 / (1 + 0.3 * k)); a1 = a0 + 2 * math.pi / n
            p0 = c + M @ np.array([r * math.cos(a0), r * math.sin(a0), 0])
            p1 = c + M @ np.array([r * math.cos(a1), r * math.sin(a1), 0])
            sc.seg(p0, p1, FIRE * b * (0.75 - 0.08 * k), 1)


def sphere(sc, c, r, col, nlat=9, nlon=12, w=1, rot=0.0, n=48):
    c = np.asarray(c, float)
    for i in range(1, nlat):
        y = -r + 2 * r * i / nlat
        sc.circle(c + [0, y, 0], math.sqrt(max(r * r - y * y, 0)), col, w, n=n)
    th = np.linspace(0, math.pi, n)
    for j in range(nlon):
        ph = rot + math.pi * j / nlon
        P = np.stack([r * np.sin(th) * math.cos(ph), r * np.cos(th), r * np.sin(th) * math.sin(ph)], 1) + c
        sc.add(P, col, w)


def latlon(lat, lon, r, rot=0.0):
    la, lo = math.radians(lat), math.radians(lon) + rot
    return np.array([r * math.cos(la) * math.sin(lo), r * math.sin(la), r * math.cos(la) * math.cos(lo)])


def dish(sc, pos, s=1.0, aim=(0, 1, 0), col=GOLD, b=1.0):
    """radiotélescope : paraboloïde en fil de fer sur un pied."""
    pos = np.asarray(pos, float); aim = np.asarray(aim, float); aim /= np.linalg.norm(aim)
    x = np.cross(aim, [0.3, 0.1, 1.0]); x /= np.linalg.norm(x); y = np.cross(aim, x)
    base = pos + aim * 0.55 * s
    for k in range(1, 6):
        rr = 0.6 * s * k / 5
        d = 0.35 * (rr / s) ** 2 / 0.36 * s
        th = np.linspace(0, 2 * math.pi, 40)
        P = [base + x * rr * math.cos(a) + y * rr * math.sin(a) + aim * d for a in th]
        sc.add(P, col * b * (0.6 + 0.08 * k), 2 if k == 5 else 1)
    for j in range(12):
        a = 2 * math.pi * j / 12
        P = [base + (x * math.cos(a) + y * math.sin(a)) * 0.6 * s * q + aim * 0.35 * q * q * s for q in np.linspace(0, 1, 8)]
        sc.add(P, col * b * 0.5, 1)
    tip = base + aim * 0.5 * s
    for a in (0, 2.1, 4.2):
        sc.seg(base + (x * math.cos(a) + y * math.sin(a)) * 0.6 * s + aim * 0.35 * s, tip, col * b * 0.6, 1)
    sc.seg(pos, base, col * b * 0.8, 2)
    sc.seg(pos + x * 0.25 * s, base, col * b * 0.5, 1); sc.seg(pos - x * 0.25 * s, base, col * b * 0.5, 1)


SITES = [(19.8, -155.5), (19.8, -155.4), (32.7, -109.9), (19.0, -97.3), (-23.0, -67.8), (-23.0, -67.7), (37.1, -3.4), (-89.9, 0.0)]


# ---------------------------------------------------------------- plans
def sh_hook_ring(img, u, t, v, T):
    sc = Scene()
    ring(sc, R=1.0, b=lerp(0.5, 1.15, ease(u * 1.5))[()], T=T)
    cam = look_at(*orbit([0, 0, 0], lerp(5.0, 3.3, ease(u)), 0.08 * math.sin(T * 0.3) + 0.15 * v, 0.05))
    stars(img, cam, T, 0.8); draw(img, sc, cam, fade=(2, 20))


def sh_reveal(img, u, t, v, T):
    sc = Scene()
    # écran / cadre de l'image publiée, l'anneau apparaît pixel par pixel
    sc.box([0, 0, 0], [3.2, 3.2, 0.02], GOLD * 0.5, 1)
    for i in range(1, 16):
        f = -1.6 + 3.2 * i / 16
        sc.seg([f, -1.6, 0], [f, 1.6, 0], GOLD * 0.08, 1); sc.seg([-1.6, f, 0], [1.6, f, 0], GOLD * 0.08, 1)
    ring(sc, R=0.85, b=ease(u * 1.6), T=T)
    for k in range(220):  # « crowd » de chercheurs : petits points devant l'écran
        p = PART[k]
        q = np.array([p[0] * 2.6, -2.4 + 0.25 * p[1], 1.0 + 1.2 * abs(p[2])])
        sc.seg(q, q + [0, 0.12, 0], GOLD * 0.45, 2)
    cam = look_at(*orbit([0, -0.3, 0], lerp(7.5, 6.0, ease(u)), 0.25 * (v - 0.5) + 0.1 * u, 0.08))
    draw(img, sc, cam, fade=(2, 20))


def sh_galaxy(img, u, t, v, T):
    sc = Scene()
    # galaxie elliptique géante (nuage d'étoiles) + jet relativiste
    rot = _ry(T * 0.05)
    for k in range(1600):
        p = PART[k]
        rr = (abs(p[0]) ** 1.8)
        d = np.array([p[1], p[2], PART[k + 1, 0]]); d /= np.linalg.norm(d) + 1e-6
        q = rot @ (d * rr * np.array([3.0, 2.3, 2.6]))
        bb = 0.25 + 0.75 * math.exp(-3 * rr)
        sc.seg(q, q + [0.015, 0.015, 0], lerp(GOLD, HOT, bb) * bb, 2)
    jd = rot @ np.array([0.8, 0.45, 0.3]); jd /= np.linalg.norm(jd)
    for k in range(40):
        a = jd * 0.1 * k; bq = jd * 0.1 * (k + 1)
        sc.seg(a, bq, CYAN * (1.0 - k / 45), 3 if k < 15 else 2)
    z = ease(u)
    sc.circle([0, 0, 0], lerp(1.2, 0.15, z)[()], WHITE * 0.9, 2, n=40, axis="z")
    cam = look_at(*orbit([0, 0, 0], lerp(11.0, 4.0, z), 0.2 * v, 0.1))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 22))


def sh_horizon(img, u, t, v, T):
    sc = Scene()
    sphere(sc, [0, 0, 0], 1.3, WHITE * 0.35, 8, 10, rot=T * 0.2)
    disk(sc, R=1.0, b=0.9, T=T)
    ring(sc, R=1.65, b=0.7, T=T)
    # règle : diamètre
    sc.seg([-1.3, -2.1, 0], [1.3, -2.1, 0], HOT, 3)
    for x in (-1.3, 1.3):
        sc.seg([x, -2.3, 0], [x, -1.9, 0], HOT, 3)
        sc.seg([x, -1.9, 0], [x, -1.3, 0], HOT * 0.3, 1)
    cam = look_at(*orbit([0, -0.4, 0], lerp(7.5, 6.5, u), 0.2 * math.sin(T * 0.4) + 0.2 * v, 0.12))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 20))


def sh_pluto(img, u, t, v, T):
    sc = Scene()
    R = 2.4
    sphere(sc, [0, 0, 0], R, WHITE * 0.22, 8, 10, rot=T * 0.1)
    # système solaire à l'échelle : Pluton ≈ 39,5 ua ≈ 5,9 milliards de km vs rayon ≈ 19 milliards de km
    k = R / 19.0
    sc.circle([0, 0, 0], 0.06, HOT, 3, n=16)
    for au in (5.2, 9.6, 19.2, 30.1):
        r = au * 1.496e8 / 1e9 * k
        sc.circle([0, 0, 0], r, GOLD * 0.6, 1, n=64)
    rp = 39.5 * 1.496e8 / 1e9 * k
    sc.circle([0, 0, 0], rp, CYAN, 2, n=72)
    a = T * 0.4
    sc.circle([rp * math.cos(a), 0, rp * math.sin(a)], 0.06, CYAN, 2, n=12, axis="z")
    cam = look_at(*orbit([0, 0, 0], lerp(8.0, 6.5, ease(u)), 0.3 * v + 0.2 * u, lerp(0.9, 0.6, u)))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 20))


def sh_orange(img, u, t, v, T):
    sc = Scene()
    earth = np.array([0, -2.4, 0]); moon = np.array([0, 2.8, -3.0])
    sphere(sc, earth, 1.6, BLUE * 0.8, 8, 12, rot=T * 0.1)
    sphere(sc, moon, 0.9, WHITE * 0.5, 7, 10, rot=T * 0.1)
    o = moon + np.array([0, 0.91, 0.05])
    pul = 0.6 + 0.4 * math.sin(T * 4)
    sc.circle(o, 0.03, FIRE * 1.3, 2, n=12, axis="z")
    sc.circle(o, 0.12 + 0.05 * pul, FIRE * 0.6 * pul, 1, n=20, axis="z")
    a = earth + np.array([0, 1.6, 0])
    for k in range(20):  # ligne de visée en pointillés
        p0 = lerp(a, o, k / 20); p1 = lerp(a, o, (k + 0.5) / 20)
        sc.seg(p0, p1, HOT * 0.6, 1)
    tgt = lerp([0, 0.2, -1.5], moon + [0, 0.3, 0], ease(u))
    cam = look_at(*orbit(tgt, lerp(9.5, 2.6, ease(u)), 0.5 + 0.3 * v, 0.15))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(1, 20))


def sh_dish(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(4, 16, -1.0, GOLD * 0.2)
    dish(sc, [0, -1.0, 0], 2.2, (0.15, 1, 0.35), GOLD)
    ring(sc, c=[0.6, 4.5, -6], R=0.12, b=0.7, T=T, n_r=4)
    cam = look_at(*orbit([0, 0.3, 0], lerp(6.0, 5.0, u), 0.6 + 0.4 * u + 0.6 * v, 0.2))
    stars(img, cam, T, 0.7); draw(img, sc, cam, fade=(2, 18))


def sh_globe(img, u, t, v, T):
    sc = Scene()
    R = 2.0
    rot = 2.6 + T * 0.12
    sphere(sc, [0, 0, 0], R, BLUE * 0.55, 9, 12, rot=rot)
    sky = np.array([0.0, 2.2, 8.0])
    on = ease(u * 1.5)
    pts = []
    for i, (la, lo) in enumerate(SITES):
        p = latlon(la, lo, R, rot); pts.append(p)
        n = p / R
        dish(sc, p, 0.35, n, HOT, 1.0)
        if on > i / 8:
            sc.seg(p + n * 0.3, lerp(p + n * 0.3, sky, 0.3), CYAN * 0.5, 1)
    # le « télescope virtuel » : lignes de base entre sites
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            if on > 0.3:
                sc.seg(pts[i], pts[j], CYAN * 0.35 * on, 1)
    cam = look_at(*orbit([0, 0, 0], lerp(7.5, 6.8, u), 0.2 + 0.3 * v + 0.2 * u, lerp(-0.2, 0.15, u)))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 18))


def sh_clock(img, u, t, v, T):
    sc = Scene()
    # quatre traces de signal, alignées par des tops d'horloge
    for k in range(4):
        y = 1.2 - 0.8 * k
        P = [[x, y + 0.18 * math.sin(6 * x + 3 * T + k) * math.sin(1.7 * x + k), 0] for x in np.linspace(-2.2, 2.2, 120)]
        sc.add(P, CYAN * 0.7, 2)
    for j in range(9):
        x = -2.0 + j * 0.5
        ph = (T * 2) % 0.5
        sc.seg([x + ph - 0.25, 1.6, 0], [x + ph - 0.25, -1.4, 0], HOT * 0.35, 1)
    # cadran
    c = np.array([0, -2.6, 0.2])
    sc.circle(c, 0.7, GOLD, 3, n=60, axis="z")
    for h in range(12):
        a = h * math.pi / 6
        sc.seg(c + [0.6 * math.cos(a), 0.6 * math.sin(a), 0], c + [0.7 * math.cos(a), 0.7 * math.sin(a), 0], GOLD, 2)
    a = -T * 2.0
    sc.seg(c, c + [0.6 * math.sin(a), 0.6 * math.cos(a), 0], HOT, 2)
    cam = look_at(*orbit([0, -0.5, 0], lerp(6.8, 6.0, u), 0.25 * (v - 0.5) + 0.1 * math.sin(T * 0.5), 0.05))
    draw(img, sc, cam, fade=(2, 18))


def plane(sc, p, s, col):
    p = np.asarray(p, float)
    sc.seg(p + [-1.0 * s, 0, 0], p + [1.0 * s, 0, 0], col, 3)
    sc.add([p + [0.1 * s, 0, 0], p + [-0.25 * s, 0, 0.95 * s], p + [-0.4 * s, 0, 0.95 * s], p + [-0.15 * s, 0, 0]], col, 2)
    sc.add([p + [0.1 * s, 0, 0], p + [-0.25 * s, 0, -0.95 * s], p + [-0.4 * s, 0, -0.95 * s], p + [-0.15 * s, 0, 0]], col, 2)
    sc.add([p + [-0.8 * s, 0, 0], p + [-1.0 * s, 0.35 * s, 0], p + [-1.05 * s, 0.35 * s, 0], p + [-0.95 * s, 0, 0]], col, 2)


def sh_drives(img, u, t, v, T):
    sc = Scene()
    for i in range(4):
        for j in range(6):
            c = [-1.6 + i * 1.05, -1.9 + j * 0.22, 0.3 * (i % 2)]
            sc.box(c, [0.9, 0.16, 0.6], GOLD * 0.8, 1)
            sc.circle([c[0] - 0.25, c[1] + 0.085, c[2]], 0.14, GOLD * 0.4, 1, n=16)
    x = lerp(-4.5, 4.5, (u * 0.9 + 0.05))[()]
    plane(sc, [x, 1.4 + 0.25 * math.sin(x * 0.6), -0.5], 1.0, HOT)
    P = [[xx, 1.4 + 0.25 * math.sin(xx * 0.6), -0.5] for xx in np.linspace(-4.5, x - 0.8, 40)]
    if len(P) > 1:
        sc.add(P, CYAN * 0.35, 1)
    cam = look_at(*orbit([0, -0.3, 0], 5.6, 0.35 + 0.3 * v, 0.3))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 18))


def sh_teams(img, u, t, v, T):
    sc = Scene()
    for q, (cx, cy) in enumerate(((-1.25, 1.25), (1.25, 1.25), (-1.25, -1.25), (1.25, -1.25))):
        sc.box([cx, cy, 0], [2.2, 2.2, 0.02], GOLD * 0.45, 1)
        g = ease(u * 1.3)
        for k in range(160):  # points qui convergent vers l'anneau
            p = PART[k + 200 * q]
            a = math.pi * p[0]
            tgt = np.array([cx + 0.6 * math.cos(a), cy + 0.6 * math.sin(a), 0])
            st = np.array([cx + 0.95 * p[1], cy + 0.95 * p[2], 0])
            pt = lerp(st, tgt, g)
            sc.seg(pt, pt + [0.025, 0.025, 0], lerp(GOLD * 0.5, FIRE, g), 2)
        if g > 0.6:
            ring(sc, [cx, cy, 0], 0.55, (g - 0.6) * 1.8, T=T + q, n_r=5)
    cam = look_at(*orbit([0, 0, 0], lerp(8.0, 7.2, u), 0.15 * (v - 0.5), 0.04))
    draw(img, sc, cam, fade=(2, 18))


def sh_same_ring(img, u, t, v, T):
    sc = Scene()
    ring(sc, R=1.0, b=1.1, T=T)
    cam = look_at(*orbit([0, 0, 0], lerp(4.6, 3.8, ease(u)), 0.1 * math.sin(T * 0.3), 0.0))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 18))


def sh_ring_shift(img, u, t, v, T):
    sc = Scene()
    h0 = -math.pi / 2
    sh = math.radians(30) * ease((u - 0.25) / 0.5)
    ring(sc, R=1.0, b=1.05, hot=h0 + sh, T=T)
    # repère d'angle : 2017 (pointillé) vers 2018
    for a, col in ((h0, WHITE * 0.45), (h0 + sh, CYAN)):
        sc.seg([1.45 * math.cos(a), 1.45 * math.sin(a), 0], [1.85 * math.cos(a), 1.85 * math.sin(a), 0], col, 3)
    if sh > 0.01:
        P = [[1.7 * math.cos(a), 1.7 * math.sin(a), 0] for a in np.linspace(h0, h0 + sh, 20)]
        sc.add(P, CYAN, 2)
    cam = look_at(*orbit([0, -0.3, 0], 4.3, 0.12 * (v - 0.5), 0.02))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 18))


def sh_final(img, u, t, v, T):
    sc = Scene()
    disk(sc, R=1.0, b=0.6, T=T)
    ring(sc, R=1.0, b=1.15, T=T)
    sphere(sc, [0, 0, 0], 0.55, WHITE * lerp(0.0, 0.18, ease(u))[()], 6, 8, rot=T * 0.2)
    cam = look_at(*orbit([0, 0, 0], lerp(6.0, 2.4, ease(u)), 0.15 * math.sin(T * 0.25) + 0.2 * v, lerp(0.25, 0.05, u)))
    stars(img, cam, T, lerp(0.8, 0.3, u)[()]); draw(img, sc, cam, fade=(1, 20))
