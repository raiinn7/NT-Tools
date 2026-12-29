"""Kapitel 3: Aufbau der Hörschnecke. Aufruf: python3 schnecke.py ziel/schnecke.svg (schreibt auch schnecke_l.svg)
Der runde Ausschnitt rechts wird unverändert aus dem vorhandenen SVG am Zielort übernommen."""
import sys, re; from skizze import *
alt = open(sys.argv[1]).read(); AUSSCHNITT = re.search(r'<g clip-path="url\(#hz\)">.*?</g>', alt, re.S).group(0)
s = '<defs><clipPath id="hz"><circle cx="911" cy="272" r="187"/></clipPath></defs>'
def zug(*P):
    d = 'M%s %s' % P[0] + 'L' + 'L'.join('%s %s' % p for p in P[1:])
    return strich(d, 5.2, '#fff') + strich(d, 2.2) + f'<circle cx="{P[0][0]}" cy="{P[0][1]}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>'
def text(x, y, t): return f'<text x="{x}" y="{y}" font-size="21" text-anchor="middle" fill="{INK}" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="5" stroke-linejoin="round">{t}</text>'
# --- Schneckengang: Spirale (r nimmt nach innen ab), davor das fast gerade Anfangsstück ---
C = (484, 232); M = []   # (x, y, halbe Breite)
for x, y, b in ((214, 312, 27), (246, 334, 29), (290, 362, 31), (340, 387, 33), (392, 406, 34.5)): M.append((x, y, b))
i = -2
while i <= 39:
    t = i * 22.5 / 360; a = math.radians(46 - t * 360); r = 186 - 80 * t + 5.5 * t * t
    M.append((C[0] + math.cos(a) * r, C[1] + math.sin(a) * r, (70 - 9 * t) / 2)); i += 1
def normale(i):
    a, b = M[max(0, i - 1)], M[min(len(M) - 1, i + 1)]; l = math.dist(a[:2], b[:2]); return (b[1] - a[1]) / l, -(b[0] - a[0]) / l
def seite(k, ab=0, bis=None): return [(M[i][0] + normale(i)[0] * M[i][2] * k, M[i][1] + normale(i)[1] * M[i][2] * k) for i in range(len(M))[ab:bis]]
def band(k1, k2, ab=0, bis=None, rund=0):
    A, B = seite(k1, ab, bis), seite(k2, ab, bis)[::-1]; (x, y), (u, v) = A[-1], B[0]; r = math.dist(A[-1], B[0]) / 2
    return kurve(A, False) + (f'A{f(r)} {f(r)} 0 0 1 {f(u)} {f(v)}' if rund else f'L{f(u)} {f(v)}') + 'C' + kurve(B, False).split('C', 1)[1] + 'Z'
K1, K2, K3 = '#fbf7ee', '#e3d6be', '#cdbb9b'          # Knochentöne
ganz = band(1, -1, rund=1)
s += f'<path d="{ganz}" fill="#fff" stroke="{INK}" stroke-width="5.6" stroke-linejoin="round"/><path d="{ganz}" fill="#fff"/><path d="{band(-.86, -1)}" fill="{K2}"/><path d="{band(1, .93)}" fill="#f3ecde"/>'
for k in (.84, -.84, .37, -.37): s += strich(kurve(seite(k, 0, -1), False), 1.6, '#4a5358', 'stroke-dasharray=".1 4.4"')
# --- Vorhof: Knochensockel, geht in den Schneckengang über ---
s += form('M176 296C176 276 190 262 214 258C240 252 262 254 272 264C282 276 270 292 274 306C278 318 290 326 300 332C286 346 262 350 246 348C222 346 196 346 184 334C176 326 176 312 176 296Z', K1, K2, -8, -7, 2.7, strich(kurve([(190, 288), (214, 276), (240, 284), (262, 306), (290, 332)], False), 1.6, '#4a5358', 'stroke-dasharray=".1 4.4"'))
# Membran mit Sinneszellen: schmales Band in der Mitte, läuft bis zur Spitze
s += f'<path d="{band(.25, -.25, 0, -1, 1)}" fill="#ee7f4e"/><path d="{band(-.1, -.25, 0, -1)}" fill="#dc6636"/><path d="{band(.075, -.075, 0, -1, 1)}" fill="#ffd93f"/>'
s += f'<ellipse cx="210" cy="356" rx="9.5" ry="14" transform="rotate(-28 210 356)" fill="#fff" stroke="{INK}" stroke-width="2.4"/><ellipse cx="208.500" cy="354.500" rx="5" ry="9" transform="rotate(-28 208.500 354.500)" fill="{K2}"/>'
# --- Gleichgewichtsorgan: drei Bogengänge mit verdickten Enden ---
def gang(P, b, hell, dunkel):
    d = kurve(P, False); return strich(d, b + 5) + strich(d, b, dunkel) + strich(kurve([(x - b * .12, y - b * .14) for x, y in P], False), b * .6, hell)
s += '<g transform="translate(12 0)">'
s += gang([(200, 240), (166, 218), (132, 184), (112, 142), (112, 102), (136, 78), (170, 80), (198, 104), (216, 146), (224, 214)], 17, '#e9dec9', K3)     # hinterer Gang
s += gang([(226, 214), (226, 160), (234, 110), (254, 74), (284, 66), (302, 90), (298, 134), (282, 178), (266, 216)], 17, '#f3eadb', K3)                    # oberer Gang
s += gang([(238, 220), (206, 190), (178, 162), (154, 146), (136, 154), (138, 176), (160, 200), (186, 220), (208, 236)], 15, K1, K2)
s += form(kurve([(186, 246), (182, 228), (194, 216), (212, 222), (220, 240), (210, 254), (194, 256)]), K1, K2, -4, -4, 2.3) + form(kurve([(232, 238), (222, 216), (214, 194), (226, 184), (244, 194), (258, 216), (254, 238)]), K1, K2, -4, -4, 2.3)
s += form(kurve([(252, 238), (250, 214), (258, 190), (272, 180), (284, 192), (284, 216), (274, 238)]), K1, K2, -4, -3, 2.3)
s += form(kurve([(188, 256), (196, 238), (220, 232), (250, 230), (278, 228), (292, 240), (290, 258), (272, 272), (238, 276), (204, 274)]), K1, K2, -7, -7, 2.7) + '</g>'
# --- Trommelfell, im Schnitt, mit Spannungsfalten ---
s += form('M50 306C40 322 32 344 40 372C48 396 66 414 92 424C98 408 98 388 90 366C82 344 68 322 50 306Z', '#f8b9c4', '#ea8a9e', -6, -4, 2.6, ''.join(strich(f'M82 352L{x} {y}', 1.4, '#b04e64') for x, y in ((44, 330), (38, 352), (42, 376), (54, 398), (72, 414), (88, 418)))) + strich('M50 304C70 320 86 344 94 368C100 388 100 408 94 426', 5) + strich('M50 304C70 320 86 344 94 368C100 388 100 408 94 426', 1.8, '#fff')
# --- Gehörknöchelchen: Hammer, Amboss, Steigbügel ---
s += form('M118 236C126 224 142 218 154 224C164 230 174 226 180 232C178 242 166 246 158 252C152 260 152 272 156 284C160 296 166 304 172 308C176 314 170 320 163 317C152 310 144 296 138 282C132 274 122 270 118 260C115 252 114 244 118 236Z', K1, K2, -4, -4, 2.5, strich('M132 236C140 232 150 234 158 238', 1.5, '#b39f7c'))
s += form('M74 238C90 232 108 240 112 256C114 270 106 280 102 290C100 300 104 312 106 324C108 340 102 356 94 368C88 360 82 350 76 340C80 326 84 316 82 304C74 298 64 296 60 286C54 270 58 246 74 238Z', K1, K2, -5, -4, 2.6, strich('M70 262C74 252 84 248 92 250M84 304C88 306 94 304 98 298', 1.5, '#b39f7c'))
s += strich('M170 312C176 300 184 292 194 290M171 316C182 324 192 326 202 322', 10.5) + strich('M170 312C176 300 184 292 194 290M171 316C182 324 192 326 202 322', 5.8, K1)
s += form(kurve([(164, 308), (172, 306), (177, 313), (172, 320), (164, 318)]), K1, K2, -2, -2, 2.1) + form(kurve([(190, 280), (199, 282), (206, 300), (209, 320), (204, 333), (196, 328), (190, 306)]), K1, K2, -3, -2, 2.4)
# --- Schwingungen ---
bg = lambda d: strich(d, 1.7, '#59656a')
s += bg('M34 314C24 334 20 358 28 384M24 318C14 340 12 362 18 386M34 398C40 410 48 420 58 428M106 382C110 396 110 408 106 420')
s += bg('M150 316C154 324 160 330 168 330M144 322C150 332 158 338 168 338')
s += bg('M190 366C188 376 192 384 198 388M180 364C178 378 182 390 190 396')
# --- Ausschnitt rechts wie bisher ---
s += '<path d="M620 361L758 164M619 384L784 408" fill="none" stroke="#5d6f70" stroke-width="2.5"/><circle cx="609" cy="370" r="14" fill="none" stroke="#5d6f70" stroke-width="4"/><circle cx="911" cy="272" r="187" fill="#fdfaf4"/>' + AUSSCHNITT
s += '<circle cx="911" cy="272" r="187" fill="none" stroke="#fff" stroke-width="9"/><circle cx="911" cy="272" r="187" fill="none" stroke="#5d6f70" stroke-width="4.5"/>'
s = '<g transform="translate(0 66)">' + s + '</g>'; HW = max(seite(1) + seite(-1), key=lambda p: math.dist(p, C) if p[0] < 380 and p[1] < 130 else 0); HW = (round(HW[0]), round(HW[1]) + 66); mp = tuple(round(v) for v in M[6][:2])
s += zug((304, 128), (290, 46), (250, 46)) + zug(HW, (392, 46), (404, 46)) + zug((92, 404), (150, 518), (150, 590)) + zug((152, 358), (150, 518)) + zug((176, 390), (150, 518)) + zug((963, 241), (963, 126)) + zug((mp[0], mp[1] + 66), (600, 590), (640, 590))
t = text(130, 53, 'Gleichgewichtsorgan') + text(478, 53, 'Hörschnecke') + text(150, 623, 'Gehörknöchelchen') + text(963, 107, 'Härchen') + text(720, 586, 'Membran mit') + text(720, 610, 'Sinneszellen')
open(sys.argv[1], 'w').write(svg(1160, 656, s)); open(sys.argv[1].replace('.svg', '_l.svg'), 'w').write(svg(1160, 656, s + t))
