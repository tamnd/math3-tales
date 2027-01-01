"""The pictures of N2 3.1: the path with and without hours, walks round a circle, short trips, two arrows at one stone, a rope, and a tip."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import MARKS, TRIPS, tip, tip_arrow, trip, walk, walk_arrow

CLOCK = ['12:30', '1:00', '1:30', '2:00', '2:30', '3:00', '3:30']
TEXT = {
    'en': dict(spring='spring', stone='tall stone', where='where she has been', when='where she is', east='east', north='north', thistles='thistles',
               hand='minute hand', quick='quick beetle', back='stubborn beetle', start='start', rounds=['one round an hour', 'two rounds an hour', 'one round, backwards'],
               trips=['half an hour', 'a tenth', 'a hundredth'], velocity='velocity', one='at 1:00', three='at 3:00', post='post', rope='rope, 5 long',
               stop='2:00: arrow 0', wall='wall',
               steps=[('a place for each time', 'the chalk marks'), ('shorter and shorter trips', 'gain divided by time'), ('the velocity', 'direction and speed'), ('is it never 0?', 'then no thorn')],
               titles=['The path of the mule, without hours and with them', 'Three walks round one circle', 'Short trips from one o’clock and the velocity',
                       'Two arrows at the tall stone', 'A rope and the velocity square to it', 'The path with a thorn and its arrows', 'The road of the section']),
    'vi': dict(spring='mạch nước', stone='tảng đá cao', where='đã đi qua đâu', when='đang ở đâu', east='đông', north='bắc', thistles='bụi gai',
               hand='kim phút', quick='bọ nhanh', back='bọ ngược chiều', start='bắt đầu', rounds=['một vòng mỗi giờ', 'hai vòng mỗi giờ', 'một vòng, đi ngược'],
               trips=['nửa giờ', '1/10 giờ', '1/100 giờ'], velocity='vận tốc', one='lúc 1:00', three='lúc 3:00', post='cọc', rope='dây dài 5',
               stop='2:00: mũi tên 0', wall='tường',
               steps=[('mỗi lúc một vị trí', 'các dấu phấn'), ('chuyến đi ngắn dần', 'phần thêm chia thời gian'), ('vận tốc', 'hướng và tốc độ'), ('không bao giờ bằng 0?', 'thì không có gai')],
               titles=['Đường đi của con la, không có giờ và có giờ', 'Ba chuyến đi quanh một đường tròn', 'Những chuyến ngắn từ lúc 1 giờ và vận tốc',
                       'Hai mũi tên ở tảng đá cao', 'Sợi dây và vận tốc vuông góc với nó', 'Con đường có gai và các mũi tên', 'Con đường của bài']),
}


def points(path, p, a, b, n=120):
    return [p(*path(a + (b - a) * k / n)) for k in range(n + 1)]


def marks(t, num):
    s = Sheet(700, 400)
    for x0, words in ((40, t['where']), (380, t['when'])):
        p = Plane(x0, 200, 88)
        for k in range(4):
            s.line(*p(k, -2), *p(k, 2), PALE, 1)
        for k in range(-2, 3):
            s.line(*p(0, k), *p(3, k), PALE, 1)
        s.curve(points(walk, p, -1.5, 1.5), BLUE, 3)
        s.text(x0 + 130, 396, words, bold=True)
    p = Plane(380, 200, 88)
    off = [(12, 6, 'start'), (20, 5, 'start'), (0, -12, 'middle'), (14, 5, 'start'), (0, 24, 'middle'), (14, 24, 'start'), (12, 6, 'start')]
    for k, ((x, y), clock, (dx, dy, at)) in enumerate(zip(MARKS, CLOCK, off, strict=True)):
        X, Y = p(float(x), float(y))
        if k != 5:  # the two hours of the tall stone stand in one label
            s.dot(X, Y, ORANGE, 6)
            s.text(X + dx, Y + dy, f'{clock}, {CLOCK[5]}' if k == 1 else clock, at=at, size=15, bold=k == 1)
    s.text(372, 205, t['spring'], at='end', size=14)
    return s


def rounds(t, num):
    s = Sheet(700, 270)
    for k, (turns, name, note) in enumerate(zip((-1, -2, 1), (t['hand'], t['quick'], t['back']), t['rounds'], strict=True)):
        x, y, r = 120 + 230 * k, 105, 72
        s.ring(x, y, r, colour=GREY, width=2, dash='')
        a, b = pi / 2, pi / 2 + turns * pi / 2
        s.curve([(x + r * cos(a + (b - a) * j / 60), y - r * sin(a + (b - a) * j / 60)) for j in range(61)], BLUE, 5)
        s.dot(x, y - r, INK, 5)
        s.text(x, y - r - 10, t['start'], size=14)
        s.dot(x + r * cos(b), y - r * sin(b), ORANGE, 8)
        s.text(x, 222, name, bold=True)
        s.text(x, 246, note, size=15)
    return s


def trips(t, num):
    s = Sheet(700, 410)
    p = Plane(370, 385, 175)
    s.curve(points(walk, p, -1.12, 0), BLUE, 3)
    X, Y = p(1, 0)
    for h, name, (dx, dy) in zip(TRIPS[:2], t['trips'][:2], ((-14, 4), (-14, 8)), strict=True):
        gx, gy = (float(v) for v in trip(walk, -1, h))
        ax, ay = p(1 + gx, gy)
        s.arrow(X, Y, ax, ay, GREY, 3)
        s.text(ax + dx, ay + dy, f'{name}: ({num(gx)}{";" if num(.5) == "0,5" else ","} {num(gy)})', at='end', size=15)
    gx, gy = walk_arrow(-1)
    ax, ay = p(1 + gx, gy)
    s.arrow(X, Y, ax, ay, ORANGE, 4)
    s.text(ax + 18, ay + 4, f'{t["velocity"]} ({num(gx)}{";" if num(.5) == "0,5" else ","} {num(gy)})', at='start', bold=True)
    s.dot(X, Y, INK, 7)
    s.text(X + 14, Y + 2, f'{t["stone"]}, 1:00', at='start')
    x, y = p(*walk(0))
    s.dot(x, y, INK, 5)
    s.text(x + 12, y + 5, t['spring'], at='start', size=15)
    return s


def stone(t, num):
    s = Sheet(700, 380)
    p = Plane(200, 200, 130)
    sep = ';' if num(.5) == '0,5' else ','
    s.curve(points(walk, p, -1.36, 1.36), BLUE, 3)
    X, Y = p(1, 0)
    for (gx, gy), name, colour in ((walk_arrow(-1), t['one'], ORANGE), (walk_arrow(1), t['three'], ORANGE)):
        ax, ay = X + gx * 65, Y - gy * 65
        s.arrow(X, Y, ax, ay, colour, 4)
        s.text(ax + (-8 if gx < 0 else 12), ay - 10 if gx < 0 else ay + 4, f'{name}: ({num(gx)}{sep} {num(gy)})', at='middle' if gx < 0 else 'start', bold=True)
    s.dot(X, Y, INK, 8)
    s.text(X + 18, Y + 6, t['stone'], at='start')
    x, y = p(0, 0)
    s.dot(x, y, INK, 5)
    s.text(x - 12, y + 5, t['spring'], at='end', size=15)
    x, y = p(.42, 0)
    s.text(x, y + 5, t['thistles'], size=14)
    return s


def rope(t, num):
    s = Sheet(700, 370)
    p = Plane(300, 340, 44)
    sep = ';' if num(.5) == '0,5' else ','
    s.curve([p(5 * cos(k * pi / 60), 5 * sin(k * pi / 60)) for k in range(61)], GREY, 2)
    X, Y = p(3, 4)
    s.line(*p(0, 0), X, Y, INK, 3)
    s.arrow(X, Y, *p(3 - 4, 4 + 3), ORANGE, 4)
    c = 14 / 5  # the square mark has sides of 14
    s.curve([(X - 3 * c * 1, Y + 4 * c), (X - 7 * c, Y + 1 * c), (X - 4 * c, Y - 3 * c)], INK, 1.5)
    s.dot(*p(0, 0), INK, 7)
    s.text(300, 364, t['post'])
    s.dot(X, Y, BLUE, 8)
    s.text(X + 14, Y + 2, f'(3{sep} 4)', at='start', bold=True)
    x, y = p(-1, 7)
    s.text(x - 12, y + 10, f'(−4{sep} 3)', at='end', bold=True)
    x, y = p(1.5, 2)
    s.text(x + 14, y + 12, t['rope'], at='start')
    return s


def thorn(t, num):
    s = Sheet(700, 430)
    p = Plane(170, 230, 135)
    s.line(*p(.16, 0), *p(2.4, 0), GREY, 9)
    s.curve(points(tip, p, -1.05, 1.05), BLUE, 3)
    for k in (-2, -1, 1, 2):
        u = k / 2
        x, y = p(*tip(u))
        gx, gy = tip_arrow(u)
        s.arrow(x, y, x + gx * 26, y - gy * 26, ORANGE, 3.5)
        s.dot(x, y, INK, 6)
        dx, dy, at = {2: (16, 6, 'start'), 1: (-4, -12, 'end'), -1: (-4, 24, 'end'), -2: (16, 6, 'start')}[k]
        s.text(x + dx, y + dy, CLOCK[k + 3], at=at, size=15, bold=True)
    s.dot(*p(0, 0), INK, 6)
    s.text(158, 236, t['stop'], at='end', bold=True, size=15)
    s.text(*p(2.1, .1), t['wall'], at='start')
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], each=2, w=270)
    return s


PICTURES = [marks, rounds, trips, stone, rope, thorn, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
