"""The pictures of S2 12.5: a graph that nobody can read but the one who drew it, and what has to be written on it.

Oliver's graph and the places where the cat slept come from school.py. The asserts say how many naps there were.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from landing import CREAM, DARK, INK, WOOD
from lane import RED, apple, euclid_asleep, guest, hanno, lane
from school import NAPS, PLACES, naps, place, sheet_of_paper, spot, squares
from sheet import Sheet, both

assert NAPS['tray'] + NAPS['basket'] == 13 and 13 + NAPS['wall'] == 17 and 17 + NAPS['cart'] == 20
ON_TABLE = dict(cup=4, spoon=6, apple=3)
assert sum(ON_TABLE.values()) == 13

TEXT = {
    'en': dict(big='Oliver stands in the lane beside a large sheet. On it are four rows of round black things in squares, and not one word', think='Luka and Jonas look at the same sheet. Luka thinks of the ends of rods, and Jonas thinks of dark apples', bite='The donkey Hanno has a piece of paper in his mouth. A corner of the sheet is missing',
               tray='The cat Euclid sleeps in a red tray, round and black. Beside it is one square of the sheet with a round black thing', rows='Four rows of round black things. Beside them lie four small pictures: a cart, a wall, a tray and a basket', done='The same graph with a title, four names with small pictures, and a line below',
               title='Where Euclid sleeps', one='One picture is one nap.', asleep='Euclid sleeps in the middle of the graph', table='On a kitchen table stand cups, and spoons and apples lie beside them. Next to them is a sheet with empty squares'),
    'vi': dict(big='Oliver đứng trên đường làng cạnh một tờ giấy to. Trên giấy có bốn dãy hình tròn đen trong ô vuông, không có lấy một chữ', think='Chú Luka và bác Jonas cùng nhìn một tờ giấy. Chú Luka nghĩ tới đầu que, bác Jonas nghĩ tới những quả táo sẫm màu', bite='Chú lừa Hanno ngậm một mẩu giấy. Tờ giấy mất một góc',
               tray='Mèo Euclid cuộn tròn ngủ trong khay đỏ, đen và tròn. Bên cạnh là một ô của tờ giấy, trong ô có một hình tròn đen', rows='Bốn dãy hình tròn đen. Bên cạnh có bốn hình nhỏ: xe, tường, khay và giỏ', done='Vẫn biểu đồ ấy, có thêm tên biểu đồ, bốn tên dãy kèm hình nhỏ và một dòng bên dưới',
               title='Euclid ngủ ở đâu?', one='Một hình là một giấc ngủ.', asleep='Euclid ngủ ngay giữa biểu đồ', table='Trên bàn bếp có cốc, bên cạnh là thìa và táo. Cạnh đó là tờ giấy có các ô trống'),
}


def cloud_of(s, x, y, things, to):
    """What somebody thinks, in a cloud with its middle at (x, y); to is the head."""
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="104" ry="66" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    for q, r in ((.5, 11), (.74, 7), (.92, 4.5)):
        s.add(f'<circle cx="{x + (to[0] - x) * q:.1f}" cy="{y + 30 + (to[1] - y - 30) * q:.1f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.add(things)


def cup(x, y):
    return f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2"><path d="M18 -12 q16 0 12 14 q-4 8 -14 6" fill="none" stroke-width="5"/><path d="M-20 -22 H20 L16 20 H-16 Z" fill="#8fc0d8" stroke-linejoin="round"/><ellipse cy="-22" rx="20" ry="5" fill="#dbeaf0"/></g>'


def spoon(x, y):
    return f'<g transform="translate({x} {y})" stroke="#6f7a80" stroke-width="2"><path d="M-2.6 -6 H2.6 L4 38 Q0 42 -4 38 Z" fill="#cfd8dc"/><ellipse cy="-20" rx="11" ry="16" fill="#cfd8dc"/></g>'


def draw(lang, t, num):
    # 1: Oliver and his sheet
    s = Sheet(700, 400)
    lane(s, 130)
    sheet_of_paper(s, 190, 40, 470, 262, pins=False)
    naps(s, 212, 58, 53)
    for x in (240, 610):
        s.line(x, 302, x + (-14 if x < 400 else 14), 372, WOOD, 8)
    s.add(kit.person('oliver', 110, 380, 1.75, 1, 20))
    s.save('01', lang, t['big'])

    # 2: two people and two thoughts
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, CREAM)
    s.rect(0, 380, 700, 50, '#e6cf9f')
    sheet_of_paper(s, 176, 222, 256, 148, pins=False)
    naps(s, 188, 232, 29)
    rods = ''.join(f'<circle cx="{130 + a}" cy="{82 + b}" r="14" fill="#e3bd7c" stroke="#8a6238" stroke-width="3"/>' for a, b in ((-45, 26), (-15, 26), (15, 26), (45, 26), (-30, 0), (0, 0), (30, 0), (-15, -26), (15, -26)))
    cloud_of(s, 130, 80, rods, (110, 190))
    cloud_of(s, 560, 80, ''.join(apple(560 + a, 82 + b, 1.5, '#7d2b2b') for a, b in ((-40, 18), (0, 22), (40, 18), (-20, -18), (20, -18))), (590, 210))
    s.add(guest('luka', 92, 410, 1.45, 1, -40), guest('jonas', 592, 410, 1.35, -1))
    s.save('02', lang, t['think'])

    # 3: the corner
    s = Sheet(700, 360)
    lane(s, 130)
    s.add(f'<path d="M330 40 H680 V252 H330 V150 q16 -6 12 -20 q16 0 14 -16 q14 -2 10 -18 q12 -8 2 -22 q4 -16 -18 -20 Z" transform="translate(-6 10)" fill="#fffdf7" stroke="#a89c80" stroke-width="2"/>')
    for x in (400, 640):
        s.line(x, 262, x + (-12 if x < 500 else 12), 330, WOOD, 8)
    naps(s, 376, 82, 36)
    s.add(hanno(170, 346, 2.05, 1))
    s.add(f'<path d="M296 196 l30 -12 l10 14 l-8 16 l-26 2 Z" fill="#fffdf7" stroke="#a89c80" stroke-width="2"/>')
    s.save('03', lang, t['bite'])

    # 4: the tray
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dcc193')
    s.rect(40, 30, 370, 240, RED, DARK, 4, r=10)
    s.rect(66, 56, 318, 188, '#e8897d', DARK, 2, r=6)
    s.add(euclid_asleep(225, 152, 2.7))
    s.rect(470, 60, 180, 180, '#fffdf7', '#a89c80', 2.5)
    s.add(spot(560, 150, 3.5))
    s.save('04', lang, t['tray'])

    # 5: which place belongs to which row
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#f3e4c8')
    for i, kind in enumerate(('cart', 'wall', 'tray', 'basket')):
        s.rect(22, 20 + 66 * i, 96, 58, '#fdf3d6', DARK, 2, r=6)
        s.add(place(kind, 70, 49 + 66 * i, 1.05))
    sheet_of_paper(s, 196, 14, 486, 272, pins=False)
    naps(s, 216, 34, 56)
    s.save('05', lang, t['rows'])

    # 6: the graph with its words
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f3e4c8')
    sheet_of_paper(s, 20, 12, 660, 376)
    s.text(350, 54, t['title'], size=30, bold=True)
    naps(s, 220, 76, 56)
    for i, kind in enumerate(NAPS):
        s.add(place(kind, 66, 104 + 56 * i, .98))
        s.text(206, 112 + 56 * i, PLACES[lang][kind], at='end', size=24)
    s.text(350, 352, t['one'], size=24)
    s.save('06', lang, t['done'])

    # 7: no row for this
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#cfa673')
    sheet_of_paper(s, 40, 18, 620, 324, pins=False)
    s.text(350, 54, t['title'], size=26, bold=True)
    naps(s, 220, 72, 52)
    for i, kind in enumerate(NAPS):
        s.add(place(kind, 78, 98 + 52 * i, .9))
        s.text(206, 106 + 52 * i, PLACES[lang][kind], at='end', size=22)
    s.text(350, 322, t['one'], size=22)
    s.add(euclid_asleep(552, 214, 2.4))
    s.save('07', lang, t['asleep'])

    # 8: the kitchen table
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dcc193')
    for j in range(ON_TABLE['cup']):
        s.add(cup(56 + 72 * j, 64))
    for j in range(ON_TABLE['spoon']):
        s.add(spoon(46 + 44 * j, 172))
    for j in range(ON_TABLE['apple']):
        s.add(apple(64 + 76 * j, 296, 2.1))
    sheet_of_paper(s, 346, 24, 334, 312, pins=False)
    squares(s, 372, 120, 7, 3, 40)
    s.save('08', lang, t['table'])


both(draw, TEXT)
