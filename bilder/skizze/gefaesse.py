import sys; from teile_blut import *
BL_ = ('#5fa0dc', '#2f6fb5', '#4384c9')
def skaliert(P, m, kx, ky): return [(m[0] + (x - m[0]) * kx, m[1] + (y - m[1]) * ky) for x, y in P]
def innen(P, m, d):
    """Umriss um d nach innen versetzt"""
    return [(x - (x - m[0]) / math.dist((x, y), m) * d, y - (y - m[1]) / math.dist((x, y), m) * d) for x, y in P]
def schnitt(name, P, m, dicke, farben, zellen, ringe, w=3):
    """Schnittfläche: Aussenschicht, Muskeln, helle Innenschicht aus flachen Zellen, Blut"""
    s = f'<path d="{kurve(P)}" fill="#fbcdb6" stroke="{INK}" stroke-width="{w}"/>'
    s += ''.join(f'<circle cx="{f(x)}" cy="{f(y)}" r="1.9" fill="#e5795f"/>' for x, y, _ in entlang((lambda Q: Q + Q[:1])(innen(P, m, 6.5)), 25))
    a = innen(P, m, 13); s += f'<path d="{kurve(a)}" fill="#f08a6c" stroke="{INK}" stroke-width="2"/>'
    for n in range(1, ringe + 1): s += strich(kurve(innen(P, m, 13 + (dicke - 13) * n / (ringe + 1))), 1.7, '#c9583f' if n % 2 else '#f9b9a0', f'stroke-dasharray="{50 + n * 11} {16 + n * 5} {22 + n * 7} 12"')
    b, c = innen(P, m, dicke), innen(P, m, dicke + 10); s += f'<path d="{kurve(b)}" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'
    k = len(P); s += ''.join(strich(f'M{f(b[i][0])} {f(b[i][1])}L{f(c[i][0])} {f(c[i][1])}', 1.6) for i in range(1, k, 2)); d = kurve(c)
    return s + f'<clipPath id="{name}"><path d="{d}"/></clipPath><path d="{d}" fill="{farben[0]}"/><g clip-path="url(#{name})"><path d="{kurve(skaliert(c, (m[0] + 40, m[1] - 30), .8, .86))}" fill="{farben[1]}"/>' + ''.join(rote(x, y, r, .68, q, F) for x, y, r, q, F in zellen) + f'</g><path d="{d}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
AM, VM = (392, 300), (672, 296)
A = [(AM[0] + 144 * math.cos(t * math.tau / 24), AM[1] + 144 * math.sin(t * math.tau / 24)) for t in range(24)]
V = [(566, 214), (580, 180), (610, 162), (648, 162), (688, 172), (726, 192), (756, 220), (776, 254), (783, 292), (776, 330), (756, 364), (726, 392), (690, 412), (650, 423), (612, 422), (582, 408), (568, 380), (561, 340), (558, 296), (560, 252)]
G, GD = '#eceef2', '#d3d6dd'
s = ''
# Arterie läuft hinter der Vene weiter
s += form('M446 168C500 198 546 220 600 252L700 300L664 418C628 440 560 448 500 446L402 445Z', G, GD, 0, -30, 2.8)
# Vene läuft nach rechts hinten weiter
s += form('M690 190C740 205 790 246 846 254C896 256 938 262 948 318C956 380 930 420 886 422C810 424 730 424 640 424Z', G, GD, -6, -34, 2.8)
s += schnitt('ar', A, AM, 66, ('#ee8f7e', '#e4606a'), [(362, 268, 32, 26, ROTE), (436, 304, 30, -58, ROTE), (384, 352, 28, 52, ROTE)], 5)
s += schnitt('ve', V, VM, 26, ('#5cbcea', '#a4dbf7'), [(650, 250, 36, -8, BL_), (730, 280, 31, -14, BL_), (694, 356, 33, 30, BL_)], 1)
s += strich('M20 92H560', 5.2, '#fff') + strich('M20 92H560', 2.2) + zeiger((380, 190), (300, 92)) + zeiger((640, 181), (560, 92))
s += zeiger((250, 270), (190, 176), (20, 176)) + zeiger((781, 306), (850, 176), (1016, 176))
s += text(20, 50, 'Muskeln in den', 26, 'start') + text(20, 81, 'Wänden der Blutgefässe', 26, 'start') + text(20, 166, 'Arterie', 26, 'start') + text(1016, 166, 'Vene', 26, 'end')
speichern(sys.argv[1], 1040, 466, s)
