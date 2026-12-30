"""The six pictures of N1 4.6, drawn from the slips in sums.py."""
from itertools import pairwise
from math import log, pi

from sheet import BLUE, INK, ORANGE, PALE, SAND, Sheet, both
from sums import alice, oliver, ordered, totals

TEXT = {
    'en': dict(
        alice='Alice', oliver='Oliver', used='number of slips used', total='total, coins', charge='charge', refund='refund', out='charges', back='refunds',
        gate='the bill of the gate, slips 1/n', square='the bill with squares, slips 1/n²', each='slips in each purse', coins='coins', goal='the order: 2',
        road=[('A bill', 'with plus and minus'), ('Drop the signs', 'and add the sizes'), ('Do the sizes converge?', 'has each purse a brim?'),
              ('Any number C', 'climb above, fall below'), ('No: conditional', 'the order makes the sum'), ('Yes: absolute', 'any order, one sum')],
        titles=['Two rows of nine slips. Alice: 1, -1/2, 1/3, -1/4 and so on. Oliver: 1, -1/2, -1/4, 1/3, -1/6, -1/8 and so on',
                'Two rows of dots. One comes to rest at about 0.693, the other at about 0.347',
                'Bars for 10, 1000 and 100 000 slips. The bars on the left grow, the bars on the right stay as they are',
                'Two rows of dots which both come to rest at about 0.822',
                'A line that climbs in small steps to a little above 2, falls by one step and climbs again',
                'A bill with plus and minus, then the bill of the sizes, then a question. If the sizes converge, each order gives the same sum. If they do not, the order makes the sum, and any number C can be reached']),
    'vi': dict(
        alice='Alice', oliver='Oliver', used='số phiếu đã dùng', total='tổng riêng, đồng', charge='phiếu thu', refund='phiếu hoàn', out='túi thu', back='túi hoàn',
        gate='hóa đơn cánh cổng, tờ thứ n là 1/n', square='hóa đơn bình phương, tờ thứ n là 1/n²', each='số phiếu trong mỗi túi', coins='đồng', goal='tổng được đặt: 2',
        road=[('Một hóa đơn', 'có cả cộng và trừ'), ('Bỏ hết dấu', 'rồi cộng các độ lớn'), ('Tổng ấy hữu hạn không?', 'mỗi túi có mức đầy không?'),
              ('Số C bất kỳ', 'leo lên rồi tụt xuống'), ('Không: bán hội tụ', 'thứ tự làm nên tổng'), ('Có: hội tụ tuyệt đối', 'thứ tự nào cũng một tổng')],
        titles=['Hai dãy chín tờ phiếu. Alice: 1, -1/2, 1/3, -1/4 và tiếp tục. Oliver: 1, -1/2, -1/4, 1/3, -1/6, -1/8 và tiếp tục',
                'Hai dãy chấm. Một dãy lắng về khoảng 0,693, dãy kia về khoảng 0,347',
                'Các cột cho 10, 1000 và 100 000 phiếu. Cột bên trái lớn dần, cột bên phải giữ nguyên',
                'Hai dãy chấm cùng lắng về khoảng 0,822',
                'Một đường leo từng bước nhỏ tới hơn 2 một chút, tụt một bước rồi lại leo',
                'Một hóa đơn có cộng và trừ, rồi tổng các độ lớn, rồi một câu hỏi. Nếu tổng ấy hữu hạn thì thứ tự nào cũng cho một tổng. Nếu không thì thứ tự làm nên tổng, và đạt được số C bất kỳ']),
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
    x0, y0, w = 90, 280, 525 / len(slips[0])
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
            s.dot(*p, colour, 4 if w > 10 else 2.4)
    for x, v, name, colour in names:
        s.text(x0 + x * w, y(v), name, colour, 'start', 16, True)
    for n in (1, 5, 10, 15, 20, 25, 30) if w > 10 else (1, 15, 30, 45, 60, 75, 90):
        s.text(x0 + n * w, y0 + 20, n, size=14)
    s.text(x0 + 275, y0 + 46, t['used'], size=15)
    s.text(20, 24, t['total'], at='start', size=15)
    return s


def both_ways(t, num):
    return dots(t, num, (alice(30), oliver(30)), (log(2), log(2) / 2), (.2, .4, .6, .8, 1), .1, 1.03,
                ((5.6, .83, t['alice'], ORANGE), (7.6, .19, t['oliver'], BLUE)))


def squares(t, num):
    sq = lambda slips: [v * abs(v) for v in slips]
    return dots(t, num, (sq(alice(90)), sq(oliver(90))), (pi ** 2 / 12,), (.7, .8, .9, 1), .66, 1.02,
                ((9, .895, t['alice'], ORANGE), (12, .715, t['oliver'], BLUE)))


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
            s.text(x + 36, y0 + 20, f'{n:,}'.replace(',', '\u202f') if n > 9999 else n, size=14)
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


def tree(s, boxes, links, w=208, h=68, down=118, y=14):
    """Boxes at (column, row) and arrows between them. A box with several arrows below it is a question, and each arrow is one answer."""
    at = [(350 + c * 234, y + r * down) for c, r, *_ in boxes]
    for (x, top), (_, _, title, line, *fill) in zip(at, boxes, strict=True):
        s.rect(x - w / 2, top, w, h, fill[0] if fill else SAND, INK, r=9, opacity=.18 if fill else 1)
        s.text(x, top + 29, title, bold=True)
        s.text(x, top + 51, line, size=14)
    for a, ends in links:
        x, top = at[a]
        for b in ends:
            bx, below = at[b]
            if below == top:
                side = 1 if bx > x else -1
                s.arrow(x + side * (w / 2 + 3), top + h / 2, bx - side * (w / 2 + 3), top + h / 2, INK, 2)
                continue
            s.line(x, top + h + 3, x, top + h + 22, INK, 2)
            s.line(x, top + h + 22, bx, top + h + 22, INK, 2)
            s.arrow(bx, top + h + 22, bx, below - 3, INK, 2)


def map_(t, num):
    s = Sheet(700, 214)
    a, b, c, d, e, g = t['road']
    tree(s, [(-1, 0, *a), (0, 0, *b), (1, 0, *c), (-1, 1, *d), (0, 1, *e, ORANGE), (1, 1, *g, BLUE)], [(0, [1]), (1, [2]), (2, [4, 5]), (4, [3])])
    return s


def draw(lang, t, num):
    for i, make in enumerate((rows, both_ways, purses, squares, order, map_)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
