"""The pictures of S3 4.3: Mina's cloth with 10 rows of 10 products, and the crease from corner to corner.

A square of the cloth is (row, column), and its number is row times column. So the picture is the same in both languages. The fold is the mirror at the crease: (row, column) comes to lie on (column, row).
"""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from market import CREAM, DARK, INK, RUST, cloth, guest, hall, table
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from turning import above  # noqa: E402

N = 10
CELLS = {(r, c): r * c for r in range(1, N + 1) for c in range(1, N + 1)}
CREASE = {(n, n) for n in range(1, N + 1)}
PAIRS = {(r, c) for r, c in CELLS if r < c}                                        # one square of each pair: the one above the crease
TWINS = {(3, 5): '#f2c230', (4, 7): '#e2604f', (6, 9): '#5b8fd0'}                  # the three pairs with a colour
LINEN, BACK, WEAVE = '#f7efdc', '#e6d3b1', '#a88f63'
assert len(CELLS) == 100 and len(CREASE) == 10 and len(PAIRS) == 45 and len(PAIRS) + len(CREASE) == 55
assert all(CELLS[r, c] == CELLS[c, r] for r, c in CELLS)
for (r, c) in TWINS:
    assert {place for place, n in CELLS.items() if n == r * c} == {(r, c), (c, r)}  # 15, 28 and 54 stand only at these two places
assert [place for place, n in CELLS.items() if n == 49] == [(7, 7)]
HOME = 5

TEXT = {
    'en': dict(all='A cloth from above with ten rows of ten squares, and in each square a product; Alice, Oliver and Mina stand round it', pairs='The same cloth with a dotted line from the top left corner to the bottom right corner; the squares with 15, 28 and 54 have a colour on both sides of the line',
               fold='The lower left corner of the cloth has been lifted over the line, and its coloured squares come down on the coloured squares of the same number', crease='The open cloth; the ten squares through which the crease runs are coloured', left='The ten squares on the crease and the forty-five squares on one side of it have a colour, and the other side is pale',
               shawl='In the hall Mina wears the folded cloth round her shoulders, and Oliver and Alice stand beside the bare table with the cat', home='A sheet of paper with five rows of five squares, two rows of numbers already written, and a dotted line from corner to corner'),
    'vi': dict(all='Chiếc khăn nhìn từ trên xuống, có mười hàng, mỗi hàng mười ô, mỗi ô một tích; Alice, Oliver và bà Mina đứng quanh', pairs='Vẫn chiếc khăn ấy, có đường chấm từ góc trên bên trái xuống góc dưới bên phải; các ô số 15, 28 và 54 được tô màu ở cả hai phía',
               fold='Góc dưới bên trái của khăn được nhấc qua đường chấm, các ô màu úp xuống những ô cùng màu cùng số', crease='Chiếc khăn mở ra; mười ô có nếp gấp chạy qua được tô màu', left='Mười ô trên nếp gấp và bốn mươi lăm ô ở một phía được tô màu, phía kia để nhạt',
               shawl='Trong chợ, bà Mina quàng chiếc khăn đã gấp lên vai, Oliver và Alice đứng cạnh chiếc bàn trống cùng chú mèo', home='Tờ giấy có năm hàng, mỗi hàng năm ô, hai hàng đầu đã viết số, và một đường chấm nối hai góc'),
}


def woven(s, x, y, c, colour=None, show=None, pale=()):
    """The cloth with the corner of its first square at (x, y). Outside of it stand the numbers 1 to 10 of the rows and the columns."""
    s.rect(x - 7, y - 7, N * c + 14, N * c + 14, LINEN, WEAVE, 2.4, r=3)
    for i in range(N * 2 + 1):
        s.line(x + i * c / 2, y + N * c + 7, x + i * c / 2, y + N * c + 15, WEAVE, 2)
    for (row, column), n in CELLS.items():
        a, b = x + (column - 1) * c, y + (row - 1) * c
        place = (row, column)
        s.rect(a, b, c, c, (colour or {}).get(place, '#fffdf7'), WEAVE, 1.3, opacity=.45 if place in pale else 1)
        if show is None or place in show:
            s.text(a + c / 2, b + c / 2 + 6.5, n, size=18, bold=place in (colour or {}))
    for i in range(1, N + 1):
        s.text(x + (i - .5) * c, y - 15, i, '#7a4520', size=19, bold=True)
        s.text(x - 21, y + (i - .5) * c + 7, i, '#7a4520', size=19, bold=True)


def crease(s, x, y, c, n=N):
    """The crease from corner to corner. It leaves a gap at each number, so that one can read the ten numbers on it."""
    for i in range(n + 1):
        a, b = max(0, i - .22), min(n, i + .22)
        s.path(f'M{x + a * c:.1f} {y + a * c:.1f} L{x + b * c:.1f} {y + b * c:.1f}', stroke=RUST, width=5, extra='stroke-linecap="round"')


def both_sides(colours):
    return colours | {(c, r): colour for (r, c), colour in colours.items()}


def draw(lang, t, num):
    X, Y, C = 152, 54, 41
    side = N * C
    # 1: a hundred products
    s = Sheet(700, 530)
    cloth(s, '#cfe2e3')
    woven(s, X, Y, C)
    s.add(above('oliver', 66, 420, 1.15, -90), above('alice', 634, 150, 1.15, 90), above('mina', 634, 380, 1.15, 90))
    s.save('01', lang, t['all'])

    # 2: three pairs, and the line from corner to corner
    s = Sheet(700, 530)
    cloth(s, '#cfe2e3')
    woven(s, X, Y, C, both_sides(TWINS))
    crease(s, X, Y, C)
    s.add(above('oliver', 66, 440, 1.15, -90))
    s.save('02', lang, t['pairs'])

    # 3: the corner comes over
    s = Sheet(700, 530)
    cloth(s, '#cfe2e3')
    woven(s, X, Y, C, both_sides(TWINS), show=PAIRS | CREASE)
    s.poly([(X - 1, Y - 1), (X - 9, Y - 1), (X - 9, Y + side + 17), (X + side - 1, Y + side + 17), (X + side - 1, Y + side - 1)], fill='#cfe2e3')
    for i in range(1, N + 1):
        s.text(X - 21, Y + (i - .5) * C + 7, i, '#7a4520', size=19, bold=True)

    def flap(a, b, lift=-.42):
        """The point (a, b) below the crease, measured in squares, on its way to (b, a): lift -1 is flat on the table, lift 1 is on the other side."""
        m, d = (a + b) / 2, (b - a) / 2 * lift
        return X + (m + d) * C, Y + (m - d) * C
    s.poly([flap(0, 0, -.72), flap(0, N, -.72), flap(N, N, -.72)], fill='#000', opacity=.13)
    s.poly([flap(0, 0), flap(0, N), flap(N, N)], fill='#fffdf7', stroke=WEAVE, width=2.4)
    for i in range(1, N):
        s.line(*flap(0, i), *flap(i, i), WEAVE, 1)
        s.line(*flap(i, i), *flap(i, N), WEAVE, 1)
    for (r, c), colour in TWINS.items():                                            # the square in row c and column r comes over
        s.poly([flap(a, b) for a, b in ((r - 1, c - 1), (r, c - 1), (r, c), (r - 1, c))], fill=colour, stroke=INK, width=1.8)
        u, v = flap(r - .5, c - .5)
        s.add(f'<g transform="matrix(.71 .29 .29 .71 {u:.1f} {v:.1f})">')
        s.text(0, 7, r * c, size=20, bold=True)
        s.add('</g>')
    crease(s, X, Y, C)
    s.path(f'M{X + 20} {Y + 385} Q{X - 2} {Y + 330} {X + 56} {Y + 296}', stroke=RUST, width=6, extra='stroke-linecap="round"')
    s.poly([(X + 82, Y + 282), (X + 50, Y + 286), (X + 64, Y + 309)], fill=RUST)
    s.add(above('oliver', 66, 440, 1.15, -90))
    s.save('03', lang, t['fold'])

    # 4: ten squares on the crease
    s = Sheet(700, 530)
    cloth(s, '#cfe2e3')
    woven(s, X, Y, C, dict.fromkeys(CREASE, '#f2c230'))
    crease(s, X, Y, C)
    s.add(above('alice', 634, 150, 1.15, 90))
    s.save('04', lang, t['crease'])

    # 5: what is left
    s = Sheet(700, 530)
    cloth(s, '#cfe2e3')
    woven(s, X, Y, C, dict.fromkeys(CREASE, '#f2c230') | dict.fromkeys(PAIRS, '#bcd9a8'), show=PAIRS | CREASE, pale=set(CELLS) - PAIRS - CREASE)
    s.save('05', lang, t['left'])

    # 6: a cool evening
    s = Sheet(700, 420)
    hall(s, 290)
    table(s, 250, 384, 300, 96)
    s.add(kit.cat(206, 288, 1.15, '#26241f'), kit.person('alice', 452, 392, 1.5, 1, 15), kit.person('oliver', 60, 392, 1.5, 1, -62), guest('mina', 586, 392, 1.5, -1, -62, False))
    s.path('M552 268 Q586 284 618 262 L640 292 Q600 316 585 372 Q562 312 534 294 Z', fill=BACK, stroke=DARK, width=2.4)
    for a, b, colour in ((566, 290, '#f2c230'), (588, 306, '#e2604f'), (606, 288, '#5b8fd0')):
        s.rect(a - 6, b - 6, 12, 12, colour, INK, 1.4)
    s.save('06', lang, t['shawl'])

    # 7: at home
    s = Sheet(700, 400)
    cloth(s, '#ecd2a8')
    c, x, y = 62, 195, 45
    s.rect(x, y, HOME * c, HOME * c, '#fffdf7', INK, 2.4)
    for r in range(1, HOME + 1):
        for k in range(1, HOME + 1):
            s.rect(x + (k - 1) * c, y + (r - 1) * c, c, c, 'none', '#5d7f99', 1.5)
            if r <= 2:
                s.text(x + (k - .5) * c, y + (r - .5) * c + 9, r * k, size=26, bold=True)
    crease(s, x, y, c, HOME)
    s.add(f'<g transform="translate(560 300) rotate(-64)" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M0 -6 H150 L172 0 L150 6 H0 Z" fill="#e0a030"/><path d="M150 -6 L172 0 L150 6 Z" fill="{CREAM}"/><path d="M166 -2 L172 0 L166 2 Z" fill="{INK}"/></g>')
    s.save('07', lang, t['home'])


both(draw, TEXT)
