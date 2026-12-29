"""Blutzellen, Plättchen und Pfeile für blut, gerinn, gefaesse, kapillare"""
import random; from teile_profil import *
PL, PLD = '#fdf0b4', '#f1d97c'; ROTE = ('#e8605f', '#c23c40', '#d24a4c')
def rote(x, y, r=26, flach=.66, a=0, farben=ROTE):
    """rote Blutzelle: Scheibe mit Delle"""
    h, d, m = farben; ry = r * flach; g = lambda rx, y2, fa, st='': f'<ellipse cy="{f(y2)}" rx="{f(rx)}" ry="{f(rx * flach)}" fill="{fa}" {st}/>'
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})">' + g(r, 0, d, f'stroke="{INK}" stroke-width="2.2"') + f'<ellipse cx="{f(-r * .05)}" cy="{f(-ry * .1)}" rx="{f(r * .9)}" ry="{f(ry * .85)}" fill="{h}"/>' + g(r * .52, 0, m, f'stroke="{INK}" stroke-width="1.3"') + f'<path d="M{f(-r * .34)} {f(ry * .16)}Q0 {f(ry * .5)} {f(r * .34)} {f(ry * .16)}" fill="none" stroke="{h}" stroke-width="2.4" stroke-linecap="round"/></g>'
def plaettchen(x, y, r=11, saat=1, w=1.7):
    z = random.Random(saat * 7 + 3); n = 7; P = []
    for i in range(2 * n):
        t = math.pi * i / n + z.uniform(-.12, .12); q = r * (z.uniform(1.0, 1.25) if i % 2 else z.uniform(.55, .72)); P.append((x + q * math.cos(t), y + q * math.sin(t) * .86))
    d = 'M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in P) + 'Z'
    return f'<path d="{d}" fill="#f5cf45" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/><circle cx="{f(x - r * .15)}" cy="{f(y - r * .1)}" r="{f(r * .22)}" fill="#c99a1e"/>'
def weisse(x, y, r=46, a=0, saat=2):
    z = random.Random(saat); n = 22; P = [(x + (r + (2.6 if i % 2 else -1.6)) * math.cos(i * math.pi / n), y + (r + (2.6 if i % 2 else -1.6)) * math.sin(i * math.pi / n)) for i in range(2 * n)]
    k = f'<g transform="translate({f(x)} {f(y)}) rotate({a}) scale({f(r / 46)})"><path d="M-26 -8C-28 -26 -10 -30 -4 -18C2 -8 8 -8 14 -16C24 -28 34 -12 28 4C22 22 4 26 -8 20C-22 14 -26 4 -26 -8Z" fill="#b9a3d8" stroke="{INK}" stroke-width="2"/><path d="M-18 -10C-18 -18 -12 -20 -9 -14M18 -8C22 -12 26 -4 22 4" fill="none" stroke="#e4d8f2" stroke-width="3" stroke-linecap="round"/></g>'
    pk = ''.join(f'<circle cx="{f(x + q * math.cos(t))}" cy="{f(y + q * math.sin(t))}" r="1.8" fill="{INK}"/>' for t, q in ((z.uniform(0, 6.28), z.uniform(r * .7, r * .86)) for _ in range(13)))
    return form(kurve(P), '#e9f0fa', '#c0cfe8', -5, -5, 2.3, pk + k)
