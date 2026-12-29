import sys; from teile_blut import *
W, H = 1060, 660; z = random.Random(4)
def halbiert(poly, a, b):
    """schneidet das Vieleck auf die Seite von a (Mittelsenkrechte zu b)"""
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); n = (b[0] - a[0], b[1] - a[1]); w = lambda p: (p[0] - m[0]) * n[0] + (p[1] - m[1]) * n[1]; out = []
    for p, q in zip(poly, poly[1:] + poly[:1]):
        u, v = w(p), w(q)
        if u <= 0: out.append(p)
        if u * v < 0: t = u / (u - v); out.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
    return out
mitte = [(-40, 244), (100, 262), (240, 300), (390, 348), (540, 366), (690, 354), (830, 318), (960, 278), (1100, 246)]
E_ = entlang(mitte, 4); my = lambda x: min(E_, key=lambda p: abs(p[0] - x))[1]; D = 66
K_ = [(-60 + i * 134 + (67 if r % 2 else 0) + z.uniform(-20, 20), my(max(-30, min(1090, -60 + i * 134))) + (v + z.uniform(-14, 14))) for r, v in enumerate((-430, -315, -210, -118, 118, 210, 315, 430)) for i in range(10)]
s = f'<rect width="{W}" height="{H}" fill="#cfa08f"/>'
for i, a in enumerate(K_):
    P = [(-200, -300), (1300, -300), (1300, 960), (-200, 960)]
    for b in K_:
        if b is not a and math.dist(a, b) < 420: P = halbiert(P, a, b)
    if len(P) < 3 or not (-80 < a[0] < W + 80 and -80 < a[1] < H + 80): continue
    c = (sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)); Q = []
    for p, q in zip(P, P[1:] + P[:1]):
        if math.dist(p, q) < 14: continue
        for t in (.16, .84): x, y = p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t; l = math.dist((x, y), c); Q.append((c[0] + (x - c[0]) * (l - 4) / l, c[1] + (y - c[1]) * (l - 4) / l))
    s += form(kurve(Q), '#fdeee2', '#f3d0ba', -6, -6, 2.2) + f'<ellipse cx="{f(c[0])}" cy="{f(c[1])}" rx="15" ry="12" fill="#b9a3d8" stroke="{INK}" stroke-width="1.8"/><circle cx="{f(c[0] - 3)}" cy="{f(c[1] - 2)}" r="3.4" fill="#8a70b3"/>'
v = lambda d: [(x, y + d) for x, y in mitte]; band = lambda a, b: kurve(v(a), False) + 'L' + kurve(v(b)[::-1], False)[1:] + 'Z'
s += f'<path d="{band(-D - 9, D + 9)}" fill="#fff"/><path d="{band(-D, D)}" fill="{PL}"/><path d="{band(D - 20, D)}" fill="{PLD}"/>'
for a, b in ((-D - 13, -D), (D, D + 13)):
    s += f'<path d="{band(a, b)}" fill="#fbe3dc" stroke="{INK}" stroke-width="2.6"/>'
    for x in range(70, 1060, 150): s += strich(f'M{x} {f(my(x) + a)}V{f(my(x) + b)}', 1.7); s += f'<ellipse cx="{x + 75}" cy="{f(my(x + 75) + (a + b) / 2)}" rx="14" ry="3.6" fill="#c9b6d6" stroke="{INK}" stroke-width="1.1"/>'
misch = lambda A, B, t: '#' + ''.join('%02x' % round(int(A[i:i + 2], 16) * (1 - t) + int(B[i:i + 2], 16) * t) for i in (1, 3, 5))
def farbe(t):
    A, B, C = ROTE, ('#b97fc4', '#8c539c', '#a267b0'), ('#7fa9e0', '#4a78bd', '#5f8dd0')
    return tuple(misch(a, b, t * 2) if t < .5 else misch(b, c, t * 2 - 1) for a, b, c in zip(A, B, C))
for i in range(13): x = 32 + i * 83; s += rote(x, my(x) + (-34 if i == 11 else (-20, 16, -8, 24)[i % 4]), 30, .64, (24, -16, 52, 8, -34)[i % 5], farbe(i / 12))
s += ''.join(plaettchen(x, my(x) + d, 11, i) for i, (x, d) in enumerate(((72, 38), (196, -40), (292, 42), (478, -44), (610, 40), (700, -42), (872, 42), (1010, -36))))
def schild(x, y, t, b, c): return f'<rect x="{x - b / 2}" y="{y - 20}" width="{b}" height="40" rx="9" fill="#fff" stroke="{c}" stroke-width="2.8"/>' + text(x, y + 8, t, 24)
R, G, B, O = '#d9303f', '#6fa32c', '#2d6fb4', '#e8960f'
def stoff(x, y1, y2, farbe):
    """Stoffpfeil mit unterbrochenem Ende"""
    v = 1 if y2 > y1 else -1; return ''.join(f'<rect x="{x - 7}" y="{min(y1 + v * k, y1 + v * (k + 7))}" width="14" height="7" fill="{farbe}" stroke="{INK}" stroke-width="1.5"/>' for k in (0, 12)) + pfeil((x, y1 + v * 24), (x, y2), farbe, 14, 16, 28)
s += stoff(84, 262, 442, R) + stoff(268, 324, 500, G) + stoff(335, 312, 128, G) + stoff(415, 334, 152, R) + stoff(665, 150, 340, B) + stoff(735, 520, 360, O) + stoff(905, 100, 276, O) + stoff(1000, 440, 274, B)
s += strich('M452 352Q540 368 612 358', 9, '#fff') + strich('M452 352Q540 368 612 358', 5) + f'<path d="M610 344L640 353L613 371Z" fill="{INK}" stroke="#fff" stroke-width="1.5"/>'
wort = lambda x, y, t: f'<text x="{x}" y="{y}" font-size="26" text-anchor="middle" fill="{INK}" font-weight="700" paint-order="stroke" stroke="#fff" stroke-width="6">{t}</text>'
s += zeiger((150, 200), (190, 66), (322, 66)) + zeiger((462, 66), (632, 66)) + zeiger((478, 168), (540, 66))
s += wort(258, 57, 'Kapillare') + wort(588, 57, 'Zellen') + wort(92, 474, 'Sauerstoff') + wort(268, 532, 'Nährstoffe') + wort(676, 112, 'Kohlenstoff-') + wort(676, 141, 'dioxid') + wort(735, 552, 'Abfallstoffe')
s += f'<rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" fill="none" stroke="{INK}" stroke-width="3"/>'
speichern(sys.argv[1], W, H, s)
