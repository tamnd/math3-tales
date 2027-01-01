"""The pictures of S2 9.4: a pencil of 15 m, a door of 2 cm and a cat of 40 m.

The numbers are measured well. With the right unit they are 15 cm, 2 m and 40 cm. A finger is about 1 cm wide, Oliver's hand is 15 cm, and a giant step is about 1 m.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from building import BOARD_EDGE, CREAM, DARK, INK, RED, SPAN, board, finger, long_cat, pencil, ruler, site, span, spoon
from lane import cottage, guest, height, lane, willow
from sheet import Sheet, both

SIGNS = dict(pencil=(15, 'm'), door=(2, 'cm'), cat=(40, 'm'))
RIGHT = dict(pencil=(15, 'cm'), door=(2, 'm'), cat=(40, 'cm'))
assert all(SIGNS[a][0] == RIGHT[a][0] and SIGNS[a][1] != RIGHT[a][1] for a in SIGNS)
CAT, STRETCHED = 40, 52
assert SPAN['oliver'] == 15 and 2 * SPAN['oliver'] < CAT < 3 * SPAN['oliver']
PEN = '#e08a2c'                                          # the pencil of 9.2 is blue and 6 cm long, and this one is another

TEXT = {
    'en': dict(outside='Professor Abel stands before the new house. Beside the door hangs a sign with a cat and 40 m', long='A house, and a cat so long that his head looks out at one side and his tail at the other', signs='Three signs: a pencil 15 m, a door 2 cm, a cat 40 m', body='A finger on a ruler, a spread hand, and a giant step between two feet',
               pencil='A pencil that is as long as the way from the door of the house to the willow. Fifteen steps lie beside it, and William stands at the end', beetle='A door that is as high as two fingers are wide, and a beetle before it', cat='The cat, and beside him a finger, a spread hand and a big step, all drawn to the same scale', evening='The cat lies stretched on a bench, and he is longer than the line under his sign', home='A spoon, a cup, a book, a door and a table, and two empty boxes beside each of them'),
    'vi': dict(outside='Giáo sư Abel đứng trước ngôi nhà mới. Cạnh cửa treo một tấm biển vẽ con mèo và ghi 40 m', long='Ngôi nhà và con mèo dài đến nỗi đầu thò ra một bên, đuôi thò ra bên kia', signs='Ba tấm biển: bút chì 15 m, cửa 2 cm, mèo 40 m', body='Ngón tay trên thước, gang tay xòe, và một bước thật dài giữa hai bàn chân',
               pencil='Cây bút chì dài bằng quãng đường từ cửa nhà đến cây liễu. Cạnh bút có mười lăm bước chân, bác William đứng ở cuối', beetle='Cánh cửa chỉ cao bằng bề ngang hai ngón tay, trước cửa có con bọ rùa', cat='Con mèo, cạnh đó là một ngón tay, một gang tay và một bước dài, vẽ cùng một tỉ lệ', evening='Con mèo duỗi dài trên ghế, dài hơn cả vạch dưới tấm biển', home='Cái thìa, cái cốc, quyển sách, cánh cửa và cái bàn, cạnh mỗi thứ có hai ô trống'),
}


def door(x, y, h):
    """A door; (x, y) is the middle of its base."""
    w = h * .5
    return f'<g stroke="{INK}" stroke-width="2.4"><rect x="{x - w / 2:.1f}" y="{y - h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#b98a50"/><rect x="{x - w * .3:.1f}" y="{y - h * .86:.1f}" width="{w * .6:.1f}" height="{h * .32:.1f}" fill="#d2a468"/><rect x="{x - w * .3:.1f}" y="{y - h * .42:.1f}" width="{w * .6:.1f}" height="{h * .32:.1f}" fill="#d2a468"/></g><circle cx="{x + w * .36:.1f}" cy="{y - h * .48:.1f}" r="{max(2.4, h * .03):.1f}" fill="{INK}"/>'


def label(s, x, y, kind, value, k=1.0):
    """One of Oliver's signs, 190 x 84 times k, with a drawing instead of a name. (x, y) is its middle."""
    s.path(f'M{x - 60 * k} {y - 42 * k} L{x} {y - 66 * k} L{x + 60 * k} {y - 42 * k}', stroke=DARK, width=2.4, opacity=0)
    s.rect(x - 95 * k, y - 42 * k, 190 * k, 84 * k, CREAM, INK, 2.6, r=6)
    if kind == 'pencil':
        pencil(s, x - 82 * k, x - 14 * k, y, 15 * k, PEN)
    elif kind == 'door':
        s.add(door(x - 50 * k, y + 32 * k, 64 * k))
    else:
        s.add(long_cat(x - 70 * k, y + 20 * k, 56 * k, .8 * k))
    s.text(x + 40 * k, y + 12 * k, f'{value[0]} {value[1]}', size=(34 if value[1] == 'm' else 30) * k, bold=True)


def beetle(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"><path d="M-20 -6 L-26 2 M-2 -5 V3 M16 -6 L22 2 M34 -26 Q42 -40 50 -38 M30 -28 Q34 -44 42 -46" fill="none"/><circle cx="31" cy="-16" r="12" fill="{INK}"/>'
            f'<path d="M-34 -5 C-34 -44 24 -44 26 -5 Z" fill="{RED}"/><g fill="{INK}" stroke="none"><circle cx="-16" cy="-20" r="5"/><circle cx="2" cy="-26" r="5"/><circle cx="12" cy="-13" r="5"/></g><circle cx="35" cy="-19" r="2.6" fill="#fff" stroke="none"/></g>')


def draw(lang, t, num):
    s = Sheet(700, 380)                                                          # 1: he stays outside
    lane(s, 170, houses=False)
    s.add(willow(650, 190, .9), cottage(200, 330, 2))
    s.path('M434 346 V172', stroke=BOARD_EDGE, width=11, opacity=0, extra='stroke-linecap="round"')
    label(s, 434, 240, 'cat', SIGNS['cat'], .84)
    s.add(kit.person('abel', 596, 356, 1.6, -1, 20))
    s.save('01', lang, t['outside'])

    s = Sheet(700, 300)                                                          # 2: a cat of forty metres
    lane(s, 130, houses=False)
    s.add(long_cat(46, 272, 610, 1.9), cottage(340, 262, 1.7))
    s.save('02', lang, t['long'])

    s = Sheet(700, 200)                                                          # 3: the three signs
    s.rect(0, 0, 700, 200, '#f1e3c6')
    for x, kind in ((126, 'pencil'), (350, 'door'), (574, 'cat')):
        label(s, x, 116, kind, SIGNS[kind])
    s.save('03', lang, t['signs'])

    s = Sheet(700, 330)                                                          # 4: finger, hand, giant step
    s.rect(0, 0, 700, 330, '#fffdf7')
    for a, b in ((4, 204), (212, 424), (432, 696)):                             # three pictures, because each has its own size
        s.rect(a, 4, b - a, 322, '#f3e4c8', '#d8bd88', 2.4, r=8)
    at = ruler(s, 52, 190, 34, 0, 3, h=54, size=20, zero=20)
    s.add(finger((at(1) + at(2)) / 2, 182, 2, 0))
    s.add(span(258, 86, 120, 'oliver'))
    s.line(258, 250, 378, 250, INK, 4)
    for x in (258, 378):
        s.line(x, 238, x, 262, INK, 4)
    s.line(464, 250, 662, 250, INK, 4)
    for x in (464, 662):
        s.line(x, 238, x, 262, INK, 4)
    for x in (442, 640):
        s.add(f'<g transform="translate({x} 226)" stroke="{INK}" stroke-width="2.4"><path d="M0 0 V-22 Q0 -30 8 -30 H20 L24 -14 Q44 -12 46 0 Z" fill="#8a5a2b"/><path d="M4 -30 V-52 H20 V-30" fill="#4a4a55"/></g>')
    s.path('M466 156 C500 70 608 70 642 142', stroke=RED, width=5, opacity=0, extra='stroke-linecap="round" stroke-dasharray="3 12"')
    s.poly([(654, 166), (634, 148), (652, 138)], RED)
    for x, words in ((at(1.5), '1 cm'), (318, '15 cm'), (563, '1 m')):
        s.text(x, 302, words, size=30, bold=True)
    s.save('04', lang, t['body'])

    s = Sheet(700, 300)                                                          # 5: a pencil of fifteen metres
    lane(s, 130, houses=False)
    metre, steps = 35, SIGNS['pencil'][0]
    a = 96 - 30 * 1.2                                                            # the middle of the door, and there William begins
    s.add(cottage(96, 200, 1.2), willow(650, 206, 1.1))
    for i in range(steps):
        s.add(f'<ellipse cx="{a + i * metre + 4:.1f}" cy="{212 + 9 * (i % 2)}" rx="7" ry="3.6" fill="#8a6238"/>')
    s.add(guest('william', a + steps * metre, 222, 1.85 * metre / height('william'), -1, 30))
    pencil(s, a, a + steps * metre, 246, 30, PEN)
    for i in range(steps + 1):
        s.line(a + i * metre, 272, a + i * metre, 282 if i % 5 else 292, INK, 2.6)
    s.line(a, 272, a + steps * metre, 272, INK, 2.6)
    s.save('05', lang, t['pencil'])

    s = Sheet(700, 300)                                                          # 6: a door of two centimetres
    s.rect(0, 0, 700, 300, '#f1e3c6')
    s.rect(0, 236, 700, 64, '#dcc096')
    s.rect(0, 222, 700, 14, '#c99a5c', BOARD_EDGE, 2)
    unit = 62
    s.add(door(300, 252, 2 * unit))
    s.add(f'<path d="M590 {252 - 2 * unit} H700 V302 H606 Q586 276 600 252 H590 Z" fill="{kit.SKIN}"/>')
    for i in range(2):
        y = 252 - (i + 1) * unit
        s.add(f'<path d="M600 {y} H398 Q370 {y} 370 {y + unit / 2} Q370 {y + unit} 398 {y + unit} H600" fill="{kit.SKIN}" stroke="{INK}" stroke-width="3"/><path d="M384 {y + 20} q16 11 0 22" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    s.path(f'M600 {252 - 2 * unit} H702 M600 252 Q586 276 606 302', stroke=INK, width=3, opacity=0)
    s.add(beetle(150, 262, 1.5))
    s.save('06', lang, t['beetle'])

    s = Sheet(700, 360)                                                          # 7: the cat, and a finger, a hand and a big step of the same scale
    s.rect(0, 0, 700, 360, '#e9d2a4')
    unit = 6
    s.add(long_cat(60, 140, CAT * unit, 1.45))
    s.add(finger(394, 150, unit / 16), span(510, 54, SPAN['oliver'] * unit, 'oliver'))
    s.line(50, 320, 50 + 100 * unit, 320, INK, 4)
    for x in (50, 50 + 100 * unit):
        s.line(x, 308, x, 332, INK, 4)
    s.path('M56 290 C190 178 500 178 632 274', stroke=RED, width=5, opacity=0, extra='stroke-linecap="round" stroke-dasharray="3 12"')
    s.poly([(648, 294), (624, 282), (640, 266)], RED)
    s.save('07', lang, t['cat'])

    s = Sheet(700, 380)                                                          # 8: the evening
    site(s, 250, window=(196, 24, 110, 74))
    label(s, 430, 120, 'cat', RIGHT['cat'])
    unit = 4.6
    a = 340
    s.line(a, 186, a + CAT * unit, 186, INK, 4)
    for x in (a, a + CAT * unit):
        s.line(x, 176, x, 196, INK, 4)
    for x in (320, 618):
        s.rect(x, 300, 14, 52, '#b98a50', BOARD_EDGE, 2.2)
    board(s, 300, 286, 350, 16, grain=False)
    s.add(long_cat(a, 286, STRETCHED * unit, 1.5, awake=False))
    s.add(kit.person('abel', 100, 352, 1.6, 1, 30), kit.person('oliver', 214, 352, 1.6, 1, 10))
    s.save('08', lang, t['evening'])

    s = Sheet(700, 420)                                                          # 9: at home
    s.rect(0, 0, 700, 420, '#f3e4c8')
    for i in range(5):
        y = 50 + 80 * i
        for x in (330, 510):
            s.rect(x, y - 30, 150, 60, CREAM, INK, 2.4, r=5)
        if i < 4:
            s.line(30, y + 40, 680, y + 40, '#d8bd88', 2)
    s.add(spoon(70, 220, 50, 1))
    s.add(f'<path d="M116 104 H170 L164 156 H122 Z M168 114 q24 2 18 18 q-4 12 -20 12" fill="#8fb0c9" stroke="{INK}" stroke-width="2.6"/>')
    s.add(f'<path d="M96 186 H196 V236 H96 Z" fill="{RED}" stroke="{INK}" stroke-width="2.6"/><path d="M96 228 H190 M108 186 V228" stroke="#fff" stroke-width="3"/>')
    s.add(door(146, 324, 68))
    board(s, 70, 344, 152, 10, grain=False)
    for x in (80, 202):
        s.rect(x, 354, 10, 46, '#b98a50', BOARD_EDGE, 2)
    s.save('09', lang, t['home'])

both(draw, TEXT)
