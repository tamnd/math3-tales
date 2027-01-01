"""The pictures of S4 1.3: a million sugar lumps of 1 cm stand in a corner of one metre. Each block is drawn from its number of boxes."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from landing import CREAM, DARK, INK, WOOD
from lighthouse import guest, room
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from thousand import SUGAR, big, block, corner, mouth, sticks, walls  # noqa: E402

BOX = 10 * 10 * 10
ROW, LAYER, ALL = 10 * BOX, 100 * BOX, 1000 * BOX
assert (BOX, ROW, LAYER, ALL) == (1000, 10000, 100000, 1000000)
LINE = '#9fb0bd'

TEXT = {
    'en': dict(letter='In the kitchen of the lighthouse Vesta holds a letter with the number 1 000 000 and is frightened; on the table are her cup, an empty blue box and a single sugar lump; Oliver, Alice and Professor Abel look at her', sticks='Three sticks of one metre meet in a corner of the room: two lie on the floor along the walls, and the third stands up',
               box='A row of ten sugar lumps, a layer of ten such rows, and a box of ten such layers', row='Ten boxes stand in a row along the stick at one wall', floor='A hundred boxes cover the floor between the two sticks, one box high; the third stick rises far above them',
               cube='A big cube of 1000 boxes fills the corner up to the ends of the three sticks; Alice and Oliver stand beside it and are taller than the cube', less='Four heaps side by side, drawn to the same scale: the big cube with 1 000 000, the layer with 100 000, the row with 10 000 and a single box with 1000',
               home='Three ribbons of one metre are stuck to the walls and the floor in the corner of a room, and a cube of paper stands in the corner', metre='1 m', ten='10 cm'),
    'vi': dict(letter='Trong bếp của ngọn hải đăng, bác Vesta cầm lá thư ghi số 1 000 000, vẻ hoảng hốt; trên bàn có tách trà, chiếc hộp xanh dương đã rỗng và một viên đường; Oliver, Alice và ông Abel nhìn bác', sticks='Ba cây thước dài một mét gặp nhau ở góc phòng: hai cây nằm trên sàn, sát hai bức tường, cây thứ ba dựng đứng',
               box='Một dãy mười viên đường, một lớp gồm mười dãy như thế, và một hộp gồm mười lớp như thế', row='Mười chiếc hộp xếp thành một dãy theo cây thước sát tường', floor='Một trăm chiếc hộp phủ kín sàn giữa hai cây thước, cao một hộp; cây thước thứ ba vươn cao hơn hẳn',
               cube='Một khối lớn gồm 1000 chiếc hộp lấp đầy góc phòng, đến tận đầu ba cây thước; Alice và Oliver đứng bên cạnh, cao hơn khối ấy', less='Bốn đống cạnh nhau, vẽ cùng một tỉ lệ: khối lớn 1 000 000, lớp 100 000, dãy 10 000 và một chiếc hộp 1000',
               home='Ba dải ruy băng dài một mét dán ở góc phòng, hai dải trên sàn, một dải trên tường, và một khối giấy đặt trong góc', metre='1 m', ten='10 cm'),
}


def lump(x, y, k):
    """One sugar lump, 26 k wide; (x, y) is its lowest corner."""
    return f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"><path d="M0 0 L-13 -7 V-21 L0 -14 Z" fill="#eceff2"/><path d="M0 0 L13 -7 V-21 L0 -14 Z" fill="#d9dfe5"/><path d="M0 -14 L-13 -21 L0 -28 L13 -21 Z" fill="#fff"/></g>'


def draw(lang, t, num):
    # 1: the letter
    s = Sheet(700, 480)
    room(s, None, 330, (600, 118), '#f6ead0')
    s.add(kit.person('abel', 648, 462, 1.75, -1), kit.person('oliver', 560, 464, 1.75, -1), kit.person('alice', 462, 466, 1.75, -1))
    s.add(mouth(560, 464, 1.75, -1, 118, 'oh'), mouth(462, 466, 1.75, -1, 104, 'oh'))
    s.rect(176, 110, 214, 128, CREAM, INK, 2.6, r=3)
    s.text(283, 186, big(ALL), size=38, bold=True)
    for a, b, w in ((192, 130, 110), (192, 144, 76), (192, 210, 182), (192, 224, 120)):
        s.line(a, b, a + w, b, '#a59c88', 2.6)
    s.add(guest('vesta', 108, 462, 2.05, 1, 57), mouth(108, 462, 2.05, 1, 124, 'oh'))
    s.rect(196, 354, 212, 16, WOOD, DARK, 2.4, r=3)
    for x in (212, 380):
        s.rect(x, 370, 12, 92, WOOD, DARK, 2)
    s.add(f'<g transform="translate(244 352) scale(1.5)" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"><path d="M-22 -28 H18 Q17 0 -2 0 Q-21 0 -22 -28 Z" fill="#fff"/><path d="M18 -24 q14 2 -3 15" fill="none"/></g>', '<g transform="translate(330 353)" stroke="#26241f" stroke-width="2" stroke-linejoin="round"><path d="M0 0 L-27 -14 V-43 L0 -29 Z" fill="#6d9ec6"/><path d="M0 0 L27 -14 V-43 L0 -29 Z" fill="#5686b0"/><path d="M0 -29 L-27 -43 L0 -57 L27 -43 Z" fill="#2f4a66"/></g>', lump(380, 353, .5))
    s.save('01', lang, t['letter'])

    # 2: the three sticks
    s = Sheet(700, 560)
    p = corner(330, 306, 25)
    walls(s, p, 30, 30)
    sticks(s, p)
    for spot, dx, dy in (((5, 0, 0), 30, -26), ((0, 5, 0), -30, -26), ((0, 0, 6), 44, 8)):
        a, b = p(*spot)
        s.text(round(a + dx, 1), round(b + dy, 1), t['metre'], size=28, bold=True)
    s.save('02', lang, t['sticks'])

    # 3: row, layer, box
    s = Sheet(700, 480)
    s.rect(0, 0, 700, 480, '#cfe2e3')
    u = 16
    block(s, corner(112, 52, u), (0, 0, 0), (10, 1, 1), SUGAR, LINE, 1.4)
    block(s, corner(160, 268, u), (0, 0, 0), (10, 10, 1), SUGAR, LINE, 1.4)
    block(s, corner(512, 250, u), (0, 0, 0), (10, 10, 10), SUGAR, LINE, 1.4)
    for x, y, words in ((68, 126, '1'), (36, 226, '2'), (400, 84, '3')):
        s.dot(x, y, CREAM, 20)
        s.ring(x, y, 20, colour=INK, width=2, dash='')
        s.text(x, y + 9, words, size=26, bold=True)
    s.save('03', lang, t['box'])

    # 4, 5, 6: the boxes in the corner
    for name, title, size in (('04', 'row', (10, 1, 1)), ('05', 'floor', (10, 10, 1)), ('06', 'cube', (10, 10, 10))):
        s = Sheet(700, 560)
        u, x, y = (25, 330, 306) if name != '06' else (21, 320, 326)
        p = corner(x, y, u)
        walls(s, p, 30, 30)
        sticks(s, p)
        block(s, p, (0, 0, 0), size, width=1.2)
        if name == '06':
            s.add(kit.person('alice', 64, 548, 2.55, 1, 20), kit.person('oliver', 606, 548, 2.5, -1, 30))
        s.save(name, lang, t[title])

    # 7: each time one zero less
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#cfe2e3')
    u = 12.5
    for x, size, n in ((122, (10, 10, 10), ALL), (344, (10, 10, 1), LAYER), (530, (10, 1, 1), ROW), (654, (1, 1, 1), BOX)):
        a, b, c = size
        assert a * b * c * BOX == n
        low = corner(0, 0, u)(a, b, 0)[1]
        block(s, corner(x - (a - b) * u * .433, 300 - low, u), (0, 0, 0), size, width=1)
        s.text(x, 348, big(n), size=27, bold=True)
    s.save('07', lang, t['less'])

    # 8: at home
    s = Sheet(700, 560)
    p = corner(330, 306, 25)
    walls(s, p, 30, 30, '#dfe9ee', '#d3e0e7', '#d9c4a0')
    for end in ((10, 0, 0), (0, 10, 0), (0, 0, 10)):
        s.line(*p(0, 0, 0), *p(*end), INK, 11)
        s.line(*p(0, 0, 0), *p(*end), '#d98a8a', 8)
    block(s, p, (0, 0, 0), (1, 1, 1), ('#fffdf7', '#f1ead9', '#e2d8c0'), width=0)
    a, b = p(1, 1, 0)
    s.text(a + 2, b + 36, t['ten'], size=28, bold=True)
    s.text(round(p(7, 0, 0)[0] + 26, 1), round(p(7, 0, 0)[1] - 22, 1), t['metre'], size=28, bold=True)
    s.save('08', lang, t['home'])


if __name__ == '__main__':
    both(draw, TEXT)
