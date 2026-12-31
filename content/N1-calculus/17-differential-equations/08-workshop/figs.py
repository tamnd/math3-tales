"""The five pictures of the workshop of N1 17: the hook, the bottle, the spoons, four fields, and the 17 chapters as a river."""
from math import hypot, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import bottle, drop, spoon, steps, way

# chapter: column and row on the map, and then the ways from one chapter to another
PLACES = {1: (0, 0), 2: (1, 0), 3: (2, 0), 4: (3, 0), 5: (1, 1), 6: (2, 1), 14: (4, 1), 7: (0, 2), 8: (1, 2), 10: (3, 2), 15: (4, 2),
          9: (0, 3), 11: (2, 3), 16: (4, 3), 12: (3, 4), 13: (2, 4), 17: (0, 5)}
WAYS = ((1, 2), (2, 3), (3, 4), (2, 5), (3, 6), (5, 6), (5, 7), (6, 8), (7, 8), (6, 10), (8, 9), (8, 11), (10, 11), (11, 12), (11, 13), (4, 14), (14, 15), (15, 16), (8, 17), (9, 17), (11, 17), (12, 17), (13, 17), (14, 17), (16, 17))
MOUTH = {8: ((210, 235), (210, 450)), 9: ((66, 325), (66, 450)), 11: ((302, 325), (246, 450)), 12: ((492, 415), (492, 450)), 13: ((350, 415), (350, 450)),
         14: ((571, 128), (563, 128), (563, 450)), 16: ((634, 325), (634, 450))}  # the ways into chapter 17, which is as wide as the map
FIELDS = (('A', lambda x, y: -y), ('B', lambda x, y: x + y), ('C', lambda x, y: x), ('D', lambda x, y: y * y))

TEXT = {
    'en': dict(
        comma=',', x='metres to the east', y='metres to the north', chain='the chain, at 5 m', line='calculated, steps of 1 m', cork='the way of the cork', start='start: 1.125 m',
        min='time (minutes)', cm='height (cm), and its root', high='the height', root='its root', guess='the guess', sec='time (seconds)', swing='above or below the middle (cm)',
        small='one spoon, small swing', large='one spoon, large swing', four='four spoons, large swing',
        names=dict(zip(range(1, 18), ('no holes', 'nearer', 'it comes to rest', 'endless sums', 'no jump', 'no height missing', 'slope', 'the whole curve', 'copies', 'area', 'two books meet', 'tools', 'numbers',
                                      'limits of curves', 'long polynomials', 'eˣ, sin, π', 'tomorrow'), strict=True)),
        titles=['The basin from above with its small stripes. A broken line from 1.125 at the west wall comes to the chain at 5 metres, and the true way from the same start comes to 6.51',
                'The height of the water falls along a curve from 16 to 0 in 4 minutes, its root along a straight line from 4 to 0. A dashed line reaches 0 after 2.1 minutes',
                'Three waves over 2 seconds. The small and the large wave of one spoon pass through 0 at the same moments, and the wave of four spoons is twice as long',
                'Four square fields of small stripes with the letters A, B, C and D',
                'Seventeen boxes with arrows. From chapter 1 the ways spread out to sums, slopes and areas, meet in chapter 11, and seven of them come together in a wide box, chapter 17']),
    'vi': dict(
        comma='', x='số mét về phía đông', y='số mét về phía bắc', chain='sợi xích, ở mức 5 m', line='phép tính, bước 1 m', cork='đường của nút bấc', start='xuất phát: 1,125 m',
        min='thời gian (phút)', cm='độ cao (cm), và căn của độ cao', high='độ cao', root='căn của độ cao', guess='điều ta đoán', sec='thời gian (giây)', swing='độ lệch khỏi chỗ giữa (cm)',
        small='một thìa, dao động hẹp', large='một thìa, dao động rộng', four='bốn thìa, dao động rộng',
        names=dict(zip(range(1, 18), ('hết lỗ hổng', 'gần hơn', 'sẽ dừng lại', 'tổng vô hạn', 'không nhảy', 'không sót độ cao', 'độ dốc', 'cả đường cong', 'bản sao', 'diện tích', 'hai sổ gặp nhau', 'dụng cụ', 'con số',
                                      'giới hạn của hàm', 'đa thức vô tận', 'eˣ, sin, π', 'ngày mai'), strict=True)),
        titles=['Bồn nước nhìn từ trên xuống với các vạch nhỏ. Đường gấp khúc từ 1,125 ở tường tây đến đúng sợi xích ở mức 5 mét, đường đi thật từ cùng chỗ ấy đến mức 6,51',
                'Độ cao của nước giảm theo một đường cong từ 16 về 0 trong 4 phút, căn của độ cao giảm theo một đường thẳng từ 4 về 0. Đường đứt nét về 0 sau 2,1 phút',
                'Ba đường sóng trong 2 giây. Sóng hẹp và sóng rộng của một chiếc thìa qua mức 0 cùng lúc, còn sóng của bốn chiếc thìa dài gấp đôi',
                'Bốn trường hướng hình vuông gồm các vạch nhỏ, mang chữ A, B, C và D',
                'Mười bảy ô với các mũi tên. Từ chương 1 các đường tỏa ra đến tổng, độ dốc và diện tích, gặp nhau ở chương 11, rồi bảy đường cùng đổ về một ô rộng, chương 17']),
}


def frame(s, num, box, xs, ys, xname, yname, comma=','):
    """A small graph in the box (left, top, width, height). It returns the function from values to places."""
    (x0, y0, w, h), (a, b), (c, d) = box, (xs[0], xs[-1]), (ys[0], ys[-1])

    def at(x, y):
        return x0 + (x - a) / (b - a) * w, y0 + h - (y - c) / (d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), PALE, 1)
        s.text(x0 - 8, at(a, v)[1] + 5, f'{v:,}'.replace(',', comma) if v >= 1000 else num(v, 3) if 0 < v < .01 else num(v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, f'{v:,}'.replace(',', comma) if v >= 1000 else num(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.line(x0, y0 + h, x0, y0 - 8, GREY, 1.5)
    s.text(x0 + w / 2, y0 + h + 44, xname, size=15)
    s.text(x0 - 8, y0 - 18, yname, at='start', size=15)
    return at


def graph(at, f, a, b, n=90):
    return [at(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)]


def stripes(s, at, rule, xs, ys, size):
    for x in xs:
        for y in ys:
            (a, b), (c, d) = at(x, y), at(x + .01, y + .01 * rule(x, y))
            k = size / hypot(c - a, d - b)
            s.line(a - k * (c - a), b - k * (d - b), a + k * (c - a), b + k * (d - b), GREY, 1.6)


def hook(t, num):
    s = Sheet(700, 420)
    at = frame(s, num, (70, 46, 430, 310), (0, 1, 2, 3), range(8), t['x'], t['y'])
    stripes(s, at, lambda x, y: y - x, [k / 4 for k in range(1, 12)], [k / 2 for k in range(1, 14)], 8)
    s.line(*at(3, 0), *at(3, 7), INK, 2, '3 5')
    start = drop(1)
    s.curve(graph(at, lambda x: way(start, x), 0, 3), BLUE, 4)
    line = steps(start, 1)
    s.curve([at(*p) for p in line], ORANGE, 3)
    for p in line:
        s.dot(*at(*p), ORANGE, 5)
    s.rect(at(3, 5)[0] - 6, at(3, 5)[1] - 11, 12, 22, INK, INK)
    x = at(3, 0)[0] + 16
    s.text(x, at(0, 5)[1] + 5, t['chain'], at='start', bold=True, size=15)
    s.text(x, at(0, 4.4)[1] + 5, t['line'], ORANGE, at='start', size=15)
    s.text(x, at(0, way(start, 3))[1] + 5, num(way(start, 3)) + ' m', BLUE, at='start', bold=True, size=15)
    s.text(x, at(0, 5.95)[1] + 5, t['cork'], BLUE, at='start', size=15)
    s.text(x, at(0, 1.125)[1] + 5, t['start'], at='start', size=15)
    return s


def bottles(t, num):
    s = Sheet(700, 380)
    at = frame(s, num, (80, 46, 540, 270), (0, 1, 2, 3, 4), (0, 4, 8, 12, 16), t['min'], t['cm'])
    s.line(*at(0, 16), *at(32 / 15, 0), GREY, 2.5, '8 6')
    s.curve(graph(at, bottle, 0, 4), BLUE, 4)
    s.line(*at(0, 4), *at(4, 0), ORANGE, 3)
    for k in range(9):
        s.dot(*at(k / 2, bottle(k / 2)), BLUE, 6)
        s.dot(*at(k / 2, sqrt(bottle(k / 2))), ORANGE, 5)
    s.text(at(1.12, 0)[0], at(0, 9.6)[1], t['high'], BLUE, at='start', bold=True, size=15)
    s.text(at(.12, 0)[0], at(0, 2)[1], t['root'], ORANGE, at='start', bold=True, size=15)
    s.text(at(1.2, 0)[0] - 12, at(0, 5.4)[1], t['guess'], '#666', at='end', bold=True, size=15)
    return s


def spoons(t, num):
    s = Sheet(700, 370)
    at = frame(s, num, (70, 76, 580, 230), (0, .5, 1, 1.5, 2), (-3, -2, -1, 0, 1, 2, 3), t['sec'], t['swing'])
    s.line(*at(0, 0), *at(2, 0), GREY, 1.5)
    for n, size, colour, width in ((1, 1, INK, 2.5), (1, 3, BLUE, 3.5), (4, 3, ORANGE, 3.5)):
        s.curve(graph(at, lambda x, n=n, size=size: spoon(n, x, size), 0, 2, 160), colour, width)
    for x, colour, name in ((70, BLUE, t['large']), (278, INK, t['small']), (480, ORANGE, t['four'])):
        s.line(x, 20, x + 24, 20, colour, 4)
        s.text(x + 32, 25, name, colour, at='start', size=15)
    return s


def fields(t, num):
    s = Sheet(700, 220)
    for k, (name, rule) in enumerate(FIELDS):
        left = 14 + 174 * k

        def at(x, y, left=left):
            return left + 75 + 34 * x, 108 - 34 * y
        s.rect(left - 2, 31, 154, 154, 'none', PALE, r=4)
        s.line(*at(-2.2, 0), *at(2.2, 0), PALE, 2)
        s.line(*at(0, -2.2), *at(0, 2.2), PALE, 2)
        stripes(s, at, rule, [i / 2 for i in range(-4, 5)], [i / 2 for i in range(-4, 5)], 7)
        s.text(left + 75, 22, name, bold=True, size=17)
        s.text(at(2, 0)[0], 204, 'x = 2', size=14, at='end')
        s.text(at(-2, 0)[0], 204, 'x = −2', size=14, at='start')
    return s


def river(t, num):
    s = Sheet(700, 512)
    w, h = 124, 50

    def corner(n):
        c, r = PLACES[n]
        return 4 + 142 * c, 4 + 90 * r
    for a, b in WAYS:
        if b == 17:
            *bends, last, end = MOUTH[a]
            if bends:
                s.curve([*bends, last], BLUE, 2.4)
            s.arrow(*last, *end, BLUE, 2.4)
            continue
        (x, y), (u, v) = corner(a), corner(b)
        side = (u > x) - (u < x)
        if y == v:
            s.arrow(x + w + 1, y + h / 2, u - 2, v + h / 2, BLUE, 2.4)
        else:
            s.arrow(x + w / 2 + side * 40, y + h + 1, u + w / 2 - side * 40, v - 2, BLUE, 2.4)
    for n, name in t['names'].items():
        x, y = corner(n)
        w = 692 if n == 17 else 124
        s.rect(x, y, w, h, '#fbeee2' if n == 17 else SAND, ORANGE if n == 17 else INK, r=9)
        s.text(x + w / 2, y + 20, str(n), bold=True, size=15)
        s.text(x + w / 2, y + 40, name, size=14)
    return s


def draw(lang, t, num):
    for n, picture in enumerate((hook, bottles, spoons, fields, river)):
        picture(t, num).save(f'{n + 1:02d}', lang, t['titles'][n])


both(draw, TEXT)
