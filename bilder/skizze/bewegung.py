"""Gemeinsame Hilfen für Knochen, Gelenk, Muskel, Arm und Bein (Kapitel 2)."""
import math, os, random, sys
from skizze import *
HAUT = '#fdf0e4'
BEIN, BEIN_D = '#f9efd2', '#e2cf9f'            # Knochen
SEHNE, SEHNE_D = '#f5f5f1', '#cdd3d3'          # Sehnen
RUHE, RUHE_D, RUHE_L = '#f8d3c5', '#e9b3a1', '#c98672'    # Muskel gedehnt
MUSK, MUSK_D, MUSK_L = '#f0998a', '#d97867', '#b2554a'    # Muskel allgemein
ROT, ROT_D, ROT_L = '#e5454b', '#b92c36', '#8f1f2a'       # Muskel zieht sich zusammen
def fein(pts, zu=False, n=12):
    """dichte Punktfolge auf derselben Kurve, die kurve() zeichnet"""
    m = len(pts); g = (lambda i: pts[i % m]) if zu else (lambda i: pts[max(0, min(m - 1, i))]); out = []
    for i in range(m if zu else m - 1):
        a, b, c, e = g(i - 1), g(i), g(i + 1), g(i + 2)
        for j in range(n):
            t = j / n; out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - e[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + e[k]) * t ** 3) for k in (0, 1)))
    return out if zu else out + [pts[-1]]
def glied(pts, b, spitz=(1, 1)):
    """Umriss eines Schlauchs mit wechselnder Breite und runden Enden"""
    pts, b = list(pts), list(b)
    for i, j in ((-1, -2), (0, 1)):                     # Stützpunkt nahe am Ende, damit die Rundung sauber wird
        l = math.dist(pts[i], pts[j]); t = b[i] * .45 / l
        if t < .7: k = len(pts) - 1 if i else 1; pts.insert(k, tuple(pts[i][m] + (pts[j][m] - pts[i][m]) * t for m in (0, 1))); b.insert(k, b[i] + (b[j] - b[i]) * t)
    n = len(pts); L, R = [], []; T = []
    for i, (x, y) in enumerate(pts):
        p, q = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]; l = math.dist(p, q); t = ((q[0] - p[0]) / l, (q[1] - p[1]) / l); T.append(t)
        L.append((x + t[1] * b[i] / 2, y - t[0] * b[i] / 2)); R.append((x - t[1] * b[i] / 2, y + t[0] * b[i] / 2))
    kap = lambda i, s, k: (pts[i][0] + T[i][0] * s * b[i] * .5 * k, pts[i][1] + T[i][1] * s * b[i] * .5 * k)
    def ecke(i, s, seite, k):
        (cx, cy), t = pts[i], T[i]; r = b[i] / 2 * .72
        return (cx + t[0] * s * r * k + seite * t[1] * r, cy + t[1] * s * r * k - seite * t[0] * r)
    a, e = spitz
    return kurve(L + [ecke(-1, 1, 1, e), kap(-1, 1, e), ecke(-1, 1, -1, e)] + R[::-1] + [ecke(0, -1, -1, a), kap(0, -1, a), ecke(0, -1, 1, a)])
def roehre(a, b, w, k1, k2, dx=-2.5, lw=2, bauch=0):
    """Röhrenknochen von a nach b: Schaftbreite w, Gelenkenden k1 und k2 breit"""
    l = math.dist(a, b); u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); r1, r2 = k1 / 2, k2 / 2
    P = lambda s, h: (a[0] + u[0] * s - u[1] * (h + bauch * math.sin(math.pi * s / l)), a[1] + u[1] * s + u[0] * (h + bauch * math.sin(math.pi * s / l)))
    prof = [(0, r1 * .55), (r1 * .5, r1), (r1 * 1.3, r1 * .82), (min(l * .3, r1 * 3), w / 2 * 1.05), (l * .5, w / 2 * .95), (max(l * .7, l - r2 * 3), w / 2 * 1.05), (l - r2 * 1.3, r2 * .82), (l - r2 * .5, r2), (l, r2 * .55)]
    d = kurve([P(r1 * .16, 0)] + [P(s, h) for s, h in prof] + [P(l - r2 * .16, 0)] + [P(s, -h) for s, h in prof[::-1]])
    if w < 5.2: return f'<path d="{d}" fill="{BEIN}" stroke="{INK}" stroke-width="{lw}"/>'
    return form(d, BEIN, BEIN_D, dx, dx, lw)
def zwischen(L, R, t, von=.06, bis=.94):
    """Kurve zwischen zwei Rändern (t = 0 links, 1 rechts), an den Enden gekürzt"""
    A, B = fein(L), fein(R); n = len(A) - 1; I = [round(n * (von + (bis - von) * k / 7)) for k in range(8)]
    return kurve([(A[i][0] + (B[i][0] - A[i][0]) * t, A[i][1] + (B[i][1] - A[i][1]) * t) for i in I], False)
def muskel(L, R, hell=MUSK, dunkel=MUSK_D, lin=MUSK_L, n=5, w=2.6, dx=-6, dy=-4, lw=1.6, saat=1, rand_=None):
    """Muskelbauch zwischen linkem und rechtem Rand mit feinen Faserlinien"""
    z = random.Random(saat); inn = ''; FL, FR = rand_ or (L, R)
    for i in range(1, n + 1):
        t = i / (n + 1); a = z.uniform(.05, .2); e = z.uniform(.8, .95)
        if i % 2: inn += strich(zwischen(FL, FR, t, a, e), lw, lin)
        else: m = z.uniform(.42, .58); inn += strich(zwischen(FL, FR, t, a, m - .05), lw, lin) + strich(zwischen(FL, FR, t, m + .05, e), lw, lin)
    return form(kurve(L + R[::-1]), hell, dunkel, dx, dy, w, inn)
def drin(p, P):
    x, y = p; c = False
    for (a, b), (d, e) in zip(P, P[1:] + P[:1]):
        if (b > y) != (e > y) and x < (d - a) * (y - b) / (e - b) + a: c = not c
    return c
def rand(p, P):
    """nächster Punkt auf dem Rand von P"""
    best = None
    for a, b in zip(P, P[1:] + P[:1]):
        l = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2; t = max(0, min(1, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / l)) if l else 0
        q = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); d = math.dist(p, q)
        if best is None or d < best[0]: best = (d, q)
    return best
def zellen(saaten, P, abstand, gross=200):
    """Lücken eines Netzes: Voronoi-Zellen im Gebiet P, je um abstand geschrumpft"""
    out = []
    for i, s in enumerate(saaten):
        z = [(s[0] + gross * math.cos(math.pi * (t + .5) / 4), s[1] + gross * math.sin(math.pi * (t + .5) / 4)) for t in range(8)]
        for j, o in enumerate(saaten):
            l = math.dist(s, o)
            if i == j or l > 260: continue
            u = ((o[0] - s[0]) / l, (o[1] - s[1]) / l); h = l / 2 - abstand; neu = []
            for a, b in zip(z, z[1:] + z[:1]):
                da = (a[0] - s[0]) * u[0] + (a[1] - s[1]) * u[1] - h; db = (b[0] - s[0]) * u[0] + (b[1] - s[1]) * u[1] - h
                if da <= 0: neu.append(a)
                if da * db < 0: t = da / (da - db); neu.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
            z = neu
            if not z: break
        if len(z) < 3: continue
        z = [p if drin(p, P) else rand(p, P)[1] for p in z]
        k = []
        for p in z:                                     # fast gleiche Ecken zusammenlegen
            if all(math.dist(p, q) > abstand * 1.5 for q in k): k.append(p)
        A = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(k, k[1:] + k[:1])) / 2 if len(k) > 2 else 0
        if abs(A) > abstand * abstand * 6: out.append(k)
    return out
def rund(z):
    """Vieleck mit runden Ecken"""
    n = len(z); m = lambda a, b, t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); d = ''
    for i in range(n):
        a, b, c = z[i - 1], z[i], z[(i + 1) % n]; p, q = m(b, a, .42), m(b, c, .42)
        d += ('L' if d else 'M') + f'{f(p[0])} {f(p[1])}Q{f(b[0])} {f(b[1])} {f(q[0])} {f(q[1])}'
    return d + 'Z'
def streuen(P, weite, saat=3):
    """gleichmässig verstreute Punkte in P; weite(x, y) = Abstand"""
    z = random.Random(saat); X = [p[0] for p in P]; Y = [p[1] for p in P]; out = []
    for _ in range(9000):
        p = (z.uniform(min(X), max(X)), z.uniform(min(Y), max(Y)))
        if drin(p, P) and all(math.dist(p, q) > weite(*p) for q in out): out.append(p)
    return out
def zeiger(pts):
    """Beschriftungslinie, erster Punkt liegt auf dem Teil"""
    d = 'M' + 'L'.join(f'{x} {y}' for x, y in pts); (x, y) = pts[0]
    return strich(d, 5.2, '#fff') + strich(d, 2.2) + f'<circle cx="{x}" cy="{y}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>'
def wort(x, y, t, g, anker): return f'<text x="{x}" y="{y}" font-size="{g}" text-anchor="{anker}" fill="{INK}" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="5" stroke-linejoin="round">{t}</text>'
def umriss(teile, farbe=HAUT, w=3):
    """mehrere Flächen mit einer gemeinsamen Aussenkontur"""
    g = lambda st: f'<g {st}>' + ''.join(f'<path d="{d}"/>' for d in teile) + '</g>'
    return g(f'fill="{INK}" stroke="{INK}" stroke-width="{2 * w}" stroke-linejoin="round"') + g(f'fill="{farbe}"')
def ablegen(name, w, h, inhalt):
    """speichert neben dem angegebenen Ziel"""
    open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), name + '.svg'), 'w').write(svg(w, h, inhalt))
