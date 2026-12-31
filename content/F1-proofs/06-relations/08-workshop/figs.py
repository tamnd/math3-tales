"""The six pictures of the workshop of F1 Chapter 6, drawn from the buttons and the arrows of sums.py."""
from math import cos, hypot, pi, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BUTTONS, FIRST, SIZES

FILL = dict(white='#fffdf7', blue='#6f9fd0', brown='#a8764c', silver='#c9ced4')
MAYOR = ('magnus', dict(h=136, coat='#7a3b2e', hair='#8a8078'))
KEEPER = ('edmund', dict(coat='#5a6a4a', hair='#8a8078'))
RED = '#b3261e'
DRAWING = [(1, 1), (2, 2), (3, 3), (1, 2), (2, 3)]
WEAR = [('left sock', 95, 235), ('trousers', 235, 235), ('right sock', 375, 235), ('shirt', 575, 235), ('left shoe', 150, 75), ('right shoe', 320, 75), ('coat', 575, 75)]
TEXT = {
    'en': dict(
        drawer='the drawer', coat="the mayor's coat", colour='the same colour', holes=['the same number', 'of holes'], two=['the same colour', 'and the same', 'number of holes'], count=['3 classes', '2 classes', '5 classes'],
        rows=['the same colour or the same number of holes', 'widths that differ by at most 1 mm'], why=['colour', 'holes'], no='do not belong together', mm='mm', row='row', column='column',
        wear={'left sock': 'left sock', 'trousers': 'trousers', 'right sock': 'right sock', 'shirt': 'shirt', 'left shoe': 'left shoe', 'right shoe': 'right shoe', 'coat': 'coat'}, up='later', down='first', step='step 15', square='the square',
        titles=['An open drawer full of buttons, twelve buttons on a table, and a coat with five silver buttons and a loose thread',
                'The twelve buttons on saucers, three times: three saucers by colour, two by holes, five by both',
                'Three buttons in a chain, and four buttons of 12 to 15 millimetres in a chain, each with a crossed line from first to last',
                'Three numbered buttons with three loops and two arrows, and beside them a table with three rows and three columns',
                'A Hasse diagram of clothes: socks, trousers and shirt below, shoes and coat above',
                'A staircase with a lamp on each step that goes up into a cloud, and the keeper of the lamps at its foot']),
    'vi': dict(
        drawer='ngăn kéo', coat='áo khoác của ông thị trưởng', colour='cùng màu', holes=['cùng số lỗ', ''], two=['cùng màu', 'và cùng số lỗ', ''], count=['3 lớp', '2 lớp', '5 lớp'],
        rows=['cùng màu hoặc cùng số lỗ', 'bề ngang chênh nhau nhiều nhất 1 mm'], why=['màu', 'số lỗ'], no='không đi với nhau', mm='mm', row='hàng', column='cột',
        wear={'left sock': 'tất trái', 'trousers': 'quần', 'right sock': 'tất phải', 'shirt': 'áo sơ mi', 'left shoe': 'giày trái', 'right shoe': 'giày phải', 'coat': 'áo khoác'}, up='sau', down='trước', step='bậc 15', square='quảng trường',
        titles=['Ngăn kéo mở đầy cúc, mười hai chiếc cúc trên bàn, và cái áo khoác có năm chiếc cúc bạc với một mẩu chỉ thò ra',
                'Mười hai chiếc cúc trên đĩa, ba lần: ba đĩa theo màu, hai đĩa theo số lỗ, năm đĩa theo cả hai',
                'Ba chiếc cúc nối nhau, và bốn chiếc cúc rộng từ 12 đến 15 milimét nối nhau, mỗi hàng có một đường gạch chéo từ chiếc đầu đến chiếc cuối',
                'Ba chiếc cúc đánh số có ba cái vòng và hai mũi tên, bên cạnh là bảng ba hàng ba cột',
                'Biểu đồ Hasse của quần áo: tất, quần và áo sơ mi ở dưới, giày và áo khoác ở trên',
                'Cầu thang có đèn ở mỗi bậc, đi lên tận trong mây, và người giữ đèn ở dưới chân']),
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


def loop(s, p, angle, colour=INK, r=22, reach=52, width=2, size=10):
    """A loop at the dot p. The angle says to which side it hangs, in degrees against the clock from the right."""
    a, b = radians(angle + 32), radians(angle - 32)
    (x1, y1), (x2, y2) = ((p[0] + r * cos(t), p[1] - r * sin(t)) for t in (a, b))
    (u1, v1), (u2, v2) = ((p[0] + reach * 1.25 * cos(t), p[1] - reach * 1.25 * sin(t)) for t in (a, b))
    m = hypot(x2 - u2, y2 - v2)
    dx, dy = (x2 - u2) / m, (y2 - v2) / m
    s.path(f'M{x1:.1f} {y1:.1f}C{u1:.1f} {v1:.1f} {u2:.1f} {v2:.1f} {x2 - dx * size * .7:.1f} {y2 - dy * size * .7:.1f}', stroke=colour, width=width)
    head(s, x2, y2, dx, dy, colour, size)


def button(s, x, y, colour, holes, r=11.0):
    """One button with its middle at (x, y), with two or four holes."""
    s.dot(x, y, FILL[colour], r)
    s.ring(x, y, r, colour=INK, width=1.6, dash='')
    s.ring(x, y, r * .74, colour=GREY, width=1, dash='')
    d = r * .27
    for a, b in ([(-d, 0), (d, 0)] if holes == 2 else [(-d, -d), (d, -d), (-d, d), (d, d)]):
        s.dot(x + a, y + b, INK, max(1.5, r * .13))


def jacket(s, x, y, k=1.0, silver=False):
    """A coat seen from the front. With silver, it has the five buttons of the mayor and a loose thread at the top."""
    s.path(f'M{x - 22 * k:.1f} {y}L{x - 62 * k:.1f} {y + 22 * k:.1f}L{x - 76 * k:.1f} {y + 118 * k:.1f}L{x - 54 * k:.1f} {y + 122 * k:.1f}L{x - 44 * k:.1f} {y + 60 * k:.1f}L{x - 48 * k:.1f} {y + 185 * k:.1f}'
           f'L{x + 48 * k:.1f} {y + 185 * k:.1f}L{x + 44 * k:.1f} {y + 60 * k:.1f}L{x + 54 * k:.1f} {y + 122 * k:.1f}L{x + 76 * k:.1f} {y + 118 * k:.1f}L{x + 62 * k:.1f} {y + 22 * k:.1f}L{x + 22 * k:.1f} {y}L{x} {y + 26 * k:.1f}Z', '#7a3b2e', INK, 1.8)
    s.line(x, y + 26 * k, x, y + 185 * k, INK, 1.4)
    if silver:
        s.path(f'M{x + 10} {y + 40}q8 4 3 10q-4 5 4 10', stroke='#f3ecd9', width=2)
        for i in range(5):
            button(s, x + 12, y + 74 + 23 * i, 'silver', 4, 8.5)


def drawer(t, num):
    s = Sheet(700, 270)
    s.rect(18, 60, 170, 120, '#c79a6b', INK, 2, r=4)
    s.rect(28, 70, 150, 74, '#8a5a44', INK, 1.4, r=3)
    for i in range(24):
        kind = BUTTONS[i * 5 % 12]
        button(s, 42 + 24.2 * (i % 6) + 1.5 * (i % 4), 80 + 15.5 * (i // 6), *kind, 8.2)
    s.rect(18, 144, 170, 50, '#d8b184', INK, 2, r=4)
    s.dot(103, 169, INK, 6)
    s.text(103, 222, t['drawer'])
    s.path('M222 150a130 78 0 1 0 260 0a130 78 0 1 0 -260 0', SAND, INK, 2)
    spots = [(268, 128), (300, 178), (352, 108), (330, 145), (408, 194), (258, 165), (300, 105), (382, 142), (440, 140), (398, 106), (360, 188), (446, 172)]
    for (x, y), kind in zip(spots, BUTTONS, strict=True):
        button(s, x, y, *kind, 13)
    jacket(s, 585, 32, 1.0, True)
    s.text(585, 244, t['coat'])
    return s


def saucers(t, num):
    s = Sheet(700, 290)
    keys = [lambda b: b[0], lambda b: b[1], lambda b: b]
    names = [[t['colour']], t['holes'], t['two']]
    for i, key in enumerate(keys):
        y, words = 50 + 95 * i, [w for w in names[i] if w]
        for j, w in enumerate(words):
            s.text(16, y + 5 + 18 * (j - (len(words) - 1) / 2), w, at='start', size=15, bold=True)
        x = 148
        for value in dict.fromkeys(map(key, BUTTONS)):
            group = [b for b in BUTTONS if key(b) == value]
            w = 22 * len(group) + 32
            s.ring(x + w / 2, y + 4, w / 2, 30, GREY, 1.4, '')
            s.path(f'M{x} {y}a{w / 2} 27 0 1 0 {w} 0a{w / 2} 27 0 1 0 {-w} 0', PALE, INK, 1.8)
            for j, b in enumerate(group):
                button(s, x + w / 2 + 22 * (j - (len(group) - 1) / 2), y, *b, 9.8)
            x += w + 6
        s.text(x + 8, y + 6, t['count'][i], ORANGE, 'start', 15, True)
    return s


def chains(t, num):
    s = Sheet(700, 370)
    rows = [([('white', 2), ('white', 4), ('blue', 4)], [190, 350, 510], [24] * 3), ([('brown', 4)] * 4, [160, 290, 420, 550], [2 * w - 4 for w in SIZES])]
    for i, (row, xs, rs) in enumerate(rows):
        y = 80 + 200 * i
        s.text(350, y - 54, t['rows'][i], bold=True)
        for j, x in enumerate(xs[:-1]):
            s.line(x + rs[j] + 6, y, xs[j + 1] - rs[j + 1] - 6, y, BLUE, 4)
            middle = (x + rs[j] + xs[j + 1] - rs[j + 1]) / 2
            s.text(middle, y - 10, t['why'][j] if not i else '1 ' + t['mm'], BLUE, size=14)
        s.path(f'M{xs[0]} {y + rs[0] + 5}Q350 {y + 82} {xs[-1]} {y + rs[-1] + 5}', stroke=RED, width=2.4, extra=' stroke-dasharray="7 5"')
        c = y + 41 + (rs[0] + rs[-1] + 10) / 4
        s.line(341, c - 9, 359, c + 9, RED, 3.4)
        s.line(341, c + 9, 359, c - 9, RED, 3.4)
        s.text(350, c + 30, t['no'], RED, size=14)
        for x, b, r, w in zip(xs, row, rs, SIZES, strict=False):
            button(s, x, y, *b, r)
            if i:
                s.text(x, y - r - 8, f"{w} {t['mm']}", size=14)
    return s


def arrows(t, num):
    s = Sheet(700, 300)
    p = {1: (75, 215), 2: (175, 85), 3: (275, 215)}
    for a, b in DRAWING:
        if a == b:
            loop(s, p[a], {1: 200, 2: 90, 3: -20}[a], BLUE, 25, 54)
        else:
            link(s, p[a], p[b], ORANGE, 27, 0, 3, 13)
    for n, (x, y) in p.items():
        s.dot(x, y, SAND, 23)
        s.ring(x, y, 23, colour=INK, width=2, dash='')
        s.ring(x, y, 18, colour=GREY, width=1, dash='')
        s.text(x, y + 7, n, size=20, bold=True)
    x0, y0, k = 460, 70, 58
    s.text(x0 + 1.5 * k, 26, t['column'], GREY, size=15)
    s.text(x0 - 40, y0 + 1.5 * k + 5, t['row'], GREY, 'end', 15)
    for i in range(1, 4):
        s.text(x0 + k * (i - .5), y0 - 12, i, bold=True)
        s.text(x0 - 18, y0 + k * (i - .5) + 6, i, bold=True)
        for j in range(1, 4):
            on = (i, j) in DRAWING
            s.rect(x0 + k * (j - 1), y0 + k * (i - 1), k, k, (('#a9c8ec' if i == j else '#f3c79a') if on else '#fff'), INK, 1.6)
            s.text(x0 + k * (j - .5), y0 + k * (i - .5) + 7, int(on), INK if on else GREY, size=20, bold=on)
    return s


def garment(s, x, y, what):
    """A small drawing of one piece of clothing with its middle at (x, y)."""
    f = -1 if what.startswith('left') else 1
    if 'sock' in what:
        s.path(f'M{x - 9 * f} {y - 22}h{16 * f}v24l{14 * f} 9q{4 * f} 9 {-6 * f} 9h{-14 * f}q{-10 * f} -3 {-10 * f} -14z', '#a9c8ec', INK, 1.8)
        s.line(x - 9 * f, y - 14, x + 7 * f, y - 14, INK, 1.4)
    elif 'shoe' in what:
        s.path(f'M{x - 20 * f} {y - 12}h{17 * f}q{5 * f} 12 {24 * f} 14q{8 * f} 3 {6 * f} 12h{-47 * f}z', '#6b4632', INK, 1.8)
        s.line(x - 20 * f, y + 14, x + 27 * f, y + 14, INK, 3.4)
    elif what == 'trousers':
        s.poly([(x - 16, y - 24), (x + 16, y - 24), (x + 20, y + 22), (x + 5, y + 22), (x, y - 6), (x - 5, y + 22), (x - 20, y + 22)], fill='#8a8f98', stroke=INK, width=1.8)
    elif what == 'shirt':
        s.poly([(x - 9, y - 22), (x + 9, y - 22), (x + 30, y - 10), (x + 24, y + 2), (x + 16, y - 3), (x + 16, y + 22), (x - 16, y + 22), (x - 16, y - 3), (x - 24, y + 2), (x - 30, y - 10)], fill='#fffdf7', stroke=INK, width=1.8)
        s.line(x, y - 14, x, y + 22, GREY, 1.4)
    else:
        jacket(s, x, y - 25, .27)


def dressing(t, num):
    s = Sheet(700, 320)
    at = {what: (x, y) for what, x, y in WEAR}
    for a, b in FIRST:
        (x1, y1), (x2, y2) = at[a], at[b]
        s.line(x1, y1 - 40, x2, y2 + 54, INK, 2.4)
    for what, (x, y) in at.items():
        s.rect(x - 56, y - 38, 112, 90, SAND, INK, 1.8, r=9)
        garment(s, x, y - 6, what)
        s.text(x, y + 43, t['wear'][what], size=15, bold=True)
    s.arrow(676, 270, 676, 60, GREY, 1.8)
    s.text(676, 46, t['up'], GREY, size=14)
    s.text(676, 290, t['down'], GREY, size=14)
    return s


def stairs(t, num):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#dfe6ee')
    x, y, w, h, line, lamps = 190, 322, 40.0, 23.0, [(190, 345)], []
    for n in range(1, 23):
        y -= h if n > 1 else 0
        line += [(x, y), (x + w, y)]
        lamps.append((n, x + w / 2, y, w / 40))
        x, w, h = x + w, w * .93, h * .93
    s.poly([*line, (700, y), (700, 345)], fill='#cbbfae')
    s.path('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in line), stroke=INK, width=2)
    for n, a, b, k in lamps:
        s.line(a, b, a, b - 14 * k, INK, 2 * k + .4)
        s.rect(a - 5 * k, b - 26 * k, 10 * k, 12 * k, '#f7f3e6', INK, 1.2)
        s.poly([(a - 7 * k, b - 26 * k), (a, b - 32 * k), (a + 7 * k, b - 26 * k)], fill=INK)
        if n == 15:
            for j in range(10):
                q = 2 * pi * j / 10
                s.dot(a + 8 * cos(q), b + 18 + 8 * sin(q), [ORANGE, '#4d7c5a'][j % 2], 3.2)
            s.text(a + 16, b + 38, t['step'], at='start', size=14)
    for a, b, r in [(x - 70, y + 14, 24), (x - 30, y - 4, 32), (x + 12, y - 8, 36), (x + 50, y + 4, 34), (x - 8, y + 22, 28), (x + 34, y + 26, 28)]:
        s.dot(a, b, '#fffdf7', r)
    s.rect(0, 345, 700, 15, '#a59a86')
    s.line(0, 345, 700, 345, INK, 2)
    s.add(kit.person(KEEPER, 128, 346, .8, 1, 10))
    s.line(161, 280, 171, 274, '#c79a6b', 3)
    s.dot(172, 273, RED, 3)
    s.add(kit.person('alice', 66, 346, .8, 1, 35))
    s.add(kit.person(MAYOR, 26, 346, .8, 1))
    s.path('M17 282q8 14 17 0', stroke='#d9dde2', width=3)
    return s


PICTURES = [drawer, saucers, chains, arrows, dressing, stairs]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
