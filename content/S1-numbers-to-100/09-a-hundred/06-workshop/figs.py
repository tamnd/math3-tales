"""The pictures of the workshop of S1 9: the cupboard with shut doors, the strips of the chart, and four puzzles.

Each puzzle is data, and the asserts compare it with the answers at the end of the page.
"""
from math import hypot
from random import Random

from landing import CREAM, DARK, INK, WOOD
from sheet import Sheet, both

WALL, WATER, DEEP, OPEN = '#f6ecd8', '#8cc4e0', '#2f6f95', '#fbdc86'
COLOURS = ['#cf4a3c', '#3f78b5', '#ffffff', '#5f8f5b', '#8161ab', '#ee9dba', '#4a5560', '#c98f4e']
CROSS = [[None, 35, None], [44, 45, 46], [None, 55, None]]
PAIRS = ['#cf4a3c', '#3b3a36', '#3f78b5', '#c98f4e', '#5f8f5b', '#8161ab', '#edc03e']
STRINGS, BUTTONS = 7, 2
POTATOES, GUESSES = 32, (10, 30, 100)

assert [45 - 10, 45 + 10, 45 - 1, 45 + 1] == [35, 55, 44, 46]
assert 2 * len(PAIRS) == 14 and 10 * STRINGS + BUTTONS == 72
assert min(GUESSES, key=lambda g: abs(g - POTATOES)) == 30
assert 18 + 30 + 2 == 50 and 26 + 40 - 2 == 64 and (73 - 1) // 10 == (80 - 1) // 10 and 73 % 10 == 3


def drop(x, y, k=1.0):
    """The drop of 9.4."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><path d="M0 -25 Q17 -3 15 7 A15 13 0 0 1 -15 7 Q-17 -3 0 -25 Z" fill="{WATER}" stroke="{DEEP}" stroke-width="2.4" stroke-linejoin="round"/>'
            f'<circle cx="-5" cy="4" r="2" fill="{INK}"/><circle cx="5" cy="4" r="2" fill="{INK}"/><path d="M-4 11 Q0 14 4 11" fill="none" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/></g>')


def pen(x, y, k=1.0):
    """The pen of Flora's book, 78 k long. The play draws the same one."""
    return (f'<g transform="translate({x} {y}) scale({k}) rotate(-18)" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-12 -9 H34 Q41 -9 41 0 Q41 9 34 9 H-12 Z" fill="#3f78b5"/><path d="M-12 -9 L-22 -6 V6 L-12 9 Z" fill="{INK}"/>'
            '<path d="M-22 -6 L-40 0 L-22 6 Z" fill="#f2c230"/><path d="M2 -9 V9 M8 -9 V9" stroke="#f2c230" stroke-width="3"/></g>')


def loop(s, x, y, r):
    """The loop of red string of 9.5."""
    knot = y - r
    s.add(f'<g fill="none" stroke-linecap="round"><circle cx="{x}" cy="{y}" r="{r}" stroke="#fffaf0" stroke-width="8"/><circle cx="{x}" cy="{y}" r="{r}" stroke="#cf4a3c" stroke-width="5"/>'
          f'<path d="M{x - 7} {knot} Q{x + 6} {knot} {x + 20} {knot - 15} M{x + 7} {knot} Q{x - 6} {knot} {x - 20} {knot - 15}" stroke="#cf4a3c" stroke-width="5"/></g>')


def shoe(x, y, k, colour):
    """The shoe of 9.3."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"><path d="M-32 -42 Q-22 -36 -10 -44 Q4 -24 26 -20 Q36 -16 34 -6 H-34 Q-36 -22 -32 -42 Z" fill="{colour}"/>'
            '<path d="M-35 -6 H35 V0 H-35 Z" fill="#fffaf0"/><path d="M-6 -34 l7 -5 M1 -28 l7 -6 M9 -23 l5 -6" stroke="#fff" stroke-width="2.6"/></g>')


def button(x, y, r, colour):
    """A button of 9.1."""
    holes = ''.join(f'<circle cx="{x + a * r * .28:.1f}" cy="{y + b * r * .28:.1f}" r="{max(r * .12, 1.2):.1f}" fill="{INK}"/>' for a in (-1, 1) for b in (-1, 1))
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{colour}" stroke="{INK}" stroke-width="{max(r * .09, 1.3):.1f}"/>{holes}'


def potato(x, y, turn):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn:.0f})"><path d="M-22 2 Q-22 -14 -4 -13 Q20 -15 22 0 Q23 14 4 13 Q-20 16 -22 2 Z" fill="#c9a06c" stroke="{DARK}" stroke-width="2"/><path d="M-9 -4 h.1 M4 4 h.1 M11 -4 h.1" stroke="{DARK}" stroke-width="3.4" stroke-linecap="round"/></g>'


def heap():
    """The places of the potatoes: a grid that is pushed a little, and ten of them lie in the loop."""
    r, (cx, cy, radius) = Random(22), RING
    out = []
    for i in range(4):
        for j in range(8):
            x, y = 62 + 82 * j + r.uniform(-9, 9), 54 + 80 * i + r.uniform(-9, 9)
            d = hypot(x - cx, y - cy)
            new = min(d, radius - 30) if d < radius else max(d, radius + 30)
            out.append((cx + (x - cx) * new / d, cy + (y - cy) * new / d, r.uniform(-40, 40)))
    return out


RING = (220, 170, 144)
PLACES = heap()
assert len(PLACES) == POTATOES and sum(hypot(x - RING[0], y - RING[1]) < RING[2] for x, y, _ in PLACES) == 10
assert min(hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(PLACES) for b in PLACES[:i]) > 60


TEXT = {
    'en': dict(play='The cupboard with a hundred shut doors. Only box 26 is open, and the drop sits in it. Above the cupboard one sees a pen and the number 64', strips='Strips of ten boxes lie one after another: 1 to 10, 11 to 20, and the third one goes on past the edge. Below, three strips lie under one another: 1 to 10, 11 to 20 and 21 to 30',
               cross='Five boxes in the shape of a cross. The box in the middle has the number 45, and the four boxes around it are empty', shoes='Seven pairs of shoes in seven colours', strings='Seven strings with ten buttons each, and beside them two loose buttons', potatoes='Many potatoes lie on the floor, and a loop of red string lies round some of them'),
    'vi': dict(play='Chiếc tủ có một trăm cánh cửa đóng. Chỉ ngăn 26 mở, giọt nước ngồi trong ấy. Phía trên tủ có hình cái bút và số 64', strips='Các dải giấy mười ô nối đuôi nhau: 1 đến 10, 11 đến 20, dải thứ ba chạy ra ngoài mép tranh. Bên dưới, ba dải xếp dải nọ dưới dải kia: 1 đến 10, 11 đến 20, 21 đến 30',
               cross='Năm ngăn xếp thành hình chữ thập. Ngăn ở giữa ghi số 45, bốn ngăn xung quanh còn trống', shoes='Bảy đôi giày bảy màu', strings='Bảy xâu, mỗi xâu mười chiếc cúc, bên cạnh là hai chiếc cúc rời', potatoes='Rất nhiều củ khoai tây nằm trên sàn, một vòng dây đỏ nằm quanh mấy củ'),
}


def strip(s, x, y, first, size, text):
    """A strip of paper with ten numbers."""
    for j in range(10):
        s.rect(x + size * j, y, size, size, CREAM, DARK, 1.2)
        s.text(x + size * (j + .5), y + size * .5 + text * .36, str(first + j), size=text, bold=True)
    s.rect(x, y, 10 * size, size, 'none', DARK, 2.6)


def draw(lang, t, num):
    # 1: the still picture of the play
    s = Sheet(640, 720)
    s.rect(0, 0, 640, 720, WALL)
    s.add(pen(285, 38, 1))
    s.text(372, 48, '64', size=40, bold=True)
    s.rect(13, 73, 614, 634, WOOD, DARK, 2.5, r=6)
    for n in range(1, 101):
        row, column = divmod(n - 1, 10)
        x, y = 20 + 60 * column, 80 + 62 * row
        s.rect(x + 2, y + 2, 56, 58, OPEN if n == 26 else CREAM, DARK, 1.2, r=4)
        if n != 26:
            s.dot(x + 48, y + 32, DARK, 2.6)
    s.add(drop(20 + 60 * 5 + 30, 80 + 62 * 2 + 41, .78))
    s.text(20 + 60 * 5 + 30, 80 + 62 * 2 + 21, '26', size=21, bold=True)
    s.save('01', lang, t['play'])

    # 2: the strips
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    for i in range(3):
        strip(s, 10 + 324 * i, 18, 10 * i + 1, 32, 19)
    s.arrow(350, 62, 350, 108, '#c2410c', 4, head=16)
    for i in range(3):
        strip(s, 50, 124 + 64 * i, 10 * i + 1, 60, 27)
    s.save('02', lang, t['strips'])

    # 3: the cross
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, WALL)
    for i, row in enumerate(CROSS):
        for j, n in enumerate(row):
            if n:
                s.rect(200 + 100 * j, 15 + 100 * i, 100, 100, CREAM, DARK, 4, r=5)
    s.text(350, 182, '45', size=46, bold=True)
    s.save('03', lang, t['cross'])

    # 4: pairs of shoes
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#abc98d')
    for i, colour in enumerate(PAIRS):
        x, y = (62 + 170 * i, 70) if i < 4 else (147 + 170 * (i - 4), 200)
        s.add(shoe(x, y, 1, colour), shoe(x + 50, y + 50, 1, colour))
    s.save('04', lang, t['shoes'])

    # 5: strings and loose buttons
    s = Sheet(700, 310)
    s.rect(0, 0, 700, 310, WALL)
    s.rect(26, 14, 478, 12, WOOD, DARK, 1.6, r=4)
    for i in range(STRINGS):
        x = 56 + 70 * i
        s.line(x, 22, x, 298, INK, 1.8)
        for j in range(10):
            s.add(button(x, 46 + 26.5 * j, 12, COLOURS[(3 * i + j * (1 + i % 3)) % 8]))
    for x, y, colour in ((578, 226, '#cf4a3c'), (646, 254, '#3f78b5')):
        s.add(button(x, y, 17, colour))
    s.save('05', lang, t['strings'])

    # 6: potatoes
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, '#e9dcc0')
    for x, y, turn in PLACES:
        s.add(potato(x, y, turn))
    loop(s, *RING)
    s.save('06', lang, t['potatoes'])


both(draw, TEXT)
