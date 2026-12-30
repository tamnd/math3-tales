"""The eight pictures of A1 10.5: slanted bars, straight bars and a box of receipts."""
from math import cos, hypot, radians, sin, sqrt

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import A1, A2, BAD3, NEW3, ONE, THREE, TWO, U2, angle, dot

GREEN, RED, WOOD, ASH = '#398d76', '#a65d5d', '#b08a5b', '#d9bd8c'
TEXT = {
    'en': dict(
        bar='bar', shadow='shadow (2, 1)', rest='rest (−1, 2)', place='(3, 4)', old='1a₁ + 1a₂', new='2a₁ + 1u₂', oldname='old bars', newname='new bars',
        first='(2, 1) stays', second='(1, 3) stays', keep1='(2, 1)', get1='(−1, 2)', keep2='(1, 3)', get2='(1.5, −0.5)',
        wrong='shadow on old bar 2 off', right='shadow on new bar 2 off', before='before', one='bar 1', four='bar 4', a='1.5 times bar 1', b='1 time new bar 2', empty='nothing left',
        a_='old bars', q_='new bars, length 1', r_='receipts', never='nothing of a later bar',
        road=[('First bar', 'stays'), ('Next bar', 'take off its shadows'), ('Nothing left?', 'it was a mixture'), ('Cut to length 1', 'orthonormal'), ('Receipts', 'A = QR'), ('Solve', 'from the bottom')],
        titles=['Three bars go out from one corner and lean on each other. William stands beside them',
                'The bar (1, 3) is the shadow (2, 1) on the first bar and the rest (−1, 2) at a right angle to it',
                'The place (3, 4) is reached by one old bar and the other, and also by two first bars and one new bar',
                'Two frames for one plane. In the first (2, 1) stays, in the second (1, 3) stays, and each has a right angle',
                'The third bar without its shadow on the old second bar stands at 107 degrees to the first and the hat falls. Without its shadow on the new one it stands at 90 degrees',
                'The fourth bar is one and a half first bars and one new second bar, so nothing is left of it',
                'The matrix of old bars is the matrix of new bars times a triangle of receipts with a zero below the diagonal',
                'Six steps: first bar, next bar, nothing left, cut to length 1, receipts, solve']),
    'vi': dict(
        bar='thanh', shadow='hình chiếu (2; 1)', rest='còn lại (−1; 2)', place='(3; 4)', old='1a₁ + 1a₂', new='2a₁ + 1u₂', oldname='thanh cũ', newname='thanh mới',
        first='giữ (2; 1)', second='giữ (1; 3)', keep1='(2; 1)', get1='(−1; 2)', keep2='(1; 3)', get2='(1,5; −0,5)',
        wrong='bớt hình chiếu lên thanh 2 cũ', right='bớt hình chiếu lên thanh 2 mới', before='lúc đầu', one='thanh 1', four='thanh 4', a='1,5 lần thanh thứ nhất', b='1 lần thanh thứ hai mới', empty='không còn gì',
        a_='thanh cũ', q_='thanh mới, dài 1', r_='biên lai', never='không có gì của thanh đến sau',
        road=[('Thanh thứ nhất', 'để nguyên'), ('Thanh tiếp theo', 'bớt các hình chiếu'), ('Không còn gì?', 'thanh ấy phụ thuộc'), ('Cắt cho dài 1', 'trực chuẩn'), ('Biên lai', 'A = QR'), ('Giải hệ', 'từ dưới lên')],
        titles=['Ba thanh gỗ đi ra từ một góc và ngả vào nhau. Bác William đứng bên cạnh',
                'Thanh (1; 3) gồm hình chiếu (2; 1) lên thanh thứ nhất và phần còn lại (−1; 2) vuông góc với thanh ấy',
                'Tới điểm (3; 4) bằng hai thanh cũ, mỗi thanh một lần, hoặc bằng hai lần thanh thứ nhất và một thanh mới',
                'Hai bộ khung cho một mặt phẳng. Khung đầu giữ (2; 1), khung sau giữ (1; 3), khung nào cũng có góc vuông',
                'Thanh thứ ba bớt hình chiếu lên thanh thứ hai cũ thì hợp với thanh thứ nhất góc 107 độ và cái mũ rơi. Bớt hình chiếu lên thanh mới thì được 90 độ',
                'Thanh thứ tư gồm một thanh rưỡi thứ nhất và một thanh thứ hai mới, nên bớt xong không còn gì',
                'Ma trận các thanh cũ bằng ma trận các thanh mới nhân với tam giác biên lai, dưới đường chéo chính là số 0',
                'Sáu bước: thanh thứ nhất, thanh tiếp theo, không còn gì, cắt cho dài 1, biên lai, giải hệ']),
}


def wood(s, x1, y1, x2, y2, fill=ASH, wide=13):
    """A bar of wood between two places."""
    n = hypot(x2 - x1, y2 - y1)
    a, b = -(y2 - y1) / n * wide / 2, (x2 - x1) / n * wide / 2
    s.poly([(x1 + a, y1 + b), (x2 + a, y2 + b), (x2 - a, y2 - b), (x1 - a, y1 - b)], fill=fill, stroke=INK, width=1.5)


def corner(s, p, q, r, m=14):
    a, b = hypot(q[0] - p[0], q[1] - p[1]), hypot(r[0] - p[0], r[1] - p[1])
    u, v = (m * (q[0] - p[0]) / a, m * (q[1] - p[1]) / a), (m * (r[0] - p[0]) / b, m * (r[1] - p[1]) / b)
    s.poly([(p[0] + u[0], p[1] + u[1]), (p[0] + u[0] + v[0], p[1] + u[1] + v[1]), (p[0] + v[0], p[1] + v[1])], stroke=INK, width=1.8, closed=False)


def hat(s, x, y, turn=0):
    s.add(f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn})"><rect x="-13" y="-22" width="26" height="20" rx="4" fill="#4a5a6a" stroke="{INK}" stroke-width="1.500"/>'
          f'<rect x="-13" y="-9" width="26" height="5" fill="{RED}"/><ellipse cx="0" cy="-2" rx="24" ry="4.500" fill="#4a5a6a" stroke="{INK}" stroke-width="1.500"/></g>')


def three(t, num):
    s = Sheet(700, 392)
    side, lift = radians(15), radians(14)

    def at(v):  # a true view of space: seen 15 degrees to the side of the x axis, and 14 degrees from above
        near, up = cos(side) * v[0] + sin(side) * v[1], v[2]
        return 170 + 215 * (cos(side) * v[1] - sin(side) * v[0]), 262 - 215 * (cos(lift) * up - sin(lift) * near)
    o = at((0, 0, 0))
    s.poly([(20, 344), (610, 344), (680, 372), (90, 372)], fill=SAND, stroke=GREY, width=1.2)
    for (u, v), r, d, colour in (((ONE, TWO), .62, (32, 6), BLUE), ((TWO, THREE), .62, (10, -18), GREEN), ((ONE, THREE), .3, (-2, 0), RED)):
        w = tuple((b - a / 2) / sqrt(1.5) for a, b in zip(u, v, strict=True))  # square to u, in the plane of u and v
        ring = [at(tuple(r * (cos(radians(q)) * a / sqrt(2) + sin(radians(q)) * b) for a, b in zip(u, w, strict=True))) for q in range(0, 61, 3)]
        s.poly(ring, stroke=colour, width=2.2, closed=False)
        if r > .5:
            s.text(ring[10][0] + d[0], ring[10][1] + d[1], '60°', colour, size=16, bold=True)
        else:
            s.text(o[0] - 46, o[1] - 26, '60°', colour, size=16, bold=True)
            s.line(o[0] - 28, o[1] - 32, *ring[14], colour, 1.2)
    for v, name, d in ((THREE, 3, (-20, -14)), (TWO, 2, (24, -10)), (ONE, 1, (40, 12))):
        e = at(v)
        wood(s, *o, *e)
        s.text(e[0] + d[0], e[1] + d[1], f"{t['bar']} {name}", size=16, bold=True)
    s.dot(*o, INK, 6)
    s.text(o[0] - 22, o[1] + 14, '0', size=16, bold=True)
    s.add(person('bernard', 610, 362, 1.25, look=-1))
    return s


def plan(x0, y0, u):
    return lambda p: (x0 + u * p[0], y0 - u * p[1])


def shadow(t, num):
    s = Sheet(700, 390)
    p = s.plane(210, 350, 100, (-1, 3), (0, 3), names=('x', 'y'))
    o, a, b, u = p(0, 0), p(*A1), p(*A2), p(*U2)
    s.line(*p(-.2, -.1), *p(3.2, 1.6), PALE, 3)
    s.arrow(*o, *a, BLUE, 4)
    s.arrow(*o, *b, INK, 3)
    s.arrow(*a, *b, RED, 3)
    s.arrow(*o, *u, RED, 3, '7 5')
    corner(s, a, o, b)
    corner(s, o, a, u)
    s.text(b[0] + 10, b[1] - 12, 'a₂ = ' + t['keep2'], at='start', size=17, bold=True)
    s.text(a[0] + 14, a[1] + 26, t['shadow'], BLUE, at='start', size=17, bold=True)
    s.text((a[0] + b[0]) / 2 + 14, (a[1] + b[1]) / 2 - 2, t['rest'], RED, at='start', size=17, bold=True)
    s.text(u[0] - 8, u[1] - 12, 'u₂', RED, size=17, bold=True)
    return s


def ways(t, num):
    s = Sheet(700, 430)
    for x0, v, m, name, words in ((75, A2, 1, t['oldname'], t['old']), (440, U2, 2, t['newname'], t['new'])):
        at = plan(x0, 356, 58)
        o, e = at((0, 0)), at((3, 4))
        for w, z in ((A1, v), (v, A1)):
            for c in range(-4, 6):
                run = [(c * z[0] + k * w[0] / 50, c * z[1] + k * w[1] / 50) for k in range(-400, 401)]
                run = [q for q in run if -.9 <= q[0] <= 4.1 and -.4 <= q[1] <= 5]
                if len(run) > 1:
                    s.line(*at(run[0]), *at(run[-1]), PALE, 2)
        for k in range(m):
            wood(s, *at((k * A1[0], k * A1[1])), *at(((k + 1) * A1[0], (k + 1) * A1[1])), BLUE_WOOD, 10)
        wood(s, *at((m * A1[0], m * A1[1])), *e, ASH if v == A2 else GREEN_WOOD, 10)
        if v == U2:
            corner(s, at((4, 2)), at((2, 1)), e)
        s.dot(*o, INK, 5)
        s.dot(*e, ORANGE, 8)
        s.text(e[0] + 14, e[1] - 12, t['place'], ORANGE, at='start', size=17, bold=True)
        s.text(x0 + 100, 26, name, size=17, bold=True)
        s.text(x0 + 150, 414, words, size=17, bold=True)
    s.line(352, 30, 352, 420, PALE, 1.5)
    return s


BLUE_WOOD, GREEN_WOOD = '#9fbfe0', '#9fcdbd'


def orders(t, num):
    s = Sheet(700, 350)
    for x0, keep, get, name, k, g, dk, dg in ((130, A1, U2, t['first'], t['keep1'], t['get1'], (16, 22), (-10, -12)), (440, A2, (1.5, -.5), t['second'], t['keep2'], t['get2'], (20, -10), (24, 26))):
        at = plan(x0, 270, 72)
        o = at((0, 0))
        for w in (keep, get):
            n = hypot(*w)
            s.line(*at((-w[0] / n * .5, -w[1] / n * .5)), *at((w[0] / n * 3, w[1] / n * 3)), PALE, 1.5, '5 5')
        wood(s, *o, *at(keep), BLUE_WOOD)
        wood(s, *o, *at(get), GREEN_WOOD)
        corner(s, o, at(keep), at(get), 22)
        s.dot(*o, INK, 5)
        s.text(at(keep)[0] + dk[0], at(keep)[1] + dk[1], k, BLUE, at='start', size=17, bold=True)
        s.text(at(get)[0] + dg[0], at(get)[1] + dg[1], g, GREEN, size=17, bold=True)
        s.text(x0 + 30, 28, name, size=17, bold=True)
    s.line(355, 20, 355, 330, PALE, 1.5)
    return s


def hats(t, num):
    s = Sheet(700, 330)
    for x0, v, name, colour, lean in ((170, BAD3, t['wrong'], RED, True), (500, NEW3, t['right'], GREEN, False)):
        y0, u, a = 270, 130, angle(v, ONE)
        n, m = u * sqrt(dot(v, v)), u * sqrt(2)
        def to(d, r, x0=x0, y0=y0):
            return x0 + r * cos(radians(d)), y0 - r * sin(radians(d))
        s.line(x0, y0, *to(60, m), GREY, 2, '7 5')
        s.text(*to(48, m * .9), t['before'], '#666', at='start', size=15)
        wood(s, x0, y0, x0 + m, y0, BLUE_WOOD)
        wood(s, x0, y0, *to(a, n), ASH)
        if lean:
            s.arc(x0, y0, 44, 0, a, colour, 2.5)
            hat(s, x0 - 104, y0 + 6, -24)
        else:
            corner(s, (x0, y0), (x0 + m, y0), to(a, n), 26)
            hat(s, *to(a, n), 0)
        s.text(*to(30, 82), f'{num(round(a))}°', colour, size=18, bold=True)
        s.text(x0 + m / 2 + 10, y0 + 32, t['one'], BLUE, size=16, bold=True)
        s.text(x0 + 40, 28, name, colour, size=17, bold=True)
    s.line(355, 20, 355, 310, PALE, 1.5)
    return s


def nothing(t, num):
    s = Sheet(700, 330)
    x0, y0, u = 90, 270, 170
    x, y = u * 1.5 * sqrt(2), u * sqrt(1.5)
    s.line(x0 - 30, y0, x0 + 560, y0, PALE, 2)
    wood(s, x0, y0, x0 + x, y0 - y, ASH)
    s.arrow(x0, y0, x0 + x, y0, BLUE, 4)
    s.arrow(x0 + x, y0, x0 + x, y0 - y, GREEN, 4)
    corner(s, (x0 + x, y0), (x0, y0), (x0 + x, y0 - y))
    s.dot(x0, y0, INK, 5)
    s.text(x0 + x / 2, y0 + 32, t['a'], BLUE, size=17, bold=True)
    s.text(x0 + x + 16, y0 - y / 2, t['b'], GREEN, at='start', size=17, bold=True)
    s.text(x0 + x / 2 - 24, y0 - y / 2 - 22, t['four'], '#7a5a30', at='end', size=17, bold=True)
    s.dot(x0 + x, y0 - y, ORANGE, 8)
    s.text(x0 + x + 24, y0 - y + 2, t['empty'], ORANGE, at='start', size=17, bold=True)
    return s


def receipts(t, num):
    s = Sheet(700, 230)
    tints = (BLUE, .2), (WOOD, .3), (GREEN, .22)
    s.text(105, 28, t['a_'], size=16, bold=True)
    s.matrix(40, 60, [[2, 1], [1, 3]], w=64, h=50, fill=lambda i, j: tints[j])
    s.text(204, 118, '=', size=24, bold=True)
    s.text(325, 28, t['q_'], size=16, bold=True)
    s.text(238, 118, '1/√5', size=17)
    s.matrix(270, 60, [[2, '−1'], [1, 2]], w=64, h=50, fill=lambda i, j: tints[2 * j])
    s.text(560, 28, t['r_'], size=16, bold=True)
    s.matrix(490, 60, [['√5', '√5'], ['0', '√5']], w=64, h=50, fill=lambda i, j: ('#e0a63a', .3) if j >= i else ('#ffffff', 0))
    s.text(110, 200, 'A', size=20, bold=True)
    s.text(334, 200, 'Q', size=20, bold=True)
    s.text(554, 190, 'R', size=20, bold=True)
    s.text(554, 216, t['never'], '#666', size=15)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((three, shadow, ways, orders, hats, nothing, receipts, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
