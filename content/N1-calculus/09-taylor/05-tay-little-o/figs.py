"""The six pictures of tale 9.5. The numbers come from sums.py."""
import os
import sys
from math import log10

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ROOT, SLIDE, STEPS, bell, bell_copy, miss, wall

TEXT = {
    'en': dict(scale=('0.01 mm', '0.1 mm', '1 mm', '1 cm', '10 cm', '1 m', '10 m'), dist='distance h from the nail', title1='Lengths of h over 10, h squared and 100 h squared on the wall for five distances. The first stays at 10 cm, the others fall',
               left='o(h): leave out', right='O(h): keep', title2='Two baskets. The left one holds h squared, 100 h squared and h cubed, the right one h over 10, 7h and 3h plus h squared',
               ramp='the ramp 1 + h', other='the line 1 + 1.1h', share='share of h', title3='The share of h that the ramp and another line leave of the horn, for h from 0 to 0.12', bell='bell', title4='The curve 1 over 1 plus x squared and its copy of degree four', basket='basket', title5='A table of nine products. Six of them are kept and three go into the basket',
               road=[('Small beside h', ('a piece is compared', 'with the distance')), ('The bet', ('first the share,', 'then the distance')), ('Basket o', ('loses every share of h,', 'it may be left out')),
                     ('Tangent', ('the only line that', 'leaves only o(h)')), ('Copies', ('found by any way,', 'there is only one')), ('Limits', ('see what remains', 'near the nail'))],
               title6='From the comparison with h comes the bet, from the bet the basket, and the basket has three uses'),
    'vi': dict(scale=('0,01 mm', '0,1 mm', '1 mm', '1 cm', '10 cm', '1 m', '10 m'), dist='khoảng cách h tới cây đinh', title1='Độ dài của h chia 10, h bình phương và 100 h bình phương trên tường ở năm khoảng cách. Mảnh đầu giữ nguyên 10 cm, hai mảnh kia giảm dần',
               left='o(h): bỏ được', right='O(h): giữ lại', title2='Hai cái sọt. Sọt trái đựng h bình phương, 100 h bình phương và h mũ ba, sọt phải đựng h chia 10, 7h và 3h cộng h bình phương',
               ramp='vạch dốc 1 + h', other='đường 1 + 1,1h', share='bằng mấy phần của h', title3='Phần của h mà vạch dốc và một đường thẳng khác để sót lại, với h từ 0 đến 0,12', bell='chuông', title4='Đường cong 1 chia cho 1 cộng x bình phương và bản chép bậc bốn của nó', basket='sọt', title5='Bảng chín tích. Sáu tích giữ lại, ba tích vào sọt',
               road=[('Nhỏ so với h', ('đem một mảnh so', 'với khoảng cách')), ('Ván cược', ('nêu phần trước,', 'đáp khoảng cách sau')), ('Sọt o', ('nhỏ hơn mọi phần của h,', 'nên bỏ được')),
                     ('Tiếp tuyến', ('đường thẳng duy nhất', 'chỉ để sót o(h)')), ('Bản chép', ('tìm cách nào cũng được,', 'vì chỉ có một')), ('Giới hạn', ('xem còn lại gì', 'khi gần cây đinh'))],
               title6='Từ phép so với h có ván cược, từ ván cược có cái sọt, và cái sọt có ba cách dùng'),
}


def graph(p, f, a, b, low, high, steps=400):
    """The points of the graph of f from a to b that lie between low and high."""
    xs = [a + (b - a) * i / steps for i in range(steps + 1)]
    return [p(x, f(x)) for x in xs if low <= f(x) <= high]


def boxes(s, items, joins, w=196, h=88):
    """Boxes with a title and two lines at the places of items, and an arrow for each pair in joins."""
    for x, y, title, lines in items:
        s.rect(x, y, w, h, SAND, INK, r=9)
        s.text(x + w / 2, y + 27, title, bold=True)
        for i, line in enumerate(lines):
            s.text(x + w / 2, y + 49 + 20 * i, line, size=14)
    for i, j in joins:
        (x, y), (u, v) = items[i][:2], items[j][:2]
        if y == v:
            s.arrow(x + w + 4, y + h / 2, u - 4, v + h / 2, INK, 2)
        else:
            s.arrow(x + w / 2, y + h + 4, u + w / 2, v - 4, INK, 2)


def basket(s, x, y, w=250, h=120):
    """A waste-paper basket with its top edge at height y."""
    left, right = lambda k: x - w / 2 + 34 * k, lambda k: x + w / 2 - 34 * k
    s.poly([(left(0), y), (right(0), y), (right(1), y + h), (left(1), y + h)], SAND, INK, 2.5)
    for k in (.25, .5, .75):
        s.line(left(k) + 1, y + h * k, right(k) - 1, y + h * k, '#c9b78f', 1.5)
    s.line(left(0) - 6, y, right(0) + 6, y, INK, 5)


def draw(lang, t, num):
    # 1. on the wall
    s = Sheet(700, 350)
    p = lambda i, cm: (130 + 105 * i, 222 - 38 * (log10(cm) + 1))
    for k, words in enumerate(t['scale'], -3):
        y = 222 - 38 * (k + 1)
        s.line(90, y, 552, y, PALE, 1.5)
        s.text(82, y + 5, words, GREY, at='end', size=14)
    s.arrow(90, 316, 90, 16, GREY, 1.5, head=8)
    for name, colour, words in (('hundred', ORANGE, '100h²'), ('square', BLUE, 'h²'), ('tenth', INK, 'h/10')):
        pts = [p(i, wall(name, h)) for i, h in enumerate(STEPS)]
        s.curve(pts, colour, 2.5)
        for q in pts:
            s.dot(*q, colour, 6)
        u, v = pts[-1]
        s.text(u + 14, v + 5, words, colour, at='start', bold=True)
    for i, h in enumerate(STEPS):
        s.text(p(i, 1)[0], 322, num(float(h), i + 1), GREY, size=14)
    s.text(340, 344, t['dist'], size=15)
    s.save('01', lang, t['title1'])

    # 2. the baskets
    s = Sheet(700, 310)
    for x, words, pieces in ((185, t['left'], ('h²', '100h²', 'h³')), (515, t['right'], ('h/10', '7h', '3h + h²'))):
        basket(s, x, 140)
        for (dx, y), piece in zip(((-72, 98), (0, 48), (66, 98)), pieces, strict=True):
            s.rect(x + dx - 44, y - 22, 88, 34, 'white', GREY, 1.5, 4)
            s.text(x + dx, y + 1, piece)
        s.text(x, 296, words, bold=True)
    s.save('02', lang, t['title2'])

    # 3. what two lines leave
    s = Sheet(700, 330)
    x0, y0 = 110, 130
    p = lambda x, y: (x0 + 3700 * x, y0 - 1400 * y)
    s.arrow(x0, y0, 600, y0, GREY, 1.5, head=8)
    s.arrow(x0, 300, x0, 30, GREY, 1.5, head=8)
    s.text(x0 - 40, 20, t['share'], at='start', size=15)
    s.text(612, y0 + 5, 'h', size=15)
    for y in (-.1, -.05, .05):
        s.line(x0, p(0, y)[1], 570, p(0, y)[1], PALE, 1.5)
        s.text(x0 - 10, p(0, y)[1] + 5, num(y, 2), GREY, at='end', size=14)
    s.text(x0 - 10, y0 + 5, num(0), GREY, at='end', size=14)
    for x in (.05, .1):
        s.line(p(x, 0)[0], y0 - 4, p(x, 0)[0], y0 + 4, GREY, 1.5)
        s.text(p(x, 0)[0], y0 + 22, num(x, 2), GREY, size=14)
    for m, colour, words, dy in ((1, INK, 'ramp', -34), (1.1, ORANGE, 'other', 26)):
        s.curve([p(x / 1000, miss(m, x / 1000) / (x / 1000)) for x in range(1, 121)], colour, 3)
        y = miss(m, .06) / .06
        s.text(p(.03 if m == 1 else .063, 0)[0], p(0, y)[1] + dy, t[words], colour, at='start', bold=True)
    s.save('03', lang, t['title3'])

    # 4. the bell
    s = Sheet(700, 330)
    p = s.plane(350, 275, 120, xs=(-2, 2), ys=(0, 1), unit_y=190, num=num, names=('x', ''), numbers=False)
    for k in range(-2, 3):
        s.text(p(k, 0)[0], 297, num(k), GREY, size=14)
    s.text(p(-2, 1)[0] - 10, p(0, 1)[1] + 5, num(1), GREY, at='end', size=14)
    s.curve(graph(p, bell, -2.4, 2.4, -1, 2), '#c4c4c4', 9)
    s.curve(graph(p, bell_copy, -1.2, 1.2, -1, 1.22), BLUE, 2.5)
    s.dot(*p(0, 1), ORANGE, 6)
    s.text(p(1.12, 1.15)[0] + 10, p(0, 1.13)[1], 'T₄', BLUE, at='start', bold=True)
    s.text(p(1.55, bell(1.55))[0] + 8, p(0, bell(1.55))[1] - 18, t['bell'], at='start')
    s.save('04', lang, t['title4'])

    # 5. the product
    s = Sheet(700, 270)
    fraction = {'1': '1', '1/2': '½', '-1/8': '−⅛'}
    power = ('', 'x', 'x²', 'x³', 'x⁴')
    words = lambda c, k: (fraction[str(c)] if k == 0 or c != 1 else '') + power[k]
    w, h, x0, y0 = 120, 52, 190, 60
    for j, b in enumerate(SLIDE):
        s.text(x0 + w * (j + .5), y0 - 16, words(b, j), bold=True)
    for i, a in enumerate(ROOT):
        s.text(x0 - 20, y0 + h * (i + .5) + 6, words(a, i), at='end', bold=True)
        for j, b in enumerate(SLIDE):
            k = i + j
            fill = ('#fbe3cb', '#d5e6f7', '#dcebd2')[k] if k < 3 else '#e6e6e6'
            s.rect(x0 + w * j, y0 + h * i, w, h, fill, 'white', 3)
            s.text(x0 + w * (j + .5), y0 + h * (i + .5) + 6, words(a * b, k), INK if k < 3 else '#777777')
    s.arrow(x0 + 3 * w + 8, y0 + 2.2 * h, x0 + 3 * w + 50, y0 + 2.2 * h, GREY, 2)
    s.text(x0 + 3 * w + 58, y0 + 2.2 * h + 5, t['basket'], at='start', size=15)
    s.text(x0 + w * 1.5, y0 + 3 * h + 36, '√(1+x) / (1−x)', size=16)
    s.save('05', lang, t['title5'])

    # 6. the road
    s = Sheet(700, 260)
    r = t['road']
    boxes(s, [(12 + 240 * (i % 3), 12 + 146 * (i // 3), *r[i]) for i in range(6)], [(0, 1), (1, 2), (2, 3), (2, 4), (2, 5)])
    s.save('06', lang, t['title6'])


both(draw, TEXT)
