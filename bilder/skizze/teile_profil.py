"""Gemeinsame Teile für bauch und brust: Person von der Seite (Blick nach rechts), Wirbelsäule, Atemwege, Pfeile."""
from teile_lunge import *
ROT, BLAU = '#c23b34', '#2d6fb4'; KN, KD = '#fbf3dc', '#e3d2a4'
K = Lage(262 - 597 * .74, 72 - 22 * .785, .74, .785); A = Lage(262 + 452 * .6036, 72 - 14 * .592, -.6036, .592)
RUECKEN = [(88, 229), (93, 262), (88, 296), (68, 328), (48, 368), (38, 422), (42, 490), (56, 556), (68, 612), (66, 656), (52, 700), (40, 750), (42, 826)]
def umriss(vorne):
    """vorne: Punkte der Vorderseite von unten nach oben, der Hals kommt dazu"""
    v = kurve(vorne + [(199, 306), K.p(520, 284)], False)
    kopf = K.d(KOPF.replace('C332 178 350 206 372 226C388 242 394 264 392 292', 'C331 170 342 198 362 222')); r = kurve(RUECKEN, False)
    kopf = kopf[:kopf.rindex('C')] + 'C' + f'{f(K.p(331, 0)[0])} {f(K.p(0, 172)[1])} 82 205 88 229'
    return f'<path d="{v}L{kopf[1:]}L{r[1:]}Z" fill="{HAUT}"/>' + strich(v, 3) + strich(kopf, 3) + strich(r, 3)
WS = [(119, 222), (123, 246), (120, 272), (110, 300), (98, 334), (90, 376), (87, 420), (89, 466), (96, 512), (106, 556), (113, 598), (113, 636), (106, 668), (97, 690)]
def wirbelsaeule():
    """7 Halswirbel, 12 Brustwirbel, 5 Lendenwirbel mit Bandscheiben und Dornfortsätzen, dann Kreuz- und Steissbein"""
    P = entlang(WS, 1); n = 24; masse = []; g = [9.4 + 9.6 * (i / (n - 1)) ** 1.35 for i in range(n)]; k = (len(P) - 1) / sum(g); lauf = 0; s1 = s2 = s3 = ''
    s3 += form(kurve([(108, 694), (96, 686), (84, 696), (70, 716), (60, 738), (56, 756), (62, 772), (72, 782), (74, 776), (68, 762), (72, 748), (84, 734), (98, 716)]), KN, KD, -3, -3, 2.1, strich('M100 708L84 697M90 724L74 712M78 740L64 732', 1.4))
    for i in range(n):
        h = g[i] * k; x, y, a = P[int(lauf + h / 2)]; lauf += h; b = 13 + 15 * (i / (n - 1)) ** 1.1; hh = h * .76
        # Dornfortsatz nach hinten: Brustwirbel schräg nach unten, Lendenwirbel breit
        l = (13, 15, 16, 17)[0] + (5 if i < 7 else 9 if i < 19 else 11); ab = 4 if i < 7 else 12 if i < 17 else 6; d = hh * (.42 if i < 19 else .62)
        q = [(-b * .42, -hh * .34), (-b * .42 - l * .55, -hh * .28 + ab * .4), (-b * .42 - l, ab - d * .4), (-b * .42 - l * .96, ab + d * .7), (-b * .42 - l * .45, ab * .5 + d * .9), (-b * .42, hh * .4)]
        w = f'transform="translate({f(x)} {f(y)}) rotate({f(a - 90)})"'
        s1 += f'<path {w} d="{kurve(q)}" fill="{KD}" stroke="{INK}" stroke-width="1.7"/>'
        s2 += f'<rect {w} x="{f(-b * .4)}" y="{f(hh * .3)}" width="{f(b * .8)}" height="{f(h * .5)}" rx="2" fill="#9fc3d8"/>' if i < n - 1 else ''
        s3 += f'<g {w}><path d="M{f(-b / 2)} {f(-hh / 2)}Q0 {f(-hh / 2 + 1.6)} {f(b / 2)} {f(-hh / 2)}Q{f(b / 2 - 2.6)} 0 {f(b / 2)} {f(hh / 2)}Q0 {f(hh / 2 - 1.6)} {f(-b / 2)} {f(hh / 2)}Q{f(-b / 2 + 2)} 0 {f(-b / 2)} {f(-hh / 2)}Z" fill="{KN}" stroke="{INK}" stroke-width="1.8"/><path d="M{f(-b * .32)} {f(hh * .27)}H{f(b * .32)}" stroke="{KD}" stroke-width="2.2"/></g>'
    return s1 + s2 + s3
LUFTWEG = 'M465 241C460 232 466 214 482 200C506 184 548 180 596 183C636 186 664 200 668 232C671 262 662 292 650 316L648 344L602 344L604 300C612 288 616 276 612 266C590 252 550 246 520 249C500 251 488 256 474 257L475 250C500 240 548 236 590 238C606 238 618 243 625 251C628 243 620 233 606 230C560 226 510 227 486 232C480 234 474 240 465 241Z'
def atemwege():
    tr = [(157, 262), (155, 290), (152, 316), (150, 346)]
    s = strich(kurve(tr, False), 25, INK, 'style="stroke-linecap:butt"') + strich(kurve(tr, False), 20.4, LUFT, 'style="stroke-linecap:butt"')
    s += ''.join(strich(f'M{f(x - 10)} {f(y)}Q{f(x)} {f(y + 5)} {f(x + 10)} {f(y)}', 1.7, '#3f7596') for x, y, a in entlang(tr, 10)[2:])
    s += form(A.d(LUFTWEG), BL, BD, 3, -3, 2.3)
    s += form(kurve(A.P([(484, 272), (506, 260), (540, 256), (574, 262), (590, 280), (592, 302), (578, 316), (540, 316), (504, 306), (488, 292)])), '#f0a3a0', '#d97f80', 3, -4, 2.1)
    return s + form(kurve(A.P([(611, 312), (600, 300), (594, 284), (596, 268), (604, 260), (612, 266), (614, 284), (616, 304)])), KN, KD, 2, -2, 1.8)
def pfeil(a, b, farbe, d=11, k=17, kl=26):
    """Blockpfeil von a nach b mit dunkler Kontur"""
    l = math.dist(a, b); u = ((b[0] - a[0]) / l, (b[1] - a[1]) / l); q = (-u[1], u[0]); p = lambda t, v: f'{f(a[0] + u[0] * t + q[0] * v)} {f(a[1] + u[1] * t + q[1] * v)}'
    return f'<path d="M{p(0, d / 2)}L{p(l - kl, d / 2)}L{p(l - kl, k)}L{p(l, 0)}L{p(l - kl, -k)}L{p(l - kl, -d / 2)}L{p(0, -d / 2)}Z" fill="{farbe}" stroke="{INK}" stroke-width="2"/>'
def text(x, y, t, g=24, a='middle', farbe=INK, fett=700): return f'<text x="{x}" y="{y}" font-size="{g}" text-anchor="{a}" fill="{farbe}" font-weight="{fett}">{t}</text>'
def blatt(links, rechts):
    """beide Personen (rechts gespiegelt) mit Überschriften und Luftpfeilen"""
    s = links + f'<g transform="matrix(-1 0 0 1 1040 0)">{rechts}</g>' + text(150, 40, 'Einatmen', 32, farbe=ROT) + text(890, 40, 'Ausatmen', 32, farbe=BLAU) + text(362, 200, 'Luft', 24, 'start') + text(684, 200, 'Luft', 24, 'end')
    return s + pfeil((352, 192), (276, 192), ROT, 13, 16, 28) + pfeil((770, 192), (694, 192), BLAU, 13, 16, 28)
def unten(links, rechts): return ''.join(text(x, 870 + 28 * i, t, 22, a, fett=400) for x, a, z in ((20, 'start', links), (1020, 'end', rechts)) for i, t in enumerate(z))
