"""The seven pictures of N2 5.2, drawn from the machine in sums.py."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALL, DIALS, HERE, ONE, QUIET, TWO, WHEELS, det

GREEN, WALL, WOOD = '#398d76', '#eef2ea', '#c9a87c'
KEEPER = ('clara', dict(coat='#3f6f63', hair='#b9b2a4'))
TEXT = {
    'en': dict(
        sep=',', handle='handle', wheel='wheel', dial='dial', bell='bell from 10',
        first='first part', second='second part', read='read at', handles='handles', wheels='wheels', dials='dials',
        unit='unit: 0.01', left='turn left', right='turn right', area='area',
        rings='the bell rings', quiet='the bell is quiet', p='dial 1 shows 10', q='dial 2 shows 7', step='step',
        road=[('Eight ways', 'multiply and add'), ('Row times column', 'all ways in one product'), ('Second table', 'read at the wheels'),
              ('Sizes', 'do they fit?'), ('Determinants', 'areas multiply'), ('The way back', 'the inverse matrix')],
        titles=['A machine with two handles, two toothed wheels and two dials that show 10 and 7. A striped jumper hangs over the bell. Beside it stand Alice, the keeper and Oliver',
                'Two handles, two wheels and two dials, joined by eight lines with the slopes 1, 2, 4, 1 and 2, 1, 5, 1. The two ways from handle 1 to dial 1 are coloured',
                'The matrix with the rows 2, 5 and 1, 1 times the matrix with the rows 1, 4 and 2, 1. The first row and the first column are coloured and give 12',
                'The handles at (1, 2), the wheels at (5, 2), the dials at (10, 7). The first table hangs at the first pair, the second table at the second pair',
                'A small square, a parallelogram of area 7 and a long parallelogram of area 21, all in the same scale',
                'A map of the handles near (1, 2). A step goes from there to (0.95, 2.03) along the line on which dial 2 shows 7, to the quiet side of the line of 10',
                'Six steps: eight ways, row times column, second table, sizes, determinants, the way back']),
    'vi': dict(
        sep=';', handle='tay quay', wheel='bánh răng', dial='mặt số', bell='reo từ 10',
        first='phần thứ nhất', second='phần thứ hai', read='đọc tại', handles='hai tay quay', wheels='hai bánh răng', dials='hai mặt số',
        unit='đơn vị: 0,01', left='quay trái', right='quay phải', area='diện tích',
        rings='chuông reo', quiet='chuông im', p='mặt số 1 chỉ 10', q='mặt số 2 chỉ 7', step='bước nhích',
        road=[('Tám đường', 'nhân rồi cộng'), ('Hàng nhân cột', 'mọi đường, một tích'), ('Bảng thứ hai', 'đọc tại bánh răng'),
              ('Kích thước', 'có khớp không?'), ('Định thức', 'diện tích nhân lên'), ('Đường về', 'ma trận nghịch đảo')],
        titles=['Cỗ máy có hai tay quay, hai bánh răng, hai mặt số chỉ 10 và 7. Một chiếc áo len kẻ trùm lên chuông. Bên cạnh là Alice, bác giữ cáp và Oliver',
                'Hai tay quay, hai bánh răng, hai mặt số nối với nhau bằng tám đoạn có độ dốc 1, 2, 4, 1 và 2, 1, 5, 1. Hai đường từ tay quay 1 đến mặt số 1 được tô màu',
                'Ma trận có hàng 2, 5 và 1, 1 nhân ma trận có hàng 1, 4 và 2, 1. Hàng đầu và cột đầu được tô màu, cho kết quả 12',
                'Tay quay ở (1; 2), bánh răng ở (5; 2), mặt số ở (10; 7). Bảng thứ nhất gắn với cặp thứ nhất, bảng thứ hai gắn với cặp thứ hai',
                'Một hình vuông nhỏ, một hình bình hành diện tích 7 và một hình bình hành dài diện tích 21, vẽ cùng một tỉ lệ',
                'Bản đồ tay quay quanh điểm (1; 2). Bước nhích đi đến (0,95; 2,03) dọc theo đường mà mặt số 2 chỉ 7, sang phía chuông im của đường số 10',
                'Sáu bước: tám đường, hàng nhân cột, bảng thứ hai, kích thước, định thức, đường về']),
}


def gear(s, x, y, r, colour, teeth=16):
    pts = []
    for k in range(teeth):
        for d, q in ((-.3, 1), (-.18, 1.16), (.18, 1.16), (.3, 1)):
            a = 2 * pi * (k + d) / teeth
            pts.append((x + r * q * cos(a), y + r * q * sin(a)))
    s.poly(pts, colour, INK, 2)
    s.add(f'<circle cx="{x}" cy="{y}" r="{r * .62:.1f}" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')


def face(s, x, y, r, value, top=14):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    for k in range(top + 1):
        a = pi * (1.2 - 1.4 * k / top)
        s.line(x + r * .8 * cos(a), y - r * .8 * sin(a), x + r * .92 * cos(a), y - r * .92 * sin(a), ORANGE if k >= 10 and value == 10 else INK, 2)
    a = pi * (1.2 - 1.4 * value / top)
    s.arrow(x, y, x + r * .76 * cos(a), y - r * .76 * sin(a), ORANGE, 3, head=8)
    s.dot(x, y, INK, 4)


def scene(t, num):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, WALL)
    s.rect(0, 322, 700, 38, WOOD, opacity=.6)
    s.rect(118, 96, 380, 226, '#e7ddca', INK, 2.5, 10)
    for k, y in enumerate((150, 262)):
        s.line(150, y, 430, 150 if k == 0 else 262, GREY, 4)
        s.line(150, y, 430, 262 if k == 0 else 150, GREY, 2)
        s.line(150, y, 150, y - 34, INK, 7)
        s.line(150, y - 34, 122, y - 34, INK, 7)
        s.dot(118, y - 34, ORANGE, 9)
        s.dot(150, y, INK, 8)
        gear(s, 285, y, 38, (BLUE, GREEN)[k])
        s.text(285, y + 7, num(WHEELS[k]), size=20, bold=True)
        face(s, 430, y, 44, DIALS[k])
        s.text(430, y + 34, num(DIALS[k]), size=17, bold=True)
        s.text(168, y - 18, num(HERE[k]), at='start', size=19, bold=True)
    # the bell on the machine, and the jumper over it
    s.path('M408 92C410 52 418 38 430 36C442 38 450 52 452 92Z', '#e3b23c', INK, 2)
    s.dot(430, 94, INK, 5)
    s.path('M404 78L412 34Q430 22 448 34L456 78Z', '#2f6f8f', INK, 1.5)
    for d in (42, 54, 66):
        s.line(411 - (d - 42) * .2, d, 449 + (d - 42) * .2, d, '#fff', 3.5)
    s.path('M412 36L386 62L394 70L409 56Z', '#2f6f8f', INK, 1.5)
    s.path('M448 36L474 62L466 70L451 56Z', '#2f6f8f', INK, 1.5)
    for side in (-1, 1):
        for r in (62, 76):
            s.path(f'M{430 + side * r} {44}q{side * 8} 16 0 34', stroke=ORANGE, width=3)
    s.text(530, 50, t['bell'], at='start', size=17, bold=True)
    s.add(kit.person('alice', 62, 344, 1.25, 1, 32), kit.person(KEEPER, 562, 344, 1.15, -1, 62), kit.person('oliver', 644, 344, 1.25, -1, 12))
    return s


def name(s, x, y, w, words, value, colour=INK):
    s.rect(x - w / 2, y - 31, w, 62, SAND if colour == INK else '#fff', colour, 2.5, 9)
    s.text(x, y - 5, words, bold=True)
    s.text(x, y + 19, value, size=16)


def ways(t, num):
    s = Sheet(700, 320)
    xs, ys = (80, 350, 620), (80, 240)
    w = 124

    def link(a, i, j, slope, colour):
        x1, y1, x2, y2 = xs[a] + w / 2 + 3, ys[j], xs[a + 1] - w / 2 - 3, ys[i]
        s.arrow(x1, y1, x2, y2, colour, 4 if colour != GREY else 2, head=12)
        q = .5 if i == j else .25
        x, y = x1 + (x2 - x1) * q, y1 + (y2 - y1) * q
        s.rect(x - 15, y - 14, 30, 28, '#fff', colour, 1.5, 5)
        s.text(x, y + 6, num(slope), size=18, bold=True)
    for pick in (GREY, BLUE, ORANGE):
        for i in range(2):
            for j in range(2):
                for a, m in enumerate((ONE, TWO)):
                    colour = (ORANGE, BLUE)[i if a == 0 else j] if (j == 0 if a == 0 else i == 0) else GREY
                    if colour == pick:
                        link(a, i, j, m[i][j], colour)
    for k in range(2):
        name(s, xs[0], ys[k], w, f"{t['handle']} {k + 1}", f"{'xy'[k]} = {HERE[k]}")
        name(s, xs[1], ys[k], w, f"{t['wheel']} {k + 1}", f"{'uv'[k]} = {WHEELS[k]}", (ORANGE, BLUE)[k])
        name(s, xs[2], ys[k], w, f"{t['dial']} {k + 1}", f"{'pq'[k]} = {DIALS[k]}")
    return s


def product(t, num):
    s = Sheet(700, 264)
    tops = 72

    def cells(m):
        return [[num(v) for v in row] for row in m]
    s.matrix(112, tops, cells(TWO), 60, 44, lambda i, j: ((ORANGE, BLUE)[j], .35) if i == 0 else (SAND, 1))
    s.text(266, tops + 52, '·', size=26, bold=True)
    s.matrix(300, tops, cells(ONE), 60, 44, lambda i, j: ((ORANGE, BLUE)[i], .35) if j == 0 else (SAND, 1))
    s.text(460, tops + 54, '=', size=24, bold=True)
    s.matrix(500, tops, cells(ALL), 60, 44, lambda i, j: (GREEN, .4) if i == j == 0 else (SAND, 1))
    for i in range(2):
        s.text(98, tops + 28 + 49 * i, f"{t['dial']} {i + 1}", at='end', size=15)
    s.text(330, 48, f"{t['handle']} 1", size=15)
    s.text(395, 28, f"{t['handle']} 2", size=15)
    s.line(395, 34, 395, 60, GREY, 1.2)
    s.text(142, 48, f"{t['wheel']} 1", size=15)
    s.text(207, 28, f"{t['wheel']} 2", size=15)
    s.line(207, 34, 207, 60, GREY, 1.2)
    y = 216
    s.cell(232, y - 20, 62, 36, '2 · 1', ORANGE, .35)
    s.text(310, y + 5, '+', size=20)
    s.cell(326, y - 20, 62, 36, '5 · 2', BLUE, .35)
    s.text(406, y + 5, '=', size=20)
    s.cell(424, y - 20, 50, 36, '12', GREEN, .4, bold=True)
    return s


def places(t, num):
    s = Sheet(700, 290)
    pairs = [(t['handles'], HERE, 90), (t['wheels'], WHEELS, 350), (t['dials'], DIALS, 610)]
    for k, (words, pair, x) in enumerate(pairs):
        s.rect(x - 68, 28, 136, 72, SAND if k != 1 else '#fff', INK if k != 1 else BLUE, 2.5, 9)
        s.text(x, 56, words, bold=True)
        s.text(x, 84, f"({pair[0]}{t['sep']} {pair[1]})", size=19, bold=True)
        if k < 2:
            s.arrow(x + 72, 64, x + 188, 64, INK, 3)
            s.text(x + 130, 46, t['first' if k == 0 else 'second'], size=14)
    for k, (m, colour) in enumerate(((ONE, ORANGE), (TWO, BLUE))):
        x = pairs[k][2]
        s.line(x, 104, x, 160, colour, 2.5, '5 5')
        s.matrix(x - 55, 176, [[num(v) for v in row] for row in m], 52, 40, lambda i, j, c=colour: (c, .2))
        s.text(x + 82, 210, t['read'], at='start', size=15)
        s.text(x + 82, 232, f"({pairs[k][1][0]}{t['sep']} {pairs[k][1][1]})", at='start', size=17, bold=True)
        s.text(x + 14, 142, f'J{"₁₂"[k]}', at='start', size=19, bold=True)
    return s


def fields(t, num):
    s, u = Sheet(700, 250), 17
    for k, (m, x) in enumerate((([[1, 0], [0, 1]], 50), (ONE, 142), (ALL, 260))):
        y = 170
        a, b = (m[0][0], m[1][0]), (m[0][1], m[1][1])

        def at(c, d, x=x, y=y, a=a, b=b):
            return x + u * (c * a[0] + d * b[0]), y - u * (c * a[1] + d * b[1])
        s.poly([at(0, 0), at(1, 0), at(1, 1), at(0, 1)], SAND, INK, 1.5)
        for c, d, colour in ((1, 0, ORANGE), (0, 1, BLUE)):
            s.arrow(*at(0, 0), *at(c, d), colour, 3, head=8 if k else 6)
        mid = {0: 58, 1: 184, 2: 470}[k]
        s.text(mid, 202, f"{t['area']} {num(abs(det(m)))}", bold=True)
        s.text(mid, 226, t['left'] if det(m) > 0 else t['right'], size=15)
    s.size(50, 40, 50 + u, 40)
    s.text(78, 45, t['unit'], at='start', size=15)
    return s


def bell(t, num):
    s, u = Sheet(700, 392), 2200
    x0, y0 = 150, 330

    def p(x, y):
        return x0 + (x - .9) * u, y0 - (y - 1.95) * u

    def ten(y):  # the x on which dial 1 shows 10
        return (-y ** 3 + (y ** 6 + 40 * y) ** .5) / (2 * y)

    def seven(y):
        return (7 - y * y) / (1 + y)
    ys = [1.95 + .12 * k / 60 for k in range(61)]
    line = [p(ten(y), y) for y in ys if .9 <= ten(y) <= 1.08]
    right, top = p(1.08, 2.07)
    s.poly([*line, (max(line[-1][0], x0), top), (right, top), (right, y0)], ORANGE, opacity=.13)
    for v in (.9, .95, 1, 1.05):
        s.line(*p(v, 1.95), *p(v, 2.07), PALE, 1)
        s.text(p(v, 0)[0], y0 + 22, num(v), GREY, size=14)
    for v in (1.97, 2, 2.03, 2.06):
        s.line(*p(.9, v), *p(1.08, v), PALE, 1)
        s.text(x0 - 8, p(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.arrow(x0, y0, right + 20, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, top - 18, GREY, 1.5, head=8)
    s.text(right + 28, y0 + 5, 'x', at='start', italic=True)
    s.text(x0, top - 24, 'y', italic=True)
    s.curve(line, ORANGE, 3.5)
    other = [p(seven(y), y) for y in ys if .9 <= seven(y) <= 1.08]
    s.curve(other, BLUE, 3.5)
    a, b = p(*HERE), p(1 + float(QUIET[0]), 2 + float(QUIET[1]))
    s.arrow(*a, *b, INK, 4, head=14)
    s.dot(*a, INK, 7)
    s.text(a[0] + 12, a[1] - 12, f"(1{t['sep']} 2)", at='start', bold=True)
    s.text(b[0] - 6, b[1] + 24, f"({num(.95)}{t['sep']} {num(2.03)})", at='end', bold=True)
    s.text(p(1.045, 2.05)[0], p(0, 2.05)[1], t['rings'], size=17, bold=True)
    s.text(p(.93, 1.97)[0], p(0, 1.97)[1] - 8, t['quiet'], size=17, bold=True)
    s.text(right + 12, other[0][1] - 10, t['q'], at='start', size=15)
    s.text(line[-1][0] + 4, top - 10, t['p'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((scene, ways, product, places, fields, bell, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
