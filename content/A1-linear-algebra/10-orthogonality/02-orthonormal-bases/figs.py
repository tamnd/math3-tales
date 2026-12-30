"""The nine pictures of A1 10.2: the duck pond, the rulers and the frog."""
from math import cos, hypot, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import B2, BOX, FROG, HOUSE, Q1, Q2, plank

GREEN, RED, WATER, WOOD = '#398d76', '#a65d5d', '#cfe3ea', '#b08a5b'
TEXT = {
    'en': dict(
        first='first ruler', second='second ruler', post='post', house='duck house', plank='the plank: 5 m', short='1.08 m are missing', sep=', ', m=' m',
        fits=['60°: too short', '90°: it fits', '120°: too long'], way='the way: ', board='5 m plank', key='orange: a plank of 5 m, laid along the way',
        bad='the rulers of William', good='a pair that one can trust', q=['b₁', 'b₂'], p=['q₁', 'q₂'], length='grey: the square of each length', angle='beside it: the angle between the two',
        east='east', north='north', frog='frog', c1='2 along q₁', c2='1 backwards along q₂', true='true: 3 and 4', wrong='shadows: 5 and 5.5',
        floor='floor: 1² + 2² = 5', stick='stick: 5 + 2² = 9 = 3²', table='the table of the certificate', ask='all questions at once',
        five='5 along the bank', out='3.46 over the water', jetty='jetty', wide='width 1', long='length 2', high='height 2', new='√37 ≈ 6.08 m', bank='bank',
        road=[('Two rulers', 'each 1 metre long'), ('Third part', 'the angle counts'), ('Orthonormal', 'length 1, angle 90°'),
              ('Ask each ruler', 'one product'), ('Coordinates', 'no equations'), ('Pythagoras', 'the true length')],
        titles=['A pond from above: a way of 3 and 4 metres at 60 degrees round the pond, and a plank of 5 metres that ends before the duck house',
                'Three triangles with the sides 3 and 4 at 60, 90 and 120 degrees. The third side is 6.08, 5 and 3.61',
                'Two tables of products: 1, one half, one half, 1 for the leaning rulers, and 1, 0, 0, 1 for the orthonormal pair',
                'A frog at (2, 1) and a crooked corner of two rulers. The shadows are 2 and minus 1',
                'Two leaning rulers: the shadows 5 and 5.5 are longer than the true numbers 3 and 4',
                'A box with the sides 1, 2 and 2, the diagonal of its floor and the long diagonal',
                'The product of Q transpose and Q is the identity matrix, and Q transpose times the frog is (2, minus 1)',
                'The duck house at 5 along the bank and 3.46 over the water, with a plank of 6.08 metres',
                'Six steps: two rulers, the third part, orthonormal, ask each ruler, coordinates, Pythagoras']),
    'vi': dict(
        first='thước thứ nhất', second='thước thứ hai', post='cọc', house='nhà vịt', plank='tấm ván: 5 m', short='hụt 1,08 m', sep='; ', m=' m',
        fits=['60°: ván hụt', '90°: vừa khít', '120°: ván thừa'], way='đường đi: ', board='ván 5 m', key='màu cam: tấm ván 5 m đặt dọc theo đường đi',
        bad='hai thước của bác William', good='cặp thước tin được', q=['b₁', 'b₂'], p=['q₁', 'q₂'], length='ô xám: bình phương độ dài mỗi thước', angle='ô bên cạnh: góc giữa hai thước',
        east='đông', north='bắc', frog='ếch', c1='2 theo q₁', c2='lùi 1 theo q₂', true='đúng: 3 và 4', wrong='bóng: 5 và 5,5',
        floor='đáy: 1² + 2² = 5', stick='gậy: 5 + 2² = 9 = 3²', table='bảng trong giấy chứng nhận', ask='hỏi mọi câu cùng lúc',
        five='5 dọc theo bờ', out='3,46 ra mặt nước', jetty='cầu gỗ', wide='rộng 1', long='dài 2', high='cao 2', new='√37 ≈ 6,08 m', bank='bờ ao',
        road=[('Hai chiếc thước', 'đều dài 1 mét'), ('Phần thứ ba', 'góc cũng phải tính'), ('Trực chuẩn', 'dài 1, góc 90°'),
              ('Hỏi từng thước', 'một phép tích'), ('Tọa độ', 'không cần giải hệ'), ('Pythagoras', 'độ dài đúng')],
        titles=['Ao vịt nhìn từ trên: đường vòng 3 mét và 4 mét ở góc 60 độ, và tấm ván 5 mét không tới nhà vịt',
                'Ba tam giác có hai cạnh 3 và 4 ở góc 60, 90 và 120 độ. Cạnh thứ ba là 6,08, 5 và 3,61',
                'Hai bảng tích: 1, một phần hai, một phần hai, 1 cho hai thước nằm nghiêng, và 1, 0, 0, 1 cho cặp trực chuẩn',
                'Con ếch ở (2; 1) và khung sắt gồm hai thước đặt xoay. Hai cái bóng là 2 và trừ 1',
                'Hai thước nằm nghiêng: hai cái bóng 5 và 5,5 dài hơn hai số đúng 3 và 4',
                'Chiếc thùng có cạnh 1, 2 và 2, đường chéo đáy và đường chéo dài',
                'Tích của Q chuyển vị và Q là ma trận đơn vị, và Q chuyển vị nhân với con ếch là (2; trừ 1)',
                'Nhà vịt ở 5 dọc theo bờ và 3,46 ra mặt nước, với tấm ván 6,08 mét',
                'Sáu bước: hai chiếc thước, phần thứ ba, trực chuẩn, hỏi từng thước, tọa độ, Pythagoras']),
}


def corner(s, x, y, a, b, r=14):
    p, q = (r * cos(radians(a)), -r * sin(radians(a))), (r * cos(radians(b)), -r * sin(radians(b)))
    s.poly([(x + p[0], y + p[1]), (x + p[0] + q[0], y + p[1] + q[1]), (x + q[0], y + q[1])], stroke=INK, width=1.5, closed=False)


def ruler(s, x0, y0, d, k, colour, first=0, last=1, wide=11):
    """A ruler of one metre with ten marks, from (x0, y0) in the direction d."""
    n = hypot(*d)
    c, e = d[0] / n, d[1] / n
    def at(a, b):
        return x0 + a * k * c - b * e, y0 - a * k * e - b * c
    s.poly([at(first, 0), at(last, 0), at(last, wide), at(first, wide)], fill=colour, stroke=INK, width=1.2, opacity=.85)
    for i in range(1, 10):
        s.line(*at(first + (last - first) * i / 10, 0), *at(first + (last - first) * i / 10, wide * (.75 if i == 5 else .45)), INK, 1)


def duck(s, x, y, k=1.0, look=1):
    s.add(f'<g transform="translate({x} {y}) scale({k * look} {k})"><path d="M-14 -8C-8 -2 6 -2 9 -10L9 -14C2 -10 -8 -16 -17 -15Z" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
          f'<circle cx="10" cy="-19" r="6" fill="#fff" stroke="{INK}" stroke-width="1.4"/><path d="M15 -20l8 2l-8 2z" fill="{ORANGE}"/><circle cx="12" cy="-20.500" r="1.200" fill="{INK}"/></g>')


def house(s, x, y, name):
    s.rect(x - 24, y - 24, 48, 48, SAND, INK, 2, 3)
    s.line(x - 24, y, x + 24, y, INK, 1.5)
    s.text(x, y - 32, name, size=16, bold=True)


def pond(t, num):
    s, k, x0, y0 = Sheet(700, 395), 76, 120, 330
    s.path(f'M30 {y0}C10 200 60 60 250 40C420 20 660 50 680 180C690 260 670 {y0} 620 {y0}Z', WATER, '#8fb4c0', 1.5)
    s.rect(0, y0, 700, 65, '#dfe6cf')
    hx, hy = x0 + HOUSE[0] * k, y0 - HOUSE[1] * k
    turn = x0 + 3 * k
    s.line(x0, y0, turn, y0, INK, 3, '7 5')
    c, e = B2
    s.poly([(turn - 9 * e, y0 - 9 * c), (hx - 9 * e, hy - 9 * c), (hx + 9 * e, hy + 9 * c), (turn + 9 * e, y0 + 9 * c)], fill='#d9c7a8', stroke=INK, width=1.2)
    for i in range(1, 24):
        px, py = turn + (hx - turn) * i / 24, y0 + (hy - y0) * i / 24
        s.line(px - 9 * e, py - 9 * c, px + 9 * e, py + 9 * c, '#8a7350', 1)
    s.line(turn, y0, hx, hy, INK, 3, '7 5')
    ruler(s, x0, y0, (1, 0), k, BLUE, wide=-11)
    ruler(s, x0, y0, B2, k, GREEN)
    d = hypot(*HOUSE)
    ex, ey = x0 + HOUSE[0] / d * 5 * k, y0 - HOUSE[1] / d * 5 * k
    s.line(x0, y0, ex, ey, WOOD, 11)
    house(s, hx, hy, t['house'])
    s.line(ex + 4, ey - 3, hx - 26, hy + 18, RED, 2.5, '3 5')
    s.text(ex + 30, ey - 52, t['short'], RED, at='end', size=16, bold=True)
    s.text(x0 + 150, y0 - 128, t['plank'], '#7a5b33', at='end', size=16, bold=True)
    s.dot(x0, y0, INK, 8)
    s.text(x0 - 14, y0 - 10, t['post'], at='end', size=16, bold=True)
    s.text(x0 + 1.1 * k, y0 + 32, t['first'], BLUE, size=15)
    s.text(x0 + 30, y0 - 84, t['second'], GREEN, at='end', size=15)
    s.text(x0 + 2.2 * k, y0 + 54, '3' + t['m'], size=17, bold=True)
    s.text((turn + hx) / 2 + 18, (y0 + hy) / 2 + 24, t['jetty'] + ': 4' + t['m'], at='start', size=17, bold=True)
    s.text(x0 + 46, y0 - 14, '60°', at='start', size=15)
    for x, y, look in ((560, 230, -1), (610, 280, -1), (250, 90, 1), (180, 130, 1), (590, 130, -1)):
        duck(s, x, y, 1, look)
    return s


def three(t, num):
    s = Sheet(700, 270)
    for i, (deg, x0) in enumerate(((60, 30), (90, 300), (120, 535))):
        k, y0 = 40, 205
        bx = x0 + 3 * k
        cx, cy = bx + 4 * k * cos(radians(deg)), y0 - 4 * k * sin(radians(deg))
        d = plank(deg)
        ux, uy = (cx - x0) / d / k, (cy - y0) / d / k
        s.line(x0, y0, x0 + ux * 5 * k, y0 + uy * 5 * k, ORANGE, 9)
        s.line(x0, y0, cx, cy, INK, 2, '6 4')
        s.line(x0, y0, bx, y0, BLUE, 3)
        s.line(bx, y0, cx, cy, GREEN, 3)
        s.line(bx, y0, bx + 1.1 * k, y0, GREY, 1.5, '4 4')
        s.arc(bx, y0, 18, 0, deg, INK, 1.5)
        s.text(bx + 36 * cos(radians(deg / 2)), y0 - 36 * sin(radians(deg / 2)) + 5, f'{deg}°', size=13)
        s.dot(cx, cy, INK, 6)
        s.text((x0 + bx) / 2, y0 + 20, 3, BLUE, size=16, bold=True)
        s.text((bx + cx) / 2 + 12, (y0 + cy) / 2 + 6, 4, GREEN, at='start', size=16, bold=True)
        s.text((x0 + bx) / 2 + 10, 246, t['fits'][i], size=16, bold=True)
        s.text((x0 + cx) / 2 - 14, (y0 + cy) / 2 - 10, num(d, 0 if deg == 90 else 2) + t['m'], at='end', size=15)
    s.text(350, 266, t['key'], '#9a5a10', size=14)
    return s


def tables(t, num):
    s = Sheet(700, 250)
    for x0, names, rows, words, colour in ((95, t['q'], [[1, .5], [.5, 1]], t['bad'], RED), (445, t['p'], [[1, 0], [0, 1]], t['good'], GREEN)):
        s.text(x0 + 80, 30, words, colour, size=17, bold=True)
        for j in range(2):
            s.text(x0 + 40 + j * 82, 66, names[j], size=18, italic=True)
            s.text(x0 - 16, 108 + j * 62, names[j], at='end', size=18, italic=True)
            for i in range(2):
                s.cell(x0 + j * 82, 76 + i * 62, 78, 58, num(rows[i][j]), GREY if i == j else ('#fff' if not rows[i][j] else RED), .35 if i == j else .3, bold=True)
                s.rect(x0 + j * 82, 76 + i * 62, 78, 58, stroke=INK, width=1.2, r=4)
    s.text(350, 234, f"{t['length']}, {t['angle']}", size=15)
    return s


def frog(t, num):
    s, k, x0, y0 = Sheet(700, 420), 130, 270, 300
    s.arrow(x0 - 150, y0, x0 + 380, y0, GREY, 1.5)
    s.arrow(x0, y0 + 80, x0, y0 - 275, GREY, 1.5)
    s.text(x0 + 380, y0 + 22, t['east'], '#666', at='end', size=14)
    s.text(x0 + 10, y0 - 262, t['north'], '#666', at='start', size=14)
    def at(v):
        return x0 + v[0] * k, y0 - v[1] * k
    s.line(*at((-.75 * Q1[0], -.75 * Q1[1])), *at((2.25 * Q1[0], 2.25 * Q1[1])), PALE, 2)
    s.line(*at((-1.2 * Q2[0], -1.2 * Q2[1])), *at((1.4 * Q2[0], 1.4 * Q2[1])), PALE, 2)
    ruler(s, x0, y0, Q1, k, BLUE)
    ruler(s, x0, y0, Q2, k, GREEN, wide=11)
    a, b, f = at((2 * Q1[0], 2 * Q1[1])), at((-Q2[0], -Q2[1])), at(FROG)
    s.line(x0, y0, *a, BLUE, 4)
    s.line(x0, y0, *b, GREEN, 4)
    s.line(*a, *f, GREY, 2, '6 5')
    s.line(*b, *f, GREY, 2, '6 5')
    corner(s, *a, 233.13, -36.87)
    corner(s, *b, 143.13, 53.13)
    s.dot(*a, BLUE, 6)
    s.dot(*b, GREEN, 6)
    s.add(f'<g transform="translate({f[0]:.1f} {f[1]:.1f})"><ellipse rx="17" ry="11" cy="2" fill="#6f9a4f" stroke="{INK}"/><circle cx="-7" cy="-8" r="5" fill="#6f9a4f" stroke="{INK}"/><circle cx="7" cy="-8" r="5" fill="#6f9a4f" stroke="{INK}"/><circle cx="-7" cy="-8" r="1.800"/><circle cx="7" cy="-8" r="1.800"/></g>')
    s.text(f[0] + 24, f[1] + 8, f"{t['frog']} (2{t['sep']}1)", at='start', size=17, bold=True)
    s.text(a[0] - 6, a[1] - 14, t['c1'], BLUE, size=16, bold=True)
    s.text(b[0] + 14, b[1] + 22, t['c2'], GREEN, at='start', size=16, bold=True)
    s.text(x0 + 30, y0 - 118, 'q₁', BLUE, at='end', size=18, italic=True)
    s.text(x0 - 60, y0 - 76, 'q₂', GREEN, at='end', size=18, italic=True)
    return s


def leaning(t, num):
    s, k, x0, y0 = Sheet(700, 410), 72, 110, 365
    def at(v):
        return x0 + v[0] * k, y0 - v[1] * k
    h = at(HOUSE)
    s.line(x0, y0, x0 + 6.4 * k, y0, PALE, 2)
    s.line(x0, y0, *at((5.6 * .5, 5.6 * B2[1])), PALE, 2)
    s.poly([(x0, y0), at((3, 0)), h, at((2, 4 * B2[1]))], fill=SAND, stroke=GREY, width=1.5, opacity=.6)
    s.line(x0, y0, *at((3, 0)), BLUE, 8)
    s.line(x0, y0, *at((2, 4 * B2[1])), GREEN, 8)
    s5, s55 = at((5, 0)), at((5.5 * .5, 5.5 * B2[1]))
    s.line(h[0], h[1], *s5, GREY, 2, '6 5')
    s.line(h[0], h[1], *s55, GREY, 2, '6 5')
    corner(s, *s5, 90, 180)
    corner(s, *s55, 240, 330)
    s.dot(*s5, RED, 7)
    s.dot(*s55, RED, 7)
    s.dot(*h, INK, 7)
    s.text(h[0] + 14, h[1] + 6, t['house'], at='start', size=16, bold=True)
    s.text(at((3, 0))[0], y0 + 26, 3, BLUE, size=18, bold=True)
    s.text(s5[0], y0 + 26, 5, RED, size=18, bold=True)
    s.text(at((2, 4 * B2[1]))[0] - 14, at((2, 4 * B2[1]))[1] + 2, 4, GREEN, at='end', size=18, bold=True)
    s.text(s55[0] - 14, s55[1] + 4, num(5.5), RED, at='end', size=18, bold=True)
    s.text(x0 + .5 * k, y0 + 24, 'b₁', BLUE, size=17, italic=True)
    s.text(x0 + 6, y0 - 60, 'b₂', GREEN, at='end', size=17, italic=True)
    s.text(690, 40, t['true'], BLUE, at='end', size=16, bold=True)
    s.text(690, 66, t['wrong'], RED, at='end', size=16, bold=True)
    return s


def box(t, num):
    s, k, x0, y0 = Sheet(700, 320), 100, 120, 270
    def at(x, y, z):  # y goes to the right, x to the back
        return x0 + y * k * 1.05 + x * 62, y0 - z * k * .95 - x * 40
    w, d, h = BOX
    c = {(x, y, z): at(x * w, y * d, z * h) for x in (0, 1) for y in (0, 1) for z in (0, 1)}
    s.poly([c[0, 0, 0], c[0, 1, 0], c[1, 1, 0], c[1, 0, 0]], fill=SAND, stroke=None)
    for p in c:
        for i in range(3):
            q = tuple(1 if j == i else v for j, v in enumerate(p))
            if q != p:
                back = p[0] == 1 and p[1] == 0 or q[0] == 1 and q[1] == 0 or (p == (0, 0, 0) and False)
                hidden = (1, 0, 0) in (p, q)
                s.line(*c[p], *c[q], GREY if hidden else INK, 1.5 if hidden or back else 2, '5 5' if hidden else '')
    s.line(*c[0, 0, 0], *c[1, 1, 0], BLUE, 3, '8 4')
    s.line(*c[0, 0, 0], *c[1, 1, 1], ORANGE, 4)
    a, b = c[0, 0, 0], c[0, 1, 0]
    s.text((a[0] + b[0]) / 2, y0 + 24, t['long'], size=17, bold=True)
    s.text((b[0] + c[1, 1, 0][0]) / 2 + 12, (b[1] + c[1, 1, 0][1]) / 2 + 14, t['wide'], at='start', size=17, bold=True)
    s.text(c[1, 1, 0][0] + 14, (c[1, 1, 0][1] + c[1, 1, 1][1]) / 2, t['high'], at='start', size=17, bold=True)
    s.text(500, 235, t['floor'], BLUE, at='start', size=17, bold=True)
    s.text(500, 90, t['stick'], ORANGE, at='start', size=17, bold=True)
    return s


def product(t, num):
    s = Sheet(700, 290)
    up, down = [[num(v) for v in Q1], [num(v) for v in Q2]], [[num(Q1[0]), num(Q2[0])], [num(Q1[1]), num(Q2[1])]]
    def rows(i, j):
        return (BLUE, .2) if i == 0 else (GREEN, .2)
    def cols(i, j):
        return (BLUE, .2) if j == 0 else (GREEN, .2)
    for y, right, answer, words in ((40, down, [['1', '0'], ['0', '1']], t['table']), (182, [['2'], ['1']], [['2'], ['−1']], t['ask'])):
        s.matrix(40, y, up, w=52, h=38, fill=rows)
        s.text(176, y + 45, '×', size=20)
        w, _ = s.matrix(202, y, right, w=52, h=38, fill=cols if len(right[0]) == 2 else None)
        s.text(202 + w + 26, y + 45, '=', size=20)
        s.matrix(202 + w + 52, y, answer, w=52, h=38, fill=(lambda i, j: (GREY, .35) if i == j else ('#fff', .1)) if len(right[0]) == 2 else rows)
        s.text(690, y + 45, words, at='end', size=15)
    s.text(92, 26, 'Qᵀ', size=17, bold=True)
    s.text(256, 26, 'Q', size=17, bold=True)
    s.text(420, 26, 'I', size=17, bold=True)
    s.text(92, 168, 'Qᵀ', size=17, bold=True)
    s.text(228, 168, 'v', size=17, bold=True)
    return s


def new_plank(t, num):
    s, k, x0, y0 = Sheet(700, 380), 76, 120, 320
    s.path(f'M30 {y0}C10 200 60 60 250 40C420 20 660 50 680 180C690 260 670 {y0} 620 {y0}Z', WATER, '#8fb4c0', 1.5)
    s.rect(0, y0, 700, 60, '#dfe6cf')
    hx, hy = x0 + HOUSE[0] * k, y0 - HOUSE[1] * k
    s.line(x0, y0, hx, hy, WOOD, 11)
    s.line(x0, y0, hx, y0, BLUE, 3, '7 5')
    s.line(hx, y0, hx, hy, GREEN, 3, '7 5')
    ruler(s, x0, y0, (1, 0), k, BLUE, wide=-11)
    ruler(s, x0, y0, (0, 1), k, GREEN)
    corner(s, hx, y0, 90, 180)
    house(s, hx, hy, t['house'])
    s.dot(x0, y0, INK, 8)
    s.text(x0 - 14, y0 + 24, t['post'], at='end', size=16, bold=True)
    s.text((x0 + hx) / 2 + 40, y0 + 34, t['five'], BLUE, size=16, bold=True)
    s.text(hx + 12, (y0 + hy) / 2 + 40, t['out'], GREEN, at='start', size=15, bold=True)
    s.text(x0 + 92, y0 - 142, t['new'], '#7a5b33', size=17, bold=True)
    for f in (.3, .48, .66):
        duck(s, x0 + (hx - x0) * f, y0 - (y0 - hy) * f - 2, 1.05)
    return s


def way(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((pond, three, tables, frog, leaning, box, product, new_plank, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
