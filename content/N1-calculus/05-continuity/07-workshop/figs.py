"""The four pictures of the workshop of N1 5: three sheets, a paper cone, a ruler above the rain, and a line that has only fractions."""
from fractions import Fraction as F
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import SHEETS, cone, fractions

TEXT = {
    'en': dict(
        sheet='sheet', noon='noon', hour='1 hour before', level='height (cm)', spoons=['1 spoon', '2 spoons', '3 spoons', '8 spoons'], ruler='ruler', mark='7.07 cm', line='place on the line (cm)', high='height (cm)', x='x, fractions only', y='height x²', two='no fraction is here',
        titles=['Three curves in the hour before noon with a band of 5 centimetres around 240. The first has waves that become lower, the second is smooth, the third has waves of equal height',
                'Four paper cones with water after 1, 2, 3 and 8 spoons. The levels are 2.4, 3.1, 3.5 and 4.9 centimetres',
                'Points above the fractions of a line of 10 centimetres, a ruler at a height of 2 centimetres, and a mark at 7.07 centimetres',
                'Points of the curve x squared above fractions between 1 and 2. Under a glass there is a gap where the height would be 2']),
    'vi': dict(
        sheet='tờ', noon='giữa trưa', hour='trước trưa 1 giờ', level='mực nước (cm)', spoons=['1 thìa', '2 thìa', '3 thìa', '8 thìa'], ruler='thước', mark='7,07 cm', line='vị trí trên đường thẳng (cm)', high='độ cao (cm)', x='x, chỉ gồm các phân số', y='độ cao x²', two='ở đây không có phân số',
        titles=['Ba đường cong trong một giờ trước giữa trưa với dải 5 xen-ti-mét quanh 240. Đường thứ nhất có sóng thấp dần, đường thứ hai trơn, đường thứ ba có sóng cao bằng nhau',
                'Bốn chiếc phễu giấy đựng nước sau 1, 2, 3 và 8 thìa. Mực nước là 2,4; 3,1; 3,5 và 4,9 xen-ti-mét',
                'Các điểm phía trên những phân số của một đoạn thẳng dài 10 xen-ti-mét, một cây thước ở độ cao 2 xen-ti-mét và một dấu ở 7,07 xen-ti-mét',
                'Các điểm của đường x bình phương phía trên những phân số từ 1 đến 2. Dưới kính lúp có một khe hở ở nơi độ cao đáng lẽ bằng 2']),
}


def sheets(t, num):
    s = Sheet(700, 270)
    for k, f in enumerate(SHEETS):
        x0 = 62 + 214 * k
        y = lambda h: 140 - 8 * (h - 240)
        s.rect(x0, y(245), 190, 80, ORANGE, opacity=.18)
        for h in (230, 240, 250):
            s.line(x0, y(h), x0 + 190, y(h), PALE if h != 240 else GREY, 1)
            if k == 0:
                s.text(x0 - 8, y(h) + 5, num(h), at='end', size=14)
        times = [1 / u for u in (1 + j / 24 for j in range(24 * 34))] if k != 1 else [1 - j / 100 for j in range(101)]
        s.curve([(x0 + 190 * (1 - v), y(f(v) if v else 240)) for v in times], BLUE, 2.2)
        if k != 1:
            a = 1 / 34
            top = 10 * a if k == 0 else 10
            end = 0 if k == 0 else 10
            s.poly([(x0 + 190 * (1 - a), y(240 + top)), (x0 + 190, y(240 + end)), (x0 + 190, y(240 - end)), (x0 + 190 * (1 - a), y(240 - top))], BLUE, None)
        s.line(x0, 46, x0, 234, INK, 1.6)
        s.line(x0, 234, x0 + 190, 234, INK, 1.6)
        s.text(x0 + 95, 36, f'{t["sheet"]} {k + 1}', bold=True)
        s.text(x0, 254, t['hour'], at='start', size=14)
        s.text(x0 + 190, 254, t['noon'], at='end', size=14)
    s.text(8, 18, t['level'], at='start', size=14)
    return s


def cones(t, num):
    s = Sheet(700, 240)
    for k, n in enumerate((1, 2, 3, 8)):
        x, y, c = 95 + 170 * k, 190, 24
        h = cone(5 * n)
        half = h * c / sqrt(3)
        s.poly([(x, y), (x - half, y - h * c), (x + half, y - h * c)], BLUE, None, opacity=.35)
        if n > 1:
            old = cone(5 * n - 5)
            s.line(x - old * c / sqrt(3), y - old * c, x + old * c / sqrt(3), y - old * c, BLUE, 1.6, '5 4')
        s.line(x - half, y - h * c, x + half, y - h * c, BLUE, 3)
        s.poly([(x - 6 * c / sqrt(3), y - 6 * c), (x, y), (x + 6 * c / sqrt(3), y - 6 * c)], 'none', INK, 2.4)
        s.text(x, y - h * c - 9, num(round(h, 1)) + ' cm', size=15, bold=True)
        s.text(x, 220, t['spoons'][k], size=16)
    return s


def ruler(t, num):
    s = Sheet(700, 400)
    c = 30
    p = lambda x, h: (90 + 54 * x, 330 - c * h)
    for x in range(11):
        s.line(*p(x, 0), *p(x, 10), PALE, 1)
        s.line(*p(0, x), *p(10, x), PALE, 1)
        if x % 2 == 0:
            s.text(p(x, 0)[0], 352, num(x), size=14)
            s.text(80, p(0, x)[1] + 5, num(x), at='end', size=14)
    s.line(*p(0, 0), *p(10, 0), INK, 2)
    s.rect(88, p(0, 2)[1], 582, 26, SAND, INK, 1.4, opacity=.75)
    s.line(88, p(0, 2)[1], 670, p(0, 2)[1], INK, 3)
    s.text(662, p(0, 2)[1] + 19, t['ruler'], at='end', size=14)
    for x in fractions(7):
        q = x.denominator
        s.dot(*p(10 * float(x), 10 / q), ORANGE if q <= 5 else BLUE, 6)
    a = p(sqrt(50), 0)
    s.arrow(a[0], 382, a[0], 336, INK, 2)
    s.text(a[0] + 12, 374, t['mark'], at='start', size=14)
    s.text(280, 378, t['line'], size=14)
    s.text(60, 18, t['high'], at='start', size=14)
    return s


def country(t, num):
    s = Sheet(700, 340)
    p = lambda x, y: (70 + 330 * (x - 1), 280 - 72 * (y - 1))
    for v in (1, 2, 3, 4):
        s.line(70, p(1, v)[1], 400, p(1, v)[1], PALE if v != 2 else ORANGE, 1 if v != 2 else 2)
        s.text(60, p(1, v)[1] + 5, num(v), at='end', size=15)
    s.line(70, 280, 400, 280, INK, 1.6)
    s.line(70, 280, 70, 50, INK, 1.6)
    for x in (1, 1.5, 2):
        s.text(p(x, 1)[0], 302, num(x), size=15)
    s.text(235, 328, t['x'], size=15)
    s.text(12, 30, t['y'], at='start', size=15)
    for x in fractions(24):
        s.dot(*p(1 + float(x), (1 + float(x)) ** 2), BLUE, 2.8)
    r = sqrt(2)
    gx, gy = p(r, 2)
    s.add(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="13" fill="none" stroke="{INK}" stroke-width="2"/>')
    s.line(gx + 13, gy, 450, 165, INK, 1.4)
    s.add(f'<circle cx="560" cy="165" r="112" fill="#fff" stroke="{INK}" stroke-width="3"/>')
    s.line(450, 165, 670, 165, ORANGE, 2)
    s.text(655, 157, num(2), at='end', size=15)
    # Under the glass a hundredth of x is 34 wide, and the curve is nearly straight.
    for q in range(1, 21):
        for n in range(q, 2 * q + 1):
            x = F(n, q)
            u = 560 + 3400 * (float(x) - r)
            if abs(u - 560) < 80:
                s.dot(u, 165 - (u - 560) * .95, BLUE, 4)
    s.text(522, 226, '7/5', at='start', size=14)
    s.text(557, 150, '17/12', at='end', size=14)
    s.text(560, 306, t['two'], size=15)
    s.arrow(560, 288, 560, 176, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((sheets, cones, ruler, country), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
