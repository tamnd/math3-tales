"""The seven pictures of A2 12.1, drawn from the copper sheet, the rug and the orders in sums.py."""
from math import atan2, cos, degrees, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import ORDERS, U, V, W, add, area

COPPER, PALE = '#d98a5b', '#dce8f3'
PORTER = ('edmund', dict(coat='#5f7565', hair='#8c8c8c'))
VW = add(V, W)
TEXT = {
    'en': dict(
        box='rectangle', corners='pale corners', copper='copper', tile='1 tile',
        order=['u first, then v', 'v first, then u'],
        rug=['out along v', 'back along w', 'what is left'], gone='uncovered',
        pieces=['2e₁ and e₁', '2e₁ and 3e₂', 'e₂ and e₁', 'e₂ and 3e₂'], none='0', plus='6 tiles', minus='−1 tile',
        lean=['v − u', 'v', 'v + u'], area='area',
        road=[('Two countings', '5 and −5'), ('Fair to each edge', '5 − 3 = 2 tiles of rug'), ('The same edge twice', 'always 0'),
              ('The edge v + w twice', 'so the sign must turn'), ('Four pieces', '5 times one tile'), ('n edges', 'the determinant')],
        titles=['A copper sheet with four slanted sides in a rectangle of 3 by 4 tiles. The porter stands beside it',
                'The same sheet twice. On the left an arrow turns from u to v, on the right from v to u',
                'Three pictures of a rug: 5 tiles covered, 3 tiles uncovered, 2 tiles left. Two equal triangles are dark in the second one',
                'Four boxes: two flat lines with the number 0, six blue tiles, and one orange tile with a minus',
                'Three slanted sheets over the same base u. Their upper sides lie on one dashed line',
                'Six orders of 1, 2, 3 in a ring, with plus and minus in turn',
                'Six steps: two countings, fair to each edge, the same edge twice, v + w twice, four pieces, n edges']),
    'vi': dict(
        box='hình chữ nhật', corners='các góc màu nhạt', copper='đồng', tile='1 viên',
        order=['u trước, v sau', 'v trước, u sau'],
        rug=['đẩy ra theo v', 'kéo về theo w', 'phần còn lại'], gone='để lộ ra',
        pieces=['2e₁ và e₁', '2e₁ và 3e₂', 'e₂ và e₁', 'e₂ và 3e₂'], none='0', plus='6 viên', minus='−1 viên',
        lean=['v − u', 'v', 'v + u'], area='diện tích',
        road=[('Hai lần đếm', '5 và −5'), ('Công bằng từng cạnh', '5 − 3 = 2 viên thảm'), ('Một cạnh đưa hai lần', 'luôn là 0'),
              ('Đưa v + w hai lần', 'nên dấu phải đổi'), ('Bốn mảnh', 'gấp 5 lần một viên'), ('n cạnh', 'định thức')],
        titles=['Tấm đồng bốn cạnh xiên trong hình chữ nhật 3 nhân 4 viên gạch. Bác gác kho đứng bên cạnh',
                'Cùng một tấm vẽ hai lần. Bên trái mũi tên xoay từ u sang v, bên phải từ v sang u',
                'Ba hình tấm thảm: phủ 5 viên, để lộ 3 viên, còn lại 2 viên. Hình giữa có hai tam giác bằng nhau tô đậm',
                'Bốn ô: hai đoạn thẳng dẹt ghi số 0, sáu viên màu xanh, và một viên màu cam có dấu trừ',
                'Ba tấm xiên trên cùng một đáy u. Cạnh trên của chúng nằm trên một đường đứt nét',
                'Sáu thứ tự của 1, 2, 3 xếp thành vòng, dấu cộng và dấu trừ xen nhau',
                'Sáu bước: hai lần đếm, công bằng từng cạnh, một cạnh hai lần, v + w hai lần, bốn mảnh, n cạnh']),
}


def grid(s, p, xs, ys, colour='#d8d2c4', fill=SAND):
    (a, b), (c, d) = xs, ys
    x, y = p(a, d)
    s.rect(x, y, (b - a) * p.u, (d - c) * p.v, fill)
    for i in range(a, b + 1):
        s.line(*p(i, c), *p(i, d), colour, 1.2)
    for j in range(c, d + 1):
        s.line(*p(a, j), *p(b, j), colour, 1.2)


def para(s, p, o, u, v, fill, opacity=.8, stroke=INK, width=2):
    s.poly([p(*o), p(*add(o, u)), p(*add(o, u, v)), p(*add(o, v))], fill, stroke, width, opacity)


def turn(s, p, a, b, r, colour):
    """An arc with a head, from the direction a to the direction b."""
    x, y = p(0, 0)
    s0, s1 = degrees(atan2(a[1], a[0])), degrees(atan2(b[1], b[0]))
    n = 24
    pts = [(x + r * cos(radians(s0 + (s1 - s0) * i / n)), y - r * sin(radians(s0 + (s1 - s0) * i / n))) for i in range(n + 1)]
    s.curve(pts[:-9], colour, 3.5)
    s.arrow(*pts[-10], *pts[-1], colour, 3.5, head=15)


def sheet(t, num):
    s = Sheet(700, 330)
    p = Plane(60, 295, 66)
    grid(s, p, (0, 4), (0, 4))
    s.poly([p(0, 0), p(3, 0), p(3, 4), p(0, 4)], PALE, INK, 2.5)
    for x in (1, 2):
        s.line(*p(x, 0), *p(x, 4), '#d8d2c4', 1.2)
    for y in (1, 2, 3):
        s.line(*p(0, y), *p(3, y), '#d8d2c4', 1.2)
    para(s, p, (0, 0), U, V, COPPER, .9)
    s.line(*p(2, 1), *p(3, 1), GREY, 1.5, '5 4')
    s.line(*p(2, 0), *p(2, 1), GREY, 1.5, '5 4')
    s.line(*p(0, 3), *p(1, 3), GREY, 1.5, '5 4')
    s.line(*p(1, 3), *p(1, 4), GREY, 1.5, '5 4')
    for x, y, w in ((1.45, .22, '1'), (2.5, .42, '1'), (2.78, 1.75, '1½'), (1.55, 3.6, '1'), (.5, 3.42, '1'), (.28, 2.2, '1½')):
        q = p(x, y)
        s.text(q[0], q[1] + 5, w, size=15)
    s.arrow(*p(0, 0), *p(*U), INK, 4, head=16)
    s.arrow(*p(0, 0), *p(*V), INK, 4, head=16)
    s.text(p(1.2, .85)[0], p(1.2, .85)[1], 'u', size=19, bold=True)
    s.text(p(.86, 1.8)[0], p(.86, 1.8)[1], 'v', size=19, bold=True)
    for i, (word, calc, colour) in enumerate(((t['box'], '3 · 4 = 12', 'none'), (t['corners'], '1 + 1 + 1 + 1 + 1½ + 1½ = 7', PALE), (t['copper'], '12 − 7 = 5', COPPER))):
        y = 70 + 62 * i
        s.rect(356, y - 15, 20, 20, colour, INK, 1.5)
        s.text(388, y, word, at='start', bold=True)
        s.text(388, y + 23, calc, at='start', size=16)
    s.add(kit.person(PORTER, 632, 305, 1.25, -1))
    return s


def two(t, num):
    s = Sheet(700, 320)
    for k, (a, b) in enumerate(((U, V), (V, U))):
        p = Plane(90 + 340 * k, 262, 52)
        grid(s, p, (0, 4), (0, 4))
        colour = BLUE if k == 0 else ORANGE
        para(s, p, (0, 0), U, V, COPPER, .55)
        s.arrow(*p(0, 0), *p(*U), INK, 4, head=16)
        s.arrow(*p(0, 0), *p(*V), INK, 4, head=16)
        s.text(p(2.2, .78)[0] + 6, p(2.2, .78)[1] + 8, 'u', size=19, bold=True)
        s.text(p(.72, 3.05)[0] - 4, p(.72, 3.05)[1], 'v', size=19, bold=True)
        turn(s, p, a, b, 70, colour)
        s.text(*p(1.95, 2.3), num(area(a, b)), size=30, bold=True)
        s.text(p(2, 0)[0], 298, t['order'][k], bold=True)
    return s


def rug(t, num):
    s = Sheet(700, 290)
    for k in range(3):
        p = Plane(40 + 230 * k, 240, 48)
        grid(s, p, (0, 4), (0, 4))
        if k < 2:
            para(s, p, (0, 0), U, V, BLUE, .45 if k == 0 else .2, INK if k == 0 else GREY)
        if k == 1:
            para(s, p, V, U, W, ORANGE, .5)
            for o in ((0, 0), U):
                s.poly([p(*o), p(*add(o, V)), p(*add(o, VW))], INK, INK, 1.2, .55)
            s.arrow(*p(*V), *p(*VW), ORANGE, 4, head=15)
            s.arrow(*p(*add(U, V)), *p(*add(U, VW)), ORANGE, 4, head=15)
            s.text(p(.28, 2.35)[0], p(.28, 2.35)[1], 'w', size=18, bold=True)
        if k == 0:
            s.arrow(*p(0, 0), *p(*V), BLUE, 4, head=15)
            s.arrow(*p(*U), *p(*add(U, V)), BLUE, 4, head=15)
            s.text(p(.3, 1.9)[0], p(.3, 1.9)[1], 'v', size=18, bold=True)
        if k == 2:
            para(s, p, (0, 0), U, VW, BLUE, .45)
            s.arrow(*p(0, 0), *p(*VW), BLUE, 4, head=15)
            s.arrow(*p(*U), *p(*add(U, VW)), BLUE, 4, head=15)
            s.text(p(.55, 1.72)[0], p(.55, 1.72)[1], 'v + w', size=17, bold=True)
        s.line(*p(0, 0), *p(*U), INK, 4)
        s.text(p(1.1, .1)[0] + 6, p(1.1, .1)[1], 'u', size=18, bold=True)
        x, y = ((1.5, 1.85), (1.55, 2.5), (1, .82))[k]
        s.text(p(x, y)[0], p(x, y)[1], ('5', '−3', '2')[k], size=26 if k < 2 else 22, bold=True)
        s.text(p(2, 0)[0], 272, t['rug'][k], bold=True)
    return s


def pieces(t, num):
    s = Sheet(700, 360)
    for k in range(4):
        x, y = 20 + 335 * (k % 2), 12 + 174 * (k // 2)
        s.rect(x, y, 325, 164, '#fff', GREY, 1.5, 8)
        s.text(x + 20, y + 34, t['pieces'][k], at='start', bold=True, size=17)
        c, o, w = 36, (x + 175, y + 140), ''
        if k == 0:
            s.arrow(o[0], o[1] - 30, o[0] + 2 * c, o[1] - 30, INK, 4, head=14)
            s.arrow(o[0], o[1] - 38, o[0] + c, o[1] - 38, INK, 4, head=14)
            w = t['none']
        if k == 1:
            for i in range(2):
                for j in range(3):
                    s.rect(o[0] + i * c, o[1] - (j + 1) * c, c, c, BLUE, '#fff', 2, opacity=.6)
            s.arrow(*o, o[0] + 2 * c, o[1], INK, 4, head=14)
            s.arrow(*o, o[0], o[1] - 3 * c, INK, 4, head=14)
            w = t['plus']
        if k == 2:
            s.rect(o[0], o[1] - c, c, c, ORANGE, '#fff', 2, opacity=.6)
            s.arrow(*o, o[0] + c, o[1], INK, 4, head=14)
            s.arrow(*o, o[0], o[1] - c, INK, 4, head=14)
            w = t['minus']
        if k == 3:
            s.arrow(o[0] + 20, o[1], o[0] + 20, o[1] - 3 * c, INK, 4, head=14)
            s.arrow(o[0] + 28, o[1], o[0] + 28, o[1] - c, INK, 4, head=14)
            w = t['none']
        s.text(x + 84, y + 100, w, size=24, bold=True)
    return s


def pile(t, num):
    s = Sheet(700, 300)
    x0 = (110, 270, 462)
    for k, m in enumerate((-1, 0, 1)):
        p, v = Plane(x0[k], 220, 40), add(V, (m * U[0], m * U[1]))
        n = 13
        for i in range(n + 1):
            a = tuple(c * i / n for c in v)
            s.line(*p(*a), *p(*add(a, U)), BLUE if i % n else INK, 3 if i % n == 0 else 2)
        s.line(*p(*v), *p(0, 0), INK, 2)
        s.line(*p(*add(U, v)), *p(*U), INK, 2)
        lo, hi = min(0, v[0]) - .5, max(2, v[0] + 2) + .5
        s.line(*p(lo, 2.5 + lo / 2), *p(hi, 2.5 + hi / 2), GREY, 1.5, '6 5')
        s.line(*p(lo, lo / 2), *p(hi, hi / 2), GREY, 1.5, '6 5')
        s.text(p(1.25, 0)[0], p(1.25, 0)[1] + 8, 'u', size=18, bold=True)
        cx = p(1, 0)[0]
        s.text(cx, 262, t['lean'][k], bold=True, size=17)
        s.text(cx, 284, f"{t['area']} {num(area(U, v))}", size=15)
    return s


def orders(t, num):
    s = Sheet(700, 330)
    ring = [(1, 2, 3), (2, 1, 3), (2, 3, 1), (3, 2, 1), (3, 1, 2), (1, 3, 2)]
    sign = {o: g for o, _, g in ORDERS}
    at = [(350 + 220 * sin(radians(60 * i)), 165 - 125 * cos(radians(60 * i))) for i in range(6)]
    for i in range(6):
        s.line(*at[i], *at[(i + 1) % 6], GREY, 2.5)
    for o, (x, y) in zip(ring, at, strict=True):
        plus = sign[o] > 0
        s.rect(x - 66, y - 26, 132, 52, '#fff', r=9)
        s.rect(x - 66, y - 26, 132, 52, BLUE if plus else ORANGE, INK, 1.5, 9, .22)
        s.text(x - 16, y + 7, ' '.join(map(str, o)), size=20, bold=True)
        s.text(x + 44, y + 8, '+' if plus else '−', size=26, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (title, one) in enumerate(zip(t['titles'], (sheet, two, rug, pieces, pile, orders, road), strict=True), 1):
        one(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
