"""The six pictures of T1 9.2, drawn from the frames of sums.py."""
from fractions import Fraction
from math import acos, cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import children, frame, good, halves, point

TEXT = {
    'en': dict(
        ours='the rope of Hollakarr: 12 knots', his="Oliver's rope: 15 knots", good='9 + 16 = 25', bad='16 + 25 = 41, not 36',
        pair='the pair stays together', torn='torn apart: a common 2', prod=lambda b: f'({b} : 2)² = {b * b // 4}', frame=lambda f: ', '.join(map(str, f)),
        nail='nail', slope='slope', gens=['1st', '2nd', '3rd generation'],
        road=[('True corner', 'a² + b² = c²'), ('Primitive', 'no common divisor'), ('Two halves', 'their product is a square'),
              ('No pair is torn', 'so each half is a square'), ('m and n', 'one frame for each pair'), ('Circle and tree', 'the same list again')],
        titles=['A triangle with the sides 3, 4, 5 and squares on its sides, and a triangle with 4, 5, 6 whose squares do not fit',
                'Primes in two baskets: 3, 3 and 2, 2 for the frame 5, 12, 13, and 2, 2, 2 and 2 for the frame 6, 8, 10',
                'The table of the frames for m from 2 to 7 and n from 1 to 6, with crossed cells for the pairs that are not allowed',
                'The unit circle with a nail at the left end and strings with the slopes 1/4, 1/2 and 2/3',
                'The family tree: 3, 4, 5, its three children and their nine children',
                'The road: true corner, primitive, two halves, no pair is torn, m and n, circle and tree']),
    'vi': dict(
        ours='dây của bác Hollakarr: 12 nút', his='dây của Oliver: 15 nút', good='9 + 16 = 25', bad='16 + 25 = 41, khác 36',
        pair='đôi nào ở nguyên đôi ấy', torn='bị xé lẻ: 2 là ước chung', prod=lambda b: f'({b} : 2)² = {b * b // 4}', frame=lambda f: ', '.join(map(str, f)),
        nail='đinh', slope='độ dốc', gens=['đời 1', 'đời 2', 'đời 3'],
        road=[('Góc vuông', 'a² + b² = c²'), ('Nguyên thủy', 'không còn gì để rút gọn'), ('Hai nửa', 'tích là một bình phương'),
              ('Không xé lẻ đôi nào', 'nên mỗi nửa là bình phương'), ('m và n', 'mỗi cặp một khung'), ('Đường tròn và cây', 'vẫn danh sách ấy')],
        titles=['Tam giác có ba cạnh 3, 4, 5 với ba hình vuông trên ba cạnh, và tam giác 4, 5, 6 có các hình vuông không khớp',
                'Các số nguyên tố trong hai giỏ: 3, 3 và 2, 2 với khung 5, 12, 13; còn 2, 2, 2 và 2 với khung 6, 8, 10',
                'Bảng các khung với m từ 2 đến 7 và n từ 1 đến 6, những cặp không được nhận thì bị gạch',
                'Đường tròn đơn vị có cái đinh ở mút bên trái và ba sợi chỉ có độ dốc 1/4, 1/2 và 2/3',
                'Cây gia phả: 3, 4, 5, ba con của nó và chín cháu',
                'Con đường: góc vuông, nguyên thủy, hai nửa, không xé lẻ đôi nào, m và n, đường tròn và cây']),
}


def triangle(s, ox, oy, u, a, b, c, tilt=0):
    """The corner is at (ox, oy), a goes up and b goes right. Tiled squares stand on the sides. tilt leans the leg a to the right."""
    A, B = (ox + a * u * sin(tilt), oy - a * u * cos(tilt)), (ox + b * u, oy)
    for p, q, k, colour in (((ox, oy), A, a, BLUE), (B, (ox, oy), b, BLUE), (A, B, c, ORANGE)):
        dx, dy = (q[0] - p[0]) / k, (q[1] - p[1]) / k
        nx, ny = dy, -dx
        for i in range(k):
            for j in range(k):
                P = [(p[0] + (i + g) * dx + (j + h) * nx, p[1] + (i + g) * dy + (j + h) * ny) for g, h in ((.05, .05), (.95, .05), (.95, .95), (.05, .95))]
                s.poly(P, colour, opacity=.35)
    s.poly([(ox, oy), A, B], '#fff', INK, 3)
    for p, q, k in (((ox, oy), A, a), (A, B, c), (B, (ox, oy), b)):
        for i in range(k):
            s.dot(p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k, INK, 4)
    return A, B


def ropes(t, num):
    s = Sheet(700, 372)
    u = 19
    triangle(s, 105, 230, u, 3, 4, 5)
    s.path('M105 218h12v12', stroke=INK, width=1.5)
    s.text(170, 352, t['ours'], bold=True)
    s.text(170, 30, t['good'])
    tilt = pi / 2 - acos((16 + 25 - 36) / 40)
    triangle(s, 455, 230, u, 4, 5, 6, tilt)
    s.text(505, 352, t['his'], bold=True)
    s.text(505, 30, t['bad'])
    s.text(464, 223, '83°', at='start', size=14)
    return s


def primes(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def baskets(t, num):
    s = Sheet(700, 236)
    for k, f in enumerate(((5, 12, 13), (6, 8, 10))):
        ox = 40 + k * 345
        s.text(ox + 138, 28, t['frame'](f) + ':  ' + t['prod'](f[1]), bold=True)
        for j, half in enumerate(halves(f)):
            x = ox + j * 150
            s.path(f'M{x} 70L{x + 14} 158H{x + 112}L{x + 126} 70Z', SAND, INK, 2)
            balls = primes(int(half))
            for i, p in enumerate(balls):
                bx, by = x + 63 + (i % 2 * 44 - 22 if len(balls) > 1 else 0), 134 - i // 2 * 38
                if len(balls) == 3 and i == 2:
                    bx = x + 63
                lonely = k == 1 and ((j == 0 and i == 2) or j == 1)
                s.dot(bx, by, ORANGE if lonely else BLUE, 16, p)
            s.text(x + 63, 184, num(int(half)), bold=True)
        s.text(ox + 138, 215, t['torn'] if k else t['pair'], size=15)
    return s


def table(t, num):
    s = Sheet(700, 292)
    w, h, ox, oy = 98, 34, 88, 50
    for i, m in enumerate(range(2, 8)):
        s.text(ox + i * (w + 4) + w / 2, 36, f'm = {m}', bold=True)
    for j, n in enumerate(range(1, 7)):
        y = oy + j * (h + 4)
        s.text(74, y + 23, f'n = {n}', at='end', bold=True)
        for i, m in enumerate(range(2, 8)):
            x = ox + i * (w + 4)
            if m <= n:
                continue
            if good(m, n):
                s.cell(x, y, w, h, t['frame'](frame(m, n)), BLUE, .22)
            else:
                s.rect(x, y, w, h, SAND, r=4)
                s.line(x + 34, y + 27, x + w - 34, y + 7, GREY, 2)
                s.line(x + 34, y + 7, x + w - 34, y + 27, GREY, 2)
    return s


def strings(t, num):
    s = Sheet(700, 370)
    r, ox, oy = 150, 230, 190
    s.line(ox - r - 26, oy, ox + r + 30, oy, GREY, 1.5)
    s.line(ox, oy + r + 16, ox, oy - r - 16, GREY, 1.5)
    s.ring(ox, oy, r, colour=INK, width=2.5, dash='')
    for (m, n), (dx, dy) in (((4, 1), (18, 0)), ((2, 1), (18, 2)), ((3, 2), (14, -8))):
        x, y = point(Fraction(n, m))
        a, b, c = frame(m, n)
        X, Y = ox + r * float(x), oy - r * float(y)
        k = 1.12
        s.line(ox - r, oy, ox - r + (X - ox + r) * k, oy + (Y - oy) * k, BLUE, 2)
        s.dot(X, Y, ORANGE, 7)
        s.text(X + 34 + dx, Y + 5 + dy, f'{t["slope"]} {n}/{m}:  ({a}/{c}{"," if t["nail"] == "nail" else ";"} {b}/{c})', at='start', bold=True)
    s.dot(ox - r, oy, INK, 7)
    s.text(ox - r - 14, oy - 12, t['nail'], at='end', size=15)
    s.text(ox - r - 14, oy + 24, '(−1, 0)' if t['nail'] == 'nail' else '(−1; 0)', at='end', size=15)
    s.text(ox + r + 10, oy + 22, '1', size=15)
    return s


def tree(t, num):
    s = Sheet(700, 356)
    x, h = (20, 250, 500), 28
    s.text(x[0] + 60, 22, t['gens'][0], size=15)
    s.text(x[1] + 60, 22, t['gens'][1], size=15)
    s.text(x[2] + 70, 22, t['gens'][2], size=15)
    root = (3, 4, 5)
    y0 = 40 + 4 * 34
    s.cell(x[0], y0, 120, h, t['frame'](root), ORANGE, .4, bold=True)
    for i, kid in enumerate(children(root)):
        y1 = 40 + (3 * i + 1) * 34
        s.line(x[0] + 122, y0 + h / 2, x[1] - 2, y1 + h / 2, GREY, 2)
        s.cell(x[1], y1, 120, h, t['frame'](kid), BLUE, .3, bold=True)
        for j, small in enumerate(children(kid)):
            y2 = 40 + (3 * i + j) * 34
            s.line(x[1] + 122, y1 + h / 2, x[2] - 2, y2 + h / 2, GREY, 2)
            s.cell(x[2], y2, 140, h, t['frame'](small), BLUE, .12)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((ropes, baskets, table, strings, tree, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
