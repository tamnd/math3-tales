"""Pictures of the workshop "The Morning after the Fair"."""
from math import exp, pi, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import COINS, DICE, HALF, below, boxes, cups, days, guests, morning

TEXT = {
    'en': dict(none='no box here', hill='hill', box='number of the box', board=('at each pin:', '9/10 left, 1/10 right'), one='one die for each strip', ten='ten dice for each strip', cm='cm', heads='number of heads', truth='truth: 12.5', miss='misses',
               alone='each alone', two='in couples', left='the book', mixed='shuffled',
               titles=['A board with bent pins, and the bars of its thirteen boxes, crowded at box 0, with the hill as a dashed line', 'Paper strips hanging on two lines in the order of their lengths, with a smooth curve along the lower ends',
                       'Twenty horizontal nets under each other and the truth as a vertical line; the fourth net misses it', 'Two fields of 320 small squares; on the right the white squares stand in pairs', 'Two rows of twenty circles, full for a good day and empty for a bad day']),
    'vi': dict(none='ở đây không có ô', hill='ngọn đồi', box='số của ô', board=('ở mỗi chiếc đinh:', 'trái 9/10, phải 1/10'), one='mỗi dải một con xúc xắc', ten='mỗi dải mười con xúc xắc', cm='cm', heads='số mặt ngửa', truth='sự thật: 12,5', miss='bắt trượt',
               alone='từng người một', two='từng đôi', left='trong sổ', mixed='đã xáo',
               titles=['Bàn đinh có đinh cong và các cột của mười ba chiếc ô, dồn về ô 0, cùng ngọn đồi vẽ bằng đường đứt nét', 'Những dải giấy treo trên hai sợi dây theo thứ tự độ dài, với một đường cong trơn dọc các đầu dưới',
                       'Hai mươi tấm lưới nằm ngang xếp dưới nhau và sự thật là một đường dọc; tấm lưới thứ tư bắt trượt', 'Hai bãi 320 ô vuông nhỏ; ở bên phải các ô trắng đứng thành đôi', 'Hai hàng hai mươi vòng tròn, tô kín là ngày đắt hàng và để trống là ngày ế']),
}


def curve(x, mean, spread):
    return exp(-((x - mean) / spread) ** 2 / 2) / sqrt(2 * pi) / spread


def dashed(s, points, colour=ORANGE):
    s.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in points), stroke=colour, width=3, extra='stroke-dasharray="8 5"')


def bent(t, num):
    s = Sheet(700, 350)
    s.rect(24, 24, 210, 240, '#ead9b5', '#8f6d3f', 4, r=5)
    for row in range(12):
        for k in range(row + 1):
            x, y = 129 + 15 * (k - row / 2), 44 + 15.5 * row
            s.path(f'M{x - 4} {y + 5}q1 -7 9 -8', stroke='#a8741a', width=3)
    for k in range(14):
        s.line(31.5 + 15 * k, 236, 31.5 + 15 * k, 262, '#8f6d3f', 1.5)
    for k, words in enumerate(t['board']):
        s.text(129, 292 + 21 * k, words, size=15)
    X, Y = (lambda x: 372 + 42 * x), (lambda p: 286 - 540 * p)
    s.rect(X(-2.5), 40, X(-.5) - X(-2.5), 246, PALE)
    s.text(X(-2.5) + 2, 30, t['none'], at='start', size=14)
    for k, p in enumerate(boxes(12, .1)):
        if k < 7:
            s.rect(X(k - .5), Y(p), 42, 540 * p, BLUE, '#fff', 1.5, opacity=.75)
            s.text(X(k), 306, k, size=15)
    s.line(X(-2.5), 286, X(6.7), 286, INK, 2)
    dashed(s, [(X(x / 10), Y(curve(x / 10, 1.2, sqrt(1.08)))) for x in range(-25, 67)])
    dashed(s, [(545, 90), (585, 90)])
    s.text(593, 95, t['hill'], at='start')
    s.text(X(3), 334, t['box'], size=15)
    return s


def quantile(q):
    low, high = -6.0, 6.0
    for _ in range(50):
        mid = (low + high) / 2
        low, high = (mid, high) if below(mid) < q else (low, mid)
    return low


def strips(t, num):
    s = Sheet(700, 360)
    for x0, wide, step, unit, top, lengths, words in ((50, 214, 7, 34, 6, sorted([1, 2, 3, 4, 5, 6] * 5), t['one']), (330, 344, 11, 5.4, 50, morning(DICE), t['ten'])):
        for g in range(0, top + 1, 1 if top == 6 else 10):
            y = 64 + unit * g
            s.line(x0 - 4, y, x0 + wide, y, INK if g == 0 else PALE, 2.5 if g == 0 else 1.2)
            if g:
                s.text(x0 - 9, y + 5, g, at='end', size=14)
        s.text(x0 - 9, 69, t['cm'], at='end', size=14)
        for k, v in enumerate(lengths):
            x = x0 + 5 + step * k
            s.rect(x, 64, step - 2, unit * v, BLUE, opacity=.55)
            s.rect(x + step / 2 - 2.2, 57, 2.4, 13, '#8f6d3f')
        if top == 50:
            s.curve([(x0 + 4 + step * 30 * q / 200, 64 + unit * (35 + 5.4006 * quantile(q / 200))) for q in range(2, 199)], ORANGE, 3)
        s.text(x0 + wide / 2, 36, words, bold=True)
    return s


def nets(t, num):
    s = Sheet(700, 440)
    X = (lambda h: 70 + 22.4 * h)
    for h in range(COINS + 1):
        s.line(X(h), 40, X(h), 392, PALE, 1)
        if h % 5 == 0:
            s.text(X(h), 412, h, size=15)
    s.line(X(12.5), 34, X(12.5), 392, INK, 2.5)
    s.text(X(12.5), 25, t['truth'], bold=True)
    for k, h in enumerate(cups()):
        y, colour = 52 + 17.4 * k, BLUE if abs(h - 12.5) < HALF else ORANGE
        s.line(X(h - HALF), y, X(h + HALF), y, colour, 4)
        s.dot(X(h), y, colour, 5)
        s.text(56, y + 5, k + 1, at='end', size=14)
        if colour == ORANGE:
            s.text(X(h + HALF) + 8, y + 5, t['miss'], ORANGE, at='start', size=15, bold=True)
    s.text(X(12.5), 432, t['heads'], size=15)
    return s


def ferry(t, num):
    s = Sheet(700, 290)
    for x0, together, words in ((30, 1, t['alone']), (370, 2, t['two'])):
        s.text(x0 + 150, 26, words, bold=True)
        for k, come in enumerate(guests(together)):
            c, r = k % 20, k // 20
            x = x0 + 15 * c - (1.5 if together == 2 and c % 2 else 0)
            s.rect(x, 42 + 15 * r, 12, 11, BLUE if come else '#fff', BLUE if come else ORANGE, 1.5, r=2)
    return s


def book(t, num):
    s = Sheet(700, 130)
    for y, row, words in ((38, 0, t['left']), (92, 1, t['mixed'])):
        s.text(106, y + 5, words, at='end', bold=True)
        for k, good in enumerate(days()[row]):
            s.add(f'<circle cx="{134 + 28 * k}" cy="{y}" r="10.5" fill="{BLUE if good else "#fff"}" stroke="{BLUE if good else GREY}" stroke-width="2.5"/>')
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((bent, strips, nets, ferry, book), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
