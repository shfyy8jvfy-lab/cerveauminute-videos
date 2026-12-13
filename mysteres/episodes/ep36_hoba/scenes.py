# Plans propres à l'épisode 36 : la météorite de Hoba (Namibie)
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM, COPPER...)

IRON = np.array([0.80, 0.72, 0.62])     # BGR : fer bleuté
RUST = np.array([0.12, 0.35, 0.80])
SOIL = np.array([0.20, 0.42, 0.62])
FIRE = np.array([0.15, 0.45, 1.00])
R36 = np.random.default_rng(36)
EDGE = R36.uniform(-1, 1, 64)
CHIPS = R36.uniform(-1, 1, (40, 4))
DUST = R36.uniform(-1, 1, (120, 3))


def slab_outline(n=48, a=1.35, amp=0.07):
    th = np.linspace(0, 2 * math.pi, n, endpoint=False)
    k = 4.0
    r = 1.0 / (np.abs(np.cos(th)) ** k + np.abs(np.sin(th)) ** k) ** (1 / k)
    r = r * a * (1 + amp * np.interp(np.arange(n) * 64 / n, np.arange(64), EDGE))
    return np.stack([r * np.cos(th), r * np.sin(th)], 1)


def slab(sc, c=(0, 0, 0), s=1.0, b=1.0, col=IRON, rot=0.0, top_grid=True, cut=0.0):
    """Dalle tabulaire 2,7 × 2,7 × 0,9 m (unité : mètre), bords arrondis irréguliers."""
    c = np.asarray(c, float)
    O = slab_outline() * s
    cr, sr = math.cos(rot), math.sin(rot)
    O = O @ np.array([[cr, -sr], [sr, cr]]).T
    h = 0.45 * s
    for lvl, y, f in ((0, -h, 0.6), (1, -h * 0.4, 0.35), (2, h * 0.5, 0.35), (3, h, 1.0)):
        sh = 0.93 if lvl in (0, 3) else 1.0
        sc.add([c + [p[0] * sh, y, p[1] * sh] for p in O], col * b * f, 2 if f > 0.9 else 1, closed=True)
    for i in range(0, len(O), 3):
        p = O[i]
        sc.add([c + [p[0] * 0.93, -h, p[1] * 0.93], c + [p[0], -h * 0.4, p[1]], c + [p[0], h * 0.5, p[1]], c + [p[0] * 0.93, h, p[1] * 0.93]], col * b * 0.45, 1)
    if top_grid:
        for f in np.linspace(-0.8, 0.8, 7):
            L = 1.2 * s * (1 - 0.35 * f * f)
            sc.seg(c + [f * 1.25 * s, h + 0.005, -L], c + [f * 1.25 * s, h + 0.005, L], col * b * 0.22, 1)
            sc.seg(c + [-L, h + 0.005, f * 1.25 * s], c + [L, h + 0.005, f * 1.25 * s], col * b * 0.22, 1)
    if cut > 0:  # entaille (fragment arraché) sur un coin
        p = O[6] * 0.97
        sc.add([c + [p[0], h, p[1]], c + [p[0] * 0.8, h * 0.4, p[1] * 0.8], c + [p[0], -h * 0.2, p[1]]], RUST * b * cut, 2)


def meteor(sc, head, d, L=4.0, b=1.0, r=0.4):
    head = np.asarray(head, float); d = np.asarray(d, float); d /= np.linalg.norm(d)
    for k in range(12):
        q = CHIPS[k]
        off = q[:3] * r * 0.8
        sc.seg(head + off * 0.3, head - d * L * (0.55 + 0.45 * abs(q[3])) + off * 2.2, (FIRE if k % 2 else AMBER) * b, 2 if k < 5 else 1)
    for ax in ("x", "y", "z"):
        sc.circle(head, r, WHITE * b, 2, n=20, axis=ax)


def ground(sc, size=6, n=24, b=1.0):
    sc.grid_plane(size, n, 0, SOIL * 0.22 * b)


def furrows(sc, x0, x1, b=1.0, zs=np.linspace(-3, 3, 13)):
    for z in zs:
        xs = np.linspace(x0, x1, 30)
        sc.add(np.stack([xs, 0.02 + 0.02 * np.sin(xs * 7 + z), np.full(30, z)], 1), SOIL * 0.7 * b, 1)


def ox(sc, c, b=1.0, step=0.0):
    """Bœuf stylisé (boîtes), tourné vers +x."""
    c = np.asarray(c, float)
    sc.box(c + [0, 0.85, 0], [1.5, 0.6, 0.6], GOLD * b, 2)
    sc.box(c + [0.95, 0.95, 0], [0.45, 0.35, 0.35], GOLD * b, 2)
    for s in (-1, 1):
        sc.seg(c + [1.05, 1.12, s * 0.17], c + [1.15, 1.35, s * 0.32], WHITE * b * 0.8, 2)
    for i, (px, pz) in enumerate(((-0.55, -0.22), (-0.55, 0.22), (0.55, -0.22), (0.55, 0.22))):
        sw = 0.12 * math.sin(step + i * math.pi / 2)
        sc.seg(c + [px, 0.55, pz], c + [px + sw, 0, pz], GOLD * b * 0.8, 2)


def plough_tool(sc, c, b=1.0):
    c = np.asarray(c, float)
    sc.seg(c + [0, 0.05, 0], c + [1.6, 0.8, 0], COPPER * b, 2)        # timon
    sc.seg(c + [0, 0.05, 0], c + [-0.6, 0.9, 0], COPPER * b, 2)       # mancheron
    sc.seg(c + [-0.6, 0.9, -0.2], c + [-0.6, 0.9, 0.2], COPPER * b, 2)
    sc.add([c + [0.15, 0.1, 0], c + [-0.1, -0.12, 0.08], c + [-0.25, -0.12, -0.08], c + [0.15, 0.1, 0]], WHITE * b, 2)  # soc


def stratum(sc, y, size=4.0, col=SOIL, b=1.0):
    xs = np.linspace(-size, size, 40)
    sc.add(np.stack([xs, y + 0.05 * np.sin(xs * 2.1 + y * 5), np.full(40, 0.0)], 1), col * b, 1)


# ----------------------------------------------------------------- plans

def sh_hook_fall(img, u, t, v, T):
    sc = Scene(); ground(sc, 7, 28)
    d = np.array([0.8, -1.0, 0.25])
    k = ease(u)
    head = lerp([-4.5, 7.0, -1.2], [-0.3, 1.2, 0.3], k)
    meteor(sc, head, d, L=4.0, r=0.5)
    cam = look_at(*orbit(head + [0.6, -0.6, 0], lerp(8.5, 7.5, u), 0.35 + 0.15 * u, 0.12))
    stars(img, cam, T, 0.8); draw(img, sc, cam, fade=(3, 24))


def sh_hook_slab(img, u, t, v, T):
    sc = Scene(); ground(sc, 5, 20, 0.7)
    slab(sc, [0, 0.45, 0], b=lerp(0.3, 1.1, ease(u * 2))[()])
    for p in DUST[:60]:
        q = np.array([p[0] * 2.5, 0.05 + abs(p[1]) * 1.8 * ease(u), p[2] * 2.5])
        sc.seg(q, q + [0, 0.04, 0], SOIL * 0.6, 1)
    cam = look_at(*orbit([0, 0.3, 0], lerp(6.6, 5.4, ease(u)), 0.5 + 0.4 * u, 0.55))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


def sh_namibia(img, u, t, v, T):
    """Carte stylisée de l'Afrique australe, repère sur le nord de la Namibie."""
    sc = Scene()
    # contour très simplifié de la Namibie (coordonnées approchées, x = est, z = sud)
    nam = np.array([[11.8, 17.2], [13.5, 16.9], [18.5, 17.4], [21.0, 18.0], [25.0, 17.8], [23.2, 18.5],
                    [21.0, 18.3], [21.0, 22.0], [20.0, 22.0], [20.0, 28.4], [16.5, 28.6], [15.0, 26.5],
                    [14.4, 22.5], [13.0, 20.2], [11.8, 17.2]])
    P = [[(x - 18) * 0.42, 0.02, (z - 22.5) * 0.42] for x, z in nam]
    m = int(2 + (len(P) - 2) * ease(min(1, u * 1.6)))
    sc.add(P[:m], GOLD * 1.1, 3)
    sc.grid_plane(4.5, 18, 0, GOLD * 0.1)
    g = np.array([(18.1 - 18) * 0.42, 0.02, (19.6 - 22.5) * 0.42])  # Grootfontein
    pul = 0.5 + 0.5 * math.sin(T * 5)
    sc.circle(g, 0.18 + 0.08 * pul, FIRE, 2, 32)
    sc.circle(g, 0.4, FIRE * 0.5, 1, 32)
    sc.seg(g, g + [0, 1.2, 0], FIRE, 2)
    tgt = lerp([0, 0, 0], g, ease(u))
    cam = look_at(*orbit(tgt, lerp(11.5, 8.5, ease(u)), 0.15, 1.05))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


def sh_plough(img, u, t, v, T):
    sc = Scene(); ground(sc, 6, 24, 0.7)
    x = lerp(-1.2, 0.6, u)[()]
    furrows(sc, -5, x - 0.2)
    plough_tool(sc, [x - 1.8, 0, 0])
    ox(sc, [x + 0.6, 0, 0], step=T * 4)
    cam = look_at(*orbit([x - 0.3, 0.7, 0], lerp(4.6, 4.0, u), 0.9 - 0.25 * u + 0.3 * v, 0.3))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


def sh_plough_hit(img, u, t, v, T):
    sc = Scene()
    # coupe du sol : soc qui bute sur la dalle enterrée
    for y in (0.0, -0.4, -0.9):
        stratum(sc, y, 4.0, SOIL, 0.6)
    slab(sc, [0.9, -0.75, 0], s=0.8, b=0.9, top_grid=False)
    sh = 0.04 * math.sin(T * 60) * max(0, 1 - abs(u - 0.4) * 4)
    plough_tool(sc, [0.2 + sh, -0.2, 0], 1.1)
    if u > 0.3:  # étincelles
        k = min(1, (u - 0.3) * 4)
        for q in CHIPS[:14]:
            a = q[:3] * np.array([0.6, 0.4 + abs(q[1]), 0.6]) * k
            sc.seg([0.15, -0.3, 0], [0.15 + a[0], -0.3 + abs(a[1]), a[2]], WHITE * (1.2 - k * 0.6), 1)
    cam = look_at(*orbit([0.3, -0.3, 0], lerp(3.6, 3.0, ease(u)), 0.15 + 0.1 * u, 0.1))
    draw(img, sc, cam, fade=(1, 10))


def sh_slab_reveal(img, u, t, v, T):
    sc = Scene(); ground(sc, 5, 20, 0.6)
    slab(sc, [0, 0.45, 0])
    k = ease(u * 1.6)
    A = np.array([-1.35, 0.02, 1.75]); B = A + [2.7 * k, 0, 0]
    sc.seg(A, B, WHITE, 2); sc.seg(A + [0, -0.1, 0], A + [0, 0.12, 0], WHITE, 2); sc.seg(B + [0, -0.1, 0], B + [0, 0.12, 0], WHITE, 2)
    C = np.array([1.75, 0.0, 1.35]); k2 = ease((u - 0.45) * 2.5)
    sc.seg(C, C + [0, 0.9 * k2, 0], WHITE, 2); sc.seg(C + [-0.1, 0.9 * k2, 0], C + [0.1, 0.9 * k2, 0], WHITE, 2)
    cam = look_at(*orbit([0, 0.4, 0], lerp(6.4, 5.6, ease(u)), 0.55 + 0.3 * u, 0.42))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


def stick(sc, c, h=1.8, b=1.0):
    c = np.asarray(c, float)
    sc.circle(c + [0, h * 0.92, 0], h * 0.07, WHITE * b, 2, 16, axis="z")
    sc.seg(c + [0, h * 0.85, 0], c + [0, h * 0.45, 0], WHITE * b, 2)
    for s in (-1, 1):
        sc.seg(c + [0, h * 0.45, 0], c + [s * 0.15, 0, 0], WHITE * b, 2)
        sc.seg(c + [0, h * 0.78, 0], c + [s * 0.28, h * 0.5, 0], WHITE * b, 2)


def sh_record(img, u, t, v, T):
    sc = Scene(); ground(sc, 5, 20, 0.6)
    slab(sc, [0, 0.45, 0], b=1.1)
    stick(sc, [1.9, 0, 0.6], 1.75, 0.8)
    for k in range(3):  # halo de « record »
        r = 2.0 + 0.4 * k + 0.25 * ((T * 0.8 + k / 3) % 1)
        sc.circle([0, 0.03, 0], r, GOLD * (0.5 - 0.12 * k), 1, 72)
    cam = look_at(*orbit([0.3, 0.6, 0], lerp(7.0, 6.2, ease(u)), -0.4 + 0.35 * u, 0.3))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 16))


def sh_alloy(img, u, t, v, T):
    """Réseau cristallin : atomes de fer, quelques nickel, un cobalt."""
    sc = Scene()
    n = 4; a = 0.55
    R = np.random.default_rng(7)
    kinds = R.uniform(0, 1, (n + 1) ** 3)
    i = 0
    for x in range(n + 1):
        for y in range(n + 1):
            for z in range(n + 1):
                p = (np.array([x, y, z]) - n / 2) * a
                kd = kinds[i]; i += 1
                if kd < 0.03: col, r = FIRE, 0.1
                elif kd < 0.19: col, r = WHITE, 0.09
                else: col, r = IRON, 0.07
                sc.circle(p, r, col * 1.1, 2, 12, axis="z"); sc.circle(p, r, col * 0.7, 1, 12, axis="x")
                if x < n: sc.seg(p, p + [a, 0, 0], GOLD * 0.25, 1)
                if y < n: sc.seg(p, p + [0, a, 0], GOLD * 0.25, 1)
                if z < n: sc.seg(p, p + [0, 0, a], GOLD * 0.25, 1)
    # barres 84 / 16
    k = ease(u * 1.5)
    sc.box([-0.6, -3.2 + 0.84 * 1.4 * k / 2, 0], [0.5, max(0.01, 0.84 * 1.4 * k), 0.5], IRON, 2)
    sc.box([0.6, -3.2 + 0.16 * 1.4 * k / 2, 0], [0.5, max(0.01, 0.16 * 1.4 * k), 0.5], WHITE, 2)
    cam = look_at(*orbit([0, -0.9, 0], lerp(7.6, 6.8, ease(u)), 0.5 + 0.6 * u + 0.4 * v, 0.3))
    draw(img, sc, cam, fade=(2, 14))


def sh_core(img, u, t, v, T):
    """Astéroïde différencié : manteau rocheux, noyau métallique, fragments."""
    sc = Scene()
    sp = 1.8 * ease((u - 0.35) * 2)
    for k, ax in enumerate(("x", "y", "z")):
        for j in range(5):
            f = -0.8 + 0.4 * j
            r = 2.0 * math.sqrt(1 - f * f)
            c = np.zeros(3); c["xyz".index(ax)] = f * 2.0
            if (k + j) % 2 == 0: c = c * (1 + sp * 0.6)
            sc.circle(c, r, SOIL * (0.7 - 0.3 * min(1, sp)), 1, 40, axis=ax)
    for ax in ("x", "y", "z"):
        sc.circle([0, 0, 0], 0.9, IRON * 1.2, 2, 40, axis=ax)
        sc.circle([0, 0, 0], 0.6, IRON * 0.7, 1, 32, axis=ax)
    for q in CHIPS[14:30]:
        p = q[:3] / (np.linalg.norm(q[:3]) + 1e-6) * (2.0 + sp * (1 + abs(q[3])))
        sc.box(p, [0.18, 0.12, 0.15], SOIL * 0.8, 1)
    cam = look_at(*orbit([0, 0, 0], lerp(8.5, 7.2, ease(u)), T * 0.25, 0.35))
    stars(img, cam, T, 0.9); draw(img, sc, cam, fade=(3, 18))


def sh_no_crater(img, u, t, v, T):
    sc = Scene(); ground(sc, 6, 24, 0.8)
    slab(sc, [0, 0.45, 0], b=0.9)
    # cratère « attendu » en pointillés qui s'efface
    a = max(0.0, 1 - ease((u - 0.5) * 3))
    for r in (3.2, 4.0):
        th = np.linspace(0, 2 * math.pi, 48, endpoint=False)
        for i in range(0, 48, 2):
            p, q = th[i], th[i] + 2 * math.pi / 48
            sc.seg([r * math.cos(p), 0.05, r * math.sin(p)], [r * math.cos(q), 0.05, r * math.sin(q)], FIRE * a, 2)
    sc.circle([0, 0.03, 0], 2.2, WHITE * (1 - a) * 0.6, 1, 64)
    cam = look_at(*orbit([0, 0.2, 0], lerp(9.5, 8.2, ease(u)), 0.2 + 0.4 * u, lerp(0.95, 0.7, u)))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(3, 20))


def sh_braking(img, u, t, v, T):
    sc = Scene(); ground(sc, 6, 24, 0.6)
    # trajectoire qui se courbe, couches d'atmosphère
    for k in range(5):
        y = 1.5 + 1.3 * k
        xs = np.linspace(-6, 6, 30)
        sc.add(np.stack([xs, np.full(30, y), np.full(30, -1.0)], 1), WHITE * (0.12 + 0.03 * k), 1)
    s = np.linspace(0, 1, 60)
    path = np.stack([-5 + 5 * (1 - (1 - s) ** 2), 7.5 - 7.05 * s ** 1.4, np.zeros(60)], 1)
    m = int(2 + 57 * ease(u))
    sc.add(path[:m], AMBER, 2)
    head = path[m - 1]
    hot = 1 - ease(u)
    sc.circle(head, 0.25, WHITE, 2, 16, axis="z")
    for q in CHIPS[:8]:
        sc.seg(head, head + np.array([-0.7 - 0.5 * abs(q[0]), 0.8 + 0.4 * abs(q[1]), q[2] * 0.2]) * (0.3 + 1.5 * hot), FIRE * (0.4 + hot), 1)
    # jauge de vitesse
    g = np.array([1.2, 0.5, 0.5])
    sc.add([g, g + [0, 5, 0]], WHITE * 0.5, 1)
    sc.box(g + [0, 2.5 * (0.27 + 0.73 * hot), 0], [0.35, 5 * (0.27 + 0.73 * hot), 0.35], FIRE * (0.5 + 0.6 * hot), 2)
    cam = look_at(*orbit([-1.8, 3.6, 0], 9.0, 0.12 + 0.12 * u, 0.08))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(3, 24))


def sh_buried(img, u, t, v, T):
    sc = Scene()
    lvl = lerp(-0.9, 0.35, ease(u))[()]
    for k in range(7):
        y = -1.2 + 0.22 * k
        if y > lvl: break
        stratum(sc, y, 4.0, SOIL, 0.4 + 0.08 * k)
    slab(sc, [0, -0.6, 0], s=0.9, b=1.0, top_grid=False)
    for p in DUST[60:]:
        y = 2.5 - ((T * 0.6 + (p[1] + 1) * 2) % 3)
        if y > lvl:
            q = np.array([p[0] * 3, y, p[2] * 0.5])
            sc.seg(q, q + [0, -0.06, 0], SOIL * 0.7, 1)
    cam = look_at(*orbit([0, -0.2, 0], lerp(6.0, 5.2, ease(u)), 0.1 * math.sin(T * 0.4), 0.15))
    stars(img, cam, T, 0.2); draw(img, sc, cam, fade=(2, 14))


def sh_chips(img, u, t, v, T):
    sc = Scene(); ground(sc, 4, 16, 0.6)
    slab(sc, [0, 0.45, 0], cut=1.0)
    k = ease(u)
    for i, q in enumerate(CHIPS[30:40]):
        o = np.array([1.6, 0.8, 0.9])
        p = o + np.array([q[0], 0.6 + abs(q[1]), q[2]]) * 1.4 * k
        sc.box(p, [0.12, 0.08, 0.1], RUST * 1.2, 1)
    cam = look_at(*orbit([0.6, 0.6, 0.3], lerp(5.2, 4.6, ease(u)), 0.75 + 0.2 * u, 0.5))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 14))


def sh_auction(img, u, t, v, T):
    sc = Scene()
    # petit éclat sur un socle, étiquette « $ » montante
    sc.box([0, -0.5, 0], [1.0, 1.0, 1.0], GOLD * 0.6, 2, grid=3)
    frag = [[-0.25, 0.05, -0.15], [0.28, 0.08, -0.2], [0.3, 0.3, 0.1], [-0.1, 0.38, 0.22], [-0.3, 0.2, 0.05]]
    sc.add(frag, IRON * 1.2, 2, closed=True)
    for p in frag:
        sc.seg(p, [0, 0.02, 0], IRON * 0.6, 1)
    h = 1.6 * ease(u)
    X = 1.2
    sc.seg([X, -1, 0], [X, -1 + h + 0.5, 0], WHITE * 0.5, 1)
    sc.box([X, -1 + (h + 0.5) / 2, 0], [0.35, h + 0.5, 0.35], GOLD, 2)
    # symbole $
    c = np.array([X, 0.2 + h, 0])
    sc.add([c + [0.15, 0.18, 0], c + [-0.12, 0.18, 0], c + [-0.15, 0.03, 0], c + [0.15, -0.03, 0], c + [0.12, -0.18, 0], c + [-0.15, -0.18, 0]], WHITE, 2)
    sc.seg(c + [0, 0.26, 0], c + [0, -0.26, 0], WHITE, 2)
    cam = look_at(*orbit([0.5, 0.1, 0], lerp(4.6, 4.0, ease(u)), -0.35 + 0.3 * u, 0.25))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 12))


def sh_monument(img, u, t, v, T):
    sc = Scene(); ground(sc, 7, 28, 0.6)
    slab(sc, [0, 0.45, 0])
    # gradins en pierre autour (amphithéâtre)
    for k in range(4):
        r = 3.6 + 0.6 * k; y = 0.25 * (k + 1)
        th = np.linspace(-2.4, 2.4, 50) + math.pi / 2
        sc.add([[r * math.cos(a), y, r * math.sin(a) - 0.0] for a in th], GOLD * 0.6, 2)
        sc.add([[r * math.cos(a), y - 0.25, r * math.sin(a)] for a in th], GOLD * 0.3, 1)
    for a in np.linspace(-2.4, 2.4, 12) + math.pi / 2:
        sc.seg([3.6 * math.cos(a), 0.25, 3.6 * math.sin(a)], [5.4 * math.cos(a), 1.0, 5.4 * math.sin(a)], GOLD * 0.3, 1)
    cam = look_at(*orbit([0, 0.6, 0], lerp(11.0, 9.5, ease(u)), -0.6 + 0.5 * u + 0.4 * v, 0.55))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(3, 22))


def sh_final(img, u, t, v, T):
    sc = Scene(); ground(sc, 6, 24, lerp(0.7, 0.3, u)[()])
    slab(sc, [0, 0.45, 0], b=lerp(1.0, 0.7, u)[()])
    # trajectoire fantôme venue du ciel
    s = np.linspace(0, 1, 40)
    path = np.stack([-7 + 7 * s, 14 - 13.3 * s, -2 + 2 * s], 1)
    sc.add(path, AMBER * 0.45, 1)
    sc.circle([0, 0.03, 0], 2.0, WHITE * 0.3, 1, 64)
    cam = look_at(*orbit([0, lerp(0.4, 2.0, ease(u))[()], 0], lerp(5.2, 9.0, ease(u)), 0.6 + 0.4 * u, lerp(0.4, 0.6, u)))
    stars(img, cam, T, lerp(0.4, 1.0, u)[()]); draw(img, sc, cam, fade=(3, 22))
