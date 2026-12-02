# Plans propres à l'épisode 25 : le Grand Trou Bleu du Belize
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM...)

CYAN = np.array([1.00, 0.80, 0.35])     # BGR : bleu lagon
DEEP = np.array([0.75, 0.40, 0.12])     # bleu profond
TEAL = np.array([0.80, 0.85, 0.30])
TOX = np.array([0.35, 0.85, 0.55])      # vert soufré (sulfure d'hydrogène)
ROCK = GOLD * 0.55
R25 = np.random.default_rng(25)
SNOW = R25.uniform(-1, 1, (260, 3))     # neige marine
SH = R25.uniform(0, 1, (120, 4))        # coquillages du fond
STL = R25.uniform(0, 1, (40, 4))        # stalactites

HR = 1.5      # rayon du trou (≈ 150 m)
HD = 1.6      # profondeur (≈ 125 m, exagérée)
LEDGES = [21 / 125, 49 / 125, 91 / 125]


def prof(f):
    """rayon de la paroi à la fraction de profondeur f (0 = surface, 1 = fond)."""
    r = HR * (1 - 0.28 * f)
    for l in LEDGES:
        if f > l: r -= 0.09
    return r


def hole(sc, b=1.0, col=None, n_ring=14, n_mer=36, arc=(0, 2 * math.pi), wcut=None):
    """parois du trou : anneaux + méridiens avec les corniches en escalier."""
    col = GOLD if col is None else col
    a0, a1 = arc
    fs = sorted(set([k / n_ring for k in range(n_ring + 1)] + LEDGES + [l + 1e-3 for l in LEDGES]))
    for f in fs:
        y = -HD * f
        th = np.linspace(a0, a1, 64)
        r = prof(f)
        P = np.stack([r * np.cos(th), np.full_like(th, y), r * np.sin(th)], 1)
        led = any(abs(f - l) < 2e-3 for l in LEDGES)
        sc.add(P, (WHITE * 0.8 if led else col * (0.75 - 0.4 * f)) * b, 2 if led else 1, closed=(a1 - a0 > 6.2))
        if led:  # rebord de la corniche
            P2 = np.stack([(r - 0.09) * np.cos(th), np.full_like(th, y), (r - 0.09) * np.sin(th)], 1)
            sc.add(P2, col * 0.5 * b, 1, closed=(a1 - a0 > 6.2))
    for j in range(n_mer + 1):
        a = a0 + (a1 - a0) * j / n_mer
        if a1 - a0 > 6.2 and j == n_mer: break
        P = []
        for f in fs:
            r = prof(f); P.append([r * math.cos(a), -HD * f, r * math.sin(a)])
        sc.add(P, col * 0.45 * b, 1)
    # fond
    rf = prof(1.0)
    sc.circle([0, -HD, 0], rf, col * 0.6 * b, 1, n=48)
    for x in np.linspace(-rf, rf, 9)[1:-1]:
        h = math.sqrt(max(rf * rf - x * x, 0))
        sc.seg([x, -HD, -h], [x, -HD, h], col * 0.22 * b, 1)


def reef(sc, b=1.0, w=0.55):
    """anneau de récif autour du trou (bosses irrégulières) + plateau d'eau peu profonde."""
    for k in range(4):
        r = HR + 0.05 + w * k / 3
        th = np.linspace(0, 2 * math.pi, 120)
        rr = r + 0.04 * np.sin(th * (9 + k) + k) + 0.03 * np.sin(th * 23)
        P = np.stack([rr * np.cos(th), 0.03 * np.sin(th * 17 + k), rr * np.sin(th)], 1)
        sc.add(P, (TEAL if k else GOLD) * b * (0.9 - 0.18 * k), 2 if k == 0 else 1)


def water_grid(sc, y=0.0, size=4.5, n=22, b=1.0, T=0.0, hole_r=HR, col=None):
    col = CYAN if col is None else col
    for i in range(n + 1):
        z = -size + 2 * size * i / n
        xs = np.linspace(-size, size, 70)
        ys = y + 0.025 * np.sin(xs * 2 + z + T * 1.2)
        P = np.stack([xs, ys, np.full_like(xs, z)], 1)
        keep = np.hypot(xs, z) > hole_r + 0.6
        start = None
        for k in range(len(xs) + 1):
            if k < len(xs) and keep[k]:
                if start is None: start = k
            elif start is not None:
                if k - start > 1: sc.add(P[start:k], col * 0.32 * b, 1)
                start = None


def stalactite(sc, top, L=0.5, rad=0.07, col=GOLD, b=1.0, d=(0, -1, 0), n=6):
    """cône pendant : 3 anneaux + arêtes vers la pointe ; d = direction de l'axe."""
    top = np.asarray(top, float); d = np.asarray(d, float); d /= np.linalg.norm(d)
    e1 = np.cross(d, [0, 0, 1.0]);
    if np.linalg.norm(e1) < 1e-3: e1 = np.cross(d, [1.0, 0, 0])
    e1 /= np.linalg.norm(e1); e2 = np.cross(d, e1)
    tip = top + d * L
    rings = []
    for q in (0.0, 0.35, 0.7):
        c = top + d * L * q; r = rad * (1 - q) ** 1.2
        R = [c + r * (math.cos(2 * math.pi * k / n) * e1 + math.sin(2 * math.pi * k / n) * e2) for k in range(n)]
        sc.add(R, col * b * (0.9 - 0.3 * q), 1, closed=True); rings.append(R)
    for k in range(n):
        sc.add([rings[0][k], rings[1][k], rings[2][k], tip], col * b, 2 if k % 2 == 0 else 1)
    return tip


def snow(sc, T, b=1.0, box=(2.5, 2.0, 2.5), c=(0, -0.8, 0)):
    for k, p in enumerate(SNOW):
        y = ((p[1] * box[1] - T * 0.05 * (1 + 0.5 * abs(p[0]))) % (2 * box[1])) - box[1]
        q = np.array([c[0] + p[0] * box[0], c[1] + y, c[2] + p[2] * box[2]])
        sc.seg(q, q + [0.012, -0.02, 0], CYAN * 0.55 * b, 1)


def ledge_stalactites(sc, b=1.0, tilt=0.0, col=None):
    """stalactites suspendues sous les corniches, contre la paroi."""
    col = GOLD if col is None else col
    for k, (a0, l0, s0, p0) in enumerate(STL):
        f = LEDGES[k % 3] + 0.004
        a = 2 * math.pi * a0
        r = prof(f) - 0.03 - 0.05 * p0
        top = [r * math.cos(a), -HD * f, r * math.sin(a)]
        d = [math.sin(tilt), -math.cos(tilt), 0]
        stalactite(sc, top, 0.12 + 0.22 * l0, 0.02 + 0.025 * s0, col, b, d, n=5)


def submarine(sc, p, s=0.18, col=WHITE, b=1.0, light=1.0, yaw=0.0):
    """petit sous-marin d'exploration : sphère vitrée + coque + propulseurs + phare."""
    p = np.asarray(p, float)
    cy, sy = math.cos(yaw), math.sin(yaw)
    Rz = lambda v: np.array([cy * v[0] + sy * v[2], v[1], -sy * v[0] + cy * v[2]])
    for k in range(3):
        sc.circle(p, s * (1 - 0.25 * k), col * b * (1 - 0.25 * k), 2 if k == 0 else 1, n=24, axis="z")
    sc.circle(p, s, col * b * 0.7, 1, n=24, axis="x")
    sc.circle(p, s, col * b * 0.5, 1, n=24, axis="y")
    for sx in (-1, 1):
        c = p + Rz([sx * s * 1.35, -s * 0.55, 0])
        sc.box(c, [s * 0.5, s * 0.35, s * 1.6], GOLD * b, 1)
        sc.circle(c + Rz([0, 0, -s * 0.85]), s * 0.2, AMBER * b, 1, n=12, axis="z")
    sc.box(p + [0, -s * 1.05, 0], [s * 2.2, s * 0.12, s * 1.2], GOLD * 0.7 * b, 1)
    if light > 0:  # cône de lumière vers le bas/l'avant
        for k in range(10):
            a = 2 * math.pi * k / 10
            sc.seg(p + Rz([0, 0, s]), p + Rz([0.35 * math.cos(a), -1.0 + 0.35 * math.sin(a), 0.9]), CYAN * 0.25 * light * b, 1)


# ---------------------------------------------------------------- plans
def sh_hook_stalactites(img, u, t, v, T):
    """une forêt de stalactites dans l'eau sombre, neige marine qui tombe."""
    sc = Scene()
    sc.grid_plane(2.2, 14, 0.9, ROCK * 0.45)
    R = np.random.default_rng(7)
    for k in range(26):
        x, z = R.uniform(-1.8, 1.8, 2); L = R.uniform(0.4, 1.3)
        stalactite(sc, [x, 0.9, z], L, 0.06 + 0.05 * L, GOLD if k % 3 else AMBER, 1.0)
    snow(sc, T, 1.0, (2.2, 1.2, 2.2), (0, 0, 0))
    # surface de l'eau loin au-dessus ? non : ici tout est noyé ; lignes de courant
    for k in range(5):
        y = -0.9 + 0.25 * k
        th = np.linspace(-2, 2, 40)
        sc.add(np.stack([th, y + 0.05 * np.sin(th * 3 + T + k), 0.3 * np.cos(th + k)], 1), CYAN * 0.18, 1)
    cams = [(lerp([0, -0.2, 3.6], [0, 0.0, 2.4], ease(u)), [0, 0.2, 0]),
            (lerp([2.6, -0.6, 1.6], [1.8, -0.3, 1.0], ease(u)), [0, 0.35, 0]),
            (lerp([-1.6, -0.9, 2.4], [-0.9, -0.5, 1.6], ease(u)), [0.2, 0.45, 0])]
    e, tg = cams[v % 3]
    cam = look_at(e, tg); draw(img, sc, cam, fade=(1, 9))


def sh_map_belize(img, u, t, v, T):
    sc = Scene()
    # côte (à gauche), barrière de corail (pointillés), atoll de Lighthouse Reef (à droite)
    zs = np.linspace(-6, 6, 90)
    coast = np.stack([-3.4 + 0.35 * np.sin(zs * 0.8) + 0.15 * np.sin(zs * 2.3), np.zeros_like(zs), zs], 1)
    sc.add(coast, GOLD, 3)
    for k in range(1, 6):
        sc.add(coast - [0.25 * k, 0, 0], GOLD * (0.35 - 0.05 * k), 1)
    for i in range(0, 88, 2):
        a = coast[i] + [1.4 + 0.1 * math.sin(i), 0, 0]; b2 = coast[i + 1] + [1.4 + 0.1 * math.sin(i + 1), 0, 0]
        sc.seg(a, b2, TEAL * 0.8, 2)
    th = np.linspace(0, 2 * math.pi, 80)
    c = np.array([1.6, 0, -0.4])
    for k in range(3):
        sc.add(np.stack([c[0] + (0.75 + 0.08 * k) * np.cos(th), np.zeros_like(th), c[2] + (1.9 + 0.08 * k) * np.sin(th)], 1),
               TEAL * (1 - 0.3 * k), 2 if k == 0 else 1, closed=True)
    pulse = 0.5 + 0.5 * math.sin(T * 4)
    sc.circle(c + [0, 0, 0.3], 0.1, WHITE, 2, n=24)
    sc.circle(c + [0, 0, 0.3], 0.1 + 0.25 * pulse, CYAN * (1 - pulse), 1, n=32)
    # trait de distance
    k_ = ease(min(1, u * 1.6))
    sc.seg([-3.2, 0.01, 0.3], lerp([-3.2, 0.01, 0.3], c + [-0.15, 0.01, 0.3], k_), WHITE * 0.8, 2)
    water_grid(sc, -0.02, 6, 16, 0.6, T, hole_r=-10)
    cam = look_at(*orbit(lerp([-0.6, 0, 0], [0.8, 0, -0.1], ease(u)), lerp(11, 8.5, ease(u)), 0.1 + 0.15 * v, 1.2))
    draw(img, sc, cam, fade=(4, 22))


def sh_blue_circle(img, u, t, v, T):
    sc = Scene(); reef(sc); water_grid(sc, 0, 4.5, 22, 1.0, T)
    hole(sc, 0.8, DEEP * 1.3, n_ring=10, n_mer=28)
    for k in range(5):  # cercles concentriques sombres = le bleu profond
        sc.circle([0, -0.01, 0], HR * (1 - 0.17 * k), CYAN * (0.6 - 0.1 * k), 2 if k == 0 else 1, n=80)
    cams = [(lerp(8.5, 6.0, ease(u))[()], 0.3 + 0.3 * u, 1.35),
            (6.0, 1.2 + 0.3 * u, lerp(1.1, 0.8, u)[()])]
    d, az, el = cams[v % 2]
    cam = look_at(*orbit([0, -0.4, 0], d, az, el)); draw(img, sc, cam, fade=(2, 18))


def sh_dimensions(img, u, t, v, T):
    sc = Scene(); reef(sc, 0.7)
    hole(sc, 1.0, GOLD, n_ring=12, n_mer=18, arc=(0, math.pi))     # demi-coupe
    k1, k2 = ease(min(1, u * 2.2)), ease(min(1, max(0, u * 2.2 - 1.1)))
    y0 = 0.35
    sc.seg([-HR * k1, y0, 0], [HR * k1, y0, 0], WHITE, 3)
    for s in (-1, 1):
        sc.seg([s * HR * k1, y0 - 0.1, 0], [s * HR * k1, y0 + 0.1, 0], WHITE, 2)
    x0 = HR + 0.35
    sc.seg([x0, 0, 0], [x0, -HD * k2, 0], WHITE, 3)
    if k2 > 0: sc.seg([x0 - 0.1, -HD * k2, 0], [x0 + 0.1, -HD * k2, 0], WHITE, 2)
    sc.seg([x0 - 0.1, 0, 0], [x0 + 0.1, 0, 0], WHITE, 2)
    cam = look_at(*orbit([0.2, -0.75, 0], 4.9 - 0.3 * u, 0.25 + 0.25 * u, 0.3)); draw(img, sc, cam, fade=(2, 16))


def cave(sc, b=1.0, open_top=False):
    """la même forme vue comme une grotte à sec : sol au-dessus, voûte, concrétions."""
    hole(sc, b, ROCK * 1.3, n_ring=10, n_mer=24)
    ledge_stalactites(sc, b * 0.9)
    # sol de la terre ferme autour (pas d'eau) : rochers
    sc.grid_plane(4, 16, 0.0, GOLD * 0.18)
    for k in range(10):  # stalagmites au fond
        a = 2 * math.pi * k / 10 + 0.3; r = prof(1) * 0.7 * (0.4 + 0.6 * ((k * 7) % 10) / 10)
        base = np.array([r * math.cos(a), -HD, r * math.sin(a)])
        stalactite(sc, base, 0.25 + 0.03 * (k % 4), 0.06, AMBER, b, (0, 1, 0), n=5)


def sh_dry_cave(img, u, t, v, T):
    sc = Scene(); cave(sc)
    cams = [(lerp(5.8, 4.6, ease(u))[()], 0.6 + 0.5 * u, 0.55), (3.0, 2.2 + 0.4 * u, 0.15)]
    d, az, el = cams[v % 2]
    cam = look_at(*orbit([0, -0.9, 0], d, az, el)); stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(1, 14))


def sh_drip(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(1.6, 10, 1.0, ROCK * 0.5)
    tip = stalactite(sc, [0, 1.0, 0], lerp(1.1, 1.35, u)[()], 0.32, GOLD, 1.0, n=10)
    for k in range(4):  # couches de croissance
        sc.circle([0, 1.0 - 0.15 * k, 0], 0.32 * (1 - 0.15 * k) ** 1.2 + 0.03, AMBER * 0.6, 1, n=30)
    ph = (T * 0.9) % 1.0
    dy = 1.8 * ph ** 2
    sc.circle(tip + [0, -0.06 - dy, 0], 0.045, CYAN, 2, n=16, axis="z")
    sc.circle(tip + [0, -0.06 - dy, 0], 0.045, CYAN * 0.7, 1, n=16, axis="x")
    # stalagmite en dessous + éclaboussure
    stalactite(sc, [0, -1.6, 0], 0.7, 0.35, AMBER, 1.0, (0, 1, 0), n=10)
    if ph > 0.85:
        sc.circle([0, -0.88, 0], 0.15 * (ph - 0.85) / 0.15 + 0.02, CYAN * 0.8, 1, n=24)
    # pluie au loin (au-dessus du calcaire)
    for k in range(40):
        x, z = SNOW[k, 0] * 1.5, SNOW[k, 2] * 1.5
        y = 2.6 - ((T * 2 + k * 0.37) % 1.4)
        sc.seg([x, y, z], [x, y - 0.12, z], CYAN * 0.35, 1)
    cam = look_at(*orbit([0, -0.2, 0], 4.2 - 0.5 * u, 0.4 + 0.3 * u + 0.9 * v, 0.12)); draw(img, sc, cam, fade=(1, 10))


def sh_dating(img, u, t, v, T):
    """stalactite couchée, coupée : cernes de croissance qui s'allument du cœur vers l'extérieur."""
    sc = Scene()
    stalactite(sc, [-1.2, 0, 0], 2.6, 0.55, GOLD * 0.8, 1.0, (1, 0, 0), n=12)
    n = 9
    lit = ease(u) * n
    for k in range(n):
        r = 0.55 * (k + 1) / n
        col = WHITE if k < lit else AMBER * 0.35
        sc.circle([-1.22, 0, 0], r, col, 2 if k < lit else 1, n=48, axis="x")
    sc.circle([-1.22, 0, 0], 0.03, WHITE, 2, n=12, axis="x")
    cam = look_at(*orbit([-0.4, 0, 0], 3.6 - 0.3 * u, -1.0 + 0.35 * u - 0.3 * v, 0.25)); draw(img, sc, cam, fade=(1, 10))


def water_level(sc, y, b=1.0, T=0.0):
    f = -y / HD
    r = prof(max(f, 0))
    sc.circle([0, y, 0], r, CYAN * b, 2, n=72)
    for x in np.linspace(-r, r, 11)[1:-1]:
        h = math.sqrt(max(r * r - x * x, 0))
        zz = np.linspace(-h, h, 20)
        sc.add(np.stack([np.full_like(zz, x), y + 0.015 * np.sin(zz * 6 + T * 2), zz], 1), CYAN * 0.35 * b, 1)


def sh_flooding(img, u, t, v, T):
    sc = Scene()
    hole(sc, 0.9, ROCK * 1.4, n_ring=10, n_mer=18, arc=(0, math.pi))
    ledge_stalactites(sc, 0.6)
    # montée de l'eau par paliers : fond -> 91 m -> 49 m -> 21 m -> surface
    steps = [1.0, LEDGES[2], LEDGES[1], LEDGES[0], 0.0]
    q = min(u * 1.05, 0.999) * 4
    i = int(q); fr = ease((q - i) * 1.6)
    f = steps[i] + (steps[i + 1] - steps[i]) * fr
    water_level(sc, -HD * f, 1.0, T)
    for l in LEDGES:
        if f <= l + 1e-3:
            sc.circle([0, -HD * l, 0], prof(l + 0.002) - 0.09, WHITE, 2, n=72)
    cam = look_at(*orbit([0, -0.8, 0], 5.6, 0.35 + 0.2 * u + 0.5 * v, 0.38)); draw(img, sc, cam, fade=(2, 14))


def sh_tilt(img, u, t, v, T):
    sc = Scene()
    a = math.radians(5) * ease(min(1, u * 1.8))
    # plafond de roche incliné avec la stalactite
    c, s = math.cos(a), math.sin(a)
    rot = lambda p: np.array([c * p[0] - s * p[1], s * p[0] + c * p[1], p[2]])
    for x in np.linspace(-1.6, 1.6, 11):
        sc.seg(rot([x, 1.3, -0.8]), rot([x, 1.3, 0.8]), ROCK * 0.6, 1)
    for z in np.linspace(-0.8, 0.8, 5):
        sc.seg(rot([-1.6, 1.3, z]), rot([1.6, 1.3, z]), ROCK * 0.6, 1)
    top = rot([0, 1.3, 0]); d = rot([0, -1, 0])
    tip = stalactite(sc, top, 2.4, 0.3, GOLD, 1.0, d, n=10)
    # verticale de référence (pointillés) + arc d'angle
    for k in range(12):
        y0 = 1.3 - 0.2 * k
        sc.seg([0, y0, 0], [0, y0 - 0.1, 0], WHITE * 0.7, 2)
    if a > 0.002:
        arc = [top + 1.6 * np.array([math.sin(x), -math.cos(x), 0]) for x in np.linspace(0, a, 8)]
        sc.add(arc, WHITE, 2)
    snow(sc, T, 0.5, (1.8, 1.4, 1.2), (0, 0, 0))
    cam = look_at(*orbit([0, 0.1, 0], 4.4 - 0.4 * u, 0.12 * math.sin(T * 0.3) + 0.25 * v, 0.08)); draw(img, sc, cam, fade=(1, 10))


def sh_subs(img, u, t, v, T):
    sc = Scene(); hole(sc, 0.7, ROCK * 1.3, n_ring=12, n_mer=26); reef(sc, 0.6)
    water_level(sc, 0.0, 0.6, T)
    y1 = lerp(-0.1, -1.0, ease(u))[()]; y2 = y1 + 0.35
    submarine(sc, [0.3, y1, 0.2], 0.16, b=1.0)
    submarine(sc, [-0.35, y2, -0.25], 0.14, b=0.85)
    for k in range(6):  # bulles
        ph = (T * 0.6 + k / 6) % 1
        sc.circle([0.35 + 0.05 * math.sin(k), y1 + 0.2 + 0.8 * ph, 0.2], 0.015, CYAN * (1 - ph), 1, n=8, axis="z")
    cam = look_at(*orbit([0, y1 + 0.15, 0], 2.3, 0.4 + 0.3 * u + 0.6 * v, 0.3)); draw(img, sc, cam, fade=(1, 12))


def h2s_layer(sc, T, y=-HD * 90 / 125, b=1.0):
    r = prof(90 / 125)
    for k in range(7):
        yy = y + 0.035 * (k - 3)
        th = np.linspace(0, 2 * math.pi, 90)
        rr = r * (0.97 - 0.02 * abs(k - 3))
        P = np.stack([rr * np.cos(th) * (0.2 + 0.8 * ((k + 1) / 7)), yy + 0.03 * np.sin(th * 7 + T * 1.5 + k), rr * np.sin(th) * (0.2 + 0.8 * ((k + 1) / 7))], 1)
        sc.add(P, TOX * b * (0.9 - 0.08 * abs(k - 3)), 1, closed=True)


def sh_h2s(img, u, t, v, T):
    sc = Scene(); hole(sc, 0.6, ROCK * 1.2, n_ring=12, n_mer=24, arc=(0, math.pi))
    h2s_layer(sc, T)
    ys = -HD * 90 / 125
    yb = lerp(ys + 0.6, ys - 0.45, ease(u))[()]
    inside = max(0.0, 1 - abs(yb - ys) / 0.25)
    submarine(sc, [0.1, yb, 0.4], 0.16, b=1.0 - 0.4 * inside, light=1.0 - 0.6 * inside)
    snow(sc, T, 0.6 * (1 if yb > ys else 0.2), (1.0, 0.4, 0.8), (0, ys + 0.5, 0.3))
    cams = [(lerp(2.6, 2.2, u)[()], 0.5 + 0.2 * u, 0.12), (2.2, 1.4 - 0.2 * u, -0.05)]
    d, az, el = cams[v % 2]
    cam = look_at(*orbit([0, ys, 0.2], d, az, el)); draw(img, sc, cam, fade=(1, 10))


def shell(sc, p, s, col, b):
    """coquillage conique en spirale."""
    P = []
    for q in np.linspace(0, 1, 22):
        a = q * 6 * math.pi; r = s * (1 - q) * 0.6
        P.append(p + [r * math.cos(a), s * q * 0.8, r * math.sin(a)])
    sc.add(P, col * b, 1)
    sc.circle(p, s * 0.6, col * b * 0.7, 1, n=12)


def sh_bottom(img, u, t, v, T):
    sc = Scene()
    sc.grid_plane(2.2, 16, -1.0, DEEP * 0.6)
    for k, (x, z, s, c) in enumerate(SH):
        p = np.array([(x - 0.5) * 3.6, -1.0, (z - 0.5) * 3.6])
        shell(sc, p, 0.05 + 0.08 * s, GOLD if c > 0.3 else AMBER, 0.85)
    # deux balises blanches, discrètes, en mémoire des plongeurs
    for k, p in enumerate([[0.5, -1.0, 0.2], [-0.35, -1.0, -0.4]]):
        p = np.array(p)
        sc.seg(p, p + [0, 0.45, 0], WHITE, 2)
        g = 0.6 + 0.4 * math.sin(T * 2 + k)
        sc.circle(p + [0, 0.5, 0], 0.05, WHITE * g, 2, n=16, axis="z")
        sc.circle(p, 0.12, WHITE * 0.5, 1, n=24)
    # faisceau du sous-marin qui balaie
    sp = np.array([1.6 * math.sin(T * 0.4), 0.6, 1.2])
    for k in range(12):
        a = 2 * math.pi * k / 12
        sc.seg(sp, [0.6 * math.sin(T * 0.4) + 0.4 * math.cos(a), -1.0, 0.4 * math.sin(a)], CYAN * 0.18, 1)
    cams = [(lerp(4.2, 3.0, ease(u))[()], 0.3 + 0.3 * u, 0.42), (2.6, -0.9 + 0.3 * u, 0.3)]
    d, az, el = cams[v % 2]
    cam = look_at(*orbit([0, -0.8, 0], d, az, el)); draw(img, sc, cam, fade=(1, 12))


def sh_core(img, u, t, v, T):
    """carotte de sédiments remontée du fond : couches, dont les couches de tempête."""
    sc = Scene()
    k = ease(min(1, u * 1.6))
    y0 = lerp(-2.6, -1.3, k)[()]
    Lc, rc = 2.6, 0.26
    for s in (-1, 1):
        sc.seg([s * rc, y0, 0], [s * rc, y0 + Lc, 0], WHITE * 0.9, 2)
    R = np.random.default_rng(574)
    ys = np.sort(R.uniform(0, 1, 60))
    for j, q in enumerate(ys):
        storm = (j % 3 == 0) or (q > 0.8 and j % 2 == 0)
        col = AMBER if storm else GOLD * 0.35
        sc.circle([0, y0 + Lc * q, 0], rc, col, 2 if storm else 1, n=28)
    sc.circle([0, y0, 0], rc, WHITE, 2, n=28); sc.circle([0, y0 + Lc, 0], rc, WHITE, 2, n=28)
    # tube de forage au-dessus
    sc.seg([0, y0 + Lc, 0], [0, 2.4, 0], GOLD * 0.6, 2)
    sc.grid_plane(2.0, 10, -1.6, DEEP * 0.5)
    cam = look_at(*orbit([0, -0.1, 0], 4.6, 0.5 + 0.4 * u + 0.6 * v, 0.1)); draw(img, sc, cam, fade=(1, 12))


def sh_storms(img, u, t, v, T):
    """frise : barres de tempêtes de plus en plus hautes + cyclone en spirale au-dessus."""
    sc = Scene()
    n = 24
    for k in range(n):
        x = -2.0 + 4.0 * k / (n - 1)
        h = (0.25 + 1.5 * (k / (n - 1)) ** 2 + 0.15 * math.sin(k * 2.3)) * ease(min(1, u * 1.6 - 0.02 * k + 0.2))
        if h <= 0.01: continue
        sc.box([x, -1.4 + h / 2, 0], [0.1, h, 0.1], (AMBER if k > n * 0.75 else GOLD) * (0.6 + 0.4 * k / n), 1)
    sc.seg([-2.2, -1.4, 0], [2.2, -1.4, 0], WHITE * 0.7, 2)
    c = np.array([0.0, 0.9, 0])
    for arm in range(4):
        P = []
        for q in np.linspace(0, 1, 60):
            a = arm * math.pi / 2 + q * 5.0 - T * 1.4; r = 0.1 + 1.25 * q
            P.append(c + [r * math.cos(a), r * math.sin(a) * 0.75, 0.1 * math.sin(q * 9)])
        sc.add(P, CYAN * (0.9 if arm % 2 == 0 else 0.55), 2)
    sc.circle(c, 0.08, WHITE, 2, n=16, axis="z")
    cam = look_at(*orbit([0, -0.1, 0], 5.6 - 0.3 * u, 0.15 * math.sin(T * 0.3), 0.15)); draw(img, sc, cam, fade=(2, 14))


def sh_final(img, u, t, v, T):
    """remontée : des stalactites noyées jusqu'au cercle bleu vu du ciel."""
    sc = Scene(); hole(sc, 0.8, ROCK * 1.3, n_ring=12, n_mer=30); ledge_stalactites(sc, 0.9)
    reef(sc); water_grid(sc, 0, 4.5, 22, 0.9, T); water_level(sc, 0.0, 0.7, T)
    snow(sc, T, 0.5, (1.0, 0.7, 1.0), (0, -0.9, 0))
    k = ease(u)
    tg = lerp([0, -1.1, 0], [0, -0.3, 0], k)
    cam = look_at(*orbit(tg, lerp(2.2, 7.5, k)[()], 0.4 + 0.5 * u, lerp(0.15, 1.3, k)[()]))
    draw(img, sc, cam, fade=(1, 16))
