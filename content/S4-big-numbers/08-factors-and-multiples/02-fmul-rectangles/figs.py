"""The pictures of tale S4 8.2. Each frame is drawn from its rows, and the program checks that it has 24 mirrors."""
# ruff: noqa: E501
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit  # noqa: E402
from landing import bucket  # noqa: E402
from lighthouse import CREAM, DARK, INK, RUST, WOOD, rectangle, square, tag, wall, waves  # noqa: E402
from mirrors import walking  # noqa: E402
from sheet import Sheet, both  # noqa: E402

ALL, HOME = 24, 18
PAPER = '#f3d9a4'

TEXT = {
    'en': dict(pair='{r} × {c}', over='left over', t1='Clara has washed 24 square mirrors, and they stand on the floor along the wall', t2='Four rows of five papers, and four papers more', t3='Two rows of twelve, and three rows of eight',
               t4='Four rows of six papers in a frame', t5='On the left a frame with four rows of six papers, on the right a frame with six rows of four', t6='Euclid walks along the row of mirrors and sees himself', t7='The long frame hangs low on the long wall', t8='Eighteen squares of paper, a pair of scissors and a pencil'),
    'vi': dict(pair='{c} × {r}', over='còn thừa', t1='Bà Clara vừa rửa xong 24 tấm gương vuông, gương đứng trên sàn, tựa vào tường', t2='Bốn hàng, mỗi hàng năm tờ giấy, và còn bốn tờ nữa', t3='Hai hàng, mỗi hàng mười hai tờ, và ba hàng, mỗi hàng tám tờ',
               t4='Bốn hàng, mỗi hàng sáu tờ giấy, trong một chiếc khung', t5='Bên trái là khung có bốn hàng, mỗi hàng sáu tờ; bên phải là khung có sáu hàng, mỗi hàng bốn tờ', t6='Euclid đi dọc hàng gương và ngắm bóng mình', t7='Chiếc khung dài treo thấp trên bức tường dài', t8='Mười tám tờ giấy vuông, một chiếc kéo và một chiếc bút chì'),
}


def boards(s):
    """The floor from above."""
    s.rect(0, 0, s.w, s.h, '#e5cda4')
    for i, y in enumerate(range(44, s.h, 44)):
        s.line(0, y, s.w, y, '#cfb183', 1.8)
        for u in range(60 + (i * 90) % 200, s.w, 200):
            s.line(u, y - 44, u, y, '#cfb183', 1.8)


def long_room(s, floor):
    """The long wall from the front, and the floor before it."""
    wall(s, '#dcebf2', '#00000012', floor)
    s.rect(0, floor, s.w, s.h - floor, '#dcbb8c')
    s.line(0, floor, s.w, floor, DARK, 2.4)
    for y in range(floor + 34, s.h, 38):
        s.line(0, y, s.w, y, '#c29c68', 1.8)


def drying(s, a, y=136, cat=None):
    """The 24 mirrors stand on the floor along the wall. cat: where the black cat is seen in them."""
    for i in range(ALL):
        s.add(square('mirror', 38 + i * a, y, a))
    if cat:
        s.add(walking(cat, y + a - 3, .34))
        edges(s, 38, y, a)


def edges(s, x, y, a):
    """The edges of the mirrors stay in front of what one sees in them."""
    for i in range(ALL):
        s.path(f'M{x + i * a + 1} {y + 1} h{a - 2} v{a - 2} h{2 - a} Z', stroke='#d9a63a', width=2.6, opacity=0)


def frame(s, x, y, rows, columns, a, kind='tile', closed=True):
    """rows x columns squares with a wooden frame round them."""
    assert rows * columns == ALL
    if closed:
        s.rect(x - 8, y - 8, columns * a + 16, rows * a + 16, WOOD, DARK, 2.4, r=3)
    rectangle(s, x, y, columns, rows, a, kind, tints=(PAPER,))


def draw(lang, t, num):
    a = 26
    s = Sheet(700, 350)
    long_room(s, 150)
    s.rect(556, 26, 92, 80, '#dff0f4')                                      # the window with the sea
    s.rect(556, 66, 92, 40, '#9dcbd8')
    waves(s, [(564, 80), (606, 94)], 2.2)
    s.path('M556 26 H648 V106 H556 Z M602 26 V106 M556 62 H648', stroke=DARK, width=5, opacity=0)
    s.rect(548, 104, 108, 10, WOOD, DARK, 2, r=3)
    drying(s, a)
    s.add(kit.person('clara', 150, 336, 1.15, 1, 8), kit.person('oliver', 390, 336, 1.1, -1), kit.person('alice', 460, 336, 1.1, -1))
    s.add(bucket(236, 336, .9))
    s.save('01', lang, t['t1'])

    s = Sheet(700, 330)                                                     # rows of five
    boards(s)
    rows, left = divmod(ALL, 5)
    assert (rows, left) == (4, 4)
    rectangle(s, 210, 40, 5, rows, 46, 'tile', tints=(PAPER,))
    for i in range(left):
        s.add(square('tile', 210 + i * 46, 40 + rows * 46 + 22, 46, tint='#fff6e0'))
    tag(s, 210 + 4 * 46 + 6, 40 + rows * 46 + 45, t['over'], 120, 0)
    s.add(kit.person('oliver', 110, 290, 1.5, 1, -24))
    s.save('02', lang, t['t2'])

    s = Sheet(700, 250)                                                     # two frames of Alice
    boards(s)
    frame(s, 30, 78, 2, 12, 28)
    frame(s, 430, 64, 3, 8, 28)
    s.text(30 + 6 * 28, 176, t['pair'].format(r=2, c=12), size=26, bold=True)
    s.text(430 + 4 * 28, 190, t['pair'].format(r=3, c=8), size=26, bold=True)
    s.save('03', lang, t['t3'])

    s = Sheet(700, 330)
    boards(s)
    frame(s, 250, 90, 4, 6, 40)
    s.text(370, 296, t['pair'].format(r=4, c=6), size=28, bold=True)
    s.add(kit.person('alice', 610, 300, 1.5, -1, 0), kit.person('oliver', 120, 300, 1.5, 1, 12))
    s.save('04', lang, t['t4'])

    s = Sheet(700, 330)                                                     # the frame stands, and the frame lies
    boards(s)
    frame(s, 70, 92, 4, 6, 36)
    s.text(178, 284, t['pair'].format(r=4, c=6), size=28, bold=True)
    frame(s, 480, 40, 6, 4, 36)
    s.text(552, 306, t['pair'].format(r=6, c=4), size=28, bold=True)
    s.path('M330 176 C352 132 404 132 424 158', stroke=RUST, width=6, opacity=0)
    s.poly([(436, 174), (430, 146), (412, 160)], fill=RUST)
    s.save('05', lang, t['t5'])

    s = Sheet(700, 260)                                                     # the same room, and the cat
    long_room(s, 150)
    drying(s, a, cat=400)
    s.add(walking(400, 232, .8))
    s.save('06', lang, t['t6'])

    a = 21
    s = Sheet(700, 290)                                                     # the long frame, and nobody stands in front of it
    long_room(s, 196)
    s.rect(20, 76, 660, 11, WOOD, DARK, 2)
    for i, (w, h, c) in enumerate(((34, 40, '#b9cfd6'), (22, 52, '#8fa3ad'), (44, 26, '#d9a63a'), (26, 44, '#cfe0b4'), (38, 34, '#7fa8c9'), (22, 48, '#efc3b0'), (44, 30, '#b9cfd6'))):
        s.rect(60 + i * 88, 76 - h, w, h, c, DARK, 2, r=4)
    frame(s, 98, 160, 1, ALL, a, 'mirror')                                  # as high as a knee
    s.add(walking(354, 179, .28))
    edges(s, 98, 160, a)
    s.add(kit.person('clara', 48, 222, .95, 1, 10), kit.person('oliver', 634, 222, .95, -1, 4), kit.person('alice', 672, 236, .95, -1), walking(354, 264, .68))
    s.save('07', lang, t['t7'])

    s = Sheet(700, 250)                                                     # at home
    s.rect(0, 0, 700, 250, '#efe2c8')
    heap = [(54 + (i % 2) * 50 + j * 104, 14 + i * 58) for i, many in enumerate((5, 4, 5, 4)) for j in range(many)]    # no full rows: that is for the child
    assert len(heap) == HOME
    for i, (u, v) in enumerate(heap):
        s.add(f'<g transform="rotate({(i * 37) % 34 - 17} {u + 21} {v + 21})">' + square('tile', u, v, 42, tint=CREAM) + '</g>')
    s.path('M612 60 L634 150 M652 60 L626 150', stroke='#8b979e', width=8, opacity=0, extra='stroke-linecap="round"')
    s.ring(640, 172, 14, 18, RUST, 7, '', -14)
    s.ring(618, 172, 14, 18, RUST, 7, '', 14)
    s.line(676, 70, 664, 190, '#d9a63a', 9)
    s.poly([(659, 190), (669, 190), (662, 206)], fill=INK)
    s.save('08', lang, t['t8'])


both(draw, TEXT)
