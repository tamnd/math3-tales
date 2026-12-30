"""The six pictures of N1 4.6, drawn from the slips in sums.py."""
from itertools import pairwise
from math import log, pi

from sheet import BLUE, INK, ORANGE, PALE, Sheet, both
from sums import alice, oliver, ordered, totals

TEXT = {
    'en': dict(
        alice='Alice', oliver='Oliver', used='number of slips used', total='total, coins', charge='charge', refund='refund', out='charges', back='refunds',
        gate='the bill of the gate, slips 1/n', square='the bill with squares, slips 1/n²', each='slips in each purse', coins='coins', goal='the order: 2',
        road=[('A bill', 'with plus and minus'), ('Drop the signs', 'and add the sizes'), ('Is there a limit?', 'two purses with a brim'),
              ('Yes: absolute', 'any order, one total'), ('No: conditional', 'the order makes the total'), ('Any number C', 'climb above, fall below')],
        titles=['Two rows of nine slips. Alice: 1, -1/2, 1/3, -1/4 and so on. Oliver: 1, -1/2, -1/4, 1/3, -1/6, -1/8 and so on',
                'Two rows of dots. One comes to rest at about 0.693, the other at about 0.347',
                'Bars for 10, 1000 and 100000 slips. The bars on the left grow, the bars on the right stay as they are',
                'Two rows of dots which both come to rest at about 0.822',
                'A line that climbs in small steps to a little above 2, falls by one step and climbs again',
                'Six boxes with arrows: a bill, drop the signs, is there a limit, absolute, conditional, any number C']),
    'vi': dict(
        alice='Alice', oliver='Oliver', used='số phiếu đã dùng', total='tổng, đồng', charge='phiếu thu', refund='phiếu hoàn', out='túi thu', back='túi hoàn',
        gate='hóa đơn cánh cổng, tờ thứ n là 1/n', square='hóa đơn bình phương, tờ thứ n là 1/n²', each='số phiếu trong mỗi túi', coins='đồng', goal='tổng được đặt: 2',
        road=[('Một hóa đơn', 'có cả cộng và trừ'), ('Bỏ hết dấu', 'rồi cộng các độ lớn'), ('Có giới hạn không?', 'hai túi có mức đầy'),
              ('Có: tuyệt đối', 'thứ tự nào cũng một tổng'), ('Không: bán hội tụ', 'thứ tự làm nên tổng'), ('Số C bất kỳ', 'leo cho vượt, tụt xuống dưới')],
        titles=['Hai dãy chín tờ phiếu. Alice: 1, -1/2, 1/3, -1/4 và tiếp tục. Oliver: 1, -1/2, -1/4, 1/3, -1/6, -1/8 và tiếp tục',
                'Hai dãy chấm. Một dãy dừng ở khoảng 0,693, dãy kia ở khoảng 0,347',
                'Các cột cho 10, 1000 và 100000 phiếu. Cột bên trái lớn dần, cột bên phải giữ nguyên',
                'Hai dãy chấm cùng dừng ở khoảng 0,822',
                'Một đường leo từng bước nhỏ tới hơn 2 một chút, tụt một bước rồi lại leo',
                'Sáu ô nối bằng mũi tên: một hóa đơn, bỏ hết dấu, có giới hạn không, tuyệt đối, bán hội tụ, số C bất kỳ']),
}


def rows(t, num):
    s = Sheet(700, 236)
    for y, name, slips in ((40, t['alice'], alice(9)), (124, t['oliver'], oliver(9))):
        s.text(20, y + 32, name, at='start', size=16, bold=True)
        for i, v in enumerate(slips):
            x = 92 + i * 64
            colour = ORANGE if v > 0 else BLUE
            s.rect(x, y, 56, 52, colour, colour, r=4, opacity=.18)
            s.rect(x, y, 56, 52, 'none', colour, 1.8, r=4)
            size = '1' if abs(v) == 1 else f'1/{abs(v).denominator}'
            s.text(x + 28, y + 32, ('+' if v > 0 else '−') + size, colour, size=16, bold=True)
        s.text(672, y + 32, '...', size=18)
    s.rect(92, 200, 18, 18, ORANGE, ORANGE, opacity=.4)
    s.text(118, 214, t['charge'], at='start', size=15)
    s.rect(270, 200, 18, 18, BLUE, BLUE, opacity=.4)
    s.text(296, 214, t['refund'], at='start', size=15)
    return s


def dots(t, num, slips, rests, marks, low, high, names):
    s = Sheet(700, 340)
    x0, y0, w = 90, 280, 17.5
    h = 230 / (high - low)
    y = lambda v: y0 - (v - low) * h
    for v in marks:
        s.line(x0, y(v), x0 + 550, y(v), PALE, 1)
        s.text(x0 - 10, y(v) + 5, num(v), at='end', size=14)
    s.line(x0, y0, x0 + 550, y0, INK, 1.5)
    s.line(x0, y0, x0, 40, INK, 1.5)
    for r in rests:
        s.line(x0, y(r), x0 + 550, y(r), INK, 1.5, '7 5')
        s.text(x0 + 556, y(r) + 5, num(r, 3), at='start', size=14, bold=True)
    for row, colour in zip(slips, (ORANGE, BLUE), strict=True):
        pts = [(x0 + n * w, y(float(v))) for n, v in enumerate(totals(row), 1)]
        for a, b in pairwise(pts):
            s.line(*a, *b, colour, 1.2)
        for p in pts:
            s.dot(*p, colour, 4)
    for x, v, name, colour in names:
        s.text(x0 + x * w, y(v), name, colour, 'start', 16, True)
    for n in (1, 5, 10, 15, 20, 25, 30):
        s.text(x0 + n * w, y0 + 20, n, size=14)
    s.text(x0 + 275, y0 + 46, t['used'], size=15)
    s.text(20, 24, t['total'], at='start', size=15)
    return s


def both_ways(t, num):
    return dots(t, num, (alice(30), oliver(30)), (log(2), log(2) / 2), (.2, .4, .6, .8, 1), .1, 1.03,
                ((5.6, .83, t['alice'], ORANGE), (7.6, .19, t['oliver'], BLUE)))


def squares(t, num):
    sq = lambda slips: [v * abs(v) for v in slips]
    return dots(t, num, (sq(alice(30)), sq(oliver(30))), (pi ** 2 / 12,), (.7, .8, .9, 1), .66, 1.02,
                ((3.6, .895, t['alice'], ORANGE), (4.2, .715, t['oliver'], BLUE)))


def purses(t, num):
    s = Sheet(700, 340)
    for x0, power, name, h in ((56, 1, t['gate'], 30), (386, 2, t['square'], 30)):
        y0 = 260
        for v in (0, 2, 4, 6):
            s.line(x0, y0 - v * h, x0 + 280, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
            s.text(x0 - 8, y0 - v * h + 5, v, at='end', size=14)
        for i, n in enumerate((10, 1000, 100000)):
            up = sum(1 / k ** power for k in range(1, 2 * n, 2))
            down = sum(1 / k ** power for k in range(2, 2 * n + 1, 2))
            x = x0 + 14 + i * 90
            for dx, v, colour in ((0, up, ORANGE), (38, down, BLUE)):
                s.rect(x + dx, y0 - v * h, 34, v * h, colour, colour, opacity=.6)
                s.text(x + dx + 17, y0 - v * h - 6, num(v, 2), colour, size=14, bold=True)
            s.text(x + 36, y0 + 20, n, size=14)
        s.text(x0 + 140, y0 + 42, t['each'], size=14)
        s.text(x0 - 24, 24, name, at='start', size=15, bold=True)
    s.rect(200, 316, 16, 16, ORANGE, ORANGE, opacity=.6)
    s.text(224, 329, t['out'], at='start', size=15)
    s.rect(380, 316, 16, 16, BLUE, BLUE, opacity=.6)
    s.text(404, 329, t['back'], at='start', size=15)
    s.text(32, 50, t['coins'], at='start', size=14)
    s.text(362, 50, t['coins'], at='start', size=14)
    return s


def order(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 70, 270, 9.4, 100
    y = lambda v: y0 - v * h
    for v in (.5, 1, 1.5):
        s.line(x0, y(v), x0 + 600, y(v), PALE, 1)
    for v in (0, .5, 1, 1.5, 2):
        s.text(x0 - 10, y(v) + 5, num(v), at='end', size=14)
    s.line(x0, y0, x0 + 600, y0, INK, 1.5)
    s.line(x0, y0, x0, 44, INK, 1.5)
    s.line(x0, y(2), x0 + 600, y(2), INK, 1.5, '7 5')
    s.text(x0 + 430, y(2) - 14, t['goal'], size=15, bold=True)
    old = (x0, y0)
    for n, (slip, total) in enumerate(ordered(2, 62), 1):
        p = (x0 + n * w, y(total))
        s.line(*old, *p, ORANGE if slip > 0 else BLUE, 2.4)
        old = p
    for x, v, name, colour in ((9.8, 1.42, '−1/2', BLUE), (23, 1.62, '−1/4', BLUE), (38, 1.70, '−1/6', BLUE), (52, 1.74, '−1/8', BLUE)):
        s.text(x0 + x * w, y(v) + 6, name, colour, size=15, bold=True)
    s.text(x0 + 3.4 * w, y(1.35), '+', ORANGE, 'start', 20, True)
    for n in (1, 10, 20, 30, 40, 50, 60):
        s.text(x0 + n * w, y0 + 20, n, size=14)
    s.text(x0 + 300, y0 + 46, t['used'], size=15)
    s.text(20, 28, t['total'], at='start', size=15)
    return s


def map_(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((rows, both_ways, purses, squares, order, map_)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
