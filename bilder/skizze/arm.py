"""arm1 (beugen), arm2 (strecken), arm_b (zum Beschriften)"""
from bewegung import *
# Muskelformen am Oberarm: (Abstand vom Knochen aussen, Höhe über dem Ellbogen), von oben nach unten
BEUGER = {'kurz': [(17, 236), (25, 212), (42, 182), (62, 150), (76, 122), (78, 100), (69, 81), (57, 68), (48, 59), (43, 51)],   # zusammengezogen: dicker Bauch weit unten
          'lang': [(17, 240), (24, 212), (33, 180), (39, 146), (40, 112), (36, 80), (31, 56), (28, 40)]}
STRECKER = {'lang': [(20, 246), (29, 216), (36, 180), (40, 140), (40, 100), (37, 62), (33, 30), (31, 8)],          # gedehnt: langes, schmales Band bis zum Ellbogen
            'kurz': [(20, 246), (42, 216), (64, 184), (72, 152), (66, 118), (50, 86), (38, 56), (32, 30)]}         # zusammengezogen: dicker Bauch weit oben
def arm(E, winkel, beuger, strecker, bf, sf):
    """E = Ellbogen, winkel = Richtung des Unterarms, bf/sf = Form von Armbeuger und Armstrecker"""
    c, z = math.cos(math.radians(winkel)), math.sin(math.radians(winkel))
    U = lambda P: [(E[0] + x * c - y * z, E[1] + x * z + y * c) for x, y in P]          # Unterarm: x zur Hand, y zur Kleinfingerseite
    O = lambda P: [(E[0] + x, E[1] - v) for x, v in P]                                 # Oberarm: v nach oben
    s = ''; B, S = BEUGER[bf], STRECKER[sf]
    # Haut folgt den Muskeln
    vorne = [(72, 360), (68, 300), (59, 256)] + [(max(b + 13, 44), v) for b, v in B[1:] if v > 60] + [(44, 40), (38, 24)]
    hinten = [(-72, 360), (-68, 304), (-59, 262)] + [(-max(b + 13, 45), v) for b, v in S[1:] if v > 26] + [(-44, 18)]
    oberarm = kurve(O(hinten + [(-43, -4), (-32, -18), (0, -20), (30, -8)] + vorne[::-1]))
    unterarm = kurve(U([(-37, -21), (-43, 0), (-37, 22), (-21, 37), (4, 43), (44, 43), (90, 40), (150, 32), (205, 25), (238, 22), (260, 25), (284, 34), (308, 40), (328, 38), (340, 25), (348, 8), (351, -10), (349, -28), (340, -38), (322, -37), (304, -40), (284, -32), (262, -24), (238, -21), (205, -24), (150, -34), (90, -43), (40, -42), (0, -36)]))
    # Finger: Gelenkpunkte und Breiten
    F = [([(336, -27), (366, -33), (389, -36.5), (406, -38)], [19, 18, 17, 14.5]), ([(341, -8), (374, -10), (400, -11), (418, -10.5)], [19, 18.5, 17.5, 15]), ([(336, 11), (367, 14), (391, 17.5), (408, 21)], [18.5, 17.5, 16.5, 14.5]), ([(326, 28), (349, 34), (367, 40), (381, 46)], [17, 15.5, 14.5, 13])]
    D = ([(264, -14), (290, -36), (312, -55), (330, -68)], [30, 26, 22, 18])
    s += umriss([oberarm, unterarm] + [glied(U(P), b, (0, 1.15)) for P, b in F + [D]])
    # Oberarmknochen, Speiche, Elle
    s += form(kurve(U([(-20, -20), (-29, -10), (-30, 6), (-21, 21), (0, 28), (34, 25), (90, 21), (160, 17), (222, 16), (242, 20), (246, 12), (240, 4), (222, 5), (160, 7), (90, 9), (44, 10), (26, 6), (14, 14), (0, 18), (-13, 13)])), BEIN, BEIN_D, -3, -3, 2.2)
    s += form(kurve(U([(19, -19), (18, -8), (20, 0), (31, 0), (36, -3), (46, 1), (90, -4), (160, -3), (220, 1), (242, 2), (247, -8), (243, -18), (222, -16), (160, -13), (90, -14), (48, -11), (37, -13), (32, -20)])), BEIN, BEIN_D, -3, -3, 2.2)
    s += form(kurve(O([(-10, 236), (-9, 180), (-9, 110), (-10, 56), (-15, 26), (-19, 6), (-13, -12), (0, -17), (13, -12), (19, 0), (17, 20), (11, 52), (9, 110), (10, 180), (13, 230), (24, 244), (27, 262), (16, 280), (-4, 284), (-22, 274), (-27, 256), (-20, 242)])), BEIN, BEIN_D, -4, -2, 2.4, strich(kurve(O([(-20, 243), (-4, 236), (14, 232)]), False), 1.5, '#b59d66') + strich(kurve(O([(-6, 22), (0, 14), (7, 20)]), False), 1.5, '#b59d66'))
    # Handwurzel
    for x, y, a, b in ((255, -9, 7, 8), (257, 5, 6.5, 6.5), (254, 16, 5.5, 5.5), (269, -16, 6, 6.5), (271, -4, 6.5, 6), (272, 8, 6, 6), (268, 18, 5.5, 5)):
        s += form(kurve(U([(x + a * math.cos(t * math.pi / 3), y + b * math.sin(t * math.pi / 3)) for t in range(6)])), BEIN, BEIN_D, -1.6, -1.6, 1.6)
    # Mittelhand und Finger
    for (P, b), m, l in zip(F, ((280, -13), (281, -3), (280, 7), (277, 17)), (1, 1, 1, 1)):
        K = U([m] + P); s += roehre(K[0], K[1], 5.6, 9.5, 10.5, -1.6, 1.6)
        for i, (w, k1, k2) in enumerate(((5, 9, 8), (4.4, 8, 7), (3.8, 7, 5.6))):
            u = lambda p, q, t: (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t); s += roehre(u(K[i + 1], K[i + 2], .08), K[i + 2], w, k1, k2, -1.4, 1.5)
    K = U([(274, -22), (295, -40), (313, -56), (330, -69)])
    for i, (w, k1, k2) in enumerate(((6, 10, 10), (5.4, 9.5, 8.5), (4.6, 8, 6))): s += roehre(K[i], K[i + 1], w, k1, k2, -1.5, 1.6)
    # Sehnen und Muskeln: oben am Schulterende, unten an Speiche (Beuger) und Ellbogenspitze (Strecker)
    T = U([(60, -11) if bf == 'kurz' else (44, -9)])[0]; sehne = lambda P, b, e=(1, 1): form(glied(P, b, e), SEHNE, SEHNE_D, -2.5, -2, 2.2)
    s += sehne(O([(-18, 226), (-20, 246), (-17, 262)]), [12, 12, 12]) + sehne(O([(16, 218), (17, 240), (13, 262)]), [10, 10, 12])
    e = B[-1]; s += sehne(O([(e[0] - 1, e[1] + 14), (e[0] - 2, e[1] + 2)]) + [T], [12, 11, 11]) if bf == 'kurz' else sehne(O([(e[0] - 6, e[1] + 14), (e[0] - 5, e[1] - 4)]) + [T], [13, 11, 10])
    e = S[-1]; s += sehne(O([(-e[0] + 7, e[1] + 16), (-e[0] + 5, e[1] - 6)]) + U([(-24, 2)]), [15, 14, 15])
    inn = lambda P, k: [(k * (13 + (x - 13) * (0, .12, .42, .8)[max(0, i - len(P) + 4)]), v + (0, 4, 4, 0)[max(0, i - len(P) + 4)]) for i, (x, v) in enumerate(P)]
    s += muskel(O(inn(B, 1)), O(B), *beuger, n=5 if bf == 'kurz' else 3, saat=2, lw=1.5)
    s += muskel(O([(-x, v) for x, v in S]), O(inn(S, -1)), *strecker, n=5 if sf == 'kurz' else 2, dx=-5, saat=5, lw=1.5)
    return s
rot, ruhe, normal = (ROT, ROT_D, ROT_L), (RUHE, RUHE_D, RUHE_L), (MUSK, MUSK_D, MUSK_L)
def pfeil(d, spitze):
    return strich(d, 13, '#0f8a4b', 'style="stroke-linecap:butt"') + f'<path d="{spitze}" fill="#0f8a4b"/>'
ablegen('arm1', 640, 420, arm((148, 318), -39, rot, ruhe, 'kurz', 'lang') + pfeil('M524 362A345 345 0 0 0 491 175', 'M478 146L509 169L477 184Z'))
ablegen('arm2', 620, 500, arm((122, 291), 23, ruhe, rot, 'lang', 'kurz') + pfeil('M445 139A350 350 0 0 1 474 305', 'M473 334L458 300L491 301Z'))
ablegen('arm_b', 820, 420, arm((345, 322), -36, normal, normal, 'kurz', 'lang') + zeiger([(386, 170), (140, 170)]) + zeiger([(320, 256), (140, 256)]))
