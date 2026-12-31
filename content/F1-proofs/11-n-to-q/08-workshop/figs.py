"""The five pictures of the workshop of F1 11: seven houses, a draw from the cup, the crease, three walks, the last gate."""
from math import cos, hypot, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import walk

GREEN, RED, ROOF = '#4d7c5a', '#b3261e', '#e2a27c'
TEXT = {
    'en': dict(start='start', out='two colours: both go out', back='one colour: both go back', have='have', owe='owe', first='the first sheet', second='the second sheet', crease='the crease', walks=['1 : 7', '1 : 8', '1 : 12'], ends=['a ring', 'the end', 'a loop'], chalk=['No fraction', 'has the square 2.'],
               titles=['Seven houses in a circle, with the numbers 0 to 6. House 1 is marked as the start', 'A cup with nine black and five white beans. A black and a white bean go into a saucer, two black ones go back',
                       'A sheet with its short edge folded onto the long edge, so that a crease runs across. A second sheet lies with its long edge along the crease',
                       'Three walks. For 7 the walk goes through six houses and back. For 8 it goes 1, 2, 4, 0. For 12 it goes 1, 10, 4 and stays at 4', 'A high gate covered with lines of chalk. Alice lifts her hand to the lines, and Oliver holds a board under his arm']),
    'vi': dict(start='xuất phát', out='khác màu: cả hai ra đĩa', back='cùng màu: cả hai trở lại', have='có', owe='nợ', first='tờ thứ nhất', second='tờ thứ hai', crease='nếp gấp', walks=['1 : 7', '1 : 8', '1 : 12'], ends=['vòng tròn', 'dừng lại', 'thòng lọng'], chalk=['Không phân số nào', 'có bình phương bằng 2.'],
               titles=['Bảy ngôi nhà xếp thành vòng, mang số 0 đến 6. Nhà số 1 được đánh dấu là chỗ xuất phát', 'Một cái cốc có chín hạt đậu đen và năm hạt trắng. Một hạt đen và một hạt trắng ra đĩa, hai hạt đen trở lại',
                       'Một tờ giấy có cạnh ngắn gấp lên cạnh dài, tạo thành một nếp gấp chéo. Tờ thứ hai nằm với cạnh dài dọc theo nếp gấp',
                       'Ba đường đi. Với 7, đường đi qua sáu nhà rồi quay về. Với 8, đường đi là 1, 2, 4, 0. Với 12, đường đi là 1, 10, 4 rồi ở lại 4', 'Một cánh cổng cao phủ đầy những dòng phấn. Alice giơ tay về phía những dòng chữ, Oliver cắp một tấm biển']),
}


def house(s, x, y, name, on=False, k=1.0):
    s.rect(x - 15 * k, y - 8 * k, 30 * k, 24 * k, '#cfdcf5' if on else SAND, INK, 1.8)
    s.poly([(x - 20 * k, y - 8 * k), (x, y - 25 * k), (x + 20 * k, y - 8 * k)], ROOF, INK, 1.8)
    s.text(x, y + 11 * k, str(name), bold=True, size=15)


def ring_of(cx, cy, r, q):
    return lambda k: (cx + r * sin(2 * pi * k / q), cy - r * cos(2 * pi * k / q))


def seven(t, num):
    s, at = Sheet(700, 300), ring_of(350, 158, 112, 7)
    for k in range(7):
        house(s, *at(k), k, k == 1, 1.2)
    x, y = at(1)
    s.arrow(x + 112, y, x + 34, y, BLUE, 2.6)
    s.text(x + 120, y + 6, t['start'], BLUE, at='start', bold=True)
    return s


def bean(s, x, y, black, turn=0):
    s.add(f'<ellipse cx="{x:g}" cy="{y:g}" rx="13" ry="9" transform="rotate({turn} {x:g} {y:g})" fill="{INK if black else "#fff"}" stroke="{INK}" stroke-width="2"/>')


def cup(t, num):
    s = Sheet(700, 290)
    s.path('M60 70L80 250C82 262 218 262 220 250L240 70', '#fdfbf4', INK, 3)
    s.path('M236 104C290 100 288 190 226 190', 'none', INK, 6)
    spots = [(100, 238), (132, 244), (164, 240), (198, 236), (92, 210), (124, 216), (158, 212), (194, 208), (108, 184), (142, 188), (178, 180), (98, 156), (134, 160), (206, 178)]
    white = {1, 4, 7, 9, 11}
    for i, (x, y) in enumerate(spots):
        bean(s, x, y, i not in white, 25 * (i % 5) - 50)
    s.arrow(300, 110, 420, 78, GREEN, 2.8)
    s.add('<ellipse cx="545" cy="96" rx="100" ry="26" fill="#fdf6e6" stroke="#3b3a36" stroke-width="2.4"/>')
    bean(s, 520, 92, True, -20)
    bean(s, 566, 94, False, 15)
    s.text(545, 44, t['out'], GREEN, bold=True)
    bean(s, 520, 206, True, 10)
    bean(s, 556, 206, True, -30)
    s.arrow(496, 214, 330, 236, ORANGE, 2.8)
    s.text(545, 250, t['back'], ORANGE, bold=True)
    for x, key, black in ((80, 'have', True), (170, 'owe', False)):
        bean(s, x, 38, black)
        s.text(x + 22, 44, t[key], at='start')
    return s


def crease(t, num):
    """Sheet one: 210 x 297 at the scale .8, lying on its side. The short edge is folded up onto the long edge."""
    s, k = Sheet(700, 330), .82
    w, h = 297 * k, 210 * k
    x, y = 30, 90
    s.rect(x, y, w, h, SAND, INK, 2)
    s.path(f'M{x} {y}L{x + h} {y + h}L{x} {y + h}Z', '#fff', GREY, 1.4, extra='stroke-dasharray="6 5"')
    s.poly([(x, y), (x + h, y), (x + h, y + h)], '#e6dcc4', INK, 1.6)
    s.line(x, y, x + h, y + h, RED, 4)
    s.text(x + w / 2, y - 16, t['first'], bold=True)
    s.text(x + 10, y + h - 14, t['crease'], RED, at='start', bold=True)
    u = 2**-.5                                               # the crease once more, with the second sheet along it
    x0, y0, c = 368, 318 - h, h / u
    a, b = (x0, y0), (x0 + h, y0 + h)
    s.poly([a, b, (x0, y0 + h)], '#fff', GREY, 1.4)
    s.poly([a, b, (b[0] + h * u, b[1] - h * u), (a[0] + h * u, a[1] - h * u)], '#cfdcf5', BLUE, 2)
    s.line(*a, *b, RED, 4)
    s.text(x0 + h * .5 + h * u / 2, y0 + h * .5 - h * u / 2 + 5, t['second'], BLUE, bold=True)
    assert abs(c - w) < .02 * 1.5
    return s


def walks(t, num):
    s = Sheet(700, 320)
    for i, q in enumerate((7, 8, 12)):
        cx, r = (118, 346, 570)[i], 84 if q < 12 else 90
        at = ring_of(cx, 160, r, q)
        path = walk(q)[0]
        for a, b in zip(path[:-1], path[1:], strict=True):
            (x1, y1), (x2, y2) = at(a), at(b)
            if a == b:
                s.path(f'M{x1 + 14} {y1 - 6}C{x1 + 48} {y1 - 34} {x1 + 50} {y1 + 36} {x1 + 22} {y1 + 14}', 'none', BLUE, 2.4)
                s.arrow(x1 + 27, y1 + 17, x1 + 14, y1 + 9, BLUE, 2.4)
                continue
            d = hypot(x2 - x1, y2 - y1)
            ux, uy = (x2 - x1) / d, (y2 - y1) / d
            s.arrow(x1 + 18 * ux, y1 + 18 * uy, x2 - 20 * ux, y2 - 20 * uy, BLUE, 2.4)
        for n in range(q):
            house(s, *at(n), n, n in path, .84 if q < 12 else .72)
        s.text(cx, 30, t['walks'][i], bold=True, size=19)
        s.text(cx, 300, t['ends'][i], (BLUE, GREEN, RED)[i], bold=True)
    return s


def gate(t, num):
    s = Sheet(700, 330)
    s.line(20, 312, 680, 312, GREY, 2)
    s.line(20, 296, 150, 296, INK, 5)
    for x in (34, 74, 114):
        s.rect(x, 299, 22, 9, '#c9b68f', INK, 1.2)
    s.rect(196, 26, 30, 286, '#b9ae97', INK, 2)
    s.rect(474, 26, 30, 286, '#b9ae97', INK, 2)
    s.path('M226 312V70C290 20 410 20 474 70V312Z', '#4d5a52', INK, 2.4)
    for i, words in enumerate(t['chalk']):
        s.text(248, 98 + 24 * i, words, '#f4f1e6', at='start', italic=True, size=17)
    for i in range(2, 8):
        y, n = 92 + 24 * i, (190, 206, 150, 196, 172, 206, 120, 160)[i]
        faint = i in (3, 6)
        x, d = 248, 'M248 ' + str(y)
        while x < 248 + n:
            d += f'q5 {-9 if x % 3 else -6} 9 0t9 0'
            x += 18
            if (x // 18 + i) % 4 == 0:
                d += 'm9 0'
                x += 9
        s.path(d, 'none', '#8d988f' if faint else '#f4f1e6', 2.4)
    s.rect(432, 276, 15, 15, 'none', '#f4f1e6', 2.2)
    s.add(kit.person('alice', 548, 312, 1.2, -1, 58))
    s.add(kit.person('oliver', 644, 312, 1.2, -1))
    s.add('<rect x="604" y="236" width="84" height="30" rx="2" transform="rotate(-6 646 251)" fill="#d9b98a" stroke="#3b3a36" stroke-width="2"/>')
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((seven, cup, crease, walks, gate), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
