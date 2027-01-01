"""The five pictures of the workshop of N2 Chapter 8: a folded strip, its graph, the walk round 0, the mirror, and the path beside the summit."""
from math import atan2, cos, hypot, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LONG, height, holes, ruler

GREEN = '#398d76'
TEXT = {
    'en': dict(
        semi=', ', strip='the strip, unfolded', ruler='ruler', pin='pin', crease='crease', on='place on the strip', at='place on the ruler', moor='the moor', two='the two numbers',
        pole='pole', hat='hat', snail='snail', mirror='mirror', breaks='the curve breaks', good='nothing breaks', summit='summit', hut='hut', path='path', axes=('east', 'north'),
        titles=['A strip with creases at 10 and 14, and the folded strip in three layers over a ruler with a pin at 8',
                'A line that goes up to 10, down to 6 and up to 16. A dashed line at 8 meets it three times',
                'Left sixteen rings on a circle round the pole, right eight numbered points on a circle round 0',
                'Two pictures of a curve with a mirror across it. Left the image makes a corner, right it does not',
                'Height lines round the summit, and a straight path that passes the summit on one side']),
    'vi': dict(
        semi='; ', strip='dải giấy khi mở ra', ruler='thước', pin='kim', crease='nếp gấp', on='chỗ trên dải giấy', at='chỗ trên thước', moor='vùng đồi', two='hai con số',
        pole='cột', hat='mũ', snail='ốc sên', mirror='gương', breaks='đường cong bị gãy', good='không gãy chỗ nào', summit='đỉnh', hut='nhà gỗ', path='đường đi', axes=('đông', 'bắc'),
        titles=['Một dải giấy có nếp gấp ở 10 và 14, và dải giấy đã gấp thành ba lớp trên cây thước, với một cây kim ở 8',
                'Một đường đi lên đến 10, xuống 6 rồi lên 16. Đường đứt nét ở mức 8 gặp nó ba lần',
                'Bên trái mười sáu vòng nhỏ trên đường tròn quanh cột, bên phải tám điểm đánh số trên đường tròn quanh số 0',
                'Hai hình vẽ một đường cong có tấm gương đặt ngang qua. Bên trái ảnh trong gương tạo thành góc, bên phải thì không',
                'Các đường mức quanh đỉnh, và một đường đi thẳng lướt qua một bên đỉnh']),
}


def strip(t, num):
    s = Sheet(700, 372)
    u, x0 = 25, 50
    s.text(x0, 26, t['strip'], bold=True, at='start', size=15)
    for a, b, colour in ((0, 10, BLUE), (10, 14, ORANGE), (14, 24, GREEN)):
        s.rect(x0 + a * u, 40, (b - a) * u, 40, colour, 'none', 0, 0, .25)
    s.rect(x0, 40, LONG * u, 40, 'none', INK, 2)
    for k in range(0, LONG + 1, 2):
        s.line(x0 + k * u, 80, x0 + k * u, 87, GREY, 2)
        s.text(x0 + k * u, 105, num(k, 0), GREY, size=14)
    for k in (10, 14):
        s.line(x0 + k * u, 32, x0 + k * u, 80, INK, 2.5, '6 4')
    s.text(x0 + 12 * u, 26, t['crease'], size=15)
    y = {1: 270, 2: 232, 3: 194}
    s.line(x0, y[1], x0 + 10 * u, y[1], BLUE, 6)
    s.path(f'M{x0 + 10 * u} {y[1]}q24 -19 0 -38', 'none', ORANGE, 6)
    s.line(x0 + 10 * u, y[2], x0 + 6 * u, y[2], ORANGE, 6)
    s.path(f'M{x0 + 6 * u} {y[2]}q-24 -19 0 -38', 'none', GREEN, 6)
    s.line(x0 + 6 * u, y[3], x0 + 16 * u, y[3], GREEN, 6)
    for a, b, k in ((0, 1, 1), (24, 3, 1)):
        s.text(x0 + float(ruler(a)) * u + (-14 if a == 0 else 18), y[b] + 5, num(a, 0), INK, size=14, bold=bool(k))
    s.rect(x0, 300, 17 * u, 24, SAND, INK, 1.5)
    for k in range(18):
        s.line(x0 + k * u, 300, x0 + k * u, 308, INK, 1.5)
        if k % 2 == 0:
            s.text(x0 + k * u, 344, num(k, 0), GREY, size=14)
    s.text(x0 + 17 * u + 14, 318, t['ruler'], at='start', size=15)
    s.line(x0 + 8 * u, 152, x0 + 8 * u, 298, INK, 2.5)
    s.dot(x0 + 8 * u, 150, INK, 7)
    s.text(x0 + 8 * u + 14, 155, t['pin'], at='start', bold=True, size=15)
    for p, k in zip(holes(8), (1, 2, 3), strict=True):
        s.ring(x0 + 8 * u, y[k], 6, None, INK, 2.5, '')
        s.text(x0 + 8 * u + 12, y[k] - 10, num(float(p), 0), INK, bold=True, size=14, at='start')
    return s


def graph(t, num):
    s = Sheet(700, 372)
    u, x0, y0 = 22, 90, 320

    def p(a, b):
        return x0 + a * u, y0 - b * 17
    for k in range(0, 25, 2):
        s.line(*p(k, 0), *p(k, 16), SAND, 1.2)
        s.text(p(k, 0)[0], y0 + 20, num(k, 0), GREY, size=14)
    for k in range(0, 17, 2):
        s.line(*p(0, k), *p(24, k), SAND, 1.2)
        s.text(x0 - 10, p(0, k)[1] + 5, num(k, 0), GREY, size=14, at='end')
    s.line(*p(0, 0), *p(24, 0), GREY, 2)
    s.line(*p(0, 0), *p(0, 16), GREY, 2)
    for a, b, colour in ((0, 10, BLUE), (10, 14, ORANGE), (14, 24, GREEN)):
        s.line(*p(a, ruler(a)), *p(b, ruler(b)), colour, 4.5)
    s.line(*p(0, 8), *p(24, 8), INK, 2.5, '8 6')
    for a in holes(8):
        s.dot(*p(float(a), 8), INK, 6.5)
    s.text(p(24, 8)[0] + 10, p(24, 8)[1] + 5, t['pin'], bold=True, at='start', size=15)
    s.text(p(24, 0)[0], y0 + 44, t['on'], at='end', size=15)
    s.text(x0 - 40, 32, t['at'], at='start', size=15)
    return s


def follow(t, num):
    s = Sheet(700, 372)
    a0 = atan2(1, .75)
    for cx, word in ((175, t['moor']), (525, t['two'])):
        s.text(cx, 24, word, bold=True)
        s.rect(cx - 160, 36, 320, 320, '#fff', INK, 2)
        s.line(cx - 160, 196, cx + 160, 196, GREY, 1.3)
        s.line(cx, 36, cx, 356, GREY, 1.3)
    u = 104
    s.ring(175, 196, sqrt(1.25) * u, None, SAND, 2, '')
    for k in range(16):
        a = a0 / 2 + k * pi / 8
        x, y = 175 + sqrt(1.25) * u * cos(a), 196 - sqrt(1.25) * u * sin(a)
        if k in (0, 8):
            s.dot(x, y, ORANGE if k else BLUE, 8)
        else:
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')
        f = (sqrt(1.25) * u + 20) / (sqrt(1.25) * u)
        s.text(175 + (x - 175) * f, 201 + (y - 196) * f, str(k % 8), GREY, size=14)
    s.dot(175, 196, INK, 5)
    s.text(184, 216, t['pole'], at='start', size=15)
    x, y = 175 + u, 196 - u / 2
    s.text(x - 14, y + 2, f'Alice, {t["hat"]}', BLUE, bold=True, size=15, at='end')
    s.text(350 - x + 14, 392 - y + 8, t['snail'], ORANGE, bold=True, size=15, at='start')
    v = 80
    s.ring(525, 196, 1.25 * v, None, SAND, 2, '')
    s.dot(525, 196, INK, 5)
    s.text(533, 216, '0', at='start', size=15)
    for k in range(8):
        a = a0 + k * pi / 4
        x, y = 525 + 1.25 * v * cos(a), 196 - 1.25 * v * sin(a)
        s.dot(x, y, BLUE if k == 0 else INK, 8 if k == 0 else 6)
        s.text(525 + (x - 525) * 1.22, 201 + (y - 196) * 1.22, str(k), BLUE if k == 0 else INK, bold=True, size=16)
    s.text(525 + 75 + 8, 196 - 100 - 2, f'({num(.75, 2)}{t["semi"]}1)', BLUE, size=14, at='start')
    return s


def mirror(t, num):
    s = Sheet(700, 372)
    u = 120
    for i, d in enumerate(((1, 1), (1, 2))):
        x0, y0 = 60 + 350 * i, 300
        n = hypot(*d)
        d = (d[0] / n, d[1] / n)

        def p(x, y, x0=x0, y0=y0):
            return x0 + x * u, y0 - y * u

        def image(x, y, d=d):
            a, b = x - 1, y - 1
            k = a * d[0] + b * d[1]
            return 1 + 2 * k * d[0] - a, 1 + 2 * k * d[1] - b
        s.line(*p(0, 0), *p(2, 0), GREY, 2)
        s.line(*p(0, 0), *p(0, 1.6), GREY, 2)
        for k in (0, 1, 2):
            s.line(p(k, 0)[0], y0, p(k, 0)[0], y0 + 6, GREY, 2)
            s.text(p(k, 0)[0], y0 + 24, str(k), GREY, size=14)
        s.line(x0 - 6, p(0, 1)[1], x0, p(0, 1)[1], GREY, 2)
        s.text(x0 - 12, p(0, 1)[1] + 5, '1', GREY, size=14, at='end')
        pts = [(sqrt(3) * cos(v), sqrt(1.5) * sin(v)) for v in (pi / 2 * k / 200 for k in range(201))]
        right = [q for q in pts if (q[0] - 1) * d[1] - (q[1] - 1) * d[0] >= -1e-9]
        s.curve([p(*q) for q in right], BLUE, 4.5)
        seen = [p(*image(*q)) for q in right if image(*q)[0] > .1]
        s.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in seen), 'none', BLUE, 3.5, 1, 'stroke-dasharray="7 6"')
        lo, hi = -.55, .6
        s.line(*p(1 + lo * d[0], 1 + lo * d[1]), *p(1 + hi * d[0], 1 + hi * d[1]), ORANGE, 5)
        s.text(p(1 + hi * d[0], 1)[0] + 12, p(1, 1 + hi * d[1])[1] + 4, t['mirror'], ORANGE, bold=True, size=15, at='start')
        s.dot(*p(1, 1), INK, 6)
        s.text(x0 + 120, 24, (t['breaks'], t['good'])[i], bold=True, size=16)
    return s


def beside(t, num):
    s = Sheet(700, 410)
    x0, y0, u, n = 190, 340, 160, 70

    def p(x, y):
        return x0 + x * u, y0 - y * u
    s.rect(*p(-.1, 1.9), 2 * u, 2 * u, '#fff', INK, 2)
    for c in (1300, 1400, 1500, 1550):
        d = []
        for i in range(n):
            for j in range(n):
                a = [(-.1 + 2 * (i + f) / n, -.1 + 2 * (j + g) / n) for f, g in ((0, 0), (1, 0), (1, 1), (0, 1))]
                for tri in ((a[0], a[1], a[2]), (a[0], a[2], a[3])):
                    cut = []
                    for k in range(3):
                        q, r = tri[k], tri[(k + 1) % 3]
                        f, g = height(*q) - c, height(*r) - c
                        if (f < 0) != (g < 0):
                            w = f / (f - g)
                            cut.append(p(q[0] + w * (r[0] - q[0]), q[1] + w * (r[1] - q[1])))
                    if len(cut) == 2:
                        d.append('M{:.0f} {:.0f}L{:.0f} {:.0f}'.format(*cut[0], *cut[1]))
        s.path(''.join(d), 'none', BLUE, 2.2, .75)
    for c, (x, y) in ((1300, (.2, .13)), (1400, (1, 1.732)), (1500, (1, .347))):
        s.rect(*p(x - .13, y + .065), .26 * u, .13 * u, '#fff', 'none', 0)
        s.text(p(x, y)[0], p(x, y)[1] + 6, str(c), BLUE, size=14)
    s.line(*p(-.1, 1.1), *p(1.1, -.1), ORANGE, 5)
    s.text(p(-.1, 0)[0] - 10, p(0, 1.14)[1], t['path'], ORANGE, bold=True, size=16, at='end')
    x, y = p(1, 1)
    s.path(f'M{x - 9} {y + 7}L{x} {y - 9}L{x + 9} {y + 7}z', INK, INK, 1)
    s.text(x, y + 25, t['summit'], size=15)
    x, y = p(0, 0)
    s.path(f'M{x - 9} {y + 5}v-10l9 -8l9 8v10z', '#fff', INK, 2)
    s.text(x0 - .1 * u - 10, y + 5, t['hut'], at='end', size=15)
    for k in (0, 1):
        s.text(p(k, 0)[0], y0 + .1 * u + 20, str(k), GREY, size=14)
    s.text(p(0, 1)[0] - .1 * u - 10, p(0, 1)[1] + 5, '1', GREY, size=14, at='end')
    s.text(p(1.9, 0)[0] + 8, y0 + .1 * u + 20, t['axes'][0], size=15, at='end')
    s.text(p(-.1, 0)[0] - 10, p(0, 1.9)[1] + 14, t['axes'][1], size=15, at='end')
    return s


def draw(lang, t, num):
    for i, picture in enumerate((strip, graph, follow, mirror, beside)):
        picture(t, num).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
