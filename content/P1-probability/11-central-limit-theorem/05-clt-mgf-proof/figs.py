"""Pictures of the tale "Why Always This One"."""
from math import cos, cosh, exp, log, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import MIRROR, WHEEL, law, one, passes

TEXT = {
    'en': dict(notice=('Two in, one out.', 'Unchanged?', 'Money back.'), start='start', after='{} turns', hill='the hill', passes='passes through the box', factor='factor', parts=['mean', 'width', 'lopsided', 'finer shape'],
               coin='coin', wheel='wheel', one='1 term', n='n = {}', turn='one turn', hundred='100 turns', mean='one turn of either wheel: mean 1, variance 2.4',
               road=[('A box with a crank', 'two in, one out'), ('The hill', 'comes out unchanged'), ('A list of luggage', 'mean, width, shape'), ('Only s²', 'has the factor 1'), ('The lopsided part', 'dies slowly'), ('Two wheels', 'one order')],
               titles=['A box with two funnels, a crank and a drawer, between Alice and Oliver', 'The law of the wheel after 0 to 4 passes, and the hill that stays', 'Four curves: the mean part grows, the width stays, two parts die out',
                       'Curves for the coin and for the wheel that tend to the same dashed curve', 'The two wheels and their laws for one turn and for a hundred turns', 'The road of this tale']),
    'vi': dict(notice=('Vào hai, ra một.', 'Y nguyên?', 'Trả lại tiền.'), start='lúc đầu', after='{} lượt quay', hill='ngọn đồi', passes='số lần qua hộp', factor='hệ số', parts=['trung bình', 'độ rộng', 'độ xiên', 'nét nhỏ hơn'],
               coin='đồng xu', wheel='vòng quay', one='1 số hạng', n='n = {}', turn='một lượt quay', hundred='100 lượt quay', mean='một lượt của mỗi vòng quay: trung bình 1, phương sai 2,4',
               road=[('Hộp có tay quay', 'vào hai, ra một'), ('Ngọn đồi', 'đi ra y nguyên'), ('Bản kê hành lý', 'trung bình, rộng, dáng'), ('Chỉ riêng s²', 'có hệ số 1'), ('Phần xiên', 'tắt chậm'), ('Hai vòng quay', 'một đơn hàng')],
               titles=['Chiếc hộp có hai phễu, tay quay và ngăn kéo, đứng giữa Alice và Oliver', 'Phân phối của vòng quay sau 0 đến 4 lần qua hộp, và ngọn đồi giữ nguyên', 'Bốn đường: phần trung bình lớn lên, độ rộng giữ nguyên, hai phần kia tắt dần',
                       'Các đường của đồng xu và của vòng quay tiến tới cùng một đường đứt nét', 'Hai vòng quay cùng phân phối của một lượt quay và của một trăm lượt quay', 'Con đường của câu chuyện này']),
}


def curve(x):
    return exp(-x * x / 2) / sqrt(2 * pi)


def hill(s, x, y, w, h, colour=ORANGE, fill=True):
    """A hill over the interval of three spreads, w wide and h high, with its foot at (x, y)."""
    pts = [(x + w * i / 60, y - h * curve(-3 + i / 10) / curve(0)) for i in range(61)]
    if fill:
        s.poly([(x, y)] + pts + [(x + w, y)], colour, opacity=.25)
    s.curve(pts, colour, 2.5)


def box(t, num):
    s = Sheet(700, 330)
    s.rect(20, 298, 660, 6, '#cbbf9f')
    s.rect(240, 128, 230, 170, '#c9a26b', INK, 2.5, r=8)
    for x in (292, 418):
        s.poly([(x - 34, 92), (x + 34, 92), (x + 10, 128), (x - 10, 128)], '#8f6d3f', INK, 2)
    s.rect(262, 142, 186, 78, '#fffdf4', INK, r=3)
    for k, words in enumerate(t['notice']):
        s.text(355, 162 + 23 * k, words, size=16, bold=k == 2)
    s.rect(290, 236, 130, 46, '#b08a5b', INK, 2, r=3)
    s.dot(355, 259, INK, 5)
    s.path('M470 190h34v-46', stroke=INK, width=5)
    s.dot(504, 140, ORANGE, 9)
    for x in (258, 384):
        s.rect(x, 26, 68, 46, '#fff', GREY, 1.5, r=4)
        s.line(x + 8, 66, x + 60, 66, INK, 1.5)
        for u in (20, 42):
            s.rect(x + u, 40, 6, 26, BLUE)
        s.arrow(x + 34, 72, x + 34, 90, INK, 2, head=7)
    s.add(kit.person('alice', 130, 298, 1), kit.person('oliver', 592, 298, 1, -1))
    return s


def drawer(t, num):
    s = Sheet(700, 390)
    for k in range(5):
        x0, y0, u, v = 70 + k * 140, 214, 17, 195
        s.line(x0 - 58, y0, x0 + 66, y0, INK, 1.5)
        gap = 1 / (1.5492 * sqrt(2 ** k))
        w = max(gap * u - .8, 1.6)
        for x, p in passes(WHEEL, k):
            if x < 3.7:
                s.rect(x0 + x * u - w / 2, y0 - p / gap * v, w, p / gap * v, BLUE, opacity=.75)
        s.curve([(x0 + (i / 10 - 3) * u, y0 - curve(i / 10 - 3) * v) for i in range(67)], ORANGE, 1.8)
        s.text(x0, y0 + 24, t['after'].format(2 ** k) if k else t['start'], size=15)
        hill(s, x0 - 51, 346, 102, 78)
        s.line(x0 - 58, 346, x0 + 66, 346, INK, 1.5)
        if k < 4:
            s.arrow(x0 + 54, 262, x0 + 88, 262, GREY, 2, head=8)
    s.text(350, 376, t['hill'], ORANGE, bold=True)
    return s


def parts(t, num):
    s = Sheet(700, 350)
    X, Y = (lambda k: 90 + 78 * k), (lambda f: 290 - 82 * f)
    for f in (0, 1, 2, 3):
        s.line(X(0), Y(f), X(6), Y(f), INK if f == 0 else PALE, 2 if f == 0 else 1)
        s.text(X(0) - 12, Y(f) + 5, f, at='end', size=15)
    for k in range(7):
        s.line(X(k), Y(0), X(k), Y(0) + 6, INK, 1.5)
        s.text(X(k), Y(0) + 23, k, size=15)
    s.text(X(3), Y(0) + 48, t['passes'], size=15)
    s.text(20, 24, t['factor'], at='start', size=15)
    for power, colour, stop, words in ((1, GREY, 3.3, t['parts'][0]), (2, ORANGE, 6, t['parts'][1]), (3, BLUE, 6, t['parts'][2]), (4, INK, 6, t['parts'][3])):
        f = lambda k, p=power: 2 ** (k * (1 - p / 2))
        s.curve([(X(stop * i / 60), Y(f(stop * i / 60))) for i in range(61)], colour, 2.5)
        for k in range(int(stop) + 1):
            s.dot(X(k), Y(f(k)), colour, 5)
        y = {1: 6, 2: 5, 3: -5, 4: 14}[power]
        s.text(X(stop) + 12, Y(f(stop)) + y, words, colour, at='start', bold=True)
    return s


def slow(t, num):
    s = Sheet(700, 350)
    for side, (words, f, ns) in enumerate(((t['coin'], cosh, (1, 4, 16)), (t['wheel'], lambda u: one(WHEEL, u), (1, 16, 100)))):
        x0 = 54 + side * 350
        X, Y = (lambda x, x0=x0: x0 + 190 * x), (lambda y: 300 - 255 * y)
        s.line(X(0), Y(0), X(1.25), Y(0), INK, 2)
        s.line(X(0), Y(0), X(0), Y(1.02), INK, 2)
        for k in (0, .5, 1):
            s.text(X(k), Y(0) + 22, num(k), size=15)
            s.text(X(0) - 10, Y(k) + 5, num(k), at='end', size=15)
        s.text(X(1.25) + 12, Y(0) + 5, 't', italic=True)
        s.text(X(.08), 50, words, at='start', bold=True, size=17)
        for n, colour in zip(ns, (GREY, BLUE, ORANGE), strict=True):
            pts = [(X(.03 * i), Y(n * log(f(.03 * i / sqrt(n))))) for i in range(41)]
            s.curve(pts, colour, 2.5)
            s.text(X(1.2) + 8, pts[-1][1] + ({1: 9, 4: 10, 16: 0}[n] if side == 0 else {1: 5, 16: 3, 100: 7}[n]), t['n'].format(n), colour, at='start', bold=True, size=15)
        s.path('M' + 'L'.join(f'{X(.03 * i):.1f} {Y((.03 * i) ** 2 / 2):.1f}' for i in range(41)), stroke=INK, width=2.5, extra='stroke-dasharray="7 5"')
    return s


def wheels(t, num):
    s = Sheet(700, 410)
    for side, fields in enumerate((WHEEL, MIRROR)):
        cx, x0, y0 = 90 + side * 350, 184 + side * 350, 140
        for k, x in enumerate(fields):
            a, b = (2 * pi * (k + d) / 5 - pi / 2 for d in (0, 1))
            s.path(f'M{cx} 88L{cx + 58 * cos(a):.1f} {88 + 58 * sin(a):.1f}A58 58 0 0 1 {cx + 58 * cos(b):.1f} {88 + 58 * sin(b):.1f}Z', fill={0: SAND, 1: '#f3d3ae'}.get(x, BLUE if x in (4, 2) else ORANGE), stroke=INK, width=1.5, opacity=.75)
            m = (a + b) / 2
            s.text(cx + 38 * cos(m), 94 + 38 * sin(m), num(x), bold=True)
        s.line(x0 - 16, y0, x0 + 142, y0, INK, 1.5)
        for x in range(-2, 5):
            p = fields.count(x) / 5
            u = x0 + (x + 2) * 21
            s.rect(u - 7, y0 - p * 150, 14, p * 150, BLUE, r=1, opacity=.75)
            s.text(u, y0 + 20, num(x), size=14)
        s.text(x0 + 84, 26, t['turn'], size=15)
        rows, X, Y = law(fields, 100), (lambda x, side=side: 180 + side * 350 + (x - 100) * 2.6), (lambda p: 354 - p * 4600)
        s.line(X(48), 354, X(156), 354, INK, 1.5)
        for a, p in rows.items():
            if 50 <= a <= 154:
                s.rect(X(a) - 1, Y(p), 2, 354 - Y(p), BLUE, opacity=.75)
        s.curve([(X(a), Y(curve((a - 100) / sqrt(240)) / sqrt(240))) for a in range(50, 155)], ORANGE, 2.5)
        for a in (69, 100, 131):
            s.line(X(a), 354, X(a), 360, INK, 1.5)
            s.text(X(a), 376, a, size=15)
        s.text(X(136), 262, t['hundred'], size=15)
    s.text(350, 400, t['mean'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (box, drawer, parts, slow, wheels, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
