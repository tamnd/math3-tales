"""The six pictures of A2 13.1, drawn from the plate 3 0 over 4 5 in sums.py."""
from math import cos, pi, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import MAX, ONE, TWO_SQUARED, A, column_sum, push, row_sum, square

TEXT = {
    'en': dict(
        push='push', answer='answer', times=['first push', 'second push'],
        ruler=['sum', 'length', 'largest entry'], one='size 1', worst='worst push',
        ceiling='ceiling', length='length of the answer', angle='direction of the push, in degrees',
        down=['down the columns', 'along the rows'], largest='largest:',
        road=[('A ruler', 'three good habits'), ('Pushes of size 1', 'diamond, circle, square'), ('The worst push', 'the largest answer'),
              ('Add and look', 'columns or rows'), ('A ceiling', 'for every push'), ('Two in a row', 'the ceilings multiply')],
        titles=['Two planes. The push (1, 0) goes to (3, 4), and the push (0, 1) goes to (0, 5)',
                'A diamond in a circle in a square. All three go through (1, 0) and (0, 1)',
                'A wave between 2.24 and 6.71. It is highest at 45 and 225 degrees',
                'Three shapes made by the plate from the diamond, the circle and the square. An orange arrow goes to (3, 4), to (2.12, 6.36) and to (3, 9)',
                'The plate two times. The columns add up to 7 and 5, the rows to 3 and 9',
                'Six steps: ruler, pushes of size 1, worst push, columns or rows, ceiling, two in a row']),
    'vi': dict(
        push='cú đẩy', answer='câu trả lời', times=['cú đẩy thứ nhất', 'cú đẩy thứ hai'],
        ruler=['tổng', 'độ dài', 'số lớn nhất'], one='cỡ 1', worst='cú đẩy tệ nhất',
        ceiling='trần', length='độ dài câu trả lời', angle='hướng của cú đẩy, tính bằng độ',
        down=['cộng dọc theo cột', 'cộng ngang theo hàng'], largest='lớn nhất:',
        road=[('Một cây thước', 'có đủ ba nết tốt'), ('Cú đẩy cỡ 1', 'thoi, tròn, vuông'), ('Cú đẩy tệ nhất', 'câu trả lời to nhất'),
              ('Cộng rồi nhìn', 'theo cột hoặc hàng'), ('Cái trần', 'cho mọi cú đẩy'), ('Hai tấm nối nhau', 'nhân hai cái trần')],
        titles=['Hai mặt phẳng. Cú đẩy (1; 0) cho (3; 4), cú đẩy (0; 1) cho (0; 5)',
                'Hình thoi nằm trong đường tròn, đường tròn nằm trong hình vuông. Cả ba đi qua (1; 0) và (0; 1)',
                'Một đường sóng giữa 2,24 và 6,71, cao nhất ở 45 độ và 225 độ',
                'Ba hình mà tấm biển tạo ra từ hình thoi, đường tròn và hình vuông. Mũi tên cam chỉ tới (3; 4), (2,12; 6,36) và (3; 9)',
                'Tấm biển vẽ hai lần. Hai cột có tổng 7 và 5, hai hàng có tổng 3 và 9',
                'Sáu bước: cây thước, cú đẩy cỡ 1, cú đẩy tệ nhất, cột hoặc hàng, cái trần, hai tấm nối nhau']),
}
R = 1 / sqrt(2)


def pair(num, v, digits=None):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x), digits) for x in v) + ')'


def answers(t, num):
    s = Sheet(700, 330)
    for k, v in enumerate(((1, 0), (0, 1))):
        p = s.plane(100 + 340 * k, 290, 44, (0, 4), (0, 5), num=num)
        a = push(A, v)
        s.arrow(*p(0, 0), *p(*a), ORANGE, 4, head=15)
        s.arrow(*p(0, 0), *p(*v), BLUE, 5, head=14)
        s.text(p(*a)[0] + 14, p(*a)[1] + 4, pair(num, a), at='start', bold=True)
        s.text(p(*a)[0] + 14, p(*a)[1] + 24, t['answer'], ORANGE, 'start', 15)
        x, y = p(1.2, .35) if k == 0 else p(.25, .9)
        s.text(x, y, t['push'] + ' ' + pair(num, v), BLUE, 'start', 15)
    return s


SHAPES = (((1, 0), (0, 1), (-1, 0), (0, -1)), [(cos(k * pi / 60), sin(k * pi / 60)) for k in range(120)], ((1, 1), (-1, 1), (-1, -1), (1, -1)))
COLOURS = (ORANGE, INK, BLUE)


def shapes(t, num):
    s = Sheet(700, 340)
    p = s.plane(230, 180, 118, (-1, 1), (-1, 1), numbers=False)
    s.text(p(1, 0)[0] + 12, p(0, 0)[1] + 22, num(1), GREY, 'start', 14)
    s.text(p(-1, 0)[0] - 10, p(0, 0)[1] + 5, num(-1), GREY, 'end', 14)
    s.text(p(0, 1)[0] - 10, p(0, 1)[1] - 8, num(1), GREY, 'end', 14)
    s.text(p(0, -1)[0] - 10, p(0, -1)[1] + 20, num(-1), GREY, 'end', 14)
    for c, shape in reversed(list(zip(COLOURS, SHAPES, strict=True))):
        s.poly([p(*v) for v in shape], stroke=c, width=3.5)
    for v in ((1, 0), (0, 1)):
        s.dot(*p(*v), INK, 5)
    for k, (c, tip) in enumerate(zip(COLOURS, ('(½, ½)', '(' + num(.71) + ', ' + num(.71) + ')', '(1, 1)'), strict=True)):
        y = 92 + 70 * k
        s.line(430, y, 466, y, c, 4)
        s.text(480, y + 5, t['ruler'][k], at='start', bold=True)
        s.text(480, y + 27, f"{(tip.replace(', ', '; ') if num(.5) == '0,5' else tip)}: {t['one']}", at='start', size=15)
    for v in ((.5, .5), (R, R), (1, 1)):
        s.dot(*p(*v), INK, 5)
    return s


def wave(t, num):
    s = Sheet(700, 320)
    x0, y0, u, v = 80, 260, 1.55, 28
    for y in range(0, 9, 2):
        s.line(x0, y0 - y * v, x0 + 360 * u, y0 - y * v, PALE, 1)
        s.text(x0 - 10, y0 - y * v + 5, num(y), GREY, 'end', 14)
    for a in range(0, 361, 45):
        s.line(x0 + a * u, y0, x0 + a * u, y0 + 6, GREY, 1.5)
        s.text(x0 + a * u, y0 + 23, num(a), GREY, size=14)
    s.line(x0, y0, x0 + 360 * u, y0, GREY, 1.5)
    top = sqrt(TWO_SQUARED)
    s.line(x0, y0 - top * v, x0 + 360 * u, y0 - top * v, ORANGE, 2, '7 5')

    def g(a):
        return sqrt(square(push(A, (cos(radians(a)), sin(radians(a))))))
    s.curve([(x0 + a * u, y0 - g(a) * v) for a in range(361)], BLUE, 3.5)
    for a in (45, 225):
        s.dot(x0 + a * u, y0 - g(a) * v, ORANGE, 7)
    s.text(x0 + 135 * u, y0 - top * v - 10, f"{t['ceiling']} {num(top, 2)}", size=16, bold=True)
    s.text(x0 + 135 * u, y0 - g(135) * v + 22, num(g(135), 2), size=15)
    s.text(x0 - 46, 22, t['length'], at='start', size=15)
    s.text(x0 + 180 * u, y0 + 48, t['angle'], size=15)
    return s


def images(t, num):
    s = Sheet(700, 400)
    for k, (shape, w) in enumerate(zip(SHAPES, ((1, 0), (R, R), (1, 1)), strict=True)):
        x0, y0, u = 118 + 232 * k, 215, 17
        for i in range(-4, 5, 2):
            s.line(x0 + i * u, y0 - 9.4 * u, x0 + i * u, y0 + 9.4 * u, PALE, 1)
            if i:
                s.text(x0 + i * u, y0 + 9.4 * u + 16, num(i), GREY, size=14)
        for j in range(-8, 9, 4):
            s.line(x0 - 4.6 * u, y0 - j * u, x0 + 4.6 * u, y0 - j * u, PALE, 1)
            if j:
                s.text(x0 - 4.8 * u, y0 - j * u + 5, num(j), GREY, 'end', 14)
        s.line(x0 - 4.6 * u, y0, x0 + 4.6 * u, y0, GREY, 1.5)
        s.line(x0, y0 - 9.4 * u, x0, y0 + 9.4 * u, GREY, 1.5)
        s.poly([(x0 + a * u, y0 - b * u) for a, b in (push(A, v) for v in shape)], BLUE, BLUE, 2.5, .14)
        s.poly([(x0 + a * u, y0 - b * u) for a, b in shape], SAND, INK, 1.5)
        a = push(A, w)
        s.arrow(x0, y0, x0 + a[0] * u, y0 - a[1] * u, ORANGE, 4, head=14)
        s.text(x0, 24, t['ruler'][k], bold=True)
        s.text(x0, 45, pair(num, a, 2 if k == 1 else None), size=15)
    return s


def recipes(t, num):
    s = Sheet(700, 270)
    for k in range(2):
        x, y = 90 + 330 * k, 66
        w, h = s.matrix(x, y, [[num(a) for a in row] for row in A], 66, 48, lambda i, j, k=k: (ORANGE, .28) if (j == 0 if k == 0 else i == 1) else (SAND, 1))
        s.text(x + w / 2, 34, t['down'][k], bold=True)
        if k == 0:
            for j, col in enumerate(zip(*A, strict=True)):
                cx = x + 33 + 71 * j
                s.arrow(cx, y + h + 10, cx, y + h + 38, INK, 2)
                s.text(cx, y + h + 60, num(sum(map(abs, col))), size=18, bold=j == 0)
        else:
            for i, row in enumerate(A):
                cy = y + 24 + 53 * i
                s.arrow(x + w + 14, cy, x + w + 44, cy, INK, 2)
                s.text(x + w + 62, cy + 6, num(sum(map(abs, row))), size=18, bold=i == 1)
        assert (ONE, MAX) == (column_sum(A), row_sum(A))
        s.text(x + w / 2, 252, f"{t['largest']} {num((ONE, MAX)[k])}", size=16, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (answers, shapes, wave, images, recipes, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
