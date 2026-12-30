"""The ten pictures of T1 5.6: page 12, the stamps by rows and columns, the stacks, the fold, 482 stamps, the calm mean, equal areas, the steps, pairs of strangers, the road."""
from math import log

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import TAU, coprime

GREEN = '#2f8462'
PURPLE = '#7b3fa0'
TEXT = {
    'en': dict(
        page='page 12', box='500 stamps', divisor='divisor', pages='page', row='sum', col='column: the divisor d', high='height e', product='d · e = 10',
        stacks='3 stacks: 18', rows='3 rows: 18', corner='corner: 9', ten='10 stacks: 291', tenrows='10 rows: 291', hundred='corner: 100', sum='2 · 291 − 100 = 482',
        bars='divisors of n', mean='average up to n', logn='log n', area='area', place='place t', height='height 1/t', under='under the curve', over='over the curve',
        a='n', b='k', road=[('One box of ink', 'enough for 100 pages?'), ('Ask the divisors', '10 + 5 + 3 + 2 + 2 + 5'), ('Fold the sheet', '2 · 291 − 100 = 482'), ('An average page', '4.82 stamps'),
                            ('Area under 1/t', 'log x, wrong by less than 1'), ('Pairs of strangers', '979 of 1600')],
        titles=['Page 12 with six stamps, and a box of ink with an octopus on the lid', 'A table of ten pages and ten divisors with a stamp at each multiple', 'Ten stacks of stamps under a hyperbola, each stamp with its page number',
                'The ten stacks with the fold, three stacks, three rows and the corner square', 'The 482 stamps for a hundred pages with ten stacks and ten rows', 'Bars for the number of divisors up to 100, with the average and the logarithm',
                'Three pieces of equal area under the curve 1/t', 'The steps 1/n below the curve, and moved by one above it', 'The 979 pairs of strangers in a square of side 40', 'The steps of the tale']),
    'vi': dict(
        page='trang 12', box='500 con dấu', divisor='ước', pages='trang', row='tổng', col='cột: ước d', high='độ cao e', product='d · e = 10',
        stacks='3 chồng: 18', rows='3 hàng: 18', corner='góc: 9', ten='10 chồng: 291', tenrows='10 hàng: 291', hundred='góc: 100', sum='2 · 291 − 100 = 482',
        bars='số ước của n', mean='trung bình đến n', logn='log n', area='diện tích', place='vị trí t', height='độ cao 1/t', under='dưới đường cong', over='che đường cong',
        a='n', b='k', road=[('Một hộp mực', 'đủ cho 100 trang không?'), ('Hỏi các ước', '10 + 5 + 3 + 2 + 2 + 5'), ('Gập đôi tờ giấy', '2 · 291 − 100 = 482'), ('Trang trung bình', '4,82 con dấu'),
                            ('Diện tích dưới 1/t', 'log x, lệch chưa đến 1'), ('Các cặp số lạ nhau', '979 trong 1600')],
        titles=['Trang 12 với sáu con dấu, và hộp mực có hình bạch tuộc trên nắp', 'Bảng mười trang và mười ước, mỗi bội một con dấu', 'Mười chồng con dấu dưới đường hyperbol, trên mỗi con dấu có số trang',
                'Mười chồng cùng nếp gập, ba chồng, ba hàng và ô vuông ở góc', 'Cả 482 con dấu của một trăm trang với mười chồng và mười hàng', 'Các cột ghi số ước đến 100, cùng số trung bình và lôgarit',
                'Ba mảnh cùng diện tích dưới đường cong 1/t', 'Các bậc 1/n nằm dưới đường cong, và khi dời một ô thì che đường cong', 'Các cặp số nguyên tố cùng nhau trong ô vuông cạnh 40', 'Các chặng của câu chuyện']),
}


def stamp(s, x, y, v, r=15):
    s.dot(x, y, {1: BLUE, -1: ORANGE, 0: '#a8a8a8'}[v], r)
    if v:
        s.line(x - r * .5, y, x + r * .5, y, '#fff', r / 5)
    if v == 1:
        s.line(x, y - r * .5, x, y + r * .5, '#fff', r / 5)


def box(t, num):
    s = Sheet(700, 270)
    s.rect(0, 222, 700, 48, '#c99a68')
    s.path('M60 34q150 -26 290 0v184q-140 -22 -290 0z', '#fffaf0', INK, 2)
    s.text(205, 58, t['page'], GREY, size=15)
    for i, (d, v) in enumerate(((1, 1), (2, -1), (3, -1), (4, 0), (6, 1), (12, 0))):
        x, y = 115 + 90 * (i % 3), 94 + 66 * (i // 3)
        stamp(s, x, y, v, 19)
        s.text(x, y + 38, d, bold=True, size=15)
    s.rect(420, 124, 210, 104, '#e9e2f0', INK, 2, r=5)
    s.rect(410, 100, 230, 30, PURPLE, INK, 2, r=5)
    s.text(525, 121, t['box'], '#fff', bold=True)
    s.path('M500 184q0 -34 25 -34t25 34z', PURPLE, INK, 1.5)
    for k in range(6):
        x = 494 + 12.4 * k
        s.path(f'M{x} 184q{-8 + 3.2 * k} 14 {-4 + 1.6 * k} 24', stroke=PURPLE, width=5)
    for x in (516, 534):
        s.dot(x, 170, '#fff', 4.5)
        s.dot(x, 170, INK, 2)
    s.path('M516 178q9 5 18 0', stroke='#fff', width=1.8)
    return s


def table(t, num):
    s = Sheet(700, 372)
    x0, y0, a = 200, 54, 28
    s.text(x0 + 5 * a, 20, t['divisor'], bold=True, size=15)
    s.text(x0 - 40, y0 - 9, t['pages'], bold=True, size=15)
    s.text(x0 + 10.9 * a, y0 - 9, t['row'], bold=True, size=15)
    for i in range(1, 11):
        s.text(x0 + (i - .5) * a, y0 - 9, i, GREY, size=15)
        s.text(x0 - 14, y0 + i * a - 9, i, GREY, 'end', 15)
        s.text(x0 + 10.9 * a, y0 + i * a - 9, TAU[i], bold=True, size=15)
        s.text(x0 + (i - .5) * a, y0 + 10 * a + 22, 10 // i, bold=True, size=15)
        for d in range(1, 11):
            s.rect(x0 + (d - 1) * a, y0 + (i - 1) * a, a, a, '#fff', '#d9d4c8', 1)
            if i % d == 0:
                s.dot(x0 + (d - .5) * a, y0 + (i - .5) * a, PURPLE, 9)
    s.text(x0 - 14, y0 + 10 * a + 22, t['row'], bold=True, at='end', size=15)
    s.text(x0 + 10.9 * a, y0 + 10 * a + 22, 27, PURPLE, bold=True, size=19)
    return s


def stacks(s, x0, y0, a, paint, labels=True):
    for d in range(1, 11):
        s.text(x0 + (d - .5) * a, y0 + 19, d, GREY, size=14)
        s.text(x0 - 10, y0 - (d - .5) * a + 5, d, GREY, 'end', 14)
        for e in range(1, 10 // d + 1):
            s.rect(x0 + (d - 1) * a + 1, y0 - e * a + 1, a - 2, a - 2, paint(d, e), INK, .8, r=5)
            if labels:
                s.text(x0 + (d - .5) * a, y0 - (e - .5) * a + 5, d * e, '#fff', size=14, bold=True)


def hyperbola(t, num):
    s = Sheet(700, 372)
    x0, y0, a = 190, 316, 29
    stacks(s, x0, y0, a, lambda d, e: PURPLE)
    s.curve([(x0 + a * u / 20, y0 - a * 200 / u) for u in range(20, 216, 4)], ORANGE, 2.5)
    s.text(x0 + 5 * a, y0 + 44, t['col'], size=15, bold=True)
    s.text(x0 - 36, y0 - 5 * a, t['high'], size=15, bold=True, at='end')
    s.text(x0 + 5.2 * a, y0 - 4.6 * a, t['product'], '#a85a00', 'start', 16, True)
    return s


def fold(t, num):
    s = Sheet(700, 356)
    x0, y0, a = 190, 316, 29
    stacks(s, x0, y0, a, lambda d, e: INK if d < 4 and e < 4 else BLUE if d < 4 else ORANGE)
    s.line(x0 + 3 * a, y0 - 3 * a, x0 + 8.6 * a, y0 - 8.6 * a, GREY, 2, '7 5')
    s.text(x0 + 3.6 * a, y0 - 8.9 * a, t['stacks'], '#1f4f8f', 'start', 16, True)
    s.text(x0 + 6.7 * a, y0 - 2.2 * a, t['rows'], '#a85a00', 'start', 16, True)
    s.text(x0 + 6.7 * a, y0 - 4.2 * a, t['corner'], INK, 'start', 16, True)
    s.text(x0 + 10.6 * a, y0 - 6.4 * a, '2 · 18 − 9 = 27', INK, 'start', 17, True)
    return s


def big(t, num):
    s = Sheet(700, 372)
    x0, y0, a = 170, 352, 3.4
    for d in range(1, 101):
        for e in range(1, 100 // d + 1):
            s.rect(round(x0 + (d - 1) * a, 1), round(y0 - e * a, 1), 2.6, 2.6, INK if d < 11 and e < 11 else BLUE if d < 11 else ORANGE)
    s.line(x0 + 11 * a, y0 - 11 * a, x0 + 70 * a, y0 - 70 * a, GREY, 1.8, '7 5')
    s.text(x0 + 16 * a, y0 - 90 * a, t['ten'], '#1f4f8f', 'start', 16, True)
    s.text(x0 + 62 * a, y0 - 7 * a, t['tenrows'], '#a85a00', 'start', 16, True)
    s.text(x0 + 24 * a, y0 - 16 * a, t['hundred'], INK, 'start', 16, True)
    s.text(x0 + 72 * a, y0 - 44 * a, t['sum'], INK, 'start', 18, True)
    return s


def calm(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 60, 282, 5.9, 20
    for k in range(0, 13, 2):
        s.line(x0, y0 - k * h, x0 + 100 * w, y0 - k * h, '#e6e1d5', 1)
        s.text(x0 - 8, y0 - k * h + 5, k, GREY, 'end', 14)
    for n in range(1, 101):
        s.rect(round(x0 + (n - 1) * w + .7, 1), y0 - TAU[n] * h, w - 1.4, TAU[n] * h, '#cbb8dc')
    for n in range(0, 101, 10):
        s.text(x0 + (n - .5) * w if n else x0 + w / 2, y0 + 18, n or 1, GREY, size=14)
    s.curve([(x0 + (n - .5) * w, y0 - log(n) * h) for n in range(1, 101)], ORANGE, 2.2)
    s.curve([(x0 + (n - .5) * w, y0 - sum(TAU[1:n + 1]) / n * h) for n in range(1, 101)], INK, 3)
    s.rect(120, 304, 14, 14, '#cbb8dc')
    s.text(140, 316, t['bars'], at='start', size=15)
    s.line(290, 311, 316, 311, INK, 3.4)
    s.text(322, 316, t['mean'], at='start', size=15)
    s.line(500, 311, 526, 311, ORANGE, 2.4)
    s.text(532, 316, t['logn'], at='start', size=15)
    return s


def under(s, x0, y0, w, h, start, stop, colour, opacity):
    points = [(x0 + (start + (stop - start) * i / 30) * w, y0 - h / (start + (stop - start) * i / 30)) for i in range(31)]
    s.poly([(x0 + start * w, y0), *points, (x0 + stop * w, y0)], colour, colour, 1.5, opacity)


def areas(t, num):
    s = Sheet(700, 290)
    x0, y0, w, h = 20, 240, 76, 200
    for a, b, c in ((1, 2, BLUE), (2, 4, ORANGE), (4, 8, GREEN)):
        under(s, x0, y0, w, h, a, b, c, .35)
        s.text(x0 + (a * b) ** .5 * w if a < 4 else x0 + 5.8 * w, y0 - 14, num(.69), bold=True, size=16)
    s.line(x0, y0, x0 + 8.6 * w, y0, INK, 1.5)
    s.curve([(x0 + k / 20 * w, y0 - h * 20 / k) for k in range(18, 171)], INK, 2.6)
    for k in range(1, 9):
        s.line(x0 + k * w, y0, x0 + k * w, y0 + 5, INK, 1.2)
        s.text(x0 + k * w, y0 + 22, k, GREY, size=15)
    s.text(x0 + 8.5 * w, y0 + 44, t['place'], size=15, at='end')
    s.text(x0 + 2.4 * w, y0 - .62 * h, t['height'], size=15, at='start')
    return s


def steps(t, num):
    s = Sheet(700, 268)
    w, h, y0 = 44, 170, 206
    for side, x0 in ((0, 10), (1, 352)):
        for n in range(1, 7):
            x = x0 + (n - 1 + side) * w
            s.rect(x, y0 - h / n, w, h / n, BLUE if side or n > 1 else ORANGE, INK, 1.2, opacity=.35)
            s.text(x + w / 2, y0 - 8, '1' if n == 1 else f'1/{n}', size=14, bold=True)
        s.curve([(x0 + k / 20 * w, y0 - h * 20 / k) for k in range(18, 141)], INK, 2.8)
        s.line(x0, y0, x0 + 7.2 * w, y0, INK, 1.5)
        for k in range(8):
            s.text(x0 + k * w, y0 + 20, k, GREY, size=14)
        s.text(x0 + 3.6 * w, y0 + 48, t['over' if side else 'under'], bold=True, size=16)
    return s


def pairs(t, num):
    s = Sheet(700, 396)
    x0, y0, a = 176, 364, 8.6
    s.rect(x0, y0 - 40 * a, 40 * a, 40 * a, '#fffaf0', GREY, 1)
    for x, y in coprime(40):
        s.rect(round(x0 + (x - 1) * a + 1.3, 1), round(y0 - y * a + 1.3, 1), 6, 6, BLUE if y <= x else ORANGE)
    s.line(x0, y0, x0 + 40 * a, y0 - 40 * a, INK, 1.2)
    for k in (1, 10, 20, 30, 40):
        s.text(x0 + (k - .5) * a, y0 + 18, k, GREY, size=14)
        s.text(x0 - 8, y0 - (k - .5) * a + 5, k, GREY, 'end', 14)
    s.text(x0 + 20 * a + 40, y0 + 22, t['a'], bold=True, size=16)
    s.text(x0 - 34, y0 - 20 * a - 26, t['b'], bold=True, size=16)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((box, table, hyperbola, fold, big, calm, areas, steps, pairs, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
