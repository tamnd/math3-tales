"""The six pictures of A1 5.3, drawn from the keys in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import LETTER, PLACE, ROW, S1, S2, reduce

GREEN = '#398d76'
BRASS = '#a8811f'
YELLOW = '#f2c84b'
TEXT = {
    'en': dict(
        first='first messenger: 3u + 2v', second='second messenger: u + 2w', pin='brass pin', straight='basis u, v: 3 and 2', slanted='basis p, q: 5/2 and 1/2',
        keep='keep', leave='pass by', new='nothing before it', nb='b = 2a', nc='not made of a', nd='d = a + c', pivot='orange = pivot',
        take='take these', walk='the way that Alice walks',
        road=[('Some places are missing', 'the list does not span'), ('Add a key', 'that goes to a missing place'), ('Basis', 'one recipe for each place'),
              ('Some places have two recipes', 'the list is dependent'), ('Take out a key', 'that the others can replace')],
        titles=['A lid with two paths from the pin to the place (3, 2)', 'The same place on a straight net and on a slanted net',
                'Four keys in a row with their numbers. The first and the third are kept', 'The matrix A and its reduced form R, with the pivot columns marked',
                'A sign with nine lamps shows the letter T, which is the sum of five signs with one lamp each', 'A map: too few keys and too many keys, and two roads to a basis']),
    'vi': dict(
        first='người thứ nhất: 3u + 2v', second='người thứ hai: u + 2w', pin='chốt đồng', straight='cơ sở u, v: 3 và 2', slanted='cơ sở p, q: 5/2 và 1/2',
        keep='giữ', leave='bỏ qua', new='chưa có chiếc nào', nb='b = 2a', nc='a không ghép ra', nd='d = a + c', pivot='màu cam = phần tử trụ',
        take='lấy hai cột này', walk='chiều đi của Alice',
        road=[('Có chỗ không đến được', 'chưa sinh ra cả không gian'), ('Thêm một chìa', 'đi đến chỗ còn thiếu'), ('Cơ sở', 'mỗi chỗ một công thức'),
              ('Có chỗ có hai công thức', 'bộ phụ thuộc'), ('Bớt một chìa', 'mà chìa khác làm thay được')],
        titles=['Mặt nắp có hai đường đi từ chốt đến chỗ (3, 2)', 'Cùng một chỗ trên lưới thẳng và trên lưới xiên',
                'Bốn chiếc chìa xếp hàng, có ghi số. Chiếc thứ nhất và thứ ba được giữ', 'Ma trận A và dạng bậc thang rút gọn R, các cột có phần tử trụ được đánh dấu',
                'Tấm biển chín ngọn đèn hiện chữ T, bằng tổng của năm tấm biển chỉ có một ngọn sáng', 'Sơ đồ: thiếu chìa và thừa chìa, hai đường cùng dẫn đến cơ sở']),
}


def lid(s, x, y, unit, xs, ys, squares=True):
    """A lid with squares. Its upper left corner is at (x, y). It returns the plane."""
    w, h = (xs[1] - xs[0]) * unit, (ys[1] - ys[0]) * unit
    s.rect(x - 12, y - 12, w + 24, h + 24, SAND, INK, r=8)
    s.rect(x, y, w, h, '#fff')
    if squares:
        for i in range(xs[1] - xs[0] + 1):
            s.line(x + i * unit, y, x + i * unit, y + h, PALE, 1)
        for j in range(ys[1] - ys[0] + 1):
            s.line(x, y + j * unit, x + w, y + j * unit, PALE, 1)
    return Plane(x - xs[0] * unit, y + ys[1] * unit, unit)


def go(s, p, a, b, colour):
    s.arrow(*p(*a), *p(*b), colour, 4, head=13)


def goal(s, p):
    s.ring(*p(*PLACE), 11, colour=INK, width=2.5, dash='')


def key(s, x, y, colour, size=1.0):
    """A key that hangs from the hook at (x, y)."""
    s.line(x, y - 16 * size, x, y - 6 * size, INK, 3)
    s.ring(x, y + 8 * size, 13 * size, colour=colour, width=6 * size, dash='')
    s.line(x, y + 21 * size, x, y + 66 * size, colour, 7 * size)
    s.line(x, y + 62 * size, x + 17 * size, y + 62 * size, colour, 7 * size)
    s.line(x, y + 48 * size, x + 12 * size, y + 48 * size, colour, 6 * size)


def two_paths(t, num):
    s = Sheet(700, 326)
    p = lid(s, 60, 30, 66, (-1, 4), (-1, 3))
    for i in range(3):
        go(s, p, (i, 0), (i + 1, 0), BLUE)
    go(s, p, (3, 0), (3, 1), GREEN)
    go(s, p, (3, 1), (3, 2), GREEN)
    go(s, p, (1, 0), (2, 1), ORANGE)
    go(s, p, (2, 1), (3, 2), ORANGE)
    s.dot(*p(0, 0), BRASS, 8)
    goal(s, p)
    for x, y, word in ((.5, -.32, 'u'), (1.5, -.32, 'u'), (2.5, -.32, 'u'), (3.22, .45, 'v'), (3.22, 1.4, 'v'), (1.3, .62, 'w'), (2.3, 1.62, 'w')):
        s.text(*p(x, y), word, bold=True, size=18)
    s.text(*p(3, 2.3), '(3, 2)', bold=True)
    s.text(*p(-.05, .24), t['pin'], size=14)
    s.line(424, 104, 454, 104, BLUE, 5)
    s.line(454, 104, 474, 104, GREEN, 5)
    s.text(424, 86, t['first'], at='start', bold=True)
    s.line(424, 194, 440, 194, BLUE, 5)
    s.line(440, 194, 474, 194, ORANGE, 5)
    s.text(424, 176, t['second'], at='start', bold=True)
    return s


def nets(t, num):
    s = Sheet(700, 312)
    p = lid(s, 32, 50, 58, (-1, 4), (-1, 3))
    s.text(177, 24, t['straight'], bold=True)
    for i in range(3):
        go(s, p, (i, 0), (i + 1, 0), BLUE)
    go(s, p, (3, 0), (3, 1), GREEN)
    go(s, p, (3, 1), (3, 2), GREEN)
    s.dot(*p(0, 0), BRASS, 8)
    goal(s, p)
    s.text(*p(.5, .16), 'u', bold=True, size=18)
    s.text(*p(3.25, .45), 'v', bold=True, size=18)
    s.text(523, 24, t['slanted'], bold=True)
    p = lid(s, 378, 50, 58, (-1, 4), (-1, 3), squares=False)
    for k in range(-1, 8):  # the lines x + y = k and x - y = k, cut at the edge of the lid
        a, b = max(-1, k - 3), min(4, k + 1)
        if a < b:
            s.line(*p(a, k - a), *p(b, k - b), '#ecc39c', 1.5)
    for k in range(-4, 6):
        a, b = max(-1, k - 1), min(4, k + 3)
        if a < b:
            s.line(*p(a, a - k), *p(b, b - k), '#9db9dc', 1.5)
    go(s, p, (0, 0), S1, BLUE)
    go(s, p, S1, (2, 2), BLUE)
    go(s, p, (2, 2), (2.5, 2.5), BLUE)
    go(s, p, (2.5, 2.5), PLACE, ORANGE)
    s.dot(*p(0, 0), BRASS, 8)
    goal(s, p)
    s.text(*p(.35, .7), 'p', bold=True, size=18)
    s.text(*p(2.95, 2.45), 'q', bold=True, size=18)
    assert S2 == (1, -1)
    return s


def bench(t, num):
    s = Sheet(700, 276)
    s.arrow(60, 26, 640, 26, GREY, 2)
    s.text(350, 18, t['walk'], size=14)
    names, words, kept = 'abcd', (t['new'], t['nb'], t['nc'], t['nd']), (True, False, True, False)
    for i, v in enumerate(ROW):
        x = 14 + 170 * i
        s.rect(x, 44, 160, 218, SAND if kept[i] else '#fff', INK if kept[i] else GREY, 2 if kept[i] else 1, r=8)
        key(s, x + 44, 74, ORANGE if kept[i] else '#b9b4a8')
        s.text(x + 74, 104, names[i], at='start', bold=True, size=20)
        s.text(x + 74, 130, '(' + ', '.join(num(c) for c in v) + ')', at='start', size=16)
        s.text(x + 80, 192, words[i], size=14)
        s.text(x + 80, 238, t['keep'] if kept[i] else t['leave'], bold=True, size=18, colour=INK if kept[i] else GREY)
    return s


def pivots(t, num):
    s = Sheet(700, 262)
    r, chosen = reduce(ROW)
    a = [[num(v[i]) for v in ROW] for i in range(3)]
    for x, name, rows, mark in ((70, 'A', a, lambda i, j: (BLUE, .28) if j in chosen else (SAND, 1)),
                                (416, 'R', [[num(float(v)) for v in row] for row in r],
                                 lambda i, j: (ORANGE, .5) if (i, j) in ((0, 0), (1, 2)) else (SAND, 1))):
        s.text(x + 104, 28, name, bold=True, size=20)
        s.matrix(x, 72, rows, 52, 42, mark)
        for j in range(4):
            s.text(x + 26 + 52 * j, 60, 'abcd'[j], size=15)
    s.arrow(316, 134, 382, 134, GREY, 2)
    for j in chosen:
        s.line(96 + 52 * j, 206, 148, 228, GREY, 1.5)
    s.text(148, 246, t['take'], bold=True, size=15)
    s.text(520, 246, t['pivot'], size=15)
    return s


def lamps(t, num):
    s = Sheet(700, 190)

    def sign(x, y, unit, lit):
        s.rect(x, y, 3 * unit, 3 * unit, INK, r=6)
        for i in range(3):
            for j in range(3):
                s.dot(x + unit * (j + .5), y + unit * (i + .5), YELLOW if (i, j) in lit else '#77746c', unit * .36)
    cells = [(i, j) for i in range(3) for j in range(3) if LETTER[i][j] == '#']
    sign(16, 35, 40, cells)
    for k, cell in enumerate(cells):
        x = 176 + 106 * k
        s.text(x - 20, 104, '+' if k else '=', bold=True, size=24)
        sign(x, 59, 24, [cell])
    return s


def road(t, num):
    s, r = Sheet(700, 246), t['road']

    def box(x, y, k, fill=SAND, w=216):
        s.rect(x, y, w, 68, fill, INK, r=9)
        s.text(x + w / 2, y + 29, r[k][0], bold=True, size=15)
        s.text(x + w / 2, y + 51, r[k][1], size=14)
    box(12, 20, 0, w=226)
    box(270, 20, 1, w=206)
    box(12, 158, 3, w=226)
    box(270, 158, 4, w=206)
    box(506, 89, 2, '#fff', 182)
    s.arrow(240, 54, 266, 54, INK, 2)
    s.arrow(240, 192, 266, 192, INK, 2)
    s.arrow(478, 62, 540, 86, INK, 2)
    s.arrow(478, 184, 540, 160, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((two_paths, nets, bench, pivots, lamps, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
