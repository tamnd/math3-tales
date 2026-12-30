"""The four pictures of the workshop of chapter 2. The numbers come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BAGS, DIALS, FLAT, STREETS, after

GREEN, RED, PEAR, WHITE = '#4c8a5a', '#c0504a', '#7d9440', '#f7f5ef'
TEXT = {
    'en': dict(
        first='First receipt', second='Second receipt', a='A', p='P', coins='coins', fits='7 and 3 fit both', x='price of an apple cake', y='price of a pear cake',
        bags=['R', 'B', 'W'], beans='beans', enters='20 in', leaves='20 out', square='square', slanted='parallelogram', thin='only a line',
        titles=['The lines x + y = 10 and x + 2y = 13 cross at the point (7, 3), beside the two receipts',
                'Three rows of bags: one red, one blue, one white, 12 beans; two red, 16 beans; two blue, 17 beans',
                'Five squares A to E and six streets a to f with arrows, 20 in at A and 20 out at E',
                'A box with the dials 1, 1, 2, 1 makes a parallelogram from a square, and a box with 1, 1, 2, 2 makes a line']),
    'vi': dict(
        first='Hóa đơn thứ nhất', second='Hóa đơn thứ hai', a='T', p='L', coins='đồng', fits='7 và 3 khớp cả hai tờ', x='giá bánh táo', y='giá bánh lê',
        bags=['Đỏ', 'Xanh', 'Trắng'], beans='hạt', enters='20 vào', leaves='20 ra', square='hình vuông', slanted='hình bình hành', thin='chỉ còn một đoạn',
        titles=['Hai đường x + y = 10 và x + 2y = 13 cắt nhau tại điểm (7; 3), bên cạnh là hai hóa đơn',
                'Ba hàng túi: một đỏ, một xanh, một trắng có 12 hạt; hai đỏ thì 16 hạt; hai xanh thì 17 hạt',
                'Năm quảng trường từ A đến E và sáu con phố từ a đến f có mũi tên, 20 vào ở A và 20 ra ở E',
                'Hộp có núm 1, 1, 2, 1 biến hình vuông thành hình bình hành, hộp có núm 1, 1, 2, 2 biến nó thành một đoạn thẳng']),
}


def receipts(t, num):
    s = Sheet(700, 330)
    at = s.plane(50, 290, 21, (0, 12), (0, 11), names=(t['x'], ''), step=5)
    s.text(66, 38, t['y'], at='start', size=15)
    s.line(*at(0, 10), *at(10, 0), BLUE, 3)
    s.line(*at(0, 6.5), *at(12, .5), ORANGE, 3)
    s.dot(*at(7, 3), GREEN, 8)
    s.text(at(7, 3)[0] + 14, at(7, 3)[1] - 12, t['fits'], at='start', size=15, bold=True)
    for y, name, colour, counts, total in ((20, t['first'], BLUE, (1, 1), 10), (146, t['second'], ORANGE, (1, 2), 13)):
        s.rect(470, y, 215, 108, '#ffffff', colour, 2.5, r=6)
        s.text(577, y + 24, name, size=15, bold=True)
        for row, (n, tint, word) in enumerate(zip(counts, (RED, PEAR), (t['a'], t['p']), strict=True)):
            for i in range(n):
                s.dot(496 + i * 32, y + 49 + row * 32, tint, 12)
                s.text(496 + i * 32, y + 54 + row * 32, word, '#ffffff', size=14, bold=True)
        s.text(625, y + 72, f"{total} {t['coins']}", bold=True)
    return s


def bag(s, x, y, word, colour, opacity):
    s.path(f'M{x - 20} {y} L{x - 24} {y + 46} H{x + 24} L{x + 20} {y} L{x + 13} {y + 6} L{x + 6} {y} L{x} {y + 6} L{x - 6} {y} L{x - 13} {y + 6} Z', colour, INK, 1.8, opacity)
    s.text(x, y + 33, word, size=17 if len(word) == 1 else 14, bold=True)


def beans(t, num):
    s = Sheet(700, 250)
    look = [(RED, .55), (BLUE, .5), (WHITE, 1)]
    for r, (counts, total) in enumerate(BAGS):
        y, x = 18 + r * 76, 90
        for k, n in enumerate(counts):
            for i in range(2 if k < 2 else 1):
                if i < n:
                    bag(s, x, y, t['bags'][k], *look[k])
                    if i:
                        s.rect(x - 32, y - 9, 64, 64, None, ORANGE, 2.5, r=8)
                x += 74
        s.text(500, y + 32, '=', size=22)
        s.text(530, y + 32, f"{total} {t['beans']}", at='start', size=18, bold=True)
    return s


def town(t, num):
    s = Sheet(700, 270)
    p = {'A': (110, 135), 'B': (270, 55), 'C': (270, 215), 'D': (450, 55), 'E': (590, 135)}
    names = {'a': (175, 82), 'b': (175, 200), 'c': (290, 140), 'd': (360, 42), 'e': (440, 200), 'f': (535, 82)}
    s.arrow(20, 135, 88, 135, GREEN, 3)
    s.arrow(612, 135, 680, 135, GREEN, 3)
    s.text(52, 118, t['enters'], size=15)
    s.text(648, 118, t['leaves'], size=15)
    for name, (one, two) in STREETS.items():
        (x, y), (u, v) = p[one], p[two]
        long = ((u - x) ** 2 + (v - y) ** 2) ** .5
        q = 23 / long
        s.arrow(x + (u - x) * q, y + (v - y) * q, u - (u - x) * q, v - (v - y) * q, BLUE, 3.5)
        s.text(*names[name], name, BLUE, size=20, italic=True, bold=True)
    for name, (x, y) in p.items():
        s.dot(x, y, SAND, 21)
        s.ring(x, y, 21, 21, INK, 1.8, dash=None)
        s.text(x, y + 7, name, size=19, bold=True)
    return s


def pair(t, point):
    """(1,2) in English and (1; 2) in Vietnamese."""
    return f"({(',' if t['a'] == 'A' else '; ').join(map(str, point))})"


def boxes(t, num):
    s = Sheet(700, 400)
    corners = ((0, 0), (1, 0), (1, 1), (0, 1))
    for top, dials, word, colour in ((14, DIALS, t['slanted'], BLUE), (208, FLAT, t['thin'], ORANGE)):
        s.poly([(60 + 36 * u, top + 100 - 36 * v) for u, v in corners], PALE, INK, 2)
        for (u, v), (x, y) in zip(corners, ((56, 118), (100, 118), (100, 56), (56, 56)), strict=True):
            s.text(x, top + y, pair(t, (u, v)), size=14)
        s.text(78, top + 140, t['square'], size=15)
        s.arrow(125, top + 82, 200, top + 82, INK, 2.5)
        s.rect(210, top + 15, 170, 134, '#d9b27c', INK, 2, r=8)
        for i, row in enumerate(dials):
            for j, v in enumerate(row):
                x, y = 257 + j * 76, top + 50 + i * 62
                new = dials is FLAT and i == j == 1
                s.dot(x, y, '#ffffff', 23)
                s.ring(x, y, 23, 23, ORANGE if new else INK, 3.5 if new else 1.8, dash=None)
                s.text(x, y + 7, v, size=20, bold=True)
        s.arrow(390, top + 82, 465, top + 82, INK, 2.5)
        x0, y0, k = 500, top + 150, 34
        out = [(x0 + k * u, y0 - k * v) for u, v in (after(dials, c) for c in corners)]
        if dials is FLAT:
            s.line(*out[0], *out[2], colour, 4)
        else:
            s.poly(out, colour, INK, 2, .4)
        for corner in dict.fromkeys(after(dials, c) for c in corners):
            x, y, left = x0 + k * corner[0], y0 - k * corner[1], corner in ((0, 0), (1, 2))
            s.dot(x, y, colour, 4)
            s.text(x - 9 if left else x + 9, y + 5, pair(t, corner), at='end' if left else 'start', size=14)
        s.text(552, top + 150, word, at='start', size=15)
    s.line(30, 194, 670, 194, GREY, 1, '4 5')
    return s


PICTURES = [receipts, beans, town, boxes]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
