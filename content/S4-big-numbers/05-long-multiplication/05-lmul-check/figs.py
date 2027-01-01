"""The pictures of S4 5.5: a kitchen floor of 37 x 24 tiles with two doors, counted from each door.

One tile is blue, so that one finds the same place again when the floor is turned. turned() is the turn from Alice's door to Oliver's door.
"""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from landing import CREAM, DARK, INK
from lighthouse import TINTS, _at, rectangle, room
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from flooring import above, boards, paper, squared, tiles, written  # noqa: E402

LONG, WIDE = 37, 24
ODD = (4, 3)                                                                       # the blue tile: column from the left, row from the top, as Alice sees it
SAND, BLUE, GREEN, PINK = TINTS
HOME = (18, 23)
assert LONG * WIDE == 888 == 148 + 740 == 168 + 720 and 138 + 740 == 878 and LONG * 4 == 148 and WIDE * 7 == 168
assert 30 * 20 == 600 and 40 * 30 == 1200 and HOME[0] * HOME[1] == 414

TEXT = {
    'en': dict(kitchen='A kitchen from above, its floor has 37 by 24 tiles; Alice stands in the door of the long side, Oliver in the door of the short side, and a pot steams on the stove', turn="The same floor twice, as Alice and as Oliver see it from their doors; each time the first row is green",
               rough='Three floors on top of each other: a small one of 30 by 20, the kitchen, and a large one of 40 by 30', notes='Alice holds a note with 878, Oliver holds a note with 888, and the soup pot stands between them', seven='Four groups of seven single tiles',
               sums='Two written sums beside each other: 37 times 24 and 24 times 37, both with the result 888', home='A rectangle of squared paper, 18 squares wide and 23 squares high, and beside it two notes with 18 times 23 and 23 times 18 without results'),
    'vi': dict(kitchen='Nhà bếp nhìn từ trên xuống, sàn lát 37 nhân 24 viên gạch; Alice đứng ở cửa bên cạnh dài, Oliver đứng ở cửa bên cạnh ngắn, nồi súp bốc khói trên bếp', turn='Vẫn một sàn nhà vẽ hai lần, như Alice nhìn và như Oliver nhìn từ cửa của mình; lần nào hàng gạch đầu tiên cũng tô màu xanh lá',
               rough='Ba cái sàn chồng lên nhau: cái nhỏ 30 nhân 20, sàn bếp, và cái lớn 40 nhân 30', notes='Alice cầm mảnh giấy ghi 878, Oliver cầm mảnh giấy ghi 888, nồi súp đặt ở giữa', seven='Bốn nhóm gạch lẻ, mỗi nhóm bảy viên',
               sums='Hai phép nhân đặt theo cột cạnh nhau: 37 nhân 24 và 24 nhân 37, cả hai đều ra 888', home='Hình chữ nhật bằng giấy kẻ ô, rộng 18 ô, cao 23 ô, bên cạnh là hai mảnh giấy ghi 18 nhân 23 và 23 nhân 18 chưa có kết quả'),
}


def turned(column, row):
    """Alice looks up the page from the lower side, Oliver looks along the page from the left side. Where is a tile of Alice for Oliver?"""
    return row, LONG - 1 - column


def pot(x, y, k=1.0, steam=True):
    """A soup pot from the side. (x, y) is the middle of its bottom."""
    g = f'<path d="M-46 -56 h-16 v16 h16 M46 -56 h16 v16 h-16" fill="none" stroke-width="7"/><path d="M-50 -74 H50 V-12 Q50 0 38 0 H-38 Q-50 0 -50 -12 Z" fill="#b5482f"/><path d="M-54 -76 H54" stroke-width="9"/>'
    if steam:
        g += '<path d="M-24 -96 q-10 -12 0 -24 t0 -24 M4 -96 q-10 -12 0 -24 t0 -24 M30 -96 q-10 -12 0 -24 t0 -24" fill="none" stroke="#9aa4a8" stroke-width="4"/>'
    return _at(x, y, k, g)


def floor(s, x, y, a, turn=False, row=False):
    """The kitchen floor as Alice sees it, or turned as Oliver sees it. row: the row before the feet is green."""
    w, h = (WIDE, LONG) if turn else (LONG, WIDE)
    rectangle(s, x, y, w, h, a, tints=[SAND])
    if row:
        rectangle(s, x, y + (h - 1) * a, w, 1, a, tints=['#8fc07a'])
    c, r = turned(*ODD) if turn else ODD
    s.rect(x + c * a, y + r * a, a, a, '#2a6fbb', INK, 1.6)
    s.rect(x, y, w * a, h * a, 'none', INK, 4)


def draw(lang, t, num):
    # 1: the kitchen and its two doors
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#f6ead0')
    a, x, y = 11, 130, 62
    floor(s, x, y, a)
    for at in ((x + 170, y + WIDE * a - 5, 74, 12), (x - 7, y + 96, 12, 74)):
        s.rect(*at, CREAM, DARK, 2.4)
    s.add(above('alice', x + 207, y + WIDE * a + 48, 1, 180), above('oliver', x - 50, y + 133, 1, -90))
    s.text(x + LONG * a / 2, y - 14, LONG, size=30, bold=True)
    s.text(x + LONG * a + 14, y + WIDE * a / 2 + 11, WIDE, at='start', size=30, bold=True)
    s.rect(582, 300, 104, 84, '#8d979c', DARK, 2.6, r=4)
    s.add(pot(634, 300, .78))
    s.save('01', lang, t['kitchen'])

    # 2: is the number possible? A small floor and a large one
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#f6ead0')
    a, x, y = 12, 70, 42
    s.rect(x, y, 40 * a, 30 * a, '#efe3c6', DARK, 3)
    rectangle(s, x, y, LONG, WIDE, a, tints=[SAND])
    s.rect(x, y, 30 * a, 20 * a, '#7fa8bf', INK, 4, opacity=.6)
    for u, n in ((30, 30), (40, 40)):
        s.text(x + u * a - 18, y - 12, n, size=27, bold=True)
    for v, n in ((20, 20), (30, 30)):
        s.text(x - 12, y + v * a - 4, n, at='end', size=27, bold=True)
    s.rect(x + 15 * a - 46, y + 10 * a - 24, 92, 46, CREAM, DARK, 2, r=6)
    s.text(x + 15 * a, y + 10 * a + 11, 600, size=34, bold=True)
    s.text(x + 20 * a, y + 30 * a - 22, 1200, size=34, bold=True)
    s.add(above('alice', 634, 110, 1.1, 90), above('william', 634, 240, 1.1, 90))
    s.save('02', lang, t['rough'])

    # 3: the same floor from both doors
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f6ead0')
    a = 8
    floor(s, 40, 108, a, row=True)
    s.add(above('alice', 40 + LONG * a / 2, 108 + WIDE * a + 44, .9, 180))
    floor(s, 440, 26, a, turn=True, row=True)
    s.add(above('oliver', 440 + WIDE * a / 2, 26 + LONG * a + 42, .9, 180))
    s.save('03', lang, t['turn'])

    # 4: one floor, two numbers
    s = Sheet(700, 380)
    room(s, None, 280, None)
    s.add(kit.person('alice', 150, 350, 1.75, 1, 42), kit.person('oliver', 550, 350, 1.75, -1, 42))
    for u, n in ((46, 878), (476, 888)):
        paper(s, u, 36, 178, 92, -3 if u < 300 else 3)
        s.text(u + 89, 102, n, size=54, bold=True)
    s.rect(290, 280, 120, 74, '#8d979c', DARK, 2.6, r=4)
    s.add(pot(350, 280, .95))
    s.save('04', lang, t['notes'])

    # 5: four times seven
    s = Sheet(700, 230)
    boards(s, 0, 0, 700, 230)
    places = [(46 + g * 160 + (i % 4) * 31 + (16 if i > 3 else 0), 84 + (i // 4) * 34) for g in range(4) for i in range(7)]
    assert len(places) == 28
    for g in range(4):
        s.rect(32 + g * 160, 58, 152, 112, 'none', CREAM, 4, r=16)
    tiles(s, places, 27)
    s.save('05', lang, t['seven'])

    # 6: both sums
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f6ead0')
    first = [('148', 0), ('740', 0)] if lang == 'en' else [('148', 0), ('74', 1)]
    other = [('168', 0), ('720', 0)] if lang == 'en' else [('168', 0), ('72', 1)]
    for u, (top, low), rows in ((60, (LONG, WIDE), first), (390, (WIDE, LONG), other)):
        paper(s, u, 26, 250, 308, -1 if u < 300 else 1)
        written(s, u + 204, 92, top, low, rows, 888, lang, 48, places=4, lines=1.08, colours=[SAND, BLUE] if u < 300 else [GREEN, PINK])
    s.save('06', lang, t['sums'])

    # 7: at home
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dfe8d2')
    squared(s, 90, 56, 18, 23, 12)
    s.text(90 + 9 * 12, 42, 18, size=27, bold=True)
    s.text(76, 56 + 23 * 6 + 9, 23, at='end', size=27, bold=True)
    for u, (top, low) in ((346, HOME), (530, HOME[::-1])):
        paper(s, u, 70, 150, 220, 1)
        written(s, u + 122, 124, top, low, [], ' ', lang, 40, places=3.2, lines=1.15)
    s.save('07', lang, t['home'])


both(draw, TEXT)
