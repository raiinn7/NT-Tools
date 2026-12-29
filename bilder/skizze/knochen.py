from bewegung import *
s = ''
aussen = [(419, 950), (419, 870), (419, 790), (419, 700), (417, 620), (411, 540), (400, 470), (382, 405), (354, 352), (328, 312), (317, 276), (324, 244), (346, 224), (374, 220), (404, 228), (434, 224), (460, 204), (476, 178), (484, 146), (496, 110), (524, 82), (562, 71), (602, 80), (632, 106), (644, 144), (636, 184), (612, 214), (584, 232), (567, 252), (562, 282), (570, 312), (578, 338), (572, 366), (570, 400), (576, 450), (580, 500), (583, 580), (584, 660), (585, 790), (585, 870), (585, 950)]
innen = [(453, 950), (453, 870), (453, 790), (453, 700), (452, 620), (447, 540), (436, 470), (416, 405), (384, 348), (350, 304), (333, 274), (337, 250), (352, 237), (374, 233), (404, 241), (440, 236), (470, 214), (487, 184), (495, 150), (506, 117), (530, 93), (562, 83), (598, 91), (622, 113), (632, 145), (625, 178), (604, 203), (572, 224), (552, 246), (545, 282), (548, 320), (548, 366), (544, 400), (546, 450), (549, 500), (551, 580), (552, 660), (552, 790), (552, 870), (552, 950)]
mark = [(453, 950), (453, 870), (453, 790), (453, 700), (452, 620), (450, 580), (456, 540), (450, 505), (462, 470), (460, 440), (474, 414), (488, 396), (500, 414), (512, 432), (516, 462), (530, 488), (530, 520), (544, 548), (541, 580), (551, 612), (552, 660), (552, 790), (552, 870), (552, 950)]
# Knochenhaut: aussen, am Gelenkkopf offen
kn = fein(aussen); teil = lambda P: 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in P)
haut = [[p for p in kn[:len(kn) // 2] if not (p[0] > 440 and p[1] < 168)], [p for p in kn[len(kn) // 2:] if p[1] > 168]]
s += ''.join(strich(teil(P[::3] + P[-1:]), 23, INK, 'style="stroke-linecap:butt"') + strich(teil(P[::3] + P[-1:]), 18, '#f0a79b', 'style="stroke-linecap:butt"') for P in haut)
for p, q in ((haut[0][-1], haut[0][-4]), (haut[1][0], haut[1][3])):
    l = math.dist(p, q); t = ((p[0] - q[0]) / l, (p[1] - q[1]) / l); m = 1 if p[0] < 560 else -1
    s += strich(f'M{f(p[0])} {f(p[1])}L{f(p[0] + m * t[1] * 10.3)} {f(p[1] - m * t[0] * 10.3)}', 2.5)
# Knochengewebe
s += form(kurve(aussen), '#f7ebcb', '#e2cf9f', -8, 0, 2.6)
s += ''.join(strich(d, 1.6, '#c9b27c') for d in ('M430 560C432 620 433 690 433 760', 'M441 610C443 660 443 700 443 740', 'M561 420C564 450 565 466 566 480', 'M567 540C570 600 571 660 571 720', 'M560 600C561 640 562 690 562 740', 'M400 412C412 436 420 462 424 490'))
# Knochenbälkchen
gebiet = fein(innen, True, 4); mk = fein(mark, True, 4)
eng = [p for p in gebiet]
s += f'<path d="{kurve(innen)}" fill="#fdf7e6" stroke="{INK}" stroke-width="2"/>'
weite = lambda x, y: 14.5 + max(0, (y - 230)) * .015
saat = [p for p in streuen(gebiet, weite) if p[1] < 640 and math.dist(p, (353, 262)) > 13 and math.dist(p, (546, 145)) > 20] + [(546 + 12 * math.cos(math.radians(a)), 145 + 12 * math.sin(math.radians(a))) for a in (80, 200, 320)]   # Knochenbälkchen genau in der Lupe
Z = [z for z in zellen(saat, gebiet, 2.5, 13) if not any(drin(p, mk) for p in z)]
i = ''.join(rund(z) for z in Z)
s += f'<path d="{i}" fill="#c98b6e" stroke="{INK}" stroke-width="1.3"/>'
# Knochenmark
s += form(kurve(mark), '#fbdc8b', '#efc25c', -9, -4, 2.4)
s += ''.join(strich(d, 1.7, '#cf9c37') for d in ('M470 470C466 476 468 484 474 486', 'M520 520C526 526 524 534 518 536', 'M466 560C472 566 470 574 464 576', 'M534 596C528 602 530 610 536 612', 'M468 600C474 604 482 602 484 596', 'M530 690C536 696 534 704 528 706', 'M468 730C474 736 472 744 466 746', 'M526 740C532 744 540 742 542 736', 'M490 430C486 436 488 442 492 444'))
# Blutgefässe
G, GD = '#e5555a', '#bd3841'
aeste = [([(489, 470), (480, 452), (474, 440)], 4), ([(490, 462), (502, 446), (506, 434)], 4), ([(500, 560), (514, 540), (520, 520)], 4), ([(502, 586), (484, 570), (478, 548)], 4), ([(502, 720), (486, 704), (472, 700)], 4), ([(503, 736), (520, 722), (536, 720)], 4), ([(486, 704), (480, 692)], 3), ([(514, 540), (526, 544)], 3)]
s += ''.join(rohr(P, b, G, GD, 1.5) for P, b in aeste)
s += rohr([(384, 540), (389, 600), (391, 660), (392, 720), (394, 790)], 9, G, GD, 2) + rohr([(372, 440), (378, 500), (386, 570), (396, 608), (424, 622), (462, 620), (500, 616)], 9, G, GD, 2) + strich('M383 545L386 572', 9.6, G)
s += rohr([(640, 408), (631, 490), (622, 580), (612, 690), (606, 790)], 12, G, GD, 2.2)
s += rohr([(618, 616), (608, 642), (576, 654), (540, 664), (502, 676)], 9, G, GD, 2)
s += rohr([(487, 420), (490, 470), (499, 540), (500, 630), (502, 700), (508, 790)], 9, G, GD, 2)
s += strich('M621 596L614 640', 9.6, G)                      # Abzweigungen ohne Naht
s += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="3.4" fill="#f3a29f" stroke="{INK}" stroke-width="1.8" transform="rotate({a} {x} {y})"/>' for x, y, r, a in ((372, 437, 5.6, -7), (640, 405, 7.2, 6)))
# Lupe
LU = '#5d6f70'; cx, cy, r = 888, 180, 118
kreis = [(cx + 112 * math.cos(t * math.pi / 30), cy + 112 * math.sin(t * math.pi / 30)) for t in range(60)]
gross = [(cx + 175 * math.cos(t * math.pi / 30), cy + 175 * math.sin(t * math.pi / 30)) for t in range(60)]
L = zellen(streuen(gross, lambda x, y: 58, 11), gross, 9)
s += strich('M560 128L806 94M560 162L800 262', 2.5, LU)
s += f'<clipPath id="lu"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#lu)"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#fdf7e6"/>'
for z in L:
    d = rund(z); s += form(d, '#c98b6e', '#a96a4e', 6, 7, 2.4)
s += '</g>' + ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>' for c, w in (('#fff', 9), (LU, 4.5)))
s += f'<circle cx="546" cy="145" r="22" fill="none" stroke="#fff" stroke-width="7"/><circle cx="546" cy="145" r="22" fill="none" stroke="{LU}" stroke-width="4"/>'
s += ''.join(zeiger(p) for p in ([(546, 145), (330, 190), (250, 190)], [(391, 640), (250, 640)], [(480, 590), (330, 560), (250, 560)], [(568, 500), (680, 440), (750, 440)], [(411, 726), (250, 726)]))
text = wort(240, 198, 'Knochenbälkchen', 24, 'end') + wort(240, 648, 'Blutgefässe', 24, 'end') + wort(240, 568, 'Knochenmark', 24, 'end') + wort(760, 448, 'Knochengewebe', 24, 'start') + wort(240, 734, 'Knochenhaut', 24, 'end')
ablegen('knochen', 1060, 770, s + text); ablegen('knochen_b', 1060, 770, s)
