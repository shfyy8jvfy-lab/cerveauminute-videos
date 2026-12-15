# Plans propres à l'épisode 38 : l'épave du Titanic
SEA = np.array([0.85, 0.55, 0.20]); DEEP = np.array([0.55, 0.32, 0.10])
RUST = np.array([0.10, 0.36, 0.95]); RED = np.array([0.25, 0.30, 1.00])
TH = 4.0  # demi-longueur du navire


def rotm(yaw=0.0, pitch=0.0, roll=0.0):
    cy, sy = math.cos(yaw), math.sin(yaw); cp, sp = math.cos(pitch), math.sin(pitch); cr, sr = math.cos(roll), math.sin(roll)
    return np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[cp, -sp, 0], [sp, cp, 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, cr, -sr], [0, sr, cr]])


def hw(x):
    f = x / TH
    if f > 0.45: return 0.42 * max(0.0, 1 - ((f - 0.45) / 0.55) ** 2.0)
    if f < -0.6: return 0.42 * math.sqrt(max(0.0, 1 - ((-f - 0.6) / 0.42) ** 2))
    return 0.42


def deck(x):
    f = x / TH; return 0.34 + 0.12 * max(0, f) ** 2 + 0.07 * max(0, -f) ** 2 + (0.1 if f > 0.8 or f < -0.8 else 0)


def titanic(sc, c=(0, 0, 0), R=None, b=1.0, x0=-TH, x1=TH, funnels=True, masts=True, rust=0.0, t=0.0, rail=True, col=GOLD, fine=True):
    """Paquebot entier ou tronçon [x0, x1] (proue vers +x)."""
    c = np.asarray(c, float); R = np.eye(3) if R is None else R
    P = lambda q: np.asarray(q, float) @ R.T + c
    A = lambda pts, cc, w=1, cl=False: sc.add(P(pts), cc * b, w, closed=cl)
    xs = np.linspace(x0, x1, max(12, int((x1 - x0) * 9)))
    for s in (-1, 1):
        for lv, k, w in ((1.0, 1.0, 3), (0.72, 1.0, 1), (0.42, 0.99, 1), (0.12, 0.93, 1), (-0.15, 0.75, 1)):
            A([[x - (1 - lv) * 0.1 * (x > 3.9), (deck(x) + 0.3) * (lv + 0.15) / 1.15 - 0.3, s * hw(x) * k] for x in xs], col * (1.0 if w == 3 else 0.5), w)
        # hublots
        if fine:
            for yy in (0.12, 0.0):
                for x in np.arange(x0 + 0.1, min(x1, 3.5), 0.16):
                    A([[x, yy, s * hw(x) * 1.01], [x + 0.035, yy, s * hw(x) * 1.01]], WHITE * 0.55, 2)
    for x in np.arange(x0, x1 - 0.05, 0.28):
        w = hw(x); d = deck(x)
        A([[x, d, -w], [x, 0.0, -w], [x, -0.22, -w * 0.85], [x, -0.3, 0], [x, -0.22, w * 0.85], [x, 0.0, w], [x, d, w], [x, d, -w]], col * 0.38, 1)
    if x1 > 3.9: A([[TH, deck(TH), 0], [TH - 0.03, -0.3, 0]], col, 3)
    if x0 < -3.9:  # gouvernail, hélices
        A([[-3.85, 0.1, 0], [-4.05, 0.0, 0], [-4.05, -0.3, 0], [-3.8, -0.3, 0]], col, 2)
        for z in (-0.22, 0, 0.22):
            for a in np.linspace(0, 2 * math.pi, 3, endpoint=False):
                A([[-3.72, -0.2, z], [-3.72, -0.2 + 0.1 * math.cos(a), z + 0.1 * math.sin(a)]], WHITE * 0.8, 2)
    # superstructure à 3 niveaux
    a0, a1 = max(x0, -2.3), min(x1, 2.1)
    if a1 > a0:
        for k, (y, z) in enumerate(((0.42, 0.40), (0.50, 0.38), (0.58, 0.35))):
            e0, e1 = a0 + 0.08 * k * (a0 == -2.3), a1 - 0.08 * k * (a1 == 2.1)
            A([[e0, y, -z], [e1, y, -z], [e1, y, z], [e0, y, z]], col * 0.85, 2, True)
            if fine:
                for x in np.arange(e0, e1, 0.14):
                    for s in (-1, 1): A([[x, y - 0.08, s * z], [x, y, s * z]], col * 0.45, 1)
    for fx in (1.35, 0.5, -0.35, -1.2):
        if x0 + 0.15 < fx < x1 - 0.15:
            th = np.linspace(0, 2 * math.pi, 15)
            if funnels:
                for h in (0.58, 0.8, 1.0, 1.16):
                    A([[fx + 0.15 * math.cos(a) - (h - .58) * .15, h, 0.11 * math.sin(a)] for a in th], (WHITE if h > 0.9 else AMBER) * 0.9, 2 if h > 1.1 else 1)
                for a in th[::2]:
                    A([[fx + 0.15 * math.cos(a), 0.58, 0.11 * math.sin(a)], [fx + 0.15 * math.cos(a) - .087, 1.16, 0.11 * math.sin(a)]], AMBER * 0.8, 1)
            else:  # trou béant
                A([[fx + 0.17 * math.cos(a), 0.585, 0.13 * math.sin(a)] for a in th], RUST, 2)
    if x1 > 2.8 and masts:
        if funnels: A([[2.75, 0.4, 0], [2.65, 1.6, 0]], col, 2); A([[2.65, 1.55, 0], [4.0, 0.56, 0]], col * .4); A([[2.65, 1.55, 0], [1.3, 1.15, 0]], col * .4)
        else: A([[2.75, 0.45, 0], [2.0, 0.72, 0]], col, 2)
    if x0 < -2.8 and masts and funnels:
        A([[-2.9, 0.4, 0], [-3.0, 1.5, 0]], col, 2); A([[-3.0, 1.45, 0], [-1.2, 1.15, 0]], col * .4)
    # bastingage de proue
    if x1 > 3.9:
        rx = np.arange(3.1, 3.99, 0.09)
        for s in (-1, 1):
            keep = [x for x in rx if rail or s == 1 or not (3.45 < x < 3.85)]
            for x in keep: A([[x, deck(x), s * hw(x)], [x, deck(x) + 0.1, s * hw(x)]], WHITE * 0.8, 1)
            for h in (0.05, 0.1):
                for p, q in zip(keep[:-1], keep[1:]):
                    if q - p < 0.12: A([[p, deck(p) + h, s * hw(p)], [q, deck(q) + h, s * hw(q)]], WHITE, 2 if h > .07 else 1)
            A([[rx[-1], deck(3.99) + 0.1, s * hw(rx[-1])], [4.0, deck(4) + 0.1, 0]], WHITE, 2)
    # cassure déchiquetée
    rg = np.random.default_rng(5)
    for xe, sg in ((x0, -1), (x1, 1)):
        if abs(xe) < 3.8:
            for k in range(26):
                z = rg.uniform(-0.4, 0.4); y = rg.uniform(-0.25, 0.55)
                A([[xe, y, z], [xe + sg * rg.uniform(0.05, 0.35), y + rg.uniform(-0.15, 0.08), z + rg.uniform(-.08, .08)]], RUST, 2)
    if rust > 0:
        rg = np.random.default_rng(8)
        for k in range(int(260 * rust)):
            x = rg.uniform(x0, x1 - 0.1); s = rg.choice([-1, 1]); y = deck(x) - rg.choice([0, 0.12, 0.28]); l = rg.uniform(0.05, 0.24)
            A([[x, y, s * hw(x) * 1.02], [x + 0.01, y - l, s * hw(x) * 1.03]], RUST * rg.uniform(.5, 1.1), 1 + (k % 4 == 0))


def floor(sc, y=-0.4, size=8, n=26, b=0.45, c=(0, 0)):
    xs = np.linspace(-size, size, 60)
    for k in range(n):
        z = -size + 2 * size * k / (n - 1)
        sc.add(np.stack([xs + c[0], y + 0.07 * np.sin(xs * 1.3 + k * .9) + 0.05 * np.cos(z * 1.7 + xs * .6), np.full_like(xs, z + c[1])], 1), DEEP * b * 1.4, 1)


def sea(sc, y, t, size=8, n=26, b=0.5):
    xs = np.linspace(-size, size, 60)
    for k in range(n):
        z = -size + 2 * size * k / (n - 1)
        sc.add(np.stack([xs, y + 0.05 * np.sin(xs * 2 + t * 1.4 + k), np.full_like(xs, z)], 1), SEA * b, 1)


def snow(img, cam, t, n=160, b=0.5, size=4.0, c=(0, 0, 0)):
    """neige marine : particules qui tombent lentement"""
    rg = np.random.default_rng(12); P = rg.uniform(-size, size, (n, 3))
    P[:, 1] = (P[:, 1] - t * 0.12 + size) % (2 * size) - size
    eye, M = cam; Q = (P + np.asarray(c) - eye) @ M.T; f = (W / 2) / math.tan(0.4)
    for q in Q[Q[:, 2] > 0.4]:
        x, y = int(W / 2 + f * q[0] / q[2]), int(H / 2 - f * q[1] / q[2])
        if 0 <= x < W and 0 <= y < H: cv2.circle(img, (x, y), 2 if q[2] < 4 else 1, (SEA * b).tolist(), -1, cv2.LINE_AA)


BOW = dict(x0=0.3, x1=TH, funnels=False)
STERN = dict(x0=-TH, x1=-0.5, funnels=False)


def germs(sc, t, n=40, c=(0, 0, 0), size=(2, 1, 1), s=0.1, seed=1, col=None, b=1.0):
    rg = np.random.default_rng(seed); col = RUST if col is None else col
    for k in range(n):
        p = np.asarray(c) + rg.uniform(-1, 1, 3) * size + 0.06 * np.array([math.sin(t * 1.5 + k), math.cos(t * 1.1 + k * 2), math.sin(t + k * 3)])
        bacillus(sc, p, s * rg.uniform(.7, 1.2), rg.uniform(0, 6.28) + 0.3 * t, rg.uniform(-.8, .8), t + k, col * b, False)


def bacillus(sc, c, s, yaw, pitch, t, col, full=True):
    R = rotm(yaw, pitch); c = np.asarray(c, float)
    P = lambda q: np.asarray(q, float) @ R.T * s + c
    prof = lambda x: 0.42 * math.sqrt(max(0, 1 - max(0, abs(x) - 0.65) ** 2 / 0.42 ** 2))
    xs = np.concatenate([np.linspace(-1.07, -0.65, 7), np.linspace(-0.5, 0.5, 5), np.linspace(0.65, 1.07, 7)])
    for a in np.linspace(0, 2 * math.pi, 14 if full else 4, endpoint=False):
        sc.add(P([[x, prof(x) * math.cos(a), prof(x) * math.sin(a)] for x in xs]), col * (0.7 if full else 1), 1)
    for x in (np.linspace(-1.0, 1.0, 15) if full else (-.5, .5)):
        sc.add(P([[x, prof(x) * math.cos(a), prof(x) * math.sin(a)] for a in np.linspace(0, 6.283, 22 if full else 9)]), col * 0.8, 1)
    if full:  # flagelles + ADN
        for j in range(5):
            a = j * 1.256; L = np.linspace(0, 2.2, 34)
            sc.add(P([[-0.9 - l, 0.25 * math.cos(a) * (1 + l * .5) + 0.13 * math.sin(l * 6 - t * 5 + j) * min(1, l * 2), 0.25 * math.sin(a) * (1 + l * .5) + 0.1 * math.cos(l * 6 - t * 5 + j)] for l in L]), WHITE * 0.6, 2)
        L = np.linspace(0, 1, 90)
        sc.add(P([[0.55 * math.cos(l * 6.283) , 0.16 * math.sin(l * 12.57) + .06 * math.sin(l * 70), 0.16 * math.sin(l * 6.283) + .06 * math.cos(l * 70)] for l in L]), WHITE, 2)


def submarine(sc, c, R, b=1.0, broken=False, col=GOLD):
    c = np.asarray(c, float); P = lambda q: np.asarray(q, float) @ R.T + c
    r = lambda f: 0.26 * (1 if -0.3 < f < 0.6 else (math.sqrt(max(0, 1 - ((f - .6) / .4) ** 2)) if f >= .6 else max(0.02, 1 - ((-f - .3) / .7) ** 1.6)))
    off = lambda f: np.array([-0.35, -0.1, 0.12]) if broken and f < -0.15 else np.zeros(3)
    for f in np.linspace(-1, 1, 25):
        sc.add(P([np.array([f * 1.9, r(f) * math.cos(a), r(f) * math.sin(a)]) + off(f) for a in np.linspace(0, 6.283, 20)]), col * b * .7, 1)
    for a in np.linspace(0, 6.283, 10, endpoint=False):
        for lo, hi in ((-1, -0.16), (-0.14, 1)):
            sc.add(P([np.array([f * 1.9, r(f) * math.cos(a), r(f) * math.sin(a)]) + off(f) for f in np.linspace(lo, hi, 18)]), col * b, 1)
    for z in (-.05, .05):
        sc.add(P([[0.55, .25, z], [0.6, .62, z], [0.95, .62, z], [1.0, .25, z]]), col * b, 2)
    sc.add(P([[.65, .45, -.3], [.85, .45, -.3], [.85, .45, .3], [.65, .45, .3]]), col * b, 2, True)
    o = off(-1)
    sc.add(P(np.array([[-1.6, 0, -.4], [-1.8, 0, -.4], [-1.8, 0, .4], [-1.6, 0, .4]]) + o), col * b, 2, True)
    sc.add(P(np.array([[-1.6, -.4, 0], [-1.8, -.4, 0], [-1.8, .4, 0], [-1.6, .4, 0]]) + o), col * b, 2, True)
    for a in np.linspace(0, 6.283, 7, endpoint=False):
        sc.add(P(np.array([[-1.92, 0, 0], [-1.92, .2 * math.cos(a), .2 * math.sin(a)]]) + o), WHITE * b, 2)


def sled(sc, c, b=1.0, t=0.0):
    """Traîneau Argo + cône de lumière."""
    c = np.asarray(c, float)
    sc.box(c, [0.7, 0.22, 0.26], WHITE * b, 2, grid=3)
    for x in (-.25, 0, .25): sc.circle(c + [x, -.13, 0], .05, AMBER * b, 2, n=12)
    for k in range(12):
        a = 6.283 * k / 12
        sc.seg(c + [0, -.13, 0], c + [.75 * math.cos(a), -1.3, .75 * math.sin(a)], SEA * .4 * b, 1)
    sc.circle(c + [0, -1.3, 0], .75, SEA * b, 2, n=40)


def cauldron(sc, c, R, s=1.0, b=1.0):
    """Chaudière : cylindre riveté à 3 foyers."""
    c = np.asarray(c, float); P = lambda q: np.asarray(q, float) @ R.T * s + c
    ring = lambda x, r, cy=0, cz=0, n=40: [[x, cy + r * math.cos(a), cz + r * math.sin(a)] for a in np.linspace(0, 6.283, n)]
    for x in np.linspace(-.9, .9, 7): sc.add(P(ring(x, 1)), GOLD * b * (1 if abs(x) > .8 else .55), 3 if abs(x) > .8 else 1)
    for a in np.linspace(0, 6.283, 20, endpoint=False):
        sc.add(P([[-.9, math.cos(a), math.sin(a)], [.9, math.cos(a), math.sin(a)]]), GOLD * b * .4, 1)
    for x in (-.8, -.3, .3, .8):  # rivets
        for a in np.linspace(0, 6.283, 48, endpoint=False):
            sc.add(P([[x - .02, 1.015 * math.cos(a), 1.015 * math.sin(a)], [x + .02, 1.015 * math.cos(a), 1.015 * math.sin(a)]]), WHITE * b, 3)
    for cy, cz in ((-.35, -.55), (-.5, 0), (-.35, .55)):
        for r in (.25, .2): sc.add(P(ring(.92, r, cy, cz, 24)), AMBER * b * 1.2, 3)
        sc.add(P([[.93, cy, cz - .2], [.93, cy, cz + .2]]), AMBER * b, 2)
    for k in range(5):
        sc.add(P(ring(.92, .07, .4, -.44 + .22 * k, 12)), GOLD * b, 1); sc.add(P(ring(.92, .07, .18, -.44 + .22 * k, 12)), GOLD * b, 1)


# ------------------------------------------------------------------ plans
def sh_hook_wreck(img, u, t, v, T):
    sc = Scene(); floor(sc, -.32)
    titanic(sc, b=1.1, rust=1.0, t=t, rail=False, **BOW)
    if v == 0: cam = look_at(*orbit([3.0 - .3 * u, .15, 0], lerp(5.2, 3.6, ease(u)), .95 - .25 * u, .16))
    else: cam = look_at(*orbit([2.6, .15, 0], 4.2 - .6 * u, 2.2 - .3 * u, .25))
    germs(sc, t, 26, (3.2, .4, .6), (1.2, .5, .6), .05, b=.9)
    draw(img, sc, cam, fade=(2, 12)); snow(img, cam, t, c=(3, 0, 0))


def sh_hook_secret(img, u, t, v, T):
    sc = Scene(); floor(sc, -.55)
    submarine(sc, (0, 0, 0), rotm(.35, 0, .25), 1.1, True)
    x = -2 + 4 * ((u * 1.1) % 1)
    sc.add([[x, -.5, -.9], [x, .9, -.9], [x, .9, .9], [x, -.5, .9]], RED, 2, closed=True)
    cam = look_at(*orbit([0, .1, 0], lerp(6.4, 5.6, u), .75 + .3 * u, .32))
    draw(img, sc, cam, fade=(2, 11)); snow(img, cam, t)


COAST = {  # longitude, latitude (contours simplifiés)
 "na": [(-80,25.5),(-81,31),(-76,35),(-74,40),(-70,42),(-70,44),(-66,44.5),(-65.5,43.5),(-61,45.5),(-60,47),(-65,47),(-65,49),(-60,50),(-56,52),(-56,54),(-61,57),(-65,60),(-78,62)],
 "tn": [(-59,47.7),(-55.5,47),(-53,46.7),(-52.8,48),(-54,49.5),(-55.8,51.5),(-57.5,50),(-59,47.7)],
 "gl": [(-52,64),(-48,61),(-43,60),(-40,65),(-25,69)],
 "ir": [(-10,52),(-6,52.2),(-6,55),(-8,55.3),(-10,54),(-10,52)],
 "gb": [(-5.5,50),(1.2,51.2),(1.5,53),(-2,56),(-3,58.6),(-6,57.5),(-4.5,54),(-5,52),(-3,51.3),(-5.5,50)],
 "eu": [(-6,35.8),(-9,37),(-9.2,43),(-1.5,43.5),(-1.5,46.5),(-4.7,48.4),(1.5,50.5),(5,53)],
 "af": [(-17,21),(-13,27.5),(-9.5,31),(-6,35.5),(2,37)],
 "is": [(-24,65.5),(-18,63.5),(-14,65),(-18,66.3),(-24,65.5)]}


def geo(lo, la): return [(lo + 42) * .075, 0, -(la - 45) * .105]


def sh_map_atl(img, u, t, v, T):
    sc = Scene(); sc.grid_plane(5, 26, -.02, DEEP * .5)
    for P in COAST.values():
        for y, k in ((0, 1), (-.06, .5), (-.12, .25)):
            sc.add([np.array(geo(*p)) + [0, y, 0] for p in P], GOLD * k, 3 if y == 0 else 1)
    w = np.array(geo(-49.95, 41.73)); r = (t * .5) % 1
    for k in range(3): sc.circle(w, .06 + .5 * ((r + k / 3) % 1), RED * (1 - (r + k / 3) % 1) * 1.3, 2)
    sc.seg(w, w + [0, .9, 0], RED, 3); sc.circle(w + [0, .9, 0], .05, WHITE, 3, axis="z", n=14)
    q = [geo(-1.4 - 48.5 * a, 50.5 + 2.5 * math.sin(a * 2.2) - 8.8 * a ** 2) for a in np.linspace(0, min(1, u * 1.6), 40)]
    for a, b_ in list(zip(q[:-1], q[1:]))[::2]: sc.seg(a, b_, WHITE * .8, 2)
    cam = look_at(*orbit(w + [.35 * (1 - u) + .25, .1, 0], lerp(6.2, 3.8, ease(u)), .1 - .2 * u, lerp(1.0, .65, u)))
    draw(img, sc, cam, fade=(3, 14))


def vessel(sc, c, b=1.0):
    c = np.asarray(c, float); xs = np.linspace(-1, 1, 21); wd = lambda x: .22 * (1 if x < .4 else max(0, 1 - ((x - .4) / .6) ** 2))
    for s in (-1, 1):
        for y, k in ((.25, 1), (.08, .85), (-.1, .6)): sc.add([c + [x, y + .06 * max(0, x) ** 2, s * wd(x) * k] for x in xs], GOLD * b, 3 if y > .2 else 1)
    for x in xs[::2]: sc.add([c + [x, .25, -wd(x)], c + [x, -.1, 0], c + [x, .25, wd(x)]], GOLD * b * .5, 1)
    sc.box(c + [.2, .36, 0], [.6, .2, .32], GOLD * b, 2, 3); sc.box(c + [.3, .52, 0], [.3, .12, .26], WHITE * b, 2, 2)
    sc.seg(c + [.2, .55, 0], c + [.2, 1.05, 0], GOLD * b, 2)
    sc.add([c + [-.95, .25, -.18], c + [-1.15, .6, -.18], c + [-1.15, .6, .18], c + [-.95, .25, .18]], WHITE * b, 2)


def sh_tow_sled(img, u, t, v, T):
    sc = Scene(); x = -.5 + .8 * u
    sea(sc, 2.4, t, 7, 22, .5); floor(sc, -1.95, 7, 24, .6); vessel(sc, (x + .7, 2.5, 0))
    s = np.array([x - .7, -.55, 0]); a = np.array([x - .45, 3.0, 0])
    sc.add([a + (s - a) * k + [-.25 * math.sin(k * 3.14), 0, 0] for k in np.linspace(0, 1, 24)], WHITE * .8, 2)
    sled(sc, s, 1.1)
    cam = look_at(*orbit([0, .5, 0], lerp(7.6, 6.6, u), .35 + .25 * u, .06))
    draw(img, sc, cam, fade=(3, 16)); snow(img, cam, t, 120, .35)


def sh_two_subs(img, u, t, v, T):
    sc = Scene(); floor(sc, -.6, 8)
    submarine(sc, (0, 0, 1.5), rotm(.5, 0, .3), 1.1, False); submarine(sc, (.1, 0, -1.6), rotm(-.45, 0, -.35), 1.0, True, AMBER * 1.2)
    for c, k in (((.1, 0, 1.5), 0), ((0, 0, -1.6), 1)):  # symbole radioactif + balayage
        r = (t * .35 + k * .5) % 1; sc.circle(np.array(c) + [0, -.5, 0], .3 + 2 * r, RED * (1 - r), 2)
    if v == 0: cam = look_at(*orbit([0, -.1, 0], lerp(8, 6.6, u), .35 + .3 * u, .75))
    else: cam = look_at(*orbit([.1, 0, -1.4], 6.6 - .5 * u, 2.3 + .35 * u, .7))
    draw(img, sc, cam, fade=(3, 15)); snow(img, cam, t)


def sh_debris_trail(img, u, t, v, T):
    sc = Scene(); floor(sc, -.4, 9, 30, .5)
    rg = np.random.default_rng(21); U = (v + u) / 2
    front = lerp(4.5, -4.2, U)[()]
    for k in range(170):
        z = rg.uniform(-5, 4.5); sp = .25 + .16 * (z + 5) / 2; x = rg.normal(0, sp) + .35 * math.sin(z * .6); s = rg.uniform(.04, .14) * (1.3 - (z + 5) / 14)
        lit = z > front
        col = WHITE if lit else GOLD * .35
        if k % 3 == 0: sc.box([x, -.33, z], [s * 2, s, s * 1.4], col, 2 if lit else 1)
        elif k % 3 == 1: sc.add([[x, -.36, z], [x + s * 2, -.3, z + s], [x + s, -.22, z + 2 * s]], col, 2 if lit else 1, closed=True)
        else: sc.circle([x, -.33, z], s, col, 2 if lit else 1, n=12)
    titanic(sc, (-.6, -.05, -6.6), rotm(-.9), b=.55 * U + .15, fine=False, **BOW)
    sled(sc, [.35 * math.sin(front * .6), .9, front], 1.0)
    if v == 0: cam = look_at([1.6, 3.2, front + 3.9], [0, -.2, front - .6])
    else: cam = look_at([-1.1, 2.2, front + 4.2], [0, 0, front - 1.2])
    draw(img, sc, cam, fade=(3, 15)); snow(img, cam, t, 120, .35, c=(0, 0, front))


def sh_boiler(img, u, t, v, T):
    sc = Scene(); floor(sc, -1.0, 7, 26, .6)
    k = ease(min(1, u * 2.2)); cauldron(sc, (0, 0, 0), rotm(-.75, .06), 1.0, .3 + .9 * k)
    cam = look_at(*orbit([0, 0, 0], lerp(5.6, 3.7, ease(u)), .25 - .25 * u, .28))
    draw(img, sc, cam, fade=(2, 11)); snow(img, cam, t, 120)
    # cadre de caméra vidéo
    c = (WHITE * .8).tolist(); g = int(6 * math.sin(T * 9))
    for x, y, a, b in ((110, 520, 1, 1), (970, 520, -1, 1), (110, 1230, 1, -1), (970, 1230, -1, -1)):
        cv2.line(img, (x, y), (x + a * 90, y), c, 4); cv2.line(img, (x, y), (x, y + b * 90), c, 4)
    cv2.line(img, (110, 875 + g), (970, 875 + g), (WHITE * .12).tolist(), 2)


def sh_depth_drop(img, u, t, v, T):
    sc = Scene(); y = lerp(6, 0, ease(min(1, u * 1.25)))[()]
    sea(sc, 6.3, t, 5, 18, .6); floor(sc, -.35, 6, 22, .7)
    for k in range(39):  # une graduation = 100 m
        yy = 6.3 - k * .175; big = k % 10 == 0
        sc.seg([-1.15, yy, 0], [-1.15 + (.45 if big else .18), yy, 0], WHITE if yy > y else GOLD * .4, 3 if big else 1)
    sc.seg([-1.15, 6.3, 0], [-1.15, -.35, 0], GOLD, 2); sc.seg([-1.35, y, 0], [1.3, y, 0], RED, 2)
    titanic(sc, (-1.9, -.03, -.3), rotm(-.35), b=.9, fine=False, **BOW)
    cam = look_at([.5 * math.sin(u * 2), y + .9, 5.6 - .8 * u], [0, max(y, .25), 0])
    draw(img, sc, cam, fade=(3, 13)); snow(img, cam, t, 160, .5, c=(0, y, 0))


def sh_two_halves(img, u, t, v, T):
    sc = Scene(); floor(sc, -.35, 10, 32, .5)
    titanic(sc, (-1.7, 0, 3.3), rotm(-.5 * math.pi + .18), b=1.1, rust=.5, fine=False, **BOW)
    titanic(sc, (-1.9, -.02, -5.4 + .9), rotm(-.5 * math.pi + .25 + math.pi * 0), b=1.0, rust=.4, fine=False, **STERN) if False else None
    titanic(sc, (1.6, -.02, -5.6), rotm(.5 * math.pi + .2, 0, .08), b=1.0, rust=.4, fine=False, **STERN)
    a, b_ = np.array([-1.4, .05, 2.4]), np.array([1.3, .05, -2.2])
    k = ease(min(1, max(0, (u + v - .2) * 1.2)))
    for j in range(int(26 * k)):
        sc.seg(a + (b_ - a) * j / 26, a + (b_ - a) * (j + .55) / 26, RED, 3)
    rg = np.random.default_rng(4)
    for j in range(70):
        p = [rg.normal(0, 1.3), -.3, rg.uniform(-2.5, 2.8)]; s = rg.uniform(.04, .12); sc.box(p, [s * 2, s, s], AMBER * .7, 1)
    if v == 0: cam = look_at(*orbit([0, 0, .3], lerp(15, 13, u), .25 + .2 * u, .95))
    else: cam = look_at(*orbit([.3, 0, -1.0], lerp(11, 10, u), 2.75 + .2 * u, .6))
    draw(img, sc, cam, fade=(7, 28)); snow(img, cam, t, 100, .3)


def sh_sinking(img, u, t, v, T):
    sc = Scene(); p = -.2 - .22 * u
    titanic(sc, (0, -.15 - .5 * u, 0), rotm(.55, p), b=1.1, fine=True)
    sea(sc, 0, t, 8, 34, 1.0)
    cam = look_at(*orbit([-.2, .3, 0], lerp(10.4, 9.4, u), .15 + .2 * u, .14))
    stars(img, cam, T, 1.2); draw(img, sc, cam, fade=(4, 18))


SOLE = [(-.5, 0), (-.46, .13), (-.3, .165), (-.1, .13), (.1, .14), (.3, .19), (.46, .15), (.55, .03), (.5, -.1), (.35, -.165), (.1, -.12), (-.1, -.11), (-.3, -.15), (-.46, -.12)]


def boot(sc, c, yaw, roll=0.0, s=1.0, b=1.0, mir=1):
    """Bottine montante à lacets, années 1910."""
    R = rotm(yaw, 0, roll); c = np.asarray(c, float); P = lambda q: np.asarray(q, float) @ R.T * s + c
    # sections horizontales : (hauteur, x arrière, x avant, demi-largeur)
    sec = [(.0, -.5, .55, 1.0), (.06, -.5, .56, 1.0), (.14, -.49, .54, .95), (.22, -.47, .42, .85), (.3, -.45, .26, .75), (.4, -.43, .12, .68), (.52, -.43, .06, .68), (.66, -.45, .06, .74), (.8, -.47, .07, .8)]
    rings = []
    for y, a, d, w in sec:
        rings.append([[a + (x + .5) / 1.05 * (d - a), y, z * w * mir] for x, z in SOLE])
    for i, r in enumerate(rings): sc.add(P(r), (WHITE if i in (0, 8) else AMBER) * b, 3 if i in (0, 8) else 1, closed=True)
    for j in range(len(SOLE)): sc.add(P([r[j] for r in rings]), GOLD * b * .6, 1)
    sc.add(P([[-.5, 0, .12], [-.5, -.1, .12], [-.22, -.1, .14], [-.2, 0, .15]]), WHITE * b, 2); sc.add(P([[-.5, 0, -.12], [-.5, -.1, -.12], [-.22, -.1, -.14], [-.2, 0, -.14]]), WHITE * b, 2)
    for k in range(6):
        y = .27 + .09 * k; x = np.interp(y, [.22, .3, .4, .52, .8], [.42, .26, .12, .06, .07]) + .01
        sc.add(P([[x - .06, y, -.08], [x, y + .04, 0], [x - .06, y + .07, .08]]), WHITE * b, 2); sc.add(P([[x - .06, y, .08], [x, y + .04, 0], [x - .06, y + .07, -.08]]), WHITE * b, 2)


def sh_shoes(img, u, t, v, T):
    sc = Scene(); floor(sc, -.16, 5, 34, .7)
    boot(sc, (-.1, .0, .42), -.45, 0, 1.0, 1.1); boot(sc, (.25, .12, -.6), .5, 1.3, 1.0, 1.0, -1)
    if v == 0: cam = look_at(*orbit([0, .25, 0], lerp(3.1, 2.5, ease(u)), .25 + .3 * u, .55))
    else: cam = look_at(*orbit([0, .2, 0], lerp(2.4, 3.4, ease(u)), -.1 - .3 * u, .7))
    draw(img, sc, cam, fade=(1.5, 8)); snow(img, cam, t, 130, .5, 3)


def sh_rusticles(img, u, t, v, T):
    sc = Scene(); rg = np.random.default_rng(31)
    for y in (1.6, 1.45, .2, -1.6): sc.seg([-3, y, 0], [3, y, 0], GOLD, 3)  # bordé de coque
    for x in np.arange(-3, 3.1, .5): sc.seg([x, 2.6, 0], [x, -2.6, 0], GOLD * .35, 1)
    for y in (1.52, .28, -1.52):
        for x in np.arange(-3, 3, .12): sc.seg([x, y, .01], [x + .02, y, .01], GOLD, 3)
    for x in (-1.6, 0, 1.6):
        for r in (.24, .3): sc.circle([x, .85, .01], r, WHITE * .8, 2, n=30, axis="z")
    grow = .55 + .45 * ease(min(1, (u + v) * .9))
    for k in range(34):
        x = -2.3 + 4.6 * (k + rg.uniform(-.3, .3)) / 33; top = rg.choice([1.45, .2]); L = rg.uniform(.5, 1.7) * grow; r0 = rg.uniform(.05, .11)
        n = 9; th = np.linspace(0, 6.283, 8)
        R_ = [r0 * (1 - (i / n) ** 1.5) * (1 + .35 * math.sin(i * 2.1 + k)) + .004 for i in range(n + 1)]
        C_ = [np.array([x + .03 * math.sin(i + k), top - L * i / n, .12 + .02 * math.cos(i * 1.3 + k)]) for i in range(n + 1)]
        for c_, rr in zip(C_, R_): sc.add([c_ + [rr * math.cos(a), 0, rr * math.sin(a)] for a in th], RUST * .9, 1)
        for a in th[:-1:2]: sc.add([c_ + [rr * math.cos(a), 0, rr * math.sin(a)] for c_, rr in zip(C_, R_)], RUST * 1.15, 2)
    germs(sc, t, 22, (0, 0, .7), (1.5, 1.5, .4), .04, 3, WHITE, .7)
    if v == 0: cam = look_at(*orbit([0, .3, 0], lerp(5.0, 3.8, ease(u)), .55 - .3 * u, -.12))
    else: cam = look_at(*orbit([.2, .1 - .4 * u, 0], 2.9 - .3 * u, -.65 + .3 * u, -.25))
    draw(img, sc, cam, fade=(2, 9)); snow(img, cam, t, 90, .4)


def sh_bacteria(img, u, t, v, T):
    sc = Scene(); germs(sc, t, 26, (0, 0, -2.2), (2.2, 3, 1.2), .3, 5, RUST, .55)
    bacillus(sc, (.35, 0, .2), 1.0, .5 + .25 * t * .4, .5, t, GOLD * 1.1)
    cam = look_at(*orbit([0, 0, 0], lerp(6.2, 4.7, ease(u)), .2 + .25 * u + .5 * v, .15))
    draw(img, sc, cam, fade=(2.5, 10)); snow(img, cam, t, 120, .4)


def sh_bathtub(img, u, t, v, T):
    sc = Scene(); k = ease(max(0, (u - .45) / .5)); rg = np.random.default_rng(9)
    sc.box([0, .6, 0], [3.4, 2.4, 2.4], GOLD * .45, 1, grid=6)
    th = np.linspace(0, 6.283, 33); parts = Scene()
    for y, r in ((.75, 1), (.7, .96), (.5, .92), (.25, .84), (.08, .7), (0, .5)):
        parts.add([[1.05 * r * math.copysign(abs(math.cos(a)) ** .75, math.cos(a)), y, .48 * r * math.copysign(abs(math.sin(a)) ** .8, math.sin(a))] for a in th], WHITE, 3 if y > .7 else 1)
    for a in th[:-1:2]:
        parts.add([[1.05 * r * math.copysign(abs(math.cos(a)) ** .75, math.cos(a)), y, .48 * r * math.copysign(abs(math.sin(a)) ** .8, math.sin(a))] for y, r in ((.75, 1), (.5, .92), (.25, .84), (.08, .7), (0, .5))], WHITE * .7, 1)
    for s in (-.12, .12): parts.add([[1.1, 0, s], [1.1, 1.25, s], [.95, 1.3, s], [.9, 1.15, s]], AMBER, 3)
    S, C, Wd = parts.arrays()
    for q, c_, w in zip(S, C, Wd):  # la baignoire se désagrège
        d = rg.uniform(-1, 1, 3) * [.5, .3, .5] * k + [0, -.9 * k * rg.uniform(.2, 1), 0]
        sc.seg(q[0] + d, q[1] + d, (C[0] * 0 + c_) * (1 - .8 * k) + RUST * .35 * k, int(w))
    for j in range(9):
        x = -1.6 + .4 * j; sc.seg([x, 1.8 - 1.3 * k * rg.uniform(.3, 1), -1.2], [x + .2, 1.8 - 1.0 * k * rg.uniform(.3, 1), 1.2], RUST * .9, 2)
    cam = look_at(*orbit([0, .45, 0], lerp(4.8, 4.0, u), .45 + .25 * u, .5))
    draw(img, sc, cam, fade=(2, 10)); snow(img, cam, t, 110, .45)


def sh_railing(img, u, t, v, T):
    sc = Scene(); floor(sc, -.32, 7, 26, .5); titanic(sc, b=1.0, rust=.9, rail=False, **BOW)
    k = min(1, max(0, (u - .2) / .6)); k2 = k * k; s = -1
    rx = np.linspace(3.45, 3.85, 6); piv = np.array([3.65, deck(3.65), s * hw(3.65)])
    R = rotm(.5 * k, .7 * k2, -1.5 * k); off = np.array([0, -.72 * k2, -.28 * k])
    P = lambda q: (np.asarray(q) - piv) @ R.T + piv + off
    for x in rx: sc.add(P([[x, deck(x), s * hw(x)], [x, deck(x) + .1, s * hw(x)]]), RED * 1.2, 3)
    for h in (.05, .1): sc.add(P([[x, deck(x) + h, s * hw(x)] for x in rx]), RED * 1.2, 3)
    cam = look_at(*orbit([3.55, .25, -.1], lerp(2.5, 1.9, u), math.pi - .95 + .25 * u, .28))
    draw(img, sc, cam, fade=(1, 7)); snow(img, cam, t, 140, .5, c=(3, 0, 0))


def sh_countdown(img, u, t, v, T):
    sc = Scene(); rg = np.random.default_rng(2); part = Scene()
    titanic(part, b=1.0, rust=.6, rail=False, fine=False, **BOW); S, C, Wd = part.arrays()
    k = ease(u) * .85; h = rg.uniform(0, 1, len(S)); dx = rg.uniform(-.25, .25, (len(S), 3))
    for q, c_, w, hh, d in zip(S, C, Wd, h, dx):
        a = min(1, max(0, (k - hh * .75) / .25))
        q2 = q + d * a; q2[:, 1] = q2[:, 1] * (1 - a) + (-.3) * a
        sc.seg(q2[0], q2[1], c_ * (1 - a) + RUST * .6 * a, int(w))
    floor(sc, -.34, 7, 26, .5)
    for j in range(60):  # cadran qui se vide
        a = 6.283 * j / 60; on = j / 60 > u
        sc.seg([2.2 + 2.2 * math.sin(a), -.3, 2.2 * math.cos(a)], [2.2 + 2.45 * math.sin(a), -.3, 2.45 * math.cos(a)], WHITE if on else RUST * .3, 3)
    cam = look_at(*orbit([2.2, 0, 0], 6.6 - .4 * u, .75 + .2 * u, .6))
    draw(img, sc, cam, fade=(3, 14)); snow(img, cam, t, 110, .4, c=(2, 0, 0))


def sh_final_wreck(img, u, t, v, T):
    sc = Scene(); floor(sc, -.32, 9, 30, .45); U = (u + v) / 2
    titanic(sc, b=lerp(1.15, .8, U)[()], rust=1.0, rail=False, **BOW)
    germs(sc, t, 34, (3.0, .4, .5), (1.4, .6, .7), .05, b=1.0)
    if v == 0: cam = look_at(*orbit([3.3, .2, 0], lerp(2.6, 3.8, ease(u)), 1.25 - .2 * u, .1))
    else: cam = look_at(*orbit([2.7, .15, 0], lerp(4.0, 5.4, ease(u)), .75 + .2 * u, .18 + .08 * u))
    draw(img, sc, cam, fade=(2, 12)); snow(img, cam, t, 170, .5, c=(3, 0, 0))
