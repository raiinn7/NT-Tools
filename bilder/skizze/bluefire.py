import sys; from teile_profil import *
W, H = 480, 300; s = ''
s += f'<rect width="{W}" height="{H}" fill="#d9edf8"/>'
s += '<circle cx="432" cy="44" r="20" fill="#fbdc6c"/>'
for x, y, k in ((70, 44, 1), (330, 30, .8), (214, 66, .62)): s += f'<path transform="translate({x} {y}) scale({k})" d="M-34 12C-44 12 -44 -4 -31 -4C-30 -18 -10 -20 -5 -10C2 -20 20 -16 20 -4C34 -6 36 12 24 12Z" fill="#fff" stroke="#9dbccb" stroke-width="2"/>'
# Hügel und Boden
s += f'<path d="{kurve([(-20, 236), (50, 206), (130, 226), (220, 204), (320, 226), (410, 200), (500, 224)], False)}L500 320L-20 320Z" fill="#b5d99a"/>'
s += f'<path d="{kurve([(-20, 262), (110, 254), (250, 260), (380, 252), (500, 260)], False)}L500 320L-20 320Z" fill="#8cc06d" stroke="{INK}" stroke-width="1.8"/>'
baum = lambda x, y, k: f'<g transform="translate({x} {y}) scale({k})"><path d="M-3 0V-12H3V0Z" fill="#9a6b45" stroke="{INK}" stroke-width="1.6"/><path d="M0 -62L13 -40H7L18 -24H10L21 -8H-21L-10 -24H-18L-7 -40H-13Z" fill="#4f9a5b" stroke="{INK}" stroke-width="2"/><path d="M0 -62L13 -40H7L18 -24H10L21 -8H8C10 -26 8 -44 0 -62Z" fill="#3a7d47"/></g>'
s += baum(26, 262, .95) + baum(52, 268, .7) + baum(456, 262, .9) + baum(206, 266, .6)
# Bahn: Auffahrt, Abfahrt, Looping, Ausfahrt
auf = [(-20, 246), (40, 246), (72, 228), (98, 170), (120, 100), (142, 56), (166, 42), (188, 56), (206, 100), (226, 172), (248, 224), (282, 246), (322, 247)]
loop = [(322, 247), (362, 238), (388, 206), (396, 160), (384, 112), (352, 84), (318, 84), (286, 112), (274, 160), (284, 208), (312, 240), (352, 250), (400, 246), (440, 238), (500, 236)]
yb = 262; st = ''
def stuetze(x, y, b=9):
    q = ''; n = max(1, round((yb - y) / 34)); l = lambda t: (x - 2.5 - b * t, y + (yb - y) * t); r = lambda t: (x + 2.5 + b * t, y + (yb - y) * t)
    for i in range(n): a, c = i / n, (i + 1) / n; q += strich(f'M{f(l(a)[0])} {f(l(a)[1])}L{f(r(c)[0])} {f(r(c)[1])}M{f(r(a)[0])} {f(r(a)[1])}L{f(l(c)[0])} {f(l(c)[1])}', 1.5, '#7d8f98')
    return q + strich(f'M{f(l(0)[0])} {y}L{f(l(1)[0])} {yb}M{f(r(0)[0])} {y}L{f(r(1)[0])} {yb}', 3.4, INK) + strich(f'M{f(l(0)[0])} {y}L{f(l(1)[0])} {yb}M{f(r(0)[0])} {y}L{f(r(1)[0])} {yb}', 1.6, '#c4d0d6')
s += stuetze(103, 156) + stuetze(166, 50, 13) + stuetze(225, 168)
s += ''.join(strich(d, 4.2) + strich(d, 2, '#c4d0d6') for d in ('M390 128L430 262', 'M280 128L240 262'))
def gleis(E):
    bu = 'style="stroke-linecap:butt"'; r = lambda d: 'M' + 'L'.join(f'{f(x + math.sin(math.radians(a)) * d)} {f(y - math.cos(math.radians(a)) * d)}' for x, y, a in E[::3] + E[-1:])
    q = ''.join(strich(f'M{f(x + math.sin(math.radians(a)) * 5)} {f(y - math.cos(math.radians(a)) * 5)}L{f(x - math.sin(math.radians(a)) * 5)} {f(y + math.cos(math.radians(a)) * 5)}', 1.8, '#24569b') for x, y, a in E[4::9])
    return q + strich(r(5), 4.6, INK, bu) + strich(r(5), 2.8, '#4a90dc', bu) + strich(r(-5), 6, INK, bu) + strich(r(-5), 4, '#2f74c4', bu)
G_ = entlang(auf + loop[1:], 1); t = min(range(len(G_)), key=lambda i: math.dist(G_[i][:2], (318, 84)))
s += gleis(G_[t:]) + gleis(G_[:t + 1])
# Zug in der Abfahrt
E = entlang(auf, 1); i0 = min(range(len(E)), key=lambda i: math.dist(E[i][:2], (196, 74)))
farb = ('#f0c04a', '#7bb8e8', '#9cc37a', '#f0a3a0')
for n in range(3):
    x, y, a = E[i0 + (n - 1) * 27 + 8]; g = ''
    for m, dx in enumerate((-5.5, 5.5)): g += f'<path d="M{dx - 3.4} -12C{dx - 4} -17 {dx + 4} -17 {dx + 3.4} -12Z" fill="{farb[(n + m) % 4]}" stroke="{INK}" stroke-width="1.2"/><path d="M{dx - 2} -15L{dx - 5} -26M{dx + 2} -15L{dx + 1} -27" stroke="{INK}" stroke-width="3.4"/><path d="M{dx - 2} -15L{dx - 5} -26M{dx + 2} -15L{dx + 1} -27" stroke="#f6d3b5" stroke-width="1.7"/><circle cx="{dx}" cy="-19.5" r="3.9" fill="#f6d3b5" stroke="{INK}" stroke-width="1.3"/><path d="M{dx - 3.9} -20C{dx - 3.5} -25 {dx + 3.5} -25 {dx + 3.7} -21Z" fill="{("#7a4a2b", "#2b3438", "#d9a441")[(n + m) % 3]}"/>'
    g += f'<path d="M-12 -5H12L{13 if n < 2 else 17} -9L{11 if n < 2 else 12} -14H-12Z" fill="#e8504e" stroke="{INK}" stroke-width="1.9"/><path d="M-11 -7H11" stroke="#b5322f" stroke-width="2"/><circle cx="-7" cy="-4.4" r="2.5" fill="{INK}"/><circle cx="7" cy="-4.4" r="2.5" fill="{INK}"/>'
    s += f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})">{g}</g>'
s += baum(438, 284, .62) + baum(250, 290, .5)
speichern(sys.argv[1], W, H, s)
