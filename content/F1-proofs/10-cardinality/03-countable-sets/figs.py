"""The six pictures of F1 10.3, drawn from the numbers of the tale."""
import runpy
from math import gcd
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FIRST, LEVELS, family, tile_of

H = runpy.run_path(str(Path(__file__).parent.with_name('01-same-size') / 'hotel.py'))
box, sheets, DARK = H['box'], H['sheets'], H['DARK']

TEXT = {
    'en': dict(
        top='top number', bottom='bottom number', place='place on the way', queue='place in the queue', met='already met', new='new',
        a=('The slanting walk', 'each slanting row has an end'), b=('Pairs of numbers', 'each pair has a place'), c=('Positive fractions', 'top and bottom are a pair'),
        d=('Strike out repeats', 'a list may repeat'), e=('Minus signs and 0', 'each one brings its twin'), f=('All fractions', 'are countable'), g=('The family tree', 'a second list, no repeats'),
        titles=['Three pieces of the line from one half to the right. Between one half and its neighbour another fraction appears each time',
                'A yard of tiles with a fraction on each, and a slanting way over them. A small number tells the place of each tile',
                'The same yard. Tiles in grey are repeats, and a dashed line goes through one half, two quarters, three sixths',
                'A line of numbers from 0 to 4 with arcs from each place of the queue to the next',
                'A tree of fractions with four full rows and one fraction in the fifth row',
                'Boxes: the walk carries the pairs, the pairs carry the fractions, and with two more steps all fractions are countable']),
    'vi': dict(
        top='tử số', bottom='mẫu số', place='số thứ tự trên đường đi', queue='chỗ trong hàng', met='đã gặp rồi', new='mới gặp',
        a=('Lối đi chéo', 'hàng chéo nào cũng có cuối'), b=('Các cặp số', 'cặp nào cũng có số thứ tự'), c=('Phân số dương', 'tử và mẫu là một cặp'),
        d=('Gạch chỗ lặp', 'danh sách được phép lặp'), e=('Dấu trừ và số 0', 'ai cũng dắt theo người sinh đôi'), f=('Mọi phân số', 'là đếm được'), g=('Cây gia phả', 'danh sách thứ hai, không lặp'),
        titles=['Ba mẩu của trục số kể từ một phần hai sang phải. Mỗi lần lại có một phân số khác nằm giữa một phần hai và người bên cạnh',
                'Khoảng sân lát gạch, mỗi viên mang một phân số, có lối đi chéo qua các viên. Con số nhỏ ghi số thứ tự của viên gạch',
                'Vẫn khoảng sân ấy. Viên xám là chỗ lặp, một đường nét đứt đi qua một phần hai, hai phần tư, ba phần sáu',
                'Trục số từ 0 đến 4 với các vòng cung nối mỗi chỗ trong hàng với chỗ kế tiếp',
                'Cây phân số có bốn đời đủ mặt và một phân số ở đời thứ năm',
                'Các ô: lối đi chéo đỡ các cặp số, các cặp số đỡ phân số, thêm hai bước nữa thì mọi phân số đều đếm được']),
}


def frac(s, x, y, a, b, size=17, colour=INK, bold=True):
    """The fraction a/b with its middle at (x, y)."""
    s.text(x, y - 4, a, colour, size=size, bold=bold)
    w = 6 + 4.6 * max(len(str(a)), len(str(b)))
    s.line(x - w, y, x + w, y, colour, 1.6)
    s.text(x, y + size - 1, b, colour, size=size, bold=bold)


def near_half(t, num):
    s = Sheet(700, 340)
    rows = [((2, 3), (3, 5)), ((3, 5), (4, 7)), ((4, 7), (5, 9))]
    for r, (old, new) in enumerate(rows):
        y, unit = 58 + r * 110, 480 / (old[0] / old[1] - .5)
        s.arrow(60, y, 660, y, GREY, 2, head=9)
        s.dot(110, y, BLUE, 8)
        frac(s, 110, y + 28, 1, 2, colour=BLUE)
        x = 110 + (new[0] / new[1] - .5) * unit
        s.dot(590, y, INK, 7)
        frac(s, 590, y + 28, *old)
        s.dot(x, y, ORANGE, 8)
        frac(s, x, y + 28, *new)
        s.arrow(x, y - 42, x, y - 12, ORANGE, 2.5)
    return s


def yard(s, repeats, t):
    k, x0, y0, n = 58, 166, 66, 6
    for b in range(1, n + 1):
        for a in range(1, n + 1):
            x, y = x0 + (a - 1) * k, y0 + (b - 1) * k
            again = gcd(a, b) > 1
            s.rect(x, y, k, k, '#d9d9d9' if repeats and again else SAND, DARK, 1.2)
    for i in range(1, n + 1):
        s.text(x0 + (i - .5) * k, y0 - 10, i, size=15)
        s.text(x0 - 14, y0 + (i - .5) * k + 5, i, size=15)
    s.text(x0 + n * k / 2, y0 - 34, t['top'], size=15, bold=True)
    s.text(x0 - 30, y0 + n * k / 2, t['bottom'], at='end', size=15, bold=True)
    return k, x0, y0, n


def walk(t, num):
    s = Sheet(700, 430)
    k, x0, y0, n = yard(s, False, t)

    def at(a, b):
        return x0 + (a - 1) * k + 23, y0 + (b - 1) * k + 23

    for total in range(2, n + 2):
        first, last = at(total - 1, 1), at(1, total - 1)
        if total > 2:
            s.line(*first, *last, BLUE, 4)
        if total < n + 1:
            s.line(*last, *at(total, 1), ORANGE, 1.4, '5 5')
    for total in range(2, n + 2):
        for b in range(1, total):
            x, y = at(total - b, b)
            s.dot(x, y, '#fff', 18)
            s.ring(x, y, 18, colour=BLUE, width=1.8, dash='')
            frac(s, x, y, total - b, b, size=15)
            s.dot(x + 22, y + 22, '#fdeedd', 12)
            s.text(x + 22, y + 28, tile_of(total - b, b), INK, size=16, bold=True)
    s.dot(538, 175, '#fdeedd', 12)
    s.text(538, 181, '4', INK, size=16, bold=True)
    s.text(552, 180, t['place'], at='start', size=14)
    s.add(kit.cat(610, 330, .8))
    return s


def hats(t, num):
    s = Sheet(700, 430)
    k, x0, y0, n = yard(s, True, t)
    s.line(x0 + .2 * k, y0 + .9 * k, x0 + 2.85 * k, y0 + 6.2 * k, ORANGE, 2, '7 5')
    for b in range(1, n + 1):
        for a in range(1, n + 1):
            x, y = x0 + (a - .5) * k, y0 + (b - .5) * k
            same = 2 * a == b
            if same:
                s.dot(x, y, '#fdeedd', 21)
                s.ring(x, y, 21, colour=ORANGE, width=2, dash='')
            frac(s, x, y, a, b, size=15, colour=INK, bold=gcd(a, b) == 1)
    s.rect(532, 150, 22, 22, SAND, DARK, 1.2)
    s.text(562, 167, t['new'], at='start', size=14)
    s.rect(532, 190, 22, 22, '#d9d9d9', DARK, 1.2)
    s.text(562, 207, t['met'], at='start', size=14)
    return s


def jumps(t, num):
    s = Sheet(700, 330)
    unit, x0, y = 160, 24, 220
    s.arrow(x0 - 14, y, 694, y, INK, 2, head=9)
    s.line(x0, y - 6, x0, y + 6, INK, 2)
    s.text(x0, y + 28, 0, bold=True)
    eight = FIRST[:8]
    xs = [x0 + a / b * unit for a, b in eight]
    for p, q in zip(xs, xs[1:], strict=False):
        h = abs(q - p) * .42 + 14
        s.path(f'M{p} {y}C{p} {y - h} {q} {y - h} {q} {y}', stroke=BLUE, width=1.8)
        mid, step = (p + q) / 2, 7 if q > p else -7
        s.arrow(mid - step, y - .75 * h, mid + step, y - .75 * h, BLUE, 1.8, head=9)
    for i, ((a, b), x) in enumerate(zip(eight, xs, strict=True)):
        s.dot(x, y, INK, 5)
        if b > 1:
            frac(s, x, y + 28, a, b, size=15)
        else:
            s.text(x, y + 34, a, bold=True)
        s.text(x, y + 74, i, ORANGE, bold=True)
    s.text(680, y + 98, t['queue'], ORANGE, at='end', size=15)
    return s


def tree(t, num):
    s = Sheet(700, 400)
    way = set(family(5, 7))
    spots = {}
    for g, row in enumerate(LEVELS):
        for i, f in enumerate(row):
            spots[f] = (350 + (i - (len(row) - 1) / 2) * 672 / len(row), 38 + g * 84)
    x, y = spots[(5, 2)]
    spots[(5, 7)] = (x - 40, 374 - 4)
    for g, row in enumerate(LEVELS[:-1]):
        for i, f in enumerate(row):
            for c in LEVELS[g + 1][2 * i:2 * i + 2]:
                on = f in way and c in way
                s.line(*spots[f], *spots[c], ORANGE if on else GREY, 4 if on else 1.8)
    s.line(*spots[(5, 2)], *spots[(5, 7)], ORANGE, 4)
    for f, (x, y) in spots.items():
        s.dot(x, y, '#fdeedd' if f in way else '#fff', 25)
        s.ring(x, y, 25, colour=ORANGE if f in way else BLUE, width=2, dash='')
        frac(s, x, y, *f)
    return s


def rests(t, num):
    s = Sheet(700, 340)
    s.arrow(130, 254, 130, 212, GREY, 2)
    s.arrow(130, 140, 130, 92, GREY, 2)
    s.arrow(240, 54, 446, 54, GREY, 2)
    s.arrow(240, 254, 226, 92, GREY, 2)
    s.arrow(330, 140, 244, 78, GREY, 2)
    s.arrow(576, 140, 576, 92, GREY, 2)
    box(s, 20, 256, 204, 68, *t['a'], fill='#fdeedd', stroke=ORANGE)
    box(s, 20, 142, 204, 68, *t['b'])
    box(s, 20, 20, 220, 68, *t['c'])
    box(s, 256, 142, 200, 68, *t['d'])
    box(s, 470, 142, 220, 68, *t['e'], fill='#fff')
    box(s, 450, 20, 230, 68, *t['f'], fill='#dfeaf6', stroke=BLUE)
    box(s, 236, 256, 260, 68, *t['g'], fill='#fdeedd', stroke=ORANGE)
    return s


both(lambda lang, t, num: sheets((near_half, walk, hats, jumps, tree, rests), t, num, lang), TEXT)
