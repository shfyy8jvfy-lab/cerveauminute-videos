# Plans propres à l'épisode 21 : les moaï qui « marchaient » (Rapa Nui)
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM...)

STONE = np.array([0.45, 0.62, 0.85])    # BGR : tuf volcanique clair
CYAN = np.array([1.00, 0.85, 0.30])
SEA = np.array([0.75, 0.45, 0.15])
RED = np.array([0.25, 0.25, 1.00])
GRASS = np.array([0.30, 0.55, 0.35])
R21 = np.random.default_rng(21)
RJ = R21.uniform(0, 1, (3000, 6))

# profil du moaï : (y, demi-largeur, demi-profondeur), hauteur 1
PROF = [(0.00, 0.20, 0.13), (0.15, 0.21, 0.14), (0.35, 0.20, 0.135), (0.47, 0.175, 0.12),
        (0.52, 0.15, 0.125), (0.60, 0.155, 0.13), (0.75, 0.16, 0.13), (0.88, 0.165, 0.14), (1.00, 0.15, 0.11)]


def _sect(y, w, d, n=20, dshape=False):
    th = np.linspace(0, 2 * math.pi, n, endpoint=False)
    c, s = np.cos(th), np.sin(th)
    x = w * np.sign(c) * np.abs(c) ** 0.6
    z = d * np.sign(s) * np.abs(s) ** 0.6
    if dshape:  # dos plat, avant arrondi
        z = np.where(s < 0, -d * 0.9, d * s)
        x = w * np.sign(c) * np.abs(c) ** 0.7
    return np.stack([x, np.full(n, y), z], 1)


def moai_polys(eyes=False, prog=1.0):
    """Liste de (points locaux, facteur de couleur, épaisseur)."""
    P = []
    nl = max(2, int(len(PROF) * prog + 0.999))
    prof = PROF[:nl]
    secs = [_sect(y, w, d, dshape=(k == 0)) for k, (y, w, d) in enumerate(prof)]
    for k, s in enumerate(secs):
        P.append((np.vstack([s, s[:1]]), 0.8 if k in (0, len(secs) - 1) else 0.5, 2 if k in (0, len(secs) - 1) else 1))
    for j in range(0, 20, 2):  # méridiens
        P.append((np.array([s[j] for s in secs]), 0.45, 1))
    if prog < 0.999:
        return P
    # visage (face vers +z)
    P.append((np.array([[-0.15, 0.87, 0.145], [0.15, 0.87, 0.145]]), 1.0, 3))                         # arcade
    P.append((np.array([[0.0, 0.86, 0.15], [-0.05, 0.69, 0.2], [0.05, 0.69, 0.2], [0.0, 0.86, 0.15]]), 1.0, 2))  # nez
    P.append((np.array([[-0.07, 0.69, 0.16], [0.07, 0.69, 0.16]]), 0.9, 2))                            # narines
    P.append((np.array([[-0.08, 0.62, 0.15], [0.0, 0.605, 0.155], [0.08, 0.62, 0.15]]), 1.0, 2))      # lèvres
    P.append((np.array([[-0.10, 0.545, 0.14], [0.0, 0.52, 0.16], [0.10, 0.545, 0.14]]), 0.8, 2))      # menton
    for sx in (-1, 1):  # oreilles allongées
        P.append((np.array([[sx * 0.16, 0.86, 0.02], [sx * 0.175, 0.86, -0.02], [sx * 0.175, 0.64, -0.03],
                            [sx * 0.16, 0.64, 0.02], [sx * 0.16, 0.86, 0.02]]), 0.9, 2))
        # bras et mains vers le ventre
        P.append((np.array([[sx * 0.2, 0.46, 0.0], [sx * 0.205, 0.3, 0.06], [sx * 0.18, 0.2, 0.12],
                            [sx * 0.06, 0.18, 0.14]]), 0.8, 2))
        if eyes:
            th = np.linspace(0, 2 * math.pi, 14)
            P.append((np.stack([sx * 0.075 + 0.04 * np.cos(th), 0.81 + 0.022 * np.sin(th), np.full(14, 0.15)], 1), 1.6, 2))
            P.append((np.stack([sx * 0.075 + 0.012 * np.cos(th), 0.81 + 0.012 * np.sin(th), np.full(14, 0.152)], 1), 1.2, 2))
    return P


def _rx(a):
    c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def _ry(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def _rz(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def moai_tf(p, pos, s, yaw=0.0, lean=0.0, roll=0.0):
    p = p * s
    p = p @ _rx(lean).T                       # lean > 0 : penche vers l'avant (+z)
    if abs(roll) > 1e-6:                      # bascule latérale sur un bord de la base
        x0 = math.copysign(0.2 * s, roll)
        q = p - [x0, 0, 0]; q = q @ _rz(-roll).T; p = q + [x0, 0, 0]
    p = p @ _ry(yaw).T
    return p + np.asarray(pos, float)


def moai(sc, pos=(0, 0, 0), s=1.0, yaw=0.0, lean=0.0, roll=0.0, col=STONE, eyes=False, prog=1.0, b=1.0):
    for pts, f, w in moai_polys(eyes, prog):
        sc.add(moai_tf(pts, pos, s, yaw, lean, roll), np.clip(col * f * b, 0, 1.3), w)


def head_top(pos, s, yaw=0.0, lean=0.0, roll=0.0):
    return moai_tf(np.array([[0, 0.93, 0.0]]), pos, s, yaw, lean, roll)[0]


def person(sc, p, h=0.17, col=WHITE, w=2):
    p = np.asarray(p, float)
    sc.circle(p + [0, h * 0.88, 0], h * 0.12, col, w, n=10, axis="z")
    sc.seg(p + [0, h * 0.76, 0], p + [0, h * 0.4, 0], col, w)
    sc.seg(p + [0, h * 0.4, 0], p + [-h * 0.15, 0, 0], col, w); sc.seg(p + [0, h * 0.4, 0], p + [h * 0.15, 0, 0], col, w)
    sc.seg(p + [0, h * 0.68, 0], p + [-h * 0.2, h * 0.5, 0], col, w); sc.seg(p + [0, h * 0.68, 0], p + [h * 0.2, h * 0.5, 0], col, w)


def walk_state(ph, step=0.32, s=1.0):
    """ph = phase (radians). Renvoie (dz, roll, yaw)."""
    roll = 0.13 * math.sin(ph)
    yaw = 0.22 * math.sin(ph)
    dz = step * s * ph / math.pi
    return dz, roll, yaw


def ground(sc, size=6, n=24, b=1.0, c=(0, 0)):
    sc.grid_plane(size, n, 0, GRASS * 0.25 * b, c)


def road_strip(sc, z0, z1, x=0.0, wd=0.45, b=1.0, n=30):
    for sx in (-1, 1):
        sc.seg([x + sx * wd, 0.01, z0], [x + sx * wd, 0.01, z1], STONE * 0.5 * b, 2)
    for k in range(n):
        z = z0 + (z1 - z0) * k / n
        sc.seg([x - wd, 0.01, z], [x + wd, 0.01, z], STONE * 0.18 * b, 1)


def rope_team(sc, anchor, ends, crew=3, col=AMBER):
    for e in ends:
        e = np.asarray(e, float)
        sc.seg(anchor, e + [0, 0.12, 0], col, 2)
        d = e - anchor; d[1] = 0; d /= np.linalg.norm(d) + 1e-9
        for k in range(crew):
            person(sc, e + d * 0.18 * k, 0.17, WHITE * 0.9, 1)


def walking_moai(sc, T, z_start=-1.5, s=1.0, ropes=True, crew=3, speed=2.2, lean=0.08, eyes=False, zmax=None):
    ph = T * speed
    dz, roll, yaw = walk_state(ph, 0.32, s)
    if zmax is not None: dz = min(dz, zmax)
    pos = [0, 0, z_start + dz]
    moai(sc, pos, s, yaw, lean, roll, eyes=eyes)
    if ropes:
        a = head_top(pos, s, yaw, lean, roll)
        z = pos[2]
        rope_team(sc, a, [[-1.3 * s, 0, z + 0.4 * s], [1.3 * s, 0, z + 0.4 * s]], crew)
        rope_team(sc, a, [[0, 0, z - 1.4 * s]], crew)
    return pos


# ---------------------------------------------------------------- plans
def sh_hook_walk(img, u, t, v, T):
    sc = Scene(); ground(sc, 7, 28, 0.8)
    road_strip(sc, -6, 6, 0, 0.55)
    pos = walking_moai(sc, t, -1.2, 2.2, ropes=False, speed=2.0)
    for k in range(1, 4):   # traces de pas
        sc.add(_sect(0.0, 0.2 * 2.2, 0.13 * 2.2, dshape=True) + [0, 0.01, pos[2] - 0.75 * k], STONE * (0.4 / k), 1, closed=True)
    cam = look_at(*orbit([0, 1.2, pos[2]], lerp(4.6, 3.6, ease(u)), 0.55 - 0.35 * u, lerp(0.12, 0.2, u)))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 18))


ISLAND = np.array([[-2.2, 1.1], [-1.0, 0.6], [0.4, 0.35], [1.6, -0.2], [2.2, -1.0], [1.8, -1.35],
                   [0.6, -0.9], [-0.6, -0.5], [-1.6, -0.6], [-2.5, 0.4]])


def island(sc, s=1.0, b=1.0, c=(0, 0)):
    P = np.array([[c[0] + s * x, 0.02, c[1] + s * z] for x, z in ISLAND])
    sc.add(P, STONE * b, 3, closed=True)
    for (x, z), h in (((-2.2, 0.7), 0.35), ((1.9, -1.0), 0.4), ((0.2, 0.0), 0.25)):
        cc = np.array([c[0] + s * x, 0, c[1] + s * z])
        sc.circle(cc, 0.3 * s, STONE * 0.7 * b, 2, n=24)
        sc.circle(cc + [0, h * s, 0], 0.1 * s, STONE * 0.8 * b, 2, n=16)
        for k in range(8):
            a = k * math.pi / 4
            sc.seg(cc + [0.3 * s * math.cos(a), 0, 0.3 * s * math.sin(a)], cc + [0.1 * s * math.cos(a), h * s, 0.1 * s * math.sin(a)], STONE * 0.4 * b, 1)


def sh_island(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(14, 40, 0, SEA * 0.35, (6, 0))
    island(sc, 1.0)
    k = ease(min(1, u * 1.4))
    x1 = 2.5 + 14 * k
    for j in range(int(30 * k)):
        x = 2.5 + j * 0.5
        sc.seg([x, 0.05, -0.3], [x + 0.25, 0.05, -0.3], CYAN, 2)
    # côte du Chili au loin
    zs = np.linspace(-8, 8, 30)
    sc.add(np.stack([17 + 0.5 * np.sin(zs * 0.7), np.full(30, 0.02), zs], 1), STONE * 0.7, 2)
    p = np.array([0.0, 0, 0]); pul = 0.5 + 0.5 * math.sin(T * 4)
    sc.circle(p, 0.5 + 0.15 * pul, CYAN, 2, n=32)
    tgt = lerp([0, 0, 0], [3.5, 0, 0], ease(u))
    cam = look_at(*orbit(tgt, lerp(5.5, 8.5, ease(u)), -1.5708 + 0.25, lerp(0.75, 0.5, u)))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(3, 30))


def sh_count1000(img, u, t, v, T):
    sc = Scene(); ground(sc, 9, 30, 0.5)
    n = int(12 + 88 * ease(u))
    for i in range(n):
        x = ((i % 10) - 4.5) * 0.9 + (RJ[i, 0] - 0.5) * 0.3
        z = -(i // 10) * 0.9 + 2.0
        moai(sc, [x, 0, z], 0.65 + 0.25 * RJ[i, 1], (RJ[i, 2] - 0.5) * 0.4, b=0.9)
    cam = look_at(*orbit([0, 0.5, -1.5], lerp(4.5, 10.5, ease(u)), 0.3, lerp(0.25, 0.55, ease(u))))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 18))


def sh_paro(img, u, t, v, T):
    sc = Scene(); ground(sc, 5, 20, 0.7)
    # ahu
    sc.box([0, 0.15, 0], [4.0, 0.3, 1.6], STONE * 0.6, 2, grid=4)
    moai(sc, [0, 0.3, 0], 5.0, b=1.0)
    person(sc, [1.8, 0.3, 0.9], 0.87, WHITE, 2)
    k = ease(min(1, u * 1.5))
    X = -2.2
    sc.seg([X, 0.3, 0.6], [X, 0.3 + 5.0 * k, 0.6], CYAN, 3)
    for j in range(11):
        y = 0.3 + 5.0 * j / 10
        if y <= 0.3 + 5.0 * k: sc.seg([X - 0.12, y, 0.6], [X + 0.12, y, 0.6], CYAN * 0.8, 1)
    cam = look_at(*orbit([0, lerp(1.2, 2.8, ease(u)), 0], lerp(9.5, 11.0, ease(u)), 0.35 - 0.25 * u, lerp(0.05, 0.12, u)))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(4, 22))


def sh_quarry(img, u, t, v, T):
    sc = Scene(); ground(sc, 9, 30, 0.5)
    # cratère de Rano Raraku
    c = np.array([-3.5, 0, -2.5])
    for k, (r, y) in enumerate(((2.0, 0.0), (1.6, 0.8), (1.3, 1.0), (1.0, 0.6))):
        sc.circle(c + [0, y, 0], r, STONE * (0.6 - 0.08 * k), 2, n=40)
    for i in range(7):  # statues inachevées couchées dans la pente
        a = -0.4 + i * 0.35
        p = c + [2.0 * math.cos(a), 0.3, 2.0 * math.sin(a)]
        moai(sc, p, 0.7, a + math.pi / 2, math.pi / 2 - 0.3, b=0.6)
    # chemin pointillé vers une plateforme lointaine
    end = np.array([4.0, 0, 3.0]); st = c + [1.8, 0, 1.2]
    kk = ease(min(1, u * 1.3))
    for j in range(int(26 * kk)):
        a0, a1 = j / 26, (j + 0.5) / 26
        sc.seg(lerp(st, end, a0) + [0, 0.03, 0], lerp(st, end, a1) + [0, 0.03, 0], CYAN, 2)
    sc.box(end + [0, 0.1, 0], [1.8, 0.2, 0.7], STONE * 0.7, 2)
    for k in range(3):
        moai(sc, end + [(k - 1) * 0.55, 0.2, 0], 0.8, -0.6)
    cam = look_at(*orbit([0, 0, 0.2], lerp(9.5, 8.5, ease(u)), 0.5 + 0.3 * u, 0.8))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(3, 26))


def sh_legend(img, u, t, v, T):
    sc = Scene(); ground(sc, 7, 28, 0.7)
    road_strip(sc, -6, 6, 0, 0.5, 0.8)
    ph = t * 1.8
    dz, roll, yaw = walk_state(ph, 0.32, 1.4)
    for k in range(4, 0, -1):  # échos fantômes derrière
        moai(sc, [0, 0, -0.5 + dz - 0.7 * k], 1.4, 0.22 * math.sin(ph - k), 0.08, 0.13 * math.sin(ph - k), col=GOLD, b=0.25 / k)
    moai(sc, [0, 0, -0.5 + dz], 1.4, yaw, 0.08, roll, col=GOLD)
    cam = look_at(*orbit([0, 0.8, -0.5 + dz], 3.4, 0.9 + 0.4 * u, 0.15))
    stars(img, cam, T, 0.8); draw(img, sc, cam, fade=(2, 16))


def sh_mana(img, u, t, v, T):
    sc = Scene(); ground(sc, 5, 20, 0.5)
    moai(sc, [0, 0, 0], 2.2, col=STONE)
    for i in range(70):  # spirale de lumière qui monte
        f = (RJ[i, 0] + T * 0.12) % 1
        a = RJ[i, 1] * 2 * math.pi + T * 0.8 + f * 6
        r = 0.9 + 0.3 * RJ[i, 2]
        p = np.array([r * math.cos(a), f * 2.8, r * math.sin(a)])
        sc.seg(p, p + [0, 0.08, 0], CYAN * (1 - f) * 1.2, 2)
    for k in range(5):  # ancêtres : points lumineux au sol
        a = k * 2 * math.pi / 5 + 0.3
        q = np.array([2.2 * math.cos(a), 0.02, 2.2 * math.sin(a)])
        sc.circle(q, 0.1 + 0.04 * math.sin(T * 3 + k), WHITE, 2, n=12)
        sc.seg(q, [0, 1.0, 0], CYAN * 0.25, 1)
    cam = look_at(*orbit([0, 1.3, 0], lerp(4.6, 4.0, ease(u)), 0.2 + 0.6 * u, 0.25))
    stars(img, cam, T, 0.8); draw(img, sc, cam, fade=(2, 14))


def sh_replica(img, u, t, v, T):
    sc = Scene(); ground(sc, 5, 20, 0.6)
    k = ease(min(1, u * 1.3))
    moai(sc, [0, 0, 0], 3.0, prog=max(0.15, k) if k < 0.999 else 1.0, col=GOLD if k < 0.999 else STONE)
    for j, x in enumerate((-1.3, 1.4)):
        person(sc, [x, 0, 0.8], 0.55, WHITE * 0.9, 2)
    cam = look_at(*orbit([0, 1.4, 0], lerp(5.4, 4.6, ease(u)), -0.5 + 0.5 * u, 0.2))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 16))


def sh_ropes(img, u, t, v, T):
    sc = Scene(); ground(sc, 5, 20, 0.6)
    pos = [0, 0, 0]; s = 2.0
    moai(sc, pos, s, lean=0.08)
    a = head_top(pos, s, 0, 0.08, 0)
    ends = [[-2.4, 0, 0.6], [2.4, 0, 0.6], [0, 0, -2.6]]
    k = ease(min(1, u * 1.4))
    for j, e in enumerate(ends):
        f = min(1, max(0, k * 3 - j))
        if f > 0:
            sc.seg(a, lerp(a, np.asarray(e) + [0, 0.12, 0], f), AMBER, 3)
    cam = look_at(*orbit([0, 1.0, 0], lerp(5.6, 4.8, ease(u)), 0.8 - 0.3 * u, 0.35))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 16))


def sh_rocking(img, u, t, v, T):
    sc = Scene(); ground(sc, 6, 24, 0.6)
    road_strip(sc, -5, 5, 0, 0.6, 0.7)
    pos = walking_moai(sc, t, -1.0, 1.6, ropes=True, crew=6, speed=2.4)
    if v == 0:
        cam = look_at(*orbit([0, 0.9, pos[2]], 4.6, 0.35 + 0.2 * u, 0.32))
    else:
        cam = look_at(*orbit([0, 0.9, pos[2]], 5.2, 1.0 + 0.3 * u, 0.45))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 18))


def sh_hundred(img, u, t, v, T):
    sc = Scene(); ground(sc, 8, 32, 0.5)
    road_strip(sc, -6, 6, 0, 0.45, 0.8, 40)
    for j in range(11):  # bornes tous les 10 m
        z = -5 + j
        sc.seg([0.7, 0, z], [0.7, 0.25 if j % 5 == 0 else 0.12, z], WHITE * 0.7, 2)
    k = ease(u)
    z = -5 + 10 * k
    ph = t * 3.0
    moai(sc, [0, 0, z], 1.8, 0.22 * math.sin(ph), 0.08, 0.13 * math.sin(ph))
    sc.seg([-1.1, 0.02, -5], [-1.1, 0.02, z], CYAN, 3)
    # chronomètre
    c = np.array([0.0, 3.4, -5.5])
    sc.circle(c, 0.6, WHITE * 0.8, 2, n=40, axis="z")
    a = math.pi / 2 - 2 * math.pi * k * (40 / 60)
    sc.seg(c, c + [0.5 * math.cos(a), 0.5 * math.sin(a), 0], CYAN, 3)
    cam = look_at(*orbit([0, 1.2, -1.0], 8.0, 0.12, 0.38))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(3, 22))


def sh_base_d(img, u, t, v, T):
    sc = Scene(); ground(sc, 3, 12, 0.6)
    s = 3.0
    moai(sc, [0, 0, 0], s, lean=0.1, b=0.5)
    D = _sect(0.0, 0.2 * s * 1.15, 0.13 * s * 1.15, 40, dshape=True) + [0, 0.02, 0]
    k = ease(min(1, u * 1.5))
    m = max(2, int(40 * k))
    sc.add(D[:m], CYAN, 4)
    if k > 0.99: sc.seg(D[-1], D[0], CYAN, 4)
    cam = look_at(*orbit([0, 0.6, 0], lerp(5.2, 4.4, ease(u)), 0.6 + 0.5 * u, lerp(0.95, 0.8, u)))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 10))


def sh_lean(img, u, t, v, T):
    sc = Scene(); ground(sc, 3, 12, 0.6)
    s = 3.0; ang = math.radians(lerp(0, 12, ease(min(1, u * 1.4)))[()])
    moai(sc, [0, 0, 0], s, lean=ang)
    sc.seg([0, 0, 0], [0, 3.4, 0], WHITE * 0.6, 2)
    top = [0, 3.4 * math.cos(ang), 3.4 * math.sin(ang)]
    sc.seg([0, 0, 0], top, CYAN, 3)
    arc = [[0, 2.2 * math.cos(a), 2.2 * math.sin(a)] for a in np.linspace(0, ang, 12)]
    if ang > 0.01: sc.add(arc, CYAN, 2)
    cam = look_at(*orbit([0, 1.6, 0.2], 5.0, 1.5708 + 0.15 * math.sin(T * 0.5), 0.1))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(3, 14))


def sh_road(img, u, t, v, T):
    sc = Scene(); ground(sc, 6, 24, 0.5)
    xs = np.linspace(-1, 1, 15)
    prof = np.stack([xs * 1.2, -0.25 * (1 - xs ** 2), np.zeros(15)], 1)
    for k in range(25):
        z = -6 + k * 0.5
        sc.add(prof + [0, 0.0, z], STONE * (0.9 if k == 24 else 0.35), 3 if k == 24 else 1)
    for j in range(0, 15, 2):
        sc.add([[prof[j, 0], prof[j, 1], -6], [prof[j, 0], prof[j, 1], 6]], STONE * 0.3, 1)
    z = 6.05; k = ease(min(1, u * 1.5))
    sc.seg([-1.2, 0.25, z], [-1.2 + 2.4 * k, 0.25, z], CYAN, 3)
    for x in (-1.2, 1.2): sc.seg([x, 0.15, z], [x, 0.35, z], CYAN, 2)
    ph = t * 2.2
    moai(sc, [0, -0.25, 3.0 + 0.1 * t], 1.5, 0.22 * math.sin(ph), 0.08, 0.13 * math.sin(ph), b=0.8)
    cam = look_at(*orbit([0, 0.4, 3.6], lerp(5.0, 4.4, ease(u)), 0.35 - 0.3 * u, 0.3))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 16))


def sh_fallen(img, u, t, v, T):
    sc = Scene()
    # colline : route qui monte puis descend
    zs = np.linspace(-6, 6, 49)
    hy = 1.4 * np.exp(-(zs / 1.6) ** 2)
    for sx in (-0.55, 0.55):
        sc.add(np.stack([np.full(49, sx), hy, zs], 1), STONE * 0.6, 2)
    for k in range(0, 49, 2):
        sc.seg([-0.55, hy[k], zs[k]], [0.55, hy[k], zs[k]], STONE * 0.2, 1)
    for x in (-3, -2, 2, 3):
        sc.add(np.stack([np.full(49, x), hy * 0.8, zs], 1), GRASS * 0.3, 1)
    # carrière à gauche (z<0), sens de marche +z : montée puis descente
    def at(z):
        i = int((z + 6) / 12 * 48); return hy[i], math.atan2(hy[min(48, i + 1)] - hy[max(0, i - 1)], zs[1] - zs[0]) * 0.5
    y1, sl1 = at(-2.2); y2, sl2 = at(2.2)
    # montée : couché sur le dos (face vers le ciel), tête vers +z
    moai(sc, [0, y1 + 0.16, -2.6], 1.1, 0, -math.pi / 2 + 0.25, col=STONE)
    # descente : face contre terre
    moai(sc, [0, y2 + 0.16, 1.5], 1.1, 0, math.pi / 2 + 0.25, col=GOLD)
    for z, col in ((-2.0, CYAN), (2.0, RED)):
        y = at(z)[0]
        sc.seg([1.0, y + 1.3, z - 0.5 * np.sign(z)], [1.0, y + 1.3, z + 0.5 * np.sign(z)], col, 3)
    zt = lerp(-2.4, 1.7, ease(min(1, max(0, (u - 0.15) / 0.6))))[()]
    cam = look_at(*orbit([0, 0.9, zt], 3.8, 1.25 - 0.15 * u, 0.35))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(3, 20))


def sh_eyes(img, u, t, v, T):
    sc = Scene()
    on = u > 0.55
    moai(sc, [0, -2.2, 0], 3.0, eyes=on, col=STONE)
    if on:
        p = 0.5 + 0.5 * math.sin(T * 5)
        for sx in (-1, 1):
            sc.circle([sx * 0.075 * 3, -2.2 + 0.81 * 3, 0.46], 0.16 + 0.03 * p, CYAN * 0.6, 1, n=20, axis="z")
    cam = look_at(*orbit([0, 0.2, 0.2], lerp(3.2, 2.5, ease(u)), 0.35 * math.sin(T * 0.4), 0.05))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 8))


def sh_study(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(8, 30, 0, SEA * 0.3)
    island(sc, 1.3, 0.8)
    q = np.array([-2.2 * 2.2 * 0.75, 0, 0.7 * 2.2 * 0.8])  # carrière (approx)
    q = np.array([1.9 * 2.2, 0, -1.0 * 2.2]) * 0.0 + np.array([0.3, 0, 0.2])
    k = ease(min(1, u * 1.3))
    roads = [np.array([q, q + [(RJ[1000 + r, 0] - 0.5) * 4.5, 0, (RJ[1000 + r, 1] - 0.5) * 2.4]]) for r in range(6)]
    for r in roads:
        sc.seg(r[0] + [0, 0.03, 0], lerp(r[0], r[1], k) + [0, 0.03, 0], STONE * 0.8, 2)
    n = int(300 * k)
    for i in range(n):  # points = moaï recensés
        r = roads[i % 6]; f = RJ[1200 + i, 0]
        p = lerp(r[0], r[1], f * k) + [(RJ[1200 + i, 1] - 0.5) * 0.5, 0.04, (RJ[1200 + i, 2] - 0.5) * 0.5]
        sc.circle(p, 0.04, CYAN if i % 15 == 0 else GOLD * 0.8, 1, n=6)
    cam = look_at(*orbit([0, 0, 0], lerp(6.5, 5.5, ease(u)), 1.5708 + 0.3 * u, 1.0))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(3, 24))


def sh_final(img, u, t, v, T):
    sc = Scene(); ground(sc, 8, 32, 0.4)
    sc.box([0, 0.15, 0], [5.4, 0.3, 1.2], STONE * 0.5, 2, grid=6)
    for k in range(5):
        x = (k - 2) * 1.0
        if k == 2:
            ph = max(0, u - 0.6) * 8
            moai(sc, [x, 0.3, 0], 1.6, 0.15 * math.sin(ph), 0.0, 0.06 * math.sin(ph) * min(1, ph), eyes=True, col=GOLD)
        else:
            moai(sc, [x, 0.3, 0], 1.4 + 0.25 * RJ[k, 0], eyes=True, b=0.8)
    cam = look_at(*orbit([0, 1.4, 0], lerp(3.6, 6.5, ease(u)), 0.55 - 0.2 * u, lerp(0.05, 0.2, u)))
    stars(img, cam, T, 1.2, spin=T * 0.02); draw(img, sc, cam, fade=(3, 20))
