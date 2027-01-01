"""The pictures of the workshop of S2 chapter 9: the box of broken rulers, the string with knots, the puzzles and the notebook."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from building import BOARD_EDGE, CREAM, INK, RED, SPAN, STRING, board, finger, long_cat, pencil, ruler, site, span, spoon, string, trestle
from lane import RED as ROOF
from lane import cottage, guest, lane, money
from sheet import Sheet, both

RIBBONS = (('#c8321e', 0, 7), ('#3f78b5', 5, 11), ('#5f8f3e', 3, 12))
LENGTHS = [b - a for _, a, b in RIBBONS]
assert LENGTHS == [7, 6, 9]
THINGS = ((17, 'spoon'), (2, 'door'), (11, 'bus'), (1, 'finger'))
SHELF_GAP, PLANK = 100, 76
assert SHELF_GAP - PLANK == SPAN['william'] > SPAN['oliver']
POLE, MUD, WATER = 150, 30, 45
assert POLE - MUD - WATER == 75 and 131 - 118 == 13 and 136 - 118 == 18 and 320 > 230
KNOTS = 100 // 10 + 1
assert KNOTS == 11
PEN = '#5f8f3e'                                              # not blue and not orange: those pencils have other lengths in the tales

TEXT = {
    'en': dict(metres='2 m', box='William stands beside a box full of broken rulers, and the cat sleeps at the foot of the stairs', play='A pencil lies above a ruler whose beginning is broken off. The pencil begins at 4', game='Five things from the kitchen: a spoon, a cup, a box, a wooden spoon and a pot', knots='A red string with a knot after each ten centimetres lies beside a ruler',
               ribbons='Three ribbons lie above a ruler: a red one, a blue one and a green one', units='A spoon with the number 17, a door with the number 2, a bus with the number 11 and a finger with the number 1', shelf='A plank in a shelf does not reach the other side. Below are a small hand and a big hand', pole='A pole stands in the pond, and its lowest part is in the mud',
               notes='Five small pictures: two hands of different sizes, a broken ruler, a hole in a wall, a finger with a hand and a foot, and a plank', next='Edmund stands at the back door of his shop, under a sign with a key. Coins lie on a crate before him'),
    'vi': dict(metres='2 m', box='Bác William đứng cạnh cái hộp đầy thước gãy, con mèo ngủ dưới chân cầu thang', play='Cây bút chì nằm phía trên cây thước gãy mất khúc đầu. Đuôi bút ở số 4', game='Năm thứ trong bếp: cái thìa, cái cốc, cái hộp, cái thìa gỗ và cái nồi', knots='Sợi dây đỏ nằm cạnh cây thước, cứ mười xăng-ti-mét có một nút',
               ribbons='Ba dải ruy băng nằm phía trên cây thước: dải đỏ, dải xanh dương và dải xanh lá', units='Cái thìa ghi số 17, cánh cửa ghi số 2, xe buýt ghi số 11, ngón tay ghi số 1', shelf='Tấm ván trên kệ chưa tới vách bên kia. Bên dưới có một bàn tay nhỏ và một bàn tay to', pole='Cây cọc cắm trong ao, khúc dưới cùng nằm trong bùn',
               notes='Năm hình nhỏ: hai bàn tay to nhỏ khác nhau, cây thước gãy, cái lỗ trên tường, ngón tay cùng gang tay và bàn chân, tấm ván', next='Ông Edmund đứng ở cửa sau của tiệm, trên cửa có biển vẽ chìa khóa. Trước mặt ông là mấy đồng xu trên thùng gỗ'),
}


def measure(s, x, y1, y2, words, side=1, size=24, colour=INK, at=None):
    """A height from y1 to y2 at x, with the words beside it."""
    s.line(x, y1, x, y2, colour, 3)
    for y in (y1, y2):
        s.line(x - 9, y, x + 9, y, colour, 3)
    s.text(x + 18 * side, (at or (y1 + y2) / 2) + size * .36, words, colour, size=size, bold=True, at='start' if side > 0 else 'end')


def small_door(s, x, y, h):
    w = h * .48
    s.rect(x, y - h, w, h, '#b98a50', INK, 2.4)
    for a in (.1, .54):
        s.rect(x + w * .2, y - h * (1 - a), w * .6, h * .34, '#d2a468', INK, 2)
    s.add(f'<circle cx="{x + w * .88:.1f}" cy="{y - h * .46:.1f}" r="3" fill="{INK}"/>')


def bus(s, x, y):
    s.rect(x, y - 74, 176, 62, RED, INK, 2.6, r=10)
    for i in range(5):
        s.rect(x + 12 + i * 32, y - 62, 24, 22, '#dff0f4', INK, 2, r=3)
    for a in (40, 136):
        s.add(f'<circle cx="{x + a}" cy="{y - 11}" r="14" fill="{INK}"/><circle cx="{x + a}" cy="{y - 11}" r="5" fill="{CREAM}"/>')


def draw(lang, t, num):
    s = Sheet(700, 360)                                                          # 1: the box under the stairs
    site(s, 250)
    for i in range(6):
        s.rect(430 + 48 * i, 250 - 36 * (i + 1) + 36, 300, 36, '#d9b47c', BOARD_EDGE, 2.4)
    s.add(guest('william', 120, 344, 1.6, 1, -10))
    for x, y, a, b, turn in ((262, 176, 4, 9, 64), (300, 160, 1, 5, 98), (356, 168, 7, 13, 112), (378, 186, 2, 6, 88)):
        r = Sheet(700, 400)
        ruler(r, 0, -24, 22, a, b, h=48, left=True, right=True, size=17, start=a, numbers=False)
        s.add(f'<g transform="translate({x} {y}) rotate({turn})">{"".join(r.body)}</g>')
    board(s, 224, 240, 200, 104, grain=False)
    s.rect(224, 272, 200, 4, BOARD_EDGE)
    s.add(long_cat(566, 322, 40 * 1.6, 1, awake=False))
    s.save('01', lang, t['box'])

    s = Sheet(700, 240)                                                          # 2: the play, as it begins
    s.rect(0, 0, 700, 240, '#e9d2a4')
    at = ruler(s, 110, 128, 53, 3, 12, h=72, left=True, size=26, start=3, zero=24)
    pencil(s, at(4), at(11), 88, 32, PEN)
    s.save('02', lang, t['play'])

    s = Sheet(700, 290)                                                          # 3: five things from the kitchen
    s.rect(0, 0, 700, 290, '#f3e4c8')
    s.rect(0, 190, 700, 100, '#cfa673')
    s.add(spoon(40, 180, 246, 1.1))
    s.add(f'<path d="M214 122 H282 L275 206 H221 Z M279 136 q32 2 24 26 q-6 18 -28 16" fill="#8fb0c9" stroke="{INK}" stroke-width="2.8"/>')
    s.rect(330, 66, 76, 140, '#d9a41c', INK, 2.8, r=3)
    s.rect(342, 92, 52, 46, CREAM, INK, 2.2)
    s.add(spoon(264, 660, 250, 1.35, '#d9a860').replace('#eef3f5', '#c08f4c'))
    s.path('M470 120 H620 V196 Q620 208 608 208 H482 Q470 208 470 196 Z', '#a9b4b8', INK, 2.8)
    s.path('M470 138 H446 V150 H470 M620 138 H644 V150 H620', stroke=INK, width=5, opacity=0)
    s.rect(462, 108, 166, 14, '#8d999e', INK, 2.6, r=4)
    s.save('03', lang, t['game'])

    s = Sheet(700, 250)                                                          # 4: the string with knots
    s.rect(0, 0, 700, 250, '#cfa673')
    unit = 13
    a = 66
    at = ruler(s, a + 10 * unit, 112, unit, 0, 20, h=64, size=22, zero=24)
    string(s, f'M{a} 84 H700', 1.5)
    for i in range(5):
        x = a + i * 10 * unit
        s.add(f'<circle cx="{x}" cy="84" r="10" fill="{STRING}" stroke="#7d1c10" stroke-width="2.6"/>')
    string(s, f'M{a} 84 C40 84 50 110 26 116', 1.5)
    s.save('04', lang, t['knots'])

    s = Sheet(700, 300)                                                          # 5: three ribbons
    s.rect(0, 0, 700, 300, '#f3e4c8')
    at = ruler(s, 50, 206, 46, 0, 13, h=70, size=26, zero=24)
    for i, (colour, p, q) in enumerate(RIBBONS):
        y = 24 + 54 * i
        s.line(at(p), y + 34, at(p), 204, '#b99a66', 2, dash='4 6')
        s.line(at(q), y + 34, at(q), 204, '#b99a66', 2, dash='4 6')
        s.rect(at(p), y, at(q) - at(p), 34, colour, INK, 2.4)
    s.save('05', lang, t['ribbons'])

    s = Sheet(700, 250)                                                          # 6: which unit is missing?
    s.rect(0, 0, 700, 250, '#f3e4c8')
    s.add(spoon(24, 168, 116, 1.1))
    small_door(s, 232, 164, 128)
    bus(s, 352, 164)
    s.add(finger(612, 164, 1.15))
    for x, (n, _) in zip((96, 262, 440, 612), THINGS, strict=True):
        s.rect(x - 62, 188, 124, 46, CREAM, INK, 2.4, r=5)
        s.text(x - 28, 222, str(n), size=30, bold=True)
        s.rect(x + 4, 196, 48, 30, 'none', INK, 2, r=4)
    s.save('06', lang, t['units'])

    s = Sheet(700, 430)                                                          # 7: whose hand fits?
    s.rect(0, 0, 700, 430, '#f1e3c6')
    unit = 5.6
    a = 70
    for x in (a - 20, a + SHELF_GAP * unit):
        s.rect(x, 20, 20, 190, '#b98a50', BOARD_EDGE, 2.6)
    board(s, a - 20, 20, SHELF_GAP * unit + 40, 18, grain=False)
    board(s, a, 112, PLANK * unit, 26)
    s.add(f'<path d="M{a + 60} 112 V66 H{a + 110} V112 M{a + 110} 112 V54 H{a + 146} V112" fill="#8fb0c9" stroke="{INK}" stroke-width="2.6"/>')
    for who, x in (('oliver', 150), ('william', 400)):
        s.add(span(x, 290, SPAN[who] * unit, who))
        y = 274 - .38 * SPAN[who] * unit
        for b in (x, x + SPAN[who] * unit):
            s.line(b, y, b, 284, INK, 2.2, dash='5 5')
        s.line(x, y, x + SPAN[who] * unit, y, INK, 2.6)
        s.text(x + SPAN[who] * unit / 2, y - 8, f'{SPAN[who]} cm', size=26, bold=True)
    s.save('07', lang, t['shelf'])

    s = Sheet(700, 430)                                                          # 8: the pole in the pond
    unit, top = 2.3, 40
    water, mud, end = top + 75 * unit, top + (75 + WATER) * unit, top + POLE * unit
    s.rect(0, 0, 700, 430, '#dff0f4')
    s.path(f'M0 {water - 18} q180 -50 350 -12 t360 -8 V{water + 4} H0 Z', fill='#b7cf96')
    s.rect(0, water, 700, WATER * unit, '#9fc9d8')
    s.path(f'M0 {water} q25 -9 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0', stroke='#5d93a8', width=3, opacity=0)
    s.rect(0, mud, 700, 430 - mud, '#8a6b4a')
    s.rect(300, top, 22, end - top, '#d9a860', BOARD_EDGE, 2.6)
    measure(s, 380, water, mud, '45 cm')
    measure(s, 380, mud, end, '30 cm', colour='#ffffff')
    measure(s, 380, top, water, '?', size=34)
    measure(s, 240, top, end, '1 m 50 cm', side=-1, at=110)
    s.save('08', lang, t['pole'])

    s = Sheet(700, 470)                                                          # 9: the notebook
    s.rect(0, 0, 700, 470, '#f3e4c8')
    places = [(14, 14), (238, 14), (462, 14), (126, 244), (350, 244)]
    for i, (x, y) in enumerate(places):
        s.rect(x, y, 212, 212, CREAM, INK, 2.6, r=8)
        s.text(x + 22, y + 36, str(i + 1), size=26, bold=True)
    s.add(span(38, 110, 60, 'oliver'), span(116, 110, 96, 'william'))
    r = Sheet(700, 400)
    at = ruler(r, 262, 142, 26, 3, 9, h=50, left=True, size=18, start=3)
    pencil(r, at(4), at(8), 112, 20, PEN)
    s.add(*r.body)
    s.rect(474, 62, 188, 150, '#e6cf9f', BOARD_EDGE, 2)
    for x in (521, 568, 615):
        s.line(x, 64, x, 210, '#c9ad74', 2.2)
    s.add(f'<ellipse cx="568" cy="136" rx="34" ry="30" fill="#4a3523" stroke="{BOARD_EDGE}" stroke-width="4"/>')
    string(s, 'M568 138 q14 30 4 60', 1.2)
    s.add(finger(168, 408, .84), span(200, 348, 54, 'oliver'))
    s.add(f'<g transform="translate(272 408)" stroke="{INK}" stroke-width="2.4"><path d="M0 0 V-30 Q0 -38 10 -38 H28 L32 -18 Q56 -16 58 0 Z" fill="#8a5a2b"/><path d="M5 -38 V-74 H27 V-38" fill="#4a4a55"/></g>')
    for x in (396, 516):
        trestle(s, x, 378, 50, .9)
    board(s, 366, 340, 180, 36, grain=False)
    s.text(456, 367, t['metres'], size=26, bold=True)
    s.save('09', lang, t['notes'])

    s = Sheet(700, 380)                                                          # 10: the next door
    lane(s, 150, houses=False)
    s.add(cottage(560, 320, 2.1, wall='#dce6df').replace(ROOF, '#56788a'))
    s.rect(452, 152, 92, 46, CREAM, BOARD_EDGE, 3, r=5)
    s.add(f'<g fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"><circle cx="476" cy="175" r="9"/><path d="M485 175 H526 M524 175 V186 M513 175 V184"/></g>')
    for i in range(6):
        s.path(f'M{570 + 15 * i} 180 H{585 + 15 * i} V206 Q{577.5 + 15 * i} 216 {570 + 15 * i} 206 Z', CREAM if i % 2 else '#d9a41c', INK, 2)
    s.rect(150, 270, 190, 76, '#d9a860', BOARD_EDGE, 3)
    s.line(150, 308, 340, 308, BOARD_EDGE, 2.4)
    for v, x in ((1, 184), (2, 234), (5, 280), (10, 318)):
        s.add(money(v, x, 254 - (0 if v != 10 else -6), .64))
    s.add(kit.person('edmund', 400, 350, 1.6, -1, -20))
    s.save('10', lang, t['next'])

both(draw, TEXT)
