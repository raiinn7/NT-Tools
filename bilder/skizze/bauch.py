import sys; from teile_profil import *
def person(ein):
    """Bauchatmung: Zwerchfell und Bauch bewegen sich, der Brustkorb bleibt gleich"""
    bauch = [(200, 826), (206, 800), (232, 758), (252, 710), (260, 662), (256, 614), (244, 568)] if ein else [(200, 826), (202, 796), (212, 750), (218, 700), (219, 650), (220, 604), (226, 560)]
    s = umriss(bauch + [(238, 520), (242, 470), (238, 420), (224, 372), (206, 334)])
    zw = [(105, 560), (118, 534), (148, 517), (180, 515), (208, 522), (230, 536)] if ein else [(105, 536), (112, 496), (136, 468), (160, 466), (180, 477), (206, 503), (228, 528)]
    # Bauchraum
    vorn = [(243, 580), (249, 620), (251, 662), (243, 706), (224, 748)] if ein else [(219, 566), (212, 606), (210, 652), (209, 700), (203, 744)]
    s += form(kurve(zw + vorn + [(190, 776), (150, 782), (114, 766), (100, 740), (110, 706), (128, 672), (131, 636), (130, 598), (118, 572)]), '#f8cfb9', '#e5a98c', -8, -6, 2.5)
    # Lunge mit angedeuteten Rippen
    lunge = kurve([(150, 326), (128, 338), (114, 368), (106, 412), (104, 460), (106, 510)] + zw[:1] + zw[1:] + [(230, 500), (228, 460), (218, 412), (200, 370), (176, 336)])
    rippen = ''.join(strich(kurve([(98, y), (124, y + 4), (164, y + 22), (204, y + 48), (236, y + 66)], False), b, c) for y in range(326, 524, 24) for b, c in ((8.5, '#8dbbd8'), (5.5, '#cfe7f6')))
    s += atemwege() + form(lunge, BL, BD, -8, -6, 2.6, rippen)
    s += wirbelsaeule()
    d = kurve(zw, False); s += strich(d, 13) + strich(d, 8.4, '#c8433f')
    return s
s = blatt(person(True), person(False))
s += pfeil((132, 562), (132, 628), ROT) + pfeil((908, 628), (908, 562), ROT) + pfeil((238, 700), (304, 700), ROT) + pfeil((752, 700), (816, 700), ROT)
for P in (((170, 400), (410, 330), (432, 330)), ((880, 400), (630, 330), (608, 330)), ((180, 516), (410, 480), (432, 480)), ((860, 478), (630, 480), (608, 480)), ((170, 640), (410, 620), (432, 620)), ((880, 640), (630, 620), (608, 620))): s += zeiger(*P)
s += text(520, 338, 'Lunge') + text(520, 488, 'Zwerchfell') + text(520, 628, 'Bauchraum')
s += unten(('Zwerchfell zieht sich zusammen,', 'der Bauch wölbt sich nach aussen.'), ('Zwerchfell entspannt sich,', 'der Bauch wird flacher.'))
speichern(sys.argv[1], 1040, 920, s)
