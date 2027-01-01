"""The pictures of the workshop of A2 Chapter 10: eight rods, tea, squared paper, four products."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import PRODUCTS, RODS, clock

TEXT = {
    'en': dict(
        floors='three floors', sep=',', crisp='crisp', bowl='bowl', depth=['a little', 'deeper', 'deeper still'], tea='wet',
        clocks=['clock with 11 hours', 'clock with 13 hours'], on='first number on the left', rules=['dot product', 'signed area', 'floor meter'],
        sums=['3 + 8 = 11', '4 − 6 = −2', '2·3 + 4 + 6 + 2·8 = 32'],
        titles=['Eight rods with whole numbers in the upper half of the plane, and the formulas of three floors',
                'Where a crisp and a bowl get wet, seen from above, at three depths',
                'Two square tables of remainders with the places that have the remainder 0, for 13 in two colours',
                'A counter with four products and three rules that use them']),
    'vi': dict(
        floors='ba cái nền', sep=';', crisp='lát khoai', bowl='cái bát', depth=['một chút', 'sâu hơn', 'sâu hơn nữa'], tea='ướt',
        clocks=['đồng hồ 11 giờ', 'đồng hồ 13 giờ'], on='số thứ nhất ở bên trái', rules=['tích vô hướng', 'diện tích có dấu', 'máy đo của nền'],
        sums=['3 + 8 = 11', '4 − 6 = −2', '2·3 + 4 + 6 + 2·8 = 32'],
        titles=['Tám cây thước ghi bằng số nguyên ở nửa trên của mặt phẳng, và công thức của ba cái nền',
                'Chỗ bị ướt của lát khoai và của cái bát, nhìn từ trên xuống, ở ba độ sâu',
                'Hai bảng ô vuông các số dư, tô những ô có số dư 0, bảng 13 dùng hai màu',
                'Một quầy bày bốn tích và ba quy tắc lấy hàng ở đó']),
}


def minus(v):
    return str(v).replace('-', '−')


def fan(t, num):
    s = Sheet(700, 290)

    def p(x, y):
        return 230 + 100 * x, 255 - 100 * y
    for k in range(-2, 3):
        s.line(*p(k, 0), *p(k, 2), GREY, .6)
    for k in range(3):
        s.line(*p(-2, k), *p(2, k), GREY, .6)
    for v in RODS:
        s.arrow(*p(0, 0), *p(*v), BLUE, 3.5, head=12)
        x, y = p(*v)
        s.rect(x - 24, y - 27, 48, 20, 'white')
        s.text(x, y - 11, f"({minus(v[0])}{t['sep']} {v[1]})", bold=True, size=15)
    s.dot(*p(0, 0), INK, 5)
    s.text(230, 280, f"(0{t['sep']} 0)", size=15)
    s.text(580, 85, t['floors'], bold=True)
    for k, words in enumerate(('x² + 4xy + y²', 'x² + xy + y²', 'x² + 2xy + y²')):
        s.cell(500, 105 + 44 * k, 160, 34, words, SAND, 1)
    return s


def tea(t, num):
    """Wet parts from above. The crisp has the height y^2 - 0.6 x^2 over an oval, the bowl x^2 + y^2 over a disc."""
    s = Sheet(700, 360)
    u = 42
    for k in range(3):
        s.text(240 + 185 * k, 28, t['depth'][k], size=17)
    s.text(30, 118, t['crisp'], at='start', bold=True)
    s.text(30, 265, t['bowl'], at='start', bold=True)
    for k, level in enumerate((-1, 0, .4)):
        cx, cy = 240 + 185 * k, 110
        rim = [(x / 50, 1.3 * sqrt(1 - (x / 100) ** 2)) for x in range(-100, 101)]
        s.poly([(cx + u * x, cy - u * y) for x, y in rim + [(x, -y) for x, y in reversed(rim)]], 'white', INK, 2)

        def half(x, level=level):
            return min(sqrt(max(0, level + .6 * x * x)), 1.3 * sqrt(max(0, 1 - x * x / 4)))
        start = sqrt(max(0, -level / .6))
        runs = [(-2, 2)] if level > 0 else [(-2, -start), (start, 2)]
        for a, b in runs:
            up = [(a + (b - a) * j / 120) for j in range(121)]
            pts = [(cx + u * x, cy - u * half(x)) for x in up] + [(cx + u * x, cy + u * half(x)) for x in reversed(up)]
            s.poly(pts, BLUE, None, opacity=.45)
        s.ring(cx, 260, 62, colour=INK, width=2, dash='')
        s.ring(cx, 260, 62 * sqrt((.1, .35, .7)[k]), colour=BLUE, width=1, dash='')
        s.poly([(cx + 62 * sqrt((.1, .35, .7)[k]) * cos(a * pi / 60), 260 + 62 * sqrt((.1, .35, .7)[k]) * sin(a * pi / 60)) for a in range(120)], BLUE, None, opacity=.45)
    s.rect(240, 336, 26, 14, BLUE, INK, 1, opacity=.45)
    s.text(276, 349, t['tea'], at='start')
    return s


def paper(t, num):
    s = Sheet(700, 360)
    for x0, n, u, words in ((50, 11, 25, t['clocks'][0]), (375, 13, 22, t['clocks'][1])):
        y0, zero = 325, set(clock(n))
        s.text(x0 + n * u / 2, 26, words, bold=True, size=18)
        for x in range(n):
            s.text(x0 + u * (x + .5), y0 + 19, str(x), size=14)
            s.text(x0 - 7, y0 - u * (x + .5) + 5, str(x), size=14, at='end')
            for y in range(n):
                left, top = x0 + u * x, y0 - u * (y + 1)
                first = n == 11 or y == 5 * x % n
                s.rect(left, top, u, u, (ORANGE if first else BLUE) if (x, y) in zero else 'white', GREY, .8)
                if n == 13 and (x, y) == (0, 0):
                    s.poly([(left, top), (left + u, top), (left + u, top + u)], BLUE)
                assert (x, y) not in zero or first or y == 8 * x % n
    return s


def counter(t, num):
    s = Sheet(700, 290)
    rows = [[str(PRODUCTS[0]), str(PRODUCTS[1])], [str(PRODUCTS[2]), str(PRODUCTS[3])]]
    s.matrix(294, 72, rows)
    for k, w in enumerate(('3', '4')):
        s.text(322 + 56 * k, 56, w, bold=True, size=18)
    for k, w in enumerate(('1', '2')):
        s.text(272, 98 + 38 * k, w, bold=True, size=18)
    s.text(350, 26, f"u = (1{t['sep']} 2),  v = (3{t['sep']} 4)", bold=True)
    for k in range(3):
        x = 125 + 225 * k
        s.arrow(350 + 45 * (k - 1), 165, x, 205, GREY, 2)
        s.rect(x - 105, 210, 210, 64, SAND, INK, 1.5, r=10)
        s.text(x, 236, t['rules'][k], bold=True)
        s.text(x, 260, t['sums'][k])
    return s


def draw(lang, t, num):
    for k, picture in enumerate((fan(t, num), tea(t, num), paper(t, num), counter(t, num))):
        picture.save(f'{k + 1:02d}', lang, t['titles'][k])


if __name__ == '__main__':
    both(draw, TEXT)
