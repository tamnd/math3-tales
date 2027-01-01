"""The pictures of A2 10.6: areas with a sign, shadows, and pairs of rods."""
from math import atan2, degrees, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FIELD, FOUR, RODS, SPACE, U, V, area, form, pairs

TEXT = {
    'en': dict(
        one='from u to v', two='from v to u', plus='counts plus', minus='counts minus', field='field: 8', light='along the light', sun='light', a='(3, −2, 1)',
        u='(1, 0, 0)', v='(0, 0, 2)', shadow='shadow', read='reading 4 = √14 · 1.07', none='no shadow',
        before='before', after='after', rods=['(1, 0), (0, 1)', '(2, 1), (1, 1)', '(2, 0), (1, 1/2)'], tag='area 1',
        road=[('Not broken', 'it compares two'), ('Signed area', 'left turn plus'), ('Field', 'minus cuts off'),
              ('Space', 'one arrow is lost'), ('Pairs', 'the rank is even'), ('No signs', 'only the rank stays')],
        titles=['A parallelogram on two arrows in a box of 4 by 3',
                'A field with four corners and four triangles from the origin, two of them shaded as minus',
                'A parallelogram in space, its shadow on a plane, and an arrow along the light without a shadow',
                'A plate with four rows and the same form with two blocks',
                'Three parallelograms with the area 1',
                'Six steps from a dial at zero to the rank']),
    'vi': dict(
        one='từ u sang v', two='từ v sang u', plus='tính là cộng', minus='tính là trừ', field='thửa ruộng: 8', light='dọc theo tia nắng', sun='nắng', a='(3; −2; 1)',
        u='(1; 0; 0)', v='(0; 0; 2)', shadow='cái bóng', read='số chỉ 4 = √14 · 1,07', none='không có bóng',
        before='trước', after='sau', rods=['(1; 0), (0; 1)', '(2; 1), (1; 1)', '(2; 0), (1; 1/2)'], tag='diện tích 1',
        road=[('Có hỏng đâu', 'máy so hai mũi tên'), ('Diện tích có dấu', 'rẽ trái là cộng'), ('Thửa ruộng', 'phần trừ cắt bớt'),
              ('Không gian', 'mất một mũi tên'), ('Từng đôi', 'hạng là số chẵn'), ('Không có dấu', 'chỉ còn hạng')],
        titles=['Hình bình hành dựng trên hai mũi tên trong một khung 4 nhân 3',
                'Thửa ruộng bốn góc và bốn tam giác kẻ từ gốc, hai tam giác gạch chéo tính là trừ',
                'Hình bình hành trong không gian, bóng của nó trên mặt phẳng, và mũi tên dọc theo tia nắng không có bóng',
                'Một tấm biển bốn hàng và cùng dạng ấy với hai khối',
                'Ba hình bình hành có diện tích 1',
                'Sáu bước từ cái kim chỉ số 0 đến hạng']),
}


def turn(s, p, a, b, r, colour):
    """An arc from the arrow a to the arrow b around the origin, with a head."""
    t0, t1 = (degrees(atan2(w[1], w[0])) for w in (a, b))
    s.arc(*p(0, 0), r, *sorted((t0, t1)), colour, 3)
    k = r / 80 / sqrt(b[0] ** 2 + b[1] ** 2)
    side = 1 if t1 > t0 else -1
    x, y = p(b[0] * k, b[1] * k)
    d = 1 / sqrt(b[0] ** 2 + b[1] ** 2)
    dx, dy = -side * b[1] * d, side * b[0] * d
    s.arrow(x - 4 * dx, y + 4 * dy, x + 7 * dx, y - 7 * dy, colour, 3, head=13)


def box(t, num):
    s = Sheet(700, 330)
    p = s.plane(60, 285, 80, (0, 4), (0, 3), num=num)
    s.poly([p(0, 0), p(*U), p(4, 3), p(*V)], ORANGE, None, opacity=.3)
    s.poly([p(0, 0), p(4, 0), p(4, 3), p(0, 3)], 'none', INK, 1.5)
    for a, b in ((p(3, 1), p(3, 0)), (p(3, 1), p(4, 1)), (p(1, 2), p(0, 2)), (p(1, 2), p(1, 3))):
        s.line(*a, *b, INK, 1.2, dash='4 4')
    for x, y, w in ((2.3, .28, '3/2'), (3.65, 1.6, '1'), (3.5, .45, '1'), (1.7, 2.65, '3/2'), (.28, 1.3, '1'), (.5, 2.45, '1')):
        s.text(*p(x, y), w)
    s.line(*p(3, 1), *p(4, 3), ORANGE, 1.5)
    s.line(*p(1, 2), *p(4, 3), ORANGE, 1.5)
    s.arrow(*p(0, 0), *p(*U), BLUE, 4.5, head=14)
    s.arrow(*p(0, 0), *p(*V), INK, 4.5, head=14)
    s.text(*p(2.5, 1.02), 'u', bold=True, size=18)
    s.text(*p(.62, 1.6), 'v', bold=True, size=18)
    s.text(*p(2, 1.42), num(area(U, V)), bold=True, size=24)
    for y0, a, b, w, words in ((130, U, V, area(U, V), t['one']), (285, V, U, area(V, U), t['two'])):
        def q(x, y, y0=y0):
            return 440 + 35 * x, y0 - 35 * y
        s.arrow(*q(0, 0), *q(*U), BLUE, 3.5, head=11)
        s.arrow(*q(0, 0), *q(*V), INK, 3.5, head=11)
        turn(s, lambda x, y, q=q: (q(0, 0)[0] + 80 * x, q(0, 0)[1] - 80 * y), a, b, 52, ORANGE)
        s.text(570, y0 - 25, words, at='start')
        s.text(570, y0 - 52, num(w), at='start', bold=True, size=24)
    return s


def field(t, num):
    s = Sheet(700, 380)
    p = s.plane(130, 345, 60, (0, 5), (0, 5), num=num)
    o = p(0, 0)
    n = len(FIELD)
    for k in range(n):
        a, b = FIELD[k], FIELD[(k + 1) % n]
        if area(a, b) > 0:
            s.poly([o, p(*a), p(*b)], ORANGE, ORANGE, 1.3, opacity=.28)
    for k in range(n):
        a, b = FIELD[k], FIELD[(k + 1) % n]
        if area(a, b) < 0:
            s.poly([o, p(*a), p(*b)], 'white', INK, 1.2)
            for j in range(1, 14):
                w = j / 14
                far = b if b != (1, 1) else a
                s.line(*p(w * 1, w * 1), *p(w * far[0], w * far[1]), BLUE, 1.6)
    s.poly([p(*c) for c in FIELD], 'none', INK, 4)
    for c, at, dx, dy in zip(FIELD, ('middle', 'start', 'start', 'end'), (0, 10, 10, -10), (-14, 12, 4, -4), strict=True):
        s.dot(*p(*c), INK, 5)
        if c != (1, 1):
            s.text(p(*c)[0] + dx, p(*c)[1] + dy, f'({num(c[0])}{"," if num(.5) == "0.5" else ";"} {num(c[1])})', at=at, bold=True)
    s.text(500, 88, t['field'], at='start', bold=True, size=18)
    s.rect(500, 120, 34, 24, ORANGE, ORANGE, 1.3, opacity=.28)
    s.text(545, 138, t['plus'], at='start')
    s.rect(500, 170, 34, 24, 'white', INK, 1.2)
    for j in range(5):
        s.line(503 + 7 * j, 193, 503 + 7 * j, 171, BLUE, 1.6)
    s.text(545, 188, t['minus'], at='start')
    return s


def shadow(t, num):
    s = Sheet(700, 400)
    n = [x / sqrt(14) for x in (3, -2, 1)]
    e1 = [x / sqrt(70) for x in (5, 6, -3)]
    e2 = [n[1] * e1[2] - n[2] * e1[1], n[2] * e1[0] - n[0] * e1[2], n[0] * e1[1] - n[1] * e1[0]]

    def dot(a, b):
        return sum(x * y for x, y in zip(a, b, strict=True))

    def at(w, up=True):
        c1, c2, c3 = dot(w, e1), dot(w, e2), dot(w, n) if up else 0
        return 170 + 135 * (c2 + .55 * c1), 305 - 135 * (.45 * c1 + c3) - (105 if up else 0)
    u, v, w = (1, 0, 0), (0, 0, 2), (1, 0, 2)
    assert dot(e2, v) > 0 and form(SPACE, u, v) == 4 and abs(dot(e1, u) * dot(e2, v) - 4 / sqrt(14)) < 1e-9
    s.poly([(20, 375), (560, 375), (680, 205), (140, 205)], SAND, GREY, 1.2)
    o = (0, 0, 0)
    s.poly([at(c, False) for c in (o, u, w, v)], GREY, INK, 1.2, opacity=.55)
    for c in (o, u, w, v):
        s.line(*at(c), *at(c, False), ORANGE, 1.5, dash='5 5')
    s.poly([at(c) for c in (o, u, w, v)], BLUE, None, opacity=.3)
    s.line(*at(u), *at(w), BLUE, 1.5)
    s.line(*at(v), *at(w), BLUE, 1.5)
    s.arrow(*at(o), *at(u), BLUE, 4, head=13)
    s.arrow(*at(o), *at(v), INK, 4, head=13)
    s.text(at(u)[0] - 12, at(u)[1] + 8, t['u'], at='end', bold=True)
    s.text(at(v)[0] - 95, at(v)[1] - 8, t['v'], bold=True)
    s.text((at(o, False)[0] + at(w, False)[0]) / 2, (at(o, False)[1] + at(w, False)[1]) / 2 + 6, t['shadow'], bold=True)
    s.text(500, 30, t['read'], bold=True, size=17)
    for x in (625, 650, 675):
        s.arrow(x, 62, x, 140, ORANGE, 2.5, head=10)
    s.text(650, 50, t['sun'])
    s.arrow(520, 285, 520, 135, INK, 5, head=15)
    s.dot(520, 288, INK, 5)
    s.text(520, 100, t['light'])
    s.text(520, 121, t['a'], bold=True)
    s.text(520, 314, t['none'])
    return s


def sort(t, num):
    s = Sheet(700, 270)
    rods = [r for p in pairs(FOUR)[0] for r in p]
    new = [[int(form(FOUR, a, b)) for b in rods] for a in rods]
    s.matrix(50, 30, [[num(x) for x in row] for row in FOUR], w=58, h=44)
    s.arrow(318, 118, 382, 118, INK, 3, head=14)
    s.matrix(418, 30, [[num(x) for x in row] for row in new], w=58, h=44,
             fill=lambda i, j: (ORANGE, .35) if i // 2 == j // 2 == 0 else (BLUE, .3) if i // 2 == j // 2 else (SAND, 1))
    s.text(50 + 116, 240, t['before'], bold=True)
    s.text(418 + 116, 240, t['after'], bold=True)
    return s


def three(t, num):
    s = Sheet(700, 270)
    for x0, (e, f), words in zip((40, 235, 440), RODS, t['rods'], strict=True):
        def p(x, y, x0=x0):
            return x0 + 68 * float(x), 190 - 68 * float(y)
        s.poly([p(0, 0), p(*e), p(e[0] + f[0], e[1] + f[1]), p(*f)], ORANGE, INK, 1.2, opacity=.35)
        s.arrow(*p(0, 0), *p(*e), BLUE, 4.5, head=13)
        s.arrow(*p(0, 0), *p(*f), INK, 4.5, head=13)
        mid = p((e[0] + f[0]) / 2, 0)[0]
        s.text(mid, 226, words, bold=True)
        s.text(mid, 249, t['tag'])
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    for k, picture in enumerate([box(t, num), field(t, num), shadow(t, num), sort(t, num), three(t, num), road]):
        picture.save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
