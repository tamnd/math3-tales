"""The six pictures of N1 4.5, drawn from the gates in sums.py."""
from itertools import pairwise

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PLACES, REST, drift, long_swing, places

TEXT = {
    'en': dict(
        start='start', sill='the sill, metres', swings='number of swings', where='place of the gate, metres', outer='outer turning points', inner='inner turning points',
        after='after swings', rest='place of rest', a='swings 1 + 1/n', b='out 1/n, back 1/n²', m='metres', value='value',
        road=[('Plus and minus', 'in turn?'), ('Shorter each time?', 'this makes the walls'), ('Down to 0?', 'this closes the room'),
              ('If you stop early', 'error at most the next swing'), ('Three times yes', 'there is a sum'), ('Any no', 'the test says nothing')],
        titles=['A ruler from 0 to 1 with arcs: from 0 to 1, back to 1/2, out to 5/6, back to 7/12',
                'Dots above and below a line at about 0.693. The upper ones fall and the lower ones rise',
                'Nine bars, one below the other. Each lies inside the one above, and the dots in the middle come near a dashed line',
                'Two curves of turning points. The upper one jumps for ever, the lower one rises slowly',
                'The values 1, 0.8333, 0.8417 and 0.8415 after one, two, three and four swings',
                'Three questions in a row: plus and minus in turn, shorter each time, down to 0. Three times yes leads to a sum, and from there to the error when one stops early. Any no leads to nothing known']),
    'vi': dict(
        start='bắt đầu', sill='ngưỡng đá, mét', swings='số nhịp', where='vị trí cánh cổng, mét', outer='chỗ quay đầu phía ngoài', inner='chỗ quay đầu phía trong',
        after='sau bao nhiêu nhịp', rest='chỗ đứng yên', a='nhịp thứ n dài 1 + 1/n', b='ra 1/n, vào 1/n²', m='mét', value='giá trị',
        road=[('Cộng và trừ', 'có thay phiên không?'), ('Có ngắn dần không?', 'nhờ thế có hai bức tường'), ('Có về 0 không?', 'nhờ thế khoảng hở khép'),
              ('Nếu dừng sớm', 'sai số không quá nhịp kế'), ('Cả ba câu đều có', 'có tổng'), ('Một câu không', 'tiêu chuẩn không nói gì')],
        titles=['Một chiếc thước từ 0 đến 1 với các cung: từ 0 ra 1, về 1/2, ra 5/6, về 7/12',
                'Các chấm nằm trên và dưới một vạch ở khoảng 0,693. Chấm trên hạ xuống, chấm dưới nhích lên',
                'Chín thanh xếp từ trên xuống. Thanh dưới nằm lọt trong thanh trên, và các chấm ở giữa tiến gần một đường đứt nét',
                'Hai đường nối các chỗ quay đầu. Đường trên nhảy mãi, đường dưới lên chậm',
                'Các giá trị 1; 0,8333; 0,8417 và 0,8415 sau một, hai, ba và bốn nhịp',
                'Ba câu hỏi liền nhau: dấu có thay phiên không, có ngắn dần không, có về 0 không. Cả ba câu đều có thì có tổng, rồi đến sai số khi dừng sớm. Một câu không thì chưa biết gì']),
}


def sill(t, num):
    s = Sheet(700, 310)
    x0, u, y = 70, 560, 180
    s.rect(x0 - 30, y, u + 70, 26, '#cfc9bb', INK, 1.4)
    p = [0] + PLACES[:4]
    names = ['0', '1', '1/2', '5/6', '7/12']
    for i in range(4):
        a, b = x0 + p[i] * u, x0 + p[i + 1] * u
        up = i % 2 == 0
        r = abs(b - a) * .3
        base = y if up else y + 26
        top = base - r if up else base + r
        colour = ORANGE if up else BLUE
        s.path(f'M{a:.1f} {base}C{a:.1f} {top:.1f} {b:.1f} {top:.1f} {b:.1f} {base + (-9 if up else 9)}', stroke=colour, width=3)
        k = 1 if up else -1
        s.poly([(b - 6, base - 10 * k), (b + 6, base - 10 * k), (b, base)], colour, colour, 1)
        s.text((a + b) / 2, base - r * .75 - 8 if up else base + r * .75 + 20, ('+' if up else '−') + ('1' if i == 0 else f'1/{i + 1}'), colour, size=16, bold=True)
    for q, name in zip(p, names, strict=False):
        s.text(x0 + q * u, y + 18, name, size=14, bold=True)
    s.text(x0 - 30, 232, t['sill'], at='start', size=15)
    return s


def closing(t, num):
    s = Sheet(700, 340)
    x0, y0, w, h = 90, 280, 27, 430
    y = lambda v: y0 - (v - .45) * h
    for v in (.5, .6, .7, .8, .9, 1):
        s.line(x0, y(v), x0 + 580, y(v), PALE, 1)
        s.text(x0 - 10, y(v) + 5, num(v), at='end', size=14)
    s.line(x0, y0, x0 + 580, y0, INK, 1.5)
    s.line(x0, y0, x0, 36, INK, 1.5)
    s.line(x0, y(REST), x0 + 580, y(REST), INK, 1.6, '7 5')
    pts = [(x0 + n * w, y(v)) for n, v in enumerate(PLACES, 1)]
    for a, b in pairwise(pts):
        s.line(*a, *b, GREY, 1)
    for n, p in enumerate(pts, 1):
        s.dot(*p, ORANGE if n % 2 else BLUE, 5)
        if n in (1, 5, 10, 15, 20):
            s.text(p[0], y0 + 20, n, size=14)
    s.text(x0 + 6 * w, y(.86), t['outer'], ORANGE, 'start', 15, True)
    s.text(x0 + 6 * w, y(.55), t['inner'], BLUE, 'start', 15, True)
    s.text(x0 + 290, y0 + 44, t['swings'], size=15)
    s.text(20, 22, t['where'], at='start', size=15)
    return s


def rooms(t, num):
    s = Sheet(700, 330)
    x0, u = 130, 1000
    x = lambda v: x0 + (v - .5) * u
    s.line(x(REST), 34, x(REST), 290, INK, 1.6, '7 5')
    s.text(x(REST), 24, t['rest'], size=15, bold=True)
    for i in range(9):
        lo, hi = sorted(PLACES[i:i + 2])
        y = 44 + i * 27
        s.rect(x(lo), y, x(hi) - x(lo), 16, ORANGE if i % 2 else BLUE, r=3, opacity=.4)
        s.dot(x((lo + hi) / 2), y + 8, INK, 4)
        s.text(110, y + 13, f'{i + 1}, {i + 2}', at='end', size=14)
    s.text(20, 24, t['after'], at='start', size=15)
    s.line(x(.5), 294, x(1), 294, INK, 1.5)
    for v in (.5, .6, .7, .8, .9, 1):
        s.line(x(v), 290, x(v), 298, INK, 1.5)
        s.text(x(v), 316, num(v), size=14)
    return s


def restless(t, num):
    s = Sheet(700, 390)
    x0, w = 80, 19
    for y0, h, item, name, top in ((160, 60, long_swing, t['a'], 2), (340, 60, drift, t['b'], 2)):
        for v in range(top + 1):
            s.line(x0, y0 - v * h, x0 + 590, y0 - v * h, INK if v == 0 else PALE, 1.5 if v == 0 else 1)
            s.text(x0 - 10, y0 - v * h + 5, v, at='end', size=14)
        pts = [(x0 + n * w, y0 - v * h) for n, v in enumerate(places(item, 30), 1)]
        for a, b in pairwise(pts):
            s.line(*a, *b, GREY, 1)
        for n, p in enumerate(pts, 1):
            s.dot(*p, ORANGE if n % 2 else BLUE, 4)
        s.text(x0, y0 - top * h - 14, f"{name}, {t['m']}", at='start', size=15, bold=True)
    for n in (1, 10, 20, 30):
        s.text(x0 + n * w, 360, n, size=14)
    s.text(x0 + 295, 380, t['swings'], size=15)
    return s


def sine(t, num):
    s = Sheet(700, 300)
    x0, y0, w, h = 130, 246, 130, 900
    y = lambda v: y0 - (v - .79) * h
    values = [1, 1 - 1 / 6, 1 - 1 / 6 + 1 / 120, 1 - 1 / 6 + 1 / 120 - 1 / 5040]
    for v in (.85, .9, .95, 1):
        s.line(x0, y(v), x0 + 540, y(v), PALE, 1)
        s.text(x0 - 10, y(v) + 5, num(v), at='end', size=14)
    s.line(x0, y0, x0 + 540, y0, INK, 1.5)
    s.line(x0, y0, x0, 50, INK, 1.5)
    pts = [(x0 + 60 + i * w, y(v)) for i, v in enumerate(values)]
    for a, b in pairwise(pts):
        s.line(*a, *b, GREY, 1.5)
    for i, (p, v) in enumerate(zip(pts, values, strict=True)):
        s.dot(*p, BLUE if i % 2 else ORANGE, 6)
        s.text(p[0] + (12 if i == 0 else 0), p[1] + (5, 24, -14, -14)[i], num(v, 4 if i else 0), at='start' if i == 0 else 'middle', size=15, bold=True)
        s.text(p[0], y0 + 20, i + 1, size=14)
    s.text(x0 + 270, y0 + 44, t['swings'], size=15)
    s.text(20, 32, t['value'], at='start', size=15)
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
    tree(s, [(-1, 0, *a), (0, 0, *b), (1, 0, *c), (-1, 1, *d), (0, 1, *e, BLUE), (1, 1, *g)], [(0, [1]), (1, [2]), (2, [4, 5]), (4, [3])])
    return s


def draw(lang, t, num):
    for i, make in enumerate((sill, closing, rooms, restless, sine, map_)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
