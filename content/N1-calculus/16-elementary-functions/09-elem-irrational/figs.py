"""The six pictures of N1 16.9: the cabinet, the place between 0 and 1/6, the ring, the curves of Niven, the areas for drawer 7 and the map."""
from math import cos, factorial, log10, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import niven

TEXT = {
    'en': dict(
        long='too large by', short='too small by', gap=',', more='and so on', whole='whole numbers', rest='R would stand here', inside='six inside, six outside', twelve='twelve inside, twelve outside', height='height', area='area', n='n', one='1', closed='closed',
        boxes=dict(e=('If e = p/q', 'times q!: a rest R'), pi=('If π = a/b', 'an area for each n'), small=('Small rest', '0 < R < 1/q'), wins=('n! wins', '0 < area < 1'), none=('Whole, but', 'between 0 and 1'), both=('No drawer', 'e and π irrational'), ring=('The ring', 'n sin, n tan'),
                   bounds=('Bounds for π', '3.1410 and 3.1427')),
        titles=['A cabinet with drawers 1 to 12 and beyond. Below, for the drawers 7, 32 and 71, the best piece for e and its error',
                'A line from 0 to 1 with whole numbers only at the ends. A small orange piece goes from 0 to one sixth',
                'Two circles of radius 1. The first lies between two hexagons, the second between two polygons with twelve sides',
                'Four curves over the line from 0 to pi with their tops in the middle, at 2.47, 3.04, 1.54 and 0.31',
                'The areas for n from 1 to 48. They climb to more than a million near n = 16 and then fall below 1 at n = 44',
                'A map with two ways that meet: e with a small rest, and pi with a small area, both to a whole number between 0 and 1. The ring stands apart and leads to bounds']),
    'vi': dict(
        long='dư', short='hụt', gap='\u2009', more='cứ thế mãi', whole='số nguyên', rest='R phải đứng ở đây', inside='sáu thanh trong, sáu thanh ngoài', twelve='mười hai trong, mười hai ngoài', height='độ cao', area='diện tích', n='n', one='1', closed='bị khóa',
        boxes=dict(e=('Nếu e = p/q', 'nhân q!: phần dư R'), pi=('Nếu π = a/b', 'mỗi n một diện tích'), small=('Phần dư nhỏ', '0 < R < 1/q'), wins=('n! thắng', '0 < diện tích < 1'), none=('Nguyên, mà lại', 'ở giữa 0 và 1'), both=('Không ngăn nào', 'e và π vô tỉ'),
                   ring=('Chiếc vòng', 'n sin, n tan'), bounds=('Các chặn của π', '3,1410 và 3,1427')),
        titles=['Cái tủ có các ngăn từ 1 đến 12 và còn nữa. Bên dưới là khớp nối gần e nhất của các ngăn 7, 32 và 71 cùng sai số',
                'Đoạn thẳng từ 0 đến 1, chỉ hai đầu là số nguyên. Một mẩu màu cam đi từ 0 đến một phần sáu',
                'Hai đường tròn bán kính 1. Đường thứ nhất nằm giữa hai hình sáu cạnh, đường thứ hai nằm giữa hai hình mười hai cạnh',
                'Bốn đường cong trên đoạn từ 0 đến pi, đỉnh ở chính giữa, cao 2,47; 3,04; 1,54 và 0,31',
                'Các diện tích với n từ 1 đến 48. Chúng leo lên hơn một triệu quanh n = 16 rồi tụt xuống dưới 1 tại n = 44',
                'Sơ đồ có hai đường gặp nhau: e với phần dư nhỏ và pi với diện tích nhỏ, cùng dẫn đến một số nguyên ở giữa 0 và 1. Chiếc vòng đứng riêng và dẫn đến các chặn']),
}


def frame(s, box, xs, ys, xname, yname, num):
    """A graph in the box (left, top, width, height) with the marks xs and ys. It returns the function from values to places."""
    (x0, y0, w, h), a, b, c, d = box, xs[0], xs[-1], ys[0], ys[-1]

    def at(x, y):
        return x0 + (x - a) / (b - a) * w, y0 + h - (y - c) / (d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), GREY if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 9, at(a, v)[1] + 5, num(v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, num(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.text(x0 + w, y0 + h + 42, xname, at='end', size=15)
    s.text(x0 - 24, y0 - 14, yname, at='start', size=15)
    return at


def chart(s, boxes, places, links, w=212, h=64):
    """The map of the steps. places: name to the middle of its box. links: pairs of names in one row or one column."""
    for name, (x, y) in places.items():
        s.rect(x - w / 2, y - h / 2, w, h, SAND, INK, r=9)
        s.text(x, y - 5, boxes[name][0], bold=True)
        s.text(x, y + 17, boxes[name][1], size=14)
    for a, b in links:
        (x1, y1), (x2, y2) = places[a], places[b]
        if y1 == y2:
            side = 1 if x2 > x1 else -1
            s.arrow(x1 + side * (w / 2 + 3), y1, x2 - side * (w / 2 + 3), y2, INK, 2)
        else:
            s.arrow(x1, y1 + h / 2 + 3, x2, y2 - h / 2 - 3, INK, 2)


def cabinet(t, num):
    s = Sheet(700, 400)
    s.rect(30, 24, 540, 204, SAND, INK, 2.5, r=6)
    for k in range(12):
        x, y = 42 + k % 6 * 87, 36 + k // 6 * 93
        s.rect(x, y, 81, 87, '#fff', GREY, 1.5, r=4)
        s.text(x + 40, y + 38, str(k + 1), bold=True, size=20)
        s.rect(x + 26, y + 56, 29, 8, ORANGE, INK, 1, r=4)
    s.text(588, 132, t['more'], at='start')
    s.arrow(588, 150, 668, 150, INK, 2)
    for k, (q, p, off, way) in enumerate(((7, '19/7', .0040, 'short'), (32, '87/32', .0005, 'long'), (71, '193/71', .00003, 'long'))):
        x = 42 + k * 222
        s.rect(x, 262, 200, 112, '#fff', INK, 2, r=6)
        s.text(x + 26, 286, str(q), GREY, bold=True)
        s.text(x + 100, 316, p, bold=True, size=22)
        s.text(x + 100, 348, f'{t[way]} {num(off, (4, 4, 5)[k])}', ORANGE, size=15)
    return s


def place(t, num):
    s = Sheet(700, 220)
    x0, w, y = 70, 560, 120
    s.line(x0, y, x0 + w, y, INK, 3)
    s.line(x0, y, x0 + w / 6, y, ORANGE, 12)
    for v in (0, 1):
        s.dot(x0 + v * w, y, INK, 9)
        s.text(x0 + v * w, y + 34, str(v), bold=True, size=19)
    s.text(x0 + w / 6, y + 34, '1/6', ORANGE, bold=True)
    s.line(x0 + w / 6, y - 12, x0 + w / 6, y + 12, ORANGE, 2)
    s.arrow(x0 + w / 12 + 40, y - 46, x0 + w / 12, y - 12, ORANGE, 2)
    s.text(x0 + w / 12 + 46, y - 50, t['rest'], ORANGE, at='start', bold=True)
    s.line(x0 + 12, y + 58, x0 + w - 12, y + 58, GREY, 1.2, '4 4')
    s.text(x0 + w / 2, y + 84, f'{t["whole"]}: 0, 1')
    return s


def ring(t, num):
    s = Sheet(700, 390)
    for x0, n, words in ((180, 6, t['inside']), (520, 12, t['twelve'])):
        y0, r = 180, 132
        for size, colour in ((r / cos(pi / n), ORANGE), (r, BLUE)):
            half = pi / n if colour == ORANGE else 0
            s.poly([(x0 + size * cos(2 * pi * k / n + half), y0 - size * sin(2 * pi * k / n + half)) for k in range(n)], 'none', colour, 2.5)
        s.curve([(x0 + r * cos(k * pi / 90), y0 - r * sin(k * pi / 90)) for k in range(181)], INK, 3.5)
        s.dot(x0, y0, INK, 4)
        s.line(x0, y0, x0 + r, y0, GREY, 1.3)
        s.text(x0 + r / 2, y0 - 8, '1')
        s.text(x0, 366, words, bold=True, size=15)
    return s


def curves(t, num):
    s = Sheet(700, 400)
    at = frame(s, (60, 40, 560, 290), (0, 1, 2, 3, pi), (0, 1, 2, 3), 'x', t['height'], lambda v: 'π' if v == pi else num(v))
    for n, colour in ((1, GREY), (2, INK), (4, BLUE), (6, ORANGE)):
        s.curve([at(k * pi / 80, (k * pi / 80 * (pi - k * pi / 80))**n * sin(k * pi / 80) / factorial(n)) for k in range(81)], colour, 3)
        top = (pi * pi / 4)**n / factorial(n)
        s.text(at(pi / 2, 0)[0], at(0, top)[1] + (18 if n == 1 else -9), f'n = {n}', colour, bold=True, size=15)
    return s


def areas(t, num):
    s = Sheet(700, 400)
    left, top, w, h = 110, 40, 520, 290

    def at(n, v):
        return left + n / 50 * w, top + (9 - log10(v)) / 12 * h
    for k, words in ((9, f'{10**9:,}'.replace(',', t['gap'])), (6, f'{10**6:,}'.replace(',', t['gap'])), (3, num(1000)), (0, '1'), (-3, num(.001, 3))):
        s.line(left, at(0, 10.0**k)[1], left + w, at(0, 10.0**k)[1], ORANGE if k == 0 else PALE, 2 if k == 0 else 1)
        s.text(left - 9, at(0, 10.0**k)[1] + 5, words, '#666', at='end', size=14)
    s.line(left, top + h, left + w, top + h, GREY, 1.5)
    for n in range(0, 51, 10):
        s.text(at(n, 1)[0], top + h + 23, str(n), '#666', size=14)
    for n in range(1, 49):
        s.dot(*at(n, 7**n * niven(n)), ORANGE if 7**n * niven(n) < 1 else BLUE, 4.5)
    s.text(left + w, top + h + 46, 'n', at='end')
    s.text(left - 80, top - 16, t['area'], at='start', size=15)
    s.text(at(44, 1)[0] - 20, at(0, .02)[1], t['closed'], ORANGE, at='end', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 404)
    left, mid, right = 116, 350, 584
    chart(s, t['boxes'], dict(e=(left, 46), pi=(mid, 46), ring=(right, 46), small=(left, 150), wins=(mid, 150), bounds=(right, 150), none=(233, 254), both=(233, 358)), [('e', 'small'), ('pi', 'wins'), ('ring', 'bounds'), ('none', 'both')])
    s.arrow(left + 30, 185, 200, 217, INK, 2)
    s.arrow(mid - 30, 185, 266, 217, INK, 2)
    return s


PICTURES = [cabinet, place, ring, curves, areas, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
