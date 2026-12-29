import sys; from teile_blut import *
z = random.Random(11); s = ''; H = 440
def feld(X, i):
    """ein Bild: Blutgefäss (links), Gewebe und Hautoberfläche (rechts), Wunde auf Höhe 190"""
    li = [(16, -10), (16, 90), (16, 200), (18, 262), (30, 306), (44, 345), (30, 384), (18, 420), (16, 470)] if i == 1 else [(16, -10), (16, 150), (16, 300), (16, 470)]
    re_ = [(138, 232), (136, 262), (126, 306), (112, 345), (126, 384), (136, 420), (138, 470)] if i == 1 else [(138, 226), (138, 300), (138, 380), (138, 470)]
    ro = [(138, -10), (138, 60), (138, 120), (138, 152)]; v = lambda P, d: [(x + d, y) for x, y in P]; g = ''
    # Gewebe mit Haut, durch die Wunde offen
    for a, b in ((-10, 152), (228, 470)):
        w = lambda x, d: f(x + d)
        rand = f'M150 {a}L{232} {a}L{232} {b - 6 if b < 200 else b}' if b < 200 else f'M232 {a + 6}L232 {b}'
        g += f'<path d="M{104 if i == 1 and b > 200 else 140} {a}H232V{b}H{104 if i == 1 and b > 200 else 140}Z" fill="#fbe0d0"/><path d="M212 {a}H232V{b}H212Z" fill="#f3c3a5"/>' + strich(f'M212 {a}V{b}', 1.6) + strich(f'M232 {a}V{b}', 2.8) + strich(f'M150 {152 if b < 200 else 228}H232', 2.8)
        g += ''.join(strich(f'M{x} {y}q8 -5 16 0', 1.6, '#dba98c') for x, y in ((160, a + 34), (184, a + 62), (166, a + 98), (188, a + 128), (162, a + 164), (182, a + 196)) if y < b - 12)
    # Blutplasma
    lum = [(x, y) for x, y in li] + ([(138, 470)] if 0 else []) + re_[::-1]
    d = kurve(li, False) + 'L' + kurve(re_[::-1], False)[1:] + ('L232 229C254 222 262 204 256 188C250 168 246 156 232 151L138 152' if i == 1 else 'L138 152') + 'L138 -10Z'
    g += f'<path d="{d}" fill="{PL}"/>' + strich(kurve(v(li, 8), False), 14, PLD, 'style="stroke-linecap:butt"')
    if i == 1: g += strich('M232 228C254 222 262 204 256 188C250 168 246 156 232 152', 2.6) + f'<path d="M262 214C262 206 268 202 270 194C274 204 278 208 276 216C274 222 264 222 262 214Z" fill="{PL}" stroke="{INK}" stroke-width="2"/>'
    # Gefässwände: rosa Zellschicht, aussen rot
    for P, k in ((li, -1), (ro, 1), (re_, 1)):
        for d_, c in ((k * 13, '#e8706e'), (0, '#fbe3dc')):
            A, B = v(P, d_), v(P, d_ + k * (6 if d_ else 13)); g += f'<path d="{kurve(A, False)}L{kurve(B[::-1], False)[1:]}Z" fill="{c}" stroke="{INK}" stroke-width="2"/>'
        E = [p for p in entlang(P, 2) if 0 < p[1] < H]
        for y in (60, 118, 280, 345, 410) if k < 0 else (60, 118) if P is ro else (300, 390):
            q = min(E, key=lambda p: abs(p[1] - y)); g += strich(f'M{f(q[0])} {f(q[1])}h{k * 13}', 1.5)
    L_ = {1: [(48, 28, 20, 20), (100, 40, 19, -30), (62, 92, 20, -20), (112, 104, 17, 50), (46, 154, 19, 60), (96, 172, 22, 10), (150, 188, 21, 14), (204, 206, 20, -12), (214, 174, 16, 30), (60, 222, 19, -20), (104, 246, 20, 24), (58, 276, 16, 50), (78, 322, 17, 80), (76, 372, 17, 74), (54, 414, 18, 20), (104, 408, 19, -24)],
          2: [(50, 26, 20, 16), (104, 42, 19, -34), (62, 86, 20, -14), (44, 140, 18, 62), (78, 170, 20, 14), (48, 222, 20, -26), (88, 262, 19, 30), (50, 296, 18, 66), (108, 318, 20, -14), (62, 356, 20, 20), (104, 398, 19, 48), (48, 414, 17, -10)],
          3: [(56, 30, 20, -14), (108, 48, 19, 36), (46, 88, 18, 58), (76, 134, 20, 8), (46, 186, 19, -28), (72, 236, 20, 24), (106, 286, 19, -30), (50, 304, 18, 56), (84, 350, 20, 10), (46, 398, 18, -20), (110, 406, 19, 44)]}[i]
    g += ''.join(rote(x, y, r, .64, a) for x, y, r, a in L_)
    frei = {1: [(84, 62), (36, 116), (120, 142), (128, 214), (176, 172), (234, 200), (80, 200), (40, 252), (92, 296), (90, 436), (184, 216)], 2: [(82, 20), (34, 60), (108, 128), (100, 210), (34, 256), (72, 324), (118, 358), (80, 424)], 3: [(80, 72), (32, 134), (102, 240), (34, 262), (74, 296), (118, 336), (76, 392)]}[i]
    g += ''.join(plaettchen(x, y, 8.5, n + i * 5, 1.5) for n, (x, y) in enumerate(frei))
    if i > 1:   # Pfropf aus Blutplättchen in der Wunde
        P = [(x + z.uniform(-3, 3), y + z.uniform(-3, 3)) for y in range(142, 244, 13) for x in range(122, 196, 14) if ((x - 152) / 42) ** 2 + ((y - 190) / 54) ** 2 < 1.05 and not (x > 150 and (y < 160 or y > 222))]
        g += ''.join(plaettchen(x, y, 11.5, n + 40, 1.5) for n, (x, y) in enumerate(P))
        g += ''.join(rote(x, y, 12, .66, a) for x, y, a in ((150, 176, 20), (160, 208, -30)))
    bo = {2: [(104, 98), (92, 116), (116, 160), (98, 142), (112, 226), (94, 236), (108, 280), (122, 262), (90, 190)], 3: [(106, 108), (94, 160), (112, 262), (96, 208)]}.get(i, [])
    g += ''.join(f'<circle cx="{x}" cy="{y}" r="4.6" fill="#35a79c" stroke="{INK}" stroke-width="1.3"/>' for x, y in bo)
    if i == 3:  # Fäden aus Proteinen
        for n in range(15):
            y = 144 + n * 6.6; b = math.sqrt(max(.1, 1 - ((y - 190) / 56) ** 2)); a = (150 - 40 * b, y + z.uniform(-5, 5)); e = (150 + 40 * b, y + z.uniform(-16, 16)); m = [(a[0] + (e[0] - a[0]) * t, a[1] + (e[1] - a[1]) * t + z.uniform(-15, 15)) for t in (.28, .55, .8)]
            d = kurve([a] + m + [e], False); g += strich(d, 4.6) + strich(d, 2.6, '#3fb8a6')
    return f'<g transform="translate({X} 0)"><clipPath id="f{i}"><path d="M-6 6H284V{H - 4}H-6Z"/></clipPath><g clip-path="url(#f{i})">{g}</g></g>'
def ruf(X, p, y, t, x2, knick=262, zwei=None):
    """Beschriftung rechts neben dem Bild, Text steht auf der Linie"""
    d = f'M{X + p[0]} {p[1]}L{X + knick} {y}H{X + x2}'; r = strich(d, 5.2, '#fff') + strich(d, 2.2) + f'<circle cx="{X + p[0]}" cy="{p[1]}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>'
    return r + ''.join(text(X + x2, y - 9 - 27 * n, z_, 25, 'end', fett=600) for n, z_ in enumerate((zwei, t) if zwei else (t,)))
fluss = lambda d, sp: strich(d, 3.4) + f'<path d="{sp}" fill="{INK}"/>'
X1, X2, X3 = 28, 484, 940
s += feld(X1, 1) + feld(X2, 2) + feld(X3, 3)
for X in (X1, X2, X3): s += fluss(f'M{X + 76} 424V46', f'M{X + 69} 50L{X + 76} 24L{X + 83} 50Z')
s += fluss(f'M{X1 + 76} 262C{X1 + 78} 212 {X1 + 96} 196 {X1 + 140} 196H{X1 + 186}', f'M{X1 + 184} 189L{X1 + 210} 196L{X1 + 184} 203Z')
s += pfeil((4, 345), (46, 345), INK, 7, 9, 15) + pfeil((214, 345), (170, 345), INK, 7, 9, 15)
s += ruf(X1, (150, 72), 72, 'Blutgefäss', 430) + ruf(X1, (222, 178), 178, 'Wunde', 430, 300) + ruf(X1, (146, 236), 292, 'Verletzung des', 430, 262, 'Blutgefässes') + ruf(X1, (232, 396), 396, 'Hautoberfläche', 440)
s += ruf(X2, (176, 190), 190, 'Blutplättchen', 412) + ruf(X2, (108, 280), 300, 'Botenstoffe', 412) + ruf(X3, (178, 186), 186, 'Fäden aus Proteinen', 500)
speichern(sys.argv[1], 1452, 444, s)
