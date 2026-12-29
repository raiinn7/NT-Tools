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
s += strich('M402 300L800 226M402 322L784 500', 2.5, '#5d6f70') + '<circle cx="392" cy="311" r="14" fill="none" stroke="#5d6f70" stroke-width="4"/><circle cx="960" cy="372" r="215" fill="#fdfaf4"/>'
Y = 960; zp = lambda P: [(2 * Y - x, y) for x, y in P]; z = ''
# Wirbelkörper mit Bandscheibe (Seite), Deckfläche
seite = lambda y1, y2, h: f'M868 440L868 {y2}C868 {y2 + 34} 900 {y2 + 62} 960 {y2 + 62}C1020 {y2 + 62} 1052 {y2 + 34} 1052 {y2}L1052 440Z'
z += form(seite(500, 520, 0), K, KD, -14, 0, 2.6) + form(seite(478, 496, 0), '#a9d3ec', '#78afd3', -14, 0, 2.6) + form(seite(448, 476, 0), K, KD, -14, 0, 2.6)
# Wirbelbogen: Dornfortsatz, Quer- und Gelenkfortsätze
bogen = [(960, 184), (948, 188), (944, 206), (947, 240), (938, 262), (912, 276), (884, 294), (850, 300), (812, 290), (790, 290), (780, 304), (790, 320), (826, 336), (862, 350), (874, 378), (870, 408), (874, 430)]
d_b = kurve(bogen, False) + 'L1046 430C' + teil(zp(bogen)[::-1]) + 'Z'
z += form(d_b, K, KD, -7, -6, 2.8, strich('M954 200C952 224 954 246 950 262', 1.6, '#b8a684') + strich('M806 304C822 312 838 316 856 318M1114 304C1098 312 1082 316 1064 318', 1.6, '#b8a684'))
# Deckfläche
z += form(kurve([(960, 408), (922, 402), (886, 412), (868, 440), (874, 466), (906, 489), (960, 497), (1014, 489), (1046, 466), (1052, 440), (1034, 412), (998, 402)]), '#faf4e6', KD, -6, -6, 2.8, f'<path d="{kurve([(960, 422), (916, 418), (890, 438), (896, 468), (926, 486), (960, 490), (994, 486), (1024, 468), (1030, 438), (1004, 418)])}" fill="#f1e6cd" stroke="#cdbb95" stroke-width="1.6"/>' + ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#d9c69f"/>' for a, b, r in ((920, 446, 3), (944, 462, 2.4), (968, 444, 3), (990, 466, 2.6), (1008, 446, 2.4), (936, 432, 2), (980, 480, 2.2), (912, 470, 2.4), (956, 478, 2), (1000, 432, 2))))
# Wirbelloch mit Rückenmark
z += f'<path d="{kurve([(960, 276), (922, 284), (900, 308), (896, 344), (908, 378), (934, 400), (960, 406), (986, 400), (1012, 378), (1024, 344), (1020, 308), (998, 284)])}" fill="#8d7f6c" stroke="{INK}" stroke-width="2.6"/>'
GE, GED = '#fdda6e', '#e2ac2f'
z += form('M914 332L914 368C916 386 936 396 960 396C984 396 1004 386 1006 368L1006 332Z', GE, GED, -12, 0, 2.6)
# Nervenwurzeln mit Knoten, dahinter der gemeinsame Nerv
def wurzeln(P):
    v = [(912, 352), (890, 358), (862, 362), (834, 364), (806, 372), (774, 386), (716, 408)]; h = [(926, 308), (904, 300), (880, 300), (862, 312), (842, 330), (814, 350), (774, 368), (716, 392)]
    u = [(818, 358), (790, 372), (762, 384), (716, 402)]
    d = [kurve(P(q), False) for q in (v, h, u)]; g = P([(874, 306)])[0]; w = 38 if g[0] < 960 else -38
    kn = f'<ellipse cx="{g[0]}" cy="{g[1]}" rx="22" ry="14.5" transform="rotate({-w} {g[0]} {g[1]})" '
    return strich(d[0], 23, INK) + strich(d[1], 23, INK) + kn + f'fill="{INK}" stroke="{INK}" stroke-width="5"/>' + strich(d[2], 39, INK) + strich(d[0], 18, GED) + strich(d[0], 11, GE, 'transform="translate(0 -3)"') + strich(d[1], 18, GED) + kn + f'fill="{GED}"/>' + strich(d[2], 34, GED) + strich(d[1], 11, GE, 'transform="translate(0 -3)"') + kn.replace('rx="22" ry="14.5"', 'rx="17" ry="10"') + f'fill="{GE}"/>' + strich(d[2], 24, GE, 'transform="translate(0 -4)"')
z += wurzeln(lambda P: P) + wurzeln(zp)
z += form(kurve([(960, 292), (930, 296), (912, 314), (911, 340), (928, 360), (960, 367), (992, 360), (1009, 340), (1008, 314), (990, 296)]), '#fdf0bd', '#f2d683', -5, -5, 2.6)
grau = [(957, 322), (948, 320), (938, 308), (930, 304), (927, 310), (934, 324), (936, 334), (928, 344), (932, 354), (944, 354), (951, 344), (957, 338)]
z += f'<path d="{kurve(grau, False)}L963 338C{teil(zp(grau)[::-1])}Z" fill="#c79aa4" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><circle cx="960" cy="330" r="2" fill="{INK}"/>'
s += f'<g clip-path="url(#wz)">{z}'
for d, c, m in (('M716 378C725.7 374.3 757.8 362 774 356C790.2 350 802.2 347.3 813 342C823.8 336.7 829.2 331.5 839 324C848.8 316.5 861.3 301.7 872 297C882.7 292.3 893.8 294.5 903 296C912.2 297.5 923 304.3 927 306', '#12845c', 'gn'), ('M901 363C895.2 363.3 876.7 365 866 365C855.3 365 845.8 363.2 837 363C828.2 362.8 823.5 361.3 813 364C802.5 366.7 780.5 376.5 774 379', '#7a3f94', 'vi'),
  ('M1204 378C1194.3 374.3 1162.2 362 1146 356C1129.8 350 1117.8 347.3 1107 342C1096.2 336.7 1090.8 331.5 1081 324C1071.2 316.5 1058.7 301.7 1048 297C1037.3 292.3 1026.2 294.5 1017 296C1007.8 297.5 997 304.3 993 306', '#12845c', 'gn'), ('M1019 363C1024.8 363.3 1043.3 365 1054 365C1064.7 365 1074.2 363.2 1083 363C1091.8 362.8 1096.5 361.3 1107 364C1117.5 366.7 1139.5 376.5 1146 379', '#7a3f94', 'vi')):
    s += strich(d, 6, c, f'marker-end="url(#{m})"')
s += '</g><circle cx="960" cy="372" r="215" fill="none" stroke="#5d6f70" stroke-width="4.5"/>' + text(960, 617, 'Blick von oben', gr=19, farbe='#55615f', fett=400)
for p in (((361, 91), (238, 100)), ((392, 140), (238, 100), (200, 100)), ((242, 357), (238, 264)), ((310, 318), (238, 264), (200, 264)), ((375, 541), (238, 676), (200, 676)), ((431, 80), (480, 50), (520, 50)), ((396, 199), (480, 150), (520, 150)), ((966, 333), (815, 110), (815, 84)), ((1107, 342), (1125, 110), (1125, 84)), ((911, 506), (815, 620), (815, 656)), ((1083, 363), (1125, 620), (1125, 656))): s += zug(*p)
t = ''.join(text(194, y, n, 'end') for y, n in ((95, 'zentrales'), (119, 'Nervensystem'), (259, 'peripheres'), (283, 'Nervensystem'), (683, 'Wirbelsäule'))) + text(526, 57, 'Gehirn', 'start') + text(526, 157, 'Rückenmark', 'start') + text(815, 65, 'Rückenmark') + text(1125, 65, 'Empfindungsnerven') + text(815, 689, 'Wirbel') + text(1125, 689, 'Bewegungsnerven')
open(sys.argv[1], 'w').write(svg(1240, 720, s)); open(sys.argv[1].replace('.svg', '_l.svg'), 'w').write(svg(1240, 720, s + t))
