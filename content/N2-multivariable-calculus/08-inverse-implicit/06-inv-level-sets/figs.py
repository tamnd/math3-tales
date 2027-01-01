"""The six pictures of N2 8.6, calculated from the country, the yard and the egg."""
from math import acos, cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import arrow, height, oval, reach

GREEN = '#398d76'
TEXT = {
    'en': dict(
        semi=', ', axes=('east', 'north'), hut='hut', summit='summit', hollow='hollow', one='pass', line='y = −x', ring='the ring', high='higher', low='lower',
        here=['one smooth line', 'a crossing', 'a single point'], at=['(1.73, 0)', 'pass (1, −1)', 'summit (1, 1)'], arr=['arrow (−600, 300)', 'arrow 0', 'arrow 0'],
        water=['−1', '−0.6', '0', '0.6'], what=['two points', 'two puddles', 'a figure eight', 'one puddle'], height='height', boots='boots',
        space='the egg and the board', cut='the cut at z = 1', board='board', arrow='arrow', crust='shell',
        q='Which arrow stands at this place?', yes='not 0', no='0', good=['Regular point', 'One smooth line goes through,', 'at a right angle to the arrow.'], look=['Critical point', 'Go there and look:', 'crossing, single point or other.'],
        titles=['A map with a straight line through the hut and a ring. They cross at the two passes',
                'Three windows round the pass. Left two arcs beside each other, in the middle a crossing, right two arcs one above the other',
                'Three windows: a line with an arrow across it, a crossing, a single point',
                'Four pictures of the yard: two points, two ovals, a figure eight, one closed curve',
                'Left an egg in space with a board and an arrow, right an oval with a line that touches it and an arrow',
                'A chart: an arrow that is not 0 leads to one smooth line, an arrow 0 leads to three small pictures']),
    'vi': dict(
        semi='; ', axes=('đông', 'bắc'), hut='nhà gỗ', summit='đỉnh', hollow='chỗ trũng', one='đèo', line='y = −x', ring='cái vòng', high='cao hơn', low='thấp hơn',
        here=['một đường trơn', 'chỗ cắt nhau', 'một điểm đơn độc'], at=['(1,73; 0)', 'đèo (1; −1)', 'đỉnh (1; 1)'], arr=['mũi tên (−600; 300)', 'mũi tên bằng 0', 'mũi tên bằng 0'],
        water=['−1', '−0,6', '0', '0,6'], what=['hai điểm', 'hai vũng', 'hình số tám', 'một vũng'], height='độ cao', boots='đôi ủng',
        space='quả trứng và tấm ván', cut='lát cắt ở z = 1', board='tấm ván', arrow='mũi tên', crust='vỏ trứng',
        q='Mũi tên tại chỗ này thế nào?', yes='khác 0', no='bằng 0', good=['Điểm chính quy', 'Một đường trơn đi qua,', 'vuông góc với mũi tên.'], look=['Điểm dừng', 'Đến tận nơi mà xem:', 'cắt nhau, một điểm hay kiểu khác.'],
        titles=['Bản đồ với một đường thẳng qua nhà gỗ và một cái vòng. Chúng cắt nhau ở hai đèo',
                'Ba khung quanh cái đèo. Bên trái hai nhánh nằm cạnh nhau, ở giữa hai nhánh cắt nhau, bên phải hai nhánh trên dưới',
                'Ba khung: một đường với mũi tên vuông góc, một chỗ cắt nhau, một điểm đơn độc',
                'Bốn hình vẽ cái sân: hai điểm, hai vòng, hình số tám, một vòng kín',
                'Bên trái quả trứng trong không gian với tấm ván và mũi tên, bên phải đường dẹt với đường thẳng chạm nó và mũi tên',
                'Sơ đồ: mũi tên khác 0 dẫn đến một đường trơn, mũi tên bằng 0 dẫn đến ba hình nhỏ']),
}


def closed(n=180):
    """The ring 3 - x^2 + x y - y^2 = 0, with half axes along the diagonals."""
    out = []
    for i in range(n + 1):
        a, b = sqrt(6) * cos(2 * pi * i / n), sqrt(2) * sin(2 * pi * i / n)
        x, y = (a + b) / sqrt(2), (a - b) / sqrt(2)
        assert abs(oval(x, y)) < 1e-9
        out.append((x, y))
    return out


def march(rule, c, box, n=90):
    """Short pieces of the level line rule = c in the box, cell by cell (two triangles for each cell)."""
    x0, x1, y0, y1 = box
    out = []
    for i in range(n):
        for j in range(n):
            a = [(x0 + (x1 - x0) * (i + u) / n, y0 + (y1 - y0) * (j + v) / n) for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))]
            for tri in ((a[0], a[1], a[2]), (a[0], a[2], a[3])):
                f = [rule(*q) - c for q in tri]
                cut = []
                for k in range(3):
                    p, q, fp, fq = tri[k], tri[(k + 1) % 3], f[k], f[(k + 1) % 3]
                    if (fp < 0) != (fq < 0):
                        t = fp / (fp - fq)
                        cut.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
                if len(cut) == 2:
                    out.append(cut)
    return out


def level(s, q, rule, c, box, colour=BLUE, width=4, n=90):
    d = ''.join('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*q(*a), *q(*b)) for a, b in march(rule, c, box, n))
    s.path(d, 'none', colour, width, 1, 'stroke-linecap="round"')


def country(t, num):
    s = Sheet(700, 470)
    u, x0, y0 = 100, 350, 226

    def q(x, y):
        return x0 + x * u, y0 - y * u
    for k in range(-2, 3):
        s.line(*q(k, -2), *q(k, 2), SAND if k else GREY, 1.5)
        s.line(*q(-2, k), *q(2, k), SAND if k else GREY, 1.5)
        s.text(q(k, 0)[0], q(0, -2)[1] + 20, num(k, 0), GREY, size=14)
        s.text(q(-2, 0)[0] - 12, q(0, k)[1] + 5, num(k, 0), GREY, size=14, at='end')
    s.text(q(2, 0)[0] + 36, q(0, -2)[1] + 20, t['axes'][0], size=15)
    s.text(q(-2, 0)[0], q(0, 2)[1] - 10, t['axes'][1], size=15)
    s.curve([q(*a) for a in closed()], BLUE, 4)
    s.line(*q(-2, 2), *q(2, -2), ORANGE, 4)
    semi = t['semi']
    for a, word, dx, dy, at in (((1, -1), t['one'] + f' (1{semi}−1)', 22, 2, 'start'), ((-1, 1), t['one'] + f' (−1{semi}1)', -20, 2, 'end')):
        s.dot(*q(*a), INK, 7.5)
        s.text(q(*a)[0] + dx, q(*a)[1] + dy, word, at=at, bold=True, size=15)
    x, y = q(1, 1)
    s.path(f'M{x - 10} {y + 8}L{x} {y - 10}L{x + 10} {y + 8}z', INK, INK, 1)
    s.text(x, y + 28, t['summit'], size=15)
    s.ring(*q(-1, -1), 8, None, INK, 2, '')
    s.text(q(-1, -1)[0], q(-1, -1)[1] + 28, t['hollow'], size=15)
    x, y = q(0, 0)
    s.path(f'M{x - 9} {y + 5}v-10l9 -8l9 8v10z', '#fff', INK, 2)
    s.text(x + 16, y - 10, t['hut'], at='start', size=15)
    s.text(q(2, 0)[0] + 16, q(0, -1.9)[1], t['line'], ORANGE, bold=True, at='start')
    s.text(q(1.95, 0)[0] + 16, q(0, 1.62)[1], t['ring'], BLUE, bold=True, at='start')
    return s


def holes(t, num):
    s = Sheet(700, 300)
    half = .3
    for i, c in enumerate((1190, 1200, 1210)):
        x0, y0, side = 20 + 230 * i, 44, 200

        def q(x, y, x0=x0, y0=y0, side=side):
            return x0 + side / 2 + (x - 1) * side / (2 * half), y0 + side / 2 - (y + 1) * side / (2 * half)
        s.rect(x0, y0, side, side, '#fff', INK, 2.5)
        if c == 1200:
            s.line(*q(1 - half, -1 + half), *q(1 + half, -1 - half), BLUE, 4)
            pts = [a for a in closed(1200) if abs(a[0] - 1) < half and abs(a[1] + 1) < half]
            pts.sort()
            s.curve([q(*a) for a in pts], BLUE, 4)
            s.text(x0 + 100, y0 + 34, t['high'], GREEN, size=15)
            s.text(x0 + 100, y0 + side - 22, t['high'], GREEN, size=15)
            s.text(x0 + 40, y0 + 105, t['low'], ORANGE, size=15)
            s.text(x0 + 160, y0 + 105, t['low'], ORANGE, size=15)
        else:
            level(s, q, height, c, (1 - half, 1 + half, -1 - half, -1 + half))
        s.dot(*q(1, -1), INK, 6)
        s.text(x0 + 100, 30, f'{c} m', bold=True)
        s.text(x0 + 100, 276, f'(1{t["semi"]}−1)', size=15)
    return s


def three(t, num):
    s = Sheet(700, 330)
    for i, a in enumerate(((sqrt(3), 0), (1, -1), (1, 1))):
        x0, y0, side, half = 20 + 230 * i, 44, 200, .3

        def q(x, y, x0=x0, y0=y0, side=side, a=a, half=half):
            return x0 + side / 2 + (x - a[0]) * side / (2 * half), y0 + side / 2 - (y - a[1]) * side / (2 * half)
        s.rect(x0, y0, side, side, '#fff', INK, 2.5)
        if i < 2:
            pts = sorted(p for p in closed(1600) if abs(p[0] - a[0]) < half and abs(p[1] - a[1]) < half)
            if i == 0:
                pts.sort(key=lambda p: p[1])
            s.curve([q(*p) for p in pts], BLUE, 4)
        if i == 0:
            v = arrow(*a)
            s.arrow(*q(*a), q(*a)[0] + v[0] * .13, q(*a)[1] - v[1] * .13, ORANGE, 4, head=14)
        if i == 1:
            s.line(*q(1 - half, -1 + half), *q(1 + half, -1 - half), BLUE, 4)
        s.dot(*q(*a), BLUE if i == 2 else INK, 7)
        s.text(x0 + 100, 30, t['at'][i], bold=True)
        s.text(x0 + 100, 270, t['arr'][i], ORANGE, size=15, bold=True)
        s.text(x0 + 100, 296, t['here'][i], BLUE, size=15, bold=True)
    return s


def edge(c):
    """The level line of the yard at the height c, as a list of closed lists of places."""
    if c == -.6:
        top = acos(sqrt(.6)) / 2  # the widest angle: cos 2a is the root of 0.6 there
        angles = [-top + 2 * top * (1 - cos(pi * i / 80)) / 2 for i in range(81)]
        side = []
        for a in angles:
            r = reach(c, a * .999999)
            side.append((r[0] * cos(a), r[0] * sin(a)))
        for a in reversed(angles):
            r = reach(c, a * .999999)
            side.append((r[-1] * cos(a), r[-1] * sin(a)))
        return [side, [(-x, y) for x, y in side]]
    if c == 0:
        out = []
        for i in range(241):
            a = 2 * pi * i / 240
            d = 1 + sin(a) ** 2
            out.append((sqrt(2) * cos(a) / d, sqrt(2) * sin(a) * cos(a) / d))
        return [out]
    return [[(reach(c, 2 * pi * i / 240)[0] * cos(2 * pi * i / 240), reach(c, 2 * pi * i / 240)[0] * sin(2 * pi * i / 240)) for i in range(241)]]


def yard(t, num):
    s = Sheet(700, 458)
    u = 92
    for i, c in enumerate((-1, -.6, 0, .6)):
        x0, y0 = 175 + 350 * (i % 2), 118 + 226 * (i // 2)

        def q(x, y, x0=x0, y0=y0):
            return x0 + x * u, y0 - y * u
        s.rect(x0 - 160, y0 - 78, 320, 156, '#fff', GREY, 1.5)
        for k in (-1, 1):
            s.line(*q(k, -.8), *q(k, -.85), GREY, 2)
            s.text(q(k, 0)[0], y0 + 72 - 2, num(k, 0), GREY, size=13)
        s.text(x0, y0 + 70, '0', GREY, size=13)
        if c == -1:
            for k in (-1, 1):
                s.dot(*q(k, 0), BLUE, 6)
        else:
            for part in edge(c):
                s.poly([q(*a) for a in part], BLUE, 'none', 0, .18)
                s.poly([q(*a) for a in part], 'none', BLUE, 3.5)
        # the boots, drawn beside their place (0, 0) so that they do not hide the crossing
        s.line(x0 + 2, y0 - 6, x0 + 8, y0 - 50, GREY, 1.2, '3 3')
        for k in (7, 17):
            s.path(f'M{x0 + k - 4} {y0 - 54}v-15h7v9l4 2v4z', INK, INK, 1)
        s.dot(x0, y0, INK, 4)
        s.text(x0, y0 - 90, f'{t["height"]} {t["water"][i]}: {t["what"][i]}', bold=True, size=15)
    return s


def egg(t, num):
    s = Sheet(700, 372)
    x0, y0, u = 160, 220, 62
    eye = (.9, .12, .35)
    n = sqrt(sum(v * v for v in eye))
    d = [v / n for v in eye]
    m = sqrt(d[0] ** 2 + d[1] ** 2)
    right = (-d[1] / m, d[0] / m, 0)
    up = (-d[2] * d[0] / m, -d[2] * d[1] / m, m)

    def q(x, y, z):
        return x0 + u * (x * right[0] + y * right[1]), y0 - u * (x * up[0] + y * up[1] + z * up[2])
    half = (sqrt(6), sqrt(3), sqrt(2))
    # the outline: on the unit ball it is the circle at a right angle to the direction eye / half
    w = [d[i] / half[i] for i in range(3)]
    k = sqrt(sum(v * v for v in w))
    w = [v / k for v in w]
    a = [-w[1], w[0], 0]
    k = sqrt(a[0] ** 2 + a[1] ** 2)
    a = [v / k for v in a]
    b = [w[1] * a[2] - w[2] * a[1], w[2] * a[0] - w[0] * a[2], w[0] * a[1] - w[1] * a[0]]
    out = [q(*(half[i] * (cos(v) * a[i] + sin(v) * b[i]) for i in range(3))) for v in (2 * pi * j / 120 for j in range(121))]
    s.poly(out, SAND, INK, 2.5, .8)
    for e in ((3.6, 0, 0), (0, 2.6, 0), (0, 0, 2.5)):
        g = [half[i] if e[i] else 0 for i in range(3)]
        s.line(*q(0, 0, 0), *q(*g), GREY, 1.3, '4 4')
        s.arrow(*q(*g), *q(*e), GREY, 2)
    for z, colour in ((0, GREY), (1, GREEN)):
        r = sqrt(6 - 3 * z * z)
        ring = [(r * cos(v), r / sqrt(2) * sin(v), z) for v in (2 * pi * j / 120 for j in range(121))]
        seen = [p for p in ring if p[0] * d[0] + 2 * p[1] * d[1] + 3 * p[2] * d[2] >= 0]
        if len(seen) < len(ring):
            i = next(i for i in range(len(ring)) if ring[i] in seen and ring[i - 1] not in seen) if ring[0] not in seen or ring[-1] not in seen else None
            if i is None:
                i = next(i for i in range(1, len(ring)) if ring[i] in seen and ring[i - 1] not in seen)
            order = ring[i:] + ring[1:i]
            seen = [p for p in order if p in seen]
        s.curve([q(*p) for p in seen], colour, 2)
    e1 = (2 / sqrt(5), -1 / sqrt(5), 0)
    nn = (1 / sqrt(14), 2 / sqrt(14), 3 / sqrt(14))
    e2 = (nn[1] * e1[2] - nn[2] * e1[1], nn[2] * e1[0] - nn[0] * e1[2], nn[0] * e1[1] - nn[1] * e1[0])
    c = [q(*(1 + .95 * (f * e1[i] + g * e2[i]) for i in range(3))) for f, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    s.poly(c, BLUE, BLUE, 2.5, .28)
    s.arrow(*q(1, 1, 1), *q(1.5, 2, 2.5), ORANGE, 4, head=14)
    s.dot(*q(1, 1, 1), INK, 6)
    for e, word, dx, dy in (((3.6, 0, 0), 'x', -12, 12), ((0, 2.6, 0), 'y', 6, 24), ((0, 0, 2.5), 'z', 14, 6)):
        s.text(q(*e)[0] + dx, q(*e)[1] + dy, word, italic=True)
    s.text(q(1.5, 2, 2.5)[0] + 10, q(1.5, 2, 2.5)[1] - 4, t['arrow'], ORANGE, bold=True, at='start', size=15)
    s.text(170, 24, t['space'], bold=True)
    s.text(535, 24, t['cut'], bold=True)
    p = s.plane(420, 326, 78, (0, 3), (0, 3), num=num, names=('', ''))
    s.text(p(3, 0)[0] - 4, p(3, 0)[1] + 40, 'x', italic=True)
    s.text(p(0, 3)[0] - 20, p(0, 3)[1] - 12, 'y', italic=True)
    s.curve([p(sqrt(3) * cos(v), sqrt(1.5) * sin(v)) for v in (pi / 2 * j / 60 for j in range(61))], GREEN, 3.5)
    s.line(*p(0, 1.5), *p(3, 0), BLUE, 3.5)
    s.arrow(*p(1, 1), *p(1.7, 2.4), ORANGE, 4, head=14)
    s.dot(*p(1, 1), INK, 6)
    s.text(p(1.7, 2.4)[0] + 12, p(1.7, 2.4)[1] + 8, t['arrow'], ORANGE, bold=True, at='start', size=15)
    s.text(p(2.2, .55)[0], p(2.2, .55)[1], t['board'], BLUE, bold=True, at='start', size=15)
    s.text(p(.8, .55)[0], p(.8, .55)[1], t['crust'], GREEN, bold=True, size=15)
    return s


def chart(t, num):
    s = Sheet(700, 350)
    s.rect(180, 12, 340, 52, SAND, INK, 2, 10)
    s.text(350, 44, t['q'], bold=True)
    s.arrow(260, 66, 180, 116, BLUE, 3.5)
    s.arrow(440, 66, 520, 116, ORANGE, 3.5)
    s.text(200, 90, t['yes'], BLUE, bold=True, at='end')
    s.text(500, 90, t['no'], ORANGE, bold=True, at='start')
    for x, words, colour in ((20, t['good'], BLUE), (365, t['look'], ORANGE)):
        s.rect(x, 120, 315, 220, '#fff', colour, 2, 10)
        for i, word in enumerate(words):
            s.text(x + 157, 148 + 24 * i, word, bold=i == 0, size=16 if i == 0 else 15)
    s.path('M90 305Q175 290 270 230', 'none', BLUE, 4)
    # the tangent of the curve at t = 1/2 is (180, -75) / 2, the arrow stands at a right angle to it
    x, y = .25 * 90 + .5 * 175 + .25 * 270, .25 * 305 + .5 * 290 + .25 * 230
    k = sqrt(180 ** 2 + 75 ** 2)
    s.arrow(x, y, x - 52 * 75 / k, y - 52 * 180 / k, ORANGE, 4, head=13)
    s.dot(x, y, INK, 6)
    s.line(395, 300, 455, 240, BLUE, 4)
    s.line(395, 240, 455, 300, BLUE, 4)
    s.dot(425, 270, INK, 6)
    s.dot(522, 270, BLUE, 7)
    s.line(590, 300, 650, 240, BLUE, 4)
    s.dot(620, 270, INK, 6)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((country, holes, three, yard, egg, chart)):
        picture(t, num).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
