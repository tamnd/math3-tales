import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from math import gcd

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import LIST, PAGE, diagonal, fractions, thirds

GREEN, WOOD, DARK = '#6c8a4a', '#e2c79c', '#8a5a2b'

TEXT = {
    'en': dict(
        parts='denominator', line='line', nobody='on no line', read='line', box='box', only='only fractions', full='all places', none='nobody here', here='passenger y',
        new='new row', frac='fractions', roots='roots', prog='digits printed by a program', every='all places between 0 and 1', book='fits in a book', no='fits in no book',
        steps=[('A list', 'the fractions have lines'), ('One is missing?', 'all others move on'), ('Three thirds', 'one of them is free'),
               ('y in all boxes', 'y is on no line'), ('Put him in', 'then another is missing'), ('Uncountable', 'more places than recipes')],
        titles=['The fractions from 0 to 1 in rows by their denominators, each with the number of its line',
                'Four rows, each cut into thirds, with the place that is read and the third that is kept',
                'Boxes that get shorter, a passenger outside each of them, and the place y in all of them',
                'The same boxes on a line of fractions, where nobody is in all of them, and on the whole line, where somebody is',
                'Five rows of digits with the diagonal marked, and the new row below',
                'A book with the fractions, the roots and the places with a program, in a field of all places',
                'The steps of the tale in six boxes']),
    'vi': dict(
        parts='mẫu số', line='dòng', nobody='không ở dòng nào', read='dòng', box='hộp', only='chỉ có phân số', full='mọi điểm', none='không có ai', here='người khách y',
        new='hàng mới', frac='phân số', roots='căn', prog='số có chương trình tính', every='mọi số giữa 0 và 1', book='vừa một cuốn sổ', no='không sổ nào vừa',
        steps=[('Một danh sách', 'phân số nào cũng có dòng'), ('Thiếu một người?', 'mọi người lùi xuống'), ('Chia ba', 'luôn có một phần trống'),
               ('y trong mọi hộp', 'y không ở dòng nào'), ('Ghi thêm vào', 'thì lại thiếu người khác'), ('Không đếm được', 'số nhiều hơn cách tính')],
        titles=['Các phân số từ 0 đến 1 xếp thành hàng theo mẫu số, mỗi phân số có số dòng của nó',
                'Bốn hàng chia ba, với số được đọc và phần được giữ lại',
                'Những hộp ngắn dần, mỗi hộp có một người khách ở ngoài, và điểm y nằm trong tất cả',
                'Cùng những hộp ấy trên đường thẳng chỉ có phân số, không ai ở trong tất cả, và trên đường thẳng đủ, có một người',
                'Năm hàng chữ số với đường chéo được đánh dấu, và hàng mới ở dưới',
                'Cuốn sổ chứa phân số, căn và các số có chương trình tính, trong một cánh đồng gồm mọi số',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def man(s, x, y, colour):
    """A small passenger whose feet stand at (x, y)."""
    s.path(f'M{x - 6.5:.1f} {y}V{y - 14}Q{x:.1f} {y - 26} {x + 6.5:.1f} {y - 14}V{y}Z', colour)
    s.dot(x, y - 28, colour, 6)


def listing(t, num):
    s = Sheet(700, 316)

    def at(v):
        return 130 + float(v) * 520
    s.text(100, 24, t['parts'], at='end', bold=True)
    row = fractions(16)
    for q in range(1, 7):
        y = 48 + (q - 1) * 46
        s.line(at(0), y, at(1), y, PALE, 3)
        s.text(84, y + 5, q, at='end', bold=True)
        for p in range(q + 1):
            if gcd(p, q) == 1:
                k = next(i for i, v in enumerate(row) if v * q == p) + 1
                s.dot(at(p / q), y, BLUE, 13)
                s.text(at(p / q), y + 5, k, 'white', bold=True, size=15)
                if q > 1:
                    s.text(at(p / q) + 19, y - 6, f'{p}/{q}', at='start', size=15)
    s.text(at(0) + 20, 42, '0', at='start', size=15)
    s.text(at(1) + 20, 42, '1', at='start', size=15)
    return s


def zoom(t, num):
    s = Sheet(700, 372)
    x1, x2 = 120, 660
    a, b = 0, 1
    names = (('0', '1/3', '2/3', '1'), ('1/3', '4/9', '5/9', '2/3'), ('9/27', '10/27', '11/27', '12/27'), ('30/81', '31/81', '32/81', '33/81'))
    for i, (x, (k, c, d)) in enumerate(zip(LIST, thirds(LIST), strict=True)):
        y = 34 + i * 88
        w = (x2 - x1) / 3
        s.rect(x1 + k * w, y - 9, w, 18, ORANGE, opacity=.6)
        s.line(x1, y, x2, y, INK, 2.5)
        for j in range(4):
            s.line(x1 + j * w, y - 11, x1 + j * w, y + 11, INK, 2)
            s.text(x1 + j * w + (0 if j in (0, 3) else 0), y + 30, names[i][j], size=15)
        px = x1 + float((x - a) / (b - a)) * (x2 - x1)
        s.dot(px, y, INK, 7)
        s.text(px, y - 16, num(float(x), len(str(float(x))) - 2), bold=True)
        s.text(96, y + 5, f"{t['read']} {i + 1}", at='end', bold=True)
        if i < 3:
            s.line(x1 + k * w, y + 36, x1, y + 74, ORANGE, 1.5, '5 4')
            s.line(x1 + (k + 1) * w, y + 36, x2, y + 74, ORANGE, 1.5, '5 4')
        a, b = c, d
    return s


def dropped(t, num):
    s = Sheet(700, 336)

    def at(v):
        return 70 + (float(v) - .17) * 1180
    y0 = .3745
    rows = thirds(LIST)
    s.line(at(y0), 16, at(y0), 286, GREEN, 2.5)
    for i, (x, (_, a, b)) in enumerate(zip(LIST, rows, strict=True)):
        y = 56 + i * 66
        s.line(20, y, 680, y, PALE, 2)
        s.rect(at(a), y - 11, at(b) - at(a), 22, WOOD, DARK, 1.5, opacity=.85)
        s.line(at(a), y - 15, at(a), y + 15, DARK, 4)
        s.line(at(b), y - 15, at(b), y + 15, DARK, 4)
        inside = a < x < b
        assert not inside
        man(s, at(x), y - 1, INK)
        side = -1 if x < y0 else 1
        s.text(at(x) + side * 16, y - 18, f"{t['line']} {i + 1}", at='end' if side < 0 else 'start', bold=True)
    s.line(at(y0), 16, at(y0), 286, GREEN, 2.5)
    man(s, at(y0), 306, GREEN)
    s.text(at(y0) + 18, 304, f"y: {t['nobody']}", '#48662a', at='start', bold=True)
    return s


def gap(t, num):
    s = Sheet(700, 316)

    def at(v):
        return 190 + (float(v) - 1 / 3) * 1450
    rows = thirds(fractions(9))
    end = float(thirds(fractions(400))[-1][1])
    for top, words, fine in ((30, t['only'], False), (182, t['full'], True)):
        s.text(26, top + 79, words, at='start', bold=True)
        for i, (_, a, b) in enumerate(rows[:4]):
            s.rect(at(a), top - 14 + i * 20, at(b) - at(a), 14, WOOD, DARK, 1.2)
            s.text(at(a) - 10, top - 2 + i * 20, f"{t['box']} {i + 1}", at='end', size=14)
        y = top + 74
        s.line(at(1 / 3), y, at(2 / 3), y, BLUE, 3.5, '' if fine else '2 5')
        if fine:
            s.dot(at(end), y, GREEN, 7)
            s.text(at(end) + 6, y + 28, t['here'], '#48662a', bold=True)
        else:
            s.add(f'<circle cx="{at(end):.1f}" cy="{y}" r="8" fill="white" stroke="{ORANGE}" stroke-width="2.5"/>')
            s.text(at(end) + 6, y + 28, t['none'], '#a8492e', bold=True)
    return s


def digits(t, num):
    s = Sheet(700, 330)
    x0, w, h = 250, 52, 42
    for i, line in enumerate(PAGE):
        y = 14 + i * h
        s.text(x0 - 60, y + 28, f"{t['line']} {i + 1}", at='end', bold=True)
        s.text(x0 - 10, y + 28, num(0, 1)[:2], at='end', size=20)
        for j, d in enumerate(line):
            if i == j:
                s.rect(x0 + j * w + 3, y + 3, w - 6, h - 6, ORANGE, r=6, opacity=.55)
            s.text(x0 + j * w + w / 2, y + 28, d, size=20, bold=i == j)
        s.text(x0 + 5 * w + 16, y + 28, '…', size=20)
    y = 14 + 5 * h + 32
    s.line(x0 - 150, y - 16, x0 + 5 * w + 40, y - 16, GREY, 1.5)
    s.text(x0 - 60, y + 28, t['new'], '#1f4f7a', at='end', bold=True)
    s.text(x0 - 10, y + 28, num(0, 1)[:2], at='end', size=20)
    for j, d in enumerate(diagonal(PAGE)):
        s.rect(x0 + j * w + 3, y + 3, w - 6, h - 6, BLUE, r=6, opacity=.25)
        s.text(x0 + j * w + w / 2, y + 28, d, size=20, bold=True)
    s.text(x0 + 5 * w + 16, y + 28, '…', size=20)
    return s


def field(t, num):
    s = Sheet(700, 300)
    s.rect(14, 14, 672, 272, ORANGE, None, r=10, opacity=.22)
    s.text(500, 56, t['every'], '#a8492e', bold=True, size=18)
    s.text(500, 82, t['no'], '#a8492e')
    s.poly([(52, 66), (330, 66), (344, 56), (344, 246), (330, 258), (52, 258)], 'white', INK, 2)
    s.rect(40, 66, 290, 192, '#eef3f8', INK, 2, r=3)
    s.rect(40, 66, 16, 192, BLUE, INK, 1.5)
    s.text(196, 92, t['prog'], bold=True)
    s.rect(80, 108, 232, 104, 'white', GREY, 1.5, r=6)
    s.text(196, 130, t['roots'], bold=True)
    s.rect(112, 144, 168, 52, BLUE, None, r=6, opacity=.25)
    s.text(196, 176, t['frac'], bold=True)
    s.text(196, 240, t['book'], '#1f4f7a')
    for i in range(70):
        x, y = 372 + (i * .7549) % 1 * 296, 108 + (i * .5698) % 1 * 166
        s.dot(x, y, ORANGE, 2.6)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [listing, zoom, dropped, gap, digits, field, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
