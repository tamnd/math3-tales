"""The pictures of the workshop of S1 Chapter 2: the ferry under its awning, the ferry cards, and the picture puzzles.

Front bench first: n passengers sit on the seats 1 to n. Each answer of a picture puzzle is counted here.
"""
import kit
from landing import CRATE, CREAM, DARK, INK, RUST, WOOD, cloud, duck, ferry, goose, head, jetty, jump, stack, waves
from sheet import Sheet, both

PAINT, FREE, CHALK = '#1f5f8b', '#a97f4c', '#fffdf7'                             # an empty seat is bare wood
HATS = ('#cf4a3c', '#3f78b5', '#edc03e', '#8161ab', '#4f9a5b', '#d98a4a', '#4a5560', '#cf4a3c', '#3f78b5', '#edc03e')   # the passenger on seat 1, 2, ...
LOOK = dict(A=8, B=4, C=9)                                                         # puzzle 1: three ferries
TURNED = (4, 7)                                                                    # puzzle 2: painted the wrong way round
BOARD = [('duck', 3), ('fish', 0), ('goose', None)]                              # puzzle 3: one zero and one empty line
STAIRS, TOWERS = [5, 4, None, 2, 1], dict(A=4, B=2, C=3)                           # puzzle 4: which tower fits
CAT = 7                                                                            # puzzle 5: the post of the cat
MORE = 8                                                                           # puzzle 6: one more than the number of Alice
ALL, SEEN = 9, 7                                                                   # puzzle 7: Carla says nine, and the fog hides the others
STRIPES = 18                                                                       # of the awning: too many to be taken for seats
BACK = 7                                                                           # the card that lies on its face

# a digit in a box of 60 x 100: the ways of the brush, the first of them begins at the starting point
DIGITS = {
    1: ['M14 26 L36 4 V98'],
    2: ['M8 28 C8 -6 56 -4 54 28 C52 54 22 74 6 97 H56'],
    3: ['M8 15 C18 -4 54 0 52 25 C50 43 36 47 24 47 C42 46 58 55 56 74 C53 102 14 106 4 82'],
    4: ['M42 3 L5 68 H58', 'M42 3 V98'],
    5: ['M14 4 L11 46 C26 34 56 38 56 68 C56 102 16 106 4 84', 'M14 4 H52'],
    6: ['M46 4 C20 14 5 42 6 68 C7 108 56 108 56 72 C56 42 14 40 7 66'],
    7: ['M6 5 H56 L24 98'],
    8: ['M50 18 C42 -5 8 -1 10 24 C12 48 56 50 56 75 C55 106 5 106 5 75 C5 50 50 46 50 18'],
    9: ['M54 24 C48 -6 6 -3 6 30 C6 62 50 58 54 24 C57 54 52 82 32 98'],
}

assert sorted(DIGITS) == list(range(1, 10)) and len(HATS) == 10
assert [k for k, n in LOOK.items() if n > 5] == ['A', 'C'] and [n - 5 for n in LOOK.values() if n > 5] == [3, 4]
assert STAIRS[1] - 1 == STAIRS[3] + 1 == TOWERS['C'] == 3
assert 10 - CAT == 3 and ALL - SEEN == 2 and MORE - 2 == 6 and 10 - 3 == 7


def digit(n, x, y, k=1.0, colour=PAINT, width=11, halo='', turned=False):
    """The digit n in a box of 60 k x 100 k with its upper left corner at (x, y). turned: as a print on a shirt shows it."""
    place = f'translate({x + 60 * k} {y}) scale({-k} {k})' if turned else f'translate({x} {y}) scale({k})'
    ways = ' '.join(DIGITS[n])
    return (f'<g transform="{place}" fill="none" stroke-linecap="round" stroke-linejoin="round">'
            + (f'<path d="{ways}" stroke="{halo}" stroke-width="{width + 9}"/>' if halo else '') + f'<path d="{ways}" stroke="{colour}" stroke-width="{width}"/></g>')


def board(x, y, size, colour='#dcbb8c'):
    """The side of a crate: three planks in a frame."""
    a = size / 3
    return (f'<g stroke="{DARK}" stroke-linejoin="round"><rect x="{x}" y="{y}" width="{size}" height="{size}" rx="5" fill="{colour}" stroke-width="3.5"/>'
            f'<path d="M{x + 3} {y + a:.1f} H{x + size - 3} M{x + 3} {y + 2 * a:.1f} H{x + size - 3}" stroke-width="1.4" opacity=".55"/></g>')


def water(s):
    s.rect(0, 0, s.w, s.h, '#9dcbd8')
    waves(s, [(x, y) for x, y in ((40, 40), (210, 28), (430, 36), (620, 60), (20, 200), (655, 210), (70, 350), (280, 372), (500, 366), (630, 340)) if y < s.h - 8])


def passenger(x, y, k, number):
    return head(x, y, k, 0, HATS[number - 1])


def ferry_with(s, x, y, k, n):
    """A ferry with n passengers, front bench first."""
    ferry(s, x, y, k, range(1, n + 1), passenger, FREE)


def platform(s, x, y, k):
    """Carla on her small platform at the back of a ferry(x, y, k), from above, with the long oar."""
    s.add(f'<rect x="{x - 34 * k:.1f}" y="{y + 54 * k:.1f}" width="{56 * k:.1f}" height="{62 * k:.1f}" rx="{10 * k:.1f}" fill="{WOOD}" stroke="{DARK}" stroke-width="2.5"/>')


def carla(s, x, y, k):
    cx, cy = x - 12 * k, y + 85 * k
    s.line(cx + 16 * k, cy + 2 * k, cx - 48 * k, cy + 104 * k, DARK, 5 * k)
    s.add(f'<ellipse cx="{cx - 46 * k:.1f}" cy="{cy + 100 * k:.1f}" rx="{6 * k:.1f}" ry="{15 * k:.1f}" transform="rotate(32 {cx - 46 * k:.1f} {cy + 100 * k:.1f})" fill="{WOOD}" stroke="{DARK}" stroke-width="2"/>'
          f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{13 * k:.1f}" ry="{19 * k:.1f}" fill="#1f6f8f" stroke="{INK}" stroke-width="2"/><circle cx="{cx + 12 * k:.1f}" cy="{cy + 13 * k:.1f}" r="{4.5 * k:.1f}" fill="#b98058"/>'
          f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{11.5 * k:.1f}" fill="#fff" stroke="{INK}" stroke-width="2"/><path d="M{cx + 10 * k:.1f} {cy - 8 * k:.1f} Q{cx + 19 * k:.1f} {cy} {cx + 10 * k:.1f} {cy + 8 * k:.1f} Z" fill="{INK}"/>')


def pail(x, y, k=1.0):
    """The bucket of the professor in chalk, with a fish in it, as Carla draws it in 2.2."""
    return (f'<g transform="translate({x} {y}) scale({k})" fill="none" stroke="{CHALK}" stroke-width="2.4" stroke-linejoin="round"><path d="M-42 -20 L-32 32 H32 L42 -20 Z"/><path d="M-42 -20 C-36 -44 36 -44 42 -20"/>'
            f'<g transform="translate(-2 5) scale(.72)"><path d="M-26 0 C-12 -20 14 -20 24 0 C14 20 -12 20 -26 0 Z M24 0 L40 -13 V13 Z"/><circle cx="-13" cy="-4" r="2" fill="{CHALK}"/></g></g>')


def awning(s, x, y, k):
    """The striped cloth over both benches: nobody can see who sits there."""
    w = 290 * k / STRIPES
    for i in range(STRIPES):
        a = x + 8 * k + w * i
        s.path(f'M{a:.1f} {y + 4 * k:.1f} H{a + w:.1f} V{y + 158 * k:.1f} Q{a + w / 2:.1f} {y + 176 * k:.1f} {a:.1f} {y + 158 * k:.1f} Z', fill=('#f7f3e8', '#cf4a3c')[i % 2], stroke=DARK, width=1.8)
    s.line(x + 8 * k, y + 80 * k, x + 298 * k, y + 80 * k, DARK, 2)                 # the ridge of the cloth


def card(s, x, y, n=None, u=23):
    """A ferry card of 5 x 2 squares, 128 x 92: n of them have a dot, the lower row first. None is a card from behind, with an empty line for its number."""
    w, h = 128, 92
    s.rect(x, y, w, h, CREAM if n is not None else '#e6c774', INK, 2.2, r=8)
    if n is None:
        s.line(x + 40, y + 70, x + w - 40, y + 70, INK, 2.4)
        return
    for i in range(10):
        row, column = divmod(i, 5)
        a, b = x + (w - 5 * u) / 2 + u * column, y + h / 2 - u * row
        s.rect(a, b, u, u, '#fff', INK, 1.5)
        if i < n:
            s.dot(a + u / 2, b + u / 2, RUST, 8.5)


TEXT = {
    'en': dict(rain='A ferry from above in the rain: a striped awning covers all the seats, and Carla stands behind it with the oar', cards='Eleven ferry cards with two rows of five squares and red dots, and one of them lies on its face',
               three='Three ferries from above, A, B and C, with passengers on the seats', signs='The signs from 1 to 9 on nine boards, and some of them are painted the wrong way round', board='A slate with a duck, a bucket with a fish and a goose, and a line for a number beside each',
               stairs='Euclid at the top of stairs of crates with a gap, and beside them three towers A, B and C', jetty='The jetty with a number only on the first post and on the last one, and Euclid on a post between them', think='Alice stands on a post with a question mark; the post before it has an empty sign, and the next one has an 8', fog='A ferry from above: a white cloud of fog hides three seats of the bench behind'),
    'vi': dict(rain='Con đò trong mưa nhìn từ trên xuống: tấm bạt kẻ sọc che kín các chỗ ngồi, bác Carla cầm mái chèo đứng phía sau', cards='Mười một tấm thẻ đò, mỗi tấm hai hàng năm ô có chấm đỏ, riêng một tấm nằm sấp',
               three='Ba con đò A, B, C nhìn từ trên xuống, trên ghế có khách', signs='Chín tấm ván viết các chữ số từ 1 đến 9, trong đó có chữ số viết ngược', board='Tấm bảng đen vẽ con vịt, cái xô có con cá và con ngỗng, cạnh mỗi hình là một dòng để ghi số',
               stairs='Mèo Euclid trên đỉnh cầu thang thùng có một chỗ hổng, bên cạnh là ba chồng thùng A, B, C', jetty='Cầu tàu chỉ ghi số ở cọc đầu và cọc cuối, mèo Euclid ngồi trên một chiếc cọc ở giữa', think='Alice đứng trên chiếc cọc có dấu hỏi; cọc phía trước để biển trống, cọc phía sau ghi số 8', fog='Con đò nhìn từ trên xuống: một đám sương trắng che mất ba chỗ ở hàng ghế sau'),
}


def draw(lang, t, num):
    # 1: the ferry in the rain
    s = Sheet(700, 400)
    water(s)
    platform(s, 150, 62, 1.5)
    ferry_with(s, 150, 62, 1.5, 0)
    awning(s, 150, 62, 1.5)
    carla(s, 150, 62, 1.5)
    for i in range(46):
        x, y = (i * 137 + 20) % 690, (i * 89 + 14) % 380
        if not 90 < x < 650 or not 50 < y < 330:
            s.line(x, y, x - 5, y + 15, '#4f8ea3', 2.4)
    s.save('01', lang, t['rain'])

    # 2: the ferry cards from 0 to 10, and one of them from behind
    s = Sheet(700, 326)
    s.rect(0, 0, 700, 326, '#ecd2a8')
    order = [0, 1, 2, 3, 4, 5, 6, None, 8, 9, 10]
    assert [BACK if n is None else n for n in order] == list(range(11))
    places = [(12 + 137 * i, 12) for i in range(5)] + [(12 + 137 * i, 117) for i in range(5)] + [(286, 222)]
    for n, (x, y) in zip(order, places, strict=True):
        card(s, x, y, n)
    s.save('02', lang, t['cards'])

    # 3: three ferries, one breath for each
    s = Sheet(700, 200)
    s.rect(0, 0, 700, 200, '#9dcbd8')
    waves(s, [(20, 176), (190, 186), (330, 176), (420, 188), (560, 180), (650, 168)])
    for i, (name, n) in enumerate(LOOK.items()):
        ferry_with(s, 16 + 232 * i, 20, .62, n)
        s.text(16 + 232 * i + 102, 164, name, size=28, bold=True)
    s.save('03', lang, t['three'])

    # 4: two signs are painted the wrong way round
    s = Sheet(700, 130)
    s.rect(0, 0, 700, 130, '#dff0f4')
    s.rect(0, 100, 700, 30, WOOD, DARK, 2)
    for n in range(1, 10):
        x = 12 + 76 * (n - 1)
        s.add(board(x, 30, 70), digit(n, x + 17, 35, .6, PAINT, 11, CREAM, turned=n in TURNED))
    s.save('04', lang, t['signs'])

    # 5: one zero and one empty line
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#bcd6a0')
    s.rect(150, 14, 400, 332, '#35504b', DARK, 10, r=8)
    for i, (what, n) in enumerate(BOARD):
        y = 112 + 106 * i
        s.add({'duck': duck(280, y - 8, 1.1), 'fish': pail(280, y - 40, 1.15), 'goose': goose(280, y - 2, .84)}[what])
        s.line(400, y, 490, y, '#fffdf7', 3)
        if n is not None:
            s.text(445, y - 10, str(n), colour='#fffdf7', size=62, bold=True)
    s.save('05', lang, t['board'])

    # 6: which tower fits into the gap
    k = 1.0
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, '#dff0f4')
    s.add(cloud(470, 50, .8))
    s.rect(0, 300, 700, 50, WOOD, DARK, 2)
    for i, n in enumerate(STAIRS):
        x = 18 + (CRATE * k + 4) * i
        s.add(stack(x, 300, n, k)) if n else s.line(x + 2, 302, x + 44, 302, RUST, 6, '9 7')
    s.add(kit.cat(18 + CRATE / 2, 300 - CRATE * STAIRS[0], .9, '#26241f', 1))
    for i, (name, n) in enumerate(TOWERS.items()):
        x = 360 + 110 * i
        s.add(stack(x, 300, n, k, '#edc03e'))
        s.text(x + 23, 334, name, colour='#fff', size=28, bold=True)
    s.save('06', lang, t['stairs'])

    # 7: under which number does the cat sit
    s = Sheet(700, 230)
    s.rect(0, 0, 700, 100, '#dff0f4')
    s.rect(0, 100, 700, 130, '#9dcbd8')
    s.add(cloud(250, 40, .8))
    at = jetty(s, 56, 130, 60, 10, labels={0, 10})
    s.add(kit.cat(at(CAT), 117, 1.0, '#26241f', -1))
    s.save('07', lang, t['jetty'])

    # 8: the number of Alice, one before the 8
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 150, '#dff0f4')
    s.rect(0, 150, 700, 180, '#9dcbd8')
    s.add(cloud(120, 54, .9), cloud(600, 84, .7))
    waves(s, [(50, 176), (590, 170), (40, 300), (620, 290)])
    at = jetty(s, -50, 200, 200, 4, labels=False, shore=False)
    for n, word in ((1, ''), (2, '?'), (3, str(MORE))):
        s.rect(at(n) - 34, 222, 68, 76, CREAM, DARK, 2.5, r=8)
        s.text(at(n), 278, word, size=52, bold=True)
    s.add(kit.person('alice', at(2), 186, 1.2, 1, 20))
    jump(s, at(2) + 46, at(3) - 4, 184, 44)
    s.save('08', lang, t['think'])

    # 9: nine in all, and fog over the bench behind
    s = Sheet(700, 400)
    water(s)
    platform(s, 150, 62, 1.5)
    ferry_with(s, 150, 62, 1.5, ALL)
    carla(s, 150, 62, 1.5)
    s.path('M372 190 Q338 186 344 150 Q340 112 376 110 Q388 66 434 80 Q464 48 504 76 Q552 62 566 102 Q606 104 602 146 Q606 188 568 190 Z', fill='#fff', stroke='#b7c6cc', width=2)
    s.path('M384 158 q14 -12 28 0 t28 0 M478 120 q14 -12 28 0 t28 0 M500 164 q12 -10 24 0 t24 0', stroke='#b7c6cc', width=3, opacity=0, extra='stroke-linecap="round"')
    s.save('09', lang, t['fog'])


both(draw, TEXT)
