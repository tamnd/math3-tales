"""The pictures of the workshop of S1 Chapter 3: the bench for the play, two cards with dots, a prize, and four puzzles."""
from math import hypot

import kit
from landing import CREAM, DARK, INK, WOOD, duck, fifi, goose, harbour, meadow, stack
from sheet import Sheet, both

CHALK, SLATE, GREEN, EDGE = '#fffdf7', '#3f4a4d', '#3f8f5b', '#22573a'
STILL, CARDS = (3, 8), (4, 7)
HATS, DUCKS = 7, 8
COVERED = dict(A=(6, 3), B=(4, 4), C=(2, 5))
SIGNS = ((8, 3), (2, 6), (4, 4))
IN_LINE = ['duck', 'alice', 'euclid', 'goose', 'fifi']                             # from the lighthouse to the oak

assert DUCKS == HATS + 1                                                           # one duck has no hat, although the row of the hats is longer
assert IN_LINE.index('euclid') + 1 == IN_LINE[::-1].index('euclid') + 1 == 3       # third from each end
assert [a > b for a, b in COVERED.values()] == [True, False, False] and COVERED['B'][0] == COVERED['B'][1]


def plank(s, x1, x2, n, low, a, over=30, thick=10):
    """The upper plank on two stacks of n[0] and n[1] crates, a wide, with their left sides at x1 and x2. Returns its four corners."""
    edge = a if n[0] > n[1] else 0 if n[0] < n[1] else a / 2
    (xa, ya), (xb, yb) = (x1 + edge, low - a * n[0]), (x2 + edge, low - a * n[1])
    length = hypot(xb - xa, yb - ya)
    c, d = (xb - xa) / length, (yb - ya) / length
    left, right = (xa - c * (over + edge), ya - d * (over + edge)), (xb + c * (over + a - edge), yb + d * (over + a - edge))
    up = (d * thick, -c * thick)
    corners = [left, right, (right[0] + up[0], right[1] + up[1]), (left[0] + up[0], left[1] + up[1])]
    s.poly(corners, fill=WOOD, stroke=DARK, width=2)
    return corners


def hat(x, y, colour, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-17 -6 Q-18 -32 0 -32 Q18 -32 17 -6 Z" fill="{colour}"/>'
            f'<ellipse cy="-5" rx="32" ry="7" fill="{colour}"/><path d="M-17 -10 Q0 -4 17 -10" fill="none" stroke="{CREAM}" stroke-width="4.500"/></g>')


def card(s, x, y, n, k=1.0):
    """A card with the number n above n large dots, five in a row. (x, y) is its upper left corner; it is 250 x 170 times k."""
    s.rect(x, y, 250 * k, 170 * k, CREAM, DARK, 3, r=14)
    for i in range(n):
        row, column = divmod(i, 5)
        s.add(f'<circle cx="{x + k * (41 + 42 * column)}" cy="{y + k * (82 + 46 * row)}" r="{17 * k}" fill="#cf4a3c" stroke="{DARK}" stroke-width="2"/>')
    s.text(x + 125 * k, y + 38 * k, str(n), size=round(32 * k), bold=True)


TEXT = {
    'en': dict(bench='A low stack of crates on the left and a high stack on the right. The upper plank still lies in the grass, and Fifi stands between the stacks', cards='Two cards with red dots. One has four dots and the other one has seven',
               prize='A toy car with a green ribbon on its roof, and on the ribbon stands the number three', hats='Ducks stand close together in one row, and below them hats lie in a longer row with much room between them',
               cloth='Three benches, each with a red cloth that hangs over its two stacks, so that only the lowest crates can be seen. At A the upper plank slopes down to the right, at B it is level, and at C it slopes down to the left', slate='A slate with three pairs of numbers, 8 and 3, 2 and 6, 4 and 4, and an empty box between the two numbers of each pair',
               line='A duck, Alice, Euclid, a goose and Fifi stand in a line on the landing between the lighthouse and the oak'),
    'vi': dict(bench='Bên trái là chồng thùng thấp, bên phải là chồng thùng cao. Tấm ván trên còn nằm dưới cỏ, dê Fifi đứng giữa hai chồng', cards='Hai tấm thẻ vẽ chấm tròn đỏ. Thẻ này có bốn chấm, thẻ kia có bảy chấm',
               prize='Ô tô đồ chơi buộc dải ruy băng xanh trên nóc, trên ruy băng có số ba', hats='Đàn vịt đứng sát nhau thành một hàng, phía dưới là những chiếc mũ xếp thành hàng dài hơn, cái nọ cách cái kia một quãng',
               cloth='Ba cái ghế dài, khăn đỏ phủ lên hai chồng thùng, chỉ nhìn thấy chiếc thùng dưới cùng. Ở A tấm ván trên dốc xuống bên phải, ở B tấm ván nằm ngang, ở C tấm ván dốc xuống bên trái', slate='Bảng con có ba cặp số, 8 và 3, 2 và 6, 4 và 4, giữa hai số của mỗi cặp là một ô trống',
               line='Vịt, Alice, Euclid, ngỗng và dê Fifi đứng thành hàng trên bến, giữa ngọn hải đăng và cây sồi'),
}


def draw(lang, t, num):
    # 1: the still picture of the play
    s = Sheet(700, 410)
    meadow(s, 130)
    low, k = 344, .76
    s.rect(160, low, 380, 11, WOOD, DARK, 2, r=2)
    for x, n in ((200, STILL[0]), (464, STILL[1])):
        s.add(stack(x, low, n, k))
    s.add(f'<g transform="rotate(-2 350 388)"><rect x="130" y="380" width="440" height="11" rx="2" fill="{WOOD}" stroke="{DARK}" stroke-width="2"/></g>')
    s.add(fifi(350, low, .95, 1))
    s.save('01', lang, t['bench'])

    # 2: the two cards
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#ecd2a8')
    card(s, 60, 36, CARDS[0], 1.05)
    card(s, 378, 36, CARDS[1], 1.05)
    s.save('02', lang, t['cards'])

    # 3: the prize
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#f6ead0')
    s.rect(0, 250, 700, 80, '#d6b384')
    s.add(f'<g transform="translate(350 262) scale(2)" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"><path d="M-86 0 V-34 H-52 L-28 -72 H40 L64 -34 H86 V0 Z" fill="#edc03e"/><path d="M-40 -36 L-22 -64 H-26 H36 L54 -36 Z" fill="#dff0f4"/><circle cx="-50" cy="2" r="18" fill="{INK}"/><circle cx="50" cy="2" r="18" fill="{INK}"/><circle cx="-50" cy="2" r="6" fill="{CREAM}"/><circle cx="50" cy="2" r="6" fill="{CREAM}"/></g>')
    s.add(f'<g transform="translate(362 112)" stroke="{EDGE}" stroke-width="2.6" stroke-linejoin="round"><path d="M-38 6 V150 L0 126 L38 150 V6 Z" fill="{GREEN}"/><path d="M0 0 Q-40 -52 -76 -30 Q-88 2 -72 32 Q-36 38 0 0 Z M0 0 Q40 -52 76 -30 Q88 2 72 32 Q36 38 0 0 Z" fill="#5fb37c"/><circle r="15" fill="{GREEN}"/></g>')
    s.text(362, 216, '3', colour=CHALK, size=76, bold=True)
    s.save('03', lang, t['prize'])

    # 4: hats for ducks
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#dfeccf')
    for i in range(DUCKS):
        s.add(duck(133 + 62 * i, 106, .66, 1))
    for i in range(HATS):
        s.add(hat(52 + 99 * i, 206, ('#cf4a3c', '#3f78b5', '#8161ab')[i % 3], 1.05))
    s.save('04', lang, t['hats'])

    # 5: what is under the cloth?
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, '#dfeccf')
    a, low = 26, 222
    for i, (letter, n) in enumerate(COVERED.items()):
        x = 46 + 232 * i
        s.rect(x - 24, low, 192, 9, WOOD, DARK, 2, r=2)
        (x1, y1), (x2, y2), *_ = plank(s, x, x + 118, n, low, a, over=22, thick=9)
        at = lambda u: y1 + (y2 - y1) * (u - x1) / (x2 - x1)                       # noqa: E731, B023
        p, q = x - 5, x + 149
        s.add(stack(x, low, 1, a / 46), stack(x + 118, low, 1, a / 46))
        hem, step = low - 17, (q - p) / 6
        wave = ''.join(f' q{-step / 2:.1f} {11 if j % 2 else -7} {-step:.1f} 0' for j in range(6))
        s.path(f'M{p} {at(p) + 2:.1f} L{q} {at(q) + 2:.1f} Q{q + 7} {(at(q) + hem) / 2:.1f} {q + 3} {hem} {wave} Q{p - 5} {(at(p) + hem) / 2:.1f} {p} {at(p) + 2:.1f} Z', fill='#c65d4a', stroke=INK, width=2)
        for j in range(1, 6):                                                      # soft folds
            u = p + 3 + step * j
            top = at(u) + 9 + 7 * (j % 2)
            s.path(f'M{u:.1f} {top:.1f} Q{u + (5 if j % 2 else -5):.1f} {(top + hem) / 2:.1f} {u:.1f} {hem - 3}', stroke='#8f3b2e', width=2)
        s.text(x + 72, 278, letter, size=32, bold=True)
    s.save('05', lang, t['cloth'])

    # 6: the empty boxes
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#fbf3e2')
    s.rect(14, 14, 672, 202, SLATE, WOOD, 13, r=10)
    for i, (one, two) in enumerate(SIGNS):
        x = 130 + 220 * i
        s.text(x - 62, 138, str(one), colour=CHALK, size=70, bold=True)
        s.text(x + 62, 138, str(two), colour=CHALK, size=70, bold=True)
        s.add(f'<rect x="{x - 31}" y="84" width="62" height="62" rx="6" fill="none" stroke="{CHALK}" stroke-width="3" stroke-dasharray="7 6"/>')
    for x in (240, 460):
        s.line(x, 50, x, 180, '#7d8a8d', 2)
    s.save('06', lang, t['slate'])

    # 7: five in a line
    s = Sheet(700, 230)
    harbour(s, (560, 40))
    for i, who in enumerate(IN_LINE):
        x = 150 + 98 * i
        s.add(dict(duck=duck(x, 172, .95), alice=kit.person('alice', x, 172, .9), euclid=kit.cat(x, 172, 1.05, '#26241f', 1), goose=goose(x, 172, .8), fifi=fifi(x, 172, .95))[who])
    s.save('07', lang, t['line'])


both(draw, TEXT)
