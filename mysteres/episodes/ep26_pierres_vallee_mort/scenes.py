# Plans propres à l'épisode 26 : les pierres qui « marchent » de Racetrack Playa
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM...)

ICE = np.array([1.00, 0.88, 0.62])      # BGR : bleu glace
WATER = np.array([0.95, 0.70, 0.35])
MUD = GOLD * 0.30
R26 = np.random.default_rng(26)

# --- fissures de la boue : pavage en briques déformé (aspect polygones de dessiccation)
_CN = 26
_CP = R26.uniform(-0.32, 0.32, (_CN + 1, _CN + 1, 2))


def cracks(sc, size=4.0, b=1.0, y=0.0, col=None):
    col = MUD if col is None else col
    st = 2 * size / _CN
    def P(i, j):
        off = 0.5 * st if j % 2 else 0.0
        return [-size + i * st + off + _CP[i, j, 0] * st, y, -size + j * st + _CP[i, j, 1] * st]
    for j in range(_CN + 1):
        for i in range(_CN):
            sc.seg(P(i, j), P(i + 1, j), col * b, 1)
    for j in range(_CN):
        for i in range(0, _CN + 1):
            if (i + j) % 2 == 0:
                sc.seg(P(i, j), P(i, j + 1), col * b * 0.9, 1)


# --- un rocher irrégulier
_RK = R26.uniform(0.75, 1.25, (40, 4, 9))


def rock(sc, c, s=0.3, col=None, b=1.0, seed=0, yaw=0.0):
    col = GOLD if col is None else col
    c = np.asarray(c, float)
    J = _RK[seed % 40]
    hs = [0.0, 0.35, 0.7, 0.95]
    rad = [0.95, 1.0, 0.75, 0.35]
    rings = []
    for k, (h, r0) in enumerate(zip(hs, rad)):
        R = []
        for m in range(9):
            a = yaw + 2 * math.pi * m / 9
            r = s * r0 * J[k, m] * (1.25 if m % 3 == 0 else 1.0)
            R.append(c + [r * math.cos(a), h * s * 1.5, r * 0.8 * math.sin(a)])
        sc.add(R, col * b * (1.0 - 0.12 * k), 2 if k in (0, 1) else 1, closed=True); rings.append(R)
    top = c + [0, s * 1.6, 0]
    for m in range(9):
        sc.add([rings[0][m], rings[1][m], rings[2][m], rings[3][m], top], col * b * 0.8, 1)


# --- sillon laissé derrière une pierre
def trail(sc, pts, b=1.0, w=0.12, col=None, upto=1.0):
    col = AMBER if col is None else col
    pts = np.asarray(pts, float)
    n = max(2, int(len(pts) * upto))
    pts = pts[:n]
    d = np.gradient(pts, axis=0); d[:, 1] = 0
    d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    nrm = np.stack([-d[:, 2], np.zeros(len(d)), d[:, 0]], 1)
    for s_, k in ((1, 1.0), (-1, 1.0), (1, 1.6), (-1, 1.6)):
        sc.add(pts + nrm * s_ * w * 0.5 * k + [0, 0.005, 0], col * b * (0.9 if k == 1 else 0.35), 2 if k == 1 else 1)
    return pts[-1]


def path(kind, L=3.0, n=60, ph=0.0):
    s = np.linspace(0, 1, n)
    if kind == "line":
        x, z = s * 0, -s * L
    elif kind == "curve":
        x, z = 0.6 * np.sin(s * 2.2 + ph) - 0.6 * math.sin(ph), -s * L
    elif kind == "zig":
        x = 0.25 * np.sign(np.sin(s * 9 + ph)) * np.abs(np.sin(s * 9 + ph)) ** 0.3; z = -s * L
    else:  # boucle
        a = s * 4.5
        x, z = 0.5 * np.sin(a), -s * L * 0.7 + 0.5 * (1 - np.cos(a))
    return np.stack([x, np.zeros(n), z], 1)


def mountains(sc, b=1.0, R=7.0, h=1.6):
    th = np.linspace(0, 2 * math.pi, 140)
    hh = h * (0.55 + 0.25 * np.sin(th * 3 + 1) + 0.2 * np.sin(th * 7) + 0.1 * np.sin(th * 13))
    sc.add(np.stack([R * np.cos(th), np.maximum(hh, 0.15), R * 1.2 * np.sin(th)], 1), GOLD * 0.55 * b, 2)
    for k in range(0, 140, 3):
        sc.seg([R * math.cos(th[k]), max(hh[k], 0.15), R * 1.2 * math.sin(th[k])],
               [(R + 0.9) * math.cos(th[k]), 0, (R + 0.9) * 1.2 * math.sin(th[k])], GOLD * 0.22 * b, 1)


def wind(sc, T, b=1.0, strength=1.0, y=0.4, z0=0.0, span=3.0):
    for k in range(9):
        x0 = ((T * 1.2 * strength + k * 0.71) % 6.0) - 3.0
        z = z0 - span / 2 + span * k / 8
        xs = np.linspace(x0, x0 + 0.9 * strength, 12)
        sc.add(np.stack([xs, y + 0.05 * np.sin(xs * 4 + k) + 0.1 * (k % 3), np.full_like(xs, z)], 1),
               WHITE * 0.45 * b, 1)


def gps_box(sc, c, s, b=1.0):
    c = np.asarray(c, float)
    top = c + [0, s * 1.2, 0]
    sc.box(top + [0, s * 0.12, 0], [s * 0.5, s * 0.22, s * 0.35], WHITE * b, 2)
    sc.seg(top + [0.1 * s, s * 0.23, 0], top + [0.1 * s, s * 0.9, 0], WHITE * b, 1)
    return top + [0.1 * s, s * 0.9, 0]


# ---------------------------------------------------------------- plans
def sh_hook_stone(img, u, t, v, T):
    sc = Scene(); cracks(sc, 4.0, 1.0)
    p = path("curve", 3.6, 70, 0.4)[::-1] + [0, 0, 1.6]   # la pierre arrive vers la caméra
    k = 0.55 + 0.45 * ease(u)
    end = trail(sc, p, 1.0, 0.5, upto=k)
    rock(sc, end + [0, 0, -0.05], 0.42, GOLD, 1.0, seed=3)
    cams = [(lerp([1.2, 2.6, 3.6], [0.8, 1.9, 2.6], ease(u)), [0, 0.0, 0.3]),
            (lerp([-2.2, 2.0, 2.4], [-1.6, 1.5, 1.8], ease(u)), [0.1, 0.0, 0.5]),
            (lerp([0.2, 3.2, 1.8], [0.3, 2.6, 1.2], ease(u)), [0, 0, -0.2])]
    e, tg = cams[v % 3]
    cam = look_at(e, tg); stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(1, 9))


def sh_map_playa(img, u, t, v, T):
    sc = Scene(); mountains(sc, 1.0, 4.2, 1.4)
    # contour de la playa (ellipse allongée)
    th = np.linspace(0, 2 * math.pi, 90)
    sc.add(np.stack([1.4 * np.cos(th), np.zeros_like(th), 3.2 * np.sin(th)], 1), WHITE * 0.9, 3, closed=True)
    for k in range(1, 8):
        z = -3.2 + 6.4 * k / 8; xx = 1.4 * math.sqrt(max(0, 1 - (z / 3.2) ** 2))
        sc.seg([-xx, 0, z], [xx, 0, z], MUD * 1.2, 1)
    # mesure ≈ 5 km
    kk = ease(min(1, max(0, u * 1.6 - 0.3)))
    x0 = 1.9
    sc.seg([x0, 0.02, 3.2], [x0, 0.02, 3.2 - 6.4 * kk], AMBER, 3)
    sc.seg([x0 - 0.15, 0.02, 3.2], [x0 + 0.15, 0.02, 3.2], AMBER, 2)
    if kk > 0.98: sc.seg([x0 - 0.15, 0.02, -3.2], [x0 + 0.15, 0.02, -3.2], AMBER, 2)
    # la « Grandstand » : affleurement au nord
    rock(sc, [0.3, 0, -2.2], 0.35, GOLD, 1.0, seed=7)
    cam = look_at(*orbit([0, 0, 0], lerp(10, 8.5, ease(u)), 0.5 + 0.25 * u + 0.4 * v, lerp(1.3, 1.15, u)))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(4, 22))


_FIELD = [(R26.uniform(-2.6, 2.6), R26.uniform(-2.6, 2.6), R26.choice(["line", "curve", "zig", "loop"]),
           R26.uniform(1.0, 3.0), R26.uniform(0, 6), R26.uniform(0.12, 0.3), R26.uniform(0, 2 * math.pi)) for _ in range(14)]


def field(sc, b=1.0, upto=1.0):
    for k, (x, z, kind, L, ph, s, yaw) in enumerate(_FIELD):
        P = path(kind, L, 50, ph)
        c, sn = math.cos(yaw), math.sin(yaw)
        P = np.stack([x + c * P[:, 0] - sn * P[:, 2], P[:, 1], z + sn * P[:, 0] + c * P[:, 2]], 1)
        end = trail(sc, P, b * 0.85, s * 0.9, upto=upto)
        rock(sc, end, s, GOLD, b, seed=k)


def sh_trails(img, u, t, v, T):
    sc = Scene(); cracks(sc, 4.0, 1.0); field(sc)
    cams = [orbit([0, 0, 0], lerp(6.2, 5.0, ease(u)), 0.3 + 0.35 * u, 1.05),
            orbit([0.5, 0, 0.5], 3.6, 2.0 + 0.3 * u, 0.8)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 14))


def sh_tracks_cross(img, u, t, v, T):
    sc = Scene(); cracks(sc, 4.0, 0.8)
    k = ease(min(1, u * 1.3))
    # deux sillons qui se croisent
    A = path("curve", 5, 80, 0.0) + [-0.8, 0, 2.5]
    B = np.stack([np.linspace(-2.2, 1.8, 80), np.zeros(80), 0.8 * np.sin(np.linspace(0, 3, 80)) - 0.3], 1)
    rock(sc, trail(sc, A, 1.0, 0.28, upto=k), 0.25, GOLD, 1.0, seed=11)
    rock(sc, trail(sc, B, 1.0, 0.24, upto=k), 0.22, GOLD, 1.0, seed=12)
    # trois sillons parallèles
    for j in range(3):
        P = path("zig", 4.0, 70, 1.0) + [1.2 + 0.55 * j, 0, 2.0]
        rock(sc, trail(sc, P, 0.9, 0.2, upto=k), 0.18, AMBER, 1.0, seed=20 + j)
    cam = look_at(*orbit([0.3, 0, 0], lerp(7.0, 5.8, ease(u)), -0.3 + 0.3 * u + 0.8 * v, 1.25))
    draw(img, sc, cam, fade=(2, 14))


def sh_theories(img, u, t, v, T):
    sc = Scene(); cracks(sc, 3.0, 0.7)
    rock(sc, [0, 0, 0], 0.55, GOLD, 1.0, seed=5)
    wind(sc, T, 1.4, 2.2, 0.5, 0.0, 3.0)
    wind(sc, T + 1.3, 1.0, 2.2, 1.1, 0.0, 3.0)
    # point d'interrogation en fil de fer au-dessus
    th = np.linspace(-0.6 * math.pi, 1.0 * math.pi, 40)
    q = np.stack([0.32 * np.cos(-th + math.pi / 2), 2.25 + 0.32 * np.sin(-th + math.pi / 2), np.zeros_like(th)], 1)
    sc.add(q, WHITE, 3); sc.seg(q[-1], q[-1] + [0, -0.3, 0], WHITE, 3)
    sc.circle([q[-1][0], 1.55, 0], 0.05, WHITE, 2, n=12, axis="z")
    cam = look_at(*orbit([0, 0.9, 0], lerp(4.0, 3.5, u), 0.2 + 0.3 * u + 0.6 * v, 0.25))
    draw(img, sc, cam, fade=(1, 10))


def sh_named_stones(img, u, t, v, T):
    sc = Scene(); cracks(sc, 4.0, 0.7)
    R = np.random.default_rng(68)
    n = int(1 + 29 * ease(min(1, u * 1.3)))
    for k in range(30):
        x, z = R.uniform(-3, 3), R.uniform(-3, 3); s = R.uniform(0.1, 0.22)
        if k >= n: continue
        rock(sc, [x, 0, z], s, GOLD, 1.0, seed=k)
        sc.seg([x + s * 1.4, 0, z], [x + s * 1.4, 0.6, z], WHITE * 0.7, 1)   # piquet
        sc.add([[x + s * 1.4, 0.6, z], [x + s * 1.4 + 0.22, 0.53, z], [x + s * 1.4, 0.46, z]], AMBER, 2)  # fanion
    cam = look_at(*orbit([0, 0, 0], lerp(6.4, 5.4, ease(u)), 0.6 + 0.3 * u, 1.05))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 15))


def sh_nancy(img, u, t, v, T):
    sc = Scene(); cracks(sc, 4.5, 0.7)
    P = path("loop", 7.0, 120, 0.0) + [0, 0, 3.0]
    end = trail(sc, P, 1.0, 0.12, upto=0.1 + 0.9 * ease(u))
    rock(sc, end, 0.12, WHITE, 1.0, seed=8)
    sc.seg(end + [0.18, 0, 0], end + [0.18, 0.5, 0], WHITE * 0.7, 1)
    sc.add([end + [0.18, 0.5, 0], end + [0.4, 0.43, 0], end + [0.18, 0.36, 0]], AMBER, 2)
    tg = lerp([0, 0, 0.8], end, 0.3)
    cam = look_at(*orbit(tg, lerp(4.6, 5.4, u), 0.4 + 0.3 * u, 1.05))
    draw(img, sc, cam, fade=(2, 14))


def sh_no_witness(img, u, t, v, T):
    sc = Scene(); cracks(sc, 4.0, 0.6)
    rock(sc, [0, 0, 0], 0.6, GOLD, 1.0, seed=3)
    trail(sc, path("curve", 3.0, 50, 0.3) * [1, 1, -1] + [0, 0, 0], 0.7, 0.5)
    # lune qui traverse le ciel : le temps passe
    a = 0.3 + 1.6 * u
    sc.circle([3.5 * math.cos(a), 1.6 + 1.2 * math.sin(a), 6], 0.35, WHITE * 0.8, 2, n=32, axis="z")
    cam = look_at(*orbit([0, 0.7, 0], lerp(3.2, 4.0, ease(u)), 2.9 + 0.2 * u, 0.22))
    stars(img, cam, T, 1.0, spin=0.4 * u); draw(img, sc, cam, fade=(1, 10))


def station(sc, c, b=1.0):
    c = np.asarray(c, float)
    sc.seg(c, c + [0, 1.6, 0], WHITE * 0.8 * b, 2)
    for s in (-1, 1):
        sc.seg(c + [0, 1.6, 0], c + [0.35 * s, 0, 0.3], WHITE * 0.35 * b, 1)
    sc.seg(c + [-0.3, 1.5, 0], c + [0.3, 1.5, 0], WHITE * 0.8 * b, 2)
    for k in range(3):   # anémomètre
        a = 2 * math.pi * k / 3
        sc.seg(c + [0, 1.75, 0], c + [0.22 * math.cos(a), 1.75, 0.22 * math.sin(a)], AMBER * b, 2)
        sc.circle(c + [0.22 * math.cos(a), 1.75, 0.22 * math.sin(a)], 0.05, AMBER * b, 1, n=10, axis="z")
    sc.box(c + [0, 1.15, 0], [0.3, 0.22, 0.12], WHITE * 0.7 * b, 1)


def sh_gps(img, u, t, v, T):
    sc = Scene(); cracks(sc, 3.5, 0.7)
    R = np.random.default_rng(2011)
    for k in range(15):
        x, z = R.uniform(-2.5, 2.5), R.uniform(-2.5, 1.5); s = R.uniform(0.15, 0.25)
        rock(sc, [x, 0, z], s, GOLD, 1.0, seed=k)
        ant = gps_box(sc, [x, 0, z], s)
        ph = (T * 1.2 + k * 0.13) % 1.0
        sc.circle(ant, 0.05 + 0.3 * ph, ICE * (1 - ph), 1, n=20, axis="z")
    station(sc, [2.6, 0, -2.3])
    sc.box([-2.7, 0.35, -2.2], [0.25, 0.2, 0.3], WHITE * 0.8, 2)          # caméra
    sc.circle([-2.7, 0.35, -2.02], 0.07, WHITE, 2, n=14, axis="z")
    sc.seg([-2.7, 0.25, -2.2], [-2.7, 0, -2.2], WHITE * 0.6, 1)
    cams = [orbit([0, 0.3, -0.4], lerp(6.4, 5.4, ease(u)), 0.4 + 0.3 * u, 0.9),
            orbit([0.3, 0.2, -0.3], 4.6, -0.7 + 0.3 * u, 0.75)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 14))


def water(sc, y, size=3.5, b=1.0, T=0.0, col=None, n=18):
    col = WATER if col is None else col
    for i in range(n + 1):
        z = -size + 2 * size * i / n
        xs = np.linspace(-size, size, 50)
        sc.add(np.stack([xs, y + 0.01 * np.sin(xs * 3 + z + T * 2), np.full_like(xs, z)], 1), col * 0.4 * b, 1)


def sh_pond(img, u, t, v, T):
    sc = Scene(); cracks(sc, 3.5, 0.6)
    for k, (x, z) in enumerate([(-1.2, 0.5), (0.8, -0.6), (0.2, 1.2), (-0.4, -1.4), (1.6, 0.9)]):
        rock(sc, [x, 0, z], 0.28, GOLD, 1.0, seed=k)
    lvl = 0.12 * ease(min(1, u * 1.5))
    water(sc, lvl, 3.5, 1.0, T)
    R = np.random.default_rng(13)
    for k in range(70):   # pluie
        x, z = R.uniform(-3, 3), R.uniform(-3, 3)
        y = 3.0 - ((T * 2.6 + k * 0.29) % 3.0)
        sc.seg([x, y, z], [x - 0.04, y - 0.22, z], WATER * 0.6, 1)
    cam = look_at(*orbit([0, 0.0, 0], 5.0 - 0.6 * u, 0.9 + 0.3 * u, 0.75))
    draw(img, sc, cam, fade=(1, 12))


def ice_sheet(sc, y, size=3.0, b=1.0, crack=0.0, drift=0.0, T=0.0):
    """plaques de glace : grandes cellules qui s'écartent quand crack > 0."""
    n = 5; st = 2 * size / n
    for i in range(n):
        for j in range(n):
            cx = -size + (i + 0.5) * st; cz = -size + (j + 0.5) * st
            off = np.array([cx, 0, cz]) * 0.12 * crack + [drift * (0.6 + 0.4 * ((i * 3 + j) % 4) / 3), 0, 0]
            h = st / 2 * (1 - 0.05 * crack)
            q = [[cx - h, y, cz - h], [cx + h, y, cz - h], [cx + h, y, cz + h], [cx - h, y, cz + h]]
            q = np.array(q) + off
            sc.add(q, ICE * b, 2, closed=True)
            sc.seg(q[0] + [0.1 * h, 0, 0.3 * h], q[2] - [0.6 * h, 0, 0.2 * h], ICE * 0.3 * b, 1)


def sh_freeze(img, u, t, v, T):
    sc = Scene(); cracks(sc, 3.5, 0.5)
    for k, (x, z) in enumerate([(-1.2, 0.5), (0.8, -0.6), (0.2, 1.2), (-0.4, -1.4), (1.6, 0.9)]):
        rock(sc, [x, 0, z], 0.28, GOLD, 1.0, seed=k)
    water(sc, 0.12, 3.5, 1 - ease(u), T)
    ice_sheet(sc, 0.12, 3.0, ease(u), 0.0)
    cam = look_at(*orbit([0, 0.0, 0], 4.6, 1.2 + 0.25 * u, 0.85)); stars(img, cam, T, 1.0)
    draw(img, sc, cam, fade=(1, 12))


def sh_march(img, u, t, v, T):
    sc = Scene(); cracks(sc, 4.5, 0.6)
    R = np.random.default_rng(20)
    adv = 1.2 * ease(u)
    for k in range(22):
        x, z = R.uniform(-3.5, 1.5), R.uniform(-3, 3); s = R.uniform(0.15, 0.3)
        dz = R.uniform(-0.15, 0.15)
        P = np.stack([np.linspace(x - 1.0, x + adv, 30), np.zeros(30), z + dz * np.linspace(0, 1, 30)], 1)
        trail(sc, P, 0.9, s * 0.9)
        rock(sc, P[-1], s, GOLD, 1.0, seed=k)
    wind(sc, T, 0.9, 1.0, 0.6, 0.0, 5.0)
    cams = [orbit([0, 0, 0], lerp(7.0, 6.0, ease(u)), 0.2 + 0.3 * u, 0.95),
            orbit([0.0, 0, 0.3], 4.2, 1.3 + 0.3 * u, 0.6)]
    cam = look_at(*cams[v % 2]); draw(img, sc, cam, fade=(2, 14))


def sh_ice_break(img, u, t, v, T):
    sc = Scene(); cracks(sc, 3.5, 0.4)
    rock(sc, [0.2, 0, 0.3], 0.35, GOLD, 1.0, seed=4)
    water(sc, 0.06, 3.5, 0.6, T)
    ice_sheet(sc, 0.08, 2.6, 1.0, ease(u) * 1.4, 0.0)
    # soleil qui se lève
    a = 0.1 + 0.4 * u
    c = [6 * math.cos(a + 1.2), 0.5 + 3 * math.sin(a), -6]
    sc.circle(c, 0.6, AMBER, 3, n=40, axis="z"); sc.circle(c, 0.9, AMBER * 0.4, 1, n=40, axis="z")
    cam = look_at(*orbit([0, 0.2, 0], lerp(4.8, 3.8, ease(u)), 0.5 + 0.2 * u + 0.6 * v, 0.95))
    draw(img, sc, cam, fade=(1, 14))


def sh_push(img, u, t, v, T):
    sc = Scene(); cracks(sc, 3.5, 0.4)
    d = 1.6 * ease(u)
    water(sc, 0.06, 3.5, 0.6, T)
    # une grande plaque qui avance (de gauche à droite) et pousse la pierre
    x0 = -2.6 + d
    q = np.array([[x0 - 1.8, 0.08, -1.4], [x0, 0.08, -1.2], [x0 + 0.1, 0.08, 1.3], [x0 - 1.8, 0.08, 1.5]])
    sc.add(q, ICE, 3, closed=True)
    for k in range(1, 5):
        sc.seg(q[0] + (q[1] - q[0]) * k / 5, q[3] + (q[2] - q[3]) * k / 5, ICE * 0.3, 1)
    rp = np.array([x0 + 0.45, 0, 0.0])
    P = np.stack([np.linspace(-2.1 + 0.45, rp[0], 20), np.zeros(20), np.zeros(20)], 1)
    trail(sc, P, 1.0, 0.45)
    rock(sc, rp, 0.38, GOLD, 1.0, seed=6)
    wind(sc, T, 1.0, 1.0, 0.5, 0.0, 3.0)
    cam = look_at(*orbit([rp[0] - 0.5, 0.0, 0], 3.4, 0.35 + 0.2 * u + 0.5 * v, 0.85))
    draw(img, sc, cam, fade=(1, 12))


def sh_distance(img, u, t, v, T):
    sc = Scene(); cracks(sc, 5.0, 0.5)
    P = np.stack([np.linspace(-3.5, 3.5, 90), np.zeros(90), 0.6 * np.sin(np.linspace(0, 4, 90)) + 0.3 * np.sin(np.linspace(0, 11, 90))], 1)
    k = ease(min(1, u * 1.3))
    end = trail(sc, P, 1.0, 0.22, upto=max(0.05, k))
    rock(sc, end, 0.22, GOLD, 1.0, seed=9)
    # règle de mesure
    sc.seg([-3.5, 0.02, 1.3], [-3.5 + 7.0 * k, 0.02, 1.3], WHITE, 2)
    for i in range(int(14 * k) + 1):
        x = -3.5 + 0.5 * i
        sc.seg([x, 0.02, 1.2], [x, 0.02, 1.4 + (0.1 if i % 2 == 0 else 0)], WHITE * 0.8, 1)
    cam = look_at(*orbit([0, 0, 0.3], lerp(7.5, 6.8, u), 1.35 + 0.15 * u, 0.85))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(3, 16))


def sh_final(img, u, t, v, T):
    sc = Scene(); cracks(sc, 4.5, 0.7); field(sc, 0.6)
    rock(sc, [0, 0, 0.5], 0.75, WHITE * 0.9, 1.0, seed=17)
    trail(sc, path("curve", 4.0, 60, 0.8) + [0, 0, -0.1], 0.8, 0.9)
    mountains(sc, 0.8, 7.0, 1.6)
    cam = look_at(*orbit([0, 0.2, 0.5], lerp(3.0, 6.0, ease(u)), 0.4 + 0.4 * u, lerp(0.45, 0.8, ease(u))))
    stars(img, cam, T, 1.0); draw(img, sc, cam, fade=(1, 16))
