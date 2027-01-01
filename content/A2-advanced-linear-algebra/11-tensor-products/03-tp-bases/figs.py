"""The six pictures of A2 11.3. The numbers come from sums.py."""
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BIG, BOX, CARDS, HALVES, LOST, ONE, PEEL, near, table

GREEN, PLUM = '#398d76', '#8a5aa0'
TEXT = {
    'en': dict(
        right='right bag', left='left bag', cross='cross check', side='side by side: 5 numbers', six='coupled: 6 tickets of single things',
        start='sheet of the day', first='first pair', rest='second pair', layer=['bolt 1: layer 1', 'bolt 2: layer 2'], nut='nut', washer='washer', want='the box', have='made of two triples',
        road=[('Rows', 'multiples of one list'), ('Cross check', 'is it one pair?'), ('One square each', 'a basis, size 2 · 3'),
              ('Take off pairs', 'one after the other'), ('Tensor rank', 'the least number'), ('Three trays', 'a box, and trouble')],
        titles=['A table 2, 4, 3, 6 with the list (1, 2) above it and 2 and 3 beside it, and the same table with two crossing lines and the products 12 and 12',
                'The table 1, 0, 0, 1 as a sum of two one-square tables, and as one half of two tables with ones and minus ones',
                'A row of five squares, and below it six tables of two rows and three columns with one coloured square each',
                'The table 2, 4, 6 over 1, 5, 3 equals the ticket of (2, 1) with (1, 2, 3) plus the ticket of (0, 1) with (0, 3, 0)',
                'Two cubes with eight numbered places each. The first has three 1 and five 0, the second has three 1, three 0.1, one 0.01 and one 0',
                'The road of the tale in six boxes']),
    'vi': dict(
        right='túi phải', left='túi trái', cross='phép thử chéo', side='đặt cạnh nhau: 5 con số', six='ghép lại: 6 tấm phiếu của từng món lẻ',
        start='tờ cộng cả ngày', first='cặp thứ nhất', rest='cặp thứ hai', layer=['bu lông 1: lớp 1', 'bu lông 2: lớp 2'], nut='đai ốc', washer='vòng đệm', want='cái hộp', have='làm từ hai bộ ba',
        road=[('Các hàng', 'bội của một bộ số'), ('Phép thử chéo', 'có phải một cặp?'), ('Mỗi tấm một ô', 'cơ sở, cỡ 2 · 3'),
              ('Gỡ từng cặp', 'hết cặp này đến cặp khác'), ('Hạng của tensor', 'số cặp ít nhất'), ('Ba khay', 'cái hộp và rắc rối')],
        titles=['Bảng 2, 4, 3, 6 với bộ số (1; 2) phía trên và 2, 3 bên cạnh, rồi cũng bảng ấy với hai đường chéo và hai tích 12, 12',
                'Bảng 1, 0, 0, 1 viết thành tổng của hai bảng một ô, rồi viết thành một nửa của hai bảng gồm 1 và -1',
                'Một hàng năm ô, phía dưới là sáu bảng hai hàng ba cột, mỗi bảng tô màu một ô',
                'Bảng 2, 4, 6 trên 1, 5, 3 bằng phiếu của (2; 1) với (1; 2; 3) cộng phiếu của (0; 1) với (0; 3; 0)',
                'Hai khối lập phương, mỗi khối có tám chỗ. Khối đầu có ba số 1 và năm số 0, khối sau có ba số 1, ba số 0,1, một số 0,01 và một số 0',
                'Con đường của truyện trong sáu ô'])}


def show(n):
    return str(n).replace('-', '−')


def plain(s, x, y, t, w=48, h=36, colour=BLUE):
    s.matrix(x, y, [[show(a) for a in line] for line in t], w, h, lambda i, j: (colour, .2) if t[i][j] else ('#fff', 1))


def pair(num, p):
    c = '; ' if num(.5) == '0,5' else ', '
    return ' ⊗ '.join('(' + c.join(show(a) for a in x) + ')' for x in p)


def rows(t, num):
    s = Sheet(700, 206)
    (a, b), right = CARDS[0]
    s.text(196, 28, t['right'], ORANGE, bold=True)
    for j, n in enumerate(right):
        s.cell(143 + 57 * j, 40, 50, 36, n, ORANGE, .25, bold=True)
    s.text(24, 82, t['left'], BLUE, at='start', bold=True)
    for i, n in enumerate((a, b)):
        s.text(116, 119 + 44 * i, f'{n} ×', BLUE, 'end', 18, True)
    s.matrix(136, 92, LOST, 50, 38, lambda i, j: (BLUE, .14 + .16 * i))
    s.line(330, 20, 330, 190, PALE, 1.5)
    x, y = 392, 92
    s.text(x + 54, 60, t['cross'], bold=True)
    s.matrix(x, y, LOST, 50, 38, lambda i, j: ('#fff', 1))
    s.line(x + 38, y + 30, x + 73, y + 57, BLUE, 3)
    s.line(x + 73, y + 30, x + 38, y + 57, ORANGE, 3)
    s.text(530, y + 26, '2 · 6 = 12', BLUE, 'start', 18, True)
    s.text(530, y + 70, '4 · 3 = 12', ORANGE, 'start', 18, True)
    return s


def two_sums(t, num):
    s = Sheet(700, 266)
    plain(s, 30, 88, ONE, colour=PLUM)
    singles = (table((1, 0), (1, 0)), table((0, 1), (0, 1)))
    others = tuple(table(v, w) for _, v, w in HALVES)
    for y, parts, colour, c in ((26, singles, BLUE, ''), (158, others, ORANGE, '½')):
        s.arrow(152, 128 + (-14 if y == 26 else 14), 232, y + 40, colour, 3)
        for k, p in enumerate(parts):
            x = 290 + 206 * k
            if c:
                s.text(x - 20, y + 48, c, size=22)
            plain(s, x, y, p, colour=colour)
        s.text(290 + 146, y + 48, '+', size=22)
    return s


def squares(t, num):
    s = Sheet(700, 326)
    s.text(350, 28, t['side'], bold=True)
    for k in range(5):
        s.rect(226 + 50 * k + (10 if k > 1 else 0), 42, 42, 34, BLUE if k < 2 else ORANGE, INK, 1.2, 3, .3)
    s.line(20, 98, 680, 98, PALE, 1.5)
    s.text(350, 126, t['six'], bold=True)
    for i in range(2):
        for j in range(3):
            x, y = 76 + 206 * j, 144 + 92 * i
            for a in range(2):
                for b in range(3):
                    on = (a, b) == (i, j)
                    s.rect(x + 46 * b, y + 36 * a, 42, 32, PLUM if on else '#fff', INK if on else GREY, 1.2, 3, .35 if on else 1)
                    s.text(x + 46 * b + 21, y + 36 * a + 22, int(on), INK if on else GREY, size=16, bold=on)
    return s


def peel(t, num):
    s = Sheet(700, 210)
    for x, m, name, colour, p in ((14, BIG, 'start', PLUM, None), (258, table(*PEEL[0]), 'first', BLUE, PEEL[0]), (502, table(*PEEL[1]), 'rest', ORANGE, PEEL[1])):
        s.text(x + 92, 34, t[name], colour if p else INK, bold=True)
        plain(s, x + 12, 58, m, 48, 38, colour)
        if p:
            s.text(x + 92, 178, pair(num, p), colour, size=16)
    s.text(224, 107, '=', size=24)
    s.text(470, 107, '+', size=24)
    return s


def cube(s, x0, box, num, t):
    """Layer 1 (i = 0) is in front, the nuts go down and the washers go to the right."""
    d, q = 118, 40
    at = lambda i, j, k: (x0 + d * k + i * 1.4 * q, 92 + d * j + (1 - i) * q)  # noqa: E731
    s.text(x0 + d / 2 + 1.4 * q, 62, t['layer'][1], ORANGE, size=14)
    s.text(x0 + d + 28, 260, t['layer'][0], BLUE, 'start', 14)
    for k in (0, 1):
        s.text(at(0, k, 0)[0] - 26, at(0, k, 0)[1] + 5, f'{t["nut"]} {k + 1}', at='end', size=14)
        s.text(at(0, 1, k)[0], 290, f'{t["washer"]} {k + 1}', size=14)
    for i, colour in ((1, GREY), (0, INK)):
        c = [at(i, j, k) for j, k in ((0, 0), (0, 1), (1, 1), (1, 0))]
        s.poly(c, BLUE if i == 0 else ORANGE, colour, 1.5, .1)
        s.poly(c, 'none', colour, 1.8)
    for j in (0, 1):
        for k in (0, 1):
            s.line(*at(0, j, k), *at(1, j, k), GREY, 1.4, '4 4')
    for (i, j, k), n in sorted(box.items(), reverse=True):
        x, y = at(i, j, k)
        s.dot(x, y, INK, 20)
        s.dot(x, y, (BLUE, ORANGE)[i] if n == 1 else '#fff' if n == 0 else SAND, 18.5)
        s.text(x, y + 6, num(float(n)), '#fff' if n == 1 else INK, size=16 if n in (0, 1) else 14, bold=True)


def box(t, num):
    s = Sheet(700, 306)
    for x, b, name in ((84, BOX, 'want'), (442, near(F(1, 10)), 'have')):
        s.text(x + 87, 28, t[name], bold=True)
        cube(s, x, b, num, t)
    s.line(350, 20, 350, 290, PALE, 1.5)
    return s


def road(t, num):
    s = Sheet(700, 226)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((rows, two_sums, squares, peel, box, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
