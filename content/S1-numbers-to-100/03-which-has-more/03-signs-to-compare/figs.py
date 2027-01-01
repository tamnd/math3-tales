"""The pictures of S1 3.3: two stacks of crates with a plank below and a plank on top, and Fifi, who runs down.

bench() calculates where the upper plank lies from the two numbers, and where both planks meet if one draws them on. So each picture is true.
"""
from math import atan2, cos, degrees, hypot, radians, sin

import kit
from landing import CRATE, CREAM, DARK, GOLD, INK, RUST, WOOD, crate, meadow, stack
from sheet import Sheet, both

FIRST, TURNED, LEVEL, ARMS = (7, 4), (4, 7), (5, 5), (5, 2)
FAR = 6.5                                                                          # from stack to stack, in crates: the same bench in each picture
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


def on_plank(x, y, turn, k):
    """Fifi on the plank. She looks straight at the reader, so that she does not tell to which side she will run."""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn:.1f}) scale({k})" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"><path d="M-15 -22 L-17 0 M15 -22 L17 0 M-7 -18 V0 M7 -18 V0" fill="none" stroke="#6b5a48" stroke-width="5"/>'
            '<path d="M-20 -24 C-22 -46 22 -46 20 -24 C18 -12 -18 -12 -20 -24 Z" fill="#f4ede0"/><path d="M6 -40 C20 -41 23 -26 17 -19 C9 -22 4 -32 6 -40 Z" fill="#c9a06c" stroke="none"/><path d="M-10 -36 Q0 -28 10 -36" fill="none" stroke="#3f8f5b" stroke-width="5"/>'
            f'<circle cy="-28" r="4" fill="{GOLD}"/><path d="M-6 -66 Q-9 -80 -19 -84 M6 -66 Q9 -80 19 -84" fill="none" stroke-width="2.8"/><path d="M-10 -62 Q-22 -66 -27 -57 Q-18 -53 -10 -56 Z M10 -62 Q22 -66 27 -57 Q18 -53 10 -56 Z" fill="#e6dac4"/>'
            f'<path d="M-11 -62 Q0 -71 11 -62 Q12 -50 7 -42 Q0 -35 -7 -42 Q-12 -50 -11 -62 Z" fill="#f4ede0"/><path d="M-3 -39 L0 -28 L3 -39" fill="#e6dac4"/><path d="M-5 -56 h.1 M5 -56 h.1" stroke-width="4"/><path d="M-2.500 -46 L0 -43.500 L2.500 -46" fill="none"/></g>')


def sign_arms(x, y, k, side):
    """Alice with both arms stretched to one side, one up and one down. side: 1 to the right, -1 to the left. They meet at her shoulder, like the two lines of the sign."""
    g = kit.person('alice', x, y, k, side, 24)
    sh, far = -68, 66
    dx, dy = far * cos(radians(24)), far * sin(radians(24))
    for up in (-1, 1):
        g += (f'<g transform="translate({x} {y}) scale({k * side} {k})" stroke-linecap="round"><path d="M5 {sh + 8} L{5 + dx:.1f} {sh + 8 + up * dy:.1f}" stroke="{CREAM}" stroke-width="12"/><path d="M5 {sh + 8} L{5 + dx:.1f} {sh + 8 + up * dy:.1f}" stroke="#d9a41c" stroke-width="9"/>'
              f'<circle cx="{5 + dx:.1f}" cy="{sh + 8 + up * dy:.1f}" r="6" fill="{kit.SKIN}"/></g>')
    return g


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
    'en': dict(first='A plank lies on the ground with a high stack of crates on its left end and a low stack on its right end, and a goat stands in the middle of a plank that goes from top to top', meet='The upper and the lower plank are drawn on to the right, and they meet in one point behind the low stack',
               slate='A slate with a seven, a sign that is wide at the seven and has its point at the four, and a four. Under each number is a stack of chalk crates', turned='Now the low stack is on the left and the high stack on the right, and the goat stands in the middle of the plank',
               wrong='Alice and Oliver look at the bench. The planks are wide apart at the right, but the sign on the slate beside them is wide at the left', right='The planks are drawn on to the left until they meet, and the sign on the slate has its point at the left too',
               level='Two stacks of five crates and a level plank on them, on which the goat stands still. A black cat sits on a crate beside them. On the slate stand a five, two level lines and a five', arms='Alice stands between a high stack of crates and a low one and stretches both arms to the high one, one arm up and one arm down',
               table='Two heaps of potatoes lie on a table, and two long wooden spoons lie side by side between them'),
    'vi': dict(first='Một tấm ván nằm dưới đất, đầu trái có chồng thùng cao, đầu phải có chồng thùng thấp, và chú dê đứng giữa tấm ván bắc từ chồng nọ sang chồng kia', meet='Tấm ván trên và tấm ván dưới vẽ dài thêm sang phải thì gặp nhau ở một điểm, phía sau chồng thùng thấp',
               slate='Bảng con có số bảy, số bốn, ở giữa là một dấu rộng về phía số bảy, nhọn về phía số bốn. Dưới mỗi số là một chồng thùng vẽ bằng phấn', turned='Bây giờ chồng thấp ở bên trái, chồng cao ở bên phải, chú dê đứng giữa tấm ván',
               wrong='Alice và Oliver nhìn cái ghế. Hai tấm ván rộng về bên phải, nhưng dấu trên bảng con lại rộng về bên trái', right='Hai tấm ván vẽ dài thêm sang trái thì gặp nhau, dấu trên bảng con cũng nhọn về bên trái',
               level='Hai chồng thùng, mỗi chồng năm chiếc, tấm ván bắc ở trên nằm ngang, chú dê đứng yên. Chú mèo đen ngồi trên một chiếc thùng bên cạnh. Trên bảng con có số năm, hai vạch nằm ngang, rồi lại số năm', arms='Alice đứng giữa một chồng thùng cao và một chồng thùng thấp, duỗi cả hai tay về phía chồng cao, một tay chếch lên, một tay chếch xuống',
               table='Trên bàn có hai đống khoai, ở giữa là hai chiếc thìa gỗ dài nằm cạnh nhau'),
}


def draw(lang, t, num):
    # 1: the bench
    s = Sheet(700, 430)
    meadow(s, 150)
    at, turn, _ = bench(s, 196, 196 + FAR * CRATE * .88, FIRST, 404, .88)
    s.add(kit.person('oliver', 86, 410, .84, 1, 30), kit.person('alice', 622, 410, .84, -1, 20))
    s.add(on_plank(*at(.5), turn, .95))
    s.save('01', lang, t['first'])

    # 2: the planks go on
    s = Sheet(700, 340)
    meadow(s, 120)
    at, turn, meet = bench(s, 46, 46 + FAR * CRATE * .74, FIRST, 310, .74, over=20)
    longer(s, at, 310 - 11 * .74 ** .5, meet, 1)
    s.add(kit.person('oliver', meet[0] + 46, 326, .9, -1, -58))
    assert meet[0] + 46 < 670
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
    at, turn, _ = bench(s, 196, 196 + FAR * CRATE * .88, TURNED, 404, .88)
    s.add(kit.person('oliver', 86, 410, .84, 1, -50), kit.person('alice', 622, 410, .84, -1, 30))
    s.add(on_plank(*at(.5), turn, .95))
    s.save('04', lang, t['turned'])

    # 5 and 6: the wrong sign and the right one
    for name, which, draw_on in (('05', '>', False), ('06', '<', True)):
        s = Sheet(700, 330)
        meadow(s, 120)
        at, turn, meet = bench(s, 452 - FAR * CRATE * .6, 452, TURNED, 306, .6, over=12)
        if draw_on:
            longer(s, at, 306 - 11 * .6 ** .5, meet, 0)
            assert meet[0] > 14
        else:
            s.add(kit.person('alice', 96, 314, 1.1, 1, 20), kit.person('oliver', 186, 314, 1.1, 1, None))
        assert (which == sign(*TURNED)) == draw_on
        slate(s, 597, 190, 178, 128, TURNED[0], which, TURNED[1], 74)
        s.save(name, lang, t['right' if draw_on else 'wrong'])

    # 7: five and five
    s = Sheet(700, 400)
    meadow(s, 150)
    at, turn, meet = bench(s, 196, 196 + FAR * CRATE * .88, LEVEL, 374, .88)
    assert turn == 0 and meet is None
    s.add(kit.person('oliver', 96, 380, .84, 1, 25), kit.person('alice', 566, 380, .84, -1, 20), crate(618, 380, .98), kit.cat(641, 336, .95, '#26241f', -1))
    s.add(on_plank(*at(.5), turn, .95))
    slate(s, 104, 74, 166, 112, LEVEL[0], sign(*LEVEL), LEVEL[1], 70)
    s.save('07', lang, t['level'])

    # 8: the sign with two arms
    s = Sheet(700, 360)
    meadow(s, 120)
    for x, n in ((96, ARMS[0]), (552, ARMS[1])):
        s.add(stack(x, 336, n, 1.1))
    s.add(sign_arms(372, 344, 1.9, -1 if ARMS[0] > ARMS[1] else 1))
    s.save('08', lang, t['arms'])

    # 9: two heaps, and the spoons are not laid yet
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#fbf3e2')
    s.add('<ellipse cx="350" cy="186" rx="342" ry="144" fill="#dcb98a"/><ellipse cx="350" cy="178" rx="342" ry="144" fill="#ecd2a8"/>')
    many, few = [(92, 122), (152, 108), (78, 184), (142, 170), (104, 242), (168, 228)], [(560, 148), (600, 194), (546, 212)]
    assert (len(many), len(few)) == (6, 3)
    for i, (x, y) in enumerate(many + few):
        s.add(potato(x, y, 1.0, 25 * (i * 3 % 7) - 60))
    for y in (260, 298):
        s.add(f'<g transform="translate(216 {y})" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"><path d="M30 0 H268" stroke-width="14"/><path d="M30 0 H268" stroke="#c98f4e" stroke-width="10"/><ellipse cx="16" rx="32" ry="17" fill="#c98f4e"/></g>')
    s.save('09', lang, t['table'])


def potato(x, y, k, turn):
    return (f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="2.2"><path d="M-25 3 C-28 -16 -6 -21 7 -17 S31 -8 27 6 S3 20 -8 17 S-24 15 -25 3 Z" fill="#b98f5e"/>'
            '<path d="M-10 -4 h4 M7 -7 h4 M3 6 h4 M15 1 h3" stroke-width="2.6" stroke-linecap="round"/></g>')


both(draw, TEXT)
