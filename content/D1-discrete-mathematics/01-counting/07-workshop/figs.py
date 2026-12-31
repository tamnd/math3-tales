"""The four pictures of the workshop of D1 Chapter 1: nine cups, the tray of beans, and handfuls of two and of four things."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import TRAY, WISHES, N, margins

TEXT = {
    'en': dict(
        row='row', column='column', down='upside down', up='standing up', move=['spoon in', 'cork in', 'spoon out'],
        titles=['Nine cups in a ring, upside down, with the numbers 1 to 9. Dashed circles stand round the cups 1 and 4. On the right a cup upside down and a cup standing up',
                'A tray with four rows and five columns of beans. The row sums are 9, 11, 10, 11 and the column sums 8, 8, 9, 7, 9',
                'Four trays: empty, with a spoon, with a spoon and a cork, with a cork. Arrows lead from one to the next',
                'Sixteen boxes with all handfuls of spoon, cork, walnut and button, sorted by their number of things']),
    'vi': dict(
        row='hàng', column='cột', down='úp', up='ngửa', move=['thìa vào', 'nút bần vào', 'thìa ra'],
        titles=['Chín cái cốc úp thành vòng tròn, mang số từ 1 đến 9. Quanh cốc 1 và cốc 4 có vòng nét đứt. Bên phải là một cái cốc úp và một cái cốc ngửa',
                'Khay đậu có bốn hàng và năm cột. Tổng các hàng là 9, 11, 10, 11, tổng các cột là 8, 8, 9, 7, 9',
                'Bốn cái khay: trống, có thìa, có thìa và nút bần, có nút bần. Mũi tên đi từ khay này sang khay kế tiếp',
                'Mười sáu ô với mọi nắm của thìa, nút bần, quả óc chó và cúc áo, xếp theo số thứ có trong nắm']),
}


def cup(s, x, y, up=False):
    """A cup upside down, or standing up with its opening above."""
    top, low = (17, 12) if up else (12, 17)
    s.add(f'<path d="M{x - low:.1f} {y + 17:.1f} L{x - top:.1f} {y - 17:.1f} H{x + top:.1f} L{x + low:.1f} {y + 17:.1f} Z" fill="#fff" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
    if up:
        s.add(f'<ellipse cx="{x:.1f}" cy="{y - 17:.1f}" rx="17" ry="5" fill="#8a4b20" stroke="{INK}" stroke-width="2"/>')


def ring(t):
    s = Sheet(700, 360)
    s.add('<ellipse cx="350" cy="180" rx="250" ry="150" fill="#c79a63" stroke="#6d4f30" stroke-width="3"/>')
    for k in range(1, N + 1):
        a = 2 * pi * (k - 1) / N
        x, y = 350 + 195 * sin(a), 178 - 106 * cos(a)
        if k in WISHES[0]:
            s.ring(x, y, 34, 32, ORANGE, 3.5)
        cup(s, x, y)
        s.text(x, y + 9, str(k), bold=True, size=18)
    cup(s, 640, 34)
    s.text(640, 72, t['down'], size=15, bold=True)
    cup(s, 640, 300, True)
    s.text(640, 338, t['up'], size=15, bold=True)
    return s


def beans(t):
    s, w, h, x0, y0 = Sheet(700, 310), 86, 54, 130, 40
    for j in range(5):
        s.text(x0 + (j + .5) * w, y0 - 12, f"{t['column']} {j + 1}", bold=True)
    for i, r in enumerate(TRAY):
        s.text(x0 - 14, y0 + (i + .5) * h + 6, f"{t['row']} {i + 1}", at='end', bold=True)
        for j, v in enumerate(r):
            s.rect(x0 + j * w, y0 + i * h, w, h, SAND, GREY, 1.5)
            for k in range(v):
                x, y = x0 + (j + .5) * w + 22 * (k - (v - 1) / 2), y0 + (i + .5) * h + (5 if k % 2 else -4)
                s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="9" ry="6.5" transform="rotate({-25 + 40 * (k % 2)} {x:.1f} {y:.1f})" fill="#a8482f" stroke="{INK}" stroke-width="1.3"/>')
    rows, columns = margins(TRAY)
    for i, n in enumerate(rows):
        s.text(x0 + 5 * w + 28, y0 + (i + .5) * h + 7, str(n), bold=True, size=20, colour=BLUE)
    for j, n in enumerate(columns):
        s.text(x0 + (j + .5) * w, y0 + 4 * h + 32, str(n), bold=True, size=20, colour=ORANGE)
    return s


def thing(s, k, x, y):
    """1 a spoon, 2 a cork, 3 a walnut, 4 a button; about 26 wide."""
    draw = {1: '<ellipse cx="0" cy="-9" rx="6" ry="8" fill="#aab2ba"/><path d="M0 -1 V17" stroke-width="3.5"/>',
            2: '<path d="M-8 -12 H8 L6 12 H-6 Z" fill="#c79a63"/><path d="M-2 -5 h2 M2 3 h2 M-3 6 h2" stroke-width="1.5"/>',
            3: '<ellipse rx="11" ry="13" fill="#a87545"/><path d="M0 -13 V13 M-6 -6 q3 3 0 6 M6 -5 q-3 4 0 8" fill="none"/>',
            4: '<circle r="11" fill="#3f78b5"/><circle cx="-3" cy="-3" r="1.8" fill="#fff" stroke="none"/><circle cx="3" cy="-3" r="1.8" fill="#fff" stroke="none"/><circle cx="-3" cy="3" r="1.8" fill="#fff" stroke="none"/><circle cx="3" cy="3" r="1.8" fill="#fff" stroke="none"/>'}[k]
    s.add(f'<g transform="translate({x:.1f} {y:.1f})" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round">{draw}</g>')


def two(t):
    s = Sheet(700, 130)
    for i, hand in enumerate(((), (1,), (1, 2), (2,))):
        x = 20 + 180 * i
        s.rect(x, 30, 110, 70, SAND, GREY, 2, r=10)
        for k in hand:
            thing(s, k, x + 10 + 30 * k, 65)
        if i < 3:
            s.arrow(x + 116, 74, x + 174, 74, INK, 2.5)
            s.text(x + 145, 20, t['move'][i], size=15, bold=True)
    return s


def sixteen():
    s, hands = Sheet(700, 290), sorted((tuple(k + 1 for k in range(4) if b >> k & 1) for b in range(16)), key=lambda h: (len(h), h))
    for i, hand in enumerate(hands):
        x, y = 12 + 86 * (i % 8), 20 + 130 * (i // 8)
        s.rect(x, y, 76, 110, SAND, GREY, 1.6, r=8)
        for k in hand:
            thing(s, k, x + (22 if k % 2 else 54), y + (30 if k < 3 else 78))
    return s


def draw(lang, t, num):
    for i, s in enumerate((ring(t), beans(t), two(t), sixteen())):
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
