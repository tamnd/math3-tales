"""The pictures of S1 2.1: four crates with lanterns, a dot for each lantern, and then one sign for all of them.

LANTERNS has the number in each crate. The dots are drawn from it, and DIGITS has each sign as the way of a brush with its starting point.
"""
import kit
from landing import CREAM, DARK, INK, RUST, WOOD, boat, cloud, foam, harbour, waves
from sheet import Sheet, both

LANTERNS = [7, 3, 9, 5]                                                            # the crates on the landing, from the left
SIGNS = [5, 9, 3, 7]                                                               # the same crates in the picture with the signs, in another order
PAINT = '#1f5f8b'

# loose places for the dots in a square of 100 x 100
DOTS = {
    7: [(20, 22), (52, 16), (82, 28), (34, 50), (66, 54), (22, 80), (74, 84)],
    3: [(28, 30), (70, 46), (40, 78)],
    9: [(16, 18), (48, 14), (82, 20), (30, 44), (62, 42), (86, 52), (16, 72), (46, 76), (78, 84)],
    5: [(24, 22), (70, 18), (48, 50), (20, 78), (80, 74)],
}

# a digit in a box of 60 x 100: the ways of the brush, the first of them begins at the starting point
DIGITS = {
    1: ['M14 26 L36 4 V98'],
    2: ['M8 28 C8 -6 56 -4 54 28 C52 54 22 74 6 97 H56'],
    3: ['M8 15 C18 -4 54 0 52 25 C50 43 36 47 24 47 C42 46 58 55 56 74 C53 102 14 106 4 82'],
    4: ['M38 3 L5 66 H58', 'M42 40 V98'],
    5: ['M14 4 L11 46 C26 34 56 38 56 68 C56 102 16 106 4 84', 'M14 4 H52'],
    6: ['M46 4 C20 14 5 42 6 68 C7 108 56 108 56 72 C56 42 14 40 7 66'],
    7: ['M6 5 H56 L24 98'],
    8: ['M50 18 C42 -5 8 -1 10 24 C12 48 56 50 56 75 C55 106 5 106 5 75 C5 50 50 46 50 18'],
    9: ['M54 24 C48 -6 6 -3 6 30 C6 62 50 58 54 24 C57 54 52 82 32 98'],
}

assert len(LANTERNS) == 4 and sorted(LANTERNS) == sorted(SIGNS) == [3, 5, 7, 9]
assert all(len(DOTS[n]) == len(set(DOTS[n])) == n for n in LANTERNS)
assert all(abs(a[0] - b[0]) + abs(a[1] - b[1]) > 24 for n in LANTERNS for a in DOTS[n] for b in DOTS[n] if a != b)
assert sorted(DIGITS) == list(range(1, 10))


def start(n):
    """Where the brush begins."""
    x, y = DIGITS[n][0][1:].split(' ')[:2]
    return float(x), float(y)


def digit(n, x, y, k=1.0, colour=PAINT, width=11, halo='', turned=False):
    """The digit n in a box of 60 k x 100 k with its upper left corner at (x, y). turned: as a print on a shirt shows it."""
    place = f'translate({x + 60 * k} {y}) scale({-k} {k})' if turned else f'translate({x} {y}) scale({k})'
    ways = ' '.join(DIGITS[n])
    return (f'<g transform="{place}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + (f'<path d="{ways}" stroke="{halo}" stroke-width="{width + 9}"/>' if halo else '') + f'<path d="{ways}" stroke="{colour}" stroke-width="{width}"/></g>')


def lantern(x, y, k=1.0):
    """A lantern 30 x 50 times k; (x, y) is the middle of its base."""
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M-9 -38 C-9 -54 9 -54 9 -38" fill="none"/><rect x="-13" y="-34" width="26" height="28" rx="4" fill="#fbdc86"/>'
            '<path d="M0 -12 C-7 -18 -3 -24 0 -29 C4 -23 7 -18 0 -12 Z" fill="#e58a2e" stroke="none"/><path d="M-15 -34 H15 L9 -41 H-9 Z M-15 -6 H15 V0 H-15 Z" fill="#cf4a3c"/></g>')


def board(x, y, size, colour='#dcbb8c'):
    """The side of a crate: three planks in a frame."""
    a = size / 3
    return (f'<g stroke="{DARK}" stroke-linejoin="round"><rect x="{x}" y="{y}" width="{size}" height="{size}" rx="5" fill="{colour}" stroke-width="3.5"/>'
            f'<path d="M{x + 3} {y + a:.1f} H{x + size - 3} M{x + 3} {y + 2 * a:.1f} H{x + size - 3}" stroke-width="1.4" opacity=".55"/></g>')


def dots(n, x, y, size, r):
    """One dot of paint for each lantern on a board of this size."""
    return ''.join(f'<circle cx="{x + a * size / 100:.1f}" cy="{y + b * size / 100:.1f}" r="{r}" fill="{PAINT}"/>' for a, b in DOTS[n])


def quay(s, y):
    """The landing from near by: sky, sea, and the boards from y down."""
    s.rect(0, 0, s.w, s.h, '#dff0f4')
    s.add(cloud(150, 46), cloud(520, 60, .8))
    s.rect(0, y - 90, s.w, 90, '#9dcbd8')
    waves(s, [(60, y - 60), (300, y - 50), (560, y - 64), (430, y - 26), (180, y - 24)])
    s.rect(0, y, s.w, s.h - y, WOOD)
    s.line(0, y, s.w, y, DARK, 2.5)
    for k, x in enumerate(range(-60, s.w + 60, 90)):
        s.line(x + 40 - k * 2, y, x, s.h, DARK, 1.3)


def brush(x, y, turn=0, k=1.0):
    """A brush whose wet tip is at (x, y)."""
    return f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"><path d="M0 0 Q-9 -10 -6 -22 H6 Q9 -10 0 0 Z" fill="{PAINT}"/><rect x="-7" y="-31" width="14" height="9" fill="#c3d0d6"/><path d="M-4 -31 L-3 -78 H3 L4 -31 Z" fill="#e6c774"/></g>'


def pot(x, y, k=1.0):
    return (f'<g transform="translate({x} {y}) scale({k})" stroke="{INK}" stroke-width="2"><path d="M-24 -40 V0 H24 V-40 Z" fill="#c3d0d6"/><ellipse cy="-40" rx="24" ry="8" fill="{PAINT}"/><path d="M8 -34 Q12 -18 16 -33 Z" fill="{PAINT}" stroke="none"/></g>')


TEXT = {
    'en': dict(dab='An open crate with lanterns, a lid with dots of paint beside it, and Oliver with a brush', far='Professor Abel sits in a boat and looks up at four crates with dots on the landing',
               nine='A board with nine dots, and Alice, who paints one large sign on a crate', match='Four boards with dots above, and four crates with one sign each below', lean='A crate with a wet 3, and Oliver, whose shirt shows the 3 the wrong way round',
               mirror='Oliver stands before a tall mirror with the print on his shirt', flour='A tray with flour in which the signs from 1 to 9 are written, each with a red point where the finger begins'),
    'vi': dict(dab='Một thùng mở nắp có đèn lồng, bên cạnh là chiếc nắp có những chấm sơn, Oliver cầm chổi', far='Giáo sư Abel ngồi trong thuyền, nhìn lên bốn chiếc thùng có chấm sơn trên bến',
               nine='Một tấm ván có chín chấm, bên cạnh Alice đang sơn một chữ số lớn lên thùng', match='Bên trên là bốn tấm ván có chấm, bên dưới là bốn chiếc thùng, mỗi thùng một chữ số', lean='Một chiếc thùng có số 3 còn ướt, áo Oliver in số 3 bị ngược',
               mirror='Oliver đứng trước tấm gương cao, trên áo có hình in', flour='Một khay bột viết các chữ số từ 1 đến 9, mỗi chữ số có một chấm đỏ ở chỗ bắt đầu'),
}


def oliver_with_print(x, y, k):
    """Oliver with the print of the 3 on his shirt: the wrong way round for everybody who stands before him."""
    return f'<g transform="translate({x} {y})">{kit.person("oliver", 0, 0, k, 1, 52)}{digit(3, -11.5 * k, -80 * k, .36 * k, PAINT, 15, CREAM, turned=True)}</g>'


def draw(lang, t, num):
    # 1: one dot for each lantern, and one is missing
    s = Sheet(700, 400)
    quay(s, 250)
    n, size = LANTERNS[0], 220
    s.add(f'<rect x="50" y="120" width="{size}" height="{size}" rx="5" fill="#8a6238" stroke="{DARK}" stroke-width="7"/>')
    places = [(80 + 53 * i, 212) for i in range(4)] + [(107 + 53 * i, 322) for i in range(3)]
    painted = [(330 + a - 50, b - 20) for a, b in places[:-1]]
    assert len(places) == n and len(painted) == n - 1                              # one lantern has no dot yet
    for y in (214, 324):
        s.rect(54, y, size - 8, 7, WOOD, DARK, 1.2)
    for x, y in places:
        s.add(lantern(x, y, 1.15))
    s.add(board(330, 120, size))
    for x, y in painted:
        s.dot(x, y, PAINT, 13)
    s.add(kit.person('oliver', 634, 372, 1.45, -1, 20), brush(555, 284, 18, 1.0), pot(584, 384, .9))
    s.save('01', lang, t['dab'])

    # 2: the crates from the water
    s = Sheet(700, 430)
    harbour(s, sun=(640, 44), ends=False)
    for i, k in enumerate(LANTERNS):
        x = 118 + 130 * i
        s.add(board(x, 78, 92), dots(k, x, 78, 92, 5.4))
    s.add(kit.person('oliver', 56, 172, .82, 1, -75), kit.person('alice', 660, 172, .82, -1))
    hull = '<path d="M-42 -4 H42 Q36 22 22 22 H-22 Q-36 22 -42 -4 Z" fill="#fff" stroke="#7d8790" stroke-width="2" stroke-linejoin="round"/><path d="M-40 3 H40" stroke="#dfe7ea" stroke-width="2.5"/>'
    s.add(f'<g transform="rotate(-5 350 350)">{boat("white", 372, 356, 0, 1.9)}{kit.person("abel", 326, 376, 1.1, 1, 62)}<g transform="translate(372 356) scale(1.9)">{hull}</g></g>', foam(372, 380, 90))
    for x in (236, 500):
        s.path(f'M{x} 318 q-8 18 0 36 M{x + 14} 326 q-6 12 0 22', stroke='#fff', width=3.4, opacity=0, extra='stroke-linecap="round"')
    s.save('02', lang, t['far'])

    # 3: one sign for nine dots
    s = Sheet(700, 400)
    quay(s, 250)
    s.add(board(40, 130, 210), dots(9, 40, 130, 210, 11), board(300, 90, 260), digit(9, 385, 120, 1.9, PAINT, 12))
    a, b = start(9)
    s.dot(385 + 1.9 * a, 120 + 1.9 * b, RUST, 13)
    s.arrow(385 + 1.9 * a, 120 + 1.9 * b, 385 + 1.9 * (a - 13), 120 + 1.9 * (b - 20), RUST, 6, head=20)
    s.add(kit.person('alice', 626, 372, 1.5, -1, 8), brush(447, 306, 76, 1.5), pot(592, 388, .9))
    s.save('03', lang, t['nine'])

    # 4: which sign belongs to which dots
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#eef5ee')
    s.rect(0, 352, 700, 68, WOOD)
    s.line(0, 352, 700, 352, DARK, 2.5)
    for i, (up, down) in enumerate(zip(LANTERNS, SIGNS, strict=True)):
        x = 42 + 164 * i
        s.add(board(x, 24, 124), dots(up, x, 24, 124, 7.5), board(x, 230, 124), digit(down, x + 35, 246, .9, PAINT, 12))
    s.save('04', lang, t['match'])

    # 5: Oliver has leaned on the wet three
    s = Sheet(700, 440)
    quay(s, 300)
    s.add(board(60, 130, 260), digit(3, 136, 168, 1.85, PAINT, 12))
    for x, y, h in ((240, 334, 26), (164, 348, 18)):
        s.line(x, y, x, y + h, PAINT, 5)
    s.add(oliver_with_print(520, 420, 3.1))
    s.save('05', lang, t['lean'])

    # 6: the mirror turns the print round
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#f6ead2')
    for x in range(35, 700, 70):
        s.line(x, 0, x, 372, '#eeddba', 10)
    s.rect(0, 372, 700, 58, '#c9a06c')
    s.line(0, 372, 700, 372, DARK, 2)
    s.rect(408, 24, 236, 366, '#8a6238', DARK, 3, r=18)
    s.rect(424, 40, 204, 334, '#dfeef2', DARK, 2, r=10)
    me = oliver_with_print(0, 0, 2.5)
    s.add(f'<g transform="translate(200 404)">{me}</g>', f'<g transform="translate(526 372) scale(-.95 .95)">{me}</g>')
    s.path('M444 92 L484 52 M444 124 L516 52', stroke='#fff', width=6, opacity=0, extra='stroke-linecap="round" opacity=".7"')
    s.save('06', lang, t['mirror'])

    # 7: the tray with flour
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#ecd2a8')
    s.rect(20, 18, 660, 384, '#8fa3ad', INK, 2.5, r=26)
    s.rect(38, 36, 624, 348, '#fdf8ec', '#6f808a', 1.5, r=16)
    head = {1: (16, -16), 2: (5, -18), 3: (12, -12), 4: (-9, 18), 5: (-1.5, 21), 6: (-17, 11), 7: (22, 0), 8: (-9, -15), 9: (-7, -17)}
    for n in range(1, 10):
        row, column = (0, n - 1) if n <= 5 else (1, n - 6)
        x, y, k = (74 if row == 0 else 134) + 122 * column, 60 + 172 * row, 1.28
        s.add(digit(n, x, y, k, '#b98f5e', 12))
        a, b = start(n)
        px, py, (dx, dy) = x + k * a, y + k * b, head[n]
        s.arrow(px, py, px + 1.55 * dx, py + 1.55 * dy, RUST, 4, head=12)
        s.dot(px, py, RUST, 9)
    s.save('07', lang, t['flour'])


both(draw, TEXT)
