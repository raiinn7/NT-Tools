import sys; from teile_lunge import *
s = ''; L = Lage(812, 150)
def schild(x, y, t, farbe, b):
    return f'<rect x="{x}" y="{y}" width="{b}" height="44" rx="7" fill="{farbe}" stroke="#fff" stroke-width="2.5"/><text x="{x + b / 2}" y="{y + 31}" font-size="25" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>'
name = lambda x, y, t, g: f'<text x="{x}" y="{y}" font-size="{g}" text-anchor="middle" fill="{INK}" font-weight="700">{t}</text>'
V, O = '#35689b', '#b3372f'
# --- Ballon mit Knoten und Schnur ---
s += strich('M196 398C176 430 214 462 204 500C196 530 188 536 206 566', 2.6)
s += form('M187 372L170 396C180 402 214 402 224 394L205 372Z', '#f0a044', '#cf7a22', -5, -3, 2.6, strich('M196 376L194 396M190 378L182 394M202 378L212 392', 1.5))
s += form('M196 376C130 372 46 290 46 190C46 104 108 42 188 42C270 42 334 106 334 192C334 290 262 372 196 376Z', '#f5ad52', '#dc8630', -16, -12, 3)
s += schild(18, 132, '6 Liter', V, 136) + schild(50, 234, '0.16 m²', O, 136)
# --- Legende ---
s += schild(352, 56, 'Volumen', V, 236) + f'<rect x="352" y="112" width="236" height="76" rx="7" fill="{O}" stroke="#fff" stroke-width="2.5"/>' + ''.join(f'<text x="470" y="{y}" font-size="25" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>' for y, t in ((143, 'Oberfläche'), (173, '(innen)')))
# --- Lunge: links aufgeschnitten mit Bläschen an jedem Zweig, rechts geschlossen ---
offen, aeste, trauben = lunge_offen(L, blase=1.12)
s += offen
lb = kurve(L.P([(0, 88), (18, 110), (44, 124), (76, 128)]), False); s += strich(lb, 20) + strich(lb, 15.4, LUFT) + lunge_zu(L)
rechts_ = kurve(L.P([(0, 88), (20, 111), (28, 116)]), False); luft = [(814, 62), (813, 150), (812, 246)]
s += strich(rechts_, 20) + strich(kurve(luft, False), 39) + baum(aeste, trauben) + strich(rechts_, 15.4, LUFT) + strich(kurve(luft, False), 34, LUFT) + strich('M825 62L824 232', 9, '#b5d6ea')
s += ''.join(strich(f'M{f(x - 17)} {f(y)}Q{f(x)} {f(y + 7)} {f(x + 17)} {f(y)}', 2, '#3f7596') for x, y, a in entlang(luft, 14)[1:-2])
s += f'<ellipse cx="814" cy="50" rx="18.2" ry="7" fill="#8dbbd8" stroke="{INK}" stroke-width="2.5"/>'
s += schild(896, 176, '6 Liter', V, 136) + schild(904, 292, '100 m²', O, 130)
# --- Lupe ---
s += strich('M617 414L574 410', 5, '#fff') + strich('M617 414L574 410', 2.4) + kreis(638, 416, 21, 'fill="none" stroke="#fff" stroke-width="6"') + kreis(638, 416, 21, f'fill="none" stroke="{INK}" stroke-width="2.6"')
s += f'<clipPath id="lupe"><circle cx="450" cy="400" r="124"/></clipPath><g clip-path="url(#lupe)"><circle cx="450" cy="400" r="126" fill="{BD}"/>'
s += blaeschen([(436, 312, 13), (548, 402, 13)])
s += bronchiole([(374, 352), (420, 348), (462, 336), (500, 322)], 22) + bronchiole([(462, 420), (480, 376), (496, 326), (514, 264)], 32)
s += strich('M478 331L497 324', 17, '#f2f9fd')
s += blaeschen(traube(364, 362, 16, 17, 36, 38, 1)) + blaeschen(traube(442, 446, 30, 18.5, 66, 48, .4)) + '</g>'
s += kreis(450, 400, 125, f'fill="none" stroke="{INK}" stroke-width="3.4"')
s = f'<text x="24" y="52" font-size="42" fill="{INK}" font-weight="800">Prinzip der Oberflächenvergrösserung</text><g transform="translate(0 72)">{s}</g>'
speichern(sys.argv[1], 1040, 652, s)
