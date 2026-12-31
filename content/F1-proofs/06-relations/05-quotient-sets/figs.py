"""The six pictures of F1 6.5, drawn from the classes and the tables that sums.py makes."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ADD, GUILDS, MUL, alike

GREEN, PLUM = '#4d7c5a', '#7a4a72'
COLOURS = [ORANGE, BLUE, GREEN, PLUM]
LIGHT = ['#f3c79a', '#a9c8ec', '#b9d3bf', '#cdb6ca']
TEXT = {
    'en': dict(
        people='13 people', guilds='4 classes', map='quotient map', q1='even or odd?', q2='remainder by 3?', odd='odd', yes='one answer', no='three answers, so none',
        add='sum', mul='product', days='in', out='out', mon='Mon', tue='Tue', wed='Wed', member='ask a member', same='Do all members give the same answer?', y='yes', n='no', well='The answer belongs to the class:', well2='well defined', bad='It belongs to the member only.',
        sums='Sums and products: another member changes the result', sums2='by a multiple of 4 only. So the answer is yes.',
        titles=['Thirteen dots above, four banners below, and an arrow from each person to a banner',
                'On the left three members lead to one answer, on the right to three different ones',
                'Three number lines: 1 and 2 give 3, 5 and 6 give 11, 9 and 10 give 19',
                'Two tables with the sums and the products of the classes 0, 1, 2 and 3',
                'A grid of pairs with slanting lines, and three days marked on it',
                'From the question to a member, then to yes or no: with yes the rule is well defined']),
    'vi': dict(
        people='13 người', guilds='4 lớp', map='ánh xạ thương', q1='chẵn hay lẻ?', q2='chia cho 3 dư mấy?', odd='lẻ', yes='một câu trả lời', no='ba câu trả lời, coi như không có',
        add='tổng', mul='tích', days='thu', out='chi', mon='thứ Hai', tue='thứ Ba', wed='thứ Tư', member='hỏi một người trong lớp', same='Ai trong lớp cũng trả lời như nhau?', y='có', n='không', well='Câu trả lời là của cả lớp:', well2='xác định tốt', bad='Đó chỉ là câu trả lời của một người.',
        sums='Tổng và tích: thay người khác cùng lớp thì kết quả chỉ', sums2='đổi một bội của 4. Vậy câu trả lời là "có".',
        titles=['Bên trên là mười ba chấm, bên dưới là bốn lá cờ, mỗi người có một mũi tên đến một lá cờ',
                'Bên trái ba người dẫn đến một câu trả lời, bên phải dẫn đến ba câu khác nhau',
                'Ba trục số: 1 và 2 cho 3, 5 và 6 cho 11, 9 và 10 cho 19',
                'Hai bảng tổng và tích của các lớp 0, 1, 2 và 3',
                'Một lưới các cặp số với những đường chéo, trên đó đánh dấu ba ngày',
                'Từ câu hỏi cho một người đến có hoặc không: nếu có thì quy tắc xác định tốt']),
}


def head(s, x, y, dx, dy, colour, size=10):
    n = hypot(dx, dy)
    c, d, w = dx / n, dy / n, size * .45
    s.poly([(x, y), (x - size * c - w * d, y - size * d + w * c), (x - size * c + w * d, y - size * d - w * c)], fill=colour)


def link(s, p, q, colour=INK, r=22, bend=0, width=2, size=10):
    """An arrow from the dot p to the dot q. It keeps the distance r from both, and bend makes it a curve."""
    n = hypot(q[0] - p[0], q[1] - p[1])
    cx, cy = (p[0] + q[0]) / 2 - (q[1] - p[1]) / n * bend, (p[1] + q[1]) / 2 + (q[0] - p[0]) / n * bend
    ends = []
    for x, y in (p, q):
        m = hypot(cx - x, cy - y)
        ends.append((x + (cx - x) / m * r, y + (cy - y) / m * r, (x - cx) / m, (y - cy) / m))
    (x1, y1, _, _), (x2, y2, dx, dy) = ends
    s.path(f'M{x1:.1f} {y1:.1f}Q{cx:.1f} {cy:.1f} {x2 - dx * size * .7:.1f} {y2 - dy * size * .7:.1f}', stroke=colour, width=width)
    head(s, x2, y2, dx, dy, colour, size)


def chip(s, x, y, n, colour, r=15):
    s.dot(x, y, colour, r)
    s.text(x, y + 5, n, '#fff', size=15 if r > 12 else 14, bold=True)


def quotient(t, num):
    s = Sheet(700, 330)
    s.text(14, 26, t['people'], at='start', bold=True)
    s.text(14, 306, t['guilds'], at='start', bold=True)
    s.text(686, 304, t['map'], at='end', size=15, italic=True)
    for k, g in enumerate(GUILDS):
        x = 145 + 136 * k
        for n in g:
            s.arrow(50 + 50 * n, 78, x + 6 * (n - 6) * .8, 220, COLOURS[k], 1.8, head=9)
        s.rect(x - 52, 226, 104, 50, LIGHT[k], INK, 1.8, r=3)
        s.text(x, 257, f'[{g[0]}]', size=20, bold=True)
        s.line(x - 52, 220, x - 52, 312, '#8a5a44', 4)
    for n in range(13):
        chip(s, 50 + 50 * n, 60, n, COLOURS[n % 4])
    return s


def ask(t, num):
    s = Sheet(700, 330)
    s.line(350, 14, 350, 316, PALE, 2)
    for x0, title, end, good in ((175, t['q1'], t['yes'], True), (525, t['q2'], t['no'], False)):
        s.text(x0, 32, title, size=18, bold=True)
        s.rect(x0 - 118, 52, 236, 66, LIGHT[3], INK, 1.6, r=8)
        for i, n in enumerate(GUILDS[3]):
            x = x0 + 78 * (i - 1)
            chip(s, x, 85, n, INK, 18)
            if good:
                s.arrow(x, 108, x0 + 24 * (i - 1), 196, INK, 2.2)
            else:
                s.arrow(x, 108, x, 196, INK, 2.2)
                s.rect(x - 26, 202, 52, 48, SAND, ORANGE, 2.4, r=8)
                s.text(x, 233, n % 3, size=21, bold=True)
        if good:
            s.rect(x0 - 62, 202, 124, 48, SAND, GREEN, 2.6, r=8)
            s.text(x0, 233, t['odd'], size=20, bold=True)
        s.text(x0, 290, end, GREEN if good else ORANGE, bold=True)
    return s


def lanes(t, num):
    s = Sheet(700, 330)
    x = {n: 40 + 32 * n for n in range(21)}
    for k, (a, b) in enumerate(((1, 2), (5, 6), (9, 10))):
        y = 76 + 106 * k
        s.line(20, y, 692, y, GREY, 1.4)
        for n in x:
            s.dot(x[n], y, LIGHT[n % 4], 6)
            if n not in (a, b, a + b):
                s.text(x[n], y + 26, n, '#777', size=14)
        for p, bend in ((a, -46), (b, -26)):
            if a + b - p > 2 or p == a:
                link(s, (x[p], y), (x[a + b], y), INK, 16, bend if a > 1 else -30, 1.8, 9)
            else:
                link(s, (x[p], y), (x[a + b], y), INK, 15, 0, 1.8, 6)
        for n in (a, b, a + b):
            chip(s, x[n], y, n, COLOURS[n % 4], 14)
        s.text(686, y - 38, f'{a} + {b} = {a + b}', at='end', bold=True)
    return s


def tables(t, num):
    s, u = Sheet(700, 300), 46
    for x0, rows, sign, words in ((92, ADD, '+', t['add']), (432, MUL, '·', t['mul'])):
        s.text(x0 + 2 * u, 26, words, size=17, bold=True)
        s.text(x0 - 24, 70, sign, size=22, bold=True)
        for j in range(4):
            s.text(x0 + (j + .5) * u, 68, f'[{j}]', COLOURS[j], bold=True)
            s.text(x0 - 24, 84 + (j + .5) * u + 6, f'[{j}]', COLOURS[j], bold=True)
        for i in range(4):
            for j in range(4):
                v = rows[i][j]
                s.rect(x0 + j * u, 84 + i * u, u, u, LIGHT[v], INK, 1)
                s.text(x0 + (j + .5) * u, 84 + (i + .5) * u + 6, f'[{v}]')
    return s


def book(t, num):
    s, u = Sheet(700, 412), 41
    x0, y0 = 190, 348

    def at(a, b):
        return x0 + a * u, y0 - b * u

    for d in range(-7, 8):
        p = [(a, a - d) for a in range(8) if 0 <= a - d <= 7]
        assert all(alike(p[0], q) for q in p)
        colour, width = (ORANGE, 5) if d == 2 else ((BLUE, 5) if d == -5 else ('#cfc8b8', 2))
        (x1, y1), (x2, y2) = at(*p[0]), at(*p[-1])
        s.line(x1 - 8, y1 + 8, x2 + 14, y2 - 14, colour, width)
        s.text(x2 + 24, y2 - 18, str(d).replace('-', '−'), colour if width > 2 else '#666', size=15, bold=width > 2)
    for a in range(8):
        s.text(at(a, 0)[0], y0 + 28, a, size=14)
        s.text(x0 - 22, at(0, a)[1] + 5, a, size=14)
        for b in range(8):
            s.dot(*at(a, b), INK, 3.5)
    s.text(x0 + 7 * u + 44, y0 + 28, t['days'], at='start', bold=True)
    s.text(x0 - 40, at(0, 7)[1] + 5, t['out'], at='end', bold=True)
    for (a, b), words, dx, dy, side in (((7, 5), t['mon'], 16, 22, 'start'), ((2, 0), t['tue'], 0, 50, 'middle'), ((2, 7), t['wed'], 16, 20, 'start')):
        x, y = at(a, b)
        s.dot(x, y, '#fff', 10)
        s.dot(x, y, INK, 7)
        if side == 'start':
            s.rect(x + dx - 4, y + dy - 14, 9 * len(words) + 6, 18, '#fff', None, r=3)
        s.text(x + dx, y + dy, words, at=side, size=15, bold=True)
    return s


def fork(t, num):
    s = Sheet(700, 370)
    s.rect(200, 14, 300, 42, SAND, INK, 1.6, r=9)
    s.text(350, 41, t['member'])
    s.arrow(350, 60, 350, 84)
    s.rect(150, 88, 400, 44, '#fffdf7', INK, 2.2, r=9)
    s.text(350, 116, t['same'], bold=True)
    s.arrow(250, 136, 180, 178)
    s.arrow(450, 136, 520, 178)
    s.text(190, 156, t['y'], GREEN, bold=True, at='end')
    s.text(510, 156, t['n'], ORANGE, bold=True, at='start')
    s.rect(30, 184, 300, 66, LIGHT[2], INK, 1.6, r=9)
    s.text(180, 211, t['well'])
    s.text(180, 235, t['well2'], bold=True)
    s.rect(370, 184, 300, 66, LIGHT[0], INK, 1.6, r=9)
    s.text(520, 223, t['bad'])
    s.rect(90, 288, 520, 66, LIGHT[1], INK, 1.6, r=9)
    s.text(350, 315, t['sums'])
    s.text(350, 339, t['sums2'])
    s.arrow(180, 284, 180, 256)
    return s


PICTURES = (quotient, ask, lanes, tables, book, fork)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
