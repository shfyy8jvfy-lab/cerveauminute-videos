# Plans propres à l'épisode 28 : le cimetière de bateaux de la mer d'Aral
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM, COPPER...)

SEA = np.array([0.95, 0.70, 0.35])      # BGR : bleu mer
SAND = GOLD * 0.30
RUST = np.array([0.18, 0.38, 0.85])
SALT = np.array([0.95, 0.95, 0.92])
TOX = np.array([0.35, 0.95, 0.55])      # vert « danger »
R28 = np.random.default_rng(28)


# ---------------------------------------------------------------- outils
def _rot(yaw, roll, pitch=0.0):
    cy, sy = math.cos(yaw), math.sin(yaw)
    cr, sr = math.cos(roll), math.sin(roll)
    cp, sp = math.cos(pitch), math.sin(pitch)
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rx = np.array([[1, 0, 0], [0, cr, -sr], [0, sr, cr]])     # roulis (autour de la longueur x ? non : z)
    Rz = np.array([[cp, -sp, 0], [sp, cp, 0], [0, 0, 1]])
    return Ry @ Rz @ Rx


def ship(sc, c, yaw=0.0, roll=0.0, pitch=0.0, b=1.0, col=None, s=1.0):
    """Chalutier en fil de fer, proue vers +x (repère local), posé en c."""
    col = RUST if col is None else col
    M = _rot(yaw, roll, pitch) * s
    c = np.asarray(c, float)
    T_ = lambda P: np.asarray(P, float) @ M.T + c
    xs = np.linspace(-1.0, 1.0, 26)
    w = 0.36 * (1 - np.clip(xs, 0, 1) ** 1.6 * 0.95) * (1 - np.clip(-xs, 0, 1) ** 4 * 0.35)
    deck = 0.55 + 0.16 * np.clip(xs, 0, 1) ** 2
    keel = 0.02 + 0.28 * np.abs(xs) ** 5
    for side in (-1, 1):
        sc.add(T_(np.stack([xs, deck, side * w], 1)), col * b, 2)
        sc.add(T_(np.stack([xs, (deck + keel) * 0.45, side * w * 0.85], 1)), col * b * 0.55, 1)
    sc.add(T_(np.stack([xs, keel, 0 * xs], 1)), col * b * 0.8, 2)
    for k in range(0, 26, 3):
        x, ww, dk, kl = xs[k], w[k], deck[k], keel[k]
        sc.add(T_([[x, dk, -ww], [x, (dk + kl) * 0.45, -ww * 0.85], [x, kl, 0],
                   [x, (dk + kl) * 0.45, ww * 0.85], [x, dk, ww]]), col * b * 0.6, 1)
    sc.add(T_([[-1, deck[0], -w[0]], [-1, deck[0], w[0]]]), col * b, 2)
    # timonerie
    for P, cc, ww_, (hx, hy, hz) in (([-0.35, 0.82, 0], WHITE * 0.75, 2, (0.26, 0.27, 0.2)),
                                     ([-0.68, 0.95, 0], col * 0.8, 1, (0.07, 0.22, 0.07))):
        V = [[P[0] + a * hx, P[1] + bb * hy, P[2] + d * hz] for a in (-1, 1) for bb in (-1, 1) for d in (-1, 1)]
        for i, j in [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (1, 3), (4, 6), (5, 7), (0, 4), (1, 5), (2, 6), (3, 7)]:
            sc.add(T_([V[i], V[j]]), cc * b, ww_)
    sc.add(T_([[-0.1, 0.92, -0.2], [-0.1, 0.92, 0.2]]), WHITE * 0.5 * b, 1)
    # mât et flèche
    sc.add(T_([[0.35, 0.6, 0], [0.35, 1.75, 0]]), col * b, 2)
    sc.add(T_([[0.35, 1.5, 0], [0.95, 0.75, 0]]), col * b * 0.7, 1)
    sc.add(T_([[0.35, 1.75, 0], [-0.9, 0.6, 0]]), col * b * 0.4, 1)


def dunes(sc, T, b=1.0, size=6.0, n=16, y=0.0, z0=None):
    z0 = -size if z0 is None else z0
    for i in range(n + 1):
        z = z0 + (size - z0) * i / n
        xs = np.linspace(-size, size, 60)
        sc.add(np.stack([xs, y + 0.07 * np.sin(xs * 1.3 + z * 0.9) + 0.04 * np.sin(xs * 3.1 + z), np.full_like(xs, z)], 1),
               SAND * b, 1)


def can(sc, c, r=0.14, h=0.2, col=None, b=1.0):
    col = GOLD if col is None else col
    c = np.asarray(c, float)
    sc.circle(c, r, col * b, 1, n=16); sc.circle(c + [0, h, 0], r, col * b, 2, n=16)
    for a in (0, math.pi / 2, math.pi, 1.5 * math.pi):
        sc.seg(c + [r * math.cos(a), 0, r * math.sin(a)], c + [r * math.cos(a), h, r * math.sin(a)], col * b * 0.6, 1)


def fish(sc, c, L=0.5, col=None, b=1.0, wig=0.0):
    col = SEA if col is None else col
    c = np.asarray(c, float)
    th = np.linspace(0, 2 * math.pi, 24)
    P = np.stack([c[0] + L * 0.5 * np.cos(th), c[1] + L * 0.18 * np.sin(th), c[2] + wig * np.cos(th) * 0.0 + 0 * th], 1)
    sc.add(P, col * b, 2)
    tx = c[0] - L * 0.5
    sc.add([[tx, c[1], c[2]], [tx - L * 0.28, c[1] + L * 0.18 + wig, c[2]], [tx - L * 0.28, c[1] - L * 0.18 + wig, c[2]]],
           col * b, 2, closed=True)
    sc.circle([c[0] + L * 0.3, c[1] + L * 0.04, c[2]], L * 0.03, col * b, 1, n=6, axis="z")


# ---------------------------------------------------------------- carte de l'Aral (x, y nord) -> (x, 0, -y)
def _m(P, y=0.0):
    P = np.asarray(P, float); return np.stack([P[:, 0], np.full(len(P), y), -P[:, 1]], 1)


A1960 = np.array([[-1.6, 2.6], [-0.6, 3.0], [0.4, 2.8], [1.0, 2.2], [1.8, 1.6], [2.2, 0.6], [2.3, -0.6], [1.9, -1.8],
                  [1.2, -2.6], [0.2, -2.9], [-0.8, -2.7], [-1.6, -2.0], [-1.9, -0.8], [-1.8, 0.4], [-2.0, 1.4]])
A_NORTH = np.array([[-1.2, 2.5], [-0.3, 2.8], [0.7, 2.5], [1.1, 2.0], [0.4, 1.7], [-0.6, 1.8], [-1.3, 2.1]])
A2000 = np.array([[-1.7, 1.2], [-0.5, 1.3], [0.8, 0.9], [1.3, 0.0], [1.0, -1.2], [0.2, -1.9], [-0.8, -1.9],
                  [-1.6, -1.3], [-1.8, 0.0]])
A_WEST = np.array([[-1.7, 0.8], [-1.35, 1.0], [-1.2, 0.2], [-1.2, -1.2], [-1.4, -1.8], [-1.7, -1.4], [-1.8, -0.2]])
MOYNAQ = np.array([-0.3, -3.05])
AMU = np.array([[0.3, -5.6], [0.1, -4.8], [0.25, -4.1], [-0.1, -3.5], [-0.2, -2.9]])
SYR = np.array([[5.0, 3.6], [4.0, 3.0], [3.1, 2.9], [2.2, 2.2], [1.3, 2.1]])
ISLAND = np.array([0.35, -0.3])


def contour(sc, P, col, w=2, y=0.0, fill=0):
    sc.add(_m(P, y), col, w, closed=True)
    if fill:  # hachures horizontales (eau)
        ys = np.linspace(P[:, 1].min(), P[:, 1].max(), fill + 2)[1:-1]
        for yy in ys:
            xs = []
            for i in range(len(P)):
                a, bb = P[i], P[(i + 1) % len(P)]
                if (a[1] - yy) * (bb[1] - yy) < 0:
                    xs.append(a[0] + (yy - a[1]) / (bb[1] - a[1]) * (bb[0] - a[0]))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                sc.seg([xs[k], y, -yy], [xs[k + 1], y, -yy], col * 0.3, 1)


def marker(sc, p, T, col=None, h=0.9):
    col = AMBER if col is None else col
    tg = np.array([p[0], 0.0, -p[1]])
    for k in range(3):
        r = 0.12 + ((T * 0.6 + k / 3) % 1) * 0.6
        sc.circle(tg, r, col * (1 - (r - 0.12) / 0.6), 2, n=32)
    sc.seg(tg, tg + [0, h, 0], WHITE, 2)
    sc.circle(tg + [0, h, 0], 0.07, WHITE, 2, n=12, axis="z")
    return tg


def river(sc, P, col=None, k=1.0, b=1.0, flow=None, T=0.0):
    col = SEA if col is None else col
    Q = _m(P, 0.01)
    sc.add(Q, col * b, 2)
    if flow is not None:  # gouttes qui descendent le fleuve jusqu'à la fraction « flow »
        seg_len = np.linalg.norm(np.diff(Q, axis=0), axis=1); cum = np.concatenate([[0], np.cumsum(seg_len)]); L = cum[-1]
        for j in range(14):
            f = ((T * 0.25 + j / 14) % 1) * flow
            d = f * L; i = min(np.searchsorted(cum, d) - 1, len(Q) - 2); i = max(i, 0)
            pp = Q[i] + (Q[i + 1] - Q[i]) * ((d - cum[i]) / max(seg_len[i], 1e-6))
            sc.circle(pp + [0, 0.03, 0], 0.05, WHITE * 0.9 * b, 2, n=8)


# ---------------------------------------------------------------- plans
_FLEET = [([0.1, 0.0, 1.2], 0.45, 0.18, 0.05), ([-1.0, 0.0, -1.4], -0.35, -0.12, -0.04), ([1.1, 0.0, -3.6], 2.6, 0.22, 0.06)]


def sh_hook_ships(img, u, t, v, T):
    sc = Scene(); dunes(sc, T, 1.0, 7.0, 22)
    for c, yw, rl, pt in _FLEET:
        ship(sc, c, yw, rl, pt, 1.0)
    sc.seg([-30, 0.0, -14], [30, 0.0, -14], SAND * 1.4, 1)   # horizon vide
    e = ease(u)
    cams = [orbit([0.0, 0.4, -0.8], lerp(9.0, 6.8, e), 0.25 + 0.25 * u, lerp(0.55, 0.32, e)),
            orbit([0.1, 0.5, 1.2], 4.2, 1.0 + 0.35 * u, 0.3),
            orbit([0.0, 0.4, -0.8], 7.5, 2.6 + 0.3 * u, 0.4)]
    cam = look_at(*cams[v % 3]); stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 18))


def sh_map_aral(img, u, t, v, T):
    sc = Scene()
    contour(sc, A1960, SEA, 3, fill=14)
    river(sc, AMU, flow=1.0, T=T); river(sc, SYR, flow=1.0, T=T)
    tg = marker(sc, MOYNAQ, T)
    sc.grid_plane(6.5, 26, -0.05, SAND * 0.35)
    e = ease(u)
    c = lerp(np.array([0, 0, 0]), tg, 0.6 * e)
    cam = look_at(*orbit(c, lerp(10.5, 6.0, e), 0.15 + 0.2 * u, lerp(1.25, 0.95, e)))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 20))


# Belgique très stylisée (≈ 30 700 km²) à l'échelle de l'Aral (≈ 68 000 km²)
_BEL = np.array([[-0.9, 0.55], [-0.2, 0.75], [0.45, 0.6], [0.95, 0.25], [0.85, -0.25], [1.0, -0.65], [0.55, -0.75],
                 [0.15, -0.5], [-0.35, -0.3], [-0.8, -0.05], [-1.05, 0.3]])


def sh_sea_size(img, u, t, v, T):
    sc = Scene()
    contour(sc, A1960, SEA, 3, fill=14)
    e = ease(u)
    for k, (dx, dy) in enumerate(((-0.2, 1.3), (0.1, -1.2))):
        a = ease(min(1, max(0, u * 2.2 - k * 0.6)))
        if a <= 0: continue
        P = _BEL * 1.1 + [dx, dy]
        sc.add(_m(P, 0.08 * a), GOLD * a, 2, closed=True)
    sc.grid_plane(6.5, 26, -0.05, SAND * 0.3)
    cam = look_at(*orbit([0, 0, 0], lerp(10.0, 8.6, e), -0.15 + 0.25 * u, 1.15))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 20))


def factory(sc, b=1.0):
    sc.box([0, 0.6, 0], [3.0, 1.2, 1.6], GOLD * b, 2, grid=6)
    for k in range(5):  # toit en sheds
        x = -1.5 + k * 0.6
        sc.add([[x, 1.2, -0.8], [x + 0.6, 1.55, -0.8], [x + 0.6, 1.2, -0.8]], GOLD * b * 0.8, 1)
        sc.add([[x, 1.2, 0.8], [x + 0.6, 1.55, 0.8], [x + 0.6, 1.2, 0.8]], GOLD * b * 0.8, 1)
        sc.seg([x + 0.6, 1.55, -0.8], [x + 0.6, 1.55, 0.8], GOLD * b * 0.6, 1)
    sc.box([1.9, 1.5, -0.4], [0.3, 3.0, 0.3], AMBER * b, 2)


def sh_cannery(img, u, t, v, T):
    sc = Scene(); factory(sc); sc.grid_plane(5, 20, 0, SAND * 0.35)
    n = int(6 + 34 * ease(u))
    for k in range(n):
        i, j, l = k % 4, (k // 4) % 3, k // 12
        can(sc, [-1.0 + i * 0.32, l * 0.21, 1.4 + j * 0.32], col=WHITE if l % 2 else GOLD)
    for k in range(6):  # tapis roulant
        x = -1.6 + ((T * 0.5 + k / 6) % 1) * 3.0
        can(sc, [x, 0.0, 1.0], 0.1, 0.14, AMBER)
    sc.seg([-1.6, 0.0, 0.85], [1.4, 0.0, 0.85], WHITE * 0.4, 1)
    sc.seg([-1.6, 0.0, 1.15], [1.4, 0.0, 1.15], WHITE * 0.4, 1)
    for k in range(4):  # fumée
        y = 3.0 + ((T * 0.4 + k / 4) % 1) * 1.4
        sc.circle([1.9 + 0.2 * math.sin(T + k), y, -0.4], 0.12 + 0.15 * ((T * 0.4 + k / 4) % 1), WHITE * 0.35, 1, n=14, axis="z")
    cam = look_at(*orbit([0.3, 1.1, 0.6], lerp(8.0, 6.8, ease(u)), 0.45 + 0.3 * u, 0.3))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 16))


def cotton(sc, c, b=1.0, n=4):
    for i in range(n):
        for j in range(n):
            x, z = c[0] + i * 0.42, c[1] + j * 0.42
            sc.add([[x, 0.01, z], [x + 0.36, 0.01, z], [x + 0.36, 0.01, z + 0.36], [x, 0.01, z + 0.36]],
                   WHITE * 0.55 * b, 1, closed=True)
            sc.circle([x + 0.18, 0.06, z + 0.18], 0.05, WHITE * b, 1, n=8)


def sh_rivers_diverted(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    contour(sc, A1960, SEA * lerp(1.0, 0.55, e)[()], 3, fill=10)
    fl = lerp(1.0, 0.45, e)[()]
    river(sc, AMU, flow=fl, T=T, b=0.9); river(sc, SYR, flow=fl, T=T, b=0.9)
    # canaux vers les champs de coton
    for a, dst in ((_m(AMU)[1], [-1.6, 0.01, 4.6]), (_m(AMU)[2], [1.2, 0.01, 4.4]), (_m(SYR)[2], [2.4, 0.01, -4.4])):
        sc.seg(a, lerp(a, dst, e), SEA, 2)
    if e > 0.2:
        a = (e - 0.2) / 0.8
        cotton(sc, [-2.6, 4.4], a); cotton(sc, [1.0, 4.2], a); cotton(sc, [1.8, -5.6], a, 3)
    sc.grid_plane(6.5, 26, -0.05, SAND * 0.3)
    cam = look_at(*orbit([0.2, 0, 0.4], lerp(12.5, 11.0, e), 0.1 + 0.15 * u, 1.1))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 22))


def _shrink(P, k, c=(0.0, 0.0)):
    return (P - c) * k + c


def sh_water_recede(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    contour(sc, A1960, SEA * 0.3, 1)
    for j in range(5):
        k = 1 - 0.13 * j
        if j / 4 > e + 0.05: break
        contour(sc, _shrink(A1960, k, (-0.3, 0.6)), SEA * (0.45 + 0.55 * (j / 4 <= e - 0.2)), 2 if j / 4 <= e else 1)
    contour(sc, _shrink(A1960, lerp(1, 0.48, e)[()], (-0.3, 0.6)), SEA, 3, fill=8)
    tg = marker(sc, MOYNAQ, T)
    sh = _m(np.array([[-0.25, -0.2]]), 0.0)[0] + (_m(np.array([MOYNAQ]))[0] - _m(np.array([[-0.25, -0.2]]))[0]) * (1 - e)
    sc.seg(tg + [0, 0.05, 0], sh + [0, 0.05, 0], AMBER, 2)
    sc.grid_plane(6.5, 26, -0.05, SAND * 0.35)
    cam = look_at(*orbit([0, 0, 0.6], 8.5, 0.25 + 0.15 * u, 1.1))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 20))


_SALT = R28.uniform(-2.5, 2.5, (40, 3))


def sh_fish_die(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    for k in range(7):
        y = 1.6 + 0.35 * math.sin(k * 1.7) - 1.5 * ease(min(1, max(0, u * 1.6 - k * 0.08)))
        b = lerp(1.0, 0.35, e)[()]
        fish(sc, [-1.5 + k * 0.5, y, 0.3 * math.sin(k)], 0.75, SEA if e < 0.5 else GOLD * 0.6, b, 0.05 * math.sin(T * 4 + k))
    for k, (x, y, z) in enumerate(_SALT[: int(8 + 32 * e)]):
        s = 0.06 + 0.04 * (k % 3)
        sc.box([x, (y + 2.5) * 0.7, z * 0.5], [s, s, s], SALT * 0.9, 1)
    dunes(sc, T, 0.8, 5, 12)
    cam = look_at(*orbit([0, 0.9, 0], 4.4, 0.3 * math.sin(u * 2), 0.18))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 14))


def sh_fishing_stop(img, u, t, v, T):
    sc = Scene(); e = ease(min(1, u * 1.25))
    for k in range(20):
        i, j = k % 4, k // 4
        alive = k == 13
        b = 1.0 if alive else lerp(1.0, 0.0, ease(min(1, max(0, e * 1.4 - (k % 7) * 0.05))))[()]
        if b < 0.03: continue
        fish(sc, [-1.5 + i * 1.0, 3.4 - j * 0.85, 0], 0.75, AMBER if alive and e > 0.6 else SEA, b,
             0.04 * math.sin(T * 5 + k) if alive else 0)
    if e > 0.6:
        sc.circle([-1.5 + 1 * 1.0, 3.4 - 3 * 0.85, 0], 0.55 + 0.05 * math.sin(T * 3), AMBER, 2, n=40, axis="z")
    cams = [orbit([0, 1.7, 0], 6.8, 0.15 * math.sin(u * 2), 0.05), orbit([-0.5, 1.2, 0], 5.0, -0.25 + 0.2 * u, 0.1)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 14))


def truck(sc, x, b=1.0):
    sc.box([x, 0.55, 0], [2.0, 0.8, 0.8], WHITE * b, 2, grid=4)                     # caisse frigorifique
    sc.box([x + 1.35, 0.45, 0], [0.6, 0.6, 0.78], GOLD * b, 2)                       # cabine
    sc.box([x + 0.65, 0.95, 0], [0.18, 0.12, 0.5], SEA * b, 1)                       # groupe froid
    for xx in (x - 0.6, x + 0.3, x + 1.35):
        for zz in (-0.4, 0.4):
            sc.circle([xx, 0.12, zz], 0.12, GOLD * b * 0.8, 1, n=12, axis="z")
    for k in range(3):  # flocons de froid
        sc.circle([x - 0.2 + 0.4 * k, 1.15 + 0.1 * math.sin(k + x * 3), 0], 0.05, SEA * b, 1, n=6, axis="z")


def sh_trucks(img, u, t, v, T):
    sc = Scene()
    for zz in (-0.7, 0.7):
        sc.seg([-30, 0, zz], [8, 0, zz], WHITE * 0.35, 1)
    for k in range(-30, 8):
        sc.seg([k + ((T * 1.5) % 1), 0, -0.02], [k + 0.4 + ((T * 1.5) % 1), 0, 0.02], WHITE * 0.5, 1)
    truck(sc, -1.2 + 0.4 * u); truck(sc, -5.2 + 0.4 * u, 0.8); truck(sc, -9.2 + 0.4 * u, 0.6)
    sc.box([6.0, 0.8, -2.2], [3.0, 1.6, 1.6], GOLD * 0.8, 2, grid=4)
    dunes(sc, T, 0.6, 9, 14)
    cams = [orbit([-1.0, 0.6, 0], 5.2, 0.9 + 0.35 * u, 0.22), orbit([-4.0, 0.5, 0], 7.5, -0.6 + 0.2 * u, 0.3)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 22))


def sh_shrink_2014(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    contour(sc, A1960, SEA * 0.28, 1)
    if e < 0.5:
        contour(sc, A2000, SEA * lerp(1, 0.4, e * 2)[()], 2, fill=int(8 * (1 - e * 2)))
    contour(sc, A_NORTH, SEA, 3, fill=4)
    if e >= 0.35:
        a = min(1, (e - 0.35) / 0.3)
        contour(sc, A_WEST, SEA * a, 3, fill=5)
    if e > 0.55:  # le bassin oriental : sable
        for k in range(30):
            x = 0.3 + (k % 6) * 0.25; y = -1.6 + (k // 6) * 0.6
            sc.circle([x, 0.0, -y], 0.04, SAND * 2.5, 1, n=6)
    sc.grid_plane(6.5, 26, -0.05, SAND * 0.3)
    cam = look_at(*orbit([0, 0, 0], lerp(9.6, 8.4, e), -0.2 + 0.3 * u, 1.15))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 20))


_DUST = R28.uniform(0, 1, (160, 4))


def sh_dust_storm(img, u, t, v, T):
    sc = Scene(); dunes(sc, T, 1.0, 7, 18)
    for x, z, ph, sp in _DUST:
        f = (T * (0.2 + 0.25 * sp) + ph) % 1
        X = -6 + 12 * ((x + T * 0.12 * (0.5 + sp)) % 1)
        Z = -4 + 8 * z
        Y = 0.1 + f * 3.2 * (0.4 + sp)
        col = SALT * 0.8 if sp > 0.7 else SAND * 2.6
        sc.seg([X, Y, Z], [X + 0.18 + 0.12 * sp, Y + 0.04, Z], col * (1 - f * 0.6), 1)
    for k in range(4):  # tourbillons
        cx = -3 + 2 * k + math.sin(T * 0.5 + k)
        th = np.linspace(0, 10, 80)
        P = np.stack([cx + (0.2 + th * 0.06) * np.cos(th * 2 + T * 3), th * 0.3, -1 + k * 0.5 + (0.2 + th * 0.06) * np.sin(th * 2 + T * 3)], 1)
        sc.add(P, SAND * 2.2, 1)
    ship(sc, [1.5, 0, 1.6], 2.2, 0.2, 0.05, 0.7)
    cams = [orbit([0, 1.0, 0], 7.5, 0.4 + 0.3 * u, 0.2), orbit([0.5, 1.4, 0], 5.5, -0.5 + 0.25 * u, 0.15)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 18))


_ISL = np.array([[-1.4, 0.5], [-0.6, 1.1], [0.5, 1.0], [1.4, 0.4], [1.2, -0.6], [0.3, -1.0], [-0.8, -0.9], [-1.5, -0.2]])


def sh_island_lab(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    contour(sc, _ISL, GOLD, 2)
    for k in range(6):  # mer autour
        sc.add(_m(_ISL * (1.2 + 0.25 * k), -0.02 + 0.02 * math.sin(T + k)), SEA * (0.5 - 0.06 * k), 1, closed=True)
    for (x, z, w, d) in ((-0.5, 0.2, 0.6, 0.4), (0.3, 0.0, 0.4, 0.4), (0.4, 0.6, 0.5, 0.3)):
        sc.box([x, 0.18, z], [w, 0.36, d], WHITE * 0.85, 2, grid=2)
    sc.seg([-0.9, 0.0, -0.5], [-0.9, 0.9, -0.5], WHITE, 1)
    # coupe du sol : fûts enterrés
    sc.add(_m(np.array([[-1.4, -1.5], [1.4, -1.5]]), 0.0), GOLD * 0.6, 1)
    a = ease(min(1, max(0, u * 1.6 - 0.3)))
    for k in range(6):
        x = -1.0 + k * 0.4
        can(sc, [x, -0.75, 1.5], 0.13, 0.35, TOX, a)
        sc.circle([x, -0.55, 1.5], 0.06 + 0.03 * math.sin(T * 4 + k), TOX * a, 1, n=8, axis="z")
    sc.add([[-1.4, -0.95, 1.5], [1.4, -0.95, 1.5], [1.4, 0, 1.5], [-1.4, 0, 1.5]], GOLD * 0.5, 1, closed=True)
    cam = look_at(*orbit([0, lerp(0.2, -0.3, e)[()], 0.6], lerp(5.5, 4.4, e), 0.25 + 0.25 * u, lerp(0.75, 0.3, e)))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


def sh_island_join(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    # île au centre (agrandie au fil du retrait), continent au sud
    k = lerp(1.0, 1.6, e)[()]
    contour(sc, _ISL * k, GOLD, 2)
    shore_y = lerp(-3.8, -1.2 * k, e)[()]
    xs = np.linspace(-6, 6, 50)
    sc.add(_m(np.stack([xs, shore_y + 0.15 * np.sin(xs * 1.3)], 1)), GOLD, 2)
    # mer restante (hachures) qui se retire
    for j in range(10):
        yy = shore_y + 0.2 + j * 0.25
        if -1.0 * k < yy < 1.0 * k: continue
        sc.seg([-5, 0, -yy], [5, 0, -yy], SEA * 0.9 * (1 - e * 0.5), 1)
    if e > 0.5:  # isthme
        a = min(1, (e - 0.5) / 0.25)
        sc.add(_m(np.array([[-0.4, shore_y], [-0.5, -0.9 * k], [0.5, -0.9 * k], [0.6, shore_y]])), AMBER * a, 3)
    sc.grid_plane(6, 24, -0.05, SAND * 0.3)
    cam = look_at(*orbit([0, 0, 1.0], 7.0, 0.15 + 0.2 * u, 0.95))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 20))


def sh_dam(img, u, t, v, T):
    sc = Scene(); e = ease(u)
    # digue (vue en coupe) : eau qui monte côté nord (gauche)
    sc.add([[-0.3, 0, -1.6], [0.3, 0, -1.6], [0.1, 0.9, -1.6], [-0.1, 0.9, -1.6]], GOLD, 3, closed=True)
    sc.add([[-0.3, 0, 1.6], [0.3, 0, 1.6], [0.1, 0.9, 1.6], [-0.1, 0.9, 1.6]], GOLD, 3, closed=True)
    for a, b2 in (([-0.1, 0.9, -1.6], [-0.1, 0.9, 1.6]), ([0.1, 0.9, -1.6], [0.1, 0.9, 1.6]),
                  ([-0.3, 0, -1.6], [-0.3, 0, 1.6]), ([0.3, 0, -1.6], [0.3, 0, 1.6])):
        sc.seg(a, b2, GOLD * 0.8, 2)
    lvl = lerp(0.25, 0.75, e)[()]
    for j in range(6):
        y = lvl * j / 5
        xs = np.linspace(-4.5, -0.3 + 0.2 * y / 0.9, 30)
        sc.add(np.stack([xs, y + 0.03 * np.sin(xs * 3 + T * 2) * (j == 5), np.full_like(xs, 0.0)], 1), SEA * (1 if j == 5 else 0.4), 1 + (j == 5))
    for z in np.linspace(-1.5, 1.5, 7):
        xs = np.linspace(-4.5, -0.3, 30)
        sc.add(np.stack([xs, lvl + 0.03 * np.sin(xs * 3 + T * 2 + z), np.full_like(xs, z)], 1), SEA * 0.7, 1)
    xs = np.linspace(0.3, 4.5, 30)
    sc.add(np.stack([xs, 0.05 + 0.04 * np.sin(xs * 2), np.zeros(30)], 1), SAND * 2, 1)  # côté sud : sec
    if e > 0.45:
        a = min(1, (e - 0.45) / 0.3)
        for k in range(5):
            x = -3.8 + ((T * 0.3 + k / 5) % 1) * 3.0
            fish(sc, [x, lvl * (0.3 + 0.12 * k), 0.4 * math.sin(k * 2)], 0.4, SEA, a, 0.04 * math.sin(T * 6 + k))
    cams = [orbit([-0.5, 0.4, 0], 5.6, 0.25 + 0.3 * u, 0.25), orbit([-0.8, 0.5, 0], 4.8, -0.4 + 0.2 * u, 0.15)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


def sh_final_ships(img, u, t, v, T):
    sc = Scene(); dunes(sc, T, 0.9, 9, 26)
    for c, yw, rl, pt in _FLEET:
        ship(sc, c, yw, rl, pt, 0.95)
    ship(sc, [-2.2, 0, -5.5], 0.9, -0.25, 0.08, 0.7)
    ship(sc, [2.0, 0, -7.0], -0.5, 0.15, -0.05, 0.6)
    # horizon : un mince trait de mer qui pulse, très loin
    a = 0.5 + 0.5 * math.sin(T * 1.2)
    sc.seg([-40, 0.0, -24], [40, 0.0, -24], SEA * (0.4 + 0.4 * a), 2)
    e = ease(u)
    cam = look_at(*orbit([0, 0.6, -1.0], lerp(4.5, 9.0, e), lerp(0.1, 0.0, e), lerp(0.18, 0.3, e)))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 30))
