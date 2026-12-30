"""The seven pictures of A1 11.2: the cat on the scales, the cord above the table, and the two equations."""
import re
from math import cos, pi, radians, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ATA, ATB, BEST, NEAR, OTHER, P3, A, B, fit

TEXT = {
    'en': dict(
        cat='cat', basket='basket', third='both', kg='kg', plane='all that two weights can say', b='b, the readings', column='column', table='table', sep=',',
        side='The same triangle, seen from the side', short='shortest', long='longer', off='tail on the table', hand="Oliver's hand",
        counts='how often on the scales', pair='pale: both at the same time', sums='sum of the readings', x='cat c (kg)', y='basket k (kg)', fit='fit: 9, 9, 9 at every point', heard='readings', fitted='fit', again='the same',
        road=[('Readings', '3, 4, 10'), ('Ax ≈ b', 'one row each'), ('Right angle', 'the shortest cord'),
              ('A test per column', 'its product with r is 0'), ('Normal equations', 'as many as unknowns'), ('Best answer', 'cat 4, basket 5')],
        titles=['Three weighings: the cat alone 3, the basket alone 4, both together 10',
                'A plane with two arrows for the columns. Four times the first and five times the second lead to the point p. The point b stands right above p',
                'A lamp above a table with a straight cord to p and slanted cords to other points. Beside it the right triangle with the sides √3, √2 and √5',
                'The transpose of A times A gives the table 2, 1, 1, 2. The transpose of A times b gives 13 and 14',
                'The line c + k = 9 with the points (4, 5), (2, 7) and (8, 1) on it',
                'The matrix P sends the column 3, 4, 10 to 4, 5, 9, and sends 4, 5, 9 to itself',
                'Six steps from the readings to the best answer']),
    'vi': dict(
        cat='mèo', basket='giỏ', third='cả hai', kg='kg', plane='mọi điều hai cân nặng có thể nói', b='b, ba số chỉ của cân', column='cột', table='mặt bàn', sep=';',
        side='Vẫn tam giác ấy, nhìn từ bên cạnh', short='ngắn nhất', long='dài hơn', off='đuôi gác trên bàn', hand='tay của Oliver',
        counts='số lần lên cân', pair='ô nhạt: lên cân cùng nhau', sums='tổng các số chỉ', x='mèo c (kg)', y='giỏ k (kg)', fit='giá trị khớp ở mọi điểm: 9; 9; 9', heard='số chỉ', fitted='khớp', again='như cũ',
        road=[('Số chỉ của cân', '3; 4; 10'), ('Ax ≈ b', 'mỗi lần cân một hàng'), ('Góc vuông', 'sợi dây ngắn nhất'),
              ('Mỗi cột một phép thử', 'tích với r bằng 0'), ('Phương trình chuẩn', 'nhiều bằng số ẩn'), ('Nghiệm', 'mèo 4, giỏ 5')],
        titles=['Ba lần cân: mèo 3, giỏ 4, cả hai 10',
                'Một mặt phẳng với hai mũi tên là hai cột. Bốn lần cột thứ nhất và năm lần cột thứ hai dẫn tới điểm p. Điểm b đứng ngay phía trên p',
                'Ngọn đèn trên mặt bàn, một sợi dây thẳng góc tới p và các sợi dây xiên tới điểm khác. Bên cạnh là tam giác vuông có các cạnh √3, √2 và √5',
                'Chuyển vị của A nhân A cho bảng 2, 1, 1, 2. Chuyển vị của A nhân b cho 13 và 14',
                'Đường thẳng c + k = 9 với các điểm (4; 5), (2; 7) và (8; 1)',
                'Ma trận P đưa cột 3, 4, 10 tới 4, 5, 9, và giữ nguyên cột 4, 5, 9',
                'Sáu bước từ số chỉ của cân đến nghiệm bình phương tối thiểu']),
}
STRAW = '#d8b24c'


def tray(s, x, y, w, full):
    """A basket whose floor is at y. The front hides the lower part of the cat."""
    s.path(f'M{x - w / 2} {y - 34}L{x - w / 2 + 9} {y}H{x + w / 2 - 9}L{x + w / 2} {y - 34}Z', fill=STRAW, stroke=INK, width=1.5, opacity=1 if not full else .96)
    for k in (11, 22):
        s.line(x - w / 2 + 3 + k / 4, y - 34 + k, x + w / 2 - 3 - k / 4, y - 34 + k, INK, 1)


def weighings(t, num):
    s, top = Sheet(700, 300), 150
    s.rect(20, 262, 660, 8, '#b9a27e')
    for i, v in enumerate(B):
        x = (100, 385, 580)[i]
        s.line(x - 62, top, x + 62, top, INK, 5)
        s.poly([(x - 26, top + 3), (x + 26, top + 3), (x + 48, 262), (x - 48, 262)], SAND, INK, 1.5)
        s.dot(x, top + 62, INK, 32)
        s.dot(x, top + 62, '#fff', 30)
        for k in range(12):
            a = pi / 2 - 2 * pi * k / 12
            s.line(x + 25 * cos(a), top + 62 - 25 * sin(a), x + 29 * cos(a), top + 62 - 29 * sin(a), INK, 1)
        a = pi / 2 - 2 * pi * v / 12
        s.line(x, top + 62, x + 22 * cos(a), top + 62 - 22 * sin(a), ORANGE, 3)
        s.text(x, 290, f"{(t['cat'], t['basket'], t['third'])[i]}: {v} {t['kg']}", bold=True, size=17)
    first = kit.cat(108, top - 3, 1.35, look=-1)
    s.add(re.sub(r'<path d="M-12 -3[^>]*>', '', first))
    # the tail of the first cat goes on to the table beside the scales
    s.path(f'M122 {top - 9}C172 {top - 24} 158 {top + 60} 196 256C206 262 222 262 232 252', stroke=INK, width=7, extra='stroke-linecap="round"')
    tray(s, 385, top - 3, 96, False)
    s.add(kit.cat(580, top - 14, 1.35))
    tray(s, 580, top - 3, 100, True)
    s.line(690, 40, 633, top - 40, '#2f6f8f', 13)
    s.dot(631, top - 37, '#f0cba8', 8)
    s.text(620, 30, t['hand'], size=15)
    s.text(182, 186, t['off'], at='start', size=15)
    return s


def view(az, el, ox, oy, u):
    """A true straight-down projection of space, so lengths and right angles keep their relations."""
    a, e = radians(az), radians(el)

    def at(x, y, z):
        return ox + u * (cos(a) * y - sin(a) * x), oy - u * (sin(e) * (-cos(a) * x - sin(a) * y) + cos(e) * z)
    return at


def above(t, num):
    """The plane lies like a table here: the first two directions are in the plane, the third is the residual's."""
    s, at = Sheet(700, 330), view(-22, 27, 120, 240, 38)

    def place(x, h=0):
        c, k = x
        return at((c - k) / sqrt(2), 3 * (c + k) / sqrt(6), h)
    s.poly([at(*c, 0) for c in ((-5.2, -1.2), (4.6, -1.2), (4.6, 13), (-5.2, 13))], '#e9dcc3', opacity=.75)
    for k in range(1, 9):
        for one, two in (((k, 0), (k, 5)), ((0, k), (4, k))):
            if max(one[0], two[0]) <= 4 and max(one[1], two[1]) <= 5:
                s.line(*place(one), *place(two), '#fff', 1.2)
    (c, k), zero = BEST, place((0, 0))
    p, b = place(BEST), place(BEST, sqrt(3))
    s.line(*place((c, 0)), *p, BLUE, 1.5, '4 4')
    s.line(*place((0, k)), *p, ORANGE, 1.5, '4 4')
    s.arrow(*zero, *place((c, 0)), BLUE, 3.5)
    s.arrow(*zero, *place((0, k)), ORANGE, 3.5)
    x, y = place((c, 0))
    s.text(x - 20, y + 25, f"{num(float(c))} × {t['column']} “{t['cat']}”", size=15)
    x, y = place((0, k))
    s.text(x - 40, y - 13, f"{num(float(k))} × {t['column']} “{t['basket']}”", at='middle', size=15)
    s.dot(*zero, INK, 5)
    s.text(zero[0] - 8, zero[1] + 20, '0', bold=True)
    s.poly([at(*q) for q in ((-.707 + .5, 11.02, 0), (-.707 + .5, 11.02, .5), (-.707, 11.02, .5))], stroke=INK, width=1.5, closed=False)
    s.line(*b, *p, INK, 3)
    s.dot(*b, ORANGE, 8)
    s.dot(*p, BLUE, 7)
    s.text(b[0], b[1] - 54, t['b'], bold=True)
    s.text(b[0], b[1] - 34, f"({t['sep'].join(map(str, B))})", size=15)
    s.text(p[0] + 26, p[1] + 4, 'p', at='start', bold=True, size=17)
    s.text(p[0] + 26, p[1] + 24, f"({t['sep'].join(map(str, NEAR))})", at='start', size=15)
    s.text(686, 312, t['plane'], at='end', size=15)
    return s


def cord(t, num):
    s, at = Sheet(700, 340), view(-60, 24, 175, 262, 34)
    s.poly([at(*c) for c in ((-3, -3.6, 0), (3, -3.6, 0), (3, 3.6, 0), (-3, 3.6, 0))], '#e9dcc3', INK, 1.5)
    s.text(40, 330, t['table'], at='start', size=15)
    lamp, foot = at(0, 0, 5), at(0, 0, 0)
    for q in ((1.6, 2.2), (-2, 1.7), (-.4, -2.6)):
        s.line(*lamp, *at(*q, 0), GREY, 1.6, '5 4')
        s.dot(*at(*q, 0), GREY, 5)
    s.line(*lamp, *foot, INK, 3)
    s.poly([at(*c) for c in ((0, .5, 0), (0, .5, .5), (0, 0, .5))], stroke=INK, width=1.5, closed=False)
    s.dot(*foot, BLUE, 7)
    s.dot(*lamp, ORANGE, 10)
    s.text(lamp[0] + 18, lamp[1] + 5, 'b', at='start', bold=True, size=18)
    s.text(foot[0] - 14, foot[1] + 20, 'p', bold=True, size=18)
    q = at(1.6, 2.2, 0)
    s.text(q[0] + 14, q[1] + 5, 'q', bold=True, size=18)
    # on the right the triangle b, p, q for the answer (3, 6): the sides are the roots of 3, 2 and 5
    s.text(530, 30, t['side'], bold=True, size=15)
    x, y, u = 455, 268, 105
    b, q = (x, y - 3 ** .5 * u), (x + 2 ** .5 * u, y)
    s.line(x - 55, y, x + 210, y, '#b9a27e', 5)
    s.poly([(x, y), b, q], SAND, INK, 1.2)
    s.line(*b, x, y, INK, 3.5)
    s.line(*b, *q, GREY, 2.5, '5 4')
    s.path(f'M{x + 15} {y}v-15h-15', stroke=INK, width=1.5)
    s.dot(*b, ORANGE, 9)
    s.dot(x, y, BLUE, 7)
    s.dot(*q, GREY, 6)
    s.text(x - 14, y - 100, '√3', at='end', size=18, bold=True)
    s.text(x - 14, y - 78, t['short'], at='end', size=15)
    s.text(x + 98, y - 104, '√5', at='start', size=18, bold=True)
    s.text(x + 98, y - 82, t['long'], at='start', size=15)
    s.text(x + 74, y - 12, '√2', size=18, bold=True)
    s.text(b[0] + 18, b[1] + 4, 'b', at='start', size=18, bold=True)
    for v, name, answer in ((x, 'p', BEST), (q[0], 'q', OTHER)):
        s.text(v, y + 28, name, size=18, bold=True)
        s.text(v, y + 50, f"({t['sep'].join(str(k) for k in fit(answer))})", size=15)
    return s


def products(t, num):
    s, w, h = Sheet(700, 360), 50, 40
    names, turned = (t['cat'], t['basket']), [list(r) for r in zip(*A, strict=True)]
    for y, right, answer, word, square in ((44, A, ATA, t['counts'], True), (212, [[v] for v in B], [[v] for v in ATB], t['sums'], False)):
        mid, x2 = y + 68, 448 if square else 393
        s.matrix(110, y + 22, turned, w, h)
        for i, name in enumerate(names):
            s.text(94, y + 48 + i * 45, name, at='end', size=15)
        s.text(186, y + 8, 'A', bold=True, size=17)
        s.text(194, y + 1, 'T', at='start', size=14)
        s.text(292, mid + 4, '·', size=24, bold=True)
        s.matrix(320, y, right, w, h)
        for j, name in enumerate(names if square else ['b']):
            s.text(345 + j * 55, y - 12, name, size=15 if square else 17, bold=not square)
        s.text(x2, mid + 2, '=', size=22)
        s.matrix(x2 + 30, y + 22, answer, w, h, (lambda i, j: (BLUE, .28 if i == j else .12)) if square else (lambda i, j: (ORANGE, .2)))
        for j, name in enumerate(names if square else []):
            s.text(x2 + 55 + j * 55, y + 8, name, size=15)
        s.text(x2 + 30, y + 132, word, at='start', size=15)
        if square:
            s.text(x2 + 30, y + 152, t['pair'], at='start', size=15)
    return s


def many(t, num):
    s = Sheet(700, 370)
    p = s.plane(120, 312, 26, (0, 10), (0, 10), names=('', ''))
    s.text(p(5, 0)[0], 356, t['x'], size=15)
    s.text(p(0, 10)[0] - 30, 22, t['y'], at='start', size=15)
    s.line(*p(0, 9), *p(9, 0), BLUE, 4)
    s.text(*p(6.2, 7.2), 'c + k = 9', at='start', bold=True, size=17)
    for c, k in ((2, 7), (4, 5), (8, 1)):
        x, y = p(c, k)
        s.dot(x, y, ORANGE, 7)
        s.text(x + 12, y - 8, f"({c}{t['sep']}{k})", at='start', size=15)
        s.line(430, y, 430 + c * 22, y, INK, 16)
        s.line(430 + c * 22 + 15, y, 430 + c * 22 + 15 + k * 22, y, STRAW, 16)
        s.text(430 + c * 11, y - 14, f"{t['cat']} {c}", size=14)
        s.text(430 + c * 22 + 15 + max(k * 11, 14), y - 14, f"{t['basket']} {k}", size=14)
    s.text(540, 346, t['fit'], size=15, bold=True)
    return s


def machine(t, num):
    s, y = Sheet(700, 230), 60
    for i, (x, col, word) in enumerate(((60, B, t['heard']), (330, NEAR, t['fitted']), (600, NEAR, t['again']))):
        s.matrix(x, y, [[v] for v in col], 54, 38, lambda a, b, i=i: (ORANGE if i == 0 else BLUE, .2))
        s.text(x + 27, y - 20, word, bold=True)
        if i < 2:
            mid = y + 62
            s.arrow(x + 72, mid, x + 252, mid, INK, 2.5)
            s.rect(x + 122, mid - 28, 76, 56, SAND, INK, 1.5, r=8)
            s.text(x + 160, mid + 8, 'P', size=22, bold=True)
    assert [sum(a * b for a, b in zip(r, B, strict=True)) / 3 for r in P3] == [float(v) for v in NEAR]
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (weighings, above, cord, products, many, machine, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
