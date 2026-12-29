"""Kapitel 3: Reflex beim heissen Muffin, mit vergrössertem Rückenmark"""
import sys; from teile_profil import *; from hirn_seite import hirn
GR, VI, GRAU = '#12845c', '#7a3f94', '#4a5a58'; NE, NED = '#fbe3a2', '#eec868'; W, H = 1100, 710
s = '<defs>' + ''.join(f'<marker id="{i}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (('g', GR), ('v', VI), ('a', GRAU))) + '</defs>'
weg = lambda P, c, w=5.5: strich(kurve(P, False), w + 4, '#fff') + strich(kurve(P, False), w, c, f'marker-end="url(#{ {GR: "g", VI: "v", GRAU: "a"}[c]})"')
K = Lage(30, 4, 1, 1)
# --- Tisch und Teller ---
s += f'<path d="M548 612H1084V634H548Z" fill="#e3bd8f" stroke="{INK}" stroke-width="2.6"/>'
s += f'<ellipse cx="968" cy="604" rx="104" ry="15" fill="#e9eef1" stroke="{INK}" stroke-width="2.6"/><ellipse cx="968" cy="601" rx="70" ry="8" fill="#fff" stroke="{INK}" stroke-width="1.5"/>'
# --- Körper von der Seite, leicht nach vorne gebeugt ---
ruecken = [(422, 296), (412, 326), (384, 362), (356, 414), (338, 480), (328, 560), (326, 640), (330, 730)]
vorne = [(566, 730), (570, 650), (572, 580), (580, 500), (578, 430), (566, 372), (550, 326), (550, 288)]
kopf = K.d(KOPF); s += f'<path d="{kurve(ruecken, False)}L{kurve(vorne, False)[1:]}L{kopf[kopf.index("C") + 0:]}Z" fill="{HAUT}"/>' if 0 else ''
rumpf = kurve(vorne, False) + 'L' + kopf[1:] + 'L' + kurve(ruecken, False)[1:]
s += f'<path d="{rumpf}Z" fill="{HAUT}"/>' + strich(kurve(vorne, False), 3) + strich(kopf, 3) + strich(kurve(ruecken, False), 3)
# Gesicht
s += f'<path d="M572 176C578 168 590 168 597 175C590 183 578 183 572 176Z" fill="#fff" stroke="{INK}" stroke-width="1.8"/><circle cx="589" cy="175.500" r="4" fill="{INK}"/>' + strich('M570 163Q584 155 598 162', 3.2, '#6b4a33') + strich('M604 220C596 218 588 219 582 223', 2)
s += strich('M470 196C462 180 484 170 494 184C500 196 490 206 486 216C480 226 470 220 470 208M478 192C484 188 488 194 484 200', 2)
# --- Wirbelsäule und Rückenmark, Gehirn ---
rm = [(456, 176), (452, 220), (450, 262), (446, 306), (432, 352), (408, 406), (386, 468), (372, 540), (366, 620), (368, 730)]
E = entlang(rm, 1)
for i in range(74, len(E) - 6, 37):
    x, y, a = E[i]; k = min(1, .62 + i / 900); w = f'transform="translate({f(x)} {f(y)}) rotate({f(a - 90)}) scale({f(k)})"'
    s += f'<path {w} d="M13 -13Q29 -16 45 -13Q41 0 45 13Q29 16 13 13Q16 0 13 -13Z" fill="{KN}" stroke="{INK}" stroke-width="2.2"/><path {w} d="M-12 -7C-20 -9 -32 0 -38 9C-38 15 -32 16 -28 13C-22 8 -16 9 -12 7Z" fill="{KD}" stroke="{INK}" stroke-width="2"/>'
d = kurve(rm, False); s += strich(d, 21) + strich(d, 16, NED) + strich(kurve([(x - 1.5, y) for x, y in rm], False), 11, NE)
s += hirn(478, 114, 1, 1)
# --- Arm ---
arm = [(470, 372), (520, 368), (582, 394), (634, 436), (680, 478), (724, 492), (772, 486), (832, 476), (872, 466), (908, 468), (936, 484), (954, 508), (958, 526), (948, 532), (934, 518), (916, 508), (904, 512), (912, 530), (910, 546), (898, 550), (886, 538), (872, 528), (838, 526), (780, 544), (716, 572), (660, 594), (612, 598), (574, 578), (534, 530), (494, 476), (464, 430), (456, 396)]
muffin = f'<path d="M924 548H1012L1000 600H936Z" fill="#7cc4b8" stroke="{INK}" stroke-width="2.6"/>' + ''.join(strich(f'M{938 + i * 15} 550L{943 + i * 12.6} 598', 1.6, '#3f8c80') for i in range(5)) + form(kurve([(914, 546), (912, 530), (928, 516), (950, 506), (976, 504), (1000, 512), (1020, 528), (1022, 544), (1006, 552), (968, 554), (930, 554)]), '#d99a5b', '#b97639', -6, -6, 2.6, ''.join(f'<circle cx="{x}" cy="{y}" r="3.6" fill="#5b3a24"/>' for x, y in ((976, 520), (996, 532), (958, 540), (984, 542), (1008, 542))))
s += muffin + form(kurve(arm), HAUT, '#f3d3ba', -5, -7, 3)
s += strich('M914 482Q930 490 940 504M900 486Q914 492 922 502', 1.7, '#a98f7c') + strich('M944 522Q950 520 954 514', 1.5, '#a98f7c')
s += ''.join(strich(f'M{x} {y}C{x - 14} {y - 16} {x + 14} {y - 30} {x} {y - 48}C{x - 10} {y - 60} {x + 6} {y - 68} {x + 4} {y - 78}', 2.4, '#9aa9ad') for x, y in ((976, 488), (1006, 494), (1034, 504)))
# --- Armmuskel ---
s += strich('M512 392L536 408M640 512L668 528', 10) + strich('M512 392L536 408M640 512L668 528', 6, '#f5f5f1')
s += form(kurve([(526, 400), (560, 404), (600, 432), (634, 470), (650, 508), (636, 514), (598, 500), (562, 468), (536, 430)]), '#ea7a78', '#cc4c50', -6, -6, 2.6, ''.join(strich(q, 1.6, '#a83a3e') for q in ('M544 412C580 430 612 462 636 500', 'M548 426C576 450 604 478 628 502', 'M562 410C594 428 622 458 640 490')))
# --- Nerven und Nervenimpulse ---
S0 = (446, 306)
n1 = [S0, (462, 350), (490, 424), (530, 488), (576, 540), (622, 560), (690, 544), (770, 518), (850, 500), (904, 494)]; n2 = [S0, (482, 340), (520, 386), (556, 424), (582, 446)]
for P in (n1, n2): d = kurve(P, False); s += strich(d, 10) + strich(d, 6.4, NE)
v = lambda P, dx, dy: [(x + dx, y + dy) for x, y in P]
s += weg([(908, 508), (850, 514), (772, 532), (692, 559), (622, 577), (566, 557), (518, 502), (478, 434), (456, 372)], GR) + weg([(476, 316), (512, 352), (544, 386), (570, 412)], VI)
s += strich('M664 552L640 560', 0) + weg([(426, 288), (430, 252), (432, 214)], GRAU, 5)
# --- Lupe: Rückenmark im Querschnitt ---
cx, cy, R = 165, 545, 155; LU = '#5d6f70'
lupe = strich(f'M438 290L238 408M434 324L312 494', 2.4, LU) + f'<circle cx="446" cy="306" r="22" fill="none" stroke="#fff" stroke-width="7"/><circle cx="446" cy="306" r="22" fill="none" stroke="{LU}" stroke-width="4"/>'
s += lupe + f'<clipPath id="lu"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath><circle cx="{cx}" cy="{cy}" r="{R}" fill="#fdfaf4"/><g clip-path="url(#lu)">'
s += rohr([(196, 494), (222, 470), (254, 466), (280, 488), (288, 530), (290, 586)], 17, NE, NED)   # vordere Wurzel (Bauchseite, im Schnitt oben)
s += form('M50 520V600C50 636 96 658 134 658C172 658 218 636 218 600V520Z', NE, NED, -10, -6, 2.8)
s += strich('M218 548C240 566 262 580 286 592', 0)
s += f'<ellipse cx="134" cy="520" rx="84" ry="58" fill="#fdeebf" stroke="{INK}" stroke-width="2.8"/>' + strich('M134 577V566M134 463V472', 2)
# graue Substanz: oben die breiten Vorderhörner, unten die schmalen Hinterhörner
s += f'<path d="M126 512C122 500 118 486 104 480C86 474 72 488 80 502C86 512 104 512 108 520C108 532 94 540 84 552C78 562 90 568 98 560C108 550 114 536 126 530H142C154 536 160 550 170 560C178 568 190 562 184 552C174 540 160 532 160 520C164 512 182 512 188 502C196 488 182 474 164 480C150 486 146 500 142 512Z" fill="#cbb3bf" stroke="{INK}" stroke-width="2"/><circle cx="134" cy="521" r="3.4" fill="{INK}"/>'
s += rohr([(196, 556), (222, 582), (252, 594), (280, 600), (294, 640), (300, 710)], 18, NE, NED) + form(kurve([(216, 566), (236, 570), (258, 584), (266, 600), (250, 606), (228, 598), (212, 582)]), NE, NED, -4, -4, 2.3)   # hintere Wurzel mit Spinalganglion
s += weg([(284, 676), (276, 634), (262, 618), (236, 612), (208, 592), (184, 562)], GR, 5) + weg([(172, 490), (206, 462), (250, 448), (286, 464), (302, 508), (304, 566)], VI, 5) + weg([(100, 512), (92, 470), (92, 440)], GRAU, 5)
s += f'</g><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{LU}" stroke-width="4.5"/>'
# --- Beschriftung ---
s += zeiger((556, 92), (690, 60), (712, 60)) + zeiger((538, 380), (660, 320), (690, 320)) + zeiger((736, 544), (736, 654)) + zeiger((429, 260), (330, 226), (304, 226)) + zeiger((66, 530), (66, 372))
s += text(722, 67, 'Gehirn', 22, 'start') + text(700, 327, 'Bewegungsnerven', 22, 'start', VI) + text(736, 680, 'Empfindungsnerven', 22, 'middle', GR) + text(294, 220, 'erst danach:', 21, 'end', GRAU) + text(294, 244, 'Schmerz', 21, 'end', GRAU) + text(80, 362, 'Rückenmark', 22, 'middle')
speichern(sys.argv[1], W, H, s)
