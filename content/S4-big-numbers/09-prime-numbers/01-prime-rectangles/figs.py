"""The pictures of S4 9.1: seven patches from seven shirts, the twelve of yesterday, the tries, the scarf, one single patch, and the seven children.

Each of the seven patches has its own look, and keeps it in all pictures. The patches of picture 5 are out of the box of Nell, so they look different. Each group is drawn from (rows, patches in a row).
"""
# ruff: noqa: E501
import kit
from lighthouse import CREAM, DARK, GOLD, INK, WOOD, guest, rectangle, room, square
from sheet import BLUE, Sheet, both

SHIRTS = ('#d98a8a', '#7fa8c9', '#e6c774', '#8fbf9f', '#b39ac6', '#e3a46b', '#c9c2b2')   # one colour for each of the seven
THREAD = '#b0302a'
COUNT, TWELVE = len(SHIRTS), [(2, 6), (3, 4), (1, 12)]
assert COUNT == 7 and all(r * c == 12 for r, c in TWELVE)
assert [divmod(COUNT, r) for r in range(2, 7)] == [(3, 1), (2, 1), (1, 3), (1, 2), (1, 1)]

TEXT = {
    'en': dict(first='Nell stands at a table with seven patches of seven different shirts; Oliver and Alice look at them', twelve='Twelve patches laid in three ways: two rows of six, three rows of four, and one row of twelve',
               tries='Seven patches in two rows with one patch beside them, and seven patches in three rows with one patch beside them', turned='The seven patches as one lying row, and as seven rows with one patch in each; the stripes and the pocket lie on their side there',
               seams='One patch, two patches with a seam between them, and three patches with two seams', end='Seven children stand side by side and all wear the same long scarf round their necks, one patch for each; the smallest child has the patch with the pocket', six='A sheet of squared paper with one row of six squares and two rows of three squares; there is free space for five'),
    'vi': dict(first='Cô Nell đứng bên bàn có bảy ô vải cắt từ bảy chiếc áo; Oliver và Alice đứng nhìn', twelve='Mười hai ô vải xếp theo ba cách: hai hàng, mỗi hàng sáu ô; ba hàng, mỗi hàng bốn ô; và một hàng mười hai ô',
               tries='Bảy ô vải xếp thành hai hàng, bên cạnh còn một ô; bảy ô vải xếp thành ba hàng, bên cạnh còn một ô', turned='Bảy ô vải nằm thành một hàng dài, và bảy ô vải xếp thành bảy hàng, mỗi hàng một ô; ở đó các sọc và cái túi áo nằm nghiêng',
               seams='Một ô vải, hai ô vải có một đường khâu ở giữa, và ba ô vải có hai đường khâu', end='Bảy anh chị em đứng cạnh nhau, cùng quàng một chiếc khăn dài, mỗi người một ô; em nhỏ nhất có ô vải với cái túi áo', six='Tờ giấy kẻ ô có một hàng sáu ô tô màu và hai hàng, mỗi hàng ba ô tô màu; còn chỗ trống cho số năm'),
}


def nell(x, y, k, arm):
    """Nell with a pencil behind each ear. One of them looks out on the far side of her head."""
    hy = -119
    pencil = lambda a, b, c, d: f'<path d="M{a} {b} L{c} {d}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/><path d="M{a} {b} L{c} {d}" stroke="{GOLD}" stroke-width="3.6" stroke-linecap="round"/>'  # noqa: E731
    at = lambda g: f'<g transform="translate({x} {y}) scale({k})">{g}</g>'                                                                                                                                    # noqa: E731
    return at(pencil(12, hy - 2, 25, hy - 15)) + guest('nell', x, y, k, 1, arm) + at(pencil(-22, hy + 6, 1, hy - 7))


def sign(i):
    """The own sign of patch i, for a patch of 40 by 40."""
    return ('<path d="M10 20 H30 M10 13 H30 M10 27 H30" stroke="#fff" stroke-width="2.4"/>', '<circle cx="20" cy="20" r="5" fill="#fff"/>', '<path d="M12 12 L28 28 M28 12 L12 28" stroke="#fff" stroke-width="2.6"/>',
            '<path d="M13 10 V30 M20 10 V30 M27 10 V30" stroke="#fff" stroke-width="2.4"/>', '<path d="M20 11 L29 20 L20 29 L11 20 Z" fill="#fff"/>',
            '<circle cx="14" cy="14" r="3" fill="#fff"/><circle cx="26" cy="14" r="3" fill="#fff"/><circle cx="14" cy="26" r="3" fill="#fff"/><circle cx="26" cy="26" r="3" fill="#fff"/>',
            f'<path d="M11 13 H29 V24 L20 30 L11 24 Z" fill="#fffdf7" stroke="{INK}" stroke-width="1.6"/><path d="M11 17 H29" stroke="{INK}" stroke-width="1.4"/>')[i]


def patch(x, y, a, i, turn=0):
    """The patch of child i: its colour, a seam round it, and its own sign. The last one is from the youngest child and has a pocket."""
    u = a / 40
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({u:.3f}) rotate({turn} 20 20)"><rect x=".8" y=".8" width="38.4" height="38.4" fill="{SHIRTS[i]}" stroke="{INK}" stroke-width="1.6"/>{sign(i)}'
            f'<rect x="4.5" y="4.5" width="31" height="31" fill="none" stroke="{CREAM}" stroke-width="1.5" stroke-dasharray="5 3"/></g>')


def lay(s, x, y, rows, a, start=0, turn=0):
    """Put patches down from the left, full rows of the same length. Returns the number of the next patch."""
    i = start
    for r, n in enumerate(rows):
        for c in range(n):
            s.add(patch(x + c * a, y + r * a, a, i, turn))
            i += 1
    return i


def table(s, x, y, w, h=74):
    for u in (x + 16, x + w - 30):
        s.rect(u, y + 12, 14, h, WOOD, DARK, 2)
    s.rect(x, y, w, 15, WOOD, DARK, 2.2, r=3)


def cloth_top(s, colour='#ecd9bb'):
    """The top of the table from above."""
    s.rect(0, 0, s.w, s.h, colour)
    for y in range(46, s.h, 62):
        s.line(0, y, s.w, y, '#dcc49d', 1.8)


def seam(s, x, y, a):
    s.path(f'M{x} {y + 3} ' + ' '.join(f'L{x + (6 if k % 2 else -6)} {y + 3 + (a - 6) * (k + .5) / 9:.1f}' for k in range(9)) + f' L{x} {y + a - 3}', stroke=THREAD, width=3.4, opacity=0, extra='stroke-linejoin="round"')


def draw(lang, t, num):
    # 1: seven patches on the table
    s = Sheet(700, 400)
    room(s, 600, floor=262, window=(586, 120))
    s.add(nell(92, 372, 1.5, -28))
    table(s, 160, 296, 340)
    for i in range(COUNT):
        s.add(patch(176 + 44 * i, 246 + (4 if i % 2 else 0) - (0 if i % 3 else 3), 42, i))
    s.add(kit.person('alice', 560, 380, 1.35, -1, 10), kit.person('oliver', 650, 384, 1.35, -1, -50), )
    s.save('01', lang, t['first'])

    # 2: twelve patches in three ways
    s = Sheet(700, 330)
    cloth_top(s)
    for x, y, (r, c) in ((40, 34, TWELVE[0]), (430, 34, TWELVE[1]), (50, 240, TWELVE[2])):
        rectangle(s, x, y, c, r, 50, 'cloth')
    s.save('02', lang, t['twelve'])

    # 3: two rows, three rows
    s = Sheet(700, 290)
    cloth_top(s)
    a = 64
    for x, rows in ((44, 2), (430, 3)):
        each, left = divmod(COUNT, rows)
        y = 145 - rows * a / 2
        nxt = lay(s, x, y, [each] * rows, a)
        assert nxt + left == COUNT and left == 1
        s.add(f'<g transform="rotate(14 {x + each * a + 70} 145)">{patch(x + each * a + 38, 145 - a / 2, a, nxt)}</g>')
    s.line(350, 24, 350, 266, DARK, 2, '3 9')
    s.save('03', lang, t['tries'])

    # 4: the long row, and the seven rows of one
    s = Sheet(700, 440)
    cloth_top(s)
    a = 56
    assert lay(s, 40, 190, [COUNT], a) == lay(s, 560, 24, [1] * COUNT, a, turn=90) == COUNT   # the row stands on its end: its left end is on top
    s.save('04', lang, t['turned'])

    # 5: one patch, two patches, three patches
    s = Sheet(700, 210)
    cloth_top(s)
    a = 84
    for x, n in ((44, 1), (192, 2), (424, 3)):
        for c in range(n):
            s.add(square('cloth', x + c * a, 62, a, c + 5 * n))
        for k in range(1, n):
            seam(s, x + k * a, 62, a)
    s.save('05', lang, t['seams'])

    # 6: the seven children
    s = Sheet(700, 372)
    room(s, 600, floor=250, window=None)
    a, look = 88, ('oliver', 'alice', 'oliver', 'alice', 'alice', 'oliver', 'alice')
    size, hair = (1.72, 1.84, 1.56, 1.74, 1.66, 1.5, 1.34), ('#4a2f1d', '#c08a3a', '#2b211c', '#8a3b1e', '#2b211c', '#c08a3a', '#4a2f1d')
    coats = ('#4d7c5a', '#3f78b5', '#8161ab', '#b0524a', '#5b7f86', '#a8702f', '#7a4a72')
    x0 = (700 - COUNT * a) / 2
    assert min(size) == size[-1]                                              # the youngest child has the patch with the pocket
    chin = [352 - z * (69.5 if w == 'alice' else 83.5) for z, w in zip(size, look, strict=True)]
    joint = [chin[0] - 8] + [(p + q) / 2 - 8 for p, q in zip(chin, chin[1:], strict=False)] + [chin[-1] - 8]
    for i in range(COUNT):
        m, y = x0 + (i + .5) * a, chin[i]
        s.path(f'M{m - 42} {joint[i] + 6:.1f} Q{m} {y - 44:.1f} {m + 42} {joint[i + 1] + 6:.1f} V{y + 16:.1f} H{m - 42} Z', fill=SHIRTS[i], stroke=INK, width=2, opacity=1)   # the part behind the neck
        s.add(kit.person((look[i], dict(coat=coats[i], hair=hair[i])), m, 352, size[i], 1 if i < 4 else -1, -80))
    high = 46
    for i in range(COUNT):                                                   # the patch under each chin, from one shoulder to the other
        m, y, p, q = x0 + (i + .5) * a, chin[i] + 3, joint[i], joint[i + 1]
        s.path(f'M{m - a / 2} {p:.1f} C{m - 26} {p + 2:.1f} {m - 24} {y:.1f} {m} {y:.1f} C{m + 24} {y:.1f} {m + 26} {q + 2:.1f} {m + a / 2} {q:.1f} V{q + high:.1f} C{m + 24} {q + high + 6:.1f} {m + 18} {y + high + 6:.1f} {m} {y + high + 6:.1f} C{m - 18} {y + high + 6:.1f} {m - 24} {p + high + 6:.1f} {m - a / 2} {p + high:.1f} Z',
               fill=SHIRTS[i], stroke=INK, width=2, opacity=1, extra='stroke-linejoin="round"')
        s.add(f'<g transform="translate({m - 23:.1f} {y + 3:.1f}) scale(1.15)">{sign(i)}</g>')
    for k in range(1, COUNT):
        seam(s, x0 + k * a, joint[k], high)
    s.save('06', lang, t['end'])

    # 7: six squares on paper
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#e9ddc8')
    s.rect(20, 15, 660, 300, '#fffdf7', DARK, 2)
    a, x0, y0 = 42, 35, 39
    for c in range(16):
        s.line(x0 + c * a, 15, x0 + c * a, 315, '#a9c4d4', 1.4)
    for r in range(7):
        s.line(20, y0 + r * a, 680, y0 + r * a, '#a9c4d4', 1.4)
    for x, y, rows, n, colour in ((3, 1, 1, 6, '#8fbf9f'), (11, 0, 2, 3, '#8fbf9f')):
        assert rows * n == 6
        for r in range(rows):
            for c in range(n):
                s.rect(x0 + (x + c) * a, y0 + (y + r) * a, a, a, colour, INK, 2)
    for r, words in ((1, '6'), (4, '5')):
        s.text(x0 + 1.5 * a, y0 + r * a + 33, words, BLUE, size=36, bold=True)
    s.add(f'<g transform="translate(430 250) rotate(-38)"><path d="M0 0 L16 -8 H120 V8 H16 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/><path d="M0 0 L7 -3.5 V3.5 Z" fill="{INK}"/></g>')
    s.save('07', lang, t['six'])


both(draw, TEXT)
