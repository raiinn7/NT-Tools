import sys; from teile_profil import *
N = 8
def rippe(ein, i):
    """Rippe i von der Wirbelsäule nach vorne zum Brustbein: beim Einatmen angehoben, beim Ausatmen gesenkt"""
    y = 360 + i * 25; xb = 104 - 9 * math.sin((i + 1) / N * 2.2) + (8 if i > 6 else 0)
    xf = (212 + 28 * math.sin((i + .6) / N * 2.6)) if ein else (196 + 13 * math.sin((i + .6) / N * 2.4)); s = 14 + i * 1.5 if ein else 44 + i * 2.5
    return [(xb, y), (xb + 14, y - 3), (xb + (xf - xb) * .42, y + s * .3), (xb + (xf - xb) * .75, y + s * .68), (xf, y + s)]
def person(ein):
    vorne = [(200, 826), (204, 770), (208, 700), (212, 640), (224, 586), (246, 536), (262, 482), (263, 432), (250, 384), (230, 350), (208, 334)] if ein else [(200, 826), (204, 770), (208, 700), (212, 640), (217, 580), (225, 520), (230, 460), (228, 410), (218, 368), (204, 334)]
    s = umriss(vorne); R = [rippe(ein, i) for i in range(N)]
    zw = [(105, 566), (120, 545), (150, 534), (184, 540), (212, 556), (236, 572 if ein else 578)] if ein else [(105, 564), (118, 536), (146, 522), (174, 530), (198, 552), (212, 578)]
    s += form(kurve(zw + ([(226, 604), (212, 650), (209, 700), (203, 744)] if ein else [(210, 616), (209, 656), (208, 700), (203, 744)]) + [(190, 776), (150, 782), (114, 766), (100, 740), (110, 706), (128, 672), (131, 636), (130, 598), (118, 578)]), '#f8cfb9', '#e5a98c', -8, -6, 2.5)
    lunge = [(150, 322), (128, 334), (114, 362), (104, 412), (102, 470), (104, 520)] + zw + ([(247, 510), (243, 460), (230, 412), (208, 368), (180, 334)] if ein else [(213, 530), (212, 480), (206, 420), (192, 366), (174, 334)])
    s += atemwege() + form(kurve(lunge), BL, BD, -8, -6, 2.6)
    d = kurve(zw, False); s += strich(d, 11.5) + strich(d, 7.2, '#d98a80')   # Zwerchfell, hinter den Rippen
    # Muskeln zwischen den Rippen: kräftig rot = zusammengezogen, blass = entspannt
    hell, faser = ('#dd4a48', '#9c2a2c') if ein else ('#f4b9ab', '#c9796d')
    for a, b in zip(R, R[1:]):
        d = kurve(a, False) + 'L' + kurve(b[::-1], False)[1:] + 'Z'; s += f'<path d="{d}" fill="{hell}" stroke="{INK}" stroke-width="1.6"/>'
        A_, B_ = entlang(a, 13), entlang(b, 13)
        s += ''.join(strich(f'M{f(p[0])} {f(p[1] + 5)}L{f(q[0])} {f(q[1] - 5)}', 1.5, faser) for p, q in zip(A_[1:], B_[2:]))
    # Brustbein
    br = [r[-1] for r in R[:7]]; s += strich(kurve([(br[0][0] - 6, br[0][1] - 16)] + br, False), 13.6) + strich(kurve([(br[0][0] - 6, br[0][1] - 16)] + br, False), 9, KN)
    for r in R: d = kurve(r, False); s += strich(d, 12.5) + strich(d, 8.2, KD) + strich(kurve([(x - .5, y - 1.2) for x, y in r], False), 5, KN)
    return s + wirbelsaeule()
s = blatt(person(True), person(False))
s += pfeil((306, 476), (306, 392), ROT) + pfeil((734, 392), (734, 476), ROT)
r1, r2 = rippe(True, 2), rippe(False, 2); m1 = [rippe(True, i)[3] for i in (5, 6)]; m2 = [rippe(False, i)[3] for i in (5, 6)]
mitte = lambda P: ((P[0][0] + P[1][0]) / 2, (P[0][1] + P[1][1]) / 2); sp = lambda p: (1040 - p[0], p[1])
for P in (((152, 346), (410, 300), (432, 300)), ((888, 346), (630, 300), (608, 300)), (r1[3], (410, 400), (432, 400)), (sp(r2[3]), (630, 400), (608, 400)), (mitte(m1), (410, 510), (432, 510)), (sp(mitte(m2)), (630, 510), (608, 510))): s += zeiger(*P)
s += text(520, 308, 'Lunge') + text(520, 408, 'Rippen') + text(520, 500, 'Zwischenrippen-', 22) + text(520, 528, 'Muskulatur', 22)
s += unten(('Zwischenrippen-Muskulatur zieht', 'sich zusammen, Brustkorb hebt sich.'), ('Zwischenrippen-Muskulatur', 'entspannt sich, Brustkorb sinkt.'))
speichern(sys.argv[1], 1040, 920, s)
