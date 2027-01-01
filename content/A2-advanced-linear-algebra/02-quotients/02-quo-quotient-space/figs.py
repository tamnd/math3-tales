"""The pictures of A2 2.2: two walks on the floor, a rule that fails, the quotient map, a tune, and the clock with five hours."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import ALICE, ENDS, HOURS, NAME, OLIVER, TUNES, name, slat, swap

LAMP, BRASS = '#f2d98b', '#b58b45'
TEXT = {
    'en': dict(blind='slat', oliver='Oliver', alice='Alice', both='together', before='before', after='after', change='exchange',
               slat='slat', floor='the floor V', quot='V/W', zero='zero', q='q', days=('Monday', 'Tuesday', 'the name'), keys='keys', first='first number',
               second='second number', road=[
                   ('Two walks', 'two ends, one slat'), ('Sum of lines', 'a point of each will do'), ('Well defined?', 'compare two choices'),
                   ('V/W', 'its vectors are lines'), ('The map q', 'forgets exactly W'), ('Size', 'dim V minus dim W')],
               titles=['The floor from above with two walks of Oliver and two walks of Alice. Both ends lie on the line of slat 5',
                       'The differences (2, 1) and (4, 2) one after the other, together (6, 3)',
                       'The exchange of the two numbers takes two points from one line to two different lines',
                       'Lines on the floor go to points in the quotient. The line W goes to zero',
                       'Two tunes of three notes and their common normal form (0, 1, 3)',
                       'Twenty-five places on the clock with five hours in five colours. The first column has rings',
                       'Six steps from two walks to the dimension of the quotient']),
    'vi': dict(blind='nan', oliver='Oliver', alice='Alice', both='gộp lại', before='trước', after='sau', change='tráo',
               slat='nan', floor='sàn nhà V', quot='V/W', zero='vector 0', q='q', days=('thứ hai', 'thứ ba', 'cái tên'), keys='phím', first='số thứ nhất',
               second='số thứ hai', road=[
                   ('Hai lối đi', 'hai chỗ dừng, một nan'), ('Tổng hai đường', 'mỗi đường lấy một điểm'), ('Xác định đúng?', 'so hai cách chọn'),
                   ('V/W', 'vector là đường thẳng'), ('Ánh xạ q', 'quên đi đúng W'), ('Số chiều', 'dim V trừ dim W')],
               titles=['Sàn nhà nhìn từ trên xuống với hai quãng của Oliver và hai quãng của Alice. Hai chỗ dừng nằm trên đường của nan 5',
                       'Hai hiệu (2, 1) và (4, 2) nối nhau, gộp lại là (6, 3)',
                       'Phép tráo hai con số đưa hai điểm từ một đường sang hai đường khác nhau',
                       'Các đường thẳng trên sàn đi tới các điểm của không gian thương. Đường W đi tới vector 0',
                       'Hai giai điệu ba nốt và dạng chuẩn chung (0, 1, 3)',
                       'Hai mươi lăm chỗ trên đồng hồ năm giờ, tô năm màu. Cột đầu tiên được khoanh tròn',
                       'Sáu bước từ hai lối đi đến số chiều của không gian thương']),
}
FIVE = ['#3b3a36', '#1d4ed8', '#d97706', '#2f8f5b', '#a23b72']


def grid(s, p, xs, ys):
    for x in range(xs[0], xs[1] + 1):
        s.line(*p(x, ys[0]), *p(x, ys[1]), PALE, 1)
    for y in range(ys[0], ys[1] + 1):
        s.line(*p(xs[0], y), *p(xs[1], y), PALE, 1)


def beam(n, xs, ys):
    """The part of the line 2y - x = n inside a window."""
    ends = []
    for x, y in ((xs[0], (n + xs[0]) / 2), (xs[1], (n + xs[1]) / 2), (2 * ys[0] - n, ys[0]), (2 * ys[1] - n, ys[1])):
        if xs[0] <= x <= xs[1] and ys[0] <= y <= ys[1] and (x, y) not in ends:
            ends.append((x, y))
    return sorted(ends)[0], sorted(ends)[-1]


def pair(q):
    return f'({q[0]}, {q[1]})'


def walks(t, num):
    xs, ys = (0, 9), (0, 7)
    s, p = Sheet(700, 520), Plane(90, 470, 60)
    grid(s, p, xs, ys)
    for n in (1, 4, 5):
        a, b = beam(n, xs, ys)
        s.line(*p(*a), *p(*b), INK if n == 5 else LAMP, 3 if n == 5 else 4)
    s.rect(80, 44, 9, 428, INK)
    for n in range(15):
        x, y = p(0, n / 2)
        s.line(x - 14, y, x - 1, y, INK, 3)
        s.text(x - 22, y + 5, n, at='end', size=18 if n in (1, 4, 5) else 14, bold=n in (1, 4, 5))
    s.text(56, 28, t['blind'], size=15, bold=True)
    for (first, second), end, colour in ((OLIVER, ENDS[0], BLUE), (ALICE, ENDS[1], ORANGE)):
        s.arrow(*p(0, 0), *p(*first), colour, 3.5)
        s.arrow(*p(*first), *p(*end), colour, 3.5)
        s.dot(*p(*end), colour, 8)
        mx, my = p(first[0] + second[0] / 2, first[1] + second[1] / 2)
        s.text(mx + 10, my + 14, pair(second), colour, 'start', 16, bold=True)
    s.text(*(v + d for v, d in zip(p(1, 1), (-4, -8), strict=True)), pair(OLIVER[0]), BLUE, 'end', 16, bold=True)
    s.text(*(v + d for v, d in zip(p(3, 2), (4, 22), strict=True)), pair(ALICE[0]), ORANGE, 'start', 16, bold=True)
    x, y = p(*ENDS[0])
    s.add(person('oliver', x + 4, y - 6, .72))
    s.text(x + 34, y - 76, t['oliver'], BLUE, 'start', 15, bold=True)
    s.text(x + 34, y - 58, pair(ENDS[0]), BLUE, 'start', 15, bold=True)
    x, y = p(*ENDS[1])
    s.add(person('alice', x + 4, y - 6, .72, -1))
    s.text(x + 34, y - 74, t['alice'], ORANGE, 'start', 15, bold=True)
    s.text(x + 34, y - 56, pair(ENDS[1]), ORANGE, 'start', 15, bold=True)
    s.dot(*p(0, 0), BRASS, 7)
    return s


def ahead(t, num):
    s, p = Sheet(700, 325), Plane(70, 272, 74)
    grid(s, p, (0, 7), (0, 3))
    s.line(*p(-.4, -.2), *p(6.7, 3.35), LAMP, 7)
    s.arrow(*p(0, 0), *p(2, 1), BLUE, 4)
    s.arrow(*p(2, 1), *p(6, 3), ORANGE, 4)
    s.dot(*p(0, 0), INK, 6)
    s.text(*(v + d for v, d in zip(p(1, .5), (-14, -12), strict=True)), '(2, 1)', BLUE, 'end', 17, bold=True)
    s.text(*(v + d for v, d in zip(p(4, 2), (-14, -12), strict=True)), '(4, 2)', ORANGE, 'end', 17, bold=True)
    ox, oy = 20, 40
    a, b = p(0, 0), p(6, 3)
    for q in (a, b):
        s.line(*q, q[0] + ox, q[1] + oy, GREY, 1.2, '3 4')
    s.arrow(a[0] + ox, a[1] + oy, b[0] + ox, b[1] + oy, INK, 3)
    s.text((a[0] + b[0]) / 2 + ox + 22, (a[1] + b[1]) / 2 + oy + 26, f"{t['both']}: (6, 3)", at='start', size=17, bold=True)
    s.text(p(6.7, 3.35)[0] + 14, p(6.7, 3.35)[1] + 6, 'W', size=19, bold=True)
    return s


def exchange(t, num):
    s, u = Sheet(700, 290), 58
    xs, ys = (0, 4), (0, 3)
    left, right = Plane(60, 230, u), Plane(410, 230, u)
    a, b = OLIVER[0], ALICE[0]
    for p, points, lines, word in ((left, (a, b), (1,), t['before']), (right, (swap(a), swap(b)), (1, 4), t['after'])):
        grid(s, p, xs, ys)
        for n in lines:
            c, d = beam(n, xs, ys)
            s.line(*p(*c), *p(*d), LAMP, 5)
            s.text(p(*c)[0] - 6, p(*c)[1] + 5, n, at='end', size=17, bold=True)
        s.text(p(0, 3)[0] - 6, p(0, 3)[1] - 14, t['slat'], at='end', size=15)
        s.text(p(2, 0)[0], 268, word, size=16, bold=True)
        for q, colour in zip(points, (BLUE, ORANGE), strict=True):
            s.dot(*p(*q), colour, 8)
            s.text(p(*q)[0] + 10, p(*q)[1] + 22, pair(q), colour, 'start', 16, bold=True)
        s.dot(*p(0, 0), BRASS, 6)
    s.arrow(315, 142, 372, 142, INK, 3)
    s.text(343, 128, t['change'], size=15, bold=True)
    assert [slat(swap(q)) for q in (a, b)] == [1, 4]
    return s


def quotient(t, num):
    s = Sheet(700, 350)
    xs, ys = (-2, 4), (-1, 3)
    p = Plane(172, 240, 60)
    grid(s, p, xs, ys)
    colours = {-2: FIVE[3], -1: GREY, 0: INK, 1: ORANGE, 2: GREY, 3: GREY, 4: BLUE, 5: GREY}
    for n, colour in colours.items():
        a, b = beam(n, xs, ys)
        s.line(*p(*a), *p(*b), colour, 4 if colour != GREY else 1.5)
        x, y = p(*a)
        if a[0] == xs[0] and n > 2 * ys[0] - xs[0]:
            s.text(x - 9, y + 5, num(n), colour, 'end', 15, bold=colour != GREY)
        else:
            s.text(x, y + 20, num(n), colour, size=15, bold=colour != GREY)
    s.text(p(4, 2)[0] + 10, p(4, 2)[1] + 6, 'W', at='start', size=18, bold=True)
    s.dot(*p(0, 0), BRASS, 7)
    s.text(p(1, 0)[0], 334, t['floor'], size=16, bold=True)
    s.arrow(450, 176, 520, 176, INK, 3)
    s.text(485, 162, t['q'], size=20, italic=True)
    x = 580
    s.line(x, 30, x, 312, PALE, 5)
    for n, colour in colours.items():
        y = 215 - 34 * n
        s.dot(x, y, colour, 9 if colour != GREY else 5)
        s.text(x - 18, y + 5, num(n), colour, 'end', 16, bold=colour != GREY)
    s.text(x + 18, 220, f"W = {t['zero']}", at='start', size=16, bold=True)
    s.text(x, 334, t['quot'], size=17, bold=True)
    return s


def tune(t, num):
    s = Sheet(700, 300)
    x0, y0, w, h = 60, 250, 190, 26
    for k, (notes, colour, day) in enumerate(zip((*TUNES, NAME), (BLUE, ORANGE, INK), t['days'], strict=True)):
        x = x0 + k * (w + 28)
        for v in range(9):
            s.line(x, y0 - v * h, x + w, y0 - v * h, INK if v == 0 else PALE, 2 if v == 0 else 1.2)
            if k == 0:
                s.text(x - 10, y0 - v * h + 5, v, GREY, 'end', 14)
        points = [(x + 34 + 60 * j, y0 - v * h) for j, v in enumerate(notes)]
        s.poly(points, stroke=colour, width=1.5, closed=False)
        for (a, b), v in zip(points, notes, strict=True):
            s.dot(a, b, colour, 11, v)
        s.text(x + w / 2, 284, f'{day}: ({", ".join(map(str, notes))})', colour, size=15, bold=True)
    s.text(x0 - 10, 26, t['keys'], GREY, size=14)
    return s


def hours(t, num):
    s, u, x0, y0 = Sheet(700, 400), 62, 230, 320
    for x in range(HOURS):
        s.text(x0 + u * x, y0 + 40, x, size=16)
        s.text(x0 - 44, y0 - u * x + 5, x, size=16)
        for y in range(HOURS):
            n = name((x, y))
            s.dot(x0 + u * x, y0 - u * y, FIVE[n[1]], 17, n[1])
            if x == 0:
                s.ring(x0, y0 - u * y, 25, colour=FIVE[n[1]], width=3, dash='')
    s.text(x0 + 2 * u, y0 + 66, t['first'], size=15)
    s.add(f'<g transform="translate({x0 - 76} {y0 - 2 * u}) rotate(-90)">')
    s.text(0, 0, t['second'], size=15)
    s.add('</g>')
    for q in ((1, 4), (3, 3)):
        s.rect(x0 + u * q[0] - 23, y0 - u * q[1] - 23, 46, 46, stroke=INK, width=2.5, r=6)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((walks, ahead, exchange, quotient, tune, hours, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
