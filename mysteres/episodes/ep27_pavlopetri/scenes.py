# Plans propres à l'épisode 27 : Pavlopetri, la plus vieille ville engloutie connue
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM...)

SEA = np.array([0.95, 0.70, 0.35])      # BGR : bleu mer
SAND = GOLD * 0.32
R27 = np.random.default_rng(27)

# --- plan de la ville : bâtiments (x, z, largeur, profondeur, nb de pièces en x, en z)
_BLD = []
for _gx in range(-2, 3):
    for _gz in range(-2, 2):
        if R27.uniform() < 0.25:
            continue
        w, d = R27.uniform(0.6, 0.95), R27.uniform(0.55, 0.9)
        x = _gx * 1.25 + R27.uniform(-0.12, 0.12)
        z = _gz * 1.25 + 0.6 + R27.uniform(-0.12, 0.12)
        _BLD.append((x, z, w, d, int(R27.integers(1, 4)), int(R27.integers(1, 3))))
_BLD = _BLD[:15]
_TOMBS = [(R27.uniform(-3.2, 3.2), R27.uniform(-3.6, -2.4), R27.uniform(0, math.pi)) for _ in range(37)]
_SANDH = R27.uniform(0, 1, len(_BLD))


def building(sc, x, z, w, d, nx, nz, b=1.0, h=0.26, col=None, ruin=1.0):
    col = GOLD if col is None else col
    hh = h * ruin
    for y, cc, ww in ((0.0, col * b * 0.7, 1), (hh, col * b, 2)):
        sc.add([[x - w / 2, y, z - d / 2], [x + w / 2, y, z - d / 2], [x + w / 2, y, z + d / 2],
                [x - w / 2, y, z + d / 2]], cc, ww, closed=True)
    for sx in (-1, 1):
        for sz in (-1, 1):
            sc.seg([x + sx * w / 2, 0, z + sz * d / 2], [x + sx * w / 2, hh, z + sz * d / 2], col * b * 0.8, 1)
    for k in range(1, nx):
        xx = x - w / 2 + w * k / nx
        sc.seg([xx, hh, z - d / 2], [xx, hh, z + d / 2], col * b * 0.8, 1)
    for k in range(1, nz):
        zz = z - d / 2 + d * k / nz
        sc.seg([x - w / 2, hh, zz], [x + w / 2, hh, zz], col * b * 0.8, 1)


def tomb(sc, x, z, a, b=1.0, col=None):
    col = AMBER if col is None else col
    c, s = math.cos(a), math.sin(a)
    P = [[x + c * px - s * pz, 0.02, z + s * px + c * pz] for px, pz in ((-0.12, -0.05), (0.12, -0.05), (0.12, 0.05), (-0.12, 0.05))]
    sc.add(P, col * b, 1, closed=True)


def streets(sc, b=1.0):
    for gx in (-1.875, -0.625, 0.625, 1.875):
        sc.add([[gx, 0.01, -2.4], [gx + 0.08, 0.01, 0], [gx, 0.01, 2.2]], WHITE * 0.35 * b, 1)
    for gz in (-1.25, 0.0, 1.25):
        sc.seg([-3.2, 0.01, gz], [3.2, 0.01, gz], WHITE * 0.35 * b, 1)


def town(sc, b=1.0, n=None, tombs=True, ruin=1.0, st=True):
    n = len(_BLD) if n is None else n
    if st: streets(sc, b)
    for k, B in enumerate(_BLD[:n]):
        building(sc, *B, b=b, ruin=ruin)
    if tombs:
        for x, z, a in _TOMBS:
            tomb(sc, x, z, a, b * 0.8)


def seabed(sc, b=1.0, size=4.5, y=0.0):
    n = 18
    for i in range(n + 1):
        f = -size + 2 * size * i / n
        xs = np.linspace(-size, size, 40)
        sc.add(np.stack([xs, y - 0.03 + 0.03 * np.sin(xs * 2.1 + f), np.full_like(xs, f)], 1), SAND * b, 1)


def surface(sc, T, y=1.4, b=1.0, size=4.5, n=14):
    for i in range(n + 1):
        f = -size + 2 * size * i / n
        xs = np.linspace(-size, size, 50)
        sc.add(np.stack([xs, y + 0.06 * np.sin(xs * 1.7 + T * 1.6 + f), np.full_like(xs, f)], 1), SEA * 0.55 * b, 1)
        sc.add(np.stack([np.full_like(xs, f), y + 0.06 * np.sin(f * 1.7 + T * 1.6 + xs), xs], 1), SEA * 0.3 * b, 1)


def bubbles(sc, T, b=1.0, n=26, top=1.4):
    for k in range(n):
        x, z = math.sin(k * 7.1) * 3.0, math.cos(k * 3.3) * 3.0
        y = (T * 0.25 + k * 0.137) % top
        sc.circle([x + 0.05 * math.sin(T * 2 + k), y, z], 0.025, SEA * b, 1, n=8, axis="z")


def depth_gauge(sc, x, z, top=1.4, b=1.0, k=1.0):
    sc.seg([x, 0, z], [x, top * k, z], WHITE * b, 2)
    for j in range(5):
        y = top * k * j / 4
        sc.seg([x - 0.08, y, z], [x + 0.08, y, z], WHITE * b, 2)


# ---------------------------------------------------------------- plans
def sh_hook_city(img, u, t, v, T):
    sc = Scene(); seabed(sc, 0.9); town(sc, 1.0, tombs=False); surface(sc, T, 1.4); bubbles(sc, T)
    depth_gauge(sc, 3.4, 1.8, 1.4, 1.0)
    e = ease(u)
    cams = [orbit([0, 0.2, 0.3], lerp(6.5, 4.6, e), 0.5 + 0.35 * u, lerp(0.9, 0.45, e)),
            orbit([0, 0.2, 0.3], 4.6, 1.4 + 0.3 * u, 0.4)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


# contour très stylisé du Péloponnèse (trois « doigts » au sud)
_PELO = np.array([[-2.6, 2.4], [-1.2, 2.9], [0.6, 2.6], [1.9, 2.2], [2.5, 1.3], [2.0, 0.6], [2.4, -0.2], [1.8, -0.6],
                  [1.3, -1.6], [1.0, -2.6], [0.6, -1.4], [0.2, -1.0], [-0.1, -2.4], [-0.5, -1.0], [-1.1, -1.0],
                  [-1.4, -2.3], [-1.9, -0.8], [-2.7, -0.3], [-2.9, 0.8], [-2.8, 1.8]])


def sh_map_greece(img, u, t, v, T):
    sc = Scene()
    P = np.stack([_PELO[:, 0], np.zeros(len(_PELO)), -_PELO[:, 1]], 1)
    sc.add(P, GOLD, 3, closed=True)
    sc.add(P * 1.04 + [0, -0.02, 0], GOLD * 0.35, 1, closed=True)
    sc.grid_plane(4.5, 18, -0.05, SEA * 0.18)
    tgt = np.array([1.15, 0.0, 2.35])  # pointe sud-est (Laconie)
    for k in range(3):
        r = 0.15 + ((T * 0.6 + k / 3) % 1) * 0.7
        sc.circle(tgt, r, AMBER * (1 - (r - 0.15) / 0.7), 2, n=40)
    sc.seg(tgt, tgt + [0, 1.0, 0], WHITE, 2)
    sc.circle(tgt + [0, 1.0, 0], 0.07, WHITE, 2, n=16, axis="z")
    e = ease(u)
    c = lerp(np.array([0, 0, 0.3]), tgt, e)
    cam = look_at(*orbit(c, lerp(8.5, 4.0, e), 0.2 + 0.25 * u, lerp(1.2, 0.85, e)))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 16))


def sh_walls_seen(img, u, t, v, T):
    sc = Scene(); seabed(sc, 0.8); surface(sc, T, 1.4, 1.2)
    for B in _BLD[4:9]:
        building(sc, *B, b=0.9)
    cam = look_at([lerp(-1.5, 0.5, ease(u)), 3.3, 3.2], [0, 0, 0.2])
    draw(img, sc, cam, fade=(2, 12))


def sh_rediscover(img, u, t, v, T):
    sc = Scene(); seabed(sc, 0.8); surface(sc, T, 1.4, 0.8); bubbles(sc, T, 0.8)
    k = int(3 + 9 * ease(min(1, u * 1.4)))
    for B in _BLD[:k]:
        building(sc, *B, b=1.0)
    # faisceau de lampe de plongée
    o = np.array([lerp(-2.5, 1.0, ease(u)), 1.0, 2.2])
    for a in np.linspace(-0.3, 0.3, 7):
        sc.seg(o, o + [math.sin(a) * 1.2, -1.0, -1.1], WHITE * 0.35, 1)
    sc.circle(o, 0.08, WHITE, 2, n=12, axis="z")
    cam = look_at(*orbit([0, 0.1, 0.4], lerp(5.5, 4.6, u), -0.5 + 0.4 * u, 0.55))
    draw(img, sc, cam, fade=(2, 12))


def sh_tape_survey(img, u, t, v, T):
    sc = Scene(); seabed(sc, 0.7); surface(sc, T, 1.4, 0.6)
    for B in _BLD[3:10]:
        building(sc, *B, b=0.85)
    k = ease(min(1, u * 1.3))
    # rubans de mesure tendus, avec graduations
    for j, z in enumerate((-0.6, 0.6, 1.9)):
        L = 6.0 * min(1, max(0, k * 1.4 - j * 0.2))
        if L <= 0: continue
        sc.seg([-3, 0.22, z], [-3 + L, 0.22, z], AMBER, 2)
        for m in range(int(L / 0.25)):
            sc.seg([-3 + m * 0.25, 0.22, z], [-3 + m * 0.25, 0.22 + (0.08 if m % 4 == 0 else 0.04), z], AMBER * 0.8, 1)
    # tuba à la surface
    sx = lerp(-2.2, 1.8, k)
    sc.add([[sx, 1.4, 0.9], [sx, 1.9, 0.9], [sx + 0.18, 2.0, 0.9]], WHITE, 3)
    cams = [orbit([0, 0.3, 0.6], 5.2, 0.4 + 0.3 * u, 0.6), orbit([0, 0.3, 0.6], 4.6, -0.6 + 0.3 * u, 0.85)]
    cam = look_at(*cams[v % 2]); draw(img, sc, cam, fade=(2, 12))


def sh_town_plan(img, u, t, v, T):
    sc = Scene()
    n = int(1 + 14 * ease(min(1, u * 1.6)))
    town(sc, 1.0, n=n, tombs=False)
    nt = int(37 * ease(min(1, max(0, u * 1.8 - 0.6))))
    for x, z, a in _TOMBS[:nt]:
        tomb(sc, x, z, a, 1.0)
    sc.grid_plane(4.0, 16, -0.02, SEA * 0.12)
    cam = look_at(*orbit([0, 0, -0.4], lerp(6.6, 5.8, u), 0.15 + 0.2 * u, 1.15))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 16))


def sh_silence(img, u, t, v, T):
    sc = Scene(); seabed(sc, 0.6); surface(sc, T, 1.4, 0.7); bubbles(sc, T * 0.5, 0.5, 12)
    building(sc, *_BLD[6], b=0.8)
    # sable qui tombe lentement
    for k in range(40):
        x, z = math.sin(k * 5.3) * 2.0, math.cos(k * 2.9) * 2.0
        y = 1.4 - ((T * 0.08 + k * 0.031) % 1.4)
        sc.seg([x, y, z], [x, y - 0.04, z], SAND * 2.2, 1)
    c = np.array(_BLD[6][:2])
    cam = look_at(*orbit([c[0], 0.1, c[1]], lerp(3.2, 2.6, u), 0.8 + 0.15 * u, 0.4))
    draw(img, sc, cam, fade=(1, 8))


def sh_sonar_scan(img, u, t, v, T):
    sc = Scene(); seabed(sc, 0.6); surface(sc, T, 1.4, 0.6)
    bx = lerp(-3.0, 3.0, u)
    # bateau
    hull = [[bx - 0.5, 1.45, 0.3], [bx + 0.5, 1.45, 0.3], [bx + 0.65, 1.62, 0.3], [bx - 0.6, 1.62, 0.3]]
    sc.add(hull, WHITE, 2, closed=True); sc.add([[p[0], p[1], -0.3] for p in hull], WHITE * 0.8, 2, closed=True)
    for p in hull: sc.seg(p, [p[0], p[1], -0.3], WHITE * 0.6, 1)
    sc.box([bx, 1.78, 0], [0.4, 0.3, 0.4], WHITE * 0.8, 1)
    # éventail du sonar
    for a in np.linspace(-0.55, 0.55, 9):
        sc.seg([bx, 1.42, 0], [bx + 0.15 * math.sin(T * 3), 0.0, 1.45 * math.tan(a)], SEA * 0.8, 1)
    sc.seg([bx, 0.01, -1.6], [bx, 0.01, 1.6], WHITE, 3)
    # les bâtiments apparaissent après le passage : relevé numérique
    for B in _BLD:
        if B[0] < bx:
            building(sc, *B, b=1.1, col=GOLD)
        else:
            building(sc, *B, b=0.18, col=SEA)
    cams = [orbit([0, 0.4, 0.3], 5.4, 0.55 + 0.2 * u, 0.55), orbit([0, 0.4, 0.3], 4.8, -0.5 + 0.2 * u, 0.7)]
    cam = look_at(*cams[v % 2]); draw(img, sc, cam, fade=(2, 14))


def pithos(sc, c, s=1.0, b=1.0, rot=0.0, col=None):
    col = GOLD if col is None else col
    c = np.asarray(c, float)
    prof = [(0.18, 0.0), (0.42, 0.25), (0.55, 0.65), (0.52, 1.05), (0.36, 1.35), (0.22, 1.5), (0.26, 1.6)]
    rings = []
    for r, y in prof:
        th = np.linspace(0, 2 * math.pi, 28) + rot
        R = np.stack([c[0] + s * r * np.cos(th), c[1] + np.full(28, s * y), c[2] + s * r * np.sin(th)], 1)
        sc.add(R, col * b, 2, closed=True); rings.append(R)
    for m in range(0, 28, 3):
        sc.add([R[m] for R in rings], col * b * 0.6, 1)


def sh_pottery(img, u, t, v, T):
    sc = Scene()
    pithos(sc, [0, -0.2, 0], 1.6, 1.0, T * 0.3)
    # frise chronologique : 3000 av. J.-C. -> 1100 av. J.-C., recul de 1 200 ans
    k = ease(min(1, max(0, u * 1.6 - 0.25)))
    y, z = -0.55, 1.1
    sc.seg([-1.6, y, z], [1.6, y, z], WHITE * 0.7, 2)
    for j in range(9):
        x = -1.6 + 3.2 * j / 8
        sc.seg([x, y - 0.05, z], [x, y + 0.05, z], WHITE * 0.7, 1)
    x0 = lerp(0.2, -1.4, k)
    sc.seg([x0, y - 0.2, z], [x0, y + 0.2, z], AMBER, 4)
    sc.seg([x0, y, z], [0.2, y, z], AMBER, 4)
    cams = [orbit([0, 0.9, 0.3], lerp(5.6, 4.8, u), 0.2 * math.sin(u * 2), 0.18),
            orbit([0, 1.0, 0.3], 4.2, 0.5 + 0.2 * u, 0.4)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 12))


def sh_megaron(img, u, t, v, T):
    sc = Scene(); seabed(sc, 0.6, 3.5)
    L, Wd, h = 3.2, 1.3, 0.5 * ease(min(1, u * 1.5))
    for y, cc in ((0, GOLD * 0.7), (h, GOLD)):
        sc.add([[-Wd / 2, y, -L / 2], [Wd / 2, y, -L / 2], [Wd / 2, y, L / 2], [-Wd / 2, y, L / 2]], cc, 2, closed=True)
    for sx in (-1, 1):
        for sz in (-1, 1):
            sc.seg([sx * Wd / 2, 0, sz * L / 2], [sx * Wd / 2, h, sz * L / 2], GOLD, 2)
    for zz in (-0.4, 0.6):  # cloisons : porche, vestibule, salle
        sc.seg([-Wd / 2, h, zz], [Wd / 2, h, zz], GOLD * 0.9, 2)
    sc.circle([0, 0.02, -0.9], 0.35, AMBER, 2, n=32)   # foyer central
    for sx in (-0.25, 0.25):  # colonnes du porche
        sc.seg([sx, 0, 1.45], [sx, h * 1.4, 1.45], WHITE, 2)
    cam = look_at(*orbit([0, 0.1, 0], lerp(5.4, 4.2, ease(u)), 0.7 + 0.35 * u, 0.75))
    draw(img, sc, cam, fade=(2, 10))


def sh_crypt(img, u, t, v, T):
    sc = Scene()
    s = 1.6
    sc.box([0, 0.8, 0], [2 * s, 1.6, 2 * s], GOLD * 0.8, 2)
    sc.grid_plane(s, 8, 0.0, GOLD * 0.25)
    for x in (-0.55, 0.55):
        for z in (-0.55, 0.55):
            sc.box([x, 0.8, z], [0.22, 1.6, 0.22], WHITE, 2)
            sc.box([x, 1.52, z], [0.36, 0.12, 0.36], AMBER, 2)
    # lumière qui balaie
    a = T * 0.8
    sc.seg([0, 1.6, 0], [1.4 * math.cos(a), 0.0, 1.4 * math.sin(a)], AMBER * 0.5, 1)
    cam = look_at(*orbit([0, 0.8, 0], lerp(3.6, 2.9, ease(u)), 0.4 + 0.5 * u, 0.25))
    draw(img, sc, cam, fade=(1, 8))


def sh_town_full(img, u, t, v, T):
    sc = Scene(); seabed(sc, 0.6); town(sc, 1.0); surface(sc, T, 1.4, 0.5)
    cams = [orbit([0, 0, -0.3], lerp(5.2, 4.3, ease(u)), -0.9 + 0.8 * u, 0.75),
            orbit([0, 0, -0.3], 4.6, 2.2 + 0.4 * u, 0.6)]
    cam = look_at(*cams[v % 2]); stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 14))


def sh_frozen(img, u, t, v, T):
    sc = Scene(); seabed(sc, 0.6); town(sc, 0.9, tombs=False); surface(sc, T * 0.1, 1.4, 0.8)
    # horloge figée
    c = np.array([0, 2.4, 0])
    sc.circle(c, 0.5, WHITE, 2, n=48, axis="z")
    for k in range(12):
        a = 2 * math.pi * k / 12
        sc.seg(c + [0.42 * math.cos(a), 0.42 * math.sin(a), 0], c + [0.5 * math.cos(a), 0.5 * math.sin(a), 0], WHITE, 1)
    sc.seg(c, c + [0.0, 0.38, 0], AMBER, 3); sc.seg(c, c + [0.25, -0.1, 0], AMBER, 3)
    cam = look_at(*orbit([0, 1.1, 0], lerp(5.6, 5.0, u), 0.15 * math.sin(u * 3), 0.35))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 14))


def sh_sink(img, u, t, v, T):
    sc = Scene()
    e = ease(u)
    shake = 0.04 * math.sin(T * 40) * (1 if 0.3 < u < 0.55 else 0)
    drop = -lerp(0, 0.9, ease(min(1, max(0, (u - 0.3) / 0.3))))
    g = Scene(); town(g, 1.0, tombs=False); seabed(g, 0.7, 3.8)
    S, C, Wd = g.arrays()
    S = S + np.array([shake, drop, 0])
    sc.segs.append(S); sc.cols.append(C); sc.wid.append(Wd)
    sea_y = lerp(-0.3, 0.9, e)
    surface(sc, T, sea_y, 1.1, 4.5, 12)
    depth_gauge(sc, 3.6, 2.0, 1.2, 1.0, 1.0)
    cam = look_at(*orbit([0, 0.0, 0], 5.6, 0.7 + 0.2 * u, 0.38))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


def sh_final(img, u, t, v, T):
    sc = Scene(); seabed(sc, 0.8); surface(sc, T, 1.4, 0.8); bubbles(sc, T, 0.6)
    streets(sc, 0.6)
    for k, B in enumerate(_BLD):
        if B[0] < 0:   # moitié cartographiée
            building(sc, *B, b=1.1)
        else:          # moitié sous le sable
            building(sc, *B, b=0.18, col=SAND * 3, ruin=0.3)
    # dunes de sable sur la moitié droite
    for j in range(10):
        z = -2.6 + 0.55 * j
        xs = np.linspace(0, 3.6, 40)
        sc.add(np.stack([xs, 0.12 + 0.08 * np.sin(xs * 3 + j), np.full_like(xs, z)], 1), SAND * 2.2, 1)
    sc.seg([0, 0, -3], [0, 0, 3], AMBER, 2)
    cam = look_at(*orbit([0, 0.3, 0], lerp(4.4, 6.2, ease(u)), 0.2 + 0.3 * u, lerp(0.5, 0.8, u)))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))
