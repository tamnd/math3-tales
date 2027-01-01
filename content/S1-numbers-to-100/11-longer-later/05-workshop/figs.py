"""The pictures of the workshop of S1, Chapter 11: Carla's clock with a sign, a clock of two paper plates, the path of the seven days, and the puzzles.

The lengths and the times are data. The asserts work out which ribbon is the longest, how many shoes fill the bench, and which clock shows half past seven.
"""
from math import cos, pi, sin

import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD, clock
from sheet import Sheet, both

RIBBONS = [('#cf4a3c', 200, 500), ('#3f78b5', 60, 400), ('#5f8f5b', 300, 560)]      # colour, left end, right end
LENGTHS = [b - a for _, a, b in RIBBONS]
assert LENGTHS == [300, 340, 260]                                                  # the blue one is the longest, and the green one ends furthest to the right
assert max(b for _, _, b in RIBBONS) == RIBBONS[2][2]

SHOE, HOLE, BENCH = 80, 40, 560
assert 5 * SHOE + 4 * HOLE == BENCH == 7 * SHOE                                    # five shoes with four holes, or seven shoes without a hole

CLOCKS = [('A', 7, 0), ('B', 8, 30), ('C', 7, 30), ('D', 6, 30)]
assert [name for name, *time in CLOCKS if time == [7, 30]] == ['C']

MEETINGS = [m for m in range(0, 720, 60) if (m / 2) % 360 == (m * 6) % 360]
assert MEETINGS == [0]                                                             # of all the full hours, both hands lie on one number only at twelve
assert (4 * 60 + 30 - 2 * 60) / 60 == 2.5                                          # from two o'clock to half past four the long hand goes round two times and a half
MOVES = 6
assert MOVES == 2 * 3 and MOVES + 1 == 7                                           # from Monday to Sunday there are six moves, three for each player

DAYS = dict(en='Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split(), vi=['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy', 'Chủ nhật'])


def shoe(x, y, length, colour):
    """A shoe from the side that stands on y. Its heel is exactly at x and its toe exactly at x + length."""
    k = length / 100
    return (f'<g transform="translate({x:.1f} {y}) scale({k:.3f})" stroke="{INK}" stroke-width="{2.2 / k:.2f}" stroke-linejoin="round"><path d="M2 -6 V-44 Q2 -50 8 -50 H36 Q40 -36 62 -30 Q98 -24 98 -6 Z" fill="{colour}"/>'
            f'<path d="M1 0 V-8 H99 V0 Z" fill="#fffdf7"/><path d="M42 -37 l9 -8 M51 -33 l8 -8 M60 -30 l7 -7" fill="none" stroke="#fffdf7" stroke-width="5" stroke-linecap="round"/></g>')


def plate(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r * .64:.0f}" fill="none" stroke="#cfc8b8" stroke-width="2"/>'


def hand(x, y, length, width, colour, turn=0, cut=False):
    """A paper hand whose hole is at (x, y). cut: only its outline, to be cut out."""
    look = f'fill="none" stroke="{colour}" stroke-width="3" stroke-dasharray="7 5"' if cut else f'fill="{colour}"'
    return f'<path transform="translate({x} {y}) rotate({turn})" d="M{-width / 2} 12 V{-length + width} L0 {-length} L{width / 2} {-length + width} V12 Z" {look} stroke-linejoin="round"/>'


def roll(x, y, state):
    """A roll on a plate: whole, bitten, or only crumbs."""
    g = f'<ellipse cx="{x}" cy="{y}" rx="82" ry="18" fill="#fff" stroke="{INK}" stroke-width="2"/><ellipse cx="{x}" cy="{y - 2}" rx="54" ry="9" fill="#efe9da"/>'
    if state == 'crumbs':
        return g + ''.join(f'<circle cx="{x + a}" cy="{y + b}" r="{c}" fill="#b9783a"/>' for a, b, c in ((-34, -2, 3), (-20, 3, 2.4), (-8, -4, 3.4), (4, 2, 2.4), (17, -3, 3), (30, 2, 2.6), (41, -3, 2.2)))
    body = f'M{x - 54} {y - 8} Q{x - 58} {y - 60} {x} {y - 62} Q{x + 58} {y - 60} {x + 54} {y - 8} Q{x} {y + 6} {x - 54} {y - 8} Z'
    if state == 'bitten':
        body = f'M{x - 54} {y - 8} Q{x - 58} {y - 60} {x - 4} {y - 62} q-8 12 8 18 q-6 12 9 17 q-5 11 7 15 q-3 8 2 12 Q{x - 20} {y + 1} {x - 54} {y - 8} Z'
    g += f'<path d="{body}" fill="#d99a4a" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"/><path d="M{x - 36} {y - 42} l12 13 M{x - 18} {y - 51} l12 14" stroke="{DARK}" stroke-width="2.5" stroke-linecap="round"/>'
    return g + (f'<path d="M{x + 2} {y - 53} l12 14 M{x + 22} {y - 49} l12 13" stroke="{DARK}" stroke-width="2.5" stroke-linecap="round"/>' if state == 'whole' else '')


TEXT = {
    'en': dict(sign='Carla\'s clock shows two o\'clock. Under it hangs a sign, and a black cat sits beside it', words='BACK SOON', make='A paper plate with twelve numbers, a second plate with the outlines of two hands, and the finished clock at ten o\'clock',
               path='Seven stones in a row from Monday to Sunday. A lemon lies on Monday', ribbons='Three ribbons on a board. The red one starts in the middle, the blue one at the left, and the green one ends furthest to the right',
               bench='A bench with five shoes on it, and there is a hole between each two shoes', rolls='Three plates: A has only crumbs, B has a whole roll, C has a bitten roll', clocks='Four clocks A, B, C and D with different hands'),
    'vi': dict(sign='Đồng hồ của bác Carla chỉ 2 giờ đúng. Bên dưới treo một tấm biển, cạnh đó có chú mèo đen ngồi', words='CHỜ MỘT LÁT', make='Một chiếc đĩa giấy có mười hai số, chiếc đĩa thứ hai vẽ hình hai chiếc kim, và chiếc đồng hồ làm xong chỉ 10 giờ đúng',
               path='Bảy viên đá xếp hàng từ Thứ Hai đến Chủ nhật. Một quả chanh nằm ở Thứ Hai', ribbons='Ba dải ruy băng trên tấm ván. Dải đỏ bắt đầu ở giữa, dải xanh dương bắt đầu bên trái, dải xanh lá thò ra xa nhất bên phải',
               bench='Chiếc ghế dài có năm chiếc giày xếp bên trên, giữa hai chiếc giày có một chỗ hở', rolls='Ba chiếc đĩa: A chỉ còn vụn bánh, B có chiếc bánh mì nguyên, C có chiếc bánh mì cắn dở', clocks='Bốn chiếc đồng hồ A, B, C, D có kim khác nhau'),
}


def draw(lang, t, num):
    # 1: the clock and the sign
    s = Sheet(700, 380)
    s.rect(0, 0, 700, 380, '#5b8dc0')
    for x in range(0, 700, 50):
        s.line(x, 0, x, 380, '#3f78b5', 2)
    s.rect(0, 346, 700, 34, WOOD)
    s.line(0, 346, 700, 346, DARK, 2.5)
    s.add(clock(350, 142, 128, 2, 0))
    s.path('M268 300 L350 276 L432 300', stroke=DARK, width=3, opacity=0)
    s.rect(250, 296, 200, 42, CREAM, DARK, 2.5, r=5)
    s.text(350, 325, t['words'], size=24, bold=True)
    s.add(kit.cat(560, 346, 1.5, '#26241f', -1))
    s.save('01', lang, t['sign'])

    # 2: two plates make one clock
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#cba06b')
    for x in (118, 350, 582):
        s.add(plate(x, 125, 104))
    for x in (118, 582):
        for n in range(1, 13):
            a = n * pi / 6
            s.text(round(x + 85 * sin(a), 1), round(125 - 85 * cos(a) + 7, 1), str(n), size=21, bold=True)
    s.add(hand(310, 150, 52, 20, RUST, cut=True), hand(380, 176, 104, 15, INK, cut=True))
    s.add(hand(582, 125, 42, 16, RUST, 300), hand(582, 125, 70, 10, INK, 0), f'<circle cx="582" cy="125" r="7" fill="{GOLD}" stroke="{INK}" stroke-width="2"/>')
    s.save('02', lang, t['make'])

    # 3: the path of the days
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#a9c58f')
    s.path('M50 130 H650', stroke='#d9c99c', width=34, opacity=0, extra='stroke-linecap="round"')
    x = 4
    for i, day in enumerate(DAYS[lang]):
        wide = 108 if i == 2 else 92                                               # Wednesday is the longest word
        s.rect(x, 102, wide, 56, '#f6e3a2' if i == 6 else CREAM, DARK, 2.5, r=18)
        s.text(x + wide / 2, 136, day, size=18)
        x += wide + 5
    s.add(f'<path d="M20 78 Q24 58 48 58 Q72 58 79 74 L87 78 L79 84 Q72 98 48 98 Q26 98 20 78 Z" fill="#f2d33c" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"/><path d="M36 69 q10 -5 20 -2" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>')
    s.save('03', lang, t['path'])

    # 4: three ribbons
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#f6efe0')
    for (colour, a, b), y in zip(RIBBONS, (36, 96, 156), strict=True):
        s.rect(a, y, b - a, 36, colour, INK, 2)
        s.line(a + 8, y + 8, b - 8, y + 8, '#fff', 2)
    s.save('04', lang, t['ribbons'])

    # 5: the bench with holes
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 230, '#dff0f4')
    s.rect(0, 190, 700, 40, '#a9c58f')
    for x in (110, 560):
        s.rect(x, 128, 30, 76, DARK, INK, 2)
    s.rect(70, 108, BENCH, 24, WOOD, INK, 2)
    for i in range(5):
        s.add(shoe(70 + i * (SHOE + HOLE), 107, SHOE, '#3f93ad'))
    s.save('05', lang, t['bench'])

    # 6: three plates
    s = Sheet(700, 180)
    s.rect(0, 0, 700, 180, '#cba06b')
    for x, name, state in ((120, 'A', 'crumbs'), (350, 'B', 'whole'), (580, 'C', 'bitten')):
        s.add(roll(x, 100, state))
        s.text(x, 158, name, size=26, bold=True)
    s.save('06', lang, t['rolls'])

    # 7: four clocks
    s = Sheet(700, 220)
    s.rect(0, 0, 700, 220, '#f6efe0')
    for i, (name, hour, minute) in enumerate(CLOCKS):
        x = 92 + 172 * i
        s.add(clock(x, 92, 78, hour, minute))
        s.text(x, 206, name, size=26, bold=True)
    s.save('07', lang, t['clocks'])


both(draw, TEXT)
