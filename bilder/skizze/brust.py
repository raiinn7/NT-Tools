import sys; from teile_profil import *
N = 8
def rippe(ein, i):
    """Rippe i von der Wirbelsäule nach vorne zum Brustbein: beim Einatmen angehoben, beim Ausatmen gesenkt"""
    y = 360 + i * 25; xb = 104 - 9 * math.sin((i + 1) / N * 2.2) + (8 if i > 6 else 0)
    xf = (212 + 28 * math.sin((i + .6) / N * 2.6)) if ein else (196 + 13 * math.sin((i + .6) / N * 2.4)); s = 14 + i * 1.5 if ein else 44 + i * 2.5
    return [(xb, y), (xb + 14, y - 3), (xb + (xf - xb) * .42, y + s * .3), (xb + (xf - xb) * .75, y + s * .68), (xf, y + s)]
fein_ = lambda P: [(x, y) for x, y, _ in entlang(P, 1)]
def zwischen_(ein, i, q):
    """Punkt mitten zwischen Rippe i und i + 1"""
    A_, B_ = fein_(rippe(ein, i)), fein_(rippe(ein, i + 1)); g = lambda P, q: P[int(q * (len(P) - 1))]; a, b = g(A_, q), g(B_, q + .07); return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
def person(ein):
    vorne = [(200, 826), (204, 770), (208, 700), (212, 640), (224, 586), (246, 536), (262, 482), (263, 432), (250, 384), (230, 350), (208, 334)] if ein else [(200, 826), (204, 770), (208, 700), (212, 640), (217, 580), (225, 520), (230, 460), (228, 410), (218, 368), (204, 334)]
    s = umriss(vorne); R = [rippe(ein, i) for i in range(N)]
    zw = [(105, 566), (120, 545), (150, 534), (184, 540), (212, 556), (236, 572 if ein else 578)] if ein else [(105, 564), (118, 536), (146, 522), (174, 530), (198, 552), (212, 578)]
    s += form(kurve(zw + ([(226, 604), (212, 650), (209, 700), (203, 744)] if ein else [(210, 616), (209, 656), (208, 700), (203, 744)]) + [(190, 776), (150, 782), (114, 766), (100, 740), (110, 706), (128, 672), (131, 636), (130, 598), (118, 578)]), '#f8cfb9', '#e5a98c', -8, -6, 2.5)
    lunge = [(150, 322), (128, 334), (114, 362), (104, 412), (102, 470), (104, 520)] + zw + ([(247, 510), (243, 460), (230, 412), (208, 368), (180, 334)] if ein else [(213, 530), (212, 480), (206, 420), (192, 366), (174, 334)])
    s += atemwege() + form(kurve(lunge), BL, BD, -8, -6, 2.6)
    # Schräge Muskelstreifen zwischen den Rippen, dazwischen sieht man die Lunge: kräftig rot = zusammengezogen, blass = entspannt
    hell, dunkel = ('#e2504d', '#9c2a2c') if ein else ('#f6bfb0', '#c9796d')
    for a, b in zip(R, R[1:]):
        A_, B_ = fein_(a), fein_(b)
        for k in range(5):
            t = .03 + k * .195; v = .07; g = lambda P, q: P[min(len(P) - 1, int(q * (len(P) - 1)))]
            p = [g(A_, t), g(A_, t + .115), g(B_, t + .115 + v), g(B_, t + v)]; s += '<path d="M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in p) + f'Z" fill="{hell}" stroke="{INK}" stroke-width="1.5"/>'
            m, n_ = g(A_, t + .05), g(B_, t + .05 + v); s += strich(f'M{f(m[0])} {f(m[1] + 6)}L{f(n_[0])} {f(n_[1] - 6)}', 1.4, dunkel)
    # Brustbein
    br = [r[-1] for r in R[:7]]; s += strich(kurve([(br[0][0] - 6, br[0][1] - 16)] + br, False), 13.6) + strich(kurve([(br[0][0] - 6, br[0][1] - 16)] + br, False), 9, KN)
    for r in R: d = kurve(r, False); s += strich(d, 12.5) + strich(d, 8.2, KD) + strich(kurve([(x - .5, y - 1.2) for x, y in r], False), 5, KN)
    d = kurve(zw, False); return s + wirbelsaeule() + strich(d, 11.5) + strich(d, 7.2, '#d98a80')   # Zwerchfell
s = blatt(person(True), person(False)) + brustraum(334, 556, 556, 430)
HB = '#8dc0e2'; s += pfeil((324, 546), (324, 344), HB, 13, 17, 28) + pfeil((716, 344), (716, 546), HB, 13, 17, 28)
sp = lambda p: (1040 - p[0], p[1]); st = lambda k: .03 + k * .195 + .05
s += zeile(fein_(rippe(True, 5))[90], sp(fein_(rippe(False, 3))[96]), 622, 'Brustkorb mit Rippen', 336, 704) + zeile(zwischen_(True, 5, st(1) + .01), sp(zwischen_(False, 3, st(2) + .01)), 684, 'Zwischenrippen-Muskulatur', 336, 704) + zeile(zwischen_(True, 6, st(1) - .088), sp(zwischen_(False, 4, st(1) - .088)), 746, 'Lunge', 336, 704)
speichern(sys.argv[1], 1040, 836, s)
