"""Pictures of A1 8.2: chalk lines, a square on the glass of a radio, and curves that cross zero."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BIG, DIAL, PUSH, TRIES, TURN, A, det, go, minus, p

TEXT = {
    'en': dict(tried='83 chalk lines', kept='kept by the machine', near='number 21', dial='dial', flat='flat', over='turned over',
               first='image of (1, 0)', second='image of (0, 1)', area='area with its sign', trace='trace', dete='determinant', summ='sum', prod='product',
               plate='the plate', values='the eigenvalues', green='green machine', push='sideways push', turn='quarter turn',
               road=[('Machine A', 'the numbers of the plate'), ('A − λI', 'subtract on the diagonal'), ('Area = 0', 'the square goes flat'),
                     ('Solve for λ', 'at most n eigenvalues'), ('Solve for v', 'put each λ back')],
               titles=['A half circle of chalk lines with two dashed lines between them', 'A square with a letter, for six numbers on the dial',
                       'The curve of the area with zeros at 1 and 3', 'The plate of the machine, its trace and its determinant',
                       'Three curves: two zeros, one zero, no zero', 'A curve of degree three with the zeros 1, 2 and 4',
                       'The road from the plate to the eigenvectors']),
    'vi': dict(tried='83 đường phấn', kept='hướng được giữ nguyên', near='đường số 21', dial='núm xoay', flat='bẹp', over='bị lật',
               first='ảnh của (1; 0)', second='ảnh của (0; 1)', area='diện tích có dấu', trace='vết', dete='định thức', summ='tổng', prod='tích',
               plate='tấm biển', values='các trị riêng', green='máy xanh', push='máy xô nghiêng', turn='máy quay 1/4 vòng',
               road=[('Cỗ máy A', 'các số trên tấm biển'), ('A − λI', 'trừ λ trên đường chéo chính'), ('Diện tích = 0', 'hình vuông bị bẹp'),
                     ('Giải ra λ', 'nhiều nhất n trị riêng'), ('Giải ra v', 'thay từng λ vào')],
               titles=['Nửa vòng tròn đầy đường phấn, hai đường nét đứt nằm ở khe giữa', 'Hình vuông có chữ R ứng với sáu số trên núm xoay',
                       'Đường cong diện tích bằng 0 ở 1 và 3', 'Tấm biển của cỗ máy, vết và định thức của nó',
                       'Ba đường cong: hai nghiệm, một nghiệm, không có nghiệm', 'Đường cong bậc ba có nghiệm 1, 2 và 4',
                       'Con đường từ tấm biển đến các vector riêng']),
}


def chalk(t, num):
    s = Sheet(700, 390)
    x, y, r = 350, 350, 270

    def end(angle, k=1.0):
        return x + k * r * cos(radians(angle)), y - k * r * sin(radians(angle))
    for k in range(1, TRIES + 1):
        a = k * 180 / TRIES
        s.line(*end(a, .12), *end(a), INK if k == 21 else '#a9a9a9', 2 if k == 21 else 1)
    for a in (45, 135):
        s.line(x, y, *end(a, 1.13), ORANGE, 2.5, '7 5')
    s.dot(x, y, INK, 5)
    s.text(670, 40, t['kept'], at='end', bold=True)
    s.line(600, 48, end(45, 1.1)[0] + 6, end(45, 1.1)[1] - 2, GREY, 1)
    s.text(690, 200, t['near'], at='end')
    s.line(605, 190, end(180 * 21 / TRIES)[0] + 3, end(180 * 21 / TRIES)[1] + 2, GREY, 1)
    s.text(30, 60, t['tried'], at='start', bold=True)
    s.line(110, 68, end(150)[0] - 3, end(150)[1] - 2, GREY, 1)
    return s


def glass(t, num):
    s, u = Sheet(700, 560), 34
    centre = {0: (.0, .0), .5: (.0, .0), 1: (-.2, -.2), 2: (.0, .0), 3: (0, 0), 4: (.9, .9)}
    for i, lam in enumerate(DIAL):
        cx, cy = 120 + 230 * (i % 3), 135 + 250 * (i // 3)
        m = minus(A, lam)
        s.dot(cx, cy, SAND, 95)
        s.ring(cx, cy, 95, 95, INK, 1.5, '')
        mid = go(m, (.5, .5))
        dx, dy = mid if lam in (0, .5, 1, 4) else centre[lam]
        if lam == 2:
            dx, dy = .5, .5
        ox, oy = cx - dx * u, cy + dy * u

        def at(v, ox=ox, oy=oy):
            return ox + v[0] * u, oy - v[1] * u
        a, b = go(m, (1, 0)), go(m, (0, 1))
        flat = abs(det(m)) < 1e-9
        s.line(cx - 80, oy, cx + 80, oy, GREY, 1)
        s.line(ox, cy - 72, ox, cy + 72, GREY, 1)
        if not flat:
            s.poly([at(q) for q in ((0, 0), a, go(m, (1, 1)), b)], fill=BLUE, opacity=.15, stroke=GREY, width=1)
            # the letter R is drawn by the same matrix. The sheet has y down, so the off-diagonal numbers change their sign
            s.add(f'<g transform="translate({at((0, 0))[0]:.1f} {at((0, 0))[1]:.1f}) matrix({m[0][0]} {-m[1][0]} {-m[0][1]} {m[1][1]} 0 0)">'
                  f'<text x="{u / 2}" y="{-u * .17}" font-size="{u * .9:.0f}" font-weight="600" fill="{INK}" text-anchor="middle">R</text></g>')
        same = lam == 1
        s.arrow(*at((0, 0)), *at(a), ORANGE, 6 if same else 3.5)
        s.arrow(*at((0, 0)), *at(b), BLUE, 2.5 if same else 3.5)
        s.text(cx, cy + 122, f'{t["dial"]}: {num(lam)}' + (', ' + t['flat'] if flat else ', ' + t['over'] if det(m) < 0 else ''), bold=flat)
    s.arrow(130, 543, 172, 543, ORANGE, 3.5)
    s.text(182, 548, t['first'], at='start')
    s.arrow(390, 543, 432, 543, BLUE, 3.5)
    s.text(442, 548, t['second'], at='start')
    return s


def curve(t, num):
    s = Sheet(700, 370)
    q = s.plane(150, 270, 100, xs=(0, 4), ys=(-1, 3), unit_y=62, names=(t['dial'] + ' λ', t['area']), num=num)
    s.curve([q(k / 20, p(A, k / 20)) for k in range(0, 84)], BLUE)
    for lam in (1, 3):
        s.dot(*q(lam, 0), ORANGE, 8)
        s.text(q(lam, 0)[0] + (16 if lam == 1 else -16), 257, f'λ = {lam}', at='start' if lam == 1 else 'end', bold=True)
    for lam in (0, 2, 4):
        s.dot(*q(lam, p(A, lam)), BLUE, 5)
    return s


def plate(t, num):
    s = Sheet(700, 230)
    s.rect(40, 60, 150, 116, '#efe3c2', INK, r=8)
    s.matrix(64, 74, [['2', '1'], ['1', '2']], w=46, h=40, fill=lambda i, j: (ORANGE, .3) if i == j else ('#ffffff', .8), brackets=False)
    s.text(115, 45, t['plate'], bold=True)
    s.text(355, 95, f'{t["trace"]}: 2 + 2 = 4')
    s.text(355, 160, f'{t["dete"]}: 2·2 − 1·1 = 3')
    s.arrow(206, 90, 262, 90, INK, 2)
    s.arrow(206, 155, 250, 155, INK, 2)
    s.arrow(458, 90, 500, 90, INK, 2)
    s.arrow(468, 155, 500, 155, INK, 2)
    s.text(590, 45, t['values'], bold=True)
    s.text(590, 95, f'{t["summ"]}: 3 + 1 = 4')
    s.text(590, 160, f'{t["prod"]}: 3 · 1 = 3')
    s.text(350, 212, 'λ² − 4λ + 3 = (λ − 3)(λ − 1)', bold=True)
    return s


def three(t, num):
    s = Sheet(700, 340)
    for i, (m, name, ends) in enumerate(((A, t['green'], (0, 4)), (PUSH, t['push'], (-1, 3)), (TURN, t['turn'], (-2, 2)))):
        x0 = 40 + 228 * i - 40 * ends[0]
        q = s.plane(x0, 235, 40, xs=ends, ys=(-1, 4), grid=False, num=num, numbers=False)
        for k in range(ends[0], ends[1] + 1):
            s.line(q(k, 0)[0], 232, q(k, 0)[0], 238, GREY, 1.2)
            if k:
                s.text(q(k, 0)[0], 256, num(k), GREY, size=14)
        s.curve([q(k / 25, p(m, k / 25)) for k in range(25 * ends[0], 25 * ends[1] + 1) if p(m, k / 25) <= 4.2], BLUE)
        for z in {0: (1, 3), 1: (1,), 2: ()}[i]:
            s.dot(*q(z, 0), ORANGE, 7)
        s.text(40 + 228 * i + 80, 325, name, bold=True)
        s.text(q(ends[1], 0)[0] + 14, 226, 'λ', size=15)
        s.text(q(0, 0)[0], 48, 'p(λ)', size=15)
    return s


def cubic(t, num):
    s = Sheet(700, 370)
    q = s.plane(140, 220, 100, xs=(0, 5), ys=(-8, 12), unit_y=14, step=20, names=('λ', 'p(λ)'), numbers=False, grid=False)
    for k in range(1, 6):
        s.line(q(k, 0)[0], 216, q(k, 0)[0], 224, GREY, 1.2)
        s.text(q(k, 0)[0] + (12 if k in (2,) else 0), 244, num(k), INK if k in (1, 2, 4) else GREY, size=15, bold=k in (1, 2, 4))
    for v in (-8, 12):
        s.line(136, q(0, v)[1], 144, q(0, v)[1], GREY, 1.2)
        s.text(130, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.line(*q(5, 12), 136, q(0, 12)[1], PALE, 1)
    s.curve([q(k / 40, p(BIG, k / 40)) for k in range(201)], BLUE)
    for z in (1, 2, 4):
        s.dot(*q(z, 0), ORANGE, 8)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = chalk, glass, curve, plate, three, cubic, road
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
