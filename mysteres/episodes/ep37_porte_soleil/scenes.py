# Plans propres à l'épisode 37 : la porte du Soleil de Tiwanaku et les blocs en H de Pumapunku
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM, COPPER...)

STONE = np.array([0.78, 0.74, 0.66])    # BGR : andésite gris-bleu
SAND = np.array([0.30, 0.45, 0.85])     # grès rouge
LAKE = np.array([0.95, 0.62, 0.25])     # bleu lac
MOLTEN = np.array([0.20, 0.55, 1.00])
R37 = np.random.default_rng(37)
SCAT = R37.uniform(-1, 1, (40, 6))


def _xf(p, c, rot):
    cr, sr = math.cos(rot), math.sin(rot)
    x, y, z = p
    return np.asarray(c, float) + [x * cr - z * sr, y, x * sr + z * cr]


def gate(sc, c=(0, 0, 0), b=1.0, rot=0.0, lie=0.0, crack=1.0, frieze=1.0, lit=None):
    """Porte du Soleil : 4 m de large, 3 m de haut, 0,5 m d'épaisseur ; ouverture au centre ; frise.
    lie : 0 debout -> 1 couchée sur le dos."""
    c = np.asarray(c, float)
    a = lie * math.pi / 2

    def P(x, y, z):
        # bascule autour de l'arête bas-arrière (z = -0.25) puis rotation en y
        yy, zz = y, z + 0.25
        y2 = yy * math.cos(a) - zz * math.sin(a)
        z2 = yy * math.sin(a) + zz * math.cos(a) - 0.25
        return _xf((x, y2, -z2), c, rot)

    col = STONE * b
    W2, Hh, D = 2.0, 3.0, 0.25
    for z, f in ((D, 1.0), (-D, 0.55)):
        sc.add([P(-W2, 0, z), P(-0.5, 0, z), P(-0.5, 1.75, z), P(0.5, 1.75, z), P(0.5, 0, z),
                P(W2, 0, z), P(W2, Hh, z), P(-W2, Hh, z)], col * f, 3 if f > 0.9 else 2, closed=True)
    for x, y in ((-W2, 0), (W2, 0), (W2, Hh), (-W2, Hh), (-0.5, 1.75), (0.5, 1.75), (-0.5, 0), (0.5, 0)):
        sc.seg(P(x, y, D), P(x, y, -D), col * 0.6, 1)
    # cadre intérieur de la porte (feuillure)
    sc.add([P(-0.62, 0, D), P(-0.62, 1.87, D), P(0.62, 1.87, D), P(0.62, 0, D)], col * 0.4, 1)
    if frieze > 0:
        fb = b * frieze
        sc.add([P(-1.85, 2.0, D + 0.01), P(1.85, 2.0, D + 0.01), P(1.85, 2.9, D + 0.01), P(-1.85, 2.9, D + 0.01)], GOLD * fb * 0.7, 1, closed=True)
        # dieu central
        g = 0.32
        sc.add([P(-g, 2.12, D + 0.02), P(g, 2.12, D + 0.02), P(g, 2.82, D + 0.02), P(-g, 2.82, D + 0.02)], WHITE * fb, 2, closed=True)
        sc.add([P(-0.12, 2.55, D + 0.02), P(0.12, 2.55, D + 0.02), P(0.12, 2.75, D + 0.02), P(-0.12, 2.75, D + 0.02)], GOLD * fb, 2, closed=True)
        for k in range(24):
            th = 2 * math.pi * k / 24
            sc.seg(P(0.15 * math.cos(th), 2.65 + 0.12 * math.sin(th), D + 0.02),
                   P(0.27 * math.cos(th), 2.65 + 0.2 * math.sin(th), D + 0.02), AMBER * fb, 1)
        for s in (-1, 1):
            sc.seg(P(s * 0.22, 2.18, D + 0.02), P(s * 0.25, 2.6, D + 0.02), GOLD * fb, 2)
        # 48 figures : 3 rangées de 8 de chaque côté
        n = 0
        for s in (-1, 1):
            for r in range(3):
                for k in range(8):
                    x = s * (0.42 + k * 0.17); y = 2.13 + r * 0.25
                    on = 1.0 if lit is None else (1.0 if n < lit else 0.25)
                    cc = (WHITE if r == 1 else GOLD) * fb * on
                    sc.add([P(x - 0.06, y, D + 0.02), P(x + 0.06, y, D + 0.02), P(x + 0.06, y + 0.19, D + 0.02), P(x - 0.06, y + 0.19, D + 0.02)], cc, 1, closed=True)
                    n += 1
    if crack > 0:
        pts = [(1.1, Hh), (1.0, 2.6), (1.15, 2.25), (0.95, 1.95), (0.8, 1.75)]
        sc.add([P(x, y, D + 0.03) for x, y in pts], MOLTEN * b * crack, 2)


def hblock(sc, c=(0, 0, 0), s=1.0, b=1.0, rot=0.0, mirror=1, col=STONE, ghost=0.0):
    """Bloc en H de Pumapunku (≈ 97 × 99 × 55 cm), profil H extrudé, moulure en gradins."""
    w, h, d = 0.97 * s / 2, 0.99 * s / 2, 0.55 * s / 2
    t, m = 0.26 * s, 0.17 * s
    prof = [(-w, -h), (-w + t, -h), (-w + t, -m), (w - t, -m), (w - t, -h), (w, -h),
            (w, h), (w - t, h), (w - t, m), (-w + t, m), (-w + t, h), (-w, h)]
    cc = col * b
    for z, f in ((d, 1.0), (-d, 0.5)):
        sc.add([_xf((mirror * x, y, z), c, rot) for x, y in prof], cc * f, 2 if f > 0.9 else 1, closed=True)
    for x, y in prof:
        sc.seg(_xf((mirror * x, y, d), c, rot), _xf((mirror * x, y, -d), c, rot), cc * 0.55, 1)
    # gradins (moulure) dans la partie haute, côté gauche (asymétrie gauche / droite)
    for k in range(1, 3):
        e = k * 0.06 * s
        sc.add([_xf((mirror * (-w + t + e), m + e, d), c, rot), _xf((mirror * (w - t - e * 2), m + e, d), c, rot)], GOLD * b * 0.8, 1)
    sc.add([_xf((mirror * (-w + t * 0.5), h * 0.6, d + 0.002), c, rot), _xf((mirror * (-w + t * 0.5), -h * 0.6, d + 0.002), c, rot)], GOLD * b * 0.6, 1)


def ground(sc, size=6, n=24, b=1.0):
    sc.grid_plane(size, n, 0, GOLD * 0.12 * b)


def ashlar(sc, c, size, b=1.0, col=STONE, rot=0.0):
    c = np.asarray(c, float); hx, hy, hz = np.asarray(size, float) / 2
    V = [_xf((x, y, z), c, rot) for x in (-hx, hx) for y in (-hy, hy) for z in (-hz, hz)]
    for i, j in [(0, 1), (2, 3), (4, 5), (6, 7), (0, 2), (1, 3), (4, 6), (5, 7), (0, 4), (1, 5), (2, 6), (3, 7)]:
        sc.seg(V[i], V[j], col * b, 2)


# ----------------------------------------------------------------- plans

def sh_hook_gate(img, u, t, v, T):
    sc = Scene(); ground(sc, 7, 28, 0.8)
    gate(sc, crack=0, frieze=ease(u * 1.5))
    y = lerp(3.2, 0, ease(u))[()]
    sc.add([[-2.3, y, 0.4], [2.3, y, 0.4]], WHITE * 0.7, 2)
    cam = look_at(*orbit([0, 1.5, 0], lerp(8.0, 5.8, ease(u)), -0.45 + 0.35 * u, 0.12))
    stars(img, cam, T, 0.8); draw(img, sc, cam, fade=(3, 24))


def sh_hook_question(img, u, t, v, T):
    sc = Scene(); ground(sc, 9, 30, 0.6)
    p = lerp([0, 0, 0], [0, 0, 0], u)
    gate(sc, c=p, crack=0)
    # emplacements possibles : contours fantômes
    for k, (x, z) in enumerate(((-5, -4), (4.5, -5), (-3.5, 4), (5, 3))):
        a = 0.35 + 0.35 * math.sin(T * 3 + k)
        sc.add([[x - 2, 0.01, z - 0.3], [x + 2, 0.01, z - 0.3], [x + 2, 0.01, z + 0.3], [x - 2, 0.01, z + 0.3]], AMBER * a, 2, closed=True)
        sc.seg([x, 0.01, z], [x, 1.2, z], AMBER * a * 0.7, 1)
        sc.circle([x, 1.45, z], 0.2, AMBER * a, 2, 20, axis="z")
    cam = look_at(*orbit([0, 1.0, 0], lerp(10, 11.5, u), 0.4 + 0.3 * u, lerp(0.5, 0.65, u)))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(4, 30))


TITI = np.array([[-1.9, 2.6], [-0.9, 3.0], [0.4, 2.4], [1.2, 1.4], [2.0, 0.6], [1.6, -0.2], [0.9, -0.4],
                 [0.4, -1.1], [0.9, -1.8], [0.5, -2.5], [-0.3, -2.3], [-0.6, -1.5], [-0.4, -0.7], [-1.1, 0.2],
                 [-1.8, 0.8], [-2.3, 1.6]])
TIWA = np.array([0.1, 0.02, -3.05])
COPA = np.array([-0.85, 0.02, 0.45])


def lake(sc, b=1.0):
    P = [[x, 0.02, -z] for x, z in TITI]
    sc.add(P, LAKE * b, 3, closed=True)
    for k in range(1, 4):
        sc.add([[x * (1 - 0.18 * k), 0.02, -z * (1 - 0.18 * k)] for x, z in TITI], LAKE * b * 0.25, 1, closed=True)


def pin(sc, p, T, col=MOLTEN, h=1.2):
    pul = 0.5 + 0.5 * math.sin(T * 5)
    sc.circle(p, 0.18 + 0.08 * pul, col, 2, 32); sc.circle(p, 0.4, col * 0.5, 1, 32)
    sc.seg(p, p + [0, h, 0], col, 2)


def sh_titicaca(img, u, t, v, T):
    sc = Scene(); sc.grid_plane(5, 20, 0, GOLD * 0.1)
    lake(sc)
    pin(sc, TIWA, T)
    tgt = lerp([0, 0, 0], TIWA, ease(u))
    cam = look_at(*orbit(tgt, lerp(11, 7.5, ease(u)), 0.15, 1.0))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


def sh_altiplano(img, u, t, v, T):
    sc = Scene()
    xs = np.linspace(-8, 8, 60)
    for k, z in enumerate((-6, -4.5, -3)):
        ys = 2.2 - k * 0.5 + 0.9 * np.abs(np.sin(xs * (0.5 + 0.2 * k) + k)) ** 1.5
        sc.add(np.stack([xs, ys, np.full(60, z)], 1), WHITE * (0.45 + 0.2 * k), 2)
    sc.grid_plane(8, 30, 0, GOLD * 0.15)
    gate(sc, c=[0, 0, 1.5], crack=0, b=0.9)
    hgt = 3.85 * ease(u)
    sc.seg([3.0, 0, 1.5], [3.0, hgt, 1.5], AMBER, 2)
    for y in np.arange(0, hgt, 0.5):
        sc.seg([2.85, y, 1.5], [3.15, y, 1.5], AMBER * 0.7, 1)
    cam = look_at(*orbit([0, 1.6, 0.5], lerp(11, 9.5, u), -0.3 + 0.2 * u, 0.1))
    stars(img, cam, T, 0.9); draw(img, sc, cam, fade=(3, 26))


def sh_gate_fallen(img, u, t, v, T):
    sc = Scene(); ground(sc, 6, 24)
    gate(sc, c=[0, 0.5, 1.5], lie=1.0, crack=0.6 + 0.4 * ease(u * 2))
    for p in SCAT[:20]:
        q = np.array([p[0] * 3.5, 0.03, p[1] * 3 + 1.2])
        sc.seg(q, q + [0.15 * p[2], 0, 0.15 * p[3]], GOLD * 0.4, 1)
    if v == 0:
        cam = look_at(*orbit([0, 0.3, 0], lerp(7.0, 6.0, u), 0.5 + 0.3 * u, 0.8))
    else:
        cam = look_at(*orbit([0.9, 0.3, -0.5], lerp(3.6, 3.0, u), 0.2 + 0.3 * u, 0.9))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


def sh_frieze_god(img, u, t, v, T):
    sc = Scene(); gate(sc, crack=0)
    cam = look_at(*orbit([0, 2.5, 0], lerp(3.6, 2.2, ease(u)), -0.25 + 0.4 * u, 0.05))
    draw(img, sc, cam, fade=(1, 10))


def sh_frieze_rows(img, u, t, v, T):
    sc = Scene(); gate(sc, crack=0, lit=int(48 * ease(min(1, u * 1.3))))
    cam = look_at(*orbit([0, 2.45, 0], lerp(4.6, 4.0, u), 0.35 - 0.6 * u, 0.08))
    draw(img, sc, cam, fade=(1, 12))


def sh_calendar(img, u, t, v, T):
    sc = Scene(); gate(sc, crack=0, b=0.6, lit=int(48 * ((T * 6) % 48) / 48))
    c = np.array([0, 4.6, 0.3])
    sc.circle(c, 0.5, AMBER, 2, 40, axis="z")
    for k in range(12):
        th = 2 * math.pi * k / 12 + T * 0.4
        sc.seg(c + [0.65 * math.cos(th), 0.65 * math.sin(th), 0], c + [0.9 * math.cos(th), 0.9 * math.sin(th), 0], AMBER * 0.8, 2)
    sc.circle([0, 2.4, 0.3], 2.3, GOLD * 0.25, 1, 80, axis="z")
    cam = look_at(*orbit([0, 2.9, 0], lerp(8.0, 7.0, u), 0.2 - 0.3 * u, 0.0))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 16))


def platform(sc, b=1.0):
    for k, (s, y) in enumerate(((5.0, 0.0), (4.2, 0.45), (3.4, 0.9))):
        sc.add([[-s, y, -s * 0.6], [s, y, -s * 0.6], [s, y, s * 0.6], [-s, y, s * 0.6]], SAND * b * (0.9 - 0.15 * k), 2, closed=True)
        sc.add([[-s, y + 0.45, -s * 0.6], [s, y + 0.45, -s * 0.6], [s, y + 0.45, s * 0.6], [-s, y + 0.45, s * 0.6]], SAND * b * 0.5, 1, closed=True)
        for x, z in ((-s, -s * 0.6), (s, -s * 0.6), (s, s * 0.6), (-s, s * 0.6)):
            sc.seg([x, y, z], [x, y + 0.45, z], SAND * b * 0.6, 1)


def sh_puma_site(img, u, t, v, T):
    sc = Scene(); ground(sc, 9, 30, 0.6); platform(sc)
    for k, p in enumerate(SCAT[:14]):
        hblock(sc, c=[p[0] * 3.0, 1.6, p[1] * 1.6], s=0.55, rot=p[2] * 3, b=0.9)
    cam = look_at(*orbit([0, 1.0, 0], lerp(13, 9.5, ease(u)), 0.6 + 0.3 * u, lerp(0.5, 0.4, u)))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(3, 24))


def sh_hblock(img, u, t, v, T):
    sc = Scene(); sc.grid_plane(2, 12, -0.6, GOLD * 0.12)
    hblock(sc, s=1.6, rot=-0.45 + 0.7 * u, b=1.1)
    cam = look_at(*orbit([0, 0.05, 0], lerp(4.4, 3.8, u), 0.2, 0.18))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(1, 10))


def sh_hblock_twins(img, u, t, v, T):
    sc = Scene(); sc.grid_plane(3, 14, -0.85, GOLD * 0.12)
    k = ease(u)
    hblock(sc, c=[-0.95 * k - 0.05, 0.15, 0], s=1.0, mirror=1, b=1.0)
    hblock(sc, c=[0.95 * k + 0.05, 0.15, 0], s=1.0, mirror=-1, b=1.0)
    hblock(sc, c=[0, -0.25, -1.4], s=0.7, mirror=1, b=0.5)
    sc.seg([0, -0.85, 0.5], [0, 1.0, 0.5], AMBER * 0.6 * k, 1)
    cam = look_at(*orbit([0, 0.1, 0], 4.6, -0.15 + 0.3 * u, 0.15))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(1, 10))


def sh_precision(img, u, t, v, T):
    sc = Scene(); sc.grid_plane(3, 14, -0.45, GOLD * 0.12)
    k = ease(min(1, u * 1.3))
    xa = lerp(-0.6, 0.6, k)[()]; xb = lerp(0.6, -0.6, k)[()]
    ya = 0.9 * math.sin(math.pi * k)
    ashlar(sc, [xa, ya, 0.25], [1.1, 0.9, 0.7], col=STONE)
    ashlar(sc, [xb, -ya * 0.3, -0.25], [1.1, 0.9, 0.7], col=STONE * 0.85)
    ashlar(sc, [-1.75, 0, 0], [1.1, 0.9, 0.7], b=0.5); ashlar(sc, [1.75, 0, 0], [1.1, 0.9, 0.7], b=0.5)
    # équerre / règle de mesure
    sc.add([[-2.3, 0.62, 0.36], [2.3, 0.62, 0.36]], AMBER, 2)
    for x in np.linspace(-2.3, 2.3, 47):
        sc.seg([x, 0.62, 0.36], [x, 0.7 if abs(x * 10 % 5) < 0.5 else 0.66, 0.36], AMBER * 0.7, 1)
    cam = look_at(*orbit([0, 0.2, 0], lerp(5.2, 4.6, u), 0.35 + 0.25 * u, 0.3))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 12))


def socket(sc, c, s=1.0, col=GOLD, y=0.0):
    c = np.asarray(c, float)
    pr = [(-0.35, -0.12), (-0.35, 0.12), (-0.12, 0.12), (-0.12, 0.05), (0.12, 0.05), (0.12, 0.12), (0.35, 0.12),
          (0.35, -0.12), (0.12, -0.12), (0.12, -0.05), (-0.12, -0.05), (-0.12, -0.12)]
    sc.add([c + [x * s, y, z * s] for x, z in [(p[1], p[0]) for p in pr]], col, 2, closed=True)
    return pr


def sh_cramp_pour(img, u, t, v, T):
    sc = Scene()
    ashlar(sc, [-0.6, 0, 0], [1.2, 0.6, 1.0]); ashlar(sc, [0.6, 0, 0], [1.2, 0.6, 1.0])
    socket(sc, [0, 0.301, 0], 1.2, WHITE * 0.8)
    fill = ease(min(1, u * 1.2))
    socket(sc, [0, 0.302, 0], 1.2 * fill, MOLTEN * (0.6 + 0.6 * fill))
    # creuset
    cx = np.array([-0.35, 1.25, 0])
    sc.add([cx + [-0.25, 0.25, 0], cx + [-0.18, -0.1, 0], cx + [0.18, -0.1, 0], cx + [0.3, 0.25, 0]], COPPER, 2)
    sc.circle(cx + [0, 0.25, 0], 0.27, COPPER, 2, 24)
    if u < 0.95:
        for k in range(8):
            y = 1.15 - ((T * 2.5 + k / 8) % 1) * 0.85
            sc.seg([0.0 + 0.02 * math.sin(k), y, 0], [0.0, y - 0.08, 0], MOLTEN, 2)
        sc.seg(cx + [0.3, 0.25, 0], [0.0, 1.15, 0], MOLTEN, 3)
    cam = look_at(*orbit([0, 0.45, 0], lerp(3.6, 3.1, u), 0.5 + 0.4 * u, 0.55))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 10))


def sh_cramp_close(img, u, t, v, T):
    sc = Scene()
    ashlar(sc, [-0.6, 0, 0], [1.2, 0.6, 1.0], b=0.7); ashlar(sc, [0.6, 0, 0], [1.2, 0.6, 1.0], b=0.7)
    for y in (0.302, 0.22, 0.14):
        socket(sc, [0, y, 0], 1.2, MOLTEN * (1.0 if y > 0.3 else 0.5))
    # trois atomes : cuivre, arsenic, nickel
    for k, col in enumerate((COPPER, WHITE, STONE)):
        th = T * 1.2 + k * 2 * math.pi / 3
        p = np.array([0.9 * math.cos(th), 0.95, 0.9 * math.sin(th)])
        for ax in ("x", "y", "z"):
            sc.circle(p, 0.13, col, 2, 18, axis=ax)
    cam = look_at(*orbit([0, 0.4, 0], 3.6 - 0.3 * u, 1.2 + 0.3 * u, 0.7))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 10))


def sh_lake_route(img, u, t, v, T):
    sc = Scene(); sc.grid_plane(5, 20, 0, GOLD * 0.1)
    lake(sc)
    pin(sc, TIWA, T, MOLTEN, 0.9); pin(sc, COPA, T, WHITE, 0.9)
    path = np.array([lerp(COPA, TIWA, s) + [0.6 * math.sin(math.pi * s), 0, 0] for s in np.linspace(0, 1, 40)])
    n = max(2, int(40 * ease(min(1, u * 1.4))))
    sc.add(path[:n], AMBER, 3)
    q = path[n - 1]
    ashlar(sc, q + [0, 0.15, 0], [0.3, 0.2, 0.3], col=STONE)
    cam = look_at(*orbit([-0.2, 0, -1.2], lerp(10.5, 9.0, u), 0.25, 1.05))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


def sh_big_slab(img, u, t, v, T):
    sc = Scene(); ground(sc, 7, 26, 0.7)
    ashlar(sc, [0, 0.53, 0], [7.8, 1.07, 5.2], col=SAND, b=1.1)
    for x in np.linspace(-3.5, 3.5, 8):
        sc.seg([x, 1.07, -2.6], [x, 1.07, 2.6], SAND * 0.3, 1)
    # silhouette humaine à l'échelle (1,7 m)
    hx = 4.6
    sc.seg([hx, 0, 0], [hx, 1.0, 0], WHITE, 2); sc.circle([hx, 1.55, 0], 0.15, WHITE, 2, 16, axis="z")
    sc.seg([hx, 1.0, 0], [hx - 0.2, 0, 0], WHITE, 2); sc.seg([hx, 1.38, 0], [hx, 1.0, 0], WHITE, 2)
    sc.seg([hx - 0.3, 1.2, 0], [hx + 0.3, 1.2, 0], WHITE, 2)
    cam = look_at(*orbit([0.5, 0.6, 0], lerp(13, 11.5, u), 0.7 + 0.2 * u, 0.35))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(3, 26))


def sh_tools(img, u, t, v, T):
    sc = Scene(); sc.grid_plane(3, 14, -0.5, GOLD * 0.1)
    ashlar(sc, [0, 0, 0], [1.6, 1.0, 1.0], col=STONE)
    k = ease(u)
    # face polie qui progresse
    for y in np.linspace(-0.45, 0.45, 10):
        x1 = -0.8 + 1.6 * k
        sc.seg([-0.8, y, 0.501], [x1, y, 0.501], GOLD * 0.6, 1)
        sc.seg([x1, y, 0.501], [0.8, y + 0.03 * math.sin(y * 30), 0.501], STONE * 0.35, 1)
    # outils fantômes : percuteur, ciseau, point d'interrogation
    a = 0.4 + 0.3 * math.sin(T * 3)
    for ax in ("x", "y", "z"):
        sc.circle([1.4, 0.7, 0.6], 0.2, AMBER * a, 1, 18, axis=ax)
    sc.seg([-1.4, 1.0, 0.6], [-1.0, 0.4, 0.6], AMBER * a, 2)
    q = np.array([0, 1.25, 0.5]); th = np.linspace(math.pi * 1.0, -math.pi * 0.5, 20)
    sc.add(np.stack([q[0] + 0.22 * np.cos(th), q[1] + 0.22 * np.sin(th) + 0.1, np.full(20, 0.5)], 1), WHITE, 3)
    sc.seg(q + [0, -0.12, 0], q + [0, -0.3, 0], WHITE, 3)
    sc.circle(q + [0, -0.45, 0], 0.035, WHITE, 3, 8, axis="z")
    cam = look_at(*orbit([0, 0.35, 0], lerp(4.6, 4.0, u), 0.35 - 0.3 * u, 0.2))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(1, 12))


def sh_scatter(img, u, t, v, T):
    sc = Scene(); ground(sc, 8, 28, 0.6); platform(sc, 0.6)
    k = ease(min(1, u * 1.4))
    for i, p in enumerate(SCAT[:24]):
        home = np.array([-2.6 + (i % 8) * 0.75, 1.6 + (i // 8) * 0.55, 0.0])
        away = np.array([p[0] * 5.5, 0.28, p[1] * 4.5])
        c = lerp(home, away, k) + [0, 1.2 * math.sin(math.pi * k) * abs(p[2]), 0]
        hblock(sc, c=c, s=0.55, rot=p[3] * 3 * k, b=0.9, mirror=1 if p[4] > 0 else -1)
    cam = look_at(*orbit([0, 0.8, 0], lerp(11, 12.5, u), 0.5 + 0.4 * u, 0.45))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(3, 24))


def sh_printer(img, u, t, v, T):
    sc = Scene()
    sc.box([0, 0.75, 0], [2.4, 1.9, 2.0], WHITE * 0.45, 2)
    sc.box([0, -0.25, 0], [2.4, 0.1, 2.0], WHITE * 0.6, 1)
    lay = ease(min(1, u * 1.15))
    nl = max(1, int(14 * lay))
    hblock(sc, c=[0, 0.15, 0], s=0.7, b=0.25)
    # couches imprimées : profil H coupé à la hauteur atteinte
    hb = Scene()
    hblock(hb, c=[0, 0.15, 0], s=0.7, b=1.1, col=GOLD)
    top = -0.2 + 0.7 * lay
    S, C, Wd = hb.arrays()
    for s_, c_, w_ in zip(S, C, Wd):
        if max(s_[0][1], s_[1][1]) <= top + 1e-3:
            sc.seg(s_[0], s_[1], c_, int(w_))
    for k in range(nl):
        y = -0.2 + k * 0.05
        sc.add([[-0.34, y, -0.19], [0.34, y, -0.19], [0.34, y, 0.19], [-0.34, y, 0.19]], GOLD * 0.35, 1, closed=True)
    nx = 0.3 * math.sin(T * 7); nz = 0.15 * math.cos(T * 5)
    sc.seg([-1.2, 1.4, nz], [1.2, 1.4, nz], WHITE * 0.6, 2)
    sc.seg([nx, 1.4, nz], [nx, top + 0.08, nz], MOLTEN, 2)
    cam = look_at(*orbit([0, 0.4, 0], lerp(4.6, 4.0, u), 0.5 + 0.3 * u, 0.3))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 12))


def sh_puzzle(img, u, t, v, T):
    sc = Scene(); sc.grid_plane(3, 14, -0.3, GOLD * 0.12)
    k = ease(min(1, u * 1.3))
    for i in range(6):
        home = np.array([-1.25 + i * 0.5, 0, 0])
        p = SCAT[i]
        away = np.array([p[0] * 1.8, 0.6 * abs(p[1]) + 0.2, p[2] * 1.2 + 0.5])
        hblock(sc, c=lerp(away, home, k), s=0.5, rot=p[3] * 2 * (1 - k), mirror=1 if i % 2 else -1, b=0.9)
    sc.add([[-1.5, 0.27, 0.16], [1.5, 0.27, 0.16]], GOLD * 0.8 * k, 2)
    cam = look_at(*orbit([0, 0.2, 0], lerp(4.6, 3.8, u), 0.3 - 0.2 * u, 0.3))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(1, 10))


def sh_final(img, u, t, v, T):
    sc = Scene(); ground(sc, 9, 30, 0.5)
    gate(sc, crack=1.0, b=1.0)
    k = ease(u)
    sc.circle([0, 3.0, -6], 1.2 + 0.1 * math.sin(T * 2), AMBER * 0.6, 2, 60, axis="z")
    cam = look_at(*orbit([0, 1.6, 0], lerp(5.6, 9.5, k), 0.15 + 0.25 * u, lerp(0.05, 0.12, k)))
    stars(img, cam, T, 1.0); draw(img, sc, cam, fade=(3, 26))
