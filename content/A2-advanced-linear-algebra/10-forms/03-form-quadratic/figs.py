"""The pictures of A2 10.3: which heights a form takes."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, INK, ORANGE, SAND, Sheet, both
from sums import q, values

TEXT = {
    'en': dict(
        high='height 3', near='(7/5, 1): 2.96', u='u', v='v', w='u + v', pair='u with v: ½(6 − 1 − 1) = 2', left=['nothing left', 'one left', 'one left'],
        clock='a clock with {} hours', ring='height 0', c1='x² + y² = 3', c2='x² + 3y² = 3', p='(0, 1)',
        road=[('Near misses', '2.96 and 3.000625'), ('Quadratic form', 'one arrow, both feet'), ('Way back', 'three readings, one half'),
              ('Remainders', 'no 3 with fractions'), ('Clocks', 'each number comes'), ('Equivalent', 'in which field?')],
        titles=['A net of points with fifths and a quarter of the circle x² + y² = 3 that meets none of them',
                'Two arrows with the readings 1 and 1 and their sum with the reading 6',
                'Squares of 3 by 3, 4 by 4 and 5 by 5 tiles laid in rows of three, with 0, 1 and 1 tile left',
                'Two tables of x² + y², on a clock with five hours with nine zeros and on a clock with seven hours with one zero',
                'The circle x² + y² = 3 and the ellipse x² + 3y² = 3, which passes through (0, 1)',
                'Six steps from near misses to equivalent forms']),
    'vi': dict(
        high='độ cao 3', near='(7/5; 1): 2,96', u='u', v='v', w='u + v', pair='u với v: ½(6 − 1 − 1) = 2', left=['không thừa', 'thừa một', 'thừa một'],
        clock='đồng hồ có {} giờ', ring='độ cao 0', c1='x² + y² = 3', c2='x² + 3y² = 3', p='(0; 1)',
        road=[('Suýt trúng', '2,96 và 3,000625'), ('Dạng toàn phương', 'một mũi tên, hai chân'), ('Đường trở về', 'đọc ba lần, chia đôi'),
              ('Số dư', 'phân số không cho 3'), ('Đồng hồ', 'số nào cũng có mặt'), ('Tương đương', 'trên trường nào?')],
        titles=['Lưới các điểm phần năm và một phần tư đường tròn x² + y² = 3 không đi qua điểm nào',
                'Hai mũi tên có số chỉ 1 và 1, tổng của chúng có số chỉ 6',
                'Các hình vuông 3 nhân 3, 4 nhân 4 và 5 nhân 5 viên gạch xếp thành hàng ba, thừa 0, 1 và 1 viên',
                'Hai bảng x² + y², trên đồng hồ năm giờ có chín số 0, trên đồng hồ bảy giờ có một số 0',
                'Đường tròn x² + y² = 3 và đường elip x² + 3y² = 3, đường sau đi qua (0; 1)',
                'Sáu bước từ những lần suýt trúng đến các dạng tương đương']),
}


def near(t, num):
    s = Sheet(700, 420)
    p = s.plane(180, 380, 170, (0, 2), (0, 2), num=num)
    for a in range(11):
        for b in range(11):
            s.dot(*p(a / 5, b / 5), INK, 2.5)
    r = sqrt(3)
    s.curve([p(r * cos(k * pi / 80), r * sin(k * pi / 80)) for k in range(41)], ORANGE, 2)
    x, y = p(r * cos(.5), r * sin(.5))
    s.line(x + 3, y - 2, 560, 180, ORANGE, 1.5)
    s.text(568, 185, t['high'], at='start', bold=True, size=17)
    # the neighbourhood of (7/5, 1), ten times as large
    cx, cy, big = 615, 300, 1700
    s.ring(*p(1.4, 1), 9, colour=BLUE, width=2, dash='')
    s.line(p(1.4, 1)[0] + 9, p(1.4, 1)[1] + 3, cx - 62, cy - 18, BLUE, 1.2)
    s.ring(cx, cy, 65, colour=BLUE, width=2, dash='')
    s.dot(cx, cy, INK, 5)
    lines = [(cx + big * (r * cos(a) - 1.4), cy - big * (r * sin(a) - 1)) for a in [.58 + k / 2000 for k in range(150)]]
    s.curve([c for c in lines if (c[0] - cx) ** 2 + (c[1] - cy) ** 2 < 64 ** 2], ORANGE, 3)
    s.text(cx, cy + 86, t['near'], size=14)
    return s


def three(t, num):
    s = Sheet(700, 270)

    def p(x, y):
        return 120 + 130 * x, 215 - 130 * y
    s.poly([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], SAND, None)
    s.arrow(*p(0, 0), *p(1, 0), ORANGE, 5, head=15)
    s.arrow(*p(0, 0), *p(0, 1), BLUE, 5, head=15)
    s.arrow(*p(0, 0), *p(1, 1), INK, 4, head=15)
    for (x, y), name, val in ((p(1, 0), t['u'], 1), (p(0, 1), t['v'], 1), (p(1, 1), t['w'], 6)):
        up = y < 200
        s.text(x - 4, y + (-34 if up else 24), name, bold=True, size=17)
        s.text(x - 4, y + (-13 if up else 45), f'Q = {num(val)}')
    s.rect(370, 105, 290, 60, SAND, INK, r=8)
    s.text(515, 141, t['pair'], size=18, bold=True)
    return s


def tiles(t, num):
    s, a = Sheet(700, 300), 24
    for x0, n, word in zip((60, 250, 480), (3, 4, 5), t['left'], strict=True):
        for i in range(n):
            for j in range(n):
                s.rect(x0 + i * a, 16 + j * a, a - 3, a - 3, BLUE, r=2, opacity=.55)
        s.arrow(x0 + n * a / 2 - 1, 20 + n * a, x0 + n * a / 2 - 1, 44 + n * a, INK, 2)
        for k in range(n * n):
            i, j = divmod(k, 3)
            last = k == n * n - 1 and n % 3
            x, y = x0 + (i % 3) * (3 * 13 + 9) - 14, 52 + n * a + (i // 3) * 26
            s.rect(x + j * 13, y, 11, 18, ORANGE if last else BLUE, r=1, opacity=1 if last else .55)
        s.text(x0 + n * a / 2, 282, f'{n}² = {n * n}: {word}')
    return s


def clocks(t, num):
    s = Sheet(700, 330)
    for x0, p, a in ((40, 5, 44), (350, 7, 36)):
        side, y0 = p * a, 28
        for y, row in enumerate(values(p)):
            for x, v in enumerate(row):
                cx, cy = x0 + x * a, y0 + (p - 1 - y) * a
                s.cell(cx, cy, a, a, num(v), ORANGE if v == 3 else SAND, .45 if v == 3 else 1)
                if v == 0:
                    s.ring(cx + a / 2 - .5, cy + a / 2 - .5, a / 2 - 6, colour=INK, width=2, dash='')
            s.text(x0 - 14, y0 + (p - 1 - y) * a + a / 2 + 5, num(y), size=14)
            s.text(x0 + y * a + a / 2, y0 + side + 18, num(y), size=14)
        s.text(x0 + side + 10, y0 + side + 18, 'x', italic=True)
        s.text(x0 - 14, 20, 'y', italic=True)
        s.text(x0 + side / 2, 322, t['clock'].format(p), bold=True)
    return s


def curves(t, num):
    s = Sheet(700, 330)
    p = s.plane(270, 155, 70, (-3, 3), (-2, 2), numbers=False)
    for k in range(-3, 4):
        s.text(p(k, 0)[0], p(0, -2)[1] + 22, num(k), size=14)
    for k in range(-2, 3):
        s.text(p(-3, 0)[0] - 10, p(0, k)[1] + 5, num(k), at='end', size=14)
    r = sqrt(3)
    ring = [k * pi / 60 for k in range(121)]
    s.curve([p(r * cos(a), r * sin(a)) for a in ring], ORANGE, 3)
    s.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in [p(r * cos(a), sin(a)) for a in ring]), 'none', BLUE, 3, extra='stroke-dasharray="9 5"')
    s.dot(*p(0, 1), INK, 6)
    s.text(p(0, 1)[0] + 10, p(0, 1)[1] - 10, t['p'], at='start', bold=True)
    assert q(0, 1) == 1
    s.line(530, 90, 575, 90, ORANGE, 3)
    s.text(585, 95, t['c1'], at='start')
    s.line(530, 130, 575, 130, BLUE, 3, dash='9 5')
    s.text(585, 135, t['c2'], at='start')
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    for k, picture in enumerate([near(t, num), three(t, num), tiles(t, num), clocks(t, num), curves(t, num), road]):
        picture.save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
