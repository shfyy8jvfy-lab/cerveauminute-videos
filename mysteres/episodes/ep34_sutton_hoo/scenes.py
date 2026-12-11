# Plans propres à l'épisode 34 : le navire fantôme de Sutton Hoo
# (exécuté dans l'espace du moteur : Scene, look_at, orbit, draw, stars, ease, lerp, GOLD, AMBER, WHITE, DIM, COPPER...)

SAND = np.array([0.42, 0.68, 0.82])     # BGR : sable pâle
RIVER = np.array([0.85, 0.55, 0.20])    # bleu
RUST = np.array([0.20, 0.38, 0.90])     # rouille
BONE = np.array([0.80, 0.90, 0.95])
GREEN = np.array([0.35, 0.75, 0.35])
R34 = np.random.default_rng(34)
SL, SW, SD = 4.0, 0.55, 0.42          # longueur, demi-largeur, creux du navire


def hull_pt(f, s, c=(0, 0, 0), yaw=0.0, sc=1.0):
    """point de coque : f in [-1,1] (poupe->proue), s in [-1,1] (bâbord->tribord)."""
    w = SW * max(0.0, 1 - abs(f) ** 2.2) ** 0.55
    top = 0.18 + 0.55 * abs(f) ** 4
    d = SD * max(0.0, 1 - abs(f) ** 2.5) ** 0.5
    x = f * SL / 2
    y = top - d * math.cos(s * math.pi / 2)
    z = s * w
    cy, sy = math.cos(yaw), math.sin(yaw)
    return np.asarray(c, float) + sc * np.array([x * cy - z * sy, y, x * sy + z * cy])


def longship(sc, c=(0, 0, 0), col=GOLD, b=1.0, yaw=0.0, wood=1.0, rivets=0.0, frames=True, size=1.0, reveal=1.0):
    """Navire à clins : bordages (wood), membrures, rivets (rivets = intensité)."""
    fs = np.linspace(-1, 1, 44)
    fs = fs[fs <= -1 + 2 * reveal + 1e-9] if reveal < 1 else fs
    if len(fs) < 2:
        return
    if wood > 0.01:
        for s in np.linspace(-1, 1, 11):
            sc.add([hull_pt(f, s, c, yaw, size) for f in fs], col * b * wood * (1.0 if abs(s) > 0.95 else 0.55), 2 if abs(s) > 0.95 else 1)
        if frames:
            for f in np.linspace(-0.8, 0.8, 15):
                if f > fs[-1]: break
                sc.add([hull_pt(f, s, c, yaw, size) for s in np.linspace(-1, 1, 13)], col * b * wood * 0.4, 1)
        # étraves
        for e in (-1, 1):
            if e == 1 and fs[-1] < 0.99: continue
            sc.seg(hull_pt(e * 0.99, 0, c, yaw, size), hull_pt(e * 0.99, 0, c, yaw, size) + [0, 0.12 * size, 0], col * b * wood, 2)
    if rivets > 0.01:
        for s in np.linspace(-0.9, 0.9, 10):
            for f in np.linspace(-0.92, 0.92, 26):
                if f > fs[-1]: break
                p = hull_pt(f, s, c, yaw, size)
                r = 0.018 * size
                sc.seg(p - [r, 0, 0], p + [r, 0, 0], RUST * b * rivets, 2)
                sc.seg(p - [0, 0, r], p + [0, 0, r], RUST * b * rivets, 2)


def mound(sc, c=(0, 0, 0), R=1.5, h=0.5, col=SAND, b=0.6, cut=0.0):
    c = np.asarray(c, float)
    for k in range(1, 7):
        r = R * k / 6; y = h * (1 - (k / 6) ** 2)
        sc.circle(c + [0, y, 0], r, col * b * (0.5 + 0.5 * (1 - k / 6)), 1, n=48)
    for a in np.linspace(0, 2 * math.pi, 16, endpoint=False):
        if cut and abs(math.sin(a)) < cut: continue
        pts = [c + [R * q * math.cos(a), h * (1 - q * q), R * q * math.sin(a)] for q in np.linspace(0, 1, 12)]
        sc.add(pts, col * b * 0.7, 1)


def ground(sc, size=6, n=16, y=0.0, b=0.25, col=SAND):
    xs = np.linspace(-size, size, 50)
    for k in range(n):
        z = -size + 2 * size * k / (n - 1)
        sc.add(np.stack([xs, y + 0.03 * np.sin(xs * 1.7 + k), np.full_like(xs, z)], 1), col * b, 1)


def coin(sc, c, r=0.22, col=GOLD, b=1.0, rot=0.0):
    c = np.asarray(c, float)
    cr, sr = math.cos(rot), math.sin(rot)
    def P(x, y):
        return c + [x * cr, y, x * sr]
    th = np.linspace(0, 2 * math.pi, 28)
    sc.add([P(r * math.cos(a), r * math.sin(a)) for a in th], col * b, 2)
    sc.add([P(0.8 * r * math.cos(a), 0.8 * r * math.sin(a)) for a in th], col * b * 0.5, 1)
    # profil stylisé (buste)
    sc.add([P(-0.25 * r, -0.45 * r), P(-0.2 * r, 0.05 * r), P(0, 0.35 * r), P(0.2 * r, 0.05 * r), P(0.3 * r, -0.45 * r)], col * b * 0.8, 1)
    sc.add([P(0.12 * r * math.cos(a), 0.3 * r + 0.12 * r * math.sin(a)) for a in th], col * b * 0.8, 1)


def chamber_box(sc, c=(0, 0.25, 0), b=1.0):
    sc.box(c, [1.6, 0.5, 0.75], AMBER * b, 2, grid=4)


def treasures(sc, c=(0, 0, 0), b=1.0, t=0.0):
    c = np.asarray(c, float)
    for k in range(5):  # bols d'argent empilés
        sc.circle(c + [-0.5, 0.03 + 0.03 * k, -0.2], 0.12 - 0.012 * k, WHITE * b * 0.8, 1, n=24)
    sc.add([c + [0.15, 0.03, -0.25], c + [0.75, 0.03, -0.25]], WHITE * b, 2)        # épée
    sc.seg(c + [0.1, 0.03, -0.33], c + [0.1, 0.03, -0.17], GOLD * b, 2)
    sc.circle(c + [0.55, 0.03, 0.2], 0.16, GOLD * b * 0.7, 1, n=24)                   # bouclier
    sc.circle(c + [0.55, 0.03, 0.2], 0.05, GOLD * b, 2, n=12)
    sc.seg(c + [-0.6, 0.03, 0.25], c + [-0.1, 0.03, 0.25], COPPER * b, 2)            # sceptre
    for k in range(6):
        coin(sc, c + [-0.25 + 0.04 * k, 0.04, 0.05 + 0.02 * k], 0.03, GOLD, b * 0.9, rot=math.pi / 2)


def body_gap(sc, c=(0, 0, 0), col=WHITE, b=1.0, t=0.0):
    """contour pointillé en forme d'homme, couché (vue de dessus)."""
    c = np.asarray(c, float)
    pts = [(-0.62, 0), (-0.6, 0.07), (-0.5, 0.08), (-0.47, 0.04), (-0.4, 0.14), (0.05, 0.13), (0.1, 0.08),
           (0.55, 0.07), (0.58, 0.0), (0.55, -0.07), (0.1, -0.08), (0.05, -0.13), (-0.4, -0.14), (-0.47, -0.04),
           (-0.5, -0.08), (-0.6, -0.07), (-0.62, 0)]
    P = [c + [x, 0.03, z] for x, z in pts]
    for k in range(len(P) - 1):
        a, e = P[k], P[k + 1]
        for j in range(0, 4, 2):
            sc.seg(a + (e - a) * j / 4, a + (e - a) * (j + 1) / 4, col * b * (0.7 + 0.3 * math.sin(t * 3)), 2)


def helmet(sc, c=(0, 0, 0), b=1.0, spread=0.0, col=GOLD):
    """casque stylisé : calotte + crête + protège-joues + masque sans visage réaliste."""
    c = np.asarray(c, float); rg = np.random.default_rng(7)
    parts = []
    R = 0.6
    for k in range(7):  # méridiens de la calotte
        a = math.pi * k / 6
        parts.append([[R * math.cos(q) * math.cos(a), 0.1 + R * math.sin(q), R * math.cos(q) * math.sin(a) * 1.05] for q in np.linspace(0, math.pi, 16)])
    for k in range(1, 4):
        q = k * math.pi / 8
        parts.append([[R * math.cos(q) * math.cos(a), 0.1 + R * math.sin(q), R * math.cos(q) * math.sin(a) * 1.05] for a in np.linspace(0, 2 * math.pi, 30)])
    parts.append([[R * math.cos(a), 0.1, R * math.sin(a) * 1.05] for a in np.linspace(0, 2 * math.pi, 30)])
    parts.append([[0, 0.1 + R * math.sin(q) + 0.06, R * math.cos(q)] for q in np.linspace(0.15, math.pi - 0.15, 16)])  # crête
    for s in (-1, 1):  # protège-joues
        parts.append([[s * 0.55, 0.1, 0.15], [s * 0.6, -0.4, 0.2], [s * 0.45, -0.5, 0.35], [s * 0.4, 0.05, 0.4]])
    parts.append([[-0.45, 0.05, -0.5], [-0.5, -0.45, -0.45], [0.5, -0.45, -0.45], [0.45, 0.05, -0.5]])  # couvre-nuque
    # masque frontal : sourcils + nez (formes géométriques)
    parts.append([[-0.42, 0.16, 0.5], [-0.25, 0.24, 0.57], [-0.05, 0.16, 0.6]])
    parts.append([[0.42, 0.16, 0.5], [0.25, 0.24, 0.57], [0.05, 0.16, 0.6]])
    parts.append([[0, 0.2, 0.62], [-0.07, -0.15, 0.66], [0.07, -0.15, 0.66], [0, 0.2, 0.62]])
    parts.append([[-0.25, -0.22, 0.6], [0, -0.18, 0.66], [0.25, -0.22, 0.6]])
    for k, P in enumerate(parts):
        P = np.asarray(P, float)
        d = rg.normal(0, 1, 3); d[1] = abs(d[1]) * 0.3
        off = d * spread * 1.2
        rot = rg.uniform(-1, 1) * spread
        cr, sr = math.cos(rot), math.sin(rot)
        m = P.mean(0); Q = P - m
        Q = np.stack([Q[:, 0] * cr - Q[:, 1] * sr, Q[:, 0] * sr + Q[:, 1] * cr, Q[:, 2]], 1) + m
        sc.add(Q + c + off, col * b * (1.0 if k >= len(parts) - 4 else 0.75), 2 if k >= len(parts) - 7 else 1)


def oars(sc, c, t, b=1.0, n=20, size=1.0):
    for s in (-1, 1):
        for k in range(n):
            f = -0.75 + 1.5 * k / (n - 1)
            p = hull_pt(f, s, c, 0, size)
            ph = t * 2.2
            sw = 0.25 * math.sin(ph)
            e = p + np.array([sw, -0.35 + 0.08 * math.cos(ph), s * 1.0]) * size
            sc.seg(p, e, WHITE * b * 0.7, 1)


# ------------------------------------------------------------------ plans
def sh_hook_mound(img, u, t, v, T):
    sc = Scene(); ground(sc, 7, 18, 0, 0.22)
    mound(sc, (0, 0, 0), 2.6, 0.8, SAND, 0.7)
    longship(sc, (0, 0.2, 0), GOLD, ease(u) * 0.9, 0.3, wood=1.0, size=1.1)
    e = ease(u)
    cam = look_at(*orbit([0, 0.35, 0], lerp(6.0, 3.9, e), 0.7 + 0.3 * u, lerp(0.5, 0.35, e)))
    stars(img, cam, T, 0.35); draw(img, sc, cam, fade=(3, 16))


def sh_hook_ghost(img, u, t, v, T):
    sc = Scene(); ground(sc, 6, 14, -0.25, 0.2)
    w = max(0.0, 1 - ease(min(1, u * 1.6)))
    longship(sc, (0, 0, 0), GOLD, 1.0, 0.3, wood=0.15 + 0.85 * w, rivets=1 - w)
    cam = look_at(*orbit([0, 0.0, 0], lerp(4.6, 4.0, u), 0.9 + 0.25 * u + 0.6 * v, 0.45))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 14))


def coast(sc, b=1.0):
    """côte est de l'Angleterre stylisée + estuaire de la Deben (plan horizontal y=0)."""
    pts = [(-0.6, -3.2), (-0.3, -2.4), (0.1, -1.6), (0.35, -0.8), (0.6, -0.2), (0.75, 0.4), (0.9, 1.0), (1.3, 1.6), (1.6, 2.3), (1.9, 3.0)]
    sc.add([[x, 0, z] for z, x in [(p[1], p[0]) for p in pts]], WHITE * b, 2)
    sc.add([[x - 0.15, 0, z] for z, x in [(p[1], p[0]) for p in pts]], WHITE * b * 0.35, 1)
    # rivière Deben (sinueuse vers l'intérieur)
    river = [[0.62 - 0.9 * q, 0, -0.05 + 0.6 * q + 0.12 * math.sin(q * 9)] for q in np.linspace(0, 1, 30)]
    sc.add(river, RIVER * b, 2)
    for x in np.linspace(-3, 1.4, 12):
        sc.seg([x, -0.02, -3.2], [x, -0.02, 3.2], DIM * b * 0.5, 1)
    for z in np.linspace(-3.2, 3.2, 14):
        sc.seg([-3, -0.02, z], [1.4, -0.02, z], DIM * b * 0.5, 1)
    return [0.62 - 0.9 * 0.35, 0, -0.05 + 0.6 * 0.35 + 0.12 * math.sin(0.35 * 9) + 0.15]


def sh_suffolk_map(img, u, t, v, T):
    sc = Scene(); m = np.asarray(coast(sc, 1.0))
    pulse = 0.5 + 0.5 * math.sin(t * 4)
    for k in range(3):
        sc.circle(m, 0.08 + 0.12 * k + 0.08 * pulse, GOLD * (1 - 0.25 * k), 2, n=32)
    sc.seg(m, m + [0, 0.8, 0], GOLD, 2)
    e = ease(u)
    cam = look_at(*orbit(lerp([0, 0, 0], m, e), lerp(7.0, 2.6, e), 1.4 + 0.3 * u, lerp(1.25, 0.95, e)))
    draw(img, sc, cam, fade=(2, 12))


def sh_mounds_field(img, u, t, v, T):
    sc = Scene(); ground(sc, 7, 18, 0, 0.2, GREEN)
    rg = np.random.default_rng(5)
    for k in range(9):
        x, z = rg.uniform(-4, 4), rg.uniform(-5, -1.5)
        if abs(x) < 1.6 and abs(z) < 1.6: continue
        mound(sc, (x, 0, z), rg.uniform(0.6, 1.0), rg.uniform(0.2, 0.35), GREEN, 0.55)
    mound(sc, (0, 0, 0), 1.6, 0.5, SAND, 0.9)
    # pelle et tranchée naissante
    sc.box([0, 0.55, 0], [0.9, 0.08, 0.3], WHITE * ease(u), 1)
    sc.seg([1.0, 0.4, 0.3], [1.3, 1.4, 0.4], COPPER, 2)
    sc.add([[0.92, 0.25, 0.25], [1.08, 0.25, 0.3], [1.05, 0.45, 0.32], [0.95, 0.45, 0.28]], COPPER, 2, closed=True)
    cam = look_at(*orbit([0, 0.3, 0], lerp(6.0, 4.0, ease(u)), -0.5 + 0.5 * u, 0.42))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 14))


def sh_rivets(img, u, t, v, T):
    sc = Scene()
    # tranchée vue de près : bandes de sable + rivets apparaissant de la proue vers l'arrière
    for k in range(14):
        z = -1.4 + k * 0.2
        xs = np.linspace(-2.5, 2.5, 50)
        sc.add(np.stack([xs, -0.42 + 0.02 * np.sin(xs * 3 + k), np.full_like(xs, z)], 1), SAND * 0.25, 1)
    rev = ease(min(1, u * 1.3))
    longship(sc, (0, 0, 0), GOLD, 1.0, 0, wood=0.0, rivets=1.0, reveal=0.15 + 0.85 * rev)
    tgt = [lerp(1.2, -0.6, u)[()] if v % 2 == 0 else lerp(-1.0, 0.6, u)[()], 0.0, 0]
    cam = look_at(*orbit(tgt, 2.0, 0.6 + 0.4 * v, 0.75))
    draw(img, sc, cam, fade=(1, 8))


def sh_ghost_imprint(img, u, t, v, T):
    sc = Scene(); ground(sc, 6, 16, 0.18, 0.25)
    w = 0.25 + 0.25 * math.sin(t * 2.5) ** 2
    longship(sc, (0, 0, 0), WHITE, 1.0, 0.0, wood=w, rivets=0.9)
    # silhouette "fantôme" qui flotte au-dessus
    longship(sc, (0, 0.5 + 0.2 * ease(u), 0), RIVER, 0.5 * ease(u), 0.0, wood=0.6, frames=False)
    az = [0.5, 2.2, -0.9][v % 3]
    cam = look_at(*orbit([0, 0.3, 0], 5.6, az + 0.3 * u, 0.5))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 14))


def sh_haul(img, u, t, v, T):
    sc = Scene()
    # pente : de la rivière (x=-4, y=0) au sommet (x=3, y=1.2)
    xs = np.linspace(-5, 4, 50)
    hgt = lambda x: 1.2 / (1 + math.exp(-(x + 0.5) * 1.1))
    for k in range(10):
        z = -3 + k * 0.6
        sc.add([[x, hgt(x), z] for x in xs], GREEN * 0.3, 1)
    for k in range(5):
        z = -3 + k * 1.5
        sc.add([[-4.6 + 0.4 * math.sin(z + t), 0.02, z], [-4.2 + 0.4 * math.sin(z + t + 1), 0.02, z + 1.5]], RIVER * 0.8, 2)
    mound(sc, (3.0, hgt(3.0), 0), 1.0, 0.35, SAND, 0.6)
    x = lerp(-3.8, 2.2, ease(u))[()]
    ang = math.atan2(hgt(x + 0.1) - hgt(x - 0.1), 0.2)
    c = np.array([x, hgt(x) + 0.12, 0])
    longship(sc, c, GOLD, 1.0, 0.0, wood=1.0, size=0.55, frames=False)
    # rondins + cordes
    for k in range(4):
        rx = x - 0.8 + 0.5 * k
        sc.circle([rx, hgt(rx) + 0.03, 0], 0.03, AMBER, 1, n=8, axis="z")
        sc.seg([rx, hgt(rx) + 0.03, -0.4], [rx, hgt(rx) + 0.03, 0.4], AMBER * 0.7, 1)
    for s in (-0.15, 0.15):
        sc.seg(c + [1.1, 0.05, s], c + [2.3, hgt(x + 2.3) - hgt(x) + 0.1, s * 3], WHITE * 0.8, 1)
    cam = look_at(*orbit(c + [0.2, 0.1, 0], 3.0, 0.35 + 0.3 * v, 0.35))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(2, 12))


def sh_chamber(img, u, t, v, T):
    sc = Scene()
    longship(sc, (0, 0, 0), GOLD, 0.35, 0, wood=1.0, rivets=0.3, frames=False)
    chamber_box(sc, (0, 0.2, 0), 0.9)
    treasures(sc, (0, -0.05, 0), 1.0, t)
    e = ease(u)
    cam = look_at(*orbit([0, 0.0, 0], lerp(4.0, 2.2, e), 0.6 + 0.5 * u, lerp(0.6, 0.9, e)))
    draw(img, sc, cam, fade=(1, 10))


def sh_coins(img, u, t, v, T):
    sc = Scene(); rg = np.random.default_rng(37)
    for k in range(37):
        a = k * 2.39996; r = 0.22 * math.sqrt(k + 1)
        fall = max(0.0, 1 - ease(min(1, u * 1.6 - k * 0.012)))
        c = [r * math.cos(a), 0.3 * k / 37 + 2.2 * fall, r * math.sin(a) * 0.6]
        coin(sc, c, 0.17, GOLD, 0.9, rot=t * 0.8 + k)
    cam = look_at(*orbit([0, 0.25, 0], 3.4, 0.2 + 0.3 * u + 0.7 * v, 0.25))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 9))


def sh_buckle(img, u, t, v, T):
    sc = Scene()
    # boucle : plaque ovale allongée + anneau + ardillon + entrelacs
    th = np.linspace(0, 2 * math.pi, 60)
    plate = [[1.1 * math.cos(a) * (0.75 + 0.25 * math.cos(a)), 0.42 * math.sin(a), 0] for a in th]
    sc.add(plate, GOLD, 3)
    sc.add([[p[0] * 0.85, p[1] * 0.78, 0.02] for p in plate], GOLD * 0.6, 1)
    sc.add([[-1.15 + 0.35 * math.cos(a), 0.45 * math.sin(a), 0.03] for a in np.linspace(math.pi / 2, 3 * math.pi / 2, 20)], GOLD, 3)
    sc.seg([-1.45, 0, 0.05], [-0.6, 0, 0.08], WHITE, 2)
    for k in range(3):  # bossettes
        sc.circle([-0.3 + 0.55 * k, 0, 0.04], 0.08, WHITE, 2, n=16, axis="z")
    xs = np.linspace(-0.8, 1.0, 60)
    for ph in (0, math.pi):
        sc.add(np.stack([xs, 0.22 * np.sin(xs * 7 + ph + t), np.full_like(xs, 0.02)], 1), AMBER, 1)
    cam = look_at(*orbit([0, 0, 0], lerp(3.6, 2.9, ease(u)), 0.35 * math.sin(t * 0.6) + 0.3 * v, 0.15))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 8))


def sh_helmet(img, u, t, v, T):
    sc = Scene()
    spread = 0.55 * (1 - ease(min(1, u * 1.2))) if v == 0 else 0.0
    helmet(sc, (0, 0, 0), 1.0, spread)
    sc.grid_plane(2.5, 10, -0.6, DIM * 0.5)
    cam = look_at(*orbit([0, 0.05, 0], 2.6, 0.3 + 0.5 * u + 0.8 * v, 0.2))
    stars(img, cam, T, 0.3); draw(img, sc, cam, fade=(1, 8))


def sh_empty_body(img, u, t, v, T):
    sc = Scene()
    chamber_box(sc, (0, 0.2, 0), 0.6)
    treasures(sc, (0, -0.05, 0), 0.55, t)
    body_gap(sc, (0, -0.02, 0.05), WHITE, 1.0, t)
    e = ease(u)
    if v == 0:
        cam = look_at(*orbit([0, 0, 0.05], lerp(3.2, 2.2, e), 0.2 * u, lerp(1.0, 1.3, e)))
    else:
        cam = look_at(*orbit([0, 0, 0.05], lerp(2.2, 1.6, e), 1.6 + 0.3 * u, 1.1))
    draw(img, sc, cam, fade=(1, 8))


def sh_crown(img, u, t, v, T):
    sc = Scene(); ground(sc, 5, 12, 0, 0.2)
    mound(sc, (0, 0, 0), 1.8, 0.55, SAND, 0.6)
    c = np.array([0, 1.4 + 0.06 * math.sin(t * 1.5), 0])
    th = np.linspace(0, 2 * math.pi, 40)
    sc.circle(c, 0.45, GOLD, 2, n=40)
    sc.circle(c + [0, 0.12, 0], 0.45, GOLD * 0.6, 1, n=40)
    for k in range(8):
        a = 2 * math.pi * k / 8 + t * 0.3
        b0 = c + [0.45 * math.cos(a), 0.12, 0.45 * math.sin(a)]
        a2 = a + math.pi / 8
        b1 = c + [0.45 * math.cos(a2), 0.12, 0.45 * math.sin(a2)]
        tip = c + [0.45 * math.cos(a + math.pi / 16), 0.42, 0.45 * math.sin(a + math.pi / 16)]
        sc.add([b0, tip, b1], GOLD, 2)
        sc.circle(tip + [0, 0.04, 0], 0.03, WHITE, 1, n=8)
    # point d'interrogation lumineux au-dessus
    q = [[0.25 * math.cos(a), 2.25 + 0.25 * math.sin(a), 0] for a in np.linspace(math.pi, -math.pi / 2, 16)]
    q += [[0, 1.85, 0]]
    sc.add(q, WHITE * (0.4 + 0.6 * ease(u)), 3)
    sc.circle([0, 1.72, 0], 0.03, WHITE * ease(u), 3, n=8, axis="z")
    cam = look_at(*orbit([0, 1.45, 0], lerp(3.6, 2.9, ease(u)), 0.1 * math.sin(t * 0.5) + 0.5 * v, 0.12))
    stars(img, cam, T, 0.5); draw(img, sc, cam, fade=(2, 12))


def sh_london_tunnel(img, u, t, v, T):
    sc = Scene()
    for k in range(18):
        z = -k * 1.0
        pts = [[1.4 * math.cos(a), 0.2 + 1.4 * math.sin(a), z] for a in np.linspace(-0.25, math.pi + 0.25, 24)]
        sc.add(pts, AMBER * 0.7, 1 if k % 3 else 2)
    for x in (-0.5, 0.5):
        sc.seg([x, -0.1, 2], [x, -0.1, -18], WHITE * 0.6, 2)
    for k in range(30):
        sc.seg([-0.7, -0.12, 1 - k * 0.6], [0.7, -0.12, 1 - k * 0.6], DIM, 1)
    # caisses du trésor
    for k, (x, z) in enumerate(((0.9, -4), (0.9, -4.7), (-0.95, -6), (0.95, -6.6))):
        sc.box([x, 0.15, z], [0.4, 0.45, 0.5], GOLD, 2, grid=2)
    lamp = 0.5 + 0.5 * math.sin(t * 3)
    sc.circle([0, 1.4, -5], 0.06, WHITE * (0.6 + 0.4 * lamp), 2, n=10, axis="z")
    zc = lerp(1.5, -2.0, ease(u))[()]
    cam = look_at([0.2 * math.sin(t * 0.4), 0.45, zc], [0, 0.35, zc - 5], roll=0.03 * math.sin(t))
    draw(img, sc, cam, fade=(1, 14))


def sh_replica(img, u, t, v, T):
    sc = Scene()
    for k in range(16):
        z = -6 + k * 0.8
        xs = np.linspace(-8, 8, 70)
        sc.add(np.stack([xs, -0.05 + 0.04 * np.sin(xs * 2 + t * 2 + k), np.full_like(xs, z)], 1), RIVER * 0.45, 1)
    c = np.array([0, 0.05, 0])
    longship(sc, c, GOLD, 1.0, 0, wood=1.0, size=0.9)
    oars(sc, c, t, 1.0, 20, 0.9)
    az = [0.8, -0.7, 2.4][v % 3]
    cam = look_at(*orbit([0, 0.1, 0], lerp(5.5, 4.5, ease(u)), az + 0.3 * u, 0.55))
    stars(img, cam, T, 0.4); draw(img, sc, cam, fade=(2, 14))


def sh_final_ship(img, u, t, v, T):
    sc = Scene(); ground(sc, 7, 16, 0, 0.18)
    mound(sc, (0, 0, 0), 2.5, 0.7, SAND, 0.45)
    f = 1 - ease(u)
    longship(sc, (0, 0.6 + 0.3 * ease(u), 0), GOLD, 1.0, 0, wood=0.2 + 0.8 * f, rivets=1 - f)
    body_gap(sc, (0, 0.62 + 0.3 * ease(u), 0), WHITE, 0.8 * ease(u), t)
    cam = look_at(*orbit([0, 0.6, 0], lerp(4.0, 5.2, ease(u)), 0.6 + 0.4 * u, 0.4))
    stars(img, cam, T, 0.6); draw(img, sc, cam, fade=(2, 16))
