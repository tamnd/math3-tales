"""The six pictures of N2 16.3, drawn from the numbers in sums.py."""
import math
from itertools import combinations

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import A, B, U, V, area, shadows

TEXT = {
    'en': dict(
        one='1st', two='2nd', east='east', north='north', up='up', steps='{} steps', lands=['two directions', 'three directions', 'four directions'],
        wait=['0 steps', '1 step', '2 steps', '3 steps', '4 steps'],
        road=[('Two steps', 'span a piece'), ('The order', 'makes the sign'), ('Same step twice', 'gives 0'), ('Three shadows', 'for a leaning piece'), ('k steps', 'sums of building blocks'), ('Brackets', 'with the order kept')],
        titles=['A parallelogram on the steps (2, 0.5) and (0.7, 1.5) in a rectangle 2.7 by 2, with the pale pieces 0.5, 0.525 and 0.35, each twice, and Oliver with his arm stretched out beside it',
                'The same parallelogram twice: on the left from u to v with plus 2.65, on the right from v to u with minus 2.65',
                'A leaning parallelogram in space with its shadows on two walls and on the floor: 6, minus 3 and 1',
                'Rows of small boxes with lists of directions: 1, 2, 1 in the plane, 1, 3, 3, 1 in space and 1, 4, 6, 4, 1 with four directions',
                'A table two by two with the products of y dx and x dy with dx and minus dy: 0, minus y dx dy, x dy dx which is minus x dx dy, and 0',
                'Six boxes: two steps, the order, the same step twice, three shadows, k steps, brackets']),
    'vi': dict(
        one='thứ nhất', two='thứ hai', east='đông', north='bắc', up='lên trên', steps='{} bước', lands=['hai hướng', 'ba hướng', 'bốn hướng'],
        wait=['0 bước', '1 bước', '2 bước', '3 bước', '4 bước'],
        road=[('Hai bước', 'dựng nên một mảnh'), ('Thứ tự', 'làm ra dấu'), ('Trùng nhau', 'thì được 0'), ('Ba cái bóng', 'của mảnh nằm nghiêng'), ('k bước', 'tổng các viên gạch'), ('Mở ngoặc', 'mà giữ thứ tự')],
        titles=['Hình bình hành trên hai bước (2; 0,5) và (0,7; 1,5) nằm trong hình chữ nhật 2,7 nhân 2, các mảnh nhạt 0,5, 0,525 và 0,35, mỗi loại hai mảnh, và Oliver giơ tay đứng bên cạnh',
                'Cùng một hình bình hành hai lần: bên trái từ u tới v với cộng 2,65, bên phải từ v tới u với trừ 2,65',
                'Một hình bình hành nghiêng trong không gian với các bóng trên hai vách và trên sàn: 6, trừ 3 và 1',
                'Các hàng ô nhỏ ghi danh sách hướng: 1, 2, 1 trong mặt phẳng, 1, 3, 3, 1 trong không gian và 1, 4, 6, 4, 1 khi có bốn hướng',
                'Bảng hai nhân hai với các tích của y dx và x dy với dx và trừ dy: 0, trừ y dx dy, x dy dx tức là trừ x dx dy, và 0',
                'Sáu ô: hai bước, thứ tự, trùng nhau, ba cái bóng, k bước, mở ngoặc']),
}


def view(x0, y0, unit, az=-35, el=28):
    a, e = math.radians(az), math.radians(el)

    def at(x, y, z):
        right, near = y * math.cos(a) - x * math.sin(a), x * math.cos(a) + y * math.sin(a)
        return x0 + unit * right, y0 - unit * (z * math.cos(e) - near * math.sin(e))
    return at


def cut(t, num):
    s = Sheet(700, 340)
    k, x0, y0 = 132, 70, 300

    def p(x, y):
        return x0 + k * x, y0 - k * y
    w, h = U[0] + V[0], U[1] + V[1]
    s.rect(*p(0, h), k * w, k * h, PALE, GREY, 1.5)
    s.line(*p(U[0], 0), *p(*U), GREY, 1.5, dash='5 5'), s.line(*p(*U), *p(w, U[1]), GREY, 1.5, dash='5 5')
    s.line(*p(V[0], h), *p(*V), GREY, 1.5, dash='5 5'), s.line(*p(*V), *p(0, V[1]), GREY, 1.5, dash='5 5')
    s.poly([p(0, 0), p(*U), p(w, h), p(*V)], ORANGE, ORANGE, 2, opacity=.35)
    s.arrow(*p(0, 0), *p(*U), BLUE, 5, head=15), s.arrow(*p(0, 0), *p(*V), BLUE, 5, head=15)
    s.text(*p(1.36, .96), num(area(U, V)), bold=True, size=30)
    for x, y, v in ((1.5, .12, .5), (1.25, 1.8, .5), (.25, 1.2, .525), (2.46, .76, .525), (2.35, .2, .35), (.35, 1.72, .35)):
        s.text(*p(x, y), num(v, 3) if v == .525 else num(v), size=16)
    s.text(*p(1.15, .4), 'u', BLUE, bold=True, italic=True, size=20), s.text(*p(.55, .82), 'v', BLUE, bold=True, italic=True, size=20)
    s.text(p(w / 2, 0)[0], y0 + 25, num(w), size=16), s.text(x0 - 12, p(0, h / 2)[1], num(h), at='end', size=16)
    s.add(kit.person('oliver', 560, 300, 1.35, -1, 20))
    return s


def orders(t, num):
    s = Sheet(700, 300)
    k = 105
    for x0, first, second, a, b in ((40, 'u', 'v', U, V), (385, 'v', 'u', V, U)):
        y0 = 235

        def p(x, y, x0=x0, y0=y0):
            return x0 + k * x, y0 - k * y
        good = area(a, b) > 0
        s.poly([p(0, 0), p(*a), p(a[0] + b[0], a[1] + b[1]), p(*b)], ORANGE if good else BLUE, INK, 1.5, opacity=.28)
        s.arrow(*p(0, 0), *p(*a), INK, 5, head=15), s.arrow(*p(0, 0), *p(*b), GREY, 5, head=15)
        wa, wb = math.atan2(a[1], a[0]), math.atan2(b[1], b[0])
        arc = [p(.62 * math.cos(wa + (wb - wa) * i / 20), .62 * math.sin(wa + (wb - wa) * i / 20)) for i in range(21)]
        s.curve(arc[:-3], ORANGE if good else BLUE, 4)
        s.arrow(*arc[-5], *arc[-1], ORANGE if good else BLUE, 4, head=13)
        for name, q, order in ((first, a, 'one'), (second, b, 'two')):
            low = q == U
            s.text(*p(q[0] * (.72 if low else 1) + (.12 if low else -.1 if order == 'two' else -.45), q[1] * .72 - .22 if low else q[1] + .1), f'{name}: {t[order]}', at='middle' if low else 'middle', bold=order == 'one', size=17)
        s.text(*p(1.5, .98), num(area(a, b), sign=True), bold=True, size=28)
    return s


def three(t, num):
    s = Sheet(700, 470)
    at = view(322, 372, 62, az=-48, el=34)
    # walls behind: x = -1.6 (north and up) and y = 4.4 (east and up); the piece hangs LIFT above the floor
    wx, wy, top, far, lift = -1.3, 4, 4.3, 2, 1.1
    s.poly([at(wx, -.3, 0), at(wx, wy, 0), at(wx, wy, top), at(wx, -.3, top)], '#f3f5f7', GREY, 1.2)
    s.poly([at(wx, wy, 0), at(far, wy, 0), at(far, wy, top), at(wx, wy, top)], '#e9edf0', GREY, 1.2)
    s.poly([at(wx, -.3, 0), at(wx, wy, 0), at(far, wy, 0), at(far, -.3, 0)], SAND, GREY, 1.2)
    c = [(x, y, z + lift) for x, y, z in ((0, 0, 0), A, tuple(p + q for p, q in zip(A, B, strict=True)), B)]
    s.poly([at(wx, y, z) for x, y, z in c], BLUE, opacity=.35), s.poly([at(x, wy, z) for x, y, z in c], BLUE, opacity=.35), s.poly([at(x, y, 0) for x, y, z in c], BLUE, opacity=.35)
    for x, y, z in c:
        s.line(*at(x, y, z), *at(x, y, 0), GREY, 1.1, dash='4 4')
    s.poly([at(*q) for q in c], ORANGE, ORANGE, 2.5, opacity=.38)
    for q in (c[1], c[3]):
        s.arrow(*at(*c[0]), *at(*q), INK, 4, head=13)
    big, side, floor = shadows(A, B)
    for place, number, size in (((wx, 1.5, 1.5 + lift), str(big), 26), ((.5, wy, 1.5 + lift), f'−{abs(side)}', 22), ((.5, 1.5, 0), str(floor), 20)):
        x, y = at(*place)
        s.text(x, y + size / 3, number, INK, bold=True, size=size)
    o = (30, 440)
    z = at(0, 0, 0)
    for name, d in (('east', (1, 0, 0)), ('north', (0, 1, 0)), ('up', (0, 0, 1))):
        q = at(*d)
        e = (o[0] + 50 + .6 * (q[0] - z[0]), o[1] - 20 + .6 * (q[1] - z[1]))
        s.arrow(o[0] + 50, o[1] - 20, *e, GREY, 2.5, head=9)
        s.text(e[0] + (0 if name == 'up' else 8), e[1] + (-8 if name == 'up' else 6), t[name], at='middle' if name == 'up' else 'start', size=15)
    return s


def kinds(t, num):
    s = Sheet(700, 452)
    for k in range(5):
        s.text(190 + 112 * k, 24, t['wait'][k], size=15, bold=True)
    y = 44
    for name, n in zip(t['lands'], (2, 3, 4), strict=True):
        rows = [list(combinations(range(1, n + 1), k)) for k in range(n + 1)]
        tall = max(len(r) for r in rows)
        high = 24 * tall + 36
        s.rect(8, y, 684, high, SAND if n == 3 else '#fff', '#c9c2b2', 1, r=5)
        s.text(18, y + high / 2 + 5, name, at='start', bold=True, size=15)
        for k, row in enumerate(rows):
            for i, lot in enumerate(row):
                yy = y + 6 + 24 * i
                s.rect(152 + 112 * k, yy, 76, 20, '#dfe9f2', BLUE, 1, r=3)
                s.text(190 + 112 * k, yy + 15, ' '.join(map(str, lot)), size=14)
            s.text(190 + 112 * k, y + high - 8, str(len(row)), ORANGE, bold=True, size=19)
        y += high + 10
    return s


def brackets(t, num):
    s = Sheet(700, 250)
    for j, w in enumerate(('dx', '− dy')):
        s.text(310 + 200 * j, 36, w, bold=True, size=20)
    rows = (('y dx', ('0', '− y dx ∧ dy')), ('x dy', ('x dy ∧ dx|= − x dx ∧ dy', '0')))
    for i, (w, cells) in enumerate(rows):
        s.text(188, 100 + 90 * i, w, at='end', bold=True, size=20)
        for j, c in enumerate(cells):
            s.rect(214 + 200 * j, 52 + 90 * i, 192, 82, PALE if c == '0' else '#fbe6d2', GREY, 1.2, r=4)
            lines = c.split('|')
            for m, w in enumerate(lines):
                s.text(310 + 200 * j, 100 + 90 * i + 28 * m - 14 * (len(lines) - 1), w, GREY if c == '0' else INK, size=20, bold=c != '0')
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((cut, orders, three, kinds, brackets, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
