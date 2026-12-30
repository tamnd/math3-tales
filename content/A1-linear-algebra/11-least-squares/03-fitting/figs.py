"""The seven pictures of A1 11.3: the apple tree, two lines, the pin, and a curve that leaves the garden."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BEST, MEAN, NEXT, ONE_DAY, SILL, TALL, TOUCHES, WEEKS, area, curve, residual, value

GREEN = '#5b8a3c'
TEXT = {
    'en': dict(
        week='week', tall='height (cm)', sill='the sill, 12 cm', scope='telescope', his="Oliver's line: y = 2 + t", best='Regression line: y = 1.8 + 1.4t', sum='sum of squares',
        one='ones', weeks='weeks', heights='heights', sunday='Sunday', pin='the pin', mean='mean week 2', meany='mean height', same='every slope is as good',
        after='the next Sunday: 9 cm', line='line', bent='curve with t⁴', says='27 cm',
        road=[('Five Sundays', 'weeks and heights'), ('Matrix', 'ones and weeks'), ('Normal equations', 'two for two unknowns'),
              ('Regression line', '1.8 + 1.4t'), ('A new Sunday', 'judges the rule'), ('Forecast', 'near the dots')],
        titles=['Five small trees with the heights 2, 3, 5, 5 and 8 cm. A dashed line at 12 cm is the sill with the telescope',
                "Two lines through the same five dots with squares on their misses. Oliver's line has the area 5, the regression line 1.6",
                'A matrix with a column of ones and a column of the weeks 0 to 4, multiplied by a and b, beside the heights 2, 3, 5, 5, 8',
                'Five dots, the mean point (2, 4.6) with a pin, the regression line through it and other lines turned around it',
                'Five dots above each other at week 2 and four lines of different slopes through their mean point',
                'The regression line and the curve of degree four through five dots. In week 5 the curve is at 27 cm, the line at 8.8, the tree at 9',
                'Six steps from five Sundays to a forecast']),
    'vi': dict(
        week='tuần', tall='chiều cao (cm)', sill='bậu cửa, 12 cm', scope='kính thiên văn', his='Đường của Oliver: y = 2 + t', best='Đường hồi quy: y = 1,8 + 1,4t', sum='tổng bình phương',
        one='toàn số 1', weeks='tuần', heights='chiều cao', sunday='Chủ nhật', pin='chiếc đinh', mean='tuần trung bình 2', meany='chiều cao trung bình', same='độ dốc nào cũng tốt như nhau',
        after='chủ nhật sau: 9 cm', line='đường thẳng', bent='đường cong có t⁴', says='27 cm',
        road=[('Năm chủ nhật', 'tuần và chiều cao'), ('Ma trận', 'cột toàn số 1, cột tuần'), ('Phương trình chuẩn', 'hai ẩn, hai phương trình'),
              ('Đường hồi quy', '1,8 + 1,4t'), ('Một chủ nhật mới', 'chấm điểm quy tắc'), ('Dự đoán', 'gần các chấm thôi')],
        titles=['Năm cây nhỏ cao 2, 3, 5, 5 và 8 cm. Đường đứt nét ở 12 cm là bậu cửa sổ có kính thiên văn',
                'Hai đường thẳng qua cùng năm chấm, trên mỗi chỗ lệch có một hình vuông. Đường của Oliver có diện tích 5, đường hồi quy 1,6',
                'Ma trận có một cột toàn số 1 và một cột các tuần 0 đến 4, nhân với a và b, bên cạnh các chiều cao 2, 3, 5, 5, 8',
                'Năm chấm, điểm trung bình (2; 4,6) có đinh ghim, đường hồi quy qua đó và các đường khác xoay quanh nó',
                'Năm chấm đứng trên đầu nhau ở tuần 2 và bốn đường có độ dốc khác nhau qua điểm trung bình',
                'Đường hồi quy và đường cong bậc bốn qua năm chấm. Ở tuần 5 đường cong lên tới 27 cm, đường thẳng 8,8, cái cây 9',
                'Sáu bước từ năm chủ nhật đến một lời dự đoán']),
}


def leaf(s, x, y, side, u=1.0):
    s.path(f'M{x} {y}C{x + side * 10 * u} {y - 15 * u} {x + side * 26 * u} {y - 12 * u} {x + side * 30 * u} {y - 2 * u}C{x + side * 20 * u} {y + 6 * u} {x + side * 8 * u} {y + 5 * u} {x} {y}Z', fill=GREEN)


def trees(t, num):
    s, y0, u = Sheet(700, 370), 310, 21
    for k in range(0, 13, 2):
        s.line(78, y0 - k * u, 84, y0 - k * u, GREY, 1.5)
        s.text(70, y0 - k * u + 5, k, '#555', at='end', size=14)
    s.line(84, y0, 84, y0 - 12.6 * u, GREY, 1.5)
    s.text(40, 20, t['tall'], at='start', size=15)
    s.rect(84, y0, 440, 10, '#9db97f')
    for i, h in enumerate(TALL):
        x, top = 135 + i * 85, y0 - h * u
        s.line(x, y0, x, top, '#6d8b45', 5)
        leaf(s, x, top, 1, .62 + h / 20)
        leaf(s, x, top, -1, .62 + h / 20)
        s.text(x, y0 + 32, i, size=16)
        s.text(x + 13, y0 - 10, h, at='start', bold=True)
    s.text(305, y0 + 54, t['week'], size=15)
    y = y0 - SILL * u
    s.line(84, y, 560, y, INK, 1.5, '6 5')
    s.rect(560, y, 16, y0 - y + 10, '#b9a27e')
    s.text(552, y + 24, t['sill'], at='end', size=15)
    s.poly([(566, y - 20), (566, y - 4), (664, y + 12), (668, y - 20)], '#d8b24c', INK, 1.5)
    s.line(622, y + 4, 604, y0 + 8, INK, 4)
    s.line(622, y + 4, 648, y0 + 8, INK, 4)
    s.text(616, y - 34 + 8, t['scope'], size=15) if y > 50 else s.text(636, y + 200, t['scope'], at='middle', size=15)
    return s


def frame(s, t, x0, y0, u, v, top, right=4, step=2, low=0):
    """The axes of week and height. Week 0 stands a little to the right of the axis, so its dot does not hide a number."""
    y0, axis, x0 = y0 + low * v, x0, x0 + 24
    base = y0 - low * v
    s.arrow(axis, base, x0 + right * u + 26, base, GREY, 1.5, head=8)
    s.arrow(axis, base, axis, y0 - top * v - 14, GREY, 1.5, head=8)
    for k in range(right + 1):
        s.text(x0 + k * u, base + 20, k, '#555', size=14)
    for k in range(low + step, top + 1, step):
        s.line(axis - 4, y0 - k * v, axis, y0 - k * v, GREY, 1.5)
        s.text(axis - 9, y0 - k * v + 5, k, '#555', at='end', size=14)
    s.text(x0 + right * u / 2, base + 42, t['week'], size=15)
    s.text(axis - 26, y0 - top * v - 24, t['tall'], at='start', size=15)
    return lambda a, b: (x0 + float(a) * u, y0 - float(b) * v)


def two(t, num):
    s = Sheet(700, 400)
    for i, (c, word) in enumerate(((TOUCHES, t['his']), (BEST, t['best']))):
        u = 34
        p = frame(s, t, 46 + i * 350, 340, 58, u, 8)
        s.text(200 + i * 350, 24, word, bold=True, size=15)
        for w, h, r in zip(WEEKS, TALL, residual(c), strict=True):
            a, m = p(w, h), p(w, value(c, w))
            side = abs(float(r)) * u
            if side:
                left = a[0] - side if w == 4 else a[0]
                s.rect(left, min(a[1], m[1]), side, side, ORANGE, ORANGE, 1.2, opacity=.25)
                s.line(*a, *m, INK, 2.5)
        s.line(*p(-.25, value(c, -.25)), *p(4.3, value(c, 4.3)), BLUE, 3)
        for w, h in zip(WEEKS, TALL, strict=True):
            s.dot(*p(w, h), ORANGE, 6)
        s.text(292 + i * 350, 310, f"{t['sum']}: {num(float(area(c)))}", at='end', bold=True)
    return s


def matrix(t, num):
    s, w, h, y = Sheet(700, 300), 50, 38, 48
    for i, k in enumerate(WEEKS):
        s.text(104, y + 26 + i * 43, f"{t['sunday']} {k}", at='end', size=15)
    s.matrix(130, y, [[1, k] for k in WEEKS], w, h, lambda i, j: (ORANGE if j else BLUE, .18))
    s.text(150, y - 18, t['one'], size=15)
    s.text(212, y - 18, t['weeks'], size=15)
    s.matrix(272, y + 64, [['a'], ['b']], w, h, lambda i, j: (ORANGE if i else BLUE, .18))
    s.text(353, y + 113, '≈', size=26)
    s.matrix(388, y, [[v] for v in TALL], w, h)
    s.text(413, y - 18, t['heights'], size=15)
    for i, (k, v) in enumerate(zip(WEEKS, TALL, strict=True)):
        s.text(498, y + 26 + i * 43, f'a + {k}b ≈ {v}' if k > 1 else ('a + b ≈ 3' if k else 'a ≈ 2'), at='start', size=17)
    s.text(155, 286, 'a ×', size=15)
    s.text(212, 286, 'b ×', size=15)
    return s


def pin(t, num):
    s = Sheet(700, 390)
    p = frame(s, t, 130, 335, 95, 32, 9)
    m, my = MEAN
    for slope in (.5, .95, 1.85, 2.3):
        s.line(*p(0 if my - 2 * slope > 0 else .2, my + ((0 if my - 2 * slope > 0 else .2) - 2) * type(my)(slope).limit_denominator(100)), *p(3.9, my + type(my)(slope).limit_denominator(100) * type(my)(19, 10)), GREY, 1.3, '5 5')
    s.line(*p(-.2, value(BEST, -.2)), *p(4.2, value(BEST, 4.2)), BLUE, 3.5)
    x, y = p(m, my)
    s.line(x, y, *p(2, 0), INK, 1.3, '3 4')
    s.line(x, y, *p(0, my), INK, 1.3, '3 4')
    for w, h in zip(WEEKS, TALL, strict=True):
        s.dot(*p(w, h), ORANGE, 6)
    s.line(x, y, x + 20, y + 34, INK, 2.5)
    s.dot(x, y, INK, 7)
    s.text(x + 28, y + 50, f"{t['pin']} (2{';' if num(.5) == '0,5' else ','} {num(4.6)})", at='start', bold=True)
    s.text(p(0, my)[0] + 8, p(0, my)[1] - 10, f"{t['meany']} {num(4.6)}", at='start', size=15)
    s.text(p(2, 0)[0] + 8, p(2, 0)[1] - 12, t['mean'], at='start', size=15)
    return s


def oneday(t, num):
    s = Sheet(700, 370)
    p = frame(s, t, 150, 315, 90, 62, 7, step=1, low=3)
    for slope in (-.7, 0, .55, 1):
        s.line(*p(.15, 5 - 1.85 * slope), *p(3.85, 5 + 1.85 * slope), BLUE, 2.2)
    for v in ONE_DAY:
        s.dot(*p(2, v), ORANGE, 3.6)
    s.text(540, 172, t['same'].split(' ')[0] + ' ' + ' '.join(t['same'].split(' ')[1:3]), at='start', size=15, bold=True)
    s.text(540, 192, ' '.join(t['same'].split(' ')[3:]), at='start', size=15, bold=True)
    return s


def wild(t, num):
    s = Sheet(700, 400)
    p = frame(s, t, 70, 345, 92, 10.6, 28, right=5, step=4)
    four = curve(4)
    pts = [k / 40 for k in range(-1, 201)]
    s.curve([p(k, value(four, k)) for k in pts], ORANGE, 3)
    s.line(*p(0, value(BEST, 0)), *p(5.2, value(BEST, 5.2)), BLUE, 3)
    for w, h in zip(WEEKS, TALL, strict=True):
        s.dot(*p(w, h), INK, 6)
    s.dot(*p(5, 27), ORANGE, 7)
    s.text(p(5, 27)[0] + 14, p(5, 27)[1] + 5, t['says'], at='start', bold=True)
    s.text(p(4.5, 19)[0] - 12, p(4.5, 19)[1], t['bent'], at='end', bold=True)
    x, y = p(5, NEXT)
    s.ring(x, y, 10, 10, INK, 2, '')
    s.line(x + 9, y + 8, x + 14, y + 34, GREY, 1.2)
    s.text(672, y + 50, t['after'], at='end', size=15)
    s.text(p(3.1, 3)[0], p(3.1, 3)[1], t['line'], at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (trees, two, matrix, pin, oneday, wild, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
