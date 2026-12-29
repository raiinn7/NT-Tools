import sys; from teile_blut import *
o = [(44, 118), (180, 148), (360, 168), (540, 176), (720, 166), (900, 140), (1024, 114)]; u = [(10, 404), (180, 440), (360, 464), (540, 472), (720, 460), (900, 432), (1060, 400)]
versch = lambda P, d: [(x + (d * .12 if x < 300 else -d * .12 if x > 800 else 0), y + d) for x, y in P]
band = lambda A, B: kurve(A, False) + 'L' + kurve(B[::-1], False)[1:] + 'Z'
s = f'<path d="{band(o, u)}" fill="{PL}"/>' + f'<clipPath id="pl"><path d="{band(o, u)}"/></clipPath><path clip-path="url(#pl)" d="{band(versch(u, -34), u)}" fill="{PLD}"/>'
# Innenseite der hinteren Gefässwand
s += f'<path d="{band(o, versch(o, 30))}" fill="#f8c6bd" stroke="{INK}" stroke-width="1.6"/>'
oa, ua = versch(o, -24), versch(u, 24)
def wand(P, Q):
    """Gefässwand aus flachen Zellen mit Zellkernen"""
    r = f'<path d="{band(P, Q)}" fill="#fbe3dc" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round"/>'
    A, B = entlang(P, 3), entlang(Q, 3); n = 8
    for i in range(1, n): a, b = A[len(A) * i // n], B[len(B) * i // n]; r += strich(f'M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}', 1.8)
    for i in range(n): a, b = A[int(len(A) * (i + .5) / n)], B[int(len(B) * (i + .5) / n)]; r += f'<ellipse cx="{f((a[0] + b[0]) / 2)}" cy="{f((a[1] + b[1]) / 2)}" rx="15" ry="5" transform="rotate({f(a[2])} {f((a[0] + b[0]) / 2)} {f((a[1] + b[1]) / 2)})" fill="#c9b6d6" stroke="{INK}" stroke-width="1.3"/>'
    return r
s += wand(oa, o) + strich(kurve([(44, 118), (36, 210), (22, 310), (10, 404)], False), 2.6) + strich(kurve([(1024, 114), (1034, 210), (1046, 310), (1060, 400)], False), 2.6)
zellen = [(92, 186, 30, -18), (112, 296, 27, 62), (196, 268, 28, 12), (56, 340, 22, 10), (300, 190, 29, 24), (392, 240, 33, -14), (262, 396, 29, -20), (344, 330, 28, 70), (372, 418, 27, 8), (500, 214, 27, 28), (556, 262, 30, -30), (520, 424, 28, 14), (462, 404, 24, 74), (640, 208, 27, -8), (628, 400, 31, -16), (762, 208, 31, 20), (800, 300, 28, 66), (858, 208, 26, -24), (900, 390, 29, -10), (960, 172, 29, 10), (984, 262, 27, -52), (1000, 368, 28, 20), (724, 424, 24, -30)]
s += ''.join(rote(x, y, r, .64, a) for x, y, r, a in zellen)
s += ''.join(plaettchen(x, y, r, i) for i, (x, y, r) in enumerate([(150, 346, 13), (236, 214, 13), (318, 268, 12), (436, 190, 13), (585, 350, 15), (700, 262, 13), (690, 192, 11), (560, 330, 10), (850, 350, 13), (924, 262, 13), (320, 444, 11), (816, 420, 12), (606, 446, 10), (1016, 312, 11)]))
s += weisse(455, 322, 52, 0, 2) + weisse(898, 306, 44, 30, 5)
s += wand(u, ua)
# Weisse Blutzelle verlässt das Blutgefäss
raus = 'M150 392C174 376 214 384 224 408C230 426 214 434 200 440C192 446 192 456 204 464C228 476 232 508 210 522C186 536 150 526 144 500C140 480 156 470 168 462C176 454 172 446 160 440C140 430 134 406 150 392Z'
s += '<g transform="translate(-46 -7)">' + form(raus, '#e9f0fa', '#c0cfe8', -5, -5, 2.6, f'<path d="M166 404C174 394 190 398 192 412C194 430 186 440 186 454C186 470 206 480 202 498C198 512 176 512 170 500C164 486 178 470 177 454C176 438 158 424 166 404Z" fill="#b9a3d8" stroke="{INK}" stroke-width="1.8"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="1.8" fill="{INK}"/>' for x, y in ((152, 412), (208, 408), (206, 426), (156, 492), (214, 488), (212, 506), (160, 512))))
s += strich('M130 530C112 548 108 562 112 580', 4) + f'<path d="M102 574L114 596L122 572Z" fill="{INK}"/></g>'
for P in (((300, 190), (344, 80), (390, 80)), ((455, 322), (610, 80), (670, 80)), ((585, 350), (640, 322), (1100, 322)), ((690, 392), (730, 414), (1100, 414))): s += zeiger(*P)
speichern(sys.argv[1], 1290, 610, s)
