"""The pictures of S3 4.1: one tray with 21 eggs, two people who see other rows, and a cat who turns the table.

Mina is at the back of the table and Oliver at its right end, in each picture. The tray has 3 rows of 7 for her. A quarter turn to the right gives her exactly what he has seen.
"""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from market import CREAM, DARK, INK, RUST, cloth, frame, guest, hall, hen, tray, turning_table
from sheet import BLUE, Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from turning import above, baking_tray, beans, round_table  # noqa: E402

ROWS, COLUMNS, EGGS = 3, 7, 21
HOME = (3, 4)                                                                      # the baking tray: 3 rows of 4 beans
PLUM = '#8b3a68'
assert ROWS * COLUMNS == COLUMNS * ROWS == EGGS and HOME[0] * HOME[1] == 12
assert list(range(COLUMNS, EGGS + 1, COLUMNS)) == [7, 14, 21] and len(range(ROWS, EGGS + 1, ROWS)) == COLUMNS

TEXT = {
    'en': dict(hall='Mina and Oliver stand at a round table with a tray of eggs, she behind it and he at its end, and two hens sleep on a perch above the black cat',
               above='The table from above with a tray of 21 eggs; Mina stands at the long side and Oliver at the short side', two='One of Mina’s rows has seven eggs, and one of Oliver’s rows has three eggs; each of the two stands beside their own row',
               cat='The black cat stands on the edge of the table, and the table with the tray has begun to turn', after='The table from above after a quarter turn: the red dot is now at the top right, and the short side of the tray is before Mina',
               count='The tray before and after the turn: three rows with the numbers 7, 14 and 21, and seven rows with the numbers 3, 6, 9, 12, 15, 18 and 21', home='A baking tray with a cloth, 12 large beans in rows and a red clothes peg in one corner',
               mina='One of Mina’s rows', oliver='One of Oliver’s rows', fact='3 × 7 = 7 × 3'),
    'vi': dict(hall='Bà Mina và Oliver đứng bên chiếc bàn tròn có khay trứng, bà ở phía sau bàn, cậu ở đầu bàn, hai cô gà ngủ trên sào, mèo đen ngồi bên dưới',
               above='Chiếc bàn nhìn từ trên xuống, trên bàn là khay 21 quả trứng; bà Mina đứng ở cạnh dài, Oliver đứng ở cạnh ngắn', two='Một hàng của bà Mina có bảy quả trứng, một hàng của Oliver có ba quả trứng; mỗi người đứng cạnh hàng của mình',
               cat='Mèo đen đứng trên mép bàn, mặt bàn và khay trứng bắt đầu xoay', after='Chiếc bàn nhìn từ trên xuống sau khi xoay một phần tư vòng: chấm đỏ nay ở góc trên bên phải, cạnh ngắn của khay ở trước mặt bà Mina',
               count='Chiếc khay trước và sau khi xoay: ba hàng với các số 7, 14, 21, và bảy hàng với các số 3, 6, 9, 12, 15, 18, 21', home='Khay nướng bánh lót khăn, 12 hạt đậu to xếp thành hàng và chiếc kẹp phơi đồ màu đỏ ở một góc',
               mina='Một hàng của bà Mina', oliver='Một hàng của Oliver', fact='7 × 3 = 3 × 7'),
}


def from_above(s, turn):
    """The table, Mina at the top, Oliver at the right. Both stay where they are."""
    s.rect(0, 0, s.w, s.h, '#e8d6b4')
    for y in range(50, s.h, 50):
        s.line(0, y, s.w, y, '#d5bf94', 1.6)
    turning_table(s, 340, 300, 205)
    tray(s, 340, 300, ROWS, COLUMNS, .98, turn=turn)
    s.add(above('mina', 340, 48, 1.25, 0), above('oliver', 600, 300, 1.25, 90))


def draw(lang, t, num):
    # 1: the quarrel in a whisper
    s = Sheet(700, 430)
    hall(s, 290)
    s.line(60, 150, 236, 150, DARK, 9)
    s.add(hen(108, 158, .8, 1, 'brown', True, True), hen(190, 158, .8, -1, 'white', True, True), kit.cat(70, 392, 1.3, '#26241f'))
    s.add(guest('mina', 356, 300, 1.55, 1, -20, False))
    round_table(s, 356, 300, 200, ROWS, COLUMNS, .88)
    s.add(kit.person('oliver', 622, 392, 1.5, -1, -4))
    s.save('01', lang, t['hall'])

    # 2: from above
    s = Sheet(700, 520)
    from_above(s, 0)
    s.save('02', lang, t['above'])

    # 3: one row of each, and nobody has counted yet
    s = Sheet(700, 330)
    cloth(s)
    for y, who, n, colour in ((72, 'mina', COLUMNS, PLUM), (222, 'oliver', ROWS, BLUE)):
        x = 180 + (n * 44 + 32) * .6
        at = tray(s, x, y, 1, n, 1.2, dot=False)
        frame(s, at, (1, 1), (1, n), 1.2, colour, pad=19)
        s.add(above(who, 98, y, 1.2, -90))
        s.text(178, y + 72, t[who], size=20, bold=True, at='start')
    s.save('03', lang, t['two'])

    # 4: the cat
    s = Sheet(700, 430)
    hall(s, 290)
    s.line(60, 150, 236, 150, DARK, 9)
    s.add(hen(108, 158, .8, 1, 'brown', False, True), hen(190, 158, .8, -1, 'white', True, True))
    s.add(guest('mina', 356, 300, 1.55, 1, 40, False))
    round_table(s, 356, 300, 200, ROWS, COLUMNS, .88, .45)
    s.add(kit.cat(182, 306, 1.3, '#26241f'), kit.person('oliver', 622, 392, 1.5, -1, 50))
    s.path('M70 386 Q60 280 124 262', stroke='#fff', width=4, opacity=0, extra='stroke-dasharray="3 12" stroke-linecap="round"')
    s.path('M470 396 Q400 418 310 408', stroke=CREAM, width=12, opacity=0, extra='stroke-linecap="round"')
    s.path('M470 396 Q400 418 310 408', stroke=RUST, width=6, opacity=0, extra='stroke-linecap="round"')
    s.poly([(290, 404), (314, 394), (311, 421)], fill=RUST, stroke=CREAM, width=2)
    s.save('04', lang, t['cat'])

    # 5: after the click
    s = Sheet(700, 520)
    from_above(s, 1)
    s.save('05', lang, t['after'])

    # 6: seven, fourteen, twenty-one, and the same number in seven steps
    s = Sheet(700, 440)
    cloth(s)
    at = tray(s, 190, 190, ROWS, COLUMNS, .86)
    for row in range(1, ROWS + 1):
        frame(s, at, (row, 1), (row, COLUMNS), .86, PLUM, pad=19)
        s.text(346, at(row, 1)[1] + 8, COLUMNS * row, size=23, bold=True, at='start')
    at = tray(s, 524, 190, ROWS, COLUMNS, .86, turn=1)
    for column in range(1, COLUMNS + 1):
        frame(s, at, (1, column), (ROWS, column), .86, PLUM, pad=19)
        s.text(606, at(1, column)[1] + 8, ROWS * column, size=23, bold=True, at='start')
    s.path('M360 84 Q400 50 438 78', stroke=RUST, width=6, opacity=0, extra='stroke-linecap="round"')
    s.poly([(452, 92), (428, 86), (446, 68)], fill=RUST)
    s.rect(215, 372, 270, 52, '#fffdf7', DARK, 2.4, r=6)
    s.text(350, 408, t['fact'], size=30, bold=True)
    s.save('06', lang, t['count'])

    # 7: at home
    s = Sheet(700, 360)
    cloth(s, '#ecd2a8')
    baking_tray(s, 350, 180, 470, 296)
    places = [(350 + (c - 2.5) * 88, 190 + (r - 2) * 74) for r in range(1, HOME[0] + 1) for c in range(1, HOME[1] + 1)]
    assert len(places) == 12
    beans(s, places, 1.35)
    leg = '<path d="M40 -1 V-9 L0 -11 L-38 -22 L-41 -13 L0 -1 Z" fill="#d92d20"/>'
    s.add(f'<g transform="translate(146 52) rotate(38) scale(1.15)" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round">{leg}<g transform="scale(1 -1)">{leg}</g><circle r="6.5" fill="#c9ccc9"/><path d="M-5 -4 L5 4" stroke-width="2.4"/></g>')
    s.save('07', lang, t['home'])


both(draw, TEXT)
