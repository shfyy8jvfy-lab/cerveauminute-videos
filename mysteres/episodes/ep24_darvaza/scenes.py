# Plans propres à l'épisode 24 : le cratère de Darvaza, « porte de l'enfer »
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM...)

FIRE = np.array([0.10, 0.40, 1.00])     # BGR : orange incandescent
HOT = np.array([0.55, 0.85, 1.00])      # jaune presque blanc
RED = np.array([0.15, 0.20, 1.00])
GAS = np.array([0.85, 0.80, 0.55])      # bleu-vert pâle (gaz)
SAND = GOLD * 0.35
R24 = np.random.default_rng(24)
FL = R24.uniform(0, 1, (400, 4))         # positions / phases des flammes
GP = R24.uniform(-1, 1, (300, 3))

CR = 1.3      # rayon du cratère (≈ 35 m)
CD = 0.85     # profondeur (≈ 30 m, un peu exagérée)


def _rim(a):
    return CR * (1 + 0.06 * math.sin(3 * a + 1) + 0.04 * math.sin(7 * a))


def desert(sc, size=6.0, n=26, b=1.0, hole=True):
    """sol du désert : lignes de dunes ondulées, interrompues au-dessus du cratère."""
    for i in range(n + 1):
        z = -size + 2 * size * i / n
        xs = np.linspace(-size, size, 90)
        ys = 0.06 * np.sin(xs * 1.3 + z * 0.7) + 0.04 * np.sin(xs * 0.5 - z)
        ys = ys * np.clip((np.hypot(xs, z) - CR) / 1.5, 0, 1)
        P = np.stack([xs, ys, np.full_like(xs, z)], 1)
        keep = np.hypot(xs, z) > CR * 1.08 if hole else np.ones(len(xs), bool)
        # découpe en morceaux continus
        start = None
        for k in range(len(xs) + 1):
            if k < len(xs) and keep[k]:
                if start is None: start = k
            elif start is not None:
                if k - start > 1: sc.add(P[start:k], SAND * b, 1)
                start = None


def crater(sc, depth=CD, b=1.0, n_r=6):
    """cratère : bord irrégulier, parois en anneaux concentriques, fond plat."""
    N = 72
    for k in range(n_r + 1):
        f = k / n_r
        y = -depth * f ** 0.8
        P = []
        for j in range(N):
            a = 2 * math.pi * j / N
            r = _rim(a) * (1 - 0.35 * f)
            P.append([r * math.cos(a), y, r * math.sin(a)])
        sc.add(P, (GOLD if k == 0 else AMBER * 0.8) * b * (1 - 0.3 * f), 3 if k == 0 else 1, closed=True)
    for j in range(0, N, 4):
        a = 2 * math.pi * j / N
        P = []
        for k in range(n_r + 1):
            f = k / n_r
            P.append([_rim(a) * (1 - 0.35 * f) * math.cos(a), -depth * f ** 0.8, _rim(a) * (1 - 0.35 * f) * math.sin(a)])
        sc.add(P, AMBER * 0.5 * b, 1)
    # fond : petite grille de roche
    rf = CR * 0.62
    for x in np.linspace(-rf, rf, 7):
        h = math.sqrt(max(rf * rf - x * x, 0))
        sc.seg([x, -depth, -h], [x, -depth, h], AMBER * 0.3 * b, 1)
        sc.seg([-h, -depth, x], [h, -depth, x], AMBER * 0.3 * b, 1)


def flames(sc, T, amt=1.0, depth=CD, n=170, hmax=0.55):
    """langues de feu sur les parois et le fond, qui vacillent."""
    if amt <= 0.01: return
    m = int(n * min(1.0, 0.25 + 0.75 * amt))
    for k in range(m):
        fr, a0, ph, sz = FL[k]
        a = 2 * math.pi * a0
        f = fr ** 0.6
        r = _rim(a) * (1 - 0.35 * f) * (0.97 if f < 0.98 else fr * 0.95)
        if k % 3 == 0:  # fond
            rr = CR * 0.6 * math.sqrt(fr); base = np.array([rr * math.cos(a), -depth, rr * math.sin(a)])
        else:
            base = np.array([r * math.cos(a), -depth * f ** 0.8, r * math.sin(a)])
        flick = 0.55 + 0.45 * math.sin(T * (7 + 5 * sz) + 6.28 * ph)
        h = hmax * amt * (0.4 + 0.8 * sz) * flick
        if h < 0.02: continue
        P = []
        for q in np.linspace(0, 1, 6):
            dx = 0.05 * math.sin(T * 9 + 10 * q + 6.28 * ph) * q
            P.append(base + [dx, h * q, 0.5 * dx])
        P = np.array(P)
        for i in range(len(P) - 1):
            q = i / (len(P) - 1)
            col = lerp(HOT, FIRE, q)
            sc.seg(P[i], P[i + 1], col * (1.1 - 0.6 * q) * min(1.0, 0.4 + amt), 2 if q < 0.4 else 1)


def glow_ring(sc, T, amt):
    """halo lumineux au-dessus du cratère."""
    for k in range(3):
        sc.circle([0, 0.05 + 0.12 * k, 0], CR * (1.02 + 0.05 * k), FIRE * amt * (0.5 - 0.13 * k), 1, n=60)


def derrick(sc, base, h=1.6, col=GOLD, b=1.0, R=None):
    """tour de forage en treillis ; R = matrice de rotation autour de la base."""
    base = np.asarray(base, float)
    R = np.eye(3) if R is None else R
    w0, w1 = 0.35, 0.07
    L = lambda x, y, z: base + R @ np.array([x, y, z])
    legs = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for sx, sz in legs:
        sc.seg(L(sx * w0, 0, sz * w0), L(sx * w1, h, sz * w1), col * b, 2)
    for k in range(7):
        y0, y1 = h * k / 7, h * (k + 1) / 7
        wa, wb = lerp(w0, w1, k / 7)[()], lerp(w0, w1, (k + 1) / 7)[()]
        sq = [L(sx * wa, y0, sz * wa) for sx, sz in legs]
        sc.add(sq, col * 0.6 * b, 1, closed=True)
        sq2 = [L(sx * wb, y1, sz * wb) for sx, sz in legs]
        for i in range(4):
            sc.seg(sq[i], sq2[(i + 1) % 4], col * 0.35 * b, 1)
    sc.seg(L(0, h, 0), L(0, h + 0.15, 0), col * b, 2)
    sc.box(base + R @ np.array([0.6, 0.12, 0]), [0.45, 0.24, 0.3], col * 0.7 * b, 1)


def gas_wisps(sc, T, amt=1.0, n=90, y0=-CD):
    for k in range(n):
        p = GP[k]
        ph = (T * 0.25 + (p[0] + 1) / 2) % 1.0
        r = CR * 0.55 * abs(p[1]) * (1 + 0.6 * ph)
        a = math.pi * p[2] + 0.6 * ph
        y = y0 + ph * 2.6
        q = np.array([r * math.cos(a), y, r * math.sin(a)])
        al = amt * math.sin(math.pi * ph)
        sc.seg(q, q + [0.04 * math.sin(T + k), 0.12, 0], GAS * al * 0.8, 1)


def figure(sc, pos, s=0.16, col=WHITE, b=1.0, step=0.0):
    """silhouette schématique en combinaison (pas de visage)."""
    p = np.asarray(pos, float)
    sc.box(p + [0, 1.25 * s, 0], [0.55 * s, 0.9 * s, 0.35 * s], col * b, 2)        # torse
    sc.circle(p + [0, 2.0 * s, 0], 0.28 * s, col * b, 2, n=16, axis="z")            # casque
    sc.circle(p + [0, 2.0 * s, 0.01], 0.18 * s, HOT * b * 0.7, 1, n=12, axis="z")  # visière
    sc.box(p + [0, 1.35 * s, -0.3 * s], [0.4 * s, 0.6 * s, 0.2 * s], col * 0.6 * b, 1)  # bouteille d'air
    for sx in (-1, 1):
        sw = 0.25 * s * math.sin(step) * sx
        sc.seg(p + [sx * 0.15 * s, 0.8 * s, 0], p + [sx * 0.18 * s, 0, sw], col * b, 2)       # jambes
        sc.seg(p + [sx * 0.3 * s, 1.6 * s, 0], p + [sx * 0.45 * s, 0.95 * s, -sw], col * b, 2)  # bras


# ---------------------------------------------------------------- plans
def sh_hook_crater(img, u, t, v, T):
    sc = Scene(); desert(sc); crater(sc); flames(sc, T, 1.0); glow_ring(sc, T, 1.0)
    cams = [(lerp(7.5, 4.2, ease(u))[()], 0.3 + 0.25 * u, lerp(0.75, 0.55, u)[()]),
            (3.9 - 0.4 * u, 1.6 + 0.3 * u, 0.5), (4.2, -0.8 + 0.3 * u, 0.7)]
    d, az, el = cams[v % 3]
    cam = look_at(*orbit([0, -0.35, 0], d, az, el))
    stars(img, cam, T, 0.7); draw(img, sc, cam, fade=(2, 16))


def sh_map_desert(img, u, t, v, T):
    sc = Scene()
    # vue aérienne : la capitale au sud, le cratère au nord
    sc.grid_plane(9, 18, 0, DIM * 0.35)
    for z in np.linspace(-8, 8, 22):
        xs = np.linspace(-9, 9, 70)
        sc.add(np.stack([xs, 0.08 * np.sin(xs * 0.8 + z), z + 0.4 * np.sin(xs * 0.3 + z)], 1), SAND * 0.9, 1)
    cap = np.array([1.2, 0, 4.2]); cra = np.array([-0.6, 0, -4.2])
    for i in range(9):  # petite ville
        x, z = (i % 3 - 1) * 0.35, (i // 3 - 1) * 0.35
        sc.box(cap + [x, 0.12 + 0.05 * (i % 2), z], [0.22, 0.24 + 0.1 * (i % 2), 0.22], GOLD * 0.8, 1)
    n = int(40 * ease(min(1, u * 1.4)))
    for k in range(n):
        if k % 2: continue
        sc.seg(lerp(cap, cra, k / 40) + [0, 0.05, 0], lerp(cap, cra, (k + 1) / 40) + [0, 0.05, 0], WHITE * 0.8, 2)
    pul = 0.6 + 0.4 * math.sin(T * 5)
    for k in range(4):
        sc.circle(cra + [0, 0.05, 0], 0.4 + 0.35 * k + 0.2 * pul, FIRE * (1.2 - 0.25 * k), 2 if k == 0 else 1, n=40)
    cam = look_at(*orbit(lerp([0.4, 0, 0.8], [-0.2, 0, -1.5], ease(u)), lerp(12.5, 10.0, ease(u)), 0.15 + 0.1 * v, 0.95))
    draw(img, sc, cam, fade=(4, 24))


def sh_gate(img, u, t, v, T):
    sc = Scene(); desert(sc, 5, 20); crater(sc); flames(sc, T, 1.3, hmax=0.7); glow_ring(sc, T, 1.3)
    cam = look_at(*orbit([0, -0.5, 0], lerp(3.6, 3.0, u), 2.4 + 0.35 * u + 0.8 * v, 0.62))
    stars(img, cam, T, 0.8); draw(img, sc, cam, fade=(1, 12))


def sh_rig_collapse(img, u, t, v, T):
    sc = Scene(); desert(sc, 5, 20, hole=u > 0.35)
    c = ease((u - 0.35) / 0.4)
    if c > 0: crater(sc, depth=CD * c, b=c)
    fall = ease((u - 0.45) / 0.45)
    a = 0.9 * fall
    Rz = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    derrick(sc, [0.15, -CD * 0.8 * fall, 0], h=1.8, R=Rz)
    for k in range(int(40 * c)):  # poussière / débris
        p = GP[k]
        q = np.array([p[0] * CR, 0.3 * abs(p[1]) * (1 - fall) - CD * 0.5 * fall * abs(p[2]), p[2] * CR])
        sc.seg(q, q + [0.03, 0.03, 0], SAND * 2, 2)
    cam = look_at(*orbit([0, 0.4 - 0.5 * c, 0], 5.4 - 0.4 * u, 0.5 + 0.3 * u + 0.6 * v, 0.35 + 0.15 * c))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 14))


def sh_pit_gas(img, u, t, v, T):
    sc = Scene(); desert(sc); crater(sc)
    gas_wisps(sc, T, amt=ease(u * 2), n=140)
    # règle de profondeur
    x = CR * 1.12
    sc.seg([x, 0, 0], [x, -CD, 0], HOT, 3)
    for y in (0, -CD):
        sc.seg([x - 0.12, y, 0], [x + 0.12, y, 0], HOT, 3)
    cam = look_at(*orbit([0, -0.2, 0], 4.6 - 0.3 * u, 0.15 + 0.3 * u - 0.5 * v, 0.28))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 14))


def sh_ignite(img, u, t, v, T):
    sc = Scene(); desert(sc); crater(sc)
    gas_wisps(sc, T, amt=1 - ease((u - 0.35) / 0.3), n=100)
    if u < 0.4:  # une torche lancée dans le gouffre
        k = ease(u / 0.4)
        p = lerp([CR * 1.4, 0.8, 0.3], [0.1, -CD * 0.9, 0], k)
        sc.circle(p, 0.06, HOT, 2, n=10, axis="z"); sc.circle(p, 0.12, FIRE, 1, n=14, axis="z")
        sc.seg(p, p + [0.25, 0.2, 0], FIRE * 0.6, 1)
    f = ease((u - 0.35) / 0.35)
    flames(sc, T, f); glow_ring(sc, T, f)
    cam = look_at(*orbit([0, -0.3, 0], 5.0 - 0.6 * u, -0.4 + 0.3 * u + 0.5 * v, 0.45))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 14))


def sh_burning(img, u, t, v, T):
    sc = Scene(); desert(sc); crater(sc); flames(sc, T, 1.1); glow_ring(sc, T, 1.1)
    # cadran du temps qui file : les années défilent autour du cratère
    R = CR * 1.9
    for k in range(60):
        a = 2 * math.pi * k / 60 + T * 1.5
        l = 0.25 if k % 5 == 0 else 0.1
        sc.seg([R * math.cos(a), 0.02, R * math.sin(a)], [(R + l) * math.cos(a), 0.02, (R + l) * math.sin(a)], GOLD * 0.8, 2 if k % 5 == 0 else 1)
    a = -T * 3
    sc.seg([0, 0.05, 0], [R * 0.95 * math.cos(a), 0.05, R * 0.95 * math.sin(a)], WHITE * 0.6, 1)
    cam = look_at(*orbit([0, -0.2, 0], lerp(5.5, 6.5, u), 0.8 + 0.2 * u, 0.85))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 16))


def sh_archives(img, u, t, v, T):
    sc = Scene()
    for col_i, x in enumerate((-0.75, 0.75)):   # deux armoires de classement
        sc.box([x, 1.2, 0], [1.2, 2.4, 1.0], GOLD, 2)
        for d in range(4):
            y = 0.3 + 0.6 * d
            k = col_i * 4 + d
            o = ease(u * 3 - k * 0.3) * 0.8
            cz = 0.5 + o / 2
            sc.box([x, y, cz - 0.5 + 0.0], [1.0, 0.5, 1.0], AMBER * (0.5 + 0.5 * (o > 0.1)), 1)
            sc.box([x, y, 0.5 + o], [1.05, 0.52, 0.03], GOLD * 0.9, 2)
            sc.seg([x - 0.15, y, 0.53 + o], [x + 0.15, y, 0.53 + o], WHITE * 0.8, 2)
            if o > 0.3:  # tiroir vide : juste un fond
                sc.add([[x - 0.45, y - 0.2, 0.05 + o], [x + 0.45, y - 0.2, 0.05 + o],
                        [x + 0.45, y - 0.2, 0.45 + o], [x - 0.45, y - 0.2, 0.45 + o]], RED * 0.7, 1, closed=True)
    sc.grid_plane(4, 16, 0, DIM * 0.4)
    cam = look_at(*orbit([0, 1.2, 0.3], 5.6 - 0.5 * u, 0.45 * (1 if v % 2 else -1) + 0.15 * u, 0.15))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 14))


def sh_timeline(img, u, t, v, T):
    sc = Scene()
    x0, x1 = -3.0, 3.0
    yr = lambda y: x0 + (x1 - x0) * (y - 1950) / 80
    sc.seg([x0, 0, 0], [x1, 0, 0], GOLD, 2)
    for y in range(1950, 2031, 10):
        sc.seg([yr(y), -0.15, 0], [yr(y), 0.15, 0], GOLD * 0.8, 2)
    for y in range(1950, 2031, 2):
        sc.seg([yr(y), -0.06, 0], [yr(y), 0.06, 0], GOLD * 0.4, 1)
    # 1971 : version officielle, en pointillés et barrée
    a = yr(1971)
    for k in range(8):
        if k % 2 == 0: sc.seg([a, 0.2 + 0.15 * k, 0], [a, 0.2 + 0.15 * (k + 1), 0], WHITE * 0.5, 2)
    sc.seg([a - 0.25, 1.1, 0], [a + 0.25, 1.5, 0], RED, 3); sc.seg([a - 0.25, 1.5, 0], [a + 0.25, 1.1, 0], RED, 3)
    # années 1960 : effondrement (cratère miniature), années 1980 : feu
    p60 = ease(u * 2.2); p80 = ease(u * 2.2 - 1.0)
    if p60 > 0:
        sc.add([[yr(1960), 0.02, 0.05], [yr(1970), 0.02, 0.05]], AMBER * p60 * 1.4, 6)
        c = np.array([yr(1965), -1.3, 0])
        for k in range(4):
            sc.circle(c + [0, -0.15 * k, 0], 0.55 - 0.1 * k, AMBER * p60, 2 if k == 0 else 1, n=40)
    if p80 > 0:
        sc.add([[yr(1980), 0.02, 0.05], [yr(1990), 0.02, 0.05]], FIRE * p80 * 1.4, 6)
        c = np.array([yr(1985), -1.3, 0])
        for k in range(4):
            sc.circle(c + [0, -0.15 * k, 0], 0.55 - 0.1 * k, AMBER * p80, 2 if k == 0 else 1, n=40)
        for k in range(14):
            ph = FL[k, 2]; aa = 2 * math.pi * FL[k, 1]
            h = 0.5 * p80 * (0.5 + 0.5 * math.sin(T * 8 + 6 * ph))
            b0 = c + [0.4 * math.cos(aa), -0.3, 0.4 * math.sin(aa)]
            sc.seg(b0, b0 + [0.03 * math.sin(T * 9 + k), h, 0], HOT, 2)
    cam = look_at(*orbit([lerp(-0.8, 0.6, u)[()], -0.5, 0], 5.0, 0.25 * math.sin(T * 0.3) + 0.15 * v, 0.2))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 16))


def _cutaway(sc, T, amt=0.9):
    """coupe du cratère (demi-cratère) pour voir la descente."""
    N = 40
    for k in range(7):
        f = k / 6; y = -CD * f ** 0.8
        P = []
        for j in range(N + 1):
            a = math.pi + math.pi * j / N
            r = _rim(a) * (1 - 0.35 * f)
            P.append([r * math.cos(a), y, r * math.sin(a)])
        sc.add(P, AMBER * (0.9 - 0.3 * f), 2 if k == 0 else 1)
    for j in range(0, N + 1, 4):
        a = math.pi + math.pi * j / N
        P = [[_rim(a) * (1 - 0.35 * f) * math.cos(a), -CD * f ** 0.8, _rim(a) * (1 - 0.35 * f) * math.sin(a)] for f in np.linspace(0, 1, 7)]
        sc.add(P, AMBER * 0.45, 1)
    sc.seg([-CR * 0.65, -CD, 0], [CR * 0.65, -CD, 0], AMBER * 0.8, 2)
    flames(sc, T, amt, n=120)


def sh_descent(img, u, t, v, T):
    sc = Scene(); _cutaway(sc, T, 0.8)
    top = np.array([-CR * 1.05, 0.9, -0.2])
    sc.seg([-CR * 1.4, 0, -0.2], top, GOLD, 2); sc.seg([-CR * 0.8, 0, -0.2], top, GOLD, 2)  # trépied
    k = ease((u + v) / 2.2)
    p = lerp([-CR * 0.95, 0.1, -0.2], [-CR * 0.45, -CD, -0.2], k)
    sc.seg(top, p + [0, 0.42, 0], WHITE, 2)      # corde
    figure(sc, p, 0.27, WHITE, 1.0, step=T * 2)
    cam = look_at(*orbit(lerp([-0.6, 0.0, 0], [-0.5, -0.5, 0], k), 3.4, 0.25 + 0.35 * v - 0.2 * u, 0.2))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(1, 12))


def sh_first_step(img, u, t, v, T):
    sc = Scene(); crater(sc); flames(sc, T, 0.8, n=150)
    p = np.array([0.0, -CD, 0.0])
    figure(sc, p, 0.22, WHITE, 1.0, step=T * 3)
    for k in range(4):  # empreintes de pas qui apparaissent
        if u * 4 > k:
            q = p + [0.1 * (-1) ** k, 0.005, 0.18 + 0.16 * k]
            sc.add([q + [-0.04, 0, -0.06], q + [0.04, 0, -0.06], q + [0.04, 0, 0.06], q + [-0.04, 0, 0.06]], HOT, 2, closed=True)
    pul = 0.5 + 0.5 * math.sin(T * 3)
    sc.circle(p + [0, 0.01, 0], 0.4 + 0.1 * pul, WHITE * 0.5, 1, n=40)
    cam = look_at(*orbit(p + [0, 0.25, 0], lerp(2.4, 1.8, u), 0.3 + 0.4 * u + 1.2 * v, 0.35))
    draw(img, sc, cam, fade=(1, 10))


def _capsule(sc, c, ang, L, r, col, w=2):
    c = np.asarray(c, float)
    d = np.array([math.cos(ang), math.sin(ang), 0]); nrm = np.array([-d[1], d[0], 0])
    a, b = c - d * L / 2, c + d * L / 2
    sc.seg(a + nrm * r, b + nrm * r, col, w); sc.seg(a - nrm * r, b - nrm * r, col, w)
    for end, sgn in ((b, 1), (a, -1)):
        P = [end + (d * sgn * math.cos(th) + nrm * math.sin(th)) * r for th in np.linspace(-math.pi / 2, math.pi / 2, 9)]
        sc.add(P, col, w)


def sh_bacteria(img, u, t, v, T):
    sc = Scene()
    # lentille de microscope
    for k in range(3):
        sc.circle([0, 0, 0], 2.0 + 0.08 * k, GOLD * (0.9 - 0.25 * k), 2 if k == 0 else 1, n=90, axis="z")
    for x in np.linspace(-2, 2, 11):
        h = math.sqrt(max(4 - x * x, 0))
        sc.seg([x, -h, -0.05], [x, h, -0.05], DIM * 0.5, 1); sc.seg([-h, x, -0.05], [h, x, -0.05], DIM * 0.5, 1)
    n = int(14 + 18 * ease(u * 1.5))
    for k in range(n):
        p = GP[k]
        c = np.array([1.5 * p[0] + 0.1 * math.sin(T * 0.8 + k), 1.5 * p[1] + 0.1 * math.cos(T * 0.7 + k), 0])
        if np.linalg.norm(c) > 1.75: c *= 1.6 / np.linalg.norm(c)
        col = lerp(FIRE, HOT, (k % 5) / 4)[()]
        _capsule(sc, c, 3 * p[2] + 0.3 * math.sin(T + k), 0.35, 0.08, col, 2)
    # chaleur : fines vagues qui montent derrière
    for k in range(6):
        y = -2 + ((T * 0.4 + k / 6) % 1) * 4
        xs = np.linspace(-1.5, 1.5, 30)
        sc.add(np.stack([xs, y + 0.06 * np.sin(xs * 5 + T * 3), np.full(30, -0.3)], 1), FIRE * 0.25, 1)
    cam = look_at(*orbit([0, 0, 0], lerp(6.8, 5.6, ease(u)), 0.15 * math.sin(T * 0.4) + 0.12 * v, 0.05))
    draw(img, sc, cam, fade=(2, 16))


def sh_order(img, u, t, v, T):
    sc = Scene(); desert(sc); crater(sc); flames(sc, T, 1.0); glow_ring(sc, T, 1.0)
    # viseur qui se verrouille sur le cratère
    k = ease(u * 1.5)
    R = lerp(3.2, 1.7, k)[()]
    sc.circle([0, 0.08, 0], R, RED * (0.5 + 0.5 * k), 2, n=80)
    sc.circle([0, 0.08, 0], R * 1.12, RED * 0.4, 1, n=80)
    for a in (0, math.pi / 2, math.pi, 3 * math.pi / 2):
        sc.seg([R * 0.8 * math.cos(a), 0.08, R * 0.8 * math.sin(a)], [R * 1.3 * math.cos(a), 0.08, R * 1.3 * math.sin(a)], RED, 3)
    cam = look_at(*orbit([0, -0.2, 0], 6.6 - 0.6 * u, 0.6 + 0.3 * u + 0.5 * v, 1.0))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 16))


def sh_wells(img, u, t, v, T):
    sc = Scene(); desert(sc, 7, 28); crater(sc)
    f = lerp(1.0, 0.33, ease(u))[()]
    flames(sc, T, f); glow_ring(sc, T, f)
    for i in range(5):
        a = 2 * math.pi * i / 5 + 0.4
        w = np.array([3.6 * math.cos(a), 0, 3.6 * math.sin(a)])
        derrick(sc, w, h=1.0, col=GOLD, b=0.9)
        s0 = np.array([0.6 * math.cos(a), -CD - 0.3, 0.6 * math.sin(a)])
        sc.seg(s0, w + [0, -CD - 0.3, 0], GAS * 0.4, 1); sc.seg(w + [0, -CD - 0.3, 0], w, GAS * 0.4, 1)
        for k in range(3):  # impulsions de gaz détourné
            q = ((T * 0.5 + k / 3 + i * 0.13) % 1)
            p = lerp(s0, w + [0, -CD - 0.3, 0], q)
            sc.circle(p, 0.06, GAS * 1.1, 2, n=10, axis="z")
    cam = look_at(*orbit([0, -0.2, 0], lerp(8.5, 7.5, u), 0.3 + 0.25 * u + 0.6 * v, 0.62))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 18))


def sh_final(img, u, t, v, T):
    sc = Scene(); desert(sc, 8, 30); crater(sc)
    f = lerp(0.45, 0.2, ease(u))[()]
    flames(sc, T, f); glow_ring(sc, T, f * 1.2)
    k = ease((u + v) / 2)
    cam = look_at(*orbit([0, -0.3, 0], lerp(4.0, 8.0, k), 0.3 + 0.5 * k, lerp(0.5, 1.15, k)))
    stars(img, cam, T, 0.9); draw(img, sc, cam, fade=(2, 20))
