"""Gemeinsame Teile für atemwege, abgabe und oberfl: Lungenflügel, Bronchienbaum, Lungenbläschen, Herz, Kopf."""
import re, math
from skizze import *
HAUT = '#fdf0e4'; BL, BD = '#b9dcf2', '#8dc0e2'; LUFT = '#e6f3fb'; TIEF = '#7db7dd'; WEISS, GRAU = '#f1f3f4', '#cdd4d8'
class Lage:
    """verschiebt und skaliert Punkte und Pfade"""
    def __init__(s, ox, oy, sx=1, sy=None): s.ox, s.oy, s.sx, s.sy = ox, oy, sx, sx if sy is None else sy
    def p(s, x, y): return (s.ox + x * s.sx, s.oy + y * s.sy)
    def P(s, pts): return [s.p(*q) for q in pts]
    def d(s, pfad): return re.sub(r'(-?[\d.]+)[ ,]+(-?[\d.]+)', lambda m: '%s %s' % tuple(f(v) for v in s.p(float(m[1]), float(m[2]))), pfad)
def kreis(x, y, r, st): return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" {st}/>'
def traube_klein(x, y, r, dreh=0):
    """Umrisskreise eines kleinen Bläschengrüppchens"""
    return [(x + math.cos(dreh + i * math.tau / 6) * r * .62, y + math.sin(dreh + i * math.tau / 6) * r * .58, r * (.46 + .06 * (i % 3))) for i in range(6)] + [(x, y, r * .6)]
def baum(aeste, trauben, farbe=LUFT, w=1.7, zeichen=True):
    """Bronchien mit Bläschen: zuerst alle Konturen, dann alle Füllungen, damit die Verzweigungen offen sind"""
    ds = [(kurve(P, False), b) for P, b in aeste]; K = [c for t in trauben for c in traube_klein(*t)]
    s = ''.join(strich(d, b + 2 * w) for d, b in ds) + ''.join(kreis(x, y, r + w, f'fill="{INK}"') for x, y, r in K)
    s += ''.join(strich(d, b, farbe) for d, b in ds) + ''.join(kreis(x, y, r, f'fill="{farbe}"') for x, y, r in K)
    if zeichen: s += ''.join(strich(f'M{f(x - r * .3)} {f(y - r * .1)}q{f(r * .2)} {f(r * .3)} {f(r * .45)} {f(-r * .02)}', 1.1, '#5b8fb3') for x, y, r, *_ in trauben)
    return s
RECHTS = [(-30, 34), (-27, 70), (-29, 112), (-31, 160), (-30, 220), (-36, 258), (-62, 270), (-104, 274), (-146, 286), (-178, 304), (-200, 304), (-210, 280), (-212, 236), (-207, 186), (-190, 128), (-162, 72), (-126, 26), (-86, 0), (-52, 4)]
LINKS = [(38, 34), (36, 78), (38, 128), (48, 166), (74, 188), (100, 214), (116, 248), (126, 282), (152, 294), (180, 312), (200, 312), (210, 284), (211, 236), (203, 176), (184, 114), (154, 58), (118, 18), (82, -2), (54, 4)]
AESTE = [([(0, 92), (-22, 112), (-52, 125), (-86, 133)], 16), ([(-58, 126), (-77, 100), (-90, 70), (-93, 36)], 10), ([(-84, 133), (-116, 131), (-146, 138), (-172, 152)], 9), ([(-82, 132), (-98, 162), (-105, 200), (-116, 234), (-144, 252), (-172, 264)], 10)]
ZWEIGE = [([(-73, 106), (-56, 84), (-52, 58)], 12), ([(-90, 72), (-74, 52), (-64, 26)], 11), ([(-90, 66), (-108, 56), (-124, 52)], 11), ([(-80, 94), (-108, 88), (-142, 86)], 12), ([(-104, 89), (-116, 78), (-100, 76)], 0), ([(-104, 131), (-122, 114), (-156, 114)], 12), ([(-140, 136), (-160, 134), (-184, 136)], 9), ([(-126, 133), (-138, 148), (-144, 164)], 10),
          ([(-93, 152), (-74, 158), (-52, 154)], 11), ([(-102, 180), (-78, 182), (-54, 182)], 12), ([(-105, 200), (-80, 208), (-52, 210)], 11), ([(-111, 224), (-84, 236), (-58, 238)], 12), ([(-103, 190), (-114, 192), (-126, 196)], 10), ([(-107, 212), (-140, 218), (-178, 220)], 11), ([(-124, 242), (-118, 252), (-104, 258)], 11), ([(-140, 250), (-160, 242), (-192, 240)], 11), ([(-150, 254), (-150, 264), (-144, 270)], 9)]
def lunge_offen(L, w=2.8, blase=1):
    """aufgeschnittener Lungenflügel mit Bronchienbaum und Lungenbläschen"""
    aussen = kurve(L.P(RECHTS)); m = Lage(-121 * .045, 150 * .035, .955, .965); innen = kurve(L.P(m.P(RECHTS)))
    zw = [(L.P(P), 5 * L.sx) for P, r in ZWEIGE if r]; tr = [(*L.p(*P[-1]), r * L.sx * blase, i * .5) for i, (P, r) in enumerate(ZWEIGE) if r]
    tr += [(*L.p(*q), 13 * L.sx * blase, .3) for q in ((-94, 34), (-172, 156), (-174, 264))]
    s = f'<path d="{aussen}" fill="#eaf5fc"/>' + strich(aussen, w) + f'<path d="{innen}" fill="{TIEF}"/>' + strich(innen, 1.8)
    return s, [(L.P(P), b * L.sx) for P, b in AESTE] + zw, tr
def lunge_zu(L, w=2.8, rand=None):
    s = form(kurve(L.P(rand or LINKS)), BL, BD, -9, -7, w)
    s += strich(L.d('M118 250C140 236 176 200 201 170'), 2.2) + strich(L.d('M88 24C116 40 140 74 154 110'), 5, '#d9edf9')
    s += ''.join(strich(L.d(d), 2, '#6fa6cb') for d in ('M62 70C74 96 92 116 120 126', 'M80 100C82 122 92 140 108 152', 'M150 232C160 246 172 256 186 258'))
    return s
def herz(L, bunt=True, matt=False):
    R, RD, B, BLD = ('#f2b0ab', '#dd8b88', '#b7cbe6', '#92aed3') if matt else ('#ea7a78', '#cf5355', '#8fb2df', '#5f88be') if bunt else (WEISS, GRAU, WEISS, GRAU)
    s = rohr(L.P([(-16, 108), (-18, 150), (-16, 200), (-14, 278)]), 20 * L.sx, B, BLD, 2.3)
    s += ''.join(rohr(L.P([(x, 122), (x2, 88)]), 9 * L.sx, R, RD, 2) for x, x2 in ((12, 4), (26, 26), (40, 47)))
    s += rohr(L.P([(14, 186), (8, 144), (22, 118), (44, 118), (56, 142), (56, 170)]), 21 * L.sx, R, RD, 2.4)
    s += rohr(L.P([(34, 184), (40, 160), (60, 150), (76, 154)]), 17 * L.sx, B, BLD, 2.4)
    h = [(-28, 186), (-32, 212), (-20, 242), (8, 268), (44, 288), (82, 300), (104, 294), (111, 268), (102, 234), (82, 200), (54, 178), (18, 170), (-10, 172)]
    s += form(kurve(L.P(h)), '#f2a9a5' if matt else '#ec7472' if bunt else WEISS, '#dc8482' if matt else '#cc4c50' if bunt else GRAU, -10, -9, 2.8, strich(L.d('M36 174C40 212 62 260 96 298'), 2.1) + strich(L.d('M46 208C62 212 74 224 78 242M56 236C50 250 52 262 58 270'), 1.7) + strich(L.d('M-22 192C-4 206 16 202 34 182'), 1.9))
    return s
def zwerchfell(L):
    o = [(-222, 336), (-204, 312), (-160, 292), (-104, 281), (-50, 280), (0, 296), (50, 306), (104, 306), (150, 304), (190, 322), (222, 346)]
    return form(kurve(L.P(o), False) + 'L' + kurve(L.P([(x, y + 13 - (abs(x) > 215) * 12) for x, y in o[::-1]]), False)[1:] + 'Z', '#eef0f1', '#cfd6d9', 0, -5, 2.2)
KOPF = 'M520 284C522 274 528 270 533 267C548 268 566 266 572 252C576 242 572 234 574 226C580 222 582 216 578 210C584 206 584 200 580 194C592 190 598 182 592 172C584 158 574 146 572 132C574 60 520 22 450 22C372 22 328 72 330 136C332 178 350 206 372 226C388 242 394 264 392 292'
def blaeschen(kugeln, hell='#f2f9fd', dunkel='#b9d6e8', w=2.2):
    """Trauben aus einzelnen Kugeln (x, y, r), hintere zuerst"""
    return ''.join(kreis(x, y, r, f'fill="{dunkel}" stroke="{INK}" stroke-width="{w}"') + kreis(x - r * .13, y - r * .15, r * .77, f'fill="{hell}"') for x, y, r in kugeln)
def traube(cx, cy, n, r, breit, hoch, saat=0):
    """dichte Traube: Kugeln auf Spiralbahn, aussen zuerst"""
    P = []
    for i in range(n):
        t = math.sqrt((i + .3) / n); a = i * 2.39996 + saat; P.append((t, cx + math.cos(a) * t * breit, cy + math.sin(a) * t * hoch, r * (1.06 - .16 * t + .07 * math.sin(i * 1.7))))
    return [q[1:] for q in sorted(P, reverse=True)]
def bronchiole(P, b, w=2.4, ringe=True):
    s = rohr(P, b, '#f2f9fd', '#b9d6e8', w)
    if ringe:
        for x, y, a in entlang(P, b * .95)[1:-1]:
            t = math.radians(a + 90); c, z = math.cos(t) * b / 2, math.sin(t) * b / 2; u = math.radians(a); q = b * .16
            s += strich(f'M{f(x - c)} {f(y - z)}Q{f(x + math.cos(u) * q - c * .4)} {f(y + math.sin(u) * q - z * .4)} {f(x + c * .1)} {f(y + z * .1)}', 1.5)
    return s
def zeiger(*P):
    d = 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in P); x, y = P[0]
    return strich(d, 5.2, '#fff') + strich(d, 2.2) + f'<circle cx="{x}" cy="{y}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>'
def punkte(P, r=3.2, schritt=13, farbe='#d9303f'): return ''.join(kreis(x, y, r, f'fill="{farbe}"') for x, y, _ in entlang(P, schritt))
HIRN = [(360, 158), (346, 136), (350, 108), (364, 84), (386, 64), (416, 52), (450, 46), (486, 50), (518, 62), (540, 84), (550, 110), (546, 134), (526, 144), (504, 146), (490, 162), (462, 174), (430, 170), (404, 166), (380, 166)]
FURCHEN = ['M400 160C420 150 446 150 470 146C492 142 500 134 512 136', 'M452 48C446 66 462 76 452 92C444 106 458 116 450 134', 'M424 52C420 70 436 82 424 96C414 108 428 118 420 132C416 140 408 142 400 140', 'M392 64C396 80 384 88 388 100C394 112 382 118 378 128', 'M362 92C372 94 376 104 368 114', 'M352 128C364 126 372 136 366 148', 'M480 52C476 66 490 72 484 86C478 96 486 104 498 104', 'M512 62C508 74 520 82 514 92C510 100 518 110 530 108', 'M474 118C484 112 494 120 506 116C516 114 522 122 534 122', 'M396 148C390 144 384 148 380 156', 'M436 112C442 106 438 98 432 98', 'M430 160C444 164 462 160 474 164', 'M540 92C534 94 532 100 536 104']
def speichern(pfad, w, h, s):
    """Linienenden einmal für das ganze Bild festlegen statt bei jedem Strich: spart etwa ein Viertel der Grösse"""
    t = svg(w, h, s).replace(' stroke-linecap="round"', '').replace(' stroke-linejoin="round"', '').replace(' />', '/>').replace('<svg ', '<svg stroke-linecap="round" stroke-linejoin="round" ', 1)
    open(pfad, 'w').write(t)
