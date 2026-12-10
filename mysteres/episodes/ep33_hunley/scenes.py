# Plans propres à l'épisode 33 : le sous-marin H. L. Hunley
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM, COPPER...)

SEA = np.array([0.85, 0.55, 0.20])      # BGR : bleu océan
DEEP = np.array([0.55, 0.32, 0.10])
RED33 = np.array([0.25, 0.30, 1.00])
BONE = np.array([0.80, 0.90, 0.95])
R33 = np.random.default_rng(33)
HL = 2.0      # demi-longueur de la coque
HR = 0.28     # rayon max


def hull_r(f):
    """rayon de la coque à la position f in [-1, 1] (bouts effilés)."""
    a = abs(f)
    return HR * (1.0 if a < 0.6 else max(0.0, math.cos((a - 0.6) / 0.4 * math.pi / 2)) ** 0.7)


def submarine(sc, c=(0, 0, 0), col=GOLD, b=1.0, tilt=0.0, cut=False, spar=True, rings=13):
    """Coque en cigare + 2 tourelles + hélice + gouvernail + perche."""
    c = np.asarray(c, float)
    ct, st = math.cos(tilt), math.sin(tilt)
    def P(x, y, z):
        return c + [x * ct - y * st, x * st + y * ct, z]
    th = np.linspace(0, 2 * math.pi, 20 if not cut else 11)
    if cut:
        th = np.linspace(0, math.pi, 11)  # moitié arrière seulement (vue en coupe)
    for k in range(rings):
        f = -0.97 + 1.94 * k / (rings - 1); r = hull_r(f)
        if r < 0.01: continue
        sc.add([P(f * HL, r * math.cos(a) * 1.15, -r * math.sin(a)) for a in th], col * b * 0.7, 1)
    fs = np.linspace(-1, 1, 40)
    for a in (np.linspace(0, math.pi, 5) if cut else np.linspace(0, 2 * math.pi, 8, endpoint=False)):
        sc.add([P(f * HL, hull_r(f) * math.cos(a) * 1.15, -hull_r(f) * math.sin(a)) for f in fs], col * b, 2 if a in (0,) else 1)
    for xt in (-0.55, 0.55):  # tourelles
        top = HR * 1.15
        pts = [P(xt + 0.17 * math.cos(a), top + 0.05, 0.11 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 14)]
        sc.add(pts, col * b, 2)
        for a in (0, math.pi):
            sc.seg(P(xt + 0.17 * math.cos(a), top + 0.05, 0), P(xt + 0.17 * math.cos(a), top - 0.08, 0), col * b, 1)
        sc.seg(P(xt - 0.17, top + 0.05, 0), P(xt + 0.17, top + 0.05, 0), col * b * 0.6, 1)
    # hélice + gouvernail (arrière = -x)
    hx = -HL * 1.02
    for a in np.linspace(0, 2 * math.pi, 4, endpoint=False):
        sc.seg(P(hx, 0, 0), P(hx, 0.22 * math.cos(a), 0.22 * math.sin(a)), WHITE * b * 0.8, 2)
    sc.circle(P(hx, 0, 0), 0.22, WHITE * b * 0.4, 1, n=24, axis="x")
    sc.add([P(hx - 0.08, 0.3, 0), P(hx - 0.32, 0.3, 0), P(hx - 0.32, -0.25, 0), P(hx - 0.08, -0.25, 0)], col * b * 0.8, 1)
    if spar:  # perche de 5 m vers l'avant, légèrement vers le bas
        a = P(HL * 0.95, -0.05, 0); e = P(HL * 0.95 + 1.7, -0.35, 0)
        sc.seg(a, e, COPPER * b, 2)
        sc.box(e + [0.08, 0, 0], [0.18, 0.13, 0.13], RED33 * b, 2)
    return P


def crewman(sc, x, y, z, col, skel=False, phase=0.0, b=1.0):
    """Homme assis, tourné vers +z (côté manivelle), bras vers l'axe."""
    h = 0.09
    head = [x, y + 0.26, z]
    sc.circle(head, 0.045, col * b, 1 if skel else 2, n=10, axis="z")
    sc.seg([x, y + 0.21, z], [x, y + 0.05, z], col * b, 2)               # dos
    sc.seg([x, y + 0.05, z], [x + 0.0, y + 0.05, z + 0.12], col * b, 2)  # cuisses
    sc.seg([x, y + 0.05, z + 0.12], [x, y - 0.08, z + 0.14], col * b, 2)
    hx = x + 0.04 * math.cos(phase); hy = y + 0.13 + 0.04 * math.sin(phase)
    sc.seg([x, y + 0.18, z], [hx, hy, z + 0.17], col * b, 2)            # bras
    if skel:
        for k in range(3):
            sc.seg([x - 0.03, y + 0.17 - 0.03 * k, z], [x + 0.03, y + 0.17 - 0.03 * k, z], col * b * 0.7, 1)


def crew_inside(sc, P, t, skel=False, b=1.0, spin=True):
    """Arbre de manivelle + 7 rameurs + le capitaine à l'avant."""
    y0 = -0.12
    sc.seg(P(-1.35, y0 + 0.13, 0.17), P(0.9, y0 + 0.13, 0.17), WHITE * b * 0.8, 2)
    for k in range(7):
        x = -1.25 + k * 0.3
        ph = (t * 4 + k) if spin else 0.6
        p = P(x, y0, 0)
        crewman(sc, p[0], p[1], p[2], (BONE if skel else GOLD), skel, ph, b)
        cx = P(x, y0 + 0.13, 0.17)
        sc.seg(cx, cx + [0.05 * math.cos(ph), 0.05 * math.sin(ph), 0], WHITE * b, 2)
    p = P(1.2, y0 + 0.05, 0)  # capitaine, sous la tourelle avant
    crewman(sc, p[0], p[1], p[2], (BONE if skel else WHITE), skel, 0.6, b)


def seabed(sc, y=-0.45, size=6, n=14, b=0.35, t=0.0):
    xs = np.linspace(-size, size, 40)
    for k in range(n):
        z = -size + 2 * size * k / (n - 1)
        sc.add(np.stack([xs, y + 0.05 * np.sin(xs * 1.3 + k * 0.9), np.full_like(xs, z)], 1), DEEP * b, 1)


def surface(sc, y=2.0, size=7, n=12, t=0.0, b=0.4):
    xs = np.linspace(-size, size, 50)
    for k in range(n):
        z = -size + 2 * size * k / (n - 1)
        sc.add(np.stack([xs, y + 0.06 * np.sin(xs * 1.5 + t * 1.5 + k), np.full_like(xs, z)], 1), SEA * b, 1)


def bubbles(sc, base, t, n=10, b=0.6, seed=0):
    rg = np.random.default_rng(seed)
    for k in range(n):
        ph = (t * 0.5 + rg.uniform()) % 1.0
        p = np.asarray(base, float) + [rg.uniform(-0.4, 0.4), ph * 2.2, rg.uniform(-0.3, 0.3)]
        sc.circle(p, 0.03 + 0.03 * ph, SEA * b * (1 - ph), 1, n=8, axis="z")


def ship(sc, c=(0, 0, 0), tilt=0.0, b=1.0, col=WHITE, L=3.6):
    """Sloop de guerre : coque + 3 mâts + vergues."""
    c = np.asarray(c, float); ct, st = math.cos(tilt), math.sin(tilt)
    def P(x, y, z):
        return c + [x * ct - y * st, x * st + y * ct, z]
    Wd = 0.55
    for f in np.linspace(-1, 1, 11):
        x = f * L / 2; w = Wd * (1 - f * f * 0.8); d = 0.5 * (1 - f * f * 0.5)
        sc.add([P(x, 0.3, -w / 2), P(x, -d, 0), P(x, 0.3, w / 2)], col * b * 0.6, 1)
    xs = np.linspace(-1, 1, 30)
    for side in (-1, 1):
        sc.add([P(xx * L / 2, 0.3 + 0.08 * xx * xx, side * Wd / 2 * (1 - xx * xx * 0.8)) for xx in xs], col * b, 2)
    sc.add([P(xx * L / 2, -0.5 * (1 - xx * xx * 0.5), 0) for xx in xs], col * b * 0.7, 1)
    for mx, mh in ((-1.0, 2.3), (0.1, 2.8), (1.1, 2.4)):
        sc.seg(P(mx, 0.3, 0), P(mx, 0.3 + mh, 0), col * b, 2)
        for k, yv in enumerate((0.9, 1.6, 2.2)):
            if yv < mh:
                hw = 0.55 - 0.13 * k
                sc.seg(P(mx, 0.3 + yv, -hw), P(mx, 0.3 + yv, hw), col * b * 0.7, 1)
    for k in range(-3, 4):  # sabords
        sc.box(P(k * 0.4, 0.12, Wd / 2), [0.08, 0.08, 0.01], AMBER * b, 1)
    return P


# ------------------------------------------------------------------ plans
def sh_hook_sub(img, u, t, v, T):
    sc = Scene(); seabed(sc, -0.45, 8, 16); bubbles(sc, [0.6, 0.2, 0], t, 8, seed=1)
    P = submarine(sc, (0, 0, 0), GOLD, 1.0, 0.0)
    e = ease(u)
    cam = look_at(*orbit([0, 0.05, 0], lerp(5.0, 3.0, e), lerp(0.5, 1.0, e), lerp(0.4, 0.2, e)))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 14))


def sh_hook_crew(img, u, t, v, T):
    sc = Scene(); seabed(sc, -0.45, 6, 12, 0.25)
    P = submarine(sc, (0, 0, 0), GOLD, 0.55, 0.0, cut=True, spar=False)
    crew_inside(sc, P, t, skel=False, b=1.0, spin=False)
    cam = look_at(*orbit([0, 0.05, 0], lerp(3.6, 2.9, ease(u)), 0.15 + 0.25 * u, 0.12))
    draw(img, sc, cam, fade=(1, 10))


def sh_charleston_map(img, u, t, v, T):
    sc = Scene()
    # côte stylisée (Charleston) + chenal du port
    zs = np.linspace(-7, 7, 60)
    coast = np.stack([-1.5 + 0.6 * np.sin(zs * 0.5) + 0.3 * np.sin(zs * 1.7), np.zeros_like(zs), zs], 1)
    sc.add(coast, GOLD, 2)
    for k in range(1, 5):
        sc.add(coast + [-0.5 * k, 0, 0], GOLD * (0.4 - 0.07 * k), 1)
    sc.add([[-1.4, 0, -0.5], [-0.6, 0, -0.3], [-0.3, 0, 0.0], [-0.6, 0, 0.35], [-1.4, 0, 0.5]], GOLD * 0.8, 1)
    sc.grid_plane(7, 14, -0.02, SEA * 0.18)
    # Housatonic au large (~4 milles) et trajet du Hunley
    hp = np.array([3.8, 0, -0.2])
    for a in np.linspace(0, math.pi, 1):
        pass
    sc.circle(hp, 0.25 + 0.08 * math.sin(t * 4), RED33, 2, n=24)
    sc.box(hp + [0, 0.15, 0], [0.6, 0.3, 0.18], WHITE, 2)
    sc.seg(hp + [-0.1, 0.3, 0], hp + [-0.1, 1.0, 0], WHITE, 2)
    sc.seg(hp + [0.15, 0.3, 0], hp + [0.15, 0.9, 0], WHITE, 2)
    pr = ease(min(1, u * 1.3))
    path = [lerp([-0.4, 0, 0.1], hp, s) + [0, 0, 0.6 * math.sin(s * math.pi)] for s in np.linspace(0, pr, 30)]
    sc.add(path, AMBER, 2)
    sc.circle(path[-1], 0.12, AMBER, 2, n=12)
    if v == 0:
        cam = look_at(lerp([0.5, 8.5, 5.5], [1.2, 7.0, 4.2], ease(u)), [1.0, 0, 0])
    else:
        cam = look_at(*orbit([2.5, 0, 0], 6.5, 1.0 + 0.3 * u, 0.7))
    draw(img, sc, cam, fade=(2, 18))


def sh_cutaway(img, u, t, v, T):
    sc = Scene()
    P = submarine(sc, (0, 0, 0), GOLD, 0.6, 0.0, cut=True, spar=False)
    crew_inside(sc, P, t, skel=False, b=1.0, spin=True)
    # cote 12 m
    sc.seg([-HL, -0.55, 0.4], [HL, -0.55, 0.4], WHITE * 0.7, 1)
    for x in (-HL, HL):
        sc.seg([x, -0.62, 0.4], [x, -0.48, 0.4], WHITE * 0.7, 1)
    if v == 0:
        cam = look_at(*orbit([0, 0, 0], lerp(4.4, 3.8, u), 0.05 + 0.3 * u, 0.25))
    else:
        cam = look_at(*orbit([-0.4, 0, 0], 2.4, -0.5 + 0.3 * u, 0.3))
    draw(img, sc, cam, fade=(1, 10))


def sh_sinkings(img, u, t, v, T):
    sc = Scene(); surface(sc, 2.2, 7, 12, t); seabed(sc, -2.2, 7, 12, 0.3)
    for k, (x0, z0, d) in enumerate(((-1.3, -0.8, 0.0), (1.3, 0.9, 0.25))):
        p = ease(min(1, max(0, (u - d) * 1.6)))
        y = lerp(1.9, -1.8, p)[()]
        submarine(sc, (x0, y, z0), GOLD if k == 0 else AMBER, 0.85, -0.35 * p, spar=False, rings=9)
        bubbles(sc, [x0, y + 0.3, z0], t, 6, 0.7, seed=k + 3)
    cam = look_at(*orbit([0, 0.1, 0], 6.6 - 0.8 * u, 0.7 + 0.2 * u, 0.12))
    draw(img, sc, cam, fade=(2, 16))


def sh_spar_attack(img, u, t, v, T):
    sc = Scene(); surface(sc, 0.0, 7, 12, t, 0.3)
    ship(sc, (2.6, 0.2, 0), 0.0, 0.9)
    e = ease(min(1, u * 1.25))
    xs = lerp(-2.6, -0.35, e)[()]
    sc_sub = submarine(sc, (xs, -0.35, 0.0), GOLD, 1.0, 0.0)
    if u > 0.82:  # impact
        r = (u - 0.82) * 6
        sc.circle([xs + HL * 0.95 + 1.8, -0.7, 0], r, WHITE * (1.2 - r * 0.5), 2, n=30, axis="z")
    if v == 0:
        cam = look_at(*orbit([0.6, 0.2, 0], 7.0, 0.25 + 0.15 * u, 0.12))
    else:
        cam = look_at(*orbit([1.2, -0.2, 0], 4.2, 1.1 - 0.2 * u, 0.05))
    draw(img, sc, cam, fade=(2, 16))


def sh_ship_sinks(img, u, t, v, T):
    sc = Scene(); surface(sc, 0.0, 7, 14, t, 0.4)
    e = ease(u)
    ship(sc, (0.4, lerp(0.2, -1.6, e)[()], 0), lerp(0.0, -0.32, e)[()], 1.0)
    bubbles(sc, [1.6, -0.6, 0], t, 14, 0.8, seed=7)
    if v == 0:
        cam = look_at(*orbit([0.4, 0.4, 0], 7.5, 0.45 + 0.2 * u, 0.18))
    else:
        cam = look_at(*orbit([0.4, 0.0, 0], 6.0, -0.6 + 0.2 * u, 0.05))
    draw(img, sc, cam, fade=(2, 16))


def sh_vanish(img, u, t, v, T):
    sc = Scene()
    b = lerp(1.0, 0.08, ease(u * 1.1))[()]
    submarine(sc, (0, -0.2 - 0.6 * u, 0), GOLD, b, -0.08 * u)
    surface(sc, 1.6, 7, 10, t, 0.25)
    cam = look_at(*orbit([0, -0.2, 0], 3.6 + 1.5 * u, 0.9, 0.35))
    draw(img, sc, cam, fade=(2, 14))


def sh_seabed_find(img, u, t, v, T):
    sc = Scene(); seabed(sc, -0.25, 6, 18, 0.5)
    # coque à moitié ensablée
    submarine(sc, (0, -0.25, 0), GOLD, 0.9, 0.06, spar=False)
    # faisceau de sonar qui balaie
    x = lerp(-3.5, 3.5, u)[()]
    sc.add([[x, -0.2, -3], [x, -0.2, 3]], WHITE, 2)
    sc.add([[x, -0.2, -3], [x, 3.5, 0], [x, -0.2, 3]], WHITE * 0.35, 1)
    sc.seg([-3, 3.4, 0], [3, 3.4, 0], SEA * 0.6, 1)  # surface à 9 m
    sc.seg([2.6, -0.25, 1.2], [2.6, 3.4, 1.2], AMBER * 0.7, 1)
    cam = look_at(*orbit([0, 0.5, 0], 5.2, 0.8 + 0.3 * u, 0.35))
    draw(img, sc, cam, fade=(2, 16))


def sh_raise(img, u, t, v, T):
    sc = Scene(); surface(sc, 2.2, 7, 12, t, 0.4); seabed(sc, -0.6, 7, 12, 0.3)
    y = lerp(-0.2, 2.6, ease(u))[()]
    submarine(sc, (0, y, 0), GOLD, 1.0, 0.0, spar=False, rings=11)
    # cadre de levage + élingues
    ty = y + 0.9
    sc.box([0, ty, 0], [4.2, 0.12, 0.6], WHITE, 2, grid=6)
    for k in range(-3, 4):
        x = k * 0.55
        sc.seg([x, ty - 0.06, 0], [x, y + 0.05, 0], WHITE * 0.6, 1)
    sc.seg([0, ty, 0], [0, 7, 0], WHITE * 0.8, 2)
    cam = look_at(*orbit([0, 1.4, 0], 7.0, 0.5 + 0.2 * u, 0.12))
    draw(img, sc, cam, fade=(2, 16))


def sh_skeletons(img, u, t, v, T):
    sc = Scene()
    P = submarine(sc, (0, 0, 0), GOLD, 0.45, 0.0, cut=True, spar=False)
    crew_inside(sc, P, t, skel=True, b=1.0, spin=False)
    # pompes (à l'avant et à l'arrière), en rouge
    for x in (-1.6, 1.55):
        sc.box([x, -0.15, 0.05], [0.08, 0.22, 0.08], RED33, 2)
        sc.seg([x, -0.04, 0.05], [x + 0.12, 0.02, 0.05], RED33, 2)
    if v == 0:
        cam = look_at(*orbit([lerp(-0.8, 0.8, u)[()], 0, 0], 2.3, 0.2, 0.15))
    elif v == 1:
        cam = look_at(*orbit([0, 0, 0], 3.9, -0.2 + 0.3 * u, 0.4))
    else:
        cam = look_at(*orbit([0.9, 0.05, 0], 1.8, 0.6 - 0.3 * u, 0.2))
    draw(img, sc, cam, fade=(1, 10))


COIN_TXT = None


def sh_coin(img, u, t, v, T):
    sc = Scene()
    R = 1.0
    # pièce bombée par l'impact : disque déformé
    def pt(r, a):
        d = 0.28 * math.exp(-((r * math.cos(a) - 0.2) ** 2 + (r * math.sin(a) + 0.1) ** 2) / 0.15)
        return [r * math.cos(a), r * math.sin(a), -d]
    for r in np.linspace(0.15, R, 7):
        sc.add([pt(r, a) for a in np.linspace(0, 2 * math.pi, 48)], GOLD * (1.2 if r == R else 0.6), 2 if r == R else 1)
    sc.add([pt(R, a) + np.array([0, 0, 0.1]) for a in np.linspace(0, 2 * math.pi, 48)], GOLD * 0.8, 1, closed=True)
    for a in np.linspace(0, 2 * math.pi, 16, endpoint=False):
        sc.seg(pt(R, a), np.array(pt(R, a)) + [0, 0, 0.1], GOLD * 0.6, 1)
    # lignes gravées (4 lignes)
    for k, wdt in enumerate((0.45, 0.6, 0.7, 0.3)):
        y = 0.38 - k * 0.24
        xs = np.linspace(-wdt, wdt, 18)
        sc.add([[x, y + 0.02 * math.sin(x * 25 + k), 0.03] for x in xs], WHITE * 0.85, 1)
    # cratère d'impact
    sc.circle([0.2, -0.1, -0.28], 0.1, AMBER, 2, n=16, axis="z")
    # balle qui arrive (v == 0)
    if v == 0:
        bz = lerp(4.0, 0.0, ease(min(1, u * 1.5)))[()]
        sc.circle([0.2, -0.1, bz + 0.15], 0.07, WHITE, 2, n=12, axis="z")
        sc.seg([0.2, -0.1, bz + 0.15], [0.2, -0.1, bz + 0.6], WHITE * 0.5, 1)
    a = (0.5 if v == 0 else -0.4) + 0.4 * u
    cam = look_at(*orbit([0, 0, 0], lerp(3.6, 3.0, u), a, 0.2))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(1, 10))


def sh_blast_wave(img, u, t, v, T):
    sc = Scene()
    P = submarine(sc, (0, 0, 0), GOLD, 0.8, 0.0, spar=True, rings=11)
    crew_inside(sc, P, t, skel=False, b=0.6, spin=False)
    src = np.array([HL * 0.95 + 1.78, -0.35, 0])
    for k in range(4):
        r = ((u * 2.2 + k * 0.25) % 1.0) * 4.5
        a = max(0.0, 1.0 - r / 4.5)
        sc.circle(src, r, WHITE * a * 1.2, 2, n=48, axis="z")
        sc.circle(src, r, AMBER * a * 0.6, 1, n=48, axis="y")
    if v == 0:
        cam = look_at(*orbit([0.8, 0, 0], 6.2, 0.3 + 0.2 * u, 0.25))
    else:
        cam = look_at(*orbit([0.3, 0, 0], 4.4, -0.5 + 0.2 * u, 0.4))
    draw(img, sc, cam, fade=(2, 14))


def sh_unsolved(img, u, t, v, T):
    sc = Scene(); seabed(sc, -0.5, 5, 10, 0.25)
    submarine(sc, (0, 0, 0), GOLD, 0.9, 0.0, spar=False)
    # plan de scan qui traverse la coque
    x = lerp(-2.2, 2.2, (u * 1.3) % 1.0)[()]
    sc.add([[x, -0.5, -0.6], [x, 0.6, -0.6], [x, 0.6, 0.6], [x, -0.5, 0.6]], WHITE, 2, closed=True)
    # point d'interrogation flottant
    q = [[0.25 * math.cos(a), 1.3 + 0.25 * math.sin(a), 0] for a in np.linspace(math.pi * 0.9, -math.pi * 0.5, 16)]
    q += [[0.0, 0.95, 0], [0.0, 0.8, 0]]
    sc.add(q, AMBER, 3); sc.circle([0, 0.62, 0], 0.04, AMBER, 3, n=10, axis="z")
    cam = look_at(*orbit([0, 0.3, 0], 3.8, 0.5 + 0.4 * u, 0.2))
    draw(img, sc, cam, fade=(2, 14))


def sh_final_sub(img, u, t, v, T):
    sc = Scene(); seabed(sc, -0.45, 7, 14, 0.25)
    P = submarine(sc, (0, 0, 0), GOLD, lerp(0.7, 0.35, u)[()], 0.0, cut=True, spar=False)
    crew_inside(sc, P, t, skel=False, b=lerp(1.0, 0.5, u)[()], spin=False)
    cam = look_at(*orbit([0, 0, 0], lerp(2.4, 5.0, ease(u)), 0.2 + 0.3 * u, lerp(0.1, 0.4, u)))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 14))
