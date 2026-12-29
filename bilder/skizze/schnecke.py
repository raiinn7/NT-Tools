"""Kapitel 3: Aufbau der Hörschnecke. Aufruf: python3 schnecke.py ziel/schnecke.svg (schreibt auch schnecke_l.svg)
Der runde Ausschnitt rechts wird unverändert aus dem vorhandenen SVG am Zielort übernommen."""
import sys, re; from skizze import *
alt = open(sys.argv[1]).read(); AUSSCHNITT = re.search(r'<g clip-path="url\(#hz\)">.*?</g>', alt, re.S).group(0)
s = '<defs><clipPath id="hz"><circle cx="911" cy="272" r="187"/></clipPath></defs>'
def zug(*P):
    d = 'M%s %s' % P[0] + 'L' + 'L'.join('%s %s' % p for p in P[1:])
    return strich(d, 5.2, '#fff') + strich(d, 2.2) + f'<circle cx="{P[0][0]}" cy="{P[0][1]}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>'
def text(x, y, t): return f'<text x="{x}" y="{y}" font-size="21" text-anchor="middle" fill="{INK}" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="5" stroke-linejoin="round">{t}</text>'
# --- Schneckengang: Spirale (r nimmt nach innen ab), davor das fast gerade Anfangsstück ---
C = (484, 232); M = []   # (x, y, halbe Breite)
for x, y, b in ((222, 306, 25), (248, 330, 27), (290, 361, 29), (340, 388, 31), (392, 408, 31.5)): M.append((x, y, b))
i = -2
while i <= 45:
    t = i * 22.5 / 360; a = math.radians(46 - t * 360); r = 186 - 68 * t + 5 * t * t
    M.append((C[0] + math.cos(a) * r, C[1] + math.sin(a) * r, (62 - 9.5 * t) / 2)); i += 1
def normale(i):
    a, b = M[max(0, i - 1)], M[min(len(M) - 1, i + 1)]; l = math.dist(a[:2], b[:2]); return (b[1] - a[1]) / l, -(b[0] - a[0]) / l
def seite(k, ab=0, bis=None): return [(M[i][0] + normale(i)[0] * M[i][2] * k, M[i][1] + normale(i)[1] * M[i][2] * k) for i in range(len(M))[ab:bis]]
def band(k1, k2, ab=0, bis=None, rund=0):
    A, B = seite(k1, ab, bis), seite(k2, ab, bis)[::-1]; (x, y), (u, v) = A[-1], B[0]; r = math.dist(A[-1], B[0]) / 2
    return kurve(A, False) + (f'A{f(r)} {f(r)} 0 0 1 {f(u)} {f(v)}' if rund else f'L{f(u)} {f(v)}') + 'C' + kurve(B, False).split('C', 1)[1] + 'Z'
GR, GD = '#8fd08c', '#57a35e'
ganz = band(1, -1, rund=1)
s += f'<path d="{ganz}" fill="{GR}" stroke="{INK}" stroke-width="5.6" stroke-linejoin="round"/><path d="{ganz}" fill="{GR}"/>'
s += f'<path d="{band(-.8, -1)}" fill="{GD}"/>'
s += f'<path d="{band(.8, -.8, 0, None, 1)}" fill="#eef8ea"/><path d="{band(-.48, -.8)}" fill="#cfe8cc"/>'
s += strich(kurve(seite(.62), False), 1.5, '#4f8a55', 'stroke-dasharray=".1 4.2"') + strich(kurve(seite(-.62), False), 1.5, '#4f8a55', 'stroke-dasharray=".1 4.2"')
# Membran mit Sinneszellen
mem = band(.44, -.44, 1, -1, 1)
s += f'<path d="{mem}" fill="#f4a259" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><path d="{band(-.2, -.44, 1, -1)}" fill="#e08439"/>'
s += f'<path d="{band(.13, -.13, 1, -1, 1)}" fill="#ffe272" stroke="#a8641c" stroke-width="1.1" stroke-linejoin="round"/>'
for k in (.29, -.29): s += strich(kurve(seite(k, 2, -1), False), 3, '#8f4a14', 'stroke-dasharray=".1 8.4"')
# --- Trommelfell und Gehörknöchelchen ---
s += '<g transform="translate(42 352) rotate(16)">' + form('M4 -56C24 -34 24 32 0 58C-22 36 -24 -32 4 -56Z', '#f6aeb4', '#dc7683', -5, -2, 2.6, ''.join(strich(f'M6 -30L{x} {y}', 1.4, '#a8404f') for x, y in ((-18, -26), (-20, -4), (-18, 18), (-10, 40), (2, 54), (14, 34), (19, 8)))) + '</g>'
s += strich('M150 316C160 304 172 302 186 306M150 318C160 334 174 338 188 334', 12.4) + strich('M150 316C160 304 172 302 186 306M150 318C160 334 174 338 188 334', 7.6, '#f0a04c')
s += form('M80 234C94 236 100 250 94 264C88 274 82 280 78 292C72 306 66 316 60 328C56 336 46 334 47 325C49 308 54 292 60 278C61 268 56 262 57 252C59 240 68 232 80 234Z', '#fbe06a', '#dfb53a', -4, -3, 2.6)
s += form('M96 254C104 244 118 246 126 252C134 246 142 240 150 242C156 244 156 252 150 256C142 260 136 264 134 272C134 286 142 302 152 314C158 322 152 331 144 328C130 322 120 304 115 290C106 286 100 282 96 274C93 266 92 260 96 254Z', '#9ccdec', '#649fcb', -4, -3, 2.6)
# --- Vorhof mit ovalem Fenster und Gleichgewichtsorgan ---
s += form(kurve([(188, 292), (204, 274), (226, 268), (246, 282), (250, 306), (240, 330), (220, 344), (200, 340), (187, 320)]), GR, GD, -6, -6, 2.7)
s += form('M186 292C194 290 199 298 200 316C201 334 197 348 190 348C181 346 178 332 178 318C178 304 180 294 186 292Z', '#f0a04c', '#cf7a2a', -3, -2, 2.4)
LH, LD = '#c3b0ea', '#947dc9'
s += rohr([(226, 262), (244, 204), (270, 134), (300, 88), (326, 92), (326, 130), (298, 184), (258, 232), (236, 262)], 24, LH, LD, 2.7)
s += rohr([(206, 262), (170, 228), (144, 180), (133, 132), (146, 92), (176, 78), (202, 96), (212, 140), (214, 196), (218, 262)], 24, LH, LD, 2.7)
s += rohr([(206, 262), (158, 256), (118, 242), (104, 216), (118, 192), (152, 190), (184, 210), (208, 244)], 23, LH, LD, 2.7)
s += form(kurve([(182, 240), (200, 218), (228, 214), (250, 230), (256, 254), (244, 274), (218, 280), (192, 270), (180, 256)]), LH, LD, -7, -7, 2.7)
# --- Ausschnitt rechts wie bisher ---
s += '<path d="M618 359L758 164M617 382L784 408" fill="none" stroke="#5d6f70" stroke-width="2.5"/><circle cx="609" cy="370" r="14" fill="none" stroke="#5d6f70" stroke-width="4"/><circle cx="911" cy="272" r="187" fill="#fdfaf4"/>' + AUSSCHNITT
s += '<circle cx="911" cy="272" r="187" fill="none" stroke="#fff" stroke-width="9"/><circle cx="911" cy="272" r="187" fill="none" stroke="#5d6f70" stroke-width="4.5"/>'
s += zug((134, 132), (120, 100), (120, 60)) + zug((622, 96), (622, 60)) + zug((84, 258), (150, 440), (150, 524)) + zug((963, 175), (963, 60)) + zug((829, 413), (829, 524))
t = text(120, 41, 'Gleichgewichtsorgan') + text(622, 41, 'Hörschnecke') + text(150, 557, 'Gehörknöchelchen') + text(963, 41, 'Härchen') + text(829, 545, 'Membran mit') + text(829, 569, 'Sinneszellen')
open(sys.argv[1], 'w').write(svg(1160, 590, s)); open(sys.argv[1].replace('.svg', '_l.svg'), 'w').write(svg(1160, 590, s + t))
