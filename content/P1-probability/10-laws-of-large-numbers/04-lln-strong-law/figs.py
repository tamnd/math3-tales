"""The pictures of P1 10.4: a bell, a column and a row, two sums, sixteen products, five nights, and numbers as nights."""
import random
from itertools import accumulate
from math import log10

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BOOK, binary, nights, rings

GREEN = '#4f7d5a'
YELLOW = '#f2b705'

TEXT = {
    'en': dict(
        titles=['The share of heads in the first forty crossings, a band from 0.4 to 0.6, and a bell for the crossings 1, 3, 4, 5, 8 and 20',
                'Twelve rows of strokes that become rare to the right; crossing 100 is marked as a column and one night as a row',
                'Two rows of points: the sums of 1/n climb to nearly 5.9, the sums of 1/n squared stay below 1.65',
                'A table of the sixteen products of four steps a and b; eight of them are orange',
                'Five curves over ten thousand crossings that enter the outer band and then the inner band around one half',
                'The first 24 binary digits of 1/3, 1/4 and 1/7 as squares, with the share of ones they settle at',
                'Boxes from the ring to the strong law, with one condition above the boxes and one below'],
        share='share of heads', crossings='crossings', bell='bell', nights='night', column='column: the weak law', row='row: the strong law', s1='sum of 1/n', s2='sum of 1/n²', terms='terms',
        always='always 1', zero='mean 0', settle='settles at', digits='binary digits',
        road=[('A ring', 'the share is far off'), ('Fourth power', 'mean below 3n²'), ('A ring at n', 'at most 1875/n²'), ('Finite sum', 'there is a last ring'), ('All bells', 'each falls silent'), ('Strong law', 'near, and it stays')],
        c1='needs independence', c2='for every distance'),
    'vi': dict(
        titles=['Tỉ lệ ngửa trong bốn mươi chuyến đầu, dải từ 0,4 đến 0,6, và chuông ở các chuyến 1, 3, 4, 5, 8 và 20',
                'Mười hai hàng vạch thưa dần về bên phải; chuyến 100 được đánh dấu thành một cột, một đêm được đánh dấu thành một hàng',
                'Hai dãy điểm: tổng các 1/n leo tới gần 5,9, tổng các 1/n bình phương ở dưới 1,65',
                'Bảng mười sáu tích gồm bốn bước a và b; tám ô có màu cam',
                'Năm đường qua mười nghìn chuyến, đi vào dải ngoài rồi vào dải trong quanh một nửa',
                'Hai mươi tư chữ số nhị phân đầu tiên của 1/3, 1/4 và 1/7 vẽ thành ô vuông, kèm giá trị mà tỉ lệ chữ số 1 tiến tới',
                'Các ô đi từ tiếng chuông đến luật mạnh, một điều kiện ghi phía trên và một điều kiện ghi phía dưới'],
        share='tỉ lệ ngửa', crossings='số chuyến', bell='chuông', nights='đêm', column='cột: luật yếu', row='hàng: luật mạnh', s1='tổng các 1/n', s2='tổng các 1/n²', terms='số các số hạng',
        always='luôn bằng 1', zero='trung bình 0', settle='lặng dần về', digits='chữ số nhị phân',
        road=[('Tiếng chuông', 'tỉ lệ lệch xa'), ('Lũy thừa bốn', 'trung bình dưới 3n²'), ('Kêu ở chuyến n', 'nhiều nhất 1875/n²'), ('Tổng hữu hạn', 'có tiếng cuối cùng'), ('Mọi chuông', 'chiếc nào cũng im'), ('Luật mạnh', 'đã gần thì ở lại')],
        c1='cần độc lập', c2='với mọi khoảng cách'),
}


def label(n, num):
    comma = num(.5) == '0,5'
    return f'{n:,}'.replace(',', '\u202f' if comma else ',') if n >= 10_000 or not comma else str(n)


def bell(s, x, y, colour=YELLOW):
    s.path(f'M{x - 8} {y + 8}C{x - 5} {y + 3} {x - 6} {y - 8} {x} {y - 8}C{x + 6} {y - 8} {x + 5} {y + 3} {x + 8} {y + 8}Z', colour, INK, 1.2)
    s.dot(x, y + 10, INK, 2.2)


def start(t, num):
    s = Sheet(700, 340)
    x0, u, y0, v = 70, 15.2, 150, 230
    share = [h / n for n, h in enumerate(accumulate(BOOK[:40]), 1)]
    s.rect(x0, y0 - .1 * v, 40 * u + 8, .2 * v, BLUE, opacity=.15)
    for q in (0, .4, .5, .6, 1):
        s.line(x0, y0 - (q - .5) * v, x0 + 40 * u + 8, y0 - (q - .5) * v, GREY if q == .5 else PALE, 1.2)
        s.text(x0 - 10, y0 - (q - .5) * v + 5, num(q), at='end', size=14)
    pts = [(x0 + n * u, y0 - (q - .5) * v) for n, q in enumerate(share, 1)]
    s.curve(pts, BLUE, 1.8)
    r = set(rings(BOOK[:40]))
    for n, p in enumerate(pts, 1):
        s.dot(*p, ORANGE if n in r else BLUE, 4.5 if n in r else 3)
        if n in r:
            bell(s, p[0], 288)
    s.text(x0 - 10, 294, t['bell'], at='end', size=14)
    for n in (1, 5, 10, 20, 30, 40):
        s.text(x0 + n * u, 320, n, size=14)
    s.text(x0 + 35 * u, 336, t['crossings'], size=15)
    s.text(8, 20, t['share'], at='start', size=15)
    return s


def grid(t, num):
    s = Sheet(700, 380)
    x0, w, y0, h = 76, 596, 50, 22
    s.rect(x0 + w / 2 - 7, y0 - 14, 14, 12 * h + 20, YELLOW, opacity=.4)
    s.rect(x0 - 6, y0 + 6 * h - 10, w + 12, 20, GREEN, opacity=.25)
    for k, r in enumerate(nights(count=12, n=200)):
        y = y0 + k * h
        s.line(x0, y, x0 + w, y, PALE, 1)
        for n in r:
            s.line(x0 + w * n / 200, y - 7, x0 + w * n / 200, y + 7, ORANGE, 2)
        s.text(x0 - 14, y + 5, k + 1, at='end', size=14)
    s.text(x0 - 14, 20, t['nights'], at='end', size=15)
    s.text(x0 + w / 2, 22, t['column'], size=15, bold=True)
    s.text(x0 + w, y0 + 12 * h + 62, t['row'], at='end', size=15, bold=True)
    s.rect(x0 + w - 190, y0 + 12 * h + 49, 20, 16, GREEN, opacity=.35)
    for n in (1, 50, 100, 150, 200):
        s.text(x0 + w * n / 200, y0 + 12 * h + 22, n, size=14)
    s.text(x0 + w / 2, y0 + 12 * h + 46, t['crossings'])
    return s


def sums(t, num):
    s = Sheet(700, 310)
    x0, w, y0, v = 60, 520, 250, 36
    for j in range(7):
        s.line(x0, y0 - j * v, x0 + w, y0 - j * v, GREY if j == 0 else PALE, 1.2)
        s.text(x0 - 10, y0 - j * v + 5, j, at='end', size=14)
    for e, c, name in ((1, ORANGE, t['s1']), (2, BLUE, t['s2'])):
        a = list(accumulate(1 / n ** e for n in range(1, 201)))
        for n in (*range(1, 20), *range(20, 201, 4)):
            s.dot(x0 + w * n / 200, y0 - a[n - 1] * v, c, 2.6)
        s.text(x0 + w + 12, y0 - a[-1] * v + 5, name, at='start', size=15)
    for n in (1, 50, 100, 150, 200):
        s.text(x0 + w * n / 200, y0 + 22, n, size=14)
    s.text(x0 + w / 2, 302, t['terms'])
    return s


def sixteen(t, num):
    s = Sheet(700, 256)
    pairs = ('aa', 'ab', 'ba', 'bb')
    x0, y0, w, h = 60, 44, 84, 46
    for i, p in enumerate(pairs):
        s.text(x0 + w * (i + .5), y0 - 14, p, bold=True, size=17)
        s.text(x0 - 22, y0 + h * (i + .5) + 6, p, bold=True, size=17)
        for j, q in enumerate(pairs):
            word = p + q
            even = word.count('a') % 2 == 0
            s.rect(x0 + w * j, y0 + h * i, w - 5, h - 5, ORANGE if even else PALE, opacity=.75 if even else 1, r=4)
            s.text(x0 + w * j + (w - 5) / 2, y0 + h * i + 27, word, size=17)
    s.rect(450, 86, 30, 24, ORANGE, opacity=.75, r=4)
    s.text(492, 104, '8: ' + t['always'], at='start')
    s.rect(450, 146, 30, 24, PALE, r=4)
    s.text(492, 164, '8: ' + t['zero'], at='start')
    return s


def five(t, num):
    s = Sheet(700, 370)
    x0, w, y0, v = 70, 600, 168, 580
    def X(n):
        return x0 + w * (log10(n) - 1) / 3
    s.rect(x0, y0 - .1 * v, w, .2 * v, BLUE, opacity=.13)
    s.rect(x0, y0 - .01 * v, w, .02 * v, YELLOW, opacity=.9)
    for q in (.3, .4, .5, .6, .7):
        s.line(x0, y0 - (q - .5) * v, x0 + w, y0 - (q - .5) * v, PALE, 1.2)
        s.text(x0 - 10, y0 - (q - .5) * v + 5, num(q), at='end', size=14)
    r = random.Random(1713)
    pick = sorted({round(10 ** (1 + k / 90)) for k in range(271)})
    for c in (ORANGE, GREEN, '#8d3b2e', '#7a5aa8', INK):
        a = list(accumulate(r.getrandbits(1) for _ in range(10_000)))
        s.curve([(X(n), y0 - (a[n - 1] / n - .5) * v) for n in pick], c, 1.8)
    for n in (10, 100, 1000, 10_000):
        s.line(X(n), 306, X(n), 312, GREY, 1.2)
        s.text(X(n), 330, label(n, num), size=14)
    s.line(x0, 306, x0 + w, 306, GREY, 1.2)
    s.text(x0 + w / 2, 360, t['crossings'])
    s.text(8, 22, t['share'], at='start', size=15)
    return s


def digits(t, num):
    s = Sheet(700, 230)
    x0, u = 70, 21
    s.text(x0, 26, t['digits'], at='start', size=15)
    s.text(630, 26, t['settle'], size=15)
    for k, (p, q, limit) in enumerate(((1, 3, '1/2'), (1, 4, '0'), (1, 7, '1/3'))):
        y = 48 + 62 * k
        s.text(36, y + 25, f'{p}/{q}', bold=True, size=18)
        for j, d in enumerate(binary(p, q, 24)):
            s.rect(x0 + j * u, y + 8, u - 3, 24, ORANGE if d else PALE, r=2)
            s.text(x0 + j * u + (u - 3) / 2, y + 25, d, size=14)
        s.text(630, y + 26, limit, bold=True, size=18)
    return s


def road(t, num):
    s = Sheet(700, 266)
    s.road(t['road'], w=190, y=30)
    s.text(350, 20, t['c1'], size=14, italic=True)
    s.text(350, 252, t['c2'], size=14, italic=True)
    return s


def draw(lang, t, num):
    pictures = (start, grid, sums, sixteen, five, digits, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
