"""The seven pictures of A2 3.2: two rods, their two gauges, and an exchanged rod."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import G1, G2, H1, NEW, ROD1, ROD2, STAND, read

GREEN = '#398d76'
TEXT = {
    'en': dict(
        rod1='rod 1', rod2='rod 2', old2='old rod 2', new2='new rod 2', left='left handle', right='right handle', pull='one pull', stand='(3, 1)', back='rod 2, backwards',
        g1='Gauge 1: x − y', g2='Gauge 2: −x + 2y', h1='New gauge 1: x/2', pair1='With the old rod 2', pair2='With the new rod 2',
        gauges='gauges', rods='rods', readings='readings', coefficient='coefficient of', mixture='mixture of three gauges', missed='missed', sigma='value at 1: looks at all',
        road=[('Two rods', 'b₁ = (2, 1), b₂ = (1, 1)'), ('Dual basis', 'x − y and −x + 2y'), ('Inverse matrix', 'rows (1 −1) and (−1 2)'),
              ('Borrowed rod', 'x − y becomes x/2'), ('All gauges', 'x + 2y = 4φ₁ + 3φ₂'), ('Endless shelf', 'the value at 1 is missing')],
        titles=['Two rods with arrows to two handles. Rod 1 moves them by 2 and 1 notches, rod 2 by 1 and 1',
                'A path in the plane: two arrows (2, 1) lead to (4, 2), then one arrow back by (1, 1) leads to (3, 1)',
                'Two planes with both rods. Left the lines of gauge 1 along rod 2, right the lines of gauge 2 along rod 1',
                'The matrix with rows 1 −1 and −1 2 times the matrix with columns (2, 1) and (1, 1) is the identity matrix',
                'Two planes with rod 1. Left the slanting lines x − y, right the upright lines of x/2 along the new rod (0, 1)',
                'A row of boxes for the coefficients of 1, t, t², t³, t⁴, t⁵. A mixture reaches the first three, the value at 1 reaches all',
                'Six steps with an example each: two rods, dual basis, inverse matrix, borrowed rod, all gauges, endless shelf']),
    'vi': dict(
        rod1='thanh 1', rod2='thanh 2', old2='thanh 2 cũ', new2='thanh 2 mới', left='tay gạt trái', right='tay gạt phải', pull='kéo một lần', stand='(3; 1)', back='thanh 2, đi ngược',
        g1='Đồng hồ 1: x − y', g2='Đồng hồ 2: −x + 2y', h1='Đồng hồ 1 mới: x/2', pair1='Với thanh 2 cũ', pair2='Với thanh 2 mới',
        gauges='đồng hồ', rods='thanh nối', readings='số chỉ', coefficient='hệ số của', mixture='tổ hợp của ba đồng hồ', missed='bỏ sót', sigma='giá trị tại 1: nhìn tất cả',
        road=[('Hai thanh nối', 'b₁ = (2; 1), b₂ = (1; 1)'), ('Cơ sở đối ngẫu', 'x − y và −x + 2y'), ('Ma trận nghịch đảo', 'hàng (1 −1) và (−1 2)'),
              ('Thanh bị mượn', 'x − y đổi thành x/2'), ('Mọi đồng hồ', 'x + 2y = 4φ₁ + 3φ₂'), ('Kệ vô tận', 'còn thiếu giá trị tại 1')],
        titles=['Hai thanh nối có mũi tên đến hai tay gạt. Thanh 1 làm chúng đi 2 và 1 nấc, thanh 2 làm chúng đi 1 và 1 nấc',
                'Một đường đi trên mặt phẳng: hai mũi tên (2; 1) dẫn đến (4; 2), rồi một mũi tên lùi (1; 1) dẫn về (3; 1)',
                'Hai mặt phẳng có cả hai thanh nối. Bên trái các đường của đồng hồ 1 chạy dọc theo thanh 2, bên phải các đường của đồng hồ 2 chạy dọc theo thanh 1',
                'Ma trận có hai hàng 1 −1 và −1 2 nhân với ma trận có hai cột (2; 1) và (1; 1) được ma trận đơn vị',
                'Hai mặt phẳng có thanh 1. Bên trái là các đường xiên x − y, bên phải là các đường đứng của x/2, dọc theo thanh mới (0; 1)',
                'Một dãy ô cho các hệ số của 1, t, t², t³, t⁴, t⁵. Tổ hợp chỉ với tới ba ô đầu, giá trị tại 1 với tới mọi ô',
                'Sáu bước, mỗi bước một ví dụ: hai thanh nối, cơ sở đối ngẫu, ma trận nghịch đảo, thanh bị mượn, mọi đồng hồ, kệ vô tận']),
}


def level(s, p, gauge, k, xs, ys, colour, width=2):
    """The part of the line ax + by = k that lies in the box."""
    (a, b), out = gauge, []
    if b:
        out += [(float(x), float((k - a * x) / b)) for x in xs]
    if a:
        out += [(float((k - b * y) / a), float(y)) for y in ys]
    inside = sorted((x, y) for x, y in out if xs[0] - 1e-9 <= x <= xs[1] + 1e-9 and ys[0] - 1e-9 <= y <= ys[1] + 1e-9)
    if not inside:
        return 0, 999
    s.line(*p(*inside[0]), *p(*inside[-1]), colour, width)
    return p(*inside[-1])


def scene(t, num):
    s = Sheet(700, 330)
    for y, name, rod, colour in ((70, 'rod1', ROD1, ORANGE), (150, 'rod2', ROD2, GREEN)):
        s.rect(130, y - 9, 500, 18, colour, INK, 1.2, r=8, opacity=.8)
        s.text(118, y + 6, t[name], at='end', bold=True)
        s.arrow(150, y - 24, 200, y - 24, INK, 2)
        s.text(208, y - 19, t['pull'], at='start', size=15)
        for x, n in ((330, rod[0]), (550, rod[1])):
            x += 0 if y == 70 else 36
            s.line(x, y + 9, x, 236, colour, 4, '' if y == 70 else '7 5')
            s.dot(x, y + 34, colour, 14, num(n))
    for x, name in ((348, 'left'), (568, 'right')):
        s.rect(x - 46, 236, 92, 26, SAND, INK, 2, r=8)
        for k in range(5):
            s.line(x - 36 + 18 * k, 268, x - 36 + 18 * k, 276, GREY, 2)
        s.text(x, 302, t[name], bold=True)
    return s


def path(t, num):
    s = Sheet(700, 330)
    p = s.plane(130, 260, 95, (0, 5), (0, 2), names=('x', 'y'), num=num)
    s.arrow(*p(0, 0), *p(2, 1), ORANGE, 4)
    s.arrow(*p(2, 1), *p(4, 2), ORANGE, 4)
    s.arrow(*p(4, 2), *p(3, 1), GREEN, 4)
    for x, y in ((1, .5), (3, 1.5)):
        a, b = p(x, y)
        s.text(a - 12, b - 12, t['rod1'], at='end', bold=True)
    a, b = p(3.5, 1.5)
    s.text(a + 16, b + 8, t['back'], at='start', bold=True)
    a, b = p(*STAND)
    s.dot(a, b, INK, 7)
    s.text(a + 12, b + 22, t['stand'], at='start', bold=True)
    return s


def panel(s, t, num, x0, gauge, title, others, xs=(-1, 3), ys=(-1, 2)):
    """A plane with the lines of a gauge and the rods on top."""
    s.text(x0 + 74, 26, title, bold=True)
    p = s.plane(x0, 240, 72, xs, ys, grid=False, num=num)
    for k in range(-2, 4):
        x, y = level(s, p, gauge, k, xs, ys, BLUE, 3.5 if k == 0 else 1.5)
        if k in (0, 1, 2) and y < 238:
            x += 14 if abs(x - x0) < 2 else 0
            s.text(x + (7 if x > p(2.9, 0)[0] else 0), y + (6 if x > p(2.9, 0)[0] else -8), num(k), at='start' if x > p(2.9, 0)[0] else 'middle', bold=True)
    for rod, colour, name, dx, dy, at in others:
        s.arrow(*p(0, 0), *p(*rod), colour, 5)
        x, y = p(*rod)
        s.rect(x + dx - (len(t[name]) * 8 + 4 if at == 'end' else 2), y + dy - 14, len(t[name]) * 8 + 6, 19, '#fff', opacity=.9)
        s.text(x + dx, y + dy, t[name], at=at, bold=True)
    return p


def lines(t, num):
    s = Sheet(700, 340)
    rods = ((ROD1, ORANGE, 'rod1', 8, 20, 'start'), (ROD2, GREEN, 'rod2', -8, -8, 'end'))
    panel(s, t, num, 100, G1, t['g1'], rods)
    panel(s, t, num, 450, G2, t['g2'], rods)
    return s


def matrices(t, num):
    s = Sheet(700, 190)
    names = [t['gauges'], t['rods'], t['readings']]
    data = [(G1, G2), tuple(zip(ROD1, ROD2, strict=True)), tuple(tuple(read(g, r) for r in (ROD1, ROD2)) for g in (G1, G2))]
    fills = [lambda i, j: (BLUE, .28 if i == 0 else .12), lambda i, j: ((ORANGE, GREEN)[j], .28), lambda i, j: (SAND, 1)]
    for x, name, rows, fill in zip((70, 290, 510), names, data, fills, strict=True):
        s.text(x + 59, 34, name, bold=True)
        s.matrix(x, 62, [[num(v) for v in row] for row in rows], fill=fill)
    s.text(239, 110, '·', size=26)
    s.text(459, 110, '=', size=22)
    s.text(320, 172, t['rod1'])
    s.text(384, 172, t['rod2'])
    return s


def swap(t, num):
    s = Sheet(700, 370)
    s.text(174, 356, t['g1'], bold=True)
    s.text(524, 356, t['h1'], bold=True)
    panel(s, t, num, 100, G1, t['pair1'], ((ROD1, ORANGE, 'rod1', 8, 20, 'start'), (ROD2, GREEN, 'old2', -8, -8, 'end')))
    p = panel(s, t, num, 450, H1, t['pair2'], ((ROD1, ORANGE, 'rod1', 8, 20, 'start'), (NEW, GREEN, 'new2', 8, -8, 'start')))
    x, y = p(2, 0)
    s.rect(x - 8, y + 4, 16, 17, '#fff')
    s.text(x, y + 18, num(2), size=14, colour=GREY)
    return s


def shelf(t, num):
    s = Sheet(700, 300)
    s.text(112, 197, t['coefficient'], at='end', size=15)
    for k, name in enumerate(('1', 't', 't²', 't³', 't⁴', 't⁵')):
        x = 124 + 88 * k
        s.cell(x, 170, 70, 44, name, ORANGE if k < 3 else SAND, .25 if k < 3 else 1, bold=True)
        s.line(x + 35, 218, 390, 262, BLUE, 2)
        if k < 3:
            s.line(x + 35, 166, 247, 72, ORANGE, 2.5)
    s.text(668, 198, '…', size=22)
    s.line(668, 218, 390, 262, BLUE, 2, '5 5')
    s.text(247, 60, t['mixture'], bold=True)
    s.text(511, 128, t['missed'], italic=True)
    s.path('M388 166V140H634V166', stroke=GREY, width=1.5)
    s.text(390, 286, t['sigma'], bold=True)
    return s


def way(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((scene, path, lines, matrices, swap, shelf, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
