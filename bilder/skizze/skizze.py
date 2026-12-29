"""Hilfen für den Skizzenstil: klare Kontur, flächige Farbe, eine einfache Schattenfläche."""
import math
INK = '#2b3438'
def f(v): return ('%.1f' % v).rstrip('0').rstrip('.')
def kurve(pts, zu=True, sp=.5):
    n = len(pts); g = (lambda i: pts[i % n]) if zu else (lambda i: pts[max(0, min(n - 1, i))])
    d = 'M%s %s' % (f(pts[0][0]), f(pts[0][1]))
    for i in range(n if zu else n - 1):
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2); k = sp / 3 * 1.0
        d += 'C%s %s %s %s %s %s' % tuple(f(v) for v in (p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k, p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k, p2[0], p2[1]))
    return d + ('Z' if zu else '')
_n = [0]
def form(d, hell, dunkel, dx=-7, dy=-7, w=2.6, innen=''):
    """Fläche mit einer harten Schattenkante unten rechts, darüber die Kontur"""
    _n[0] += 1; i = 'c%d' % _n[0]
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})"><path d="{d}" fill="{dunkel}"/><path d="{d}" fill="{hell}" transform="translate({dx} {dy})"/>{innen}</g><path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>'
def strich(d, w=2, farbe=INK, extra=''): return f'<path d="{d}" fill="none" stroke="{farbe}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def rohr(pts, b, hell, dunkel, w=2.4, sp=.5):
    d = kurve(pts, False, sp); h = kurve([(x - b * .1, y - b * .13) for x, y in pts], False, sp)
    return strich(d, b + 2 * w) + strich(d, b, dunkel) + strich(h, b * .66, hell)
def entlang(pts, schritt):
    """gleichmässige Punkte (x, y, Winkel) auf der Kurve"""
    fein = []; n = len(pts); g = lambda i: pts[max(0, min(n - 1, i))]
    for i in range(n - 1):
        a, b, c, e = g(i - 1), g(i), g(i + 1), g(i + 2)
        for j in range(40):
            t = j / 40; fein.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - e[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + e[k]) * t ** 3) for k in (0, 1)))
    fein.append(pts[-1]); out = []; s = 0; ziel = 0
    for p, q in zip(fein, fein[1:]):
        l = math.dist(p, q)
        while l and s + l >= ziel:
            t = (ziel - s) / l; out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])))); ziel += schritt
        s += l
    return out
def darm(pts, b, schritt, hell, dunkel, w=2.6):
    """Dickdarm: Rohr aus Ausbuchtungen"""
    P = entlang(pts, schritt); el = lambda x, y, a, rx, ry, st: f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" transform="rotate({f(a)} {f(x)} {f(y)})" {st}/>'
    r = (schritt * .74, b / 2)
    s = ''.join(el(x, y, a, r[0], r[1], f'fill="{INK}" stroke="{INK}" stroke-width="{2 * w}"') for x, y, a in P)
    s += ''.join(el(x, y, a, *r, f'fill="{dunkel}"') for x, y, a in P) + ''.join(el(x - 4, y - 4, a, r[0] * .8, r[1] * .74, f'fill="{hell}"') for x, y, a in P)
    for (x, y, a), (x2, y2, _) in zip(P, P[1:]):
        mx, my = (x + x2) / 2, (y + y2) / 2; t = math.radians(a + 90); c, z = math.cos(t), math.sin(t); u = math.radians(a)
        for v in (1, -1):
            p = (mx + c * b * .43 * v, my + z * b * .43 * v); q = (mx + c * b * .12 * v + math.cos(u) * 5, my + z * b * .12 * v + math.sin(u) * 5)
            s += strich(f'M{f(p[0])} {f(p[1])}Q{f(mx + c * b * .28 * v + math.cos(u) * 6)} {f(my + z * b * .28 * v + math.sin(u) * 6)} {f(q[0])} {f(q[1])}', 1.7)
    return s
def linie(a, b):
    p = f'M{a[0]} {a[1]}L{b[0]} {b[1]}'
    return strich(p, 5.2, '#fff') + strich(p, 2.2) + f'<circle cx="{a[0]}" cy="{a[1]}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>'
def svg(w, h, inhalt): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Segoe UI,Arial,Helvetica,sans-serif"><rect width="{w}" height="{h}" fill="#fff"/>{inhalt}</svg>'
