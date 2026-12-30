"""The seven pictures of G1 5.6: two machines, the knots, the lost place, the valley, the plane and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import double, square, third, valley

GREEN = '#3f8f5b'
TEXT = {
    'en': dict(
        readers='readers', shelf='shelf', machine=('the squaring', 'machine x²'), ordered='the ordered piece', home='their owners', own='the owners of the books', order='order: from', to='to', all='everybody', far='no end',
        west='far west', east='far east', knot='knot', lost='0 is empty', kept='0 has a book', closed='closed', notclosed='not closed', height='height', house='house', low='lowest: 2 m',
        piece='no higher than the house', none='no lowest place', disc='order: 0 to 9', place='order: only x = 2', column='the column never ends', full='a disc with its edge',
        road=[('An order', 'a piece of the shelf'), ('The owners', 'a compact piece?'), ('Every order', 'one proves nothing'),
              ('The knot', 'far goes far'), ('Closed', 'no place is lost'), ('The valley', 'a lowest place')],
        titles=['Arrows from the readers -3 to 3 through the squaring machine to the shelf from 0 to 9. The arrows of 1 and -1 meet at 1, those of 2 and -2 at 4, those of 3 and -3 at 9',
                'The bell curve of the third machine twice. The order from 0.1 to 1 has the owners from -3 to 3, the order from 0 to 1 has all readers as owners',
                'Rings with knots. The squaring machine sends west and east to the same arc near the knot, the doubling machine sends the west near to 0',
                'The curve of the doubling machine with an empty place 0 on the shelf, and the curve of the squaring machine with a full place 0',
                'A valley with a house at height 11, lowest at place 3 and height 2, and beside it the curve of the doubling machine that sinks for ever',
                'A disc of radius 3 as the owners of the order from 0 to 9, and an endless column as the owners of one place']),
    'vi': dict(
        readers='độc giả', shelf='kệ sách', machine=('cỗ máy bình', 'phương x²'), ordered='đoạn phải trả', home='chủ sách', own='chủ của những cuốn sách', order='lệnh trả: từ', to='đến', all='tất cả', far='không dứt',
        west='tít phía tây', east='tít phía đông', knot='nút thắt', lost='chỗ 0 trống', kept='chỗ 0 có sách', closed='đóng', notclosed='không đóng', height='độ cao', house='nhà', low='thấp nhất: 2 m',
        piece='ngang hoặc thấp hơn nhà', none='không có chỗ thấp nhất', disc='lệnh trả: từ 0 đến 9', place='lệnh trả: chỉ x = 2', column='cột không bao giờ hết', full='hình tròn có viền',
        road=[('Một lệnh trả', 'một đoạn kệ'), ('Những người chủ', 'có compact không?'), ('Mọi lệnh trả', 'một lệnh chưa đủ'),
              ('Nút thắt', 'ở xa thì đi xa'), ('Tập đóng', 'không mất chỗ nào'), ('Thung lũng', 'có chỗ thấp nhất')],
        titles=['Mũi tên từ các độc giả -3 đến 3 qua cỗ máy bình phương tới đoạn kệ từ 0 đến 9. Mũi tên của 1 và -1 gặp nhau ở 1, của 2 và -2 ở 4, của 3 và -3 ở 9',
                'Đường cong hình chuông của cỗ máy thứ ba, vẽ hai lần. Trả đoạn từ 0,1 đến 1 thì chủ là -3 đến 3, trả đoạn từ 0 đến 1 thì chủ là tất cả',
                'Những chiếc vòng có nút thắt. Cỗ máy bình phương gửi tây và đông tới cùng một cung gần nút thắt, cỗ máy lũy thừa gửi phía tây về gần 0',
                'Đường cong của cỗ máy lũy thừa với chỗ 0 trống trên kệ, và đường cong của cỗ máy bình phương với chỗ 0 có sách',
                'Thung lũng có ngôi nhà ở độ cao 11, thấp nhất ở chỗ 3 với độ cao 2, bên cạnh là đường cong của cỗ máy lũy thừa tụt mãi',
                'Hình tròn bán kính 3 là chủ của đoạn từ 0 đến 9, và một cột vô tận là chủ của đúng một chỗ']),
}


def minus(v):
    return str(v).replace('-', '−')


def machine(t, num):
    s = Sheet(700, 320)
    def top(x):
        return 350 + 62 * x
    def low(y):
        return 62 + 58 * y
    s.rect(14, 98, 672, 116, SAND, INK, 2, r=10)
    for i, words in enumerate(t['machine']):
        s.text(26, 126 + 22 * i, words, at='start', bold=True)
    s.line(20, 60, 680, 60, INK, 3)
    s.line(20, 260, 680, 260, INK, 3)
    s.line(top(-3), 60, top(3), 60, ORANGE, 9)
    s.line(low(0), 260, low(9), 260, ORANGE, 9)
    for x in range(-3, 4):
        s.arrow(top(x), 68, low(x * x), 250, BLUE if x > 0 else GREEN if x < 0 else INK, 2)

    for x in range(-5, 6):
        s.line(top(x), 53, top(x), 67, INK, 2)
        s.text(top(x), 44, minus(x), size=15)
    for y in range(11):
        s.line(low(y), 253, low(y), 267, INK, 2)
        s.text(low(y), 286, str(y), size=15)
    for x in (top(-3), top(3), low(0), low(9)):
        s.dot(x, 60 if x in (top(-3), top(3)) else 260, INK, 6)
    s.text(350, 20, f"{t['readers']}: {t['own']}", bold=True)
    s.text(350, 312, f"{t['shelf']}: {t['ordered']}", bold=True)
    return s


def bell(t, num):
    s = Sheet(700, 316)
    for cx, least in ((180, .1), (525, 0)):
        base, u, v = 230, 30, 150
        def at(x, y, cx=cx, base=base, u=u, v=v):
            return cx + u * x, base - v * y
        s.rect(cx - 155, base - v, 310, v * (1 - least), ORANGE, opacity=.2)
        s.line(cx - 155, base, cx + 155, base, INK, 2)
        s.line(cx, base + 6, cx, base - v - 20, GREY, 1.5)
        reach = 3 if least else 5.1
        s.line(at(-reach, 0)[0], base, at(reach, 0)[0], base, ORANGE, 9)
        s.curve([at(x / 20, third(x / 20)) for x in range(-102, 103)], BLUE, 3)
        s.line(cx, base - v * least, cx, base - v, ORANGE, 7)
        s.text(cx + 12, base - v - 10, '1', at='start', size=15)
        if least:
            for x in (-3, 3):
                s.line(at(x, 0)[0], base, at(x, 0)[0], at(x, .1)[1], INK, 2)
                s.dot(at(x, 0)[0], base, INK, 6)
        else:
            s.arrow(cx + 130, base, cx + 166, base, ORANGE, 6, head=15)
            s.arrow(cx - 130, base, cx - 166, base, ORANGE, 6, head=15)
        for x in (-3, 0, 3):
            s.text(at(x, 0)[0], base + 26, minus(x), size=15)
        s.text(cx - 10, base - v - 10, t['shelf'], at='end', size=15)
        s.text(cx + 158, base + 26, t['readers'], at='end', size=15)
        s.text(cx, 28, f"{t['order']} {num(least)} {t['to']} 1", bold=True)
        s.text(cx, 284, f"{t['home']}: " + (f"−3 {t['to']} 3" if least else t['all']), bold=True)
        s.text(cx, 306, '' if least else t['far'], size=15)
    s.line(352, 40, 352, 290, PALE, 1.5)
    return s


def knots(t, num):
    s = Sheet(700, 330)
    def place(v, cx, cy, r):
        x, y = 2 * v / (v * v + 1), (v * v - 1) / (v * v + 1)
        return cx + r * x, cy - r * y
    def arc(vs, cx, cy, r, colour, width=10):
        s.curve([place(v, cx, cy, r) for v in vs], colour, width)
    far = [2 * 1.06 ** k for k in range(110)]
    for x0, name, f, west in ((10, 'x²', square, None), (360, '2ˣ', double, True)):
        a, b, cy, r = x0 + 78, x0 + 252, 160, 60
        s.text((a + b) / 2, 30, name, bold=True, size=20)
        for cx, below in ((a, t['readers']), (b, t['shelf'])):
            s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GREY}" stroke-width="3"/>')
            s.text(cx, 300, below, size=15)
        arc([-v for v in far], a, cy, r, GREEN)
        arc(far, a, cy, r, BLUE)
        if west:
            arc([f(-v) for v in far if v < 60], b, cy, r, GREEN)
            arc([f(v) for v in far if v < 60], b, cy, r, BLUE)
            s.path(f'M{a - 62} {cy - 26}C{a - 70} {cy + 130} {b - 60} {cy + 130} {b - 2} {cy + 76}', 'none', GREEN, 2, 1, 'stroke-dasharray="6 5"')
            s.arrow(b - 8, cy + 80, b + 4, cy + 71, GREEN, 2)
            s.text(b + 6, cy + 92, '0', bold=True)
        else:
            arc([f(v) for v in far], b, cy, r, BLUE, 14)
            arc([f(-v) for v in far], b, cy, r, GREEN, 5)
            s.path(f'M{a - 40} {cy - 58}C{a} {cy - 116} {b - 20} {cy - 116} {b + 12} {cy - 76}', 'none', GREEN, 2, 1, 'stroke-dasharray="6 5"')
            s.arrow(b + 6, cy - 84, b + 14, cy - 73, GREEN, 2)
            s.text(b, cy + 82, '0', bold=True)
        s.arrow(a + 70, cy, b - 70, cy, INK, 2.5)
        for cx in (a, b):
            s.dot(cx, cy - r, ORANGE, 10)
            s.add(f'<circle cx="{cx}" cy="{cy - r}" r="10" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    s.line(350, 40, 350, 300, PALE, 1.5)
    for x, colour, word in ((90, GREEN, t['west']), (290, BLUE, t['east']), (490, ORANGE, t['knot'] + ' ∞')):
        s.rect(x, 314, 24, 10, colour)
        s.text(x + 32, 324, word, at='start', size=15)
    return s


def edges(t, num):
    s = Sheet(700, 300)
    for cx, name, f, reach, full in ((180, '2ˣ', double, (-4.6, 1.75), False), (525, 'x²', square, (-1.85, 1.85), True)):
        base, u = 230, 48 if full else 34
        x0 = cx + (0 if full else 70)
        v = 48
        def at(x, y, x0=x0, base=base, u=u, v=v):
            return x0 + u * x, base - v * y
        s.line(cx - 150, base, cx + 150, base, BLUE, 6)
        s.arrow(cx + 120, base, cx + 162, base, BLUE, 5, head=14)
        s.arrow(cx - 120, base, cx - 162, base, BLUE, 5, head=14)
        s.line(x0, base, x0, 60, ORANGE, 7)
        s.arrow(x0, 80, x0, 44, ORANGE, 6, head=15)
        a, b = reach
        s.curve([at(a + (b - a) * k / 60, f(a + (b - a) * k / 60)) for k in range(61)], INK, 2.5)
        s.dot(x0, base, ORANGE if full else INK, 9)
        if not full:
            s.dot(x0, base, '#fff', 6)
        s.text(cx, 28, name, bold=True, size=20)
        s.text(x0, base + 28, t['kept'] if full else t['lost'], bold=True)
        s.text(x0 - 14, 52, f"{t['shelf']}: " + (t['closed'] if full else t['notclosed']), at='end', size=15, bold=True)
        s.text(cx - 150, base - 12, t['readers'], at='start', size=15)
    s.line(352, 40, 352, 280, PALE, 1.5)
    return s


def low(t, num):
    s = Sheet(700, 330)
    base, u, v = 280, 42, 17
    def at(x, y):
        return 92 + u * x, base - v * y
    pts = [at(k / 20, valley(k / 20)) for k in range(-11, 132)]
    s.poly([(pts[0][0], base), *pts, (pts[-1][0], base)], '#cfe0c3', None)
    s.curve(pts, GREEN, 3.5)
    s.line(at(-1, 0)[0], base, at(7, 0)[0], base, INK, 2)
    s.line(at(0, 0)[0], base, at(6, 0)[0], base, ORANGE, 9)
    s.line(*at(0, 11), *at(6, 11), ORANGE, 2, '6 5')
    for x in (0, 6):
        s.dot(at(x, 0)[0], base, INK, 6)
        s.line(at(x, 0)[0], base, *at(x, 11), GREY, 1.3, '3 5')
    for x in (0, 3, 6):
        s.text(at(x, 0)[0], base + 26, str(x), size=15)
    x, y = at(0, 11)
    s.poly([(x - 14, y), (x - 14, y - 18), (x, y - 32), (x + 14, y - 18), (x + 14, y)], '#c9566b', INK, 1.8)
    s.text(x + 22, y - 14, f"{t['house']}: 11 m", at='start', bold=True)
    x, y = at(3, 2)
    s.dot(x, y, ORANGE, 7)
    s.add(kit.person('oliver', x, y - 4, .5, 1, 60))
    s.text(x, y - 76, t['low'], size=15)
    s.text(at(3, 0)[0], 324, t['piece'], bold=True)
    s.line(430, 40, 430, 300, PALE, 1.5)
    def right(x, y):
        return 600 + 26 * x, base - 60 * y
    s.line(448, base, 684, base, INK, 2)
    s.curve([right(k / 20, double(k / 20)) for k in range(-116, 37)], BLUE, 3.5)
    for k in (0, -1, -2, -3):
        x, y = right(k, double(k))
        s.line(x, base, x, y, GREY, 1.3, '3 5')
        s.dot(x, y, INK, 4.5)
    s.arrow(500, base - 26, 452, base - 14, ORANGE, 2.5)
    s.text(600, base + 26, '0', size=15)
    s.text(566, 30, '2ˣ', bold=True, size=20)
    s.text(566, 324, t['none'], bold=True)
    return s


def plane(t, num):
    s = Sheet(700, 330)
    for cx in (180, 520):
        s.rect(cx - 150, 44, 300, 236, SAND, None, opacity=.6)
        s.line(cx - 150, 162, cx + 150, 162, GREY, 1.3)
        s.line(cx, 44, cx, 280, GREY, 1.3)
    cx, u = 180, 30
    for k in (1, 2):
        s.ring(cx, 162, u * k, colour=ORANGE, width=1.3, dash='')
    s.add(f'<circle cx="{cx}" cy="162" r="{3 * u}" fill="{ORANGE}" fill-opacity=".25" stroke="{INK}" stroke-width="3"/>')
    s.line(cx, 162, cx + 3 * u * cos(-pi / 5), 162 + 3 * u * sin(-pi / 5), INK, 2)
    s.text(cx + 34, 128, '3', bold=True)
    s.text(cx, 28, 'x² + y²', bold=True, size=18)
    s.text(cx, 302, t['disc'], size=15)
    s.text(cx, 324, t['full'], bold=True)
    cx = 520
    x = cx + 2 * u
    s.line(x, 64, x, 280, ORANGE, 7)
    s.arrow(x, 70, x, 34, ORANGE, 6, head=15)
    s.arrow(x, 256, x, 288, ORANGE, 6, head=15)
    s.dot(x, 162, INK, 7)
    s.text(x + 14, 184, '2', bold=True)
    s.text(cx - 40, 28, '(x, y) ↦ x' if t['to'] == 'to' else '(x; y) ↦ x', bold=True, size=18)
    s.text(cx, 306, t['place'], size=15)
    s.text(cx, 326, t['column'], bold=True)
    return s


def way(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    titles = [*t['titles'], ' '.join(a for a, _ in t['road'])]
    for i, (picture, title) in enumerate(zip((machine, bell, knots, edges, low, plane, way), titles, strict=True), 1):
        picture(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
