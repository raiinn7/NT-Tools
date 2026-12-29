"""Kapitel 3: Nervensystem und Wirbel. Aufruf: python3 nerven.py ziel/nerven.svg (schreibt auch nerven_l.svg)"""
import sys; from skizze import *
HAUT, FEIN, X = '#fdf0e4', '#a98f7c', 392
s = '<defs><clipPath id="wz"><circle cx="960" cy="372" r="215"/></clipPath>' + ''.join(f'<marker id="{i}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.4" markerHeight="3.4" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (('gn', '#12845c'), ('vi', '#7a3f94'))) + '</defs>'
def zug(*P):
    d = 'M%s %s' % P[0] + 'L' + 'L'.join('%s %s' % p for p in P[1:])
    return strich(d, 5.2, '#fff') + strich(d, 2.2) + f'<circle cx="{P[0][0]}" cy="{P[0][1]}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>'
def text(x, y, t, anker='middle', gr=21, farbe=INK, fett=600): return f'<text x="{x}" y="{y}" font-size="{gr}" text-anchor="{anker}" fill="{farbe}" font-weight="{fett}" paint-order="stroke" stroke="#fff" stroke-width="5" stroke-linejoin="round">{t}</text>'
sp = lambda P: [(2 * X - x, y) for x, y in P]
teil = lambda P: kurve(P, False)[1:].split('C', 1)[1]
# --- Körper von hinten: Hals, Schulter, Arm mit Hand, Achsel, Rumpf, Bein (rechts gespiegelt) ---
aussen = [(354, 150), (352, 176), (330, 192), (294, 204), (258, 220), (238, 248), (229, 296), (222, 350), (216, 404), (210, 452), (206, 506), (206, 556), (209, 604), (208, 626)]
hand = [(208, 626), (204, 650), (206, 676), (212, 702), (220, 709), (230, 710), (238, 704), (243, 684), (246, 672), (253, 678), (260, 672), (258, 650), (248, 632), (240, 622)]
innen = [(240, 622), (246, 570), (254, 510), (260, 456), (268, 404), (276, 356), (283, 318)]
rumpf = [(283, 318), (290, 372), (297, 430), (298, 476), (288, 524), (276, 574), (270, 630), (270, 680), (274, 724)]
links = kurve(aussen, False) + 'C' + 'C'.join(teil(P) for P in (hand, innen, rumpf))
rechts = 'C'.join(teil(sp(P)[::-1]) for P in (rumpf, innen, hand, aussen))
umriss = links + f'L{2 * X - 274} 724C' + rechts + 'L354 150Z'
s += f'<path d="{umriss}" fill="{HAUT}"/>' + strich(links, 3) + strich('M%s 724C' % (2 * X - 274) + rechts, 3)
for m in (lambda x: x, lambda x: 2 * X - x):   # Ohren
    s += f'<path d="M{m(333)} 88C{m(322)} 80 {m(316)} 90 {m(319)} 104C{m(321)} 116 {m(328)} 126 {m(337)} 122Z" fill="{HAUT}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>' + strich(f'M{m(326)} 94C{m(323)} 102 {m(326)} 110 {m(331)} 114', 1.4, FEIN)
    # Finger, Schulterblatt, Taille, Gesäss
    s += ''.join(strich(f'M{m(a)} {y}Q{m(b)} {(y + z) / 2} {m(c)} {z}', 1.7) for a, y, b, c, z in ((216, 664, 216, 219, 704), (225, 666, 225, 227, 706), (234, 664, 235, 235, 702)))
    s += strich(f'M{m(306)} 246C{m(300)} 290 {m(312)} 330 {m(334)} 352C{m(350)} 342 {m(356)} 318 {m(358)} 296', 1.8, FEIN) + strich(f'M{m(298)} 660C{m(316)} 690 {m(358)} 692 {m(385)} 672', 1.8, FEIN)
    s += strich(f'M{m(236)} 452C{m(242)} 456 {m(250)} 456 {m(255)} 452', 1.6, FEIN)
s += strich('M392 640L392 672C391 690 389 706 388 722', 2.2)
s += f'<path d="M354 156C342 140 334 122 331 98C326 50 350 17 392 17C434 17 458 50 453 98C450 122 442 140 430 156" fill="{HAUT}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
# --- Nerven ---
ND, NH = '#b88217', '#fbd04a'
def nerv(P, w=3.4): d = kurve(P, False) if isinstance(P, list) else P; return strich(d, w + 2.6, ND) + strich(d, w, NH)
def beide(*G):
    """gleich dicke Nerven als ein Pfad, links gezeichnet und rechts gespiegelt; zuerst alle Ränder, dann die Füllung"""
    s = u = ''
    for w in sorted({w for _, w in G}):
        i = 'n%d_%d' % (w * 10, len(G)); s += f'<path id="{i}" d="{"".join(kurve(P, False) for P, v in G if v == w)}"/>'
        for c, z in ((ND, w + 2.6), (NH, w)): u += f'\0{c == NH}<g stroke="{c}" stroke-width="{f(z)}"><use href="#{i}"/><use href="#{i}" transform="translate({2 * X} 0) scale(-1 1)"/></g>'
    return f'<defs>{s}</defs><g fill="none" stroke-linecap="round" stroke-linejoin="round">' + ''.join(x[len('True'):] if x.startswith('True') else x[len('False'):] for x in sorted(u.split('\0')[1:])) + '</g>'
# Hals und Zwischenrippennerven
G = [([(388, 146 + i * 13), (372, 150 + i * 13), (361 - i * 2, 158 + i * 13)], 2) for i in range(3)]
for i in range(11):
    y = 262 + i * 21.5; b = [88, 92, 95, 95, 93, 90, 88, 87, 86, 85, 80][i]
    G.append(([(388, y), (366, y - 1), (340, y + 7), (X - b * .84, y + 26), (X - b, y + 52)], 2.6))
# Armgeflecht und Armnerven bis in die Finger
wurzel = [([(388, 194 + i * 13), (362, 200 + i * 11), (326, 219 + i * 6), (290, 236 + i * 3), (266, 262 + i)], 2.8) for i in range(5)]
G += wurzel + [([(272, 252), (254, 286), (245, 330), (240, 380), (233, 440), (226, 500), (222, 560), (223, 620), (219, 660), (219, 690)], 3.6),
  ([(276, 250), (262, 290), (255, 340), (249, 400), (243, 450), (237, 510), (233, 570), (231, 624), (229, 660), (229, 694)], 3.2),
  ([(268, 256), (248, 280), (236, 314), (230, 360), (224, 410), (217, 460), (215, 510), (214, 560)], 2.4),
  ([(231, 640), (239, 656), (240, 684)], 2), ([(243, 450), (246, 490), (242, 530)], 2), ([(233, 440), (222, 480)], 2)]
# Lenden- und Kreuzgeflecht, Beinnerven
G += [([(388, 500 + i * 15), (372, 516 + i * 15), (352, 548 + i * 13), (338, 592 + i * 8), (330, 640 + i * 3), (325, 690), (324, 726)], 2.8) for i in range(4)]
G += [([(386, 512), (356, 522), (322, 548), (300, 590), (292, 640), (290, 690)], 2.4), ([(330, 640), (344, 676), (347, 726)], 2.4)]
s += beide(*G)
# --- Wirbelsäule: Wirbel mit Querfortsätzen, Kreuzbein; darauf das Rückenmark ---
K, KD = '#f4ecdc', '#d8c8a8'
ys = [134 + i * 11.2 for i in range(7)] + [213 + i * 21.6 for i in range(12)] + [472 + i * 24.4 for i in range(5)]
s += '<defs>'
for n, h, q in (('wh1', 4.2, 15), ('wh2', 4.2, 19), ('wb', 7, 23), ('wl', 9, 26.5)):
    s += f'<g id="{n}">' + form(kurve([(X - 10, -h), (X - q + 4, -h * .7), (X - q, -h * .1), (X - q + 3, h * .55), (X - 11, h * .5), (X - 9, h), (X + 9, h), (X + 11, h * .5), (X + q - 3, h * .55), (X + q, -h * .1), (X + q - 4, -h * .7), (X + 10, -h)]), K, KD, -1.5, -2, 1.7) + '</g>'
s += '</defs>' + ''.join(f'<use href="#{"wh1" if i < 4 else "wh2" if i < 7 else "wb" if i < 19 else "wl"}" y="{f(y)}"/>' for i, y in enumerate(ys))
s += form('M364 586C376 580 408 580 420 586C424 604 412 632 400 648C397 660 396 668 392 672C388 668 387 660 384 648C372 632 360 604 364 586Z', K, KD, -4, -3, 2, ''.join(f'<circle cx="{X + a * v}" cy="{y}" r="2.2" fill="{INK}"/>' for y, a in ((598, 13), (612, 11), (626, 8)) for v in (1, -1)))
s += beide(*[([(X - 1 - i, 470), (X - 2 - 2.4 * i, 520), (X - 1.5 - 1.6 * i, 560 + 10 * i)], 1.6) for i in range(3)])
RM = 'M385.5 116L398.5 116L398.5 455C398 470 395 484 392 492C389 484 386 470 385.5 455Z'
s += form(RM, '#fdda6e', '#e2ac2f', -3.5, 0, 2.2)
# --- Gehirn von hinten: zwei Hälften mit Windungen, Kleinhirn ---
s += form(kurve([(392, 108), (366, 104), (354, 112), (358, 124), (376, 130), (392, 126), (408, 130), (426, 124), (430, 112), (418, 104)]), '#f3c66a', '#dfa945', -4, -4, 2.2, ''.join(strich(d, 1.4) for d in ('M356 113Q374 110 391 116Q410 110 428 113', 'M358 119Q376 117 391 122Q408 117 426 119')))
hl = [(390, 33), (374, 28), (356, 36), (344, 54), (341, 76), (346, 96), (360, 108), (378, 111), (390, 106)]
fu = ['M374 30C378 40 366 44 372 54C378 62 366 66 368 74', 'M356 38C362 46 354 52 356 60C360 68 350 72 352 82', 'M342 72C348 74 350 80 346 88', 'M390 46C382 46 380 54 384 60', 'M390 72C380 70 376 78 380 86C384 92 374 96 372 104', 'M362 82C368 86 366 94 358 98', 'M390 94C386 92 382 96 384 102', 'M364 34C362 42 366 46 364 50', 'M346 58C352 58 352 64 348 66', 'M374 66C380 66 382 70 380 76']
for m, dx in ((lambda P: P, -5), (sp, -5)): s += form(kurve(m(hl)), '#fbdc8b', '#efc25c', dx, -6, 2.6, ('<g transform="translate(784 0) scale(-1 1)">' if m is sp else '<g>') + ''.join(strich(d, 1.7) for d in fu) + '</g>')
# --- Ausschnitt: Wirbel von oben ---
s += strich('M406 311L856 352', 2.5, '#5d6f70') + '<circle cx="392" cy="311" r="14" fill="none" stroke="#5d6f70" stroke-width="4"/>' + '<g transform="translate(110 0)"><circle cx="960" cy="372" r="215" fill="#fdfaf4"/>'
# Blick von schräg hinten: zwei Wirbel übereinander, davor das Rückenmark, bei jedem Wirbel treten Nerven ein und aus
GE, GED, GEH = '#fdda6e', '#e2ac2f', '#fff0b8'; KH = '#fbf6ea'
V = lambda P, dy=0: [(960 + x, 372 + y + dy) for x, y in P]           # Zeichnung um den Mittelpunkt
def knoch(P, dy=0, w=2.5, inn=''): return form(kurve(V(P, dy)), KH, '#dccbab', -5, -6, w, inn)
lin = lambda P, dy=0, w=1.7, c=INK: strich(kurve(V(P, dy), False), w, c)
z = ''
# Wirbelkörper mit Bandscheiben (hinten im Bild)
def koerper(y0, y1, deck=False):
    P = [(-6, y0), (-60, y0 + 4), (-112, y0 + 2), (-127, y0 - 5), (-130, y0 + 20), (-124, (y0 + y1) / 2), (-128, y1 - 20), (-128, y1), (-112, y1 + 8), (-60, y1 + 12), (-6, y1 + 6)]
    return form(kurve(V(P)), '#f6eedf', '#d8c6a4', -6, -4, 2.4)
z += form(kurve(V([(-6, 128), (-70, 134), (-118, 128), (-132, 112), (-124, 98), (-60, 94), (-6, 94)])), '#b9dcf2', '#8dc0e2', -4, -3, 2.2) + koerper(132, 226)
z += form(kurve(V([(-6, 12), (-70, 18), (-118, 12), (-134, -2), (-126, -18), (-60, -22), (-6, -22)])), '#b9dcf2', '#8dc0e2', -4, -3, 2.2) + koerper(18, 100) + koerper(-96, -14)
z += form(kurve(V([(20, -120), (-30, -132), (-84, -134), (-124, -122), (-138, -104), (-120, -88), (-70, -80), (-10, -82), (30, -96)])), KH, '#e3d4b6', -5, -5, 2.4, f'<path d="{kurve(V([(10, -116), (-34, -124), (-84, -126), (-116, -114), (-122, -102), (-104, -94), (-60, -90), (-6, -94)]))}" fill="none" stroke="#c9b48c" stroke-width="1.5"/>')
# Nerven: gelbe Stränge, violett = vom Rückenmark weg, grün = zum Rückenmark hin
def nerv(P, b=15): d = kurve(V(P), False); return strich(d, b + 4.6) + strich(d, b, GED) + strich(kurve(V([(x, y - b * .16) for x, y in P]), False), b * .56, GE)
def faecher(P, Q, w=7):
    """hintere Wurzel: einzelne Fäden laufen gefächert ins Rückenmark"""
    return ''.join(strich(kurve(V([Q, ((p[0] + Q[0]) / 2, (p[1] + Q[1]) / 2 + 2), p]), False), w + 3) for p in P) + ''.join(strich(kurve(V([Q, ((p[0] + Q[0]) / 2, (p[1] + Q[1]) / 2 + 2), p]), False), w, GE) for p in P)
def pfad(P, c): d = kurve(V(P), False); m = 'gn' if c == GN else 'vi'; return strich(d, 7.6, '#fff', 'opacity=".55"') + strich(d, 4.6, c, f'marker-end="url(#{m})"')
GN, VI = '#12845c', '#7a3f94'
R2, R3 = [(44, -92), (84, -98), (122, -116), (152, -142), (178, -178)], [(84, 6), (124, -6), (164, -34), (196, -72), (214, -110)]
z += nerv(R3) + nerv(R2)
# rechte (hintere) Seite der beiden Wirbel: Querfortsatz und Gelenkfortsatz
for dy in (108, 0):
    z += knoch([(64, -30), (92, -56), (126, -68), (160, -76), (178, -68), (178, -50), (160, -42), (134, -40), (110, -26), (88, 0), (70, 6)], dy, 2.3)
    z += knoch([(58, -22), (66, -56), (74, -86), (90, -100), (112, -94), (130, -78), (132, -58), (116, -48), (98, -48), (88, -30), (80, -4), (64, 2)], dy, 2.4, lin([(84, -80), (100, -72), (114, -62)], dy, 1.5, '#b8a27a'))
# Rückenmark mit Schnittfläche
rm = V([(-22, -178), (-23, -60), (-22, 60), (-22, 240), (52, 240), (52, 60), (53, -60), (52, -178)]); d = 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in rm) + 'Z'
z += form(d, GE, GED, -14, 0, 2.6, f'<path d="M{960 - 4} 200V600" stroke="{GEH}" stroke-width="13"/>' + ''.join(strich(f'M{960 + x} {372 + y0}V{372 + y1}', 1.5, '#b98718') for x, y0, y1 in ((22, -166, -70), (32, -170, -98), (41, -164, -60), (22, 46, 60), (32, 150, 214), (22, 146, 206))))
N1, N2, N3 = [(-46, -166), (-74, -148), (-108, -126), (-150, -112), (-190, -108), (-226, -110)], [(-52, -62), (-84, -42), (-124, -26), (-170, -16), (-226, -14)], [(-44, 58), (-84, 76), (-128, 92), (-174, 102), (-226, 106)]
z += nerv(N3)
z += faecher([(4, -152), (2, -142), (-2, -132)], (-50, -160)) + nerv(N1)
z += strich(kurve(V([(-22, -98), (-36, -84), (-54, -62)]), False), 11.6) + strich(kurve(V([(-22, -98), (-36, -84), (-54, -62)]), False), 7, GE) + faecher([(8, -76), (6, -64), (4, -53)], (-54, -58)) + nerv(N2)
# Schnittfläche oben mit grauer Substanz und vorderer Wurzel
z += f'<path d="{kurve(V([(16, -200), (-8, -199), (-24, -188), (-24, -174), (-6, -164), (16, -162), (38, -164), (54, -174), (54, -188), (38, -199)]))}" fill="{GEH}" stroke="{INK}" stroke-width="2.5"/>'
z += f'<path d="{kurve(V([(16, -186), (4, -188), (-10, -192), (-16, -187), (-6, -181), (-8, -174), (-2, -170), (8, -175), (16, -178), (24, -175), (34, -170), (40, -174), (38, -181), (48, -187), (42, -192), (28, -188)]))}" fill="#c79aa4" stroke="{INK}" stroke-width="1.6"/>' + lin([(16, -163), (16, -171)], 0, 1.6)
z += strich(kurve(V([(-18, -188), (-36, -184), (-52, -166)]), False), 11) + strich(kurve(V([(-18, -188), (-36, -184), (-52, -166)]), False), 6.6, GE) + strich(kurve(V([(50, -186), (84, -190), (124, -204), (160, -226)]), False), 17) + strich(kurve(V([(50, -186), (84, -190), (124, -204), (160, -226)]), False), 12.5, GE)
# Wirbelbögen: unterer Wirbel zuerst, der obere liegt mit seinem Gelenkfortsatz darüber
def bogen(dy):
    q = knoch([(-56, -20), (-50, 0), (-70, 18), (-96, 38), (-112, 62), (-128, 84), (-152, 96), (-176, 92), (-186, 76), (-176, 60), (-152, 46), (-128, 24), (-104, -2), (-82, -24), (-68, -34)], dy, 2.6, lin([(-82, -6), (-112, 22), (-138, 48)], dy, 1.5, '#b8a27a') + lin([(-160, 62), (-150, 76), (-152, 90)], dy, 1.5, '#b8a27a'))
    q += knoch([(-22, -38), (2, -30), (28, -27), (54, -33), (70, -38), (84, -18), (104, 8), (118, 36), (124, 66), (118, 94), (104, 102), (88, 92), (80, 70), (74, 50), (58, 42), (48, 28), (32, 20), (16, 26), (8, 42), (4, 62), (-10, 76), (-32, 78), (-48, 64), (-50, 46), (-44, 36), (-60, 24), (-56, -8), (-40, -30)], dy, 2.8,
      lin([(62, -26), (82, 0), (98, 30), (100, 56)], dy, 1.6, '#b8a27a') + lin([(-6, -12), (18, -4), (42, 0), (60, 12)], dy, 1.6, '#b8a27a') + lin([(-14, -14), (-10, 4), (4, 14)], dy, 1.8) + lin([(74, 50), (76, 36), (72, 24)], dy, 1.7) + lin([(-36, 50), (-26, 62), (-10, 58), (-4, 46)], dy, 1.6, '#b8a27a'))
    return q + knoch([(-62, -46), (-54, -66), (-40, -68), (-26, -50), (-16, -22), (-16, 6), (-28, 26), (-46, 28), (-60, 14), (-66, -14)], dy, 2.6, lin([(-34, -46), (-26, -24), (-36, -6), (-40, 14)], dy, 1.6) + lin([(-52, -48), (-56, -20), (-52, 6)], dy, 1.5, '#b8a27a'))
z += bogen(108) + bogen(0)
s += f'<g clip-path="url(#wz)">{z}'
o = lambda P, k: [(x, y + k) for x, y in P]
s += pfad([(-6, -188), (-34, -187), (-50, -170)] + o(N1[1:4] + [(-172, -110)], -5), VI) + pfad(o(N1[1:4] + [(-172, -110)], 5)[::-1] + [(-48, -154), (-22, -150), (0, -146)], GN)
s += pfad([(-20, -100), (-36, -88), (-52, -68)] + o(N2[1:4], -5) + [(-184, -20)], VI) + pfad([(-196, -9)] + o(N2[1:4], 5)[::-1] + [(-52, -54), (-24, -58), (2, -64)], GN)
s += pfad(o(N3[1:3] + [(-168, 101)], -4.500), VI) + pfad([(-194, 109)] + o(N3[1:4], 5)[::-1] + [(-66, 74)], GN)
s += pfad([(48, -97), (84, -103), (120, -120), (148, -146), (162, -164)], VI) + pfad([(168, -152), (152, -132), (124, -107), (92, -90), (62, -80)], GN)
s += pfad([(90, 0), (124, -11), (160, -37), (188, -72)], VI) + pfad([(198, -62), (168, -26), (128, 0), (100, 10)], GN) + pfad([(56, -188), (92, -194), (124, -206)], VI)
s += '</g><circle cx="960" cy="372" r="215" fill="none" stroke="#5d6f70" stroke-width="4.5"/></g>'
for p in (((431, 80), (520, -38), (600, -38)), ((414, 98), (500, 100), (600, 100)), ((394, 146), (500, 100)), ((396, 199), (500, 238), (600, 238)), ((376, 278), (238, 264), (200, 264)), ((542, 357), (572, 470), (606, 470)), ((470, 330), (572, 470)),
  ((1086, 186), (1000, 96), (1000, 60)), ((1152, 172), (1210, 84), (1300, 84)), ((1036, 222), (1300, 222)), ((1116, 494), (1300, 530))): s += zug(*p)
t = ''.join(text(606, y, n, 'start') for y, n in ((-31, 'Gehirn'), (95, 'zentrales'), (119, 'Nervensystem'), (245, 'Rückenmark'))) + text(194, 271, 'Wirbelsäule', 'end') + text(612, 465, 'peripheres', 'start') + text(612, 489, 'Nervensystem', 'start') + text(1000, 44, 'Rückenmark') + ''.join(text(1306, y, n, 'start') for y, n in ((91, 'Bewegungsnerven'), (229, 'Empfindungsnerven'), (537, 'Wirbel')))
O = '<g transform="translate(0 100)">'
open(sys.argv[1], 'w').write(svg(1560, 820, O + s + '</g>')); open(sys.argv[1].replace('.svg', '_l.svg'), 'w').write(svg(1560, 820, O + s + t + '</g>'))
