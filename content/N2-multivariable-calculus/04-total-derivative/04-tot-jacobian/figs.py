"""The six pictures of tale 4.4: the rubber strip and the round table, the four numbers, and a little square under three glasses."""
import os
import sys
from math import cos, pi, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import PLACE, RADIUS, four, table

CLOTH, RED, TINT = '#eaf1f8', '#b3261e', '#f0b27a'
TEXT = {
    'en': dict(
        strip='the strip on the counter', desk='the cloth on the table', right='to the right', up='up', rows=['x changes', 'y changes'], steps=['step to the right', 'step up'], out='one row: one number that comes out', go='one column: one step that goes in',
        side='side', one=['first column', 'second column'], true='the true piece', flat='made of the two columns', same='same price', factor=['a quarter', 'three quarters', 'five quarters', 'seven quarters'],
        road=[('A place to a place', 'two numbers come out'), ('Partial derivatives', 'each step, each number'), ('The matrix', 'a row for each number'), ('Test the gap', 'divided by the distance'), ('The derivative', 'near this one place'), ('The determinant', 'how areas grow there')],
        titles=['A strip with a net of squares, and the same net on a round table as rings and rays. One square is coloured in both pictures',
                'The four numbers 0.825, −0.847, 0.565 and 1.238 in a square, with a word for each row and for each column',
                'A little square on the strip, and the crooked piece of a ring on the table with a dashed rectangle beside it',
                'Three glasses with a square that gets smaller. The crooked piece and the dashed rectangle come together',
                'Four squares of the same size in a row on the strip, and on the table four pieces that get larger to the outside',
                'Six steps: a place to a place, partial derivatives, the matrix, test the gap, the derivative, the determinant']),
    'vi': dict(
        strip='dải khăn trên quầy', desk='tấm khăn trên bàn', right='sang phải', up='lên trên', rows=['x thay đổi', 'y thay đổi'], steps=['bước sang phải', 'bước lên trên'], out='một hàng: một số ở đầu ra', go='một cột: một bước ở đầu vào',
        side='cạnh', one=['cột thứ nhất', 'cột thứ hai'], true='mảnh thật', flat='dựng từ hai cột', same='cùng giá tiền', factor=['một phần tư', 'ba phần tư', 'năm phần tư', 'bảy phần tư'],
        road=[('Từ chỗ sang chỗ', 'hai số ở đầu ra'), ('Đạo hàm riêng', 'từng bước, từng số'), ('Ma trận', 'mỗi số một hàng'), ('Thử khe hở', 'chia cho khoảng cách'), ('Đạo hàm', 'ở gần đúng chỗ này'), ('Định thức', 'diện tích gấp mấy lần')],
        titles=['Một dải khăn có lưới ô vuông, và cũng lưới ấy trên bàn tròn thành các đường tròn và các tia. Có một ô được tô màu ở cả hai hình',
                'Bốn số 0,825; −0,847; 0,565 và 1,238 xếp thành ô vuông, mỗi hàng và mỗi cột có lời giải thích',
                'Một ô vuông nhỏ trên dải khăn, và trên bàn là mảnh vành khăn méo, bên cạnh có hình chữ nhật nét đứt',
                'Ba kính tròn với ô vuông nhỏ dần. Mảnh méo và hình chữ nhật nét đứt nhập vào nhau',
                'Bốn ô bằng nhau xếp thành hàng trên dải khăn, và trên bàn là bốn mảnh càng ra ngoài càng lớn',
                'Sáu bước: từ chỗ sang chỗ, đạo hàm riêng, ma trận, thử khe hở, đạo hàm, định thức']),
}


def piece(r, a, side, n=14):
    """The edge of the crooked piece on the table, in feet."""
    way = [i * side / n for i in range(n + 1)]
    return ([table(r + q, a) for q in way] + [table(r + side, a + q) for q in way]
            + [table(r + q, a + side) for q in reversed(way)] + [table(r, a + q) for q in reversed(way)])


def strip(s, x, y, u):
    """The strip with its left lower corner at (x, y). Each thread stands for five."""
    s.rect(x, y - 2 * pi * u, RADIUS * u, 2 * pi * u, CLOTH, INK, 2)
    for i in range(1, 4):
        s.line(x + i * u / 2, y, x + i * u / 2, y - 2 * pi * u, GREY, 1)
    for i in range(1, 13):
        s.line(x, y - i * u / 2, x + 2 * u, y - i * u / 2, GREY, 1)


def desk(s, x, y, u):
    """The round table with the rings and the rays."""
    s.ring(x, y, 2 * u, 2 * u, INK, 2, '')
    s.add(f'<circle cx="{x}" cy="{y}" r="{2 * u}" fill="{CLOTH}" stroke="{INK}" stroke-width="2"/>')
    for i in range(1, 4):
        s.ring(x, y, i * u / 2, i * u / 2, GREY, 1, '')
    for i in range(13):
        s.line(x, y, x + 2 * u * cos(i / 2), y - 2 * u * sin(i / 2), GREY, 1)


def one(s, t, num):
    x, y, u, v = 90, 412, 62, 84
    strip(s, x, y, u)
    s.rect(x + PLACE[0] * u, y - (PLACE[1] + .5) * u, .5 * u, .5 * u, TINT, INK, 1.5)
    s.dot(x + PLACE[0] * u, y - PLACE[1] * u, RED, 5)
    s.text(x + PLACE[0] * u - 14, y - PLACE[1] * u - 8, 'P', bold=True)
    for i in range(3):
        s.text(x + i * u, y + 20, num(i), GREY, size=14)
    for i in range(1, 7):
        s.text(x - 9, y - i * u + 5, num(i), GREY, at='end', size=14)
    s.arrow(x + 2 * u + 22, y, x + 2 * u + 62, y, GREY, 2)
    s.text(x + 2 * u + 70, y + 5, 'r', italic=True)
    s.arrow(x - 36, y - 2.3 * u, x - 36, y - 3 * u, GREY, 2)
    s.text(x - 36, y - 3 * u - 8, 'θ', italic=True)
    s.text(x + u, 452, t['strip'], size=15)
    a, b = 470, 212
    desk(s, a, b, v)
    s.poly([(a + v * p, b - v * q) for p, q in piece(*PLACE, .5)], TINT, INK, 1.5)
    p = table(*PLACE)
    s.line(a, b, a + 2 * v, b, BLUE, 3)
    s.dot(a + v * p[0], b - v * p[1], RED, 5)
    s.text(a + v * p[0] - 17, b - v * p[1] + 8, 'P', bold=True)
    for i in (1, 2):
        s.text(a + i * v + 10, b + 20, num(i), size=14, bold=True)
    s.arrow(a + 2 * v + 14, b - 6, a + 2 * v + 10, b - 46, BLUE, 2.5)
    s.text(a + 2 * v + 26, b - 30, 'θ', italic=True)
    s.text(a, 452, t['desk'], size=15)


def two(s, t, num):
    m = four(*PLACE)
    x, y, w, h = 330, 118, 120, 62
    s.rect(x + 12, y + 2, w - 24, 2 * h - 4, '#f8dcc2', r=8)
    for i, row in enumerate(m):
        for j, q in enumerate(row):
            s.text(x + (j + .5) * w, y + (i + .5) * h + 6, num(q, 3), size=18)
    s.rect(x + 4, y + h + 9, 2 * w - 8, h - 18, 'none', BLUE, 2.5, r=8)
    for side, turn in ((x - 6, 1), (x + 2 * w + 6, -1)):
        s.curve([(side + turn * (4 - 16 * cos(pi * i / 40)), y + h + (h + 7) * sin(pi * i / 40)) for i in range(-20, 21)], INK, 2.5)
    for i in (0, 1):
        s.text(x + (i + .5) * w, y - 48, t['steps'][i], size=15)
        s.arrow(x + (i + .5) * w, y - 40, x + (i + .5) * w, y - 12, ORANGE if i == 0 else GREY, 2)
        s.text(x - 30, y + (i + .5) * h + 5, t['rows'][i], at='end', size=15, bold=True)
    s.text(x + w, y + 2 * h + 44, t['go'], size=15)
    s.text(x + w, y + 2 * h + 68, t['out'], size=15)
    s.rect(x + w - 190, y + 2 * h + 31, 16, 16, '#f8dcc2', ORANGE, 1, r=3)
    s.rect(x + w - 190, y + 2 * h + 55, 16, 16, 'none', BLUE, 2.5, r=3)


def crooked(s, x, y, u, side, arrows=True):
    """The true piece and the flat one on the table, with P at (x, y) and u dots for one foot."""
    a = table(*PLACE)
    m = four(*PLACE)
    s.poly([(x + u * (p - a[0]), y - u * (q - a[1])) for p, q in piece(*PLACE, side)], TINT, INK, 2)
    one, two = [(u * side * m[0][j], -u * side * m[1][j]) for j in (0, 1)]
    corner = [(x, y), (x + one[0], y + one[1]), (x + one[0] + two[0], y + one[1] + two[1]), (x + two[0], y + two[1])]
    for p, q in zip(corner, corner[1:] + corner[:1], strict=True):
        s.line(*p, *q, BLUE, 2.5, '7 5')
    if arrows:
        s.arrow(*corner[0], *corner[1], BLUE, 4)
        s.arrow(*corner[0], *corner[3], BLUE, 4)
    s.dot(x, y, RED, 5)
    return corner


def three(s, t, num):
    x, y, u = 90, 250, 1100
    s.rect(x, y - .1 * u, .1 * u, .1 * u, TINT, INK, 2)
    s.arrow(x, y, x + .1 * u, y, BLUE, 4)
    s.arrow(x, y, x, y - .1 * u, BLUE, 4)
    s.dot(x, y, RED, 5)
    s.text(x - 8, y + 20, 'P', bold=True)
    s.text(x + .05 * u, y + 24, num(.1))
    s.text(x - 12, y - .05 * u, num(.1), at='end')
    s.text(x + .05 * u, 316, t['strip'], size=15)
    c = crooked(s, 470, 262, u, .1)
    s.text(470, 284, 'P', bold=True)
    s.text((c[0][0] + c[1][0]) / 2 + 10, (c[0][1] + c[1][1]) / 2 + 20, t['one'][0], at='start', size=15)
    s.text(c[3][0] - 10, (c[0][1] + c[3][1]) / 2, t['one'][1], at='end', size=15)
    s.text(470, 316, t['desk'], size=15)
    s.rect(300, 20, 18, 14, TINT, INK, 1.5)
    s.text(326, 33, t['true'], at='start', size=15)
    s.line(450, 27, 484, 27, BLUE, 2.5, '7 5')
    s.text(492, 33, t['flat'], at='start', size=15)


def glasses(s, t, num):
    for i, side in enumerate((.5, .1, .02)):
        x, y = 120 + 230 * i, 126
        s.ring(x, y, 106, 106, INK, 3, '')
        u = 82 / side
        m = four(*PLACE)
        # the middle of the flat figure lies in the middle of the glass
        dx, dy = u * side * (m[0][0] + m[0][1]) / 2, u * side * (m[1][0] + m[1][1]) / 2
        crooked(s, x - dx + (14 if i == 0 else 0), y + dy, u, side, False)
        s.text(x, 262, f"{t['side']} {num(side)}", bold=True)
    s.rect(180, 282, 18, 14, TINT, INK, 1.5)
    s.text(206, 295, t['true'], at='start', size=15)
    s.line(350, 289, 384, 289, BLUE, 2.5, '7 5')
    s.text(392, 295, t['flat'], at='start', size=15)


def price(s, t, num):
    x, y, u, tone = 26, 236, 142, ['#dbe7f2', '#f6dfc6', '#f0b27a', '#dd8a45']
    for i in range(4):
        s.rect(x + i * u / 2, y - u / 2, u / 2, u / 2, tone[i], INK, 1.5)
        s.text(x + (i + .5) * u / 2, y - u / 4 + 6, str(i + 1), bold=True)
    for i in range(5):
        s.text(x + i * u / 2, y + 20, num(i / 2), GREY, size=14)
    s.text(x + u, y + 46, t['same'], size=15)
    a, b, v = 376, 236, 142
    for i in range(4):
        s.poly([(a + v * p, b - v * q) for p, q in piece(i / 2, 0, .5)], tone[i], INK, 1.5)
        p, q = table(i / 2 + (.27 if i else .36), .25)
        s.text(a + v * p, b - v * q + 6, str(i + 1), bold=True, size=14 if i == 0 else 16)
        s.text(a + v * i / 2, b + 20, num(i / 2), GREY, size=14)
    s.text(a + 2 * v, b + 20, num(2), GREY, size=14)
    for i in range(4):
        s.text(376, 34 + 24 * i, f"{i + 1}: {t['factor'][i]}", at='start', size=15)


def draw(lang, t, num):
    for name, size, picture in (('01', 470, one), ('02', 330, two), ('03', 334, three), ('04', 312, glasses), ('05', 290, price)):
        s = Sheet(700, size)
        picture(s, t, num)
        s.save(name, lang, t['titles'][int(name) - 1])
    s = Sheet(700, 220)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


assert SAND
both(draw, TEXT)
