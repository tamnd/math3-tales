"""The pictures of S1 3.3: two stacks of crates with a plank below and a plank on top, and Fifi, who runs down.

bench() calculates where the upper plank lies from the two numbers, and where both planks meet if one draws them on. So each picture is true.
"""
from math import atan2, degrees, hypot

import kit
from landing import CRATE, CREAM, DARK, INK, RUST, WOOD, crate, fifi, meadow, stack
from sheet import Sheet, both

FIRST, TURNED, LEVEL = (7, 4), (4, 7), (5, 5)
CHALK, SLATE = '#fffdf7', '#3f4a4d'

assert sum(FIRST) == sum(TURNED) == sum(LEVEL) + 1                                 # two crates leave the seven, one of them goes to the four, one is left for Euclid
assert (FIRST[0] - 2, FIRST[1] + 1) == LEVEL


def sign(left, right):
    return '>' if left > right else '<' if left < right else '='


assert [sign(*pair) for pair in (FIRST, TURNED, LEVEL)] == ['>', '<', '=']


def bench(s, x1, x2, n, ground, k, over=34, cloth=False):
    """Stacks of n[0] and n[1] crates with their left sides at x1 and x2, on a plank on the ground, and a plank on top.
    Returns (at, turn, meet): at(t) is a place on the upper plank, turn its slope in degrees, meet the point where both planks would meet."""
    a = CRATE * k
    thick = 11 * k ** .5
    s.rect(x1 - over, ground - thick, x2 - x1 + a + 2 * over, thick, WOOD, DARK, 2, r=2)
    low = ground - thick
    for x, count in ((x1, n[0]), (x2, n[1])):
        s.add(stack(x, low, count, k))
    edge = a if n[0] > n[1] else 0 if n[0] < n[1] else a / 2                       # the plank lies on the corner that is lower down the slope
    (xa, ya), (xb, yb) = (x1 + edge, low - a * n[0]), (x2 + edge, low - a * n[1])
    length = hypot(xb - xa, yb - ya)
    c, d = (xb - xa) / length, (yb - ya) / length
    left = (xa - c * (over + edge), ya - d * (over + edge))
    right = (xb + c * (over + a - edge), yb + d * (over + a - edge))
    up = (d * thick, -c * thick)
    s.poly([left, right, (right[0] + up[0], right[1] + up[1]), (left[0] + up[0], left[1] + up[1])], fill=WOOD, stroke=DARK, width=2)
    at = lambda t: (left[0] + up[0] + t * (right[0] - left[0]), left[1] + up[1] + t * (right[1] - left[1]))     # noqa: E731
    meet = None
    if n[0] != n[1]:
        t = (low - left[1]) / (right[1] - left[1])
        meet = (left[0] + t * (right[0] - left[0]), low)
        assert (meet[0] > x2) == (n[0] > n[1])                                     # the planks meet behind the smaller stack
    return at, degrees(atan2(d, c)), meet


def on_plank(x, y, turn, k, look, step=False):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn:.1f})">{fifi(0, 0, k, look, step)}</g>'


def longer(s, at, low, meet, side):
    """Both planks drawn on with chalk until they meet. side: 1 to the right, 0 to the left."""
    x, y = at(side)
    for a, b in ((x, y), (x, low)):
        for colour, width, dash in ((CREAM, 10, ''), (RUST, 5, '2 12')):
            s.line(a, b, *meet, colour, width, dash)
    s.dot(*meet, CREAM, 11)
    s.dot(*meet, RUST, 8)


def chalk_sign(s, x, y, which, w=52, h=34, width=9):
    """One of the three signs, drawn like two planks; (x, y) is its middle."""
    if which == '=':
        for b in (-h * .36, h * .36):
            s.line(x - w / 2, y + b, x + w / 2, y + b, CHALK, width)
    else:
        side = 1 if which == '>' else -1
        s.poly([(x - side * w / 2, y - h / 2), (x + side * w / 2, y), (x - side * w / 2, y + h / 2)], stroke=CHALK, width=width, closed=False)


def slate(s, x, y, w, h, left, which, right, size=92):
    """Oliver's slate with two numbers and a sign between them; (x, y) is its middle."""
    s.rect(x - w / 2, y - h / 2, w, h, SLATE, WOOD, 11, r=8)
    s.text(x - w * .3, y + size * .35, str(left), colour=CHALK, size=size, bold=True)
    s.text(x + w * .3, y + size * .35, str(right), colour=CHALK, size=size, bold=True)
    chalk_sign(s, x, y, which, w * .2, size * .56, size * .1)


def pile(s, x, y, n, a=17):
    """A small stack of chalk crates on the slate."""
    for i in range(n):
        s.rect(x - a / 2, y - (i + 1) * a, a - 3, a - 3, 'none', CHALK, 2)


TEXT = {
    'en': dict(first='A plank lies on the ground with a high stack of crates on its left end and a low stack on its right end, and a goat stands on a plank that goes from top to top', meet='The upper and the lower plank are drawn on to the right, and they meet in one point behind the low stack',
               slate='A slate with a seven, a sign that is wide at the seven and has its point at the four, and a four. Under each number is a stack of chalk crates', turned='Now the low stack is on the left and the high stack on the right, and the goat stands at the upper end',
               wrong='The planks are wide apart at the right, but the sign on the slate beside them is wide at the left', right='The planks are drawn on to the left until they meet, and the sign on the slate has its point at the left too',
               level='Two stacks of five crates and a level plank on them, on which the goat stands still. A black cat sits on a crate beside them', table='Two long wooden spoons lie on a table, far apart beside a heap of potatoes and close together beside a small heap'),
    'vi': dict(first='Một tấm ván nằm dưới đất, đầu trái có chồng thùng cao, đầu phải có chồng thùng thấp, và chú dê đứng trên tấm ván bắc từ chồng nọ sang chồng kia', meet='Tấm ván trên và tấm ván dưới vẽ dài thêm sang phải thì gặp nhau ở một điểm, phía sau chồng thùng thấp',
               slate='Bảng con có số bảy, số bốn, ở giữa là một dấu rộng về phía số bảy, nhọn về phía số bốn. Dưới mỗi số là một chồng thùng vẽ bằng phấn', turned='Bây giờ chồng thấp ở bên trái, chồng cao ở bên phải, chú dê đứng ở đầu cao',
               wrong='Hai tấm ván rộng về bên phải, nhưng dấu trên bảng con lại rộng về bên trái', right='Hai tấm ván vẽ dài thêm sang trái thì gặp nhau, dấu trên bảng con cũng nhọn về bên trái',
               level='Hai chồng thùng, mỗi chồng năm chiếc, tấm ván bắc ở trên nằm ngang, chú dê đứng yên. Chú mèo đen ngồi trên một chiếc thùng bên cạnh', table='Hai chiếc thìa gỗ dài nằm trên bàn, cách xa nhau ở phía đống khoai nhiều, sát nhau ở phía đống khoai ít'),
}


def draw(lang, t, num):
    # 1: the bench
    s = Sheet(700, 430)
    meadow(s, 150)
    at, turn, _ = bench(s, 170, 490, FIRST, 404, .88)
    s.add(kit.person('oliver', 86, 410, .84, 1, 30), kit.person('alice', 622, 410, .84, -1, 20))
    s.add(on_plank(*at(.5), turn, .92, 1))
    s.save('01', lang, t['first'])

    # 2: the planks go on
    s = Sheet(700, 340)
    meadow(s, 120)
    at, turn, meet = bench(s, 50, 252, FIRST, 310, .74, over=20)
    longer(s, at, 310 - 11 * .74 ** .5, meet, 1)
    s.add(kit.person('oliver', meet[0] + 42, 326, .9, -1, -58))
    s.save('02', lang, t['meet'])

    # 3: the slate
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#fbf3e2')
    s.rect(60, 18, 580, 324, SLATE, WOOD, 15, r=10)
    for x, n in ((190, FIRST[0]), (510, FIRST[1])):
        s.text(x, 150, str(n), colour=CHALK, size=130, bold=True)
        pile(s, x, 318, n, 20)
    chalk_sign(s, 350, 104, sign(*FIRST), 130, 84, 13)
    s.save('03', lang, t['slate'])

    # 4: the stacks have changed sides
    s = Sheet(700, 430)
    meadow(s, 150)
    at, turn, _ = bench(s, 170, 490, TURNED, 404, .88)
    s.add(kit.person('oliver', 86, 410, .84, 1, -50), kit.person('alice', 622, 410, .84, -1, 30))
    s.add(on_plank(*at(.86), turn, .92, -1))
    s.save('04', lang, t['turned'])

    # 5 and 6: the wrong sign and the right one
    for name, which, draw_on in (('05', '>', False), ('06', '<', True)):
        s = Sheet(700, 330)
        meadow(s, 120)
        at, turn, meet = bench(s, 212, 346, TURNED, 306, .66, over=14)
        if draw_on:
            longer(s, at, 306 - 11 * .66 ** .5, meet, 0)
            assert meet[0] > 14
        assert (which == sign(*TURNED)) == draw_on
        slate(s, 566, 176, 232, 150, TURNED[0], which, TURNED[1])
        s.save(name, lang, t['right' if draw_on else 'wrong'])

    # 7: five and five
    s = Sheet(700, 400)
    meadow(s, 150)
    at, turn, meet = bench(s, 200, 440, LEVEL, 374, .88)
    assert turn == 0 and meet is None
    s.add(kit.person('oliver', 104, 380, .84, 1, 25), kit.person('alice', 548, 380, .84, -1, 20), crate(604, 380, .98), kit.cat(627, 336, .95, '#26241f', -1))
    s.add(on_plank(*at(.5), turn, .92, 1))
    s.save('07', lang, t['level'])

    # 8: now you
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#fbf3e2')
    s.add('<ellipse cx="350" cy="186" rx="342" ry="144" fill="#dcb98a"/><ellipse cx="350" cy="178" rx="342" ry="144" fill="#ecd2a8"/>')
    many, few = [(92, 122), (152, 108), (78, 184), (142, 170), (104, 242), (168, 228)], [(560, 148), (600, 194), (546, 212)]
    assert (len(many), len(few)) == (6, 3)
    for i, (x, y) in enumerate(many + few):
        s.add(potato(x, y, 1.0, 25 * (i * 3 % 7) - 60))
    for y1, y2 in ((88, 172), (272, 188)):
        turn = degrees(atan2(y2 - y1, 250))
        s.add(f'<g transform="translate(232 {y1}) rotate({turn:.1f})" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"><path d="M30 0 H268" stroke-width="14"/><path d="M30 0 H268" stroke="#c98f4e" stroke-width="10"/><ellipse cx="16" rx="32" ry="17" fill="#c98f4e"/></g>')
    s.save('08', lang, t['table'])


def potato(x, y, k, turn):
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2.2"><path d="M-25 3 C-28 -16 -6 -21 7 -17 S31 -8 27 6 S3 20 -8 17 S-24 15 -25 3 Z" fill="#b98f5e"/>'
            '<path d="M-10 -4 h4 M7 -7 h4 M3 6 h4 M15 1 h3" stroke-width="2.6" stroke-linecap="round"/></g>')


both(draw, TEXT)
