"""The seven pictures of D11 12.5, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FIRST, LEFT, OLIVER, RIGHT, START, number, numbers

WOOD, STONE, DARK = '#d9c3a0', '#9aa3a8', '#39485a'
TEXT = {
    'en': dict(
        left='left table', right='right table', take=['take 1 or 2', 'take 1, 2 or 3'], oliver='Oliver', champion='the champion', pile='pile of {}', number='number {}', missing='missing: {}', alice='Alice',
        down='the number goes down', up='the number goes up', first='1', second='2', lefts='pebbles on the left', rights='pebbles on the right', ltake='left: take 1 or 2', rtake='right: take 1, 2 or 3',
        road=[('Good and good', 'can be either'), ('What does it look like?', 'a heap of 12.4'), ('The smallest missing', 'a number for each pile'), ('Number 0', 'the bad positions'), ('Equal numbers cancel', 'down, or up and back'), ('More tables', 'the sum without carrying')],
        titles=['Two small tables: on the left 5 pebbles, take 1 or 2, on the right 7 pebbles, take 1, 2 or 3',
                'Oliver’s game: 5 and 7, 3 and 7, 3 and 4, 1 and 4, 0 and 4, 0 and 3, 0 and 0',
                'From the pile of 2 arrows lead to the numbers 1 and 0, from the pile of 3 to the numbers 2 and 1',
                'The numbers 0, 1, 2, 0, 1, 2 for the left table and 0, 1, 2, 3, 0, 1, 2, 3 for the right table',
                'Two ladders twice: once both persons go down to the same step, once the champion goes up and Alice goes back at the same ladder',
                'A table of 6 rows and 8 columns with two numbers in each box, the twelve boxes with equal numbers are dark, an arrow leads from 5 and 7 to 5 and 6',
                'The steps of the tale: good and good, what does it look like, the smallest missing number, number 0, equal numbers cancel, more tables']),
    'vi': dict(
        left='bàn trái', right='bàn phải', take=['bốc 1 hoặc 2', 'bốc 1, 2 hoặc 3'], oliver='Oliver', champion='nhà vô địch', pile='đống {} viên', number='số {}', missing='còn thiếu: {}', alice='Alice',
        down='số nhỏ đi', up='số lớn lên', first='1', second='2', lefts='số sỏi bên trái', rights='số sỏi bên phải', ltake='trái: bốc 1 hoặc 2', rtake='phải: bốc 1, 2 hoặc 3',
        road=[('Thắng với thắng', 'có khi thắng, có khi thua'), ('Trông giống cái gì?', 'một đống như ở 12.4'), ('Số nhỏ nhất còn thiếu', 'mỗi đống một số'), ('Số 0', 'các thế thua'), ('Bằng nhau thì triệt tiêu', 'xuống, hoặc lên rồi về'), ('Nhiều bàn hơn', 'tổng Nim')],
        titles=['Hai chiếc bàn nhỏ: bên trái 5 viên sỏi, bốc 1 hoặc 2, bên phải 7 viên, bốc 1, 2 hoặc 3',
                'Ván của Oliver: 5 và 7, 3 và 7, 3 và 4, 1 và 4, 0 và 4, 0 và 3, 0 và 0',
                'Từ đống 2 viên có mũi tên tới số 1 và số 0, từ đống 3 viên có mũi tên tới số 2 và số 1',
                'Các số 0, 1, 2, 0, 1, 2 của bàn trái và 0, 1, 2, 3, 0, 1, 2, 3 của bàn phải',
                'Hai cặp thang: một lần cả hai người cùng đi xuống một bậc, một lần nhà vô địch đi lên và Alice đi trở về trên cùng một thang',
                'Bảng 6 dòng 8 cột, trong mỗi ô có hai số, mười hai ô có hai số bằng nhau màu sẫm, mũi tên đi từ 5 và 7 tới 5 và 6',
                'Các bước của truyện: thắng với thắng, trông giống cái gì, số nhỏ nhất còn thiếu, số 0, bằng nhau thì triệt tiêu, nhiều bàn hơn']),
}


def stone(s, x, y, r=9, fill=STONE):
    s.add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r * .78:.1f}" fill="{fill}" stroke="{INK}" stroke-width="1.3"/>')


def heap(s, x, y, n, r=9, fill=STONE):
    """n pebbles in rows, the widest row below. (x, y) is the middle of the bottom row."""
    left, row = n, 0
    wide = next(k for k in range(1, 9) if k * (k + 1) // 2 >= n)
    while left:
        k = min(wide - row, left)
        for i in range(k):
            stone(s, x + (i - (k - 1) / 2) * 2.1 * r, y - row * 1.5 * r, r, fill)
        left -= k
        row += 1


def box(s, x, y, g, w=42, h=42):
    """The number g of a position; 0 is bad and dark."""
    s.rect(x - w / 2, y - h / 2, w, h, SAND if g else DARK, INK, r=5)
    s.text(x, y + 7, g, INK if g else '#ffffff', size=19, bold=True)


def tables(t, num):
    s = Sheet(700, 250)
    for x, n, name, take in ((180, START[0], t['left'], t['take'][0]), (520, START[1], t['right'], t['take'][1])):
        for d in (-84, 84):
            s.line(x + d, 120, x + d * 1.12, 188, '#8a6b43', 8)
        s.add(f'<path d="M{x - 130} 112v10c0 44 260 44 260 0v-10" fill="#b99b70" stroke="{INK}" stroke-width="2"/><ellipse cx="{x}" cy="112" rx="130" ry="40" fill="{WOOD}" stroke="{INK}" stroke-width="2"/>')
        heap(s, x, 124, n, 12)
        s.text(x, 34, name, size=17, bold=True)
        s.text(x, 222, take, size=17)
    return s


def olivers_game(t, num):
    s = Sheet(700, 176)
    step = 104
    xs = [38 + step * i for i in range(7)]
    for i, (x, (a, b)) in enumerate(zip(xs, OLIVER, strict=True)):
        bad = numbers((a, b))[0] == numbers((a, b))[1]
        for y, n in ((46, a), (100, b)):
            s.rect(x - 22, y - 22, 44, 44, DARK if bad else '#ffffff', INK, r=6)
            s.text(x, y + 8, n, '#ffffff' if bad else INK, size=21, bold=True)
        if i:
            y = 46 if a != OLIVER[i - 1][0] else 100
            colour = BLUE if i % 2 else ORANGE
            s.arrow(x - step + 26, y, x - 26, y, colour, 2.8)
    s.line(186, 150, 222, 150, BLUE, 4)
    s.text(230, 156, t['oliver'], at='start', size=16, bold=True)
    s.line(370, 150, 406, 150, ORANGE, 4)
    s.text(414, 156, t['champion'], at='start', size=16, bold=True)
    return s


def missing(t, num):
    s = Sheet(700, 256)
    for x, n in ((180, 2), (520, 3)):
        heap(s, x, 50, n, 11)
        s.text(x, 84, t['pile'].format(n), size=16, bold=True)
        reach = [(k, number(n - k, LEFT)) for k in LEFT]
        for (_k, g), u in zip(reach, (x - 66, x + 66), strict=True):
            s.arrow(x + (u - x) * .2, 96, x + (u - x) * .86, 142, INK, 2.2)
            box(s, u, 168, g)
        g = number(n, LEFT)
        s.text(x, 234, t['missing'].format(g), ORANGE, size=18, bold=True)
    s.line(350, 20, 350, 240, '#d8d2c6', 2)
    return s


def strips(t, num):
    s = Sheet(700, 232)
    for y, take, top, name in ((26, LEFT, 5, t['ltake']), (138, RIGHT, 7, t['rtake'])):
        s.text(20, y + 41, name, at='start', size=16, bold=True)
        for n in range(top + 1):
            x = 262 + 56 * n
            s.text(x, y, n, GREY, size=17, bold=True)
            box(s, x, y + 36, number(n, take), 48, 46)
    return s


def ladders(t, num):
    s = Sheet(700, 330)

    def ladder(x, name):
        for d in (-26, 26):
            s.line(x + d, 54, x + d, 246, '#8a6b43', 4)
        for g in range(4):
            y = 228 - 52 * g
            s.line(x - 26, y, x + 26, y, '#8a6b43', 4)
            s.text(x - 44, y + 6, g, GREY, size=17, bold=True)
        s.text(x, 276, name, size=15)

    def y(g):
        return 228 - 52 * g
    for x, note in ((70, t['down']), (428, t['up'])):
        ladder(x, t['left'])
        ladder(x + 160, t['right'])
        s.text(x + 80, 28, note, size=17, bold=True)
    for x, colour, name in ((200, ORANGE, t['champion']), (420, BLUE, t['alice'])):
        s.line(x, 308, x + 36, 308, colour, 4)
        s.text(x + 44, 314, name, at='start', size=16, bold=True)
    # down: both stand on 2, the champion goes to 0 on the left, Alice to 0 on the right
    for x, colour in ((70, ORANGE), (230, BLUE)):
        s.dot(x, y(2), '#ffffff', 9)
        s.ring(x, y(2), 9)
        s.arrow(x, y(2) + 12, x, y(0) - 12, colour, 3.4)
        s.dot(x, y(0), colour, 9)
    # up: both stand on 1, the champion goes to 3 on the right, Alice goes back to 1 there
    s.dot(428, y(1), INK, 9)
    s.dot(588, y(1), INK, 9)
    s.arrow(578, y(1) - 12, 578, y(3) + 6, ORANGE, 3.4)
    s.arrow(600, y(3) + 6, 600, y(1) - 14, BLUE, 3.4)
    return s


def grid(t, num):
    s = Sheet(700, 342)
    u, h, x0, y0 = 60, 40, 176, 66
    s.text(x0 + 4 * u, 24, t['rights'], size=16, bold=True)
    for i, part in enumerate(t['lefts'].split(' ', 2)):
        s.text(66, y0 + 92 + 21 * i, part, size=16, bold=True)
    for b in range(8):
        s.text(x0 + (b + .5) * u, y0 - 10, b, size=17, bold=True)
    for a in range(6):
        s.text(x0 - 22, y0 + (a + .5) * h + 6, a, size=17, bold=True)
        for b in range(8):
            p, q = numbers((a, b))
            s.rect(x0 + b * u, y0 + a * h, u, h, DARK if p == q else '#ffffff', INK, 1.2)
            s.text(x0 + (b + .5) * u, y0 + (a + .5) * h + 6, f'{p}, {q}', '#ffffff' if p == q else INK, size=16)
    cx, cy = x0 + (START[1] + .5) * u, y0 + (START[0] + .5) * h
    s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="23" ry="16" fill="none" stroke="{ORANGE}" stroke-width="3"/>')
    fx = x0 + (FIRST[1] + .5) * u
    s.path(f'M{cx} {cy + 22}C{cx} {cy + 48} {fx} {cy + 48} {fx} {cy + 30}', 'none', ORANGE, 3)
    s.poly([(fx, cy + 21), (fx - 6, cy + 33), (fx + 6, cy + 33)], fill=ORANGE)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = [tables, olivers_game, missing, strips, ladders, grid, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
