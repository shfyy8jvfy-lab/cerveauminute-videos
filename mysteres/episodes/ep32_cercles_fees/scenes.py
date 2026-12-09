# Plans propres à l'épisode 32 : les cercles de fées du Namib
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM, COPPER...)

GRASS = np.array([0.40, 0.85, 0.55])    # BGR : vert-jaune
DRY = np.array([0.25, 0.55, 0.75])      # herbe sèche
SAND = np.array([0.35, 0.65, 0.95])     # sable doré
WATER = np.array([1.00, 0.75, 0.30])    # bleu
RED32 = np.array([0.30, 0.30, 1.00])
R32 = np.random.default_rng(32)


def hex_field(n=4, sp=3.0, jit=0.35, seed=1):
    rg = np.random.default_rng(seed)
    pts = []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = sp * (i + 0.5 * (j % 2)); z = sp * 0.866 * j
            pts.append((x + rg.uniform(-jit, jit), z + rg.uniform(-jit, jit), rg.uniform(0.75, 1.15)))
    return pts


FIELD = hex_field(4)
FIELD_BIG = hex_field(7, seed=2)
BLADES = R32.uniform(0, 1, (400, 3))


def blade(sc, x, z, h, col, lean=0.0, ang=0.0, w=1):
    dx, dz = math.cos(ang) * lean, math.sin(ang) * lean
    sc.add([[x, 0, z], [x + dx * 0.5, h * 0.6, z + dz * 0.5], [x + dx, h, z + dz]], col, w)


def fairy(sc, cx, cz, r, b=1.0, nb=22, h=0.35, inner=None, seed=0, ring_col=None, w=1):
    """Cercle nu (contour de sable) + anneau de touffes d'herbe."""
    sc.circle([cx, 0, cz], r, (SAND if ring_col is None else ring_col) * b, w, n=36)
    k0 = (seed * 37) % 300
    for k in range(nb):
        a = 2 * math.pi * (k / nb + BLADES[k0 + k, 0] * 0.03)
        rr = r + 0.08 + 0.3 * BLADES[k0 + k, 1]
        x, z = cx + rr * math.cos(a), cz + rr * math.sin(a)
        hh = h * (0.7 + 0.6 * BLADES[k0 + k, 2])
        blade(sc, x, z, hh, GRASS * b, 0.08, a)
    if inner is not None:  # herbe à l'intérieur (naissance / mort)
        f, col = inner
        for k in range(10):
            a = 2 * math.pi * BLADES[k0 + 40 + k, 0]; rr = r * 0.8 * math.sqrt(BLADES[k0 + 40 + k, 1])
            blade(sc, cx + rr * math.cos(a), cz + rr * math.sin(a), h * f, col * b, 0.25 * (1 - f) + 0.05, a)


def scatter_grass(sc, pts, size=13, n=160, b=0.5, seed=5):
    rg = np.random.default_rng(seed)
    P = rg.uniform(-size, size, (n * 2, 2))
    c = 0
    for x, z in P:
        if all((x - px) ** 2 + (z - pz) ** 2 > (pr + 0.7) ** 2 for px, pz, pr in pts):
            blade(sc, x, z, 0.25, GRASS * b, 0.06, x * 3); c += 1
            if c >= n: break


def dunes(sc, z0=-14, b=0.35):
    xs = np.linspace(-16, 16, 50)
    for k in range(4):
        z = z0 - 2.5 * k
        sc.add(np.stack([xs, 0.6 + 0.9 * k + 0.5 * np.sin(xs * 0.35 + k), np.full_like(xs, z)], 1), SAND * b, 1)


def field_scene(pts, b=1.0):
    sc = Scene()
    for i, (x, z, s) in enumerate(pts):
        fairy(sc, x, z, s, b * 1.3, nb=16, seed=i, w=2)
    return sc


def sh_hook_namib(img, u, t, v, T):
    sc = field_scene(FIELD); dunes(sc)
    e = ease(u)
    eye = lerp([0, 1.0, 11], [0, 9.5, 5], e)
    cam = look_at(eye, lerp([0, 0.3, 0], [0, 0, -0.5], e))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fov=0.9, fade=(2, 24))


def sh_namib_map(img, u, t, v, T):
    sc = Scene()
    # côte stylisée de l'Afrique australe (vue de dessus, x = est, z = sud)
    coast = np.array([[-1.2, -5.0], [-1.0, -3.8], [-1.5, -2.6], [-1.4, -1.4], [-1.0, -0.2], [-0.8, 1.2],
                      [-0.5, 2.6], [-0.1, 3.8], [0.6, 4.8], [1.6, 5.2], [2.6, 4.9]])
    sc.add(np.stack([coast[:, 0], np.zeros(len(coast)), coast[:, 1]], 1), WHITE * 0.8, 2)
    sc.add(np.stack([coast[:, 0] - 0.25, np.zeros(len(coast)), coast[:, 1]], 1), WATER * 0.4, 1)
    for zz in np.linspace(-5, 5, 9):  # océan
        sc.seg([-4.5, 0, zz], [-2.0 + 0.3 * math.sin(zz), 0, zz], WATER * 0.18, 1)
    # frontières approximatives (Angola / Namibie / Afrique du Sud)
    sc.seg([-1.0, 0, -1.6], [3.5, 0, -1.6], GOLD * 0.35, 1)
    sc.seg([-0.15, 0, 3.4], [3.5, 0, 3.4], GOLD * 0.35, 1)
    # bande des cercles : petits cercles le long de la côte, intérieur
    n = int(40 * ease(min(1, u * 1.3 + 0.1)))
    zs = np.linspace(-2.6, 3.4, 40)[:n]
    for k, zz in enumerate(zs):
        xc = np.interp(zz, coast[:, 1], coast[:, 0]) + 0.55 + 0.25 * BLADES[k, 0]
        sc.circle([xc, 0.01, zz], 0.09, GRASS, 2, n=10)
        sc.circle([xc + 0.3, 0.01, zz + 0.07], 0.06, GRASS * 0.7, 1, n=8)
    cam = look_at(*orbit([0.2, 0, 0.4], lerp(8.0, 7.0, u), 0.3 + 0.15 * u + 0.3 * v, 1.25))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(4, 16))


def sh_circle_close(img, u, t, v, T):
    sc = Scene()
    fairy(sc, 0, 0, 1.6, 1.0, nb=70, h=0.55, seed=3)
    fairy(sc, 4.6, -2.5, 1.2, 0.6, nb=30, seed=8)
    fairy(sc, -4.4, -3.0, 1.3, 0.6, nb=30, seed=9)
    for r in (0.5, 1.0):  # sable nu
        sc.circle([0, 0, 0], r, SAND * 0.35, 1, n=40)
    # cote du diamètre
    e = ease(min(1, u * 1.6))
    sc.seg([-1.6 * e, 0.02, 0], [1.6 * e, 0.02, 0], WHITE, 2)
    for s in (-1, 1):
        sc.seg([s * 1.6 * e, 0, -0.15], [s * 1.6 * e, 0, 0.15], WHITE, 2)
    scatter_grass(sc, [(0, 0, 1.6), (4.6, -2.5, 1.2), (-4.4, -3.0, 1.3)], size=6, n=90, b=0.45)
    cam = look_at(*orbit([0, 0, 0], lerp(5.4, 4.6, u), 0.3 + 0.5 * u, 0.75))
    draw(img, sc, cam, fade=(2, 14))


def sh_hex_view(img, u, t, v, T):
    sc = Scene()
    for i, (x, z, s) in enumerate(FIELD):
        fairy(sc, x, z, s, 0.7, nb=12, seed=i)
    # cercle central + 6 voisins reliés
    cx, cz, _ = min(FIELD, key=lambda p: p[0] ** 2 + p[1] ** 2)
    nb = sorted(FIELD, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cz) ** 2)[1:7]
    e = ease(min(1, u * 1.5))
    sc.circle([cx, 0.02, cz], 1.25, WHITE, 3, n=40)
    ang = sorted(nb, key=lambda p: math.atan2(p[1] - cz, p[0] - cx))
    for k, (x, z, s) in enumerate(ang):
        sc.seg([cx, 0.02, cz], lerp([cx, 0.02, cz], [x, 0.02, z], e), AMBER, 2)
        sc.circle([x, 0.02, z], s + 0.25, AMBER * e, 2, n=30)
    if e > 0.95:
        hx = [[x, 0.02, z] for x, z, _ in ang]
        sc.add(hx, GOLD * 0.8, 1, closed=True)
    cam = look_at(*orbit([cx, 0, cz], lerp(11, 9, u), 0.2 * u, 1.45))
    draw(img, sc, cam, fade=(4, 20))


def sh_lifecycle(img, u, t, v, T):
    sc = Scene()
    # naissance -> grand cercle -> refermeture (herbe qui repousse)
    ph = u
    if ph < 0.55:
        r = lerp(0.3, 1.8, ease(ph / 0.55))[()]; inner = None
    else:
        r = 1.8; inner = (ease((ph - 0.55) / 0.4), GRASS)
    fairy(sc, 0, 0, r, 1.0, nb=int(20 + 30 * r), h=0.5, inner=inner, seed=4)
    if inner is not None:
        for k in range(int(40 * inner[0])):
            a = 2 * math.pi * BLADES[100 + k, 0]; rr = 1.7 * math.sqrt(BLADES[100 + k, 1])
            blade(sc, rr * math.cos(a), rr * math.sin(a), 0.45 * inner[0], GRASS, 0.05, a)
    # frise temporelle
    L = 5.0
    sc.seg([-L / 2, 0, 3.0], [L / 2, 0, 3.0], GOLD * 0.6, 2)
    for k in range(9):
        x = -L / 2 + L * k / 8
        sc.seg([x, 0, 2.9], [x, 0, 3.1], GOLD * 0.6, 1)
    xm = -L / 2 + L * min(1, u)
    sc.box([xm, 0.1, 3.0], [0.15, 0.2, 0.15], WHITE, 2)
    cam = look_at(*orbit([0, 0, 0.9], 5.6, 0.25 * math.sin(T * 0.3), 1.0))
    draw(img, sc, cam, fade=(2, 16))


def sh_footprints(img, u, t, v, T):
    sc = field_scene(FIELD_BIG, 0.35); dunes(sc, -20, 0.3)
    # une piste de cercles qui s'allument comme des pas de géant
    path = [(-1.5 + 1.6 * (k % 2), 9 - 4.0 * k) for k in range(6)]
    lit = u * 7
    for k, (x, z) in enumerate(path):
        a = min(1, max(0, lit - k))
        if a > 0:
            sc.circle([x, 0.02, z], 1.4, (GOLD * 0.4 + WHITE * 0.8 * a), 3, n=48)
            sc.circle([x, 0.02, z], 1.65, AMBER * a, 1, n=48)
    cam = look_at(lerp([0, 4.5, 15], [0, 6.5, 8], ease(u)), [0, 0, -4])
    stars(img, cam, T, 0.7); draw(img, sc, cam, fov=0.9, fade=(3, 28))


def termite_body(sc, c, s=1.0, col=None, ph=0.0):
    col = WHITE if col is None else col
    c = np.asarray(c, float)
    for (dx, rx, ry) in ((-1.0, 0.55, 0.35), (0.0, 0.38, 0.3), (0.8, 0.32, 0.28)):  # abdomen, thorax, tête
        th = np.linspace(0, 2 * math.pi, 24, endpoint=False)
        for k in (-1, 0, 1):
            f = math.sqrt(1 - (k * 0.6) ** 2)
            sc.add(c + s * np.stack([dx + rx * f * np.cos(th), ry * f * np.sin(th) + 0.4, np.full_like(th, k * ry * 0.6)], 1), col, 1, closed=True)
            sc.add(c + s * np.stack([dx + rx * np.cos(th), np.full_like(th, 0.4 + k * ry * 0.6), ry * np.sin(th) * f], 1), col * 0.6, 1, closed=True)
    for side in (-1, 1):  # pattes
        for k, x in enumerate((-0.25, 0.0, 0.25)):
            sw = 0.15 * math.sin(ph * 8 + k * 2 + (side > 0) * math.pi)
            sc.add(c + s * np.array([[x, 0.35, side * 0.2], [x + 0.2 + sw, 0.45, side * 0.6], [x + 0.35 + sw, 0.0, side * 0.85]]), col, 2)
    for side in (-1, 1):  # antennes + mandibules
        sc.add(c + s * np.array([[1.05, 0.5, side * 0.1], [1.5, 0.75, side * 0.35], [1.9, 0.7, side * 0.55]]), col, 1)
        sc.add(c + s * np.array([[1.1, 0.35, side * 0.12], [1.35, 0.3, side * 0.08], [1.4, 0.3, -side * 0.02]]), AMBER, 2)


def sh_termite(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(4, 16, 0, SAND * 0.25)
    for k in range(5):  # tunnels sous le sable
        y = -0.6 - 0.25 * k
        xs = np.linspace(-4, 4, 30)
        sc.add(np.stack([xs, y + 0.1 * np.sin(xs * 1.3 + k), 0.6 * np.cos(xs * 0.7 + k)], 1), SAND * 0.35, 1)
    termite_body(sc, [-0.4 + 0.5 * u, 0.0, 0], 1.0, WHITE, T)
    for x in np.linspace(-3.5, 3.5, 14):  # herbe en surface
        blade(sc, x, -1.8 + 0.3 * math.sin(x), 0.5, GRASS * 0.7, 0.1, x)
    cam = look_at(*orbit([0.1 + 0.5 * u, 0.4, 0], lerp(4.0, 3.4, u), 0.7 - 0.4 * u + 0.5 * v, 0.4))
    draw(img, sc, cam, fade=(2, 12))


def soil_section(sc, w=4.0, d=2.5, b=1.0):
    sc.add([[-w, 0, 0], [w, 0, 0], [w, -d, 0], [-w, -d, 0]], SAND * 0.6 * b, 2, closed=True)
    for k in range(1, 6):
        y = -d * k / 6
        xs = np.linspace(-w, w, 30)
        sc.add(np.stack([xs, y + 0.05 * np.sin(xs * 2 + k), np.zeros_like(xs)], 1), SAND * 0.18 * b, 1)


def sh_sensors(img, u, t, v, T):
    sc = Scene(); soil_section(sc)
    sc.seg([-1.6, 0.01, 0], [1.6, 0.01, 0], WHITE * 0.5, 1)  # le cercle nu
    for x in np.concatenate([np.linspace(-3.8, -1.8, 9), np.linspace(1.8, 3.8, 9)]):
        blade(sc, x, 0, 0.45, GRASS, 0.08, x)
        sc.add([[x, 0, 0], [x + 0.05, -0.6, 0], [x - 0.04, -1.1, 0]], GRASS * 0.35, 1)  # racines
    e = ease(min(1, u * 1.4))
    for k, x in enumerate(np.linspace(-3.0, 3.0, 7)):  # sondes enfoncées
        y = lerp(1.6, -0.2, min(1, max(0, e * 1.6 - k * 0.1)))[()]
        sc.box([x, y - 0.4, 0], [0.12, 0.8, 0.12], WHITE, 2)
        sc.seg([x, y, 0], [x, y + 0.6, 0], AMBER, 1)
        if e > 0.9:
            pulse = 0.5 + 0.5 * math.sin(T * 6 + k)
            sc.circle([x, y - 0.75, 0], 0.12 + 0.08 * pulse, WATER * pulse, 1, n=16, axis="z")
    cam = look_at(*orbit([0, -0.4, 0], 6.8 - 0.6 * u, 0.25 * math.sin(0.5 + u + v), 0.15))
    draw(img, sc, cam, fade=(2, 16))


def sh_grass_die(img, u, t, v, T):
    sc = Scene()
    R = 1.8
    sc.circle([0, 0, 0], R, SAND, 2, n=48)
    d = ease(min(1, u * 1.3))
    for k in range(70):  # herbe à l'intérieur : verte -> sèche, couchée
        a = 2 * math.pi * BLADES[k, 0]; rr = R * 0.9 * math.sqrt(BLADES[k, 1])
        col = lerp(GRASS, DRY * 0.6, d)
        blade(sc, rr * math.cos(a), rr * math.sin(a), 0.5 * (1 - 0.7 * d), col, 0.05 + 0.35 * d, a)
    for k in range(90):  # anneau extérieur bien vert
        a = 2 * math.pi * k / 90; rr = R + 0.15 + 0.5 * BLADES[150 + k, 1]
        blade(sc, rr * math.cos(a), rr * math.sin(a), 0.55 + 0.2 * BLADES[150 + k, 2], GRASS, 0.06, a)
    # gouttes de pluie au début
    if u < 0.3:
        for k in range(30):
            x, z = (BLADES[250 + k, 0] - 0.5) * 6, (BLADES[250 + k, 1] - 0.5) * 6
            y = 3.0 - ((T * 3 + BLADES[250 + k, 2] * 3) % 3)
            sc.seg([x, y, z], [x, y + 0.25, z], WATER * (1 - u / 0.3), 1)
    cam = look_at(*orbit([0, 0.1, 0], lerp(5.0, 4.2, u), 0.6 + 0.4 * u + 0.8 * v, 0.6))
    draw(img, sc, cam, fade=(2, 12))


def sh_water_pull(img, u, t, v, T):
    sc = Scene(); soil_section(sc)
    sc.seg([-1.6, 0.01, 0], [1.6, 0.01, 0], WHITE * 0.5, 1)
    for x in np.concatenate([np.linspace(-3.8, -1.9, 8), np.linspace(1.9, 3.8, 8)]):
        blade(sc, x, 0, 0.5, GRASS, 0.08, x)
        sc.add([[x, 0, 0], [x * 0.92, -0.7, 0], [x * 0.8, -1.4, 0]], GRASS * 0.5, 1)
    # particules d'eau qui migrent du centre vers les racines du bord
    for k in range(40):
        side = 1 if k % 2 else -1
        f = (T * 0.35 + BLADES[300 + k, 0]) % 1.0
        y0 = -0.4 - 1.6 * BLADES[300 + k, 1]
        x = side * lerp(0.2 + 1.2 * BLADES[300 + k, 2], 2.6, ease(f))[()]
        sc.circle([x, y0 + 0.4 * f, 0], 0.07, WATER * (1.4 - 0.6 * f), 2, n=8, axis="z")
    for side in (-1, 1):
        sc.add([[side * 0.6, -1.0, 0], [side * 1.6, -0.8, 0]], WATER * 0.8, 2)
        sc.add([[side * 1.6, -0.8, 0], [side * 1.4, -0.68, 0]], WATER * 0.8, 2)
        sc.add([[side * 1.6, -0.8, 0], [side * 1.42, -0.95, 0]], WATER * 0.8, 2)
    cam = look_at(*orbit([0, -0.6, 0], 5.8 - 0.5 * u, 0.2 * math.sin(u + 1), 0.12))
    draw(img, sc, cam, fade=(2, 16))


def sh_turing(img, u, t, v, T):
    sc = Scene()
    e = ease(u)
    rg = np.random.default_rng(7)
    for i, (x, z, s) in enumerate(FIELD_BIG):  # désordre -> motif régulier
        jx, jz = rg.uniform(-1.4, 1.4, 2)
        xx, zz = x + jx * (1 - e), z + jz * (1 - e)
        r = s * (0.3 + 0.7 * e) * 0.9
        sc.circle([xx, 0, zz], r, lerp(GRASS * 0.6, SAND, e) * (0.6 + 0.4 * e), 1 + int(e > 0.5), n=24)
        if e > 0.6 and (i % 2 == 0):
            sc.circle([xx, 0, zz], r + 0.35, GRASS * (e - 0.6) * 2, 1, n=24)
    cam = look_at(*orbit([0, 0, 0], lerp(18, 15, u), 0.3 * u, 1.35))
    draw(img, sc, cam, fade=(6, 30))


def sh_australia(img, u, t, v, T):
    sc = Scene()
    # contour stylisé de l'Australie (vue de dessus)
    A = np.array([[-4.2, -0.6], [-3.4, -1.6], [-2.2, -2.0], [-1.4, -2.8], [-0.4, -2.4], [0.4, -3.2], [1.2, -2.6],
                  [2.0, -3.6], [2.8, -2.4], [3.8, -1.0], [4.4, 0.4], [3.8, 1.6], [2.8, 2.6], [1.6, 2.7],
                  [0.8, 1.9], [-0.6, 2.1], [-2.0, 2.6], [-3.4, 2.0], [-4.3, 1.0]])
    sc.add(np.stack([A[:, 0], np.zeros(len(A)), A[:, 1]], 1), WHITE * 0.75, 2, closed=True)
    sc.grid_plane(6, 12, -0.01, DIM * 0.4)
    # Pilbara : zoom sur une grappe de cercles
    px, pz = -2.8, -1.0
    e = ease(min(1, u * 1.5))
    sc.circle([px, 0.01, pz], 0.35 + 0.2 * math.sin(T * 3) ** 2, AMBER, 2, n=24)
    for k, (x, z, s) in enumerate(FIELD[:30]):
        fairy(sc, px + x * 0.09, pz + z * 0.09, s * 0.07, e * 1.3, nb=6, h=0.04, seed=k, w=2)
    tgt = lerp([0, 0, 0], [px, 0, pz], e)
    cam = look_at(*orbit(tgt, lerp(10.5, 3.2, e), 0.15, 1.3))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(1, 16))


def ll(lat, lon, R):
    la, lo = math.radians(lat), math.radians(lon)
    return np.array([R * math.cos(la) * math.sin(lo), R * math.sin(la), R * math.cos(la) * math.cos(lo)])


SITES = [(-24, 16), (-22, 15), (-26, 16), (-18, 13), (-30, 18), (-22, 119), (-23, 120), (-25, 122), (-20, 118),
         (23, -13), (21, -11), (16, 45), (20, 52), (27, 53), (-15, -45), (31, 66), (36, -115), (-20, 30), (16, 18),
         (13, 32), (24, 10), (-33, 140), (-28, 135)]


def sh_globe_sites(img, u, t, v, T):
    sc = Scene(); R = 2.2
    rot = math.radians(-20 - 90 * ease(u))
    th = np.linspace(0, 2 * math.pi, 64)
    for lat in range(-60, 75, 20):
        r = R * math.cos(math.radians(lat))
        sc.add(np.stack([r * np.cos(th), np.full_like(th, R * math.sin(math.radians(lat))), r * np.sin(th)], 1), GOLD * 0.25, 1)
    ph = np.linspace(-math.pi / 2, math.pi / 2, 32)
    for lon in np.radians(np.arange(0, 180, 20)) + rot:
        sc.add(np.stack([R * np.cos(ph) * math.sin(lon), R * np.sin(ph), R * np.cos(ph) * math.cos(lon)], 1), GOLD * 0.25, 1)
    n = int(len(SITES) * ease(min(1, u * 1.3 + 0.05)))
    for k, (la, lo) in enumerate(SITES[:n]):
        p = ll(la, lo + math.degrees(rot), R)
        if p[2] > -0.3:
            sc.circle(p * 1.01, 0.11 + 0.05 * math.sin(T * 5 + k) ** 2, AMBER * 1.3, 2, n=12, axis="z")
            sc.seg(p, p * 1.12, WHITE * 0.7, 1)
    cam = look_at(*orbit([0, 0, 0], lerp(6.5, 5.6, u), 0.0, 0.2))
    stars(img, cam, T, 0.8, spin=T * 0.02); draw(img, sc, cam, fade=(3, 12))


def sh_final_circles(img, u, t, v, T):
    sc = field_scene(FIELD_BIG, lerp(1.0, 0.7, u)[()]); dunes(sc, -22, 0.3)
    cam = look_at(lerp([0, 2.0, 14], [0, 22, 6], ease(u)), lerp([0, 0.3, 0], [0, 0, -1], ease(u)))
    stars(img, cam, T, 0.9); draw(img, sc, cam, fov=0.9, fade=(3, 40))
