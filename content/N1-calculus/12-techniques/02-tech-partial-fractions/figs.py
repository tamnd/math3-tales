"""The seven pictures of N1 12.2, drawn from the functions in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import covered, first, low, pot, second

TEXT = {
    'en': dict(depth='depth x, metres', rate='hours for a metre', whole='the slip', thumb='the thumb', left='what is left: (5x + 1)/(x + 2)', at='at x = 1: the number is 2',
               slip='the slip', minus='minus the piece 2/(x − 1)', cancel='x − 1 stands above and below', rest='one factor fewer', steps=['start at 1/x', '− 1/(x + 1)', '− 1/(x + 1)²', 'x = 1'],
               split='zeros at −1 and 1', nosplit='no zero', frac='x²/(x² − 1)', pieces='the two pieces alone', gap='1 missing', far='x',
               road={'top': ('Is the top of lower degree?', 'if not, divide first'), 'zero': ('Where is the bottom 0?', 'and how many times?'), 'one': ('once', 'one piece over x − r'), 'two': ('twice', 'over x − r and its square'),
                     'no': ('nowhere', 'the square stays whole'), 't1': ('ln', 'the number by covering'), 't2': ('ln and −1/(x − r)', 'a piece for each power'), 't3': ('ln and arctan', 'a number and x on top')},
               titles=['The curve of 3/(x + 2) and above it the curve of the slip. From 2 to 4 the band between them is the piece 2/(x − 1)',
                       'A fraction with a thumb on the factor x − 1, and the curve of (5x + 1)/(x + 2), which passes the height 2 at x = 1',
                       'Three boxes in a row: the slip, the slip without the first piece with x − 1 above and below, and 3/(x + 2)',
                       'A number line from 0 to 1. From 1 an arrow goes back by one half, and a second one by one quarter, to one quarter',
                       'Two curves. x² − 1 cuts the axis at −1 and 1, and x² + 1 stays above the axis',
                       'The curve of x²/(x² − 1) goes down to 1, and the curve of the two pieces goes down to 0, always 1 lower',
                       'A path from the slip to three branches: a factor that stands once, a factor that stands twice, and a square without a zero']),
    'vi': dict(depth='độ sâu x, mét', rate='số giờ cho một mét', whole='tờ phiếu', thumb='ngón cái', left='phần còn lại: (5x + 1)/(x + 2)', at='tại x = 1: con số là 2',
               slip='tờ phiếu', minus='trừ đi mảnh 2/(x − 1)', cancel='x − 1 có ở tử và mẫu', rest='mẫu bớt một thừa số', steps=['bắt đầu từ 1/x', '− 1/(x + 1)', '− 1/(x + 1)²', 'x = 1'],
               split='bằng 0 tại −1 và 1', nosplit='không bằng 0 ở đâu', frac='x²/(x² − 1)', pieces='chỉ hai mảnh', gap='thiếu 1', far='x',
               road={'top': ('Bậc của tử có nhỏ hơn không?', 'nếu không thì chia trước'), 'zero': ('Mẫu bằng 0 ở đâu?', 'và mấy lần?'), 'one': ('một lần', 'một mảnh có mẫu x − r'), 'two': ('hai lần', 'mẫu x − r và (x − r)²'),
                     'no': ('không ở đâu', 'tam thức để nguyên'), 't1': ('ln', 'con số tìm bằng cách che'), 't2': ('ln và −1/(x − r)', 'mỗi lũy thừa một mảnh'), 't3': ('ln và arctan', 'tử có số và có cả x')},
               titles=['Đường cong 3/(x + 2) và bên trên là đường cong của tờ phiếu. Từ 2 đến 4, dải nằm giữa hai đường là mảnh 2/(x − 1)',
                       'Một phân thức có ngón cái đè lên thừa số x − 1, và đường cong (5x + 1)/(x + 2) đi qua độ cao 2 tại x = 1',
                       'Ba ô xếp hàng ngang: tờ phiếu, tờ phiếu đã bớt mảnh đầu với x − 1 ở cả tử lẫn mẫu, và 3/(x + 2)',
                       'Trục số từ 0 đến 1. Từ 1 một mũi tên lùi một phần hai, mũi tên thứ hai lùi thêm một phần tư, dừng ở một phần tư',
                       'Hai đường cong. x² − 1 cắt trục tại −1 và 1, còn x² + 1 nằm hẳn phía trên trục',
                       'Đường cong x²/(x² − 1) hạ dần đến 1, đường cong của hai mảnh hạ dần đến 0, lúc nào cũng thấp hơn đúng 1',
                       'Đường đi từ tờ phiếu đến ba nhánh: thừa số có mặt một lần, thừa số có mặt hai lần, và tam thức không có nghiệm']),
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


def fraction(s, x, y, top, bottom, w, size=20):
    """A fraction with its line at the height y."""
    s.line(x - w / 2, y, x + w / 2, y, INK, 1.8)
    s.text(x, y - 10, top, size=size)
    s.text(x, y + 25, bottom, size=size)


def sums(t, num):
    s = Sheet(700, 350)
    x0, y0, u, v = 70, 285, 160, 50
    X, Y = lambda x: x0 + (x - 1) * u, lambda y: y0 - y * v
    axes(s, x0, y0, X(4.15), Y(4.5), [(X(i), i) for i in range(1, 5)], [(Y(i), i) for i in range(1, 5)], (t['depth'], t['rate']))
    low_edge = [(X(2 + i / 30), Y(second(2 + i / 30))) for i in range(61)]
    s.poly([(X(2), y0), *low_edge, (X(4), y0)], GREY, opacity=.3)
    s.poly([*((X(2 + i / 30), Y(pot(2 + i / 30))) for i in range(61)), *reversed(low_edge)], ORANGE, opacity=.25)
    for f, c, a in ((pot, BLUE, 1.7), (second, GREY, 1.1)):
        s.curve([(X(a + (4 - a) * i / 80), Y(f(a + (4 - a) * i / 80))) for i in range(81)], c, 3)
    s.text(X(1.9), Y(3.6), t['whole'], at='start', bold=True)
    s.text(X(1.9), Y(3.6) + 21, '(5x + 1)/((x − 1)(x + 2))', at='start')
    s.text(X(4) + 10, Y((pot(4) + second(4)) / 2) + 5, '2/(x − 1)', at='start', bold=True)
    s.text(X(4) + 10, Y(second(4) / 2) + 5, '3/(x + 2)', at='start', bold=True)
    s.size(X(3), Y(pot(3)), X(3), Y(second(3)))
    s.size(X(3), Y(second(3)), X(3), y0)
    s.text(X(3) + 10, Y(1.1) + 5, num(round(first(3), 1)), at='start', size=15, bold=True)
    s.text(X(3) + 10, Y(.3) + 5, num(round(second(3), 1)), at='start', size=15, bold=True)
    s.text(X(3), Y(pot(3)) - 12, num(round(pot(3), 1)), size=15, bold=True)
    return s


def thumb(t, num):
    s = Sheet(700, 310)
    s.rect(24, 70, 250, 130, SAND, INK, r=8)
    s.line(56, 134, 242, 134, INK, 2)
    s.text(149, 118, '5x + 1', size=24)
    s.text(100, 172, '(x − 1)', size=24)
    s.text(196, 172, '(x + 2)', size=24)
    s.path('M66 236V172C66 146 134 146 134 172V236Z', '#e9c9a6', INK, 1.8)
    s.path('M80 176C80 160 120 160 120 176V182H80Z', '#f6e3cf', INK, 1.2)
    s.text(100, 258, t['thumb'], size=15)
    x0, y0, u, v = 330, 250, 95, 62
    X, Y = lambda x: x0 + x * u, lambda y: y0 - y * v
    axes(s, x0, y0, X(3.3), Y(3), [(X(i), i) for i in range(4)], [(Y(i), i) for i in (1, 2, 3)], ('x', ''))
    s.curve([(X(i / 25), Y(covered(i / 25))) for i in range(81)], BLUE, 3)
    s.line(X(1), y0, X(1), Y(2), ORANGE, 2, '5 4')
    s.dot(X(1), Y(2), ORANGE, 6)
    s.text(X(1) + 12, Y(2) + 24, t['at'], at='start', bold=True, size=15)
    s.text(X(1.1), 28, t['left'], at='middle', size=15)
    return s


def lift(t, num):
    s = Sheet(700, 200)
    for x, w, top, bottom, words, c in ((20, 180, '5x + 1', '(x − 1)(x + 2)', t['slip'], BLUE), (262, 200, '3 (x − 1)', '(x − 1)(x + 2)', t['cancel'], ORANGE), (530, 150, '3', 'x + 2', t['rest'], BLUE)):
        s.rect(x, 44, w, 100, c, c, 1.8, r=9, opacity=.13)
        fraction(s, x + w / 2, 94, top, bottom, 140 if w > 150 else 60)
        s.text(x + w / 2, 170, words, size=15)
    s.line(355, 90, 405, 70, ORANGE, 2.5)
    s.line(300, 125, 350, 104, ORANGE, 2.5)
    s.arrow(206, 94, 256, 94, INK, 2)
    s.arrow(468, 94, 524, 94, INK, 2)
    s.text(231, 26, t['minus'], size=15)
    s.line(231, 34, 231, 86, GREY, 1.2, '3 3')
    return s


def jumps(t, num):
    s = Sheet(700, 190)
    X = lambda x: 70 + 560 * x
    s.line(X(0), 120, X(1), 120, INK, 2)
    for x, w in ((0, '0'), (.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1')):
        s.line(X(x), 114, X(x), 126, INK, 1.6)
        s.text(X(x), 148, w, size=15)
    s.path(f'M{X(1)} 108C{X(.9)} 40 {X(.6)} 40 {X(.5) + 4} 102', stroke=ORANGE, width=3)
    s.arrow(X(.5) + 9, 90, X(.5) + 2, 108, ORANGE, 3)
    s.path(f'M{X(.5)} 108C{X(.45)} 64 {X(.3)} 64 {X(.25) + 4} 102', stroke=BLUE, width=3)
    s.arrow(X(.25) + 8, 92, X(.25) + 2, 108, BLUE, 3)
    s.text(X(.75), 44, t['steps'][1], bold=True)
    s.text(X(.375), 62, t['steps'][2], bold=True)
    s.dot(X(1), 120, ORANGE, 6)
    s.dot(X(.25), 120, BLUE, 6)
    s.text(X(1), 172, t['steps'][0], size=15)
    s.text(X(.25), 172, '1/(x(x + 1)²)', size=15)
    s.text(X(0), 36, t['steps'][3], size=16, bold=True)
    return s


def zeros(t, num):
    s = Sheet(700, 300)
    for k, (d, c, words, name) in enumerate(((-1, ORANGE, t['split'], 'x² − 1'), (1, BLUE, t['nosplit'], 'x² + 1'))):
        x0, y0, u, v = 180 + 340 * k, 205, 72, 38
        s.arrow(x0 - 145, y0, x0 + 150, y0, INK, 1.5, head=8)
        s.arrow(x0, y0 + 48, x0, 38, INK, 1.5, head=8)
        for i in (-1, 1):
            s.line(x0 + i * u, y0 - 4, x0 + i * u, y0 + 4, INK, 1.5)
            s.text(x0 + i * (u + (0 if d == 1 else 15)), y0 + 21, num(i), size=14)
        r = 2.1 if d == -1 else 1.65
        s.curve([(x0 + (i / 40 - 1) * r * u, y0 - (((i / 40 - 1) * r) ** 2 + d) * v) for i in range(81)], c, 3)
        if d == -1:
            s.dot(x0 - u, y0, c, 6)
            s.dot(x0 + u, y0, c, 6)
        else:
            s.text(x0 + 8, y0 - v + 18, '1', at='start', size=14)
            s.dot(x0, y0 - v, c, 5)
        s.text(x0, 24, name, bold=True, size=18)
        s.text(x0, 284, words, size=15)
    return s


def far(t, num):
    s = Sheet(700, 320)
    x0, y0, u, v = 70, 260, 56, 85
    X, Y = lambda x: x0 + x * u, lambda y: y0 - y * v
    axes(s, x0, y0, X(9.3), Y(2.3), [(X(i), i) for i in range(1, 10)], [(Y(i), i) for i in (1, 2)], ('x', ''))
    s.line(x0, Y(1), X(9.3), Y(1), GREY, 1.6, '6 5')
    pts = [1.36 + i * .05 for i in range(154)]
    s.curve([(X(x), Y(low(x))) for x in pts], BLUE, 3)
    s.curve([(X(x), Y(low(x) - 1)) for x in pts], ORANGE, 3)
    for x in (3, 6):
        s.size(X(x), Y(low(x)), X(x), Y(low(x) - 1))
        s.text(X(x) + 10, Y(low(x) - .5) + 5, t['gap'], at='start', bold=True, size=15)
    s.text(X(2), Y(1.66), t['frac'], at='start', size=18, bold=True)
    s.text(X(7.9), Y(.2), t['pieces'], at='middle', size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 420)
    r = t['road']
    place = {'top': (200, 12, 300, SAND), 'zero': (200, 112, 300, SAND), 'one': (20, 220, 206, BLUE), 'two': (247, 220, 206, BLUE), 'no': (474, 220, 206, BLUE),
             't1': (20, 336, 206, ORANGE), 't2': (247, 336, 206, ORANGE), 't3': (474, 336, 206, ORANGE)}
    for k, (x, y, w, c) in place.items():
        s.rect(x, y, w, 66, c, INK, 1.5, r=9, opacity=1 if c == SAND else .16)
        s.text(x + w / 2, y + 28, r[k][0], bold=True)
        s.text(x + w / 2, y + 50, r[k][1], size=14)
    s.arrow(350, 80, 350, 108, INK, 2)
    for a in (123, 350, 577):
        s.arrow(350 + (a - 350) * .45, 181, a, 215, INK, 2)
        s.arrow(a, 289, a, 332, INK, 2)
    return s


def draw(lang, t, num):
    for i, make in enumerate((sums, thumb, lift, jumps, zeros, far, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
