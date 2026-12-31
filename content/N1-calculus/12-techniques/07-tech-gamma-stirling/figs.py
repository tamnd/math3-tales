"""The six pictures of N1 12.7, drawn from the functions in sums.py."""
from math import exp, factorial, log, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import fac, hump

TEXT = {
    'en': dict(what='over 1/2: ?', wells='number of wells', orders='number of orders', area='area {}', root='√t · e^(−t)', half='one half', whole='the whole bell: √π', same='both areas 0.8862',
               low='lowest near 0.46: 0.8856', wall='wall at −1', at='(1/2)! = 0.8862', hump='hump for 10', bell='bell e^(−u²/20)', u='distance u from the top',
               road={'m': ('The machine: ∫ tⁿ e^(−t) dt', 'a wheel for n'), 'b': ('The bell: area √π', 'from the hill of sand'), 'n': ('n whole', 'by parts: n!'), 'h': ('n = 1/2', '½√π ≈ 0.8862'), 's': ('n large', '√(2πn) · (n/e)ⁿ')},
               titles=['Points at 0!, 1!, 2!, 3! and 4!, and a dashed line with a question mark at one half',
                       'Three humps under t, t² and t³ times e^(-t), with the areas 1, 2 and 6',
                       'Left the area under √t times e^(-t), right the bell with its right half filled. Both areas are 0.8862',
                       'The curve of x! from -1 to 3.4 through the points of the factorials, with a wall at -1',
                       'The hump of t to the 10 times e^(-t), divided by its height, and a bell around the same top',
                       'The machine leads to n!, to one half and to large n. The bell leads to the last two as well']),
    'vi': dict(what='trên 1/2: ?', wells='số giếng', orders='số thứ tự', area='diện tích {}', root='√t · e^(−t)', half='một nửa', whole='cả quả chuông: √π', same='hai diện tích đều là 0,8862',
               low='thấp nhất gần 0,46: 0,8856', wall='bức tường ở −1', at='(1/2)! = 0,8862', hump='cái bướu ứng với 10', bell='quả chuông e^(−u²/20)', u='khoảng cách u tới đỉnh',
               road={'m': ('Cỗ máy: ∫ tⁿ e^(−t) dt', 'bánh xe chỉnh n'), 'b': ('Quả chuông: diện tích √π', 'nhờ ngọn đồi cát'), 'n': ('n nguyên', 'tính từng phần: n!'), 'h': ('n = 1/2', '½√π ≈ 0,8862'), 's': ('n lớn', '√(2πn) · (n/e)ⁿ')},
               titles=['Các điểm 0!, 1!, 2!, 3! và 4!, và một đường đứt nét với dấu hỏi ở một phần hai',
                       'Ba cái bướu dưới t, t² và t³ nhân với e^(-t), diện tích 1, 2 và 6',
                       'Bên trái là diện tích dưới √t nhân e^(-t), bên phải là quả chuông với nửa phải được tô. Hai diện tích đều là 0,8862',
                       'Đường cong x! từ -1 đến 3,4 đi qua các điểm giai thừa, với bức tường ở -1',
                       'Cái bướu của t mũ 10 nhân e^(-t), đã chia cho chiều cao, và quả chuông quanh cùng một đỉnh',
                       'Cỗ máy dẫn đến n!, đến một phần hai và đến n lớn. Quả chuông cũng dẫn đến hai chỗ sau']),
}


def axes(s, x0, y0, right, top, xs=(), ys=(), names=('', '')):
    """Two axes. xs and ys are pairs (place on the sheet, words)."""
    for x, words in xs:
        s.line(x, y0, x, y0 + 5, INK, 1.5)
        s.text(x, y0 + 21, words, size=14)
    for y, words in ys:
        s.line(x0, y, right, y, PALE, 1)
        s.text(x0 - 10, y + 5, words, at='end', size=14)
    s.arrow(x0, y0, right + 14, y0, INK, 1.5, head=8)
    s.arrow(x0, y0, x0, top - 14, INK, 1.5, head=8)
    s.text((x0 + right) / 2, y0 + 44, names[0], size=15)
    s.text(x0 - 24, top - 24, names[1], at='start', size=15)


def points(t, num):
    s = Sheet(700, 340)
    X, Y = lambda x: 90 + x * 125, lambda y: 275 - y * 9
    axes(s, 90, 275, X(4.3), Y(24), [(X(i), i) for i in range(5)] + [(X(.5), '1/2')], [(Y(i), i) for i in (6, 12, 18, 24)], (t['wells'], t['orders']))
    for i in range(5):
        s.dot(X(i), Y(factorial(i)), BLUE, 6)
        s.text(X(i) + (12 if i < 4 else -12), Y(factorial(i)) - 10, f'{i}! = {factorial(i)}', INK, 'start' if i < 4 else 'end', size=14)
    s.line(X(.5), 270, X(.5), Y(9), ORANGE, 2, '5 5')
    s.text(X(.5), Y(10), t['what'], ORANGE, bold=True)
    return s


def humps(t, num):
    s = Sheet(700, 340)
    X, Y = lambda x: 80 + x * 52, lambda y: 275 - y * 145
    axes(s, 80, 275, X(11), Y(1.35), [(X(i), i) for i in range(0, 11, 2)], [(Y(.5), num(.5, 1)), (Y(1), 1)], ('t', ''))
    for n, c in ((3, ORANGE), (2, BLUE), (1, INK)):
        pts = [(X(i / 12), Y(hump(i / 12, n))) for i in range(133)]
        s.poly([*pts, (X(11), 275)], c, opacity=.16)
        s.curve(pts, c, 2.8)
    s.text(X(4.6), Y(1.18), 't³ · e^(−t), ' + t['area'].format(6), ORANGE, 'start', bold=True)
    s.line(X(3.05), Y(hump(3.05, 2)), X(5.6), Y(.93), BLUE, 1.2)
    s.text(X(5.7), Y(.93), 't² · e^(−t), ' + t['area'].format(2), BLUE, 'start', bold=True)
    s.line(X(4), Y(hump(4, 1)), X(6.6), Y(.7), INK, 1.2)
    s.text(X(6.7), Y(.7), 't · e^(−t), ' + t['area'].format(1), INK, 'start', bold=True)
    return s


def halves(t, num):
    s = Sheet(700, 320)
    X, Y = lambda x: 60 + x * 48, lambda y: 250 - y * 165
    axes(s, 60, 250, X(5.6), Y(1), [(X(i), i) for i in range(6)], [(Y(.5), num(.5, 1)), (Y(1), 1)], ('t', ''))
    pts = [(X(i / 40), Y(sqrt(i / 40) * exp(-i / 40))) for i in range(225)]
    s.poly([*pts, (X(5.6), 250)], ORANGE, opacity=.35)
    s.curve(pts, ORANGE, 3)
    s.text(X(2.6), Y(.42), t['root'], ORANGE, 'start', bold=True)
    U = lambda x: 530 + x * 58
    axes(s, U(-2.4), 250, U(2.4), Y(1), [(U(i), i if i >= 0 else f'−{-i}') for i in range(-2, 3)], [(Y(1), 1)], ('x', ''))
    bells = [(U(i / 25), Y(exp(-(i / 25) ** 2))) for i in range(-60, 61)]
    s.poly([(U(0), 250), *bells[60:], (U(2.4), 250)], BLUE, opacity=.35)
    s.curve(bells, BLUE, 3)
    s.text(U(0), Y(1.12), t['whole'], INK, size=14)
    s.text(U(.85), Y(.62), t['half'], BLUE, 'start', size=14, bold=True)
    s.text(300, 28, t['same'], INK, bold=True)
    return s


def curve(t, num):
    s = Sheet(700, 390)
    X, Y = lambda x: 190 + x * 125, lambda y: 320 - y * 32
    s.arrow(X(-1.25), 320, X(3.7), 320, INK, 1.5, head=8)
    s.arrow(X(0), 320, X(0), 30, INK, 1.5, head=8)
    s.text(X(0) + 12, 40, 'x!', INK, 'start', bold=True)
    s.text(X(3.7) + 12, 325, 'x', INK)
    for i in range(-1, 4):
        s.line(X(i), 320, X(i), 325, INK, 1.5)
        s.text(X(i), 342, i if i >= 0 else f'−{-i}', size=14)
    for i in (2, 4, 6, 8):
        s.line(X(0) - 4, Y(i), X(0) + 4, Y(i), INK, 1.5)
        s.text(X(0) - 10, Y(i) + 5, i, at='end', size=14)
    s.line(X(-1), 320, X(-1), 30, GREY, 1.8, '6 5')
    s.text(X(-1) - 10, 370, t['wall'], INK, 'start', size=14)
    s.curve([(X(i / 100), Y(fac(i / 100))) for i in range(-88, 332, 2)], BLUE, 3)
    for i in range(4):
        s.dot(X(i), Y(factorial(i)), BLUE, 6)
    s.dot(X(.5), Y(fac(.5)), ORANGE, 6)
    s.line(X(.5), Y(fac(.5)) - 8, X(.75), Y(3.5), GREY, 1.2)
    s.text(X(.55), Y(3.8), t['at'], ORANGE, 'start', bold=True)
    s.line(X(.46), Y(.7), X(.75), 356, GREY, 1.2)
    s.text(X(.8), 366, t['low'], INK, 'start', size=14)
    return s


def leaning(t, num):
    s = Sheet(700, 320)
    X, Y = lambda u: 330 + u * 24, lambda y: 255 - y * 180
    axes(s, X(-10), 255, X(13), Y(1), [(X(i), i if i >= 0 else f'−{-i}') for i in range(-10, 13, 5)], [(Y(.5), num(.5, 1)), (Y(1), 1)], (t['u'], ''))
    a = [(X(i / 8), Y(exp(10 * log(1 + i / 80) - i / 8))) for i in range(-79, 105)]
    s.poly([(X(-10), 255), *a, (X(13), 255)], ORANGE, opacity=.2)
    s.curve(a, ORANGE, 3)
    s.curve([(X(i / 8), Y(exp(-(i / 8) ** 2 / 20))) for i in range(-80, 105)], BLUE, 3)
    s.text(X(4.2), Y(.74), t['hump'], ORANGE, 'start', bold=True)
    s.text(X(-9.6), Y(.82), t['bell'], BLUE, 'start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 270)
    place = {'m': (40, 14, 300, 66, SAND), 'b': (390, 14, 270, 66, SAND), 'n': (20, 178, 200, 70, BLUE), 'h': (250, 178, 200, 70, ORANGE), 's': (480, 178, 200, 70, ORANGE)}
    for k, (x, y, w, h, c) in place.items():
        s.rect(x, y, w, h, c, INK, 1.5, r=9, opacity=1 if c == SAND else .16)
        s.text(x + w / 2, y + 29, t['road'][k][0], bold=True)
        s.text(x + w / 2, y + 53, t['road'][k][1], size=15)
    for a, b, c in ((130, 120, BLUE), (220, 320, BLUE), (300, 510, BLUE), (460, 385, ORANGE), (580, 595, ORANGE)):
        s.arrow(a, 82, b, 174, c, 2)
    return s


def draw(lang, t, num):
    for i, make in enumerate((points, humps, halves, curve, leaning, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
