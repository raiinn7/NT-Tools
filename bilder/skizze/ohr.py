"""Kapitel 3: Aufbau des Ohrs. Aufruf: python3 ohr.py ziel/ohr.svg (schreibt auch ohr_l.svg)"""
import sys, random; from skizze import *
random.seed(8); s = ''
def zug(*P):
    d = 'M%s %s' % P[0] + 'L' + 'L'.join('%s %s' % p for p in P[1:])
    return strich(d, 5.2, '#fff') + strich(d, 2.2) + f'<circle cx="{P[0][0]}" cy="{P[0][1]}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>'
def text(x, y, t, anker): return f'<text x="{x}" y="{y}" font-size="21" text-anchor="{anker}" fill="{INK}" font-weight="600" paint-order="stroke" stroke="#fff" stroke-width="5" stroke-linejoin="round">{t}</text>'
def innen(p, P):
    r = False
    for (x, y), (u, v) in zip(P, P[1:] + P[:1]):
        if (y > p[1]) != (v > p[1]) and p[0] < (u - x) * (p[1] - y) / (v - y) + x: r = not r
    return r
def blase(x, y, r, n=7, z=.28, flach=1):
    a0 = random.random() * 6
    return [(x + math.cos(a0 + i * 6.283 / n) * r * random.uniform(1 - z, 1 + z), y + math.sin(a0 + i * 6.283 / n) * r * flach * random.uniform(1 - z, 1 + z)) for i in range(n)]
def streuen(P, r, abstand, rand):
    """Mittelpunkte gleichmässig in der Fläche P verteilen"""
    xs, ys = zip(*P); out = []
    for _ in range(9000):
        p = (random.uniform(min(xs), max(xs)), random.uniform(min(ys), max(ys)))
        if all(innen((p[0] + math.cos(a) * rand, p[1] + math.sin(a) * rand), P) for a in (0, .8, 1.6, 2.4, 3.1, 3.9, 4.7, 5.5)) and all(math.dist(p, q) > abstand for q in out): out.append(p)
    return out
def poren(P, abstand=20, rand=11):
    return ''.join(f'<path d="{kurve(blase(x, y, random.uniform(4, 9.5), 6, .38, .8))}" fill="{random.choice(["#c9a98a", "#d6bc9f", "#bd9a7a"])}"/>' for x, y in streuen(P, 0, abstand, rand))
def fett(P, d):
    """Fettgewebe: helle Läppchen auf dunklerem Gelb"""
    i = 'f%d' % P[0][1]
    return f'<path d="{d}" fill="#efc860"/><clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">' + ''.join(f'<path d="{kurve(blase(x, y, 17, 6, .16), sp=.3)}" fill="#fbe59b"/>' for x, y in streuen(P, 0, 30.5, 1)) + f'</g><path d="{d}" fill="none" stroke="{INK}" stroke-width="2"/>'
KN, KD = '#f8efdd', '#e6d5b6'
# --- Knochen oben (umgibt Paukenhöhle und Innenohr) und unten ---
ob = [(508, 14), (574, 14), (594, 64), (640, 98), (710, 112), (790, 104), (870, 88), (950, 88), (1003, 102)]
d_ob = kurve(ob, False) + 'L1003 548L820 470L648 292' + 'C606 270 566 226 544 180C520 130 508 70 508 14Z'
s += form(d_ob, KN, KD, 0, -7, 2.4)
s += poren([(516, 18), (570, 18), (590, 70), (640, 106), (710, 120), (790, 112), (880, 97), (990, 104), (990, 128), (960, 140), (880, 138), (800, 170), (740, 172), (690, 182), (656, 206), (640, 270), (600, 250), (560, 196), (530, 130)])
unt = [(560, 412), (640, 404), (700, 416), (760, 446), (830, 500), (910, 570), (975, 618), (930, 606), (860, 570), (790, 546), (720, 540), (650, 512), (600, 470)]
s += form(kurve(unt), KN, KD, 0, -6, 2.4) + poren(unt, 19, 10)
# --- Kopfhaut mit Fettgewebe ---
fo = 'M444 14C438 80 424 140 400 184C386 214 392 252 414 272C444 292 500 294 560 292C600 290 630 288 648 286C606 266 566 222 544 178C518 128 506 70 504 14Z'
s += f'<path d="M432 14C424 80 410 134 386 180C372 212 376 254 398 282C420 330 500 334 560 330L664 310L650 280L504 14Z" fill="#fbdcc4" stroke="{INK}" stroke-width="2.6"/>'
s += fett([(446, 16), (502, 16), (518, 110), (560, 205), (630, 282), (560, 290), (450, 288), (404, 262), (394, 215), (420, 160), (436, 90)], fo)
fu = 'M412 420C440 408 520 408 598 404C560 440 520 480 500 530C488 566 484 600 484 628L404 628C402 580 388 540 384 498C380 460 392 432 412 420Z'
s += f'<path d="M392 628C390 580 374 540 370 498C366 456 380 422 404 404C440 392 540 392 640 384L690 402L598 406L484 628Z" fill="#fbdcc4" stroke="{INK}" stroke-width="2.6"/>'
s += fett([(410, 424), (440, 410), (592, 406), (520, 485), (490, 560), (482, 626), (406, 626), (394, 545), (384, 495), (390, 445)], fu)
# weisser Rand, wo das Gewebe weitergeht
s += '<path d="M425 0H1010V13H425ZM380 629H500V640H380Z" fill="#fff"/>' + strich('M432 14L571 14', 2.6)
# --- Paukenhöhle mit Ohrtrompete ---
PH, PD = '#e788b4', '#c65a90'
hoehle = 'M652 286C644 246 660 208 700 194C740 182 790 190 816 224C836 250 842 300 838 344C834 380 844 410 872 432C914 464 958 510 1003 540C1010 560 1010 586 1003 604C940 566 880 512 832 478C790 448 742 436 692 406C684 366 668 322 652 286Z'
s += form(hoehle, PD, PH, 10, 16, 2.8, strich('M846 442C890 474 940 526 1003 566', 2) + '<path d="M714 226C756 214 794 236 806 282C812 316 800 352 778 372C808 330 800 250 714 226Z" fill="#d977a6"/>')
# --- Ohrmuschel ---
om = kurve([(396, 184), (376, 138), (342, 98), (302, 74), (264, 74), (234, 98), (217, 146), (211, 212), (215, 290), (227, 370), (246, 442), (270, 506), (302, 546), (338, 552), (368, 528), (378, 494), (376, 440), (384, 330), (384, 230)])
s += form(om, '#fdeadb', '#f3cdb0', -9, -8, 3,
  '<path d="M362 178C346 134 312 108 280 112C250 118 240 156 240 206C240 262 250 318 262 356C262 300 262 240 272 190C282 152 324 150 362 178Z" fill="#f6d5bb"/>'
  + strich('M366 186C348 138 314 110 282 112C250 116 240 156 240 206C240 268 254 336 274 388C282 410 288 430 286 448', 2.4)
  + strich('M352 196C326 160 296 158 284 186C270 222 270 270 278 316', 2.2) + strich('M350 222C330 204 310 208 300 228', 1.8, '#b98768')
  + strich('M264 440C274 480 292 512 318 524', 1.8, '#b98768'))
# --- Gehörgang mit Ohrmulde ---
gang = 'M648 290C600 302 540 310 480 306C440 304 408 298 392 276C376 252 344 238 318 250C292 264 282 300 284 336C286 368 300 388 318 398C330 406 330 424 336 440C340 452 352 452 356 440C362 422 380 408 410 402C460 394 540 400 600 390C634 386 664 392 692 404Z'
s += form(gang, '#f7c396', '#e59c67', 5, 15, 2.8, '<path d="M318 262C300 282 298 326 308 358C316 380 330 390 340 392C322 360 318 306 332 270Z" fill="#e59c67"/>')
# --- Trommelfell ---
s += '<g transform="translate(670 346) rotate(-19)">' + form('M0 -64C20 -40 24 34 2 65C-22 40 -30 -34 0 -64Z', '#f6aeb4', '#dc7683', -5, 0, 2.6, ''.join(strich(f'M4 -4L{x} {y}', 1.4, '#a8404f') for x, y in ((-14, -40), (-20, -18), (-22, 6), (-18, 28), (-10, 48), (2, 58), (10, 40)))) + '</g>'
# --- Gehörknöchelchen: Steigbügel, Hammer, Amboss ---
s += strich('M784 316C798 300 816 298 834 302M784 318C798 332 814 334 834 330', 12) + strich('M784 316C798 300 816 298 834 302M784 318C798 332 814 334 834 330', 7.4, '#f0a04c')
s += form('M829 292C836 290 840 294 841 304L841 328C840 338 836 342 829 340C826 324 826 308 829 292Z', '#f0a04c', '#cf7a2a', -2, -2, 2.2)
s += form('M708 214C722 216 728 230 722 244C716 254 710 260 706 272C700 296 692 322 684 344C680 352 672 350 672 342C674 316 682 288 688 264C690 254 684 246 684 234C686 220 696 212 708 214Z', '#fbe06a', '#dfb53a', -4, -3, 2.5)
s += form('M722 240C734 232 746 236 756 240C768 242 778 238 786 236C792 238 792 246 786 249C774 254 766 258 764 266C764 282 772 298 782 308C788 314 784 324 776 322C764 318 752 300 746 284C738 276 726 274 721 264C716 256 716 246 722 240Z', '#9ccdec', '#649fcb', -4, -3, 2.5)
# --- Hörnerv ---
s += form('M944 306C958 288 974 262 980 236C985 226 992 219 1001 214L1003 250C998 262 994 278 986 306C978 324 958 330 944 306Z', '#fbe08a', '#e3b545', -5, -4, 2.4, ''.join(strich(d, 1.5, '#a87a1c') for d in ('M960 312C976 286 982 256 1000 230', 'M972 314C984 290 990 266 1001 244')))
# --- Hörschnecke ---
GR, GD = '#8fd08c', '#57a35e'
s += form('M840 306C856 302 876 306 892 318L896 380C876 384 858 380 846 368C840 350 838 326 840 306Z', GR, GD, -5, -6, 2.6)
sn = kurve([(872, 318), (900, 292), (938, 285), (974, 300), (995, 334), (994, 374), (972, 404), (936, 416), (900, 406), (874, 378), (866, 344)])
spi = []
for i in range(0, 58):
    a = math.radians(196 + i * 15); r = 66 - 1.06 * i; spi.append((931 + math.cos(a) * r * .97, 351 + math.sin(a) * r))
def ring(ab, bis, vers): return kurve([(931 + (x - 931) * 1 , y) for x, y in spi[ab:bis]], False)
s += form(sn, GR, GD, -7, -8, 2.8, strich(ring(3, 56, 0), 9, GD, 'transform="translate(3 4)"') + strich(ring(1, 56, 0), 2.6))
# --- Gleichgewichtsorgan ---
LH, LD = '#c3b0ea', '#947dc9'
s += rohr([(884, 288), (906, 244), (922, 196), (944, 172), (962, 186), (956, 222), (926, 262), (896, 292)], 16, LH, LD, 2.5)
s += rohr([(858, 290), (836, 248), (824, 200), (832, 166), (854, 158), (870, 176), (874, 208), (874, 250), (874, 290)], 16, LH, LD, 2.5)
s += rohr([(858, 296), (834, 284), (828, 260), (850, 246), (878, 254), (888, 288)], 15, LH, LD, 2.5)
s += form(kurve([(846, 284), (862, 274), (888, 274), (904, 286), (902, 304), (886, 314), (862, 314), (846, 304)]), LH, LD, -5, -6, 2.6)
# --- Linien wie bisher ---
L = [((256, 190), (224, 90), (204, 90)), ((480, 350), (226, 330), (204, 330)), ((667, 376), (520, 590), (204, 590)), ((872, 196), (990, 60), (1018, 60)), ((985, 265), (998, 230), (1018, 230)), ((950, 372), (996, 350), (1018, 350)), ((733, 262), (860, 470), (1018, 470))]
s += ''.join(zug(*p) for p in L)
t = ''.join(text(198, y + 7, n, 'end') for y, n in ((90, 'Ohrmuschel'), (330, 'Gehörgang'), (590, 'Trommelfell'))) + ''.join(text(1024, y + 7, n, 'start') for y, n in ((60, 'Gleichgewichtsorgan'), (230, 'Hörnerv'), (350, 'Hörschnecke'), (470, 'Gehörknöchelchen')))
open(sys.argv[1], 'w').write(svg(1250, 640, s)); open(sys.argv[1].replace('.svg', '_l.svg'), 'w').write(svg(1250, 640, s + t))
