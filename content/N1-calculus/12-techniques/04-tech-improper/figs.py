"""The six pictures of N1 12.4, drawn from the functions in sums.py."""
from math import exp

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import bill, other

TEXT = {
    'en': dict(depth='depth x, metres', rate='coins for a metre', up='Upper Village: 4/x²', low='Lower Village: 4/x', stop='stop at', coins='coins', four='the box for 4 coins',
               chim='the chimney', turned='the axes exchanged', area='area 1', dear='e⁻ˣ, area 0.368', cheap='e^(−x²), about 0.139', gap='gap at 0', way1='no total', bad='−1 − 1 = −2 is wrong',
               road={'far': ('far away', 'stop at b, b grows'), 'high': ('beside a gap', 'stop at c, c goes to the gap'), 'two': ('two open ends', 'ask twice'), 'q': ('Is there a formula?', ''),
                     'yes': ('yes', 'find the limit'), 'no': ('no', 'compare with one that you know'), 'c': ('below a finite one: finite', 'above an endless one: endless'), 'p': ('1/xᵖ', 'far away: p > 1. Near 0: p < 1')},
               titles=['Two curves from x = 1 to 8. 4/x lies above 4/x², and both go down to the axis',
                       'Two staircases of bills for the depths 2, 4, 8, 16 and 32. The upper one passes 13 coins, the lower one stays below 4',
                       'The curve 1/√x above the interval from 0 to 1, and the same region with the axes exchanged: a square and the area under 1/y²',
                       'Two curves from x = 1 on. e^(−x²) lies below e^(−x)',
                       'The curve 1/x² with its two endless branches beside 0 and a dashed step across the gap',
                       'Three kinds of endless lead to the question for a formula. Yes leads to a limit, no to a comparison']),
    'vi': dict(depth='độ sâu x, mét', rate='số đồng cho một mét', up='làng Thượng: 4/x²', low='làng Hạ: 4/x', stop='dừng ở', coins='đồng', four='cái hộp bốn đồng',
               chim='ống khói', turned='đổi chỗ hai trục', area='diện tích 1', dear='e⁻ˣ, diện tích 0,368', cheap='e^(−x²), chừng 0,139', gap='đứt ở 0', way1='không có tổng', bad='−1 − 1 = −2 là sai',
               road={'far': ('ra xa mãi', 'dừng ở b, cho b lớn lên'), 'high': ('cạnh chỗ đứt', 'dừng ở c, cho c tới chỗ đứt'), 'two': ('hai đầu bỏ ngỏ', 'hỏi hai lần'), 'q': ('Có công thức không?', ''),
                     'yes': ('có', 'tính giới hạn'), 'no': ('không', 'so với một hàm đã biết'), 'c': ('dưới hàm hữu hạn: hữu hạn', 'trên hàm vô hạn: vô hạn'), 'p': ('1/xᵖ', 'ra xa: p > 1. Gần 0: p < 1')},
               titles=['Hai đường cong từ x = 1 đến 8. 4/x nằm trên 4/x², và cả hai hạ dần xuống trục',
                       'Hai cầu thang hóa đơn cho các độ sâu 2, 4, 8, 16 và 32. Cái trên vượt 13 đồng, cái dưới không bao giờ tới 4',
                       'Đường cong 1/√x trên khoảng từ 0 đến 1, và cũng hình ấy khi đổi chỗ hai trục: một hình vuông và diện tích dưới 1/y²',
                       'Hai đường cong từ x = 1 trở đi. e^(−x²) nằm dưới e^(−x)',
                       'Đường cong 1/x² với hai nhánh vô tận cạnh số 0 và một bước đứt nét qua chỗ đứt',
                       'Ba kiểu vô tận dẫn đến câu hỏi có công thức không. Có thì tính giới hạn, không thì so sánh']),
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


def prices(t, num):
    s = Sheet(700, 410)
    x0, y0, u, v = 80, 345, 80, 70
    X, Y = lambda x: x0 + (x - 1) * u, lambda y: y0 - y * v
    axes(s, x0, y0, X(8.1), Y(4), [(X(i), i) for i in range(1, 9)], [(Y(i), i) for i in range(1, 5)], (t['depth'], t['rate']))
    for f, c in ((lambda x: 4 / x, ORANGE), (lambda x: 4 / x ** 2, BLUE)):
        pts = [(X(1 + i * .07), Y(f(1 + i * .07))) for i in range(101)]
        s.poly([(pts[0][0], y0), *pts, (pts[-1][0], y0)], c, opacity=.2)
        s.curve(pts, c, 3)
    s.text(X(2.2), Y(2), t['low'], ORANGE, 'start', bold=True)
    s.text(X(2.55), Y(.72), t['up'], BLUE, 'start', 15, True)
    return s


def doubling(t, num):
    s = Sheet(700, 350)
    x0, y0, w, v = 90, 285, 104, 16.5
    axes(s, x0, y0, x0 + 5 * w + 6, y0 - 14.2 * v, [(x0 + (i + .5) * w, f'{2 ** i} → {2 ** (i + 1)}') for i in range(5)], [(y0 - j * v, j) for j in (4, 8, 12)], (t['depth'], t['coins']))
    s.line(x0, y0 - 4 * v, x0 + 5 * w, y0 - 4 * v, BLUE, 1.6, '6 5')
    for f, c, k in ((other, ORANGE, 0), (bill, BLUE, 1)):
        for i in range(5):
            a, b = f(2 ** i), f(2 ** (i + 1))
            x = x0 + i * w + (6 if k == 0 else w / 2 + 2)
            s.rect(x, y0 - b * v, w / 2 - 8, b * v, c, c, 1.2, opacity=.16)
            s.rect(x, y0 - b * v, w / 2 - 8, (b - a) * v, c, c, 1.2, opacity=.55)
    s.text(x0 + 24, 62, t['low'], ORANGE, 'start', bold=True)
    s.text(x0 + 24, 84, t['up'], BLUE, 'start', bold=True)
    for i in range(5):
        s.text(x0 + i * w + w / 4 + 2, y0 - other(2 ** (i + 1)) * v - 7, '+' + num(2.77), ORANGE, size=14, bold=True)
    for i, words in enumerate(('+2', '+1', '+1/2', '+1/4', '+1/8')):
        s.text(x0 + i * w + w * .75 - 2, y0 - 9, words, INK, size=14, bold=True)
    return s


def chimney(t, num):
    s = Sheet(700, 370)
    u = 62
    x0, y0 = 70, 320
    pts = [(x0 + u / y ** 2, y0 - u * y) for y in [1 + i * .05 for i in range(72)]]
    s.poly([(x0, y0 - u), *pts, (x0, pts[-1][1])], ORANGE, opacity=.22)
    s.rect(x0, y0 - u, u, u, BLUE, opacity=.25)
    s.curve(pts, ORANGE, 3)
    s.arrow(x0, y0, x0 + 2 * u, y0, INK, 1.5, head=8)
    s.arrow(x0, y0, x0, 24, INK, 1.5, head=8)
    s.line(x0 + u, y0, x0 + u, y0 - u, INK, 1.5)
    s.line(x0, y0 - u, x0 + u, y0 - u, INK, 1.2, '4 4')
    s.text(x0 + u / 2, y0 - u / 2 + 5, '1', size=17, bold=True)
    s.text(x0 + u, y0 + 21, '1', size=15)
    s.text(x0 - 10, y0 - u + 5, '1', at='end', size=15)
    s.text(x0 + 2 * u + 6, y0 + 21, 'x', size=15)
    s.text(x0 + 14, 34, 'y', at='start', size=15)
    s.text(x0 + 40, 100, 'y = 1/√x', at='start', size=17, bold=True)
    s.text(x0 + 40, 126, t['chim'], at='start', size=15)
    s.arrow(230, 200, 280, 200, INK, 2.5)
    x0, y0, u = 330, 262, 72
    pts = [(x0 + u * y, y0 - u / y ** 2) for y in [1 + i * .05 for i in range(70)]]
    s.poly([(x0 + u, y0), *pts, (pts[-1][0], y0)], ORANGE, opacity=.22)
    s.rect(x0, y0 - u, u, u, BLUE, opacity=.25)
    s.curve(pts, ORANGE, 3)
    s.line(x0, y0 - u, x0 + u, y0 - u, INK, 1.5)
    s.line(x0 + u, y0, x0 + u, y0 - u, INK, 1.2, '4 4')
    s.arrow(x0, y0, x0 + 4.75 * u, y0, INK, 1.5, head=8)
    s.arrow(x0, y0, x0, y0 - 1.6 * u, INK, 1.5, head=8)
    s.text(x0 + u, y0 + 21, '1', size=15)
    s.text(x0 - 10, y0 - u + 5, '1', at='end', size=15)
    s.text(x0 + 4.7 * u, y0 + 21, 'y', size=15)
    s.text(x0 + 12, y0 - 1.5 * u, 'x', at='start', size=15)
    s.text(x0 + u / 2, y0 - u / 2 + 5, '1', size=17, bold=True)
    s.text(x0 + 2.3 * u, y0 - 48, t['area'], at='start', size=15, bold=True)
    s.text(x0 + 1.4 * u, y0 - 86, 'x = 1/y²', at='start', size=17, bold=True)
    s.text(x0 + 2 * u, 70, t['turned'], size=15)
    return s


def compare(t, num):
    s = Sheet(700, 320)
    x0, y0, u, v = 80, 260, 125, 480
    X, Y = lambda x: x0 + (x - 1) * u, lambda y: y0 - y * v
    axes(s, x0, y0, X(5.5), Y(.4), [(X(i), i) for i in range(1, 6)], [(Y(j / 10), num(j / 10)) for j in range(1, 5)], ('x', ''))
    for f, c in ((lambda x: exp(-x), ORANGE), (lambda x: exp(-x * x), BLUE)):
        pts = [(X(1 + i * .05), Y(f(1 + i * .05))) for i in range(90)]
        s.poly([(pts[0][0], y0), *pts, (pts[-1][0], y0)], c, opacity=.2)
        s.curve(pts, c, 3)
    s.text(X(2.35), Y(.15), t['dear'], ORANGE, 'start', bold=True)
    s.line(X(1.32), Y(.1), X(2), Y(.29), GREY, 1.2)
    s.text(X(2.05), Y(.28), t['cheap'], BLUE, 'start', bold=True)
    return s


def minus(t, num):
    s = Sheet(700, 330)
    x0, y0, u, v = 350, 265, 175, 13
    s.rect(x0 - 5, 26, 10, y0 - 26, ORANGE, opacity=.35)
    s.arrow(x0 - 1.7 * u, y0, x0 + 1.75 * u, y0, INK, 1.5, head=8)
    for sign in (-1, 1):
        pts = [(x0 + sign * x * u, y0 - v / x ** 2) for x in [.245 + i * .02 for i in range(39)] if x <= 1]
        pts.append((x0 + sign * u, y0 - v))
        s.poly([(pts[0][0], y0), *pts, (pts[-1][0], y0)], BLUE, opacity=.2)
        s.curve(pts, BLUE, 3)
        s.dot(x0 + sign * u, y0, INK, 5)
        s.text(x0 + sign * u, y0 + 23, num(sign), size=15)
        s.text(x0 + sign * .74 * u, y0 - 92, t['way1'], at='middle', bold=True)
    s.text(x0, y0 + 23, '0', size=15)
    s.path(f'M{x0 - u} {y0 + 32}C{x0 - .6 * u} {y0 + 62} {x0 + .6 * u} {y0 + 62} {x0 + u} {y0 + 32}', stroke=ORANGE, width=2, extra='stroke-dasharray="7 5"')
    s.text(x0 + u + 14, y0 + 48, t['bad'], ORANGE, 'start', 15, True)
    s.text(x0 + 60, 40, t['gap'], at='start', size=15)
    s.line(x0 + 54, 35, x0 + 9, 35, GREY, 1.2)
    s.text(x0 - 1.4 * u, y0 - 30, '1/x²', size=17, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 400)
    place = {'far': (15, 14, 210, 66, BLUE), 'high': (238, 14, 224, 66, BLUE), 'two': (475, 14, 210, 66, BLUE), 'q': (225, 134, 250, 46, SAND),
             'yes': (90, 236, 220, 66, ORANGE), 'no': (390, 236, 220, 66, ORANGE), 'p': (60, 326, 280, 66, SAND), 'c': (360, 326, 280, 66, SAND)}
    for k, (x, y, w, h, c) in place.items():
        s.rect(x, y, w, h, c, INK, 1.5, r=9, opacity=1 if c == SAND else .16)
        s.text(x + w / 2, y + 28, t['road'][k][0], bold=True)
        s.text(x + w / 2, y + 50, t['road'][k][1], size=14)
    for a, b in ((120, 270), (350, 350), (580, 430)):
        s.arrow(a, 82, b, 130, INK, 2)
    s.arrow(300, 182, 220, 232, INK, 2)
    s.arrow(400, 182, 480, 232, INK, 2)
    s.line(200, 303, 200, 325, INK, 1.5)
    s.line(500, 303, 500, 325, INK, 1.5)
    return s


def draw(lang, t, num):
    for i, make in enumerate((prices, doubling, chimney, compare, minus, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
