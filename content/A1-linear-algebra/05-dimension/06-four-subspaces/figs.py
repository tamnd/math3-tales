"""The six pictures of A1 5.6, drawn from the numbers in sums.py."""
import math

from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import NOTCHES, A, B, C, R, times

GREEN = '#398d76'
BRASS = '#a8811f'
TEXT = {
    'en': dict(
        lever='lever', dial='dial', example='lever 1 five notches up: the dials show 5 and 10',
        first='first dial', second='second dial', wanted='1 and 1', line='column space',
        row='row space', null='null space', heard='heard: (1, 2, 3)', lost='not heard: (2, −1, 0)', x='x = (3, 1, 3)',
        settings='settings', readings='readings', rooms=['row|space', 'null|space', 'column|space', 'left null|space'], machine='machine',
        product=['B', 'C', 'R'], by=['3 rows, 4 columns', '3 rows, 2 columns', '2 rows, 4 columns'],
        road=[('Column space, r', 'Which readings are possible?'), ('Null space, n − r', 'Which settings look the same?'),
              ('Row space, r', 'Which part of a setting counts?'), ('Left null space, m − r', 'Which readings are impossible?')], rank='rank r'),
    'vi': dict(
        lever='cần', dial='mặt đồng hồ', example='cần 1 lên năm nấc: hai mặt đồng hồ chỉ 5 và 10',
        first='mặt thứ nhất', second='mặt thứ hai', wanted='1 và 1', line='không gian cột',
        row='không gian hàng', null='không gian nghiệm', heard='nghe thấy: (1, 2, 3)', lost='không nghe thấy: (2, −1, 0)', x='x = (3, 1, 3)',
        settings='cách gạt', readings='số chỉ', rooms=['không gian|hàng', 'không gian|nghiệm', 'không gian|cột', 'không gian|nghiệm trái'], machine='máy',
        product=['B', 'C', 'R'], by=['3 hàng, 4 cột', '3 hàng, 2 cột', '2 hàng, 4 cột'],
        road=[('Không gian cột, r', 'Máy cho ra được số nào?'), ('Không gian nghiệm, n − r', 'Cách gạt nào trông như nhau?'),
              ('Không gian hàng, r', 'Phần nào có tác dụng?'), ('Không gian nghiệm trái, m − r', 'Máy không thể cho ra số nào?')], rank='hạng r'),
}
TITLES = {
    'en': ['A box with three levers on the left, a table of six numbers on the lid, and two dials on the right',
           'A plane with one axis for each dial. The readings lie on a line, and the wanted pair 1 and 1 lies beside it',
           'A plane with a line standing on it at a right angle. The arrow x is the sum of an arrow on the line and an arrow in the plane',
           'For each machine a bar for the settings and a bar for the readings, each divided into two rooms',
           'Three tables of numbers. The large one is the product of a thin one and a flat one',
           'The rank in the middle, and the four spaces around it, each with the question that it answers'],
    'vi': ['Một chiếc hộp có ba cần gạt bên trái, bảng sáu con số trên nắp và hai mặt đồng hồ bên phải',
           'Mặt phẳng có hai trục ứng với hai mặt đồng hồ. Các số chỉ nằm trên một đường thẳng, cặp 1 và 1 nằm bên cạnh',
           'Một mặt phẳng và một đường thẳng vuông góc với nó. Mũi tên x là tổng của mũi tên trên đường thẳng và mũi tên trong mặt phẳng',
           'Mỗi cỗ máy có một thanh cho cách gạt và một thanh cho số chỉ, thanh nào cũng chia làm hai phòng',
           'Ba bảng số. Bảng lớn là tích của một bảng gầy và một bảng dẹt',
           'Hạng ở giữa, bốn không gian ở xung quanh, mỗi không gian ghi câu hỏi mà nó trả lời'],
}


def dial(s, x, y, v, words):
    s.ring(x, y, 60, colour=INK, width=2.5, dash='')
    for k in range(-30, 31, 5):
        a = math.radians(90 - 4.4 * k)
        s.line(x + 53 * math.cos(a), y - 53 * math.sin(a), x + 60 * math.cos(a), y - 60 * math.sin(a), GREY, 1.5)
        if k % 10 == 0:
            s.text(x + 41 * math.cos(a), y - 41 * math.sin(a) + 5, str(k).replace('-', '−'), size=14)
    a = math.radians(90 - 4.4 * v)
    s.arrow(x, y, x + 31 * math.cos(a), y - 31 * math.sin(a), ORANGE, 3, head=8)
    s.dot(x, y, INK, 4)
    s.text(x, y + 84, words, size=15, bold=True)


def machine(t, num):
    s = Sheet(700, 296)
    s.rect(20, 20, 660, 224, SAND, INK, 2.5, r=14)
    for k, x in enumerate((58, 114, 170)):
        s.rect(x - 7, 62, 14, 124, '#fff', INK, 1.5, r=7)
        for y in range(68, 181, 8):
            s.line(x + 9, y, x + 15, y, GREY, 1.5)
        y = 124 - 8 * NOTCHES[k]
        s.line(x, y, x - 16, y, INK, 4)
        s.dot(x - 20, y, ORANGE if k == 0 else BLUE, 11)
        s.text(x, 214, f'{t["lever"]} {k + 1}', size=15, bold=True)
    s.arrow(196, 124, 222, 124, INK, 2)
    for i, row in enumerate(A):
        for j, v in enumerate(row):
            s.rect(230 + 52 * j, 84 + 44 * i, 48, 40, '#f6d9bf' if j == 0 else '#fff', INK, 1.5, r=3)
            s.text(254 + 52 * j, 110 + 44 * i, num(v), bold=True, size=18)
    s.arrow(388, 124, 408, 124, INK, 2)
    for k, v in enumerate(times(A, NOTCHES)):
        dial(s, 478 + 130 * k, 112, v, f'{t["dial"]} {k + 1}')
    s.text(350, 276, t['example'], size=15)
    return s


def line_of_outputs(t, num):
    s = Sheet(700, 330)
    p = Plane(300, 208, 27)
    for x in range(-5, 7):
        s.line(*p(x, -4), *p(x, 7), '#e3e3e3', 1)
    for y in range(-4, 8):
        s.line(*p(-5, y), *p(6, y), '#e3e3e3', 1)
    s.arrow(*p(-5.2, 0), *p(6.7, 0), INK, 1.5, head=8)
    s.arrow(*p(0, -4.2), *p(0, 7.4), INK, 1.5, head=8)
    s.line(*p(-2.1, -4.2), *p(3.5, 7), BLUE, 4)
    for x, y in ((1, 2), (2, 4), (3, 6), (-2, -4), (0, 0), (-1, -2)):
        s.dot(*p(x, y), ORANGE, 6)
    s.ring(*p(1, 1), 8, colour=GREEN, width=3, dash='')
    s.text(p(1, 1)[0] + 14, p(1, 1)[1] + 5, t['wanted'], at='start', bold=True, size=15)
    s.text(p(6.7, 0)[0] + 6, p(0, 0)[1] + 5, t['first'], at='start', size=15)
    s.text(p(0, 7)[0] - 12, p(0, 7)[1] + 4, t['second'], at='end', size=15)
    s.text(p(3.5, 7)[0] + 12, p(3.5, 7)[1] + 16, t['line'], at='start', size=15, bold=True)
    for v in (2, 4, -2, -4):
        s.text(p(v, 0)[0], p(0, 0)[1] + 19, num(v), size=14)
    for v in (2, 4, 6):
        s.text(p(0, 0)[0] - 9, p(0, v)[1] + 5, num(v), size=14, at='end')
    s.text(p(0, 0)[0] + 9, p(0, -2)[1] + 5, num(-2), size=14, at='start')
    return s


def two_parts(t, num):
    s = Sheet(700, 330)
    o, up, side = (330, 236), (0, -142), (118, 26)
    s.poly([(70, 292), (566, 292), (690, 184), (230, 184)], '#eadfcf', INK, 1.5, opacity=.8)
    s.line(o[0], o[1], o[0], 24, BLUE, 2.5)
    s.line(o[0], 293, o[0], 318, BLUE, 2.5)
    a, b = (o[0] + up[0], o[1] + up[1]), (o[0] + side[0], o[1] + side[1])
    x = (a[0] + side[0], a[1] + side[1])
    s.line(*a, *x, GREY, 2, dash='6 5')
    s.line(*b, *x, GREY, 2, dash='6 5')
    s.poly([(o[0], o[1] - 15), (o[0] + 15, o[1] - 12), (o[0] + 15, o[1] + 3)], stroke=INK, width=1.5, closed=False)
    s.arrow(*o, *a, BLUE, 5, head=14)
    s.arrow(*o, *b, ORANGE, 5, head=14)
    s.arrow(*o, *x, INK, 4, head=13)
    s.dot(*o, BRASS, 7)
    s.text(a[0] - 14, a[1] + 40, t['heard'], at='end', bold=True, size=15)
    s.text(b[0] + 12, b[1] - 56, t['lost'], at='start', bold=True, size=15)
    s.text(x[0] + 12, x[1] + 2, t['x'], at='start', bold=True)
    s.text(o[0] + 12, 34, t['row'], at='start', size=15)
    s.text(120, 280, t['null'], at='start', size=15)
    s.text(o[0] - 14, o[1] + 6, '0', at='end', bold=True)
    return s


def rooms(t, num):
    s = Sheet(700, 268)
    for k, (name, sizes) in enumerate((('A', (1, 2, 1, 1)), ('B', (2, 2, 2, 1)))):
        y = 44 + 112 * k
        s.text(16, y + 46, f'{t["machine"]} {name}', at='start', bold=True)
        x = 112
        for i, (n, colour) in enumerate(zip(sizes, ('#bcd3ee', '#eadfcf', '#bcd3ee', '#f3d7bf'), strict=True)):
            if i == 2:
                x = 444
            w = 78 * n
            s.rect(x, y, w, 72, colour, INK, 2, r=2)
            for q in range(1, n):
                s.line(x + 78 * q, y + 62, x + 78 * q, y + 72, INK, 1.5)
            s.text(x + w / 2, y + 28, num(n), bold=True, size=20)
            words = t['rooms'][i].split('|') if n == 1 else [t['rooms'][i].replace('|', ' ')]
            for q, word in enumerate(words):
                s.text(x + w / 2, y + 54 + 15 * q - (6 if len(words) > 1 else 0), word, size=14)
            x += w
    s.text(112 + 156, 28, t['settings'], bold=True, size=15)
    s.text(444 + 117, 28, t['readings'], bold=True, size=15)
    return s


def product(t, num):
    s = Sheet(700, 246)

    def table(x, y, m, colour, name, words):
        for i, row in enumerate(m):
            for j, v in enumerate(row):
                s.rect(x + 46 * j, y + 40 * i, 46, 40, colour(i, j), INK, 1.5, r=0)
                s.text(x + 46 * j + 23, y + 40 * i + 26, num(v), bold=True, size=17)
        s.text(x + 23 * len(m[0]), 34, name, bold=True, size=20)
        s.text(x + 23 * len(m[0]), 214, words, size=14)
    light, blue, orange = '#fff', '#cfe0f3', '#f6d9bf'
    table(20, 62, B, lambda i, j: blue if j in (0, 2) else light, t['product'][0], t['by'][0])
    s.text(232, 130, '=', bold=True, size=24)
    table(268, 62, C, lambda i, j: blue, t['product'][1], t['by'][1])
    s.text(390, 130, '·', bold=True, size=30)
    table(430, 82, R, lambda i, j: orange, t['product'][2], t['by'][2])
    return s


def road(t, num):
    s, r = Sheet(700, 268), t['road']
    for k, (x, y) in enumerate(((416, 14), (12, 186), (12, 14), (416, 186))):
        s.rect(x, y, 272, 68, '#cfe0f3' if k in (0, 2) else SAND, INK, r=9)
        s.text(x + 136, y + 29, r[k][0], bold=True, size=15)
        s.text(x + 136, y + 51, r[k][1], size=14)
    s.rect(284, 104, 132, 60, '#fff', INK, 2.5, r=9)
    s.text(350, 140, t['rank'], bold=True, size=18)
    for a, b in (((306, 102), (256, 85)), ((394, 102), (444, 85)), ((306, 166), (256, 183)), ((394, 166), (444, 183))):
        s.arrow(*a, *b, INK, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((machine, line_of_outputs, two_parts, rooms, product, road), TITLES[lang], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
