"""The six pictures of N1 12.5, drawn from the functions in sums.py."""
from math import log, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import GAMMA, stairs

TEXT = {
    'en': dict(x='x', up='stairs above', low=('stairs', 'below'), slide='the slide 1/x', corner='a corner', box='the box: 1 wide, 1 high', ten='ten steps', low3='with 1/11', up3='with 1/10', rest='all the others', p10=('below the slide from 10', 'less than 1/10'), p11=('above the slide from 11', 'more than 1/11'), true='true value 1.6449',
               stairs4='stairs 1 + 1/2 + ... + 1/n', slide4='slide ln n', n='number of steps n', coins='coins', d='distance 0.577', area='area 1/2 for each wave',
               road={'a': ('The price goes down, never below 0', 'stairs beside a slide'), 'b': ('All corners fit into one box', 'stairs and slide differ by a finite number'), 'c': ('slide finite', 'so the stairs are finite'),
                     'd': ('slide endless', 'so the stairs are endless'), 'e': ('1/k²: ten steps', 'between 1.6407 and 1.6498'), 'f': ('1/k: distance to ln n', 'goes to 0.577')},
               titles=['The curve 1/x from 1 to 6 with a staircase above it and one below. The corners between the upper stairs and the curve are filled',
                       'The corners above 1/x, each pushed to the left into the column from 1 to 2. They fill about 0.577 of the box',
                       'The steps from 11 on, first below the slide from 10 and then above the slide from 11. Below a line from 1.54 to 1.66. Ten steps end at 1.5498. The two marks 1.6407 and 1.6498 have the true value 1.6449 between them',
                       'The sum 1 + 1/2 + ... + 1/n and ln n for n from 1 to 10000. Both rise, and their distance goes to 0.577',
                       'The curve of sin² of pi x from 0 to 5. It touches the axis at each whole number',
                       'From a price that goes down to the box of corners. Then a fork: finite leads to ten steps, endless leads to the distance 0.577']),
    'vi': dict(x='x', up='cầu thang trên', low=('cầu thang', 'dưới'), slide='cầu trượt 1/x', corner='một mẩu góc', box='cái hộp: rộng 1, cao 1', ten='mười bậc', low3='thêm 1/11', up3='thêm 1/10', rest='tất cả các mẩu sau', p10=('dưới cầu trượt từ 10', 'nhỏ hơn 1/10'), p11=('trên cầu trượt từ 11', 'lớn hơn 1/11'), true='giá trị đúng 1,6449',
               stairs4='cầu thang 1 + 1/2 + ... + 1/n', slide4='cầu trượt ln n', n='số bậc n', coins='đồng', d='khoảng cách 0,577', area='mỗi con sóng có diện tích 1/2',
               road={'a': ('Giá chỉ đi xuống, không âm', 'cầu thang bên cạnh cầu trượt'), 'b': ('Mọi mẩu góc vừa trong một hộp', 'hai bên chênh nhau một số hữu hạn'), 'c': ('cầu trượt hữu hạn', 'nên cầu thang hữu hạn'),
                     'd': ('cầu trượt vô hạn', 'nên cầu thang vô hạn'), 'e': ('1/k²: mười bậc', 'giữa 1,6407 và 1,6498'), 'f': ('1/k: khoảng cách tới ln n', 'tiến tới 0,577')},
               titles=['Đường cong 1/x từ 1 đến 6, một cầu thang ở trên và một ở dưới. Các góc giữa cầu thang trên và đường cong được tô màu',
                       'Các mẩu góc trên đường 1/x, mỗi mẩu được đẩy sang trái vào cột từ 1 đến 2. Chúng chiếm khoảng 0,577 cái hộp',
                       'Các bậc từ 11 trở đi, trước hết nằm dưới cầu trượt từ 10, sau đó nằm trên cầu trượt từ 11. Bên dưới là đoạn thẳng từ 1,54 đến 1,66. Mười bậc dừng ở 1,5498. Giá trị đúng 1,6449 nằm giữa hai vạch 1,6407 và 1,6498',
                       'Tổng 1 + 1/2 + ... + 1/n và ln n với n từ 1 đến 10000. Cả hai lên cao, khoảng cách tiến tới 0,577',
                       'Đường cong sin² của pi x từ 0 đến 5. Đường này chạm trục tại mỗi số nguyên',
                       'Từ một giá chỉ đi xuống đến cái hộp chứa mẩu góc. Rồi rẽ hai ngả: hữu hạn dẫn đến mười bậc, vô hạn dẫn đến khoảng cách 0,577']),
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


def shape(k, X, Y, to=None, n=24):
    """The corner of step k, drawn in the column that begins at `to`."""
    to = k if to is None else to
    return [(X(to), Y(1 / k)), (X(to + 1), Y(1 / k))] + [(X(to + 1 - i / n), Y(1 / (k + 1 - i / n))) for i in range(n + 1)]


def two(t, num):
    s = Sheet(700, 360)
    X, Y = lambda x: 80 + (x - 1) * 112, lambda y: 290 - y * 230
    axes(s, 80, 290, X(6.1), Y(1), [(X(i), i) for i in range(1, 7)], [(Y(.5), num(.5, 1)), (Y(1), 1)], (t['x'], ''))
    for k in range(1, 6):
        s.rect(X(k), Y(1 / (k + 1)), 112, 230 / (k + 1), BLUE, BLUE, 1.5, opacity=.16)
        s.poly(shape(k, X, Y), ORANGE, opacity=.45)
        s.line(X(k), Y(1 / k), X(k + 1), Y(1 / k), ORANGE, 2.5)
        s.line(X(k + 1), Y(1 / k), X(k + 1), Y(1 / (k + 1)), ORANGE, 1.5)
        s.line(X(k), Y(1 / (k + 1)), X(k + 1), Y(1 / (k + 1)), BLUE, 2)
    s.curve([(X(1 + i / 20), Y(1 / (1 + i / 20))) for i in range(101)], INK, 3)
    s.text(X(2.1), Y(.9), t['up'], ORANGE, 'start', bold=True)
    s.line(X(1.75), Y(.8), X(2.5), Y(.7), GREY, 1.2)
    s.text(X(2.55), Y(.68), t['corner'], ORANGE, 'start')
    s.line(X(4.4), Y(1 / 4.4), X(4.7), Y(.5), GREY, 1.2)
    s.text(X(4.75), Y(.52), t['slide'], INK, 'start', bold=True)
    for i, words in enumerate(t['low']):
        s.text(X(1.5), Y(.24) + 19 * i, words, BLUE, size=15, bold=True)
    return s


def pushed(t, num):
    s = Sheet(700, 380)
    X, Y = lambda x: 80 + (x - 1) * 130, lambda y: 330 - y * 270
    axes(s, 80, 330, X(5.3), Y(1), [(X(i), i) for i in range(1, 6)], [(Y(.5), num(.5, 1)), (Y(1), 1)])
    s.rect(X(1), Y(1), 130, 270, SAND, INK, 2)
    for k in range(1, 8):
        s.poly(shape(k, X, Y, 1), (ORANGE, BLUE)[k % 2], opacity=.6)
    s.rect(X(1), Y(1 / 8), 130, 270 / 8, GREY, opacity=.35)
    s.line(X(1.8), Y(.07), X(2.2), Y(.07), GREY, 1.2)
    s.text(X(2.24), Y(.055), t['rest'], INK, 'start', size=14)
    for k in range(2, 5):
        s.poly(shape(k, X, Y), (ORANGE, BLUE)[k % 2], opacity=.28)
        y = Y(1 / k - .3 / (k * (k + 1)))
        s.arrow(X(k) - 4, y, X(2) + (3 if k > 2 else -30), y, INK, 1.5, head=8)
    s.curve([(X(1 + i / 20), Y(1 / (1 + i / 20))) for i in range(85)], INK, 2)
    s.text(X(2.1), Y(.93), t['box'], INK, 'start', bold=True)
    s.add(kit.cat(X(4.4), Y(.5), 1.1))
    return s


def caught(t, num):
    s = Sheet(700, 430)
    for a, left, words in ((10, 40, t['p10']), (11, 380, t['p11'])):
        U, V = lambda x, left=left: left + (x - 10) * 48, lambda y: 190 - y * 13000
        pts = [(U(a + i / 20), V(1 / (a + i / 20) ** 2)) for i in range(round((15.6 - a) * 20))]
        s.poly([(U(a), 190), *pts, (pts[-1][0], 190)], BLUE, opacity=.16)
        for k in range(11, 16 if a == 10 else 15):
            s.rect(U(k - 1 if a == 10 else k), V(1 / k ** 2), 48, 13000 / k ** 2, ORANGE, ORANGE, 1.5, opacity=.35)
            s.text(U(k - .5 if a == 10 else k + .5), 180, k, INK, size=14)
        s.curve(pts, BLUE, 3)
        s.arrow(left - 10, 190, left + 290, 190, INK, 1.5, head=8)
        for i in range(10, 16):
            s.line(U(i), 190, U(i), 195, INK, 1.5)
            s.text(U(i), 211, i, size=14)
        s.text(left + 100, 30, words[0], INK, 'start', bold=True)
        s.text(left + 100, 52, words[1], ORANGE, 'start', bold=True)
    X = lambda v: 60 + (v - 1.54) * 4900
    ten = stairs(10, 2)
    s.line(X(1.54), 340, X(1.66), 340, INK, 2)
    for i in range(154, 167, 2):
        s.line(X(i / 100), 340, X(i / 100), 347, INK, 1.5)
        s.text(X(i / 100), 366, num(i / 100, 2), size=14)
    s.rect(X(ten + 1 / 11), 310, X(ten + 1 / 10) - X(ten + 1 / 11), 30, ORANGE, opacity=.35)
    for v, words, at in ((ten + 1 / 11, t['low3'], 'end'), (ten + 1 / 10, t['up3'], 'start')):
        s.line(X(v), 310, X(v), 340, ORANGE, 2.5)
        d = -8 if at == 'end' else 8
        s.text(X(v) + d, 298, num(v, 4), ORANGE, at, bold=True)
        s.text(X(v) + d, 318, words, INK, at, size=14)
    s.dot(X(ten), 340, BLUE, 6)
    s.text(X(ten), 298, num(ten, 4), BLUE, bold=True)
    s.text(X(ten), 318, t['ten'], INK, size=14)
    v = pi ** 2 / 6
    s.dot(X(v), 340, INK, 5)
    s.line(X(v), 347, X(v), 385, GREY, 1.2)
    s.text(X(v), 403, t['true'], INK, bold=True)
    return s


def apart(t, num):
    s = Sheet(700, 370)
    X, Y = lambda e: 80 + e * 140, lambda y: 300 - y * 25
    axes(s, 80, 300, X(4.05), Y(10), [(X(i), f'{10 ** i:,}'.replace(',', ' ')) for i in range(5)], [(Y(i), i) for i in (2, 4, 6, 8, 10)], (t['n'], t['coins']))
    ns = sorted({round(10 ** (i / 25)) for i in range(101)})
    top = [(X(log(n) / log(10)), Y(stairs(n))) for n in ns]
    low = [(X(log(n) / log(10)), Y(log(n))) for n in ns]
    first = [n for n in ns if n <= 40]
    steps = [p for n in range(1, 40) for p in ((X(log(n) / log(10)), Y(stairs(n))), (X(log(n + 1) / log(10)), Y(stairs(n))))]
    top = steps + [p for p, n in zip(top, ns, strict=True) if n > first[-1]]
    s.poly([*top, *reversed(low)], ORANGE, opacity=.2)
    s.poly(top, None, ORANGE, 2.5, closed=False)
    s.curve(low, BLUE, 3)
    s.text(X(1.95), Y(6.4), t['stairs4'], ORANGE, 'end', bold=True)
    s.text(X(2.3), Y(3.4), t['slide4'], BLUE, 'start', bold=True)
    a = 3.5
    y = log(10) * a
    s.line(X(a), Y(y), X(a), Y(y + GAMMA), INK, 3)
    s.line(X(a), Y(y + GAMMA / 2), X(3.05), Y(9.1), GREY, 1.2)
    s.text(X(3), Y(9.1), t['d'], INK, 'end')
    return s


def waves(t, num):
    s = Sheet(700, 270)
    X, Y = lambda x: 80 + x * 110, lambda y: 200 - y * 130
    axes(s, 80, 200, X(5.1), Y(1), [(X(i), i) for i in range(6)], [(Y(1), 1)], (t['x'], 'sin²(πx)'))
    pts = [(X(i / 40), Y(sin(pi * i / 40) ** 2)) for i in range(201)]
    s.poly([*pts, (X(5), 200), (X(0), 200)], BLUE, opacity=.2)
    s.curve(pts, BLUE, 3)
    for i in range(6):
        s.dot(X(i), 200, ORANGE, 6)
    s.text(X(3), Y(1.2), t['area'], BLUE, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 400)
    place = {'a': (190, 14, 320, 66, SAND), 'b': (190, 112, 320, 66, SAND), 'c': (50, 214, 270, 66, BLUE), 'd': (380, 214, 270, 66, ORANGE), 'e': (50, 316, 270, 66, BLUE), 'f': (380, 316, 270, 66, ORANGE)}
    for k, (x, y, w, h, c) in place.items():
        s.rect(x, y, w, h, c, INK, 1.5, r=9, opacity=1 if c == SAND else .16)
        s.text(x + w / 2, y + 28, t['road'][k][0], bold=True)
        s.text(x + w / 2, y + 50, t['road'][k][1], size=14)
    for a, b, c, d in ((350, 82, 350, 108), (290, 180, 210, 210), (410, 180, 490, 210), (185, 282, 185, 312), (515, 282, 515, 312)):
        s.arrow(a, b, c, d, INK, 2)
    return s


def draw(lang, t, num):
    for i, make in enumerate((two, pushed, caught, apart, waves, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
