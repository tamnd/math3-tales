"""The six pictures of D1 15.4, drawn from the numbers of sums.py."""
from fractions import Fraction as F
from math import comb, factorial

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import COLUMNS, MARKS, OWN, ROWS, derangements

TEXT = {
    'en': dict(mean='held at 1', weight='weight', value='right hats', names=['Ash', 'Birch', 'Cole'], across='across', down='down', hats='hats taken', total='6 marks',
               n=['3 hats', '10 hats', '1 000 000 hats'], each=['1/3 for each head', '1/10 for each head', '1/1 000 000 for each head'], chance='chance', number='number of right hats',
               sum='sum', product='product', meanrow='mean', yes='2/3 = 1/3 + 1/3',
               road=[('Random variable', 'a number for each row'), ('Expectation', 'values times weights'), ('Two directions', 'across or down: the same'),
                     ('Sums', 'no condition is needed'), ('Ten hats', '10 times 1/10 is 1'), ('Products', 'only for independent ones')],
               titles=['A beam with blocks 2/6 at 0, 3/6 at 1 and 1/6 at 3, level on a support at 1', 'A table with six marks; the sums of the rows are 3, 1, 1, 0, 0, 1 and the sums of the columns 2, 2, 2',
                       'Three bars of the same length, cut into 3 parts, 10 parts and a million parts', 'Bars of the chances for the number of right hats among ten: 0.368, 0.368, 0.184, 0.061, 0.015',
                       'The marks of Ash and Birch in six rows, with their sum and their product, and the means below', 'Six boxes with arrows: random variable, expectation, two directions, sums, ten hats, products']),
    'vi': dict(mean='đỡ ở 1', weight='trọng lượng', value='số mũ đúng', names=['Ash', 'Birch', 'Cole'], across='ngang', down='dọc', hats='mũ được lấy', total='6 dấu',
               n=['3 mũ', '10 mũ', '1 000 000 mũ'], each=['xác suất mỗi ông: 1/3', 'xác suất mỗi ông: 1/10', 'xác suất mỗi người: 1/1 000 000'], chance='xác suất', number='số mũ đúng đầu',
               sum='tổng', product='tích', meanrow='trung bình', yes='2/3 = 1/3 + 1/3',
               road=[('Biến ngẫu nhiên', 'mỗi dòng một con số'), ('Kỳ vọng', 'giá trị nhân trọng lượng'), ('Hai chiều', 'ngang hay dọc như nhau'),
                     ('Tổng', 'không cần điều kiện'), ('Mười chiếc mũ', '10 nhân 1/10 bằng 1'), ('Tích', 'chỉ khi độc lập')],
               titles=['Thanh đòn có khối 2/6 ở 0, 3/6 ở 1 và 1/6 ở 3, nằm ngang trên giá đỡ ở 1', 'Bảng có sáu dấu; tổng các dòng là 3, 1, 1, 0, 0, 1 và tổng các cột là 2, 2, 2',
                       'Ba thanh dài bằng nhau, cắt thành 3 phần, 10 phần và một triệu phần', 'Các cột xác suất của số mũ đúng trong mười chiếc: 0,368, 0,368, 0,184, 0,061, 0,015',
                       'Dấu của Ash và Birch trong sáu dòng, cùng tổng và tích, bên dưới là các trung bình', 'Sáu ô nối bằng mũi tên: biến ngẫu nhiên, kỳ vọng, hai chiều, tổng, mười chiếc mũ, tích']),
}


def beam(t, num):
    s = Sheet(700, 290)
    x0, unit, y = 130, 145, 190
    for value in range(4):
        x, n = x0 + value * unit, OWN.count(value)
        for k in range(n):
            s.rect(x - 30, y - 40 - k * 38, 60, 36, BLUE, INK, 1.2, r=4, opacity=.35)
            s.text(x, y - 16 - k * 38, '1/6', size=15)
        s.text(x, y + 28, num(value), bold=True)
    s.line(x0 - 60, y, x0 + 3 * unit + 60, y, INK, 5)
    x = x0 + unit
    s.poly([(x, y + 38), (x - 26, y + 78), (x + 26, y + 78)], ORANGE, INK, 1.5, .5)
    s.text(x + 40, y + 66, t['mean'], at='start', bold=True)
    s.text(x0 + 2 * unit + 50, y + 66, t['value'], at='start', size=15)
    s.text(x0 - 70, 40, t['weight'], at='middle', size=15)
    return s


def marks(t, num):
    s = Sheet(700, 370)
    for k, name in enumerate(t['names']):
        s.text(260 + k * 90, 34, name, bold=True)
    s.text(120, 34, t['hats'], size=15)
    s.text(560, 34, t['across'], size=15)
    for r, row in enumerate(ROWS):
        y = 48 + r * 42
        s.text(120, y + 25, ', '.join('ABC'[i] for i in row))
        for k, m in enumerate(MARKS[r]):
            s.cell(222 + k * 90, y, 76, 36, m, BLUE if m else SAND, .4 if m else 1, bold=bool(m))
        s.arrow(494, y + 18, 526, y + 18, GREY, 2)
        s.text(560, y + 25, num(OWN[r]), bold=True)
    for k, c in enumerate(COLUMNS):
        s.arrow(260 + k * 90, 302, 260 + k * 90, 326, GREY, 2)
        s.text(260 + k * 90, 350, num(c), bold=True)
    s.text(120, 350, t['down'], size=15)
    s.text(560, 350, t['total'], bold=True)
    return s


def pieces(t, num):
    s = Sheet(700, 290)
    for i, n in enumerate((3, 10, 1000000)):
        y = 44 + i * 84
        s.text(30, y - 10, t['n'][i], at='start', bold=True)
        s.text(670, y - 10, t['each'][i], at='end', size=15)
        s.rect(30, y, 640, 38, BLUE, INK, 1.2, opacity=.3 if n < 100 else .55)
        for k in range(1, n if n < 100 else 0):
            s.line(30 + k * 640 / n, y, 30 + k * 640 / n, y + 38, INK, 1.2)
    s.size(30, 262, 670, 262, '', 0)
    s.text(350, 284, '1', bold=True)
    return s


def ten(t, num):
    s = Sheet(700, 310)
    base = 240
    for k in range(6):
        p = F(comb(10, k) * derangements(10 - k), factorial(10))
        x = 80 + k * 100
        s.rect(x, base - float(p) * 480, 64, max(float(p) * 480, 1.5), BLUE, None, opacity=.45, r=2)
        s.text(x + 32, base - float(p) * 480 - 9, num(float(p), 3), size=15)
        s.text(x + 32, base + 24, num(k), bold=True)
    s.line(60, base, 670, base, INK, 1.5)
    s.text(365, base + 54, t['number'], size=15)
    s.text(60, 30, t['chance'], at='start', size=15)
    x = 80 + 132
    s.poly([(x, base + 34), (x - 13, base + 54), (x + 13, base + 54)], ORANGE, INK, 1.5, .5)
    return s


def product(t, num):
    s = Sheet(700, 350)
    heads = [*t['names'][:2], t['sum'], t['product']]
    x = [130, 240, 380, 530]
    for k, name in enumerate(heads):
        s.text(x[k] + 45, 30, name, bold=True)
    for r, (a, b, _) in enumerate(MARKS):
        y = 42 + r * 36
        for k, m in enumerate((a, b, a + b, a * b)):
            s.cell(x[k], y, 90, 31, m, (BLUE if k < 3 else ORANGE) if m else SAND, .35 if m else 1, bold=bool(m))
    s.line(30, 268, 670, 268, INK, 1.5)
    s.text(24, 298, t['meanrow'], at='start', size=15)
    s.text(x[0] + 45, 298, '1/3')
    s.text(x[1] + 45, 298, '1/3')
    s.text(x[2] + 45, 298, t['yes'].split(' = ')[0], bold=True)
    s.text(x[3] + 45, 298, '1/6', bold=True)
    s.text(x[2] + 45, 330, '= ' + t['yes'].split(' = ')[1], size=15)
    s.text(x[3] + 45, 330, '≠ 1/3 · 1/3 = 1/9', size=15)
    return s


def road(t, num):
    s = Sheet(700, 218)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((beam, marks, pieces, ten, product, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
