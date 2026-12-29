"""Kapitel 1: aufgeklappter Bohnensamen. Aufruf: python3 samen.py ziel.svg"""
import sys; from skizze import *
HAUT, HAUT_D, KB, KB_D, MULDE = '#b9603f', '#8f4329', '#fdf3da', '#f3dfb0', '#ecd092'
s = ''
def zug(*P):
    d = 'M%s %s' % P[0] + 'L' + 'L'.join('%s %s' % p for p in P[1:])
    return strich(d, 5.2, '#fff') + strich(d, 2.2) + f'<circle cx="{P[0][0]}" cy="{P[0][1]}" r="4.5" fill="{INK}" stroke="#fff" stroke-width="1.5"/>'
# Umriss der rechten Hälfte, links die Einbuchtung mit dem Nabel
B = [(338, 32), (374, 44), (400, 78), (414, 126), (417, 184), (409, 242), (390, 292), (358, 327), (322, 336), (288, 322), (266, 288), (258, 248), (264, 216), (274, 192), (270, 170), (257, 142), (255, 104), (270, 66), (300, 40)]
sp = lambda P: [(504 - x, y) for x, y in P]
mitte = lambda P, k: [(338 + (x - 338) * k + (2 if x < 300 else -1), 184 + (y - 184) * k) for x, y in P]
# --- rechte Hälfte: Samenhaut (Rückseite sichtbar), Schnittfläche des Keimblatts ---
aussen = 'M340 32C384 30 418 60 434 110C446 160 444 220 430 262C412 312 378 338 328 336L320 184Z'
s += form(aussen, HAUT, HAUT_D, -9, -6, 2.8)
s += ''.join(strich(d, 1.6, '#e0997a') for d in ('M410 72C424 104 430 150 429 196', 'M424 230C418 262 406 288 390 308'))
def haelfte(P, innen):
    d = kurve(P); i = kurve(mitte(P, .945) if P is B else sp(mitte(B, .945)))
    return f'<path d="{d}" fill="{HAUT}" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round"/>' + form(i, KB, KB_D, -7, -8, 1.8, innen)
s += haelfte(B, f'<path d="M262 250C280 262 284 286 304 288C322 290 330 276 346 284C364 292 380 270 420 210L420 340L250 340Z" fill="{KB_D}"/>'
  + f'<path d="M352 96C378 100 398 118 402 150C404 170 398 176 392 164C386 142 374 132 360 128Z" fill="{KB_D}"/>')
# Mulde, in der die kleine Pflanze liegt
s += f'<path d="{kurve([(330, 92), (306, 96), (286, 116), (279, 146), (282, 184), (288, 224), (302, 242), (318, 236), (324, 208), (322, 172), (326, 142), (340, 122)])}" fill="{MULDE}"/>'
# --- kleine Pflanze: Blätter mit Adern, dann Keimwurzel mit Stängel ---
GH, GD, ADER = '#a9d25c', '#7fae3c', '#4f7a26'
s += form('M328 108C340 94 362 94 374 108C384 112 392 118 397 126C384 134 362 134 346 126C338 122 332 116 328 108Z', GH, GD, -3, -5, 2.4, strich('M332 109C352 110 374 116 394 126M352 111L360 102M364 114L374 109M354 112L356 124M368 116L368 128', 1.4, ADER))
s += form('M326 108C346 112 366 130 376 152C384 172 386 192 382 210C362 206 344 190 334 170C324 150 320 126 326 108Z', GH, GD, -6, -4, 2.4, strich('M328 112C344 138 364 172 381 208', 1.8, ADER) + strich('M338 128L354 126M348 144L368 143M358 162L377 163M367 180L382 184M340 131L333 148M350 148L342 170M360 166L354 188M369 182L366 200', 1.4, ADER))
s += form('M332 104C326 98 314 98 304 106C290 118 284 138 284 162C284 188 288 214 298 230C304 238 314 236 316 226C320 208 316 188 314 168C312 148 314 130 324 122C332 118 338 112 332 104Z', '#fbe6a0', '#e8c566', -6, -3, 2.4, strich('M296 142C292 160 294 180 298 196M298 220C302 216 308 216 313 219', 1.4, '#b28a35'))
# --- linke Hälfte: Abdruck der Pflanze im Keimblatt ---
L = sp(B); m = lambda d: f'<g transform="translate(504 0) scale(-1 1)">{d}</g>'
s += haelfte(L, m(f'<path d="M262 250C280 262 284 286 304 288C322 290 330 276 346 284C364 292 380 270 420 210L420 340L250 340Z" fill="{KB_D}"/>'
  + f'<path d="M328 100C346 90 376 96 397 126C388 136 376 138 366 136C380 160 386 190 382 210C356 204 334 176 328 146C320 158 318 190 318 222C312 240 300 238 295 224C284 192 280 140 298 112C308 100 320 96 328 100Z" fill="{MULDE}"/>'
  + f'<path d="M334 122C350 130 366 150 374 184C356 172 342 150 334 122ZM300 128C292 150 292 184 300 212C304 184 302 152 310 124Z" fill="#f8e6b8"/>'
  + strich('M328 146C320 158 318 190 318 222M366 136C380 160 386 190 382 210C370 207 360 201 352 192M397 126C388 136 376 138 366 136', 1.7, '#b78d49')))
# --- Linien wie bisher ---
s += zug((431, 130), (520, 72), (560, 72)) + zug((400, 200), (560, 176)) + zug((300, 184), (360, 280), (560, 280))
open(sys.argv[1], 'w').write(svg(820, 370, s))
