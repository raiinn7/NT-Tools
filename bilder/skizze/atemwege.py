import sys; from teile_lunge import *
s = ''; L = Lage(612, 430); K = Lage(452 + 597 * 1.226, 14 - 22 * 1.326, -1.226, 1.326)
# --- Körper: Kopf im Profil nach links, Schultern, Arme, Rumpf ---
teil = lambda P: kurve(P, False)[1:].split('C', 1)[1]
li = [K.p(520, 284), (543, 390), (508, 414), (438, 432), (356, 452), (304, 486), (280, 546), (270, 640), (258, 740), (240, 850), (222, 970)]
arm = [(318, 970), (338, 870), (352, 780), (366, 690)]; seite = [(366, 690), (374, 780), (382, 870), (382, 970)]
sp = lambda P: [(1240 - x, y) for x, y in P]
re_ = [(1240 - 222, 970), (1000, 850), (982, 740), (970, 640), (960, 546), (936, 486), (884, 452), (806, 432), (742, 410), (710, 390), K.p(392, 292)]
umriss = kurve(li, False) + 'L318 970C' + teil(arm) + 'C' + teil(seite) + 'L858 970C' + teil(sp(seite)[::-1]) + 'C' + teil(sp(arm)[::-1]) + 'L1018 970C' + teil(re_)
kopf = K.d(KOPF)
s += f'<path d="{umriss}L{kopf[1:]}Z" fill="{HAUT}"/>' + strich(umriss, 3) + strich(kopf, 3)
s += strich('M588 446C548 436 488 438 446 452M652 446C692 436 752 438 794 452', 1.8, '#a98f7c')
# --- Gehirn (nicht beschriftet, darum grau) ---
s += form(K.d('M424 176C422 200 424 220 424 262L437 262C438 226 442 206 448 184Z'), WEISS, GRAU, -3, 0, 1.8)
s += form(kurve(K.P([(372, 164), (366, 186), (380, 204), (404, 206), (424, 194), (428, 172), (404, 158)])), '#e3e7e9', '#c3cbd0', -4, -5, 2.2) + ''.join(strich(K.d(d), 1.4) for d in ('M372 176C388 172 408 170 424 176', 'M373 186C392 182 408 182 424 186', 'M384 197C396 195 408 194 416 196'))
s += form(kurve(K.P(HIRN)), WEISS, GRAU, -7, -7, 2.5, ''.join(strich(K.d(d), 1.7) for d in FURCHEN))
# --- Speiseröhre hinter der Luftröhre ---
s += rohr([(661, 296), (661, 356), (654, 430), (646, 520), (640, 610), (640, 720)], 17, '#f3c39c', '#dc9c70', 2.3)
# --- Nasenraum, Mundraum, Rachenraum bis zum Kehlkopf ---
luft = 'M465 241C460 232 466 214 482 200C506 184 548 180 596 183C636 186 664 200 668 232C671 262 662 292 650 316L648 330L600 330L604 300C612 288 616 276 612 266C590 252 550 246 520 249C500 251 488 256 474 257L475 250C500 240 548 236 590 238C606 238 618 243 625 251C628 243 620 233 606 230C560 226 510 227 486 232C480 234 474 240 465 241Z'
s += form(luft, BL, BD, -5, -5, 2.5)
s += strich('M500 204C536 196 578 196 610 204M508 217C540 210 578 211 604 217', 1.7, '#4f87ab')
s += form(kurve([(484, 272), (506, 260), (540, 256), (574, 262), (592, 280), (594, 302), (578, 316), (540, 316), (504, 306), (488, 292)]), '#f0a3a0', '#d97f80', -5, -6, 2.4)
s += f'<path d="M482 262q7 -1 9 1l-1 10q-5 2 -8 -1ZM484 236q6 -2 8 0l-1 9q-4 1 -7 -1Z" fill="#fff" stroke="{INK}" stroke-width="1.6"/>'
# --- Lungenflügel, Luftröhre, Bronchien, Herz ---
s += herz(L, matt=True)   # im Hintergrund, von den Lungenflügeln teilweise verdeckt
offen, aeste, trauben = lunge_offen(L); s += offen
VOR = [(40, 34), (38, 78), (40, 128), (44, 168), (52, 200), (66, 232), (86, 262), (112, 286), (140, 300)] + LINKS[8:]
hinter = strich(L.d('M52 178C82 200 102 234 111 268C108 280 106 288 104 292'), 2, '#5b93b8', 'stroke-dasharray="2 6"')
lb = kurve(L.P([(0, 88), (18, 110), (44, 124), (76, 128)]), False); s += strich(lb, 19) + strich(lb, 14.6, LUFT) + lunge_zu(L, rand=VOR) + hinter
luftroehre = [(624, 344), (621, 420), (616, 480), (613, 530)]
s += strich(kurve(L.P([(0, 88), (18, 110), (30, 118)]), False), 19) + strich(kurve(luftroehre, False), 39)
s += baum(aeste, trauben)
s += strich(kurve(L.P([(0, 88), (18, 110), (30, 118)]), False), 14.6, LUFT) + strich(kurve(luftroehre, False), 34, LUFT) + strich(kurve([(x + 12, y) for x, y in luftroehre[:-1]] + [(624, 520)], False), 9, '#b5d6ea')
for i, (x, y, a) in enumerate(entlang(luftroehre, 14)[1:-2]): s += strich(f'M{f(x - 17)} {f(y)}Q{f(x)} {f(y + 7)} {f(x + 17)} {f(y)}', 2, '#3f7596')
# Kehlkopf und Kehlkopfdeckel
s += form('M604 306C598 316 594 328 598 340L604 360L645 360C650 344 652 328 650 308C636 314 618 314 604 306Z', '#7fb9dc', '#5b99c1', -5, -4, 2.5, strich('M599 334C614 342 634 342 649 332M602 348C616 354 632 354 647 348', 1.8))
s += form(kurve([(611, 312), (600, 300), (594, 284), (596, 268), (604, 260), (612, 266), (614, 284), (616, 304)]), '#f5b94e', '#dd9328', -3, -3, 2.3)
# --- Bauchorgane (nicht beschriftet, darum grau) ---
s += form(kurve([(620, 740), (700, 730), (780, 750), (818, 800), (812, 870), (770, 930), (720, 990), (600, 990), (560, 940), (640, 890), (668, 840), (640, 790)]), WEISS, GRAU, -8, -7, 2.3, strich('M744 772C770 810 766 860 730 900M716 780C742 814 736 856 700 884', 1.5, '#8d999f'))
s += darm([(440, 990), (438, 950), (470, 930), (530, 942), (600, 956), (670, 950), (740, 926), (782, 914), (806, 940), (808, 990)], 44, 32, WEISS, GRAU, 2.1)
s += form(kurve([(414, 748), (456, 716), (540, 712), (640, 730), (716, 748), (734, 764), (700, 796), (640, 826), (570, 858), (500, 896), (440, 924), (414, 906), (404, 850), (404, 790)]), '#e6eaec', '#c3cbd0', -8, -8, 2.3, strich('M584 722C592 770 588 812 574 856', 1.9))
s += zwerchfell(L)
# --- Weg der Luft ---
weg_ = lambda P: ''.join(kreis(x, y, 3.2, 'fill="#d9303f"') for x, y, _ in entlang(P, 14))
s += weg_([(468, 226), (492, 208), (540, 204), (600, 205), (640, 222), (644, 262), (634, 300), (625, 350), (621, 420), (616, 480), (610, 526), (590, 544), (548, 560), (520, 566), (510, 594), (507, 630), (496, 664), (462, 684)])
s += '<path d="M396 221H424V211L446 226L424 241V231H396Z" fill="#d9303f" stroke="#2b3438" stroke-width="1.6" stroke-linejoin="round"/>'
# --- Lupe mit Lungenbläschen ---
s += strich('M421 700L345 774', 5, '#fff') + strich('M421 700L345 774', 2.2) + kreis(436, 694, 21, 'fill="none" stroke="#fff" stroke-width="6"') + kreis(436, 694, 21, f'fill="none" stroke="{INK}" stroke-width="2.6"')
s += kreis(230, 800, 121, 'fill="#fff"') + f'<clipPath id="lupe"><circle cx="230" cy="800" r="117"/></clipPath><g clip-path="url(#lupe)"><circle cx="230" cy="800" r="118" fill="{BD}"/>'
s += blaeschen([(268, 748, 13), (288, 832, 12)])
s += bronchiole([(174, 744), (206, 762), (236, 786), (262, 800)], 22) + bronchiole([(202, 848), (240, 830), (268, 806), (310, 782), (360, 764)], 30)
s += strich('M237 787L262 801', 17, '#f2f9fd')
s += blaeschen(traube(168, 736, 15, 17, 40, 36, 1) + [(172, 738, 17)]) + blaeschen(traube(180, 856, 24, 17.5, 60, 42, .4)) + '</g>'
s += kreis(230, 800, 118, f'fill="none" stroke="{INK}" stroke-width="3.4"')
# --- Linien, enden ausserhalb des Körpers ---
for P in (((650, 232), (760, 150), (1015, 150)), ((602, 284), (740, 232), (1015, 232)), ((626, 322), (740, 314), (1015, 314)), ((620, 396), (1015, 396)), ((656, 420), (740, 478), (1015, 478)), ((676, 700), (800, 560), (1015, 560)), ((534, 529), (420, 420), (240, 420)), ((428, 560), (380, 510), (240, 510)), ((432, 690), (350, 608), (240, 608))): s += zeiger(*P)
speichern(sys.argv[1], 1240, 960, s)
