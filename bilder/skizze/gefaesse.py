import sys; from teile_blut import *
BL_ = ('#7fa9e0', '#4a78bd', '#5f8dd0')
def gefaess(cx, cy, rx, ry, b, innen, dicke, farben, zellen, ring, wobble=0):
    """Blutgefäss: Schnittfläche vorne, Rohr läuft nach rechts hinten weiter"""
    el = lambda a, c, w=0: kurve([(cx + (a + w * math.sin(2 * t + 1)) * math.cos(t), cy + (c + w * math.cos(3 * t)) * math.sin(t)) for t in (i * math.pi / 14 for i in range(28))])
    k = .8; X = cx + b; Y = cy - 14; o = ((cx + 8, cy - ry + .5), (X, Y - ry * k)); u = ((cx + 8, cy + ry - .5), (X, Y + ry * k))
    rohr_ = f'M{f(o[0][0])} {f(o[0][1])}C{f(cx + b * .4)} {f(cy - ry * .98)} {f(cx + b * .7)} {f(Y - ry * k)} {f(X)} {f(Y - ry * k)}C{f(X + rx * k * 1.1)} {f(Y - ry * k)} {f(X + rx * k * 1.1)} {f(Y + ry * k)} {f(X)} {f(Y + ry * k)}C{f(cx + b * .7)} {f(Y + ry * k)} {f(cx + b * .4)} {f(cy + ry * .98)} {f(u[0][0])} {f(u[0][1])}Z'
    s = form(rohr_, '#f7d3c4', '#e2ab97', 0, -26, 3, ''.join(strich(f'M{f(cx + b * p)} {f(cy + ry * q)}q{f(b * .14)} {f(-ry * .03)} {f(b * .26)} {f(-ry * .07)}', 1.8, '#d39a86') for p, q in ((.5, -.62), (.72, -.4), (.55, -.12), (.74, .12), (.52, .36), (.7, .55))))
    s += f'<path d="{el(rx, ry, wobble)}" fill="#fbe0d3" stroke="{INK}" stroke-width="3"/>'
    s += f'<path d="{el(rx - 9, ry - 9, wobble)}" fill="#ec8f7c" stroke="{INK}" stroke-width="2"/>'
    ia, ib = innen
    for n in range(1, ring + 1):
        t = n / (ring + 1); a = rx - 9 + (ia + 11 - rx + 9) * t; c = ry - 9 + (ib + 11 - ry + 9) * t
        s += strich(el(a, c, wobble), 1.8, '#bf5a4b', f'stroke-dasharray="{46 + n * 9} {13 + n * 3} {24 + n * 5} 10"')
    s += f'<path d="{el(ia + 9, ib + 9, wobble)}" fill="#fdf3ee" stroke="{INK}" stroke-width="2.2"/>'
    s += ''.join(strich(f'M{f(cx + ia * math.cos(t))} {f(cy + ib * math.sin(t))}L{f(cx + (ia + 9) * math.cos(t))} {f(cy + (ib + 9) * math.sin(t))}', 1.5) for t in (i * math.pi / 5 + .2 for i in range(10)))
    i = 'g%d' % cx; d = el(ia, ib, wobble)
    return s + f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{farben[0]}"/><g clip-path="url(#{i})"><path d="{d}" transform="translate({f(ia * .3)} {f(-ib * .12)})" fill="{farben[1]}"/>' + ''.join(rote(x, y, r, .66, a, ring_) for x, y, r, a, ring_ in zellen) + f'</g><path d="{d}" fill="none" stroke="{INK}" stroke-width="2.4"/>'
s = gefaess(228, 260, 134, 168, 196, (54, 68), 0, ('#c9484b', '#f0a09c'), [(204, 236, 26, 20, ROTE), (250, 270, 27, -26, ROTE), (208, 304, 24, 40, ROTE)], 6)
s += gefaess(704, 266, 108, 146, 196, (76, 112), 0, ('#4f86c6', '#a9cdf0'), [(676, 214, 27, 16, BL_), (738, 246, 27, -32, BL_), (668, 296, 26, 44, BL_), (724, 334, 27, -8, BL_)], 1, 3)
s += zeiger((262, 142), (440, 45)) + zeiger((690, 130), (570, 45))
s += text(300, 474, 'Arterie', 30) + text(300, 508, 'dicke Wand mit vielen Muskeln', 21, fett=400) + text(790, 474, 'Vene', 30) + text(790, 508, 'dünne Wand mit wenig Muskeln', 21, fett=400) + text(505, 36, 'Muskeln in der Wand')
speichern(sys.argv[1], 1040, 540, s)
