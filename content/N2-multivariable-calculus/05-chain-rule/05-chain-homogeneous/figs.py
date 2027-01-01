"""The seven pictures of N2 5.5, drawn from the rule of the model and the dairy in sums.py."""
from math import acos, cos, hypot, pi, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import FAR, GOATS, HELPERS, PER_HELPER, SPOT, arrow, model

GREEN, CHEESE, HAY = '#398d76', '#f2cf6b', '#d9b65a'
KEEPER = ('clara', dict(coat='#3f6f63', hair='#b9b2a4'))
TEXT = {
    'en': dict(
        sep=',', door='door', shelf='last year', height='height', time='time t', slope='slope 6', map='the map', space='seen from the west',
        north='north', east='east', left='distance, degree 1', right='x divided by y, degree 0', old='old board', new='new board',
        helpers='8 helpers, 1 cheese each', goats='27 goats, 4/27 of a cheese each', ray='ray',
        road=[('Twice as wide', 'the pass: 8 times as high'), ('The degree', 'counts the lengths'), ('Along the ray', 'place times gradient'),
              ('The other way round', 'the quotient stands still'), ('The slopes', 'have one degree less'), ('The cheese', 'shared without a rest')],
        titles=['A hall with a very tall spiky model beside a door half as high. Oliver holds a measuring stick, the keeper a letter, and a small model stands on a shelf',
                'The model with three ridges and three valleys in space, and its map with contour lines. The point (2, 1) lies on the line 2',
                'The height along a ray grows from 0 over 2 at the time 1 to 16 at the time 2. The straight line at the time 1 has the slope 6',
                'Two maps. Left circles with arrows of equal length pointing away from the middle, right rays with arrows square to them',
                'The map of the new board. The arrow at (4, 2) is four times as long as the arrow at (2, 1) and points the same way',
                'Twelve cheeses: eight above eight helpers, four above twenty-seven goats',
                'Six steps: twice as wide, the degree, along the ray, the other way round, the slopes, the cheese']),
    'vi': dict(
        sep=';', door='cửa', shelf='năm ngoái', height='độ cao', time='thời gian t', slope='độ dốc 6', map='bản đồ', space='nhìn từ phía tây',
        north='bắc', east='đông', left='khoảng cách, bậc 1', right='x chia y, bậc 0', old='ván cũ', new='ván mới',
        helpers='8 người, mỗi người 1 bánh', goats='27 con dê, mỗi con 4/27 bánh', ray='tia',
        road=[('Rộng gấp đôi', 'đèo cao gấp 8 lần'), ('Bậc', 'đếm số độ dài'), ('Dọc theo tia', 'vị trí nhân gradient'),
              ('Chiều ngược lại', 'thương đứng yên'), ('Độ dốc', 'bậc giảm đi một'), ('Phô mai', 'chia không thừa không thiếu')],
        titles=['Một gian phòng lớn với mô hình rất cao và nhọn bên cạnh cái cửa thấp bằng nửa. Oliver cầm thước, bác giữ cáp cầm thư, mô hình nhỏ đứng trên kệ',
                'Mô hình với ba sống núi và ba thung lũng trong không gian, và bản đồ có đường mức. Điểm (2; 1) nằm trên đường mức 2',
                'Độ cao dọc theo tia tăng từ 0 qua 2 lúc t bằng 1 đến 16 lúc t bằng 2. Đường thẳng lúc t bằng 1 có độ dốc 6',
                'Hai bản đồ. Bên trái là các đường tròn với mũi tên dài bằng nhau hướng ra ngoài, bên phải là các tia với mũi tên vuông góc',
                'Bản đồ của tấm ván mới. Mũi tên tại (4; 2) dài gấp bốn mũi tên tại (2; 1) và cùng hướng',
                'Mười hai bánh phô mai: tám bánh phía trên tám người làm, bốn bánh phía trên hai mươi bảy con dê',
                'Sáu bước: rộng gấp đôi, bậc, dọc theo tia, chiều ngược lại, độ dốc, phô mai']),
}


def shade(z, top):
    """Green in the valleys, sand on the ridges."""
    q = (z / top + 1) / 2
    a, b = (120, 170, 140), (250, 240, 215)
    return '#' + ''.join(f'{round(u + (v - u) * q):02x}' for u, v in zip(a, b, strict=True))


def solid(s, cx, cy, u, r, tilt=30, look=192, rings=10, parts=48):
    """The model on a round board with radius r, in true proportions: 10 units of the height are as long as one of the place."""
    tilt, look, base = radians(tilt), radians(look), -r ** 3 * 1.06

    def see(x, y, z):
        right, near = -x * sin(look) + y * cos(look), x * cos(look) + y * sin(look)
        return cx + u * right, cy + u * (near * sin(tilt) - z / 10 * cos(tilt))

    def at(q, k):
        a = 2 * pi * k / parts
        x, y = q * cos(a), q * sin(a)
        return x, y, model(x, y)
    faces = []
    for k in range(parts):
        w = 2 * pi * (k + .5) / parts
        for j in range(rings):
            a, b = r * j / rings, r * (j + 1) / rings
            m = (a + b) / 2
            c = shade(model(m * cos(w), m * sin(w)), r ** 3)
            faces.append((m * cos(w - look), [see(*at(a, k)), see(*at(b, k)), see(*at(b, k + 1)), see(*at(a, k + 1))], c, '#8fa795'))
        if cos(w - look) > 0:
            p, q = at(r, k), at(r, k + 1)
            faces.append((r * cos(w - look) + .01, [see(*p), see(*q), see(q[0], q[1], base), see(p[0], p[1], base)], '#b08a5b', '#a17c50'))
    for _, points, c, edge in sorted(faces, key=lambda f: f[0]):
        s.poly(points, c, edge, .5)
    return see


def scene(t, num):
    s = Sheet(700, 360)
    s.rect(0, 0, 700, 360, '#f4ecdf')
    s.rect(0, 318, 700, 42, '#d8c3a0')
    s.rect(70, 190, 64, 128, '#8a5d3b', INK, 2.5)
    s.dot(122, 258, HAY, 4)
    s.text(102, 180, t['door'], size=15, bold=True)
    solid(s, 236, 180, 6.4, 6, 20)
    s.rect(520, 150, 130, 8, '#7a5530', INK, 1.5)
    solid(s, 586, 132, 6.4, 3, 20)
    s.text(586, 180, t['shelf'], size=15)
    s.add(kit.person('oliver', 340, 340, .9, -1, 50), kit.person('alice', 440, 340, .92, -1, 5), kit.person(KEEPER, 560, 340, .95, -1, 40))
    s.rect(303, 150, 6, 160, '#e9d27a', INK, 1)
    for k in range(1, 16):
        s.line(303, 150 + 10 * k, 306, 150 + 10 * k, INK, 1)
    s.rect(500, 246, 34, 24, '#fff', INK, 1.5, 2)
    for k in range(3):
        s.line(506, 252 + 6 * k, 528, 252 + 6 * k, GREY, 1.2)
    return s


def rings(s, p, h, r, colour=GREY, width=1.5):
    """The contour line of height h on a round board: three branches, one in each ridge or valley."""
    if h == 0:
        for k in range(6):
            w = pi * (2 * k + 1) / 6
            s.line(*p(0, 0), *p(r * cos(w), r * sin(w)), colour, width)
        return
    d = acos(abs(h) / r ** 3) / 3
    for k in range(3):
        mid, pts = 2 * pi * k / 3 + (pi if h < 0 else 0), []
        for j in range(61):
            w = -d + 2 * d * j / 60
            q = (abs(h) / cos(3 * w)) ** (1 / 3)
            pts.append(p(q * cos(mid + w), q * sin(mid + w)))
        s.curve(pts, colour, width)


def tag(s, v, words, colour=GREY, size=14):
    w = 8.4 * len(words) + 6
    s.rect(v[0] - w / 2, v[1] - 10, w, 20, '#fff', '#fff', 0, 4)
    s.text(v[0], v[1] + 5, words, colour, size=size)


def disc(s, p, r, fill='none', stroke=INK, width=2, dash=''):
    c, e = p(0, 0), p(r, 0)
    s.add(f'<circle cx="{c[0]}" cy="{c[1]}" r="{e[0] - c[0]:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"'
          + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def spot(s, v, words, at='start', dx=12, dy=6):
    w = 6.8 * len(words) + 2
    x = v[0] + dx - (w - 2 if at == 'end' else 2)
    s.rect(x, v[1] + dy - 14, w, 20, '#fff', '#fff', 0, 4, opacity=.9)
    s.text(v[0] + dx, v[1] + dy, words, at=at, size=15, bold=True)


def views(t, num):
    s = Sheet(700, 400)
    see = solid(s, 170, 184, 43, 3, 34)
    line = [see(2 * k / 10 * 1.34, k / 10 * 1.34, model(2 * k / 10 * 1.34, k / 10 * 1.34)) for k in range(11)]
    s.curve(line, BLUE, 3)
    s.dot(*see(*SPOT, model(*SPOT)), ORANGE, 7)
    s.text(170, 386, t['space'], bold=True)
    p = Plane(500, 186, 48, 48)
    disc(s, p, 3, '#fbf7ee')
    for h in (-16, -8, -2, 2, 8, 16):
        rings(s, p, h, 3, GREEN if h < 0 else '#b07a3a')
    rings(s, p, 0, 3, GREY, 2)
    s.line(*p(0, 0), *p(2.68, 1.34), BLUE, 3)
    for (x, y), h in (((1.26, 0), 2), ((2, 0), 8), ((2.52, 0), 16), ((-1.26, 0), -2), ((-2, 0), -8), ((-2.52, 0), -16)):
        tag(s, p(x, y), num(h), GREEN if h < 0 else '#9a5f20')
    tag(s, p(2.3 * cos(pi / 2), 2.3), '0')
    s.dot(*p(0, 0), INK, 4)
    s.dot(*p(*SPOT), ORANGE, 7)
    spot(s, p(*SPOT), f"(2{t['sep']} 1)", 'end', -2, -10)
    s.text(500, 386, t['map'], bold=True)
    s.arrow(668, 370, 668, 332, GREY, 2)
    s.text(668, 322, t['north'], size=14)
    return s


def profile(t, num):
    s = Sheet(700, 400)
    p = Plane(150, 350, 220, 18)
    for h in range(0, 17, 2):
        s.line(*p(0, h), *p(2.05, h), PALE, 1)
        s.text(140, p(0, h)[1] + 5, num(h), GREY, at='end', size=14)
    for x in (0, .5, 1, 1.5, 2):
        s.line(*p(x, 0), *p(x, 16), PALE, 1)
        s.text(p(x, 0)[0], 371, num(x), GREY, size=14)
    s.text(p(2.05, 0)[0] + 14, 371, t['time'], at='start', size=15)
    s.text(118, 44, t['height'], at='end', size=15)
    s.line(*p(.67, 0), *p(1.9, 7.4), ORANGE, 3)
    s.curve([p(k / 50, 2 * (k / 50) ** 3) for k in range(101)], GREEN, 4)
    s.line(*p(1, 2), *p(1.5, 2), INK, 2)
    s.line(*p(1.5, 2), *p(1.5, 5), INK, 2)
    s.text(p(1.25, 0)[0], p(0, 2)[1] + 20, num(.5), size=15)
    s.text(p(1.5, 0)[0] + 9, p(0, 3.3)[1], '3', at='start', size=15)
    s.text(p(1.9, 0)[0] - 10, p(0, 7.4)[1] + 46, t['slope'], ORANGE, at='start', bold=True)
    for k, h in ((1, 2), (2, 16)):
        s.dot(*p(k, h), INK, 6)
    s.text(p(1, 2)[0] - 12, p(1, 2)[1] - 10, 'h = 2', at='end', size=15, bold=True)
    s.text(p(2, 16)[0] - 14, p(2, 16)[1] + 8, 'h = 16', at='end', size=15, bold=True)
    return s


def degrees(t, num):
    s = Sheet(700, 370)
    p = Plane(175, 175, 40, 40)
    for r in (1, 2, 3, 4):
        disc(s, p, r, 'none', GREY, 1.5)
    for r in (1, 2, 3):
        for k in range(8 if r > 1 else 4):
            w = 2 * pi * k / (8 if r > 1 else 4) + pi / 8
            x, y = r * cos(w), r * sin(w)
            s.arrow(*p(x, y), *p(x * (1 + .8 / r), y * (1 + .8 / r)), ORANGE, 3, head=9)
    s.dot(*p(0, 0), INK, 4)
    for r in (1, 2, 3, 4):
        tag(s, p(0, -r), num(r))
    s.text(175, 360, t['left'], bold=True)
    p = Plane(525, 300, 52, 52)
    s.line(*p(-3, 0), *p(3, 0), PALE, 2)
    for c in (-2, -1, -.5, 0, .5, 1, 2):
        d = hypot(c, 1)
        q = 4.4 if abs(c) < 1 else 4 if abs(c) == 1 else 3.3
        s.line(*p(0, 0), *p(q * c / d, q / d), GREY, 1.5)
        tag(s, p((q + .25) * c / d, (q + .25) / d), num(c))
        for r in (1.5, 3):
            if abs(c) == 2 and r < 3:
                continue
            x, y = r * c / d, r / d
            s.arrow(*p(x, y), *p(x + .8 / y, y - .8 * x / y ** 2), ORANGE, 3, head=9)
    s.dot(*p(0, 0), '#fff', 5)
    s.ring(*p(0, 0), INK, 5)
    s.text(525, 360, t['right'], bold=True)
    return s


def board(t, num):
    s = Sheet(700, 440)
    p = Plane(300, 218, 33, 33)
    disc(s, p, 6, '#fbf7ee')
    for h in (-128, -54, -16, -2, 2, 16, 54, 128):
        rings(s, p, h, 6, '#9dc4b4' if h < 0 else '#d3b288')
    rings(s, p, 0, 6, PALE, 2)
    disc(s, p, 3, 'none', INK, 1.5, '6 5')
    for (x, y), h in (((-2.52, 0), -16), ((-3.78, 0), -54), ((-5.04, 0), -128), ((-1.26, -2.18), 16), ((-1.89, -3.27), 54), ((-2.52, -4.36), 128)):
        tag(s, p(x, y), num(h), GREEN if h < 0 else '#9a5f20')
    s.line(*p(0, 0), *p(5.37, 2.68), BLUE, 3)
    s.text(p(5.37, 2.68)[0] + 10, p(5.37, 2.68)[1] - 2, t['ray'], BLUE, at='start', size=15, bold=True)
    for x, y in (SPOT, FAR):
        a, b = arrow(x, y)
        s.arrow(*p(x, y), *p(x + a / 10, y + b / 10), ORANGE, 4, head=12)
        s.dot(*p(x, y), INK, 6)
    spot(s, p(*SPOT), f"(2{t['sep']} 1)", 'end', -4, -12)
    spot(s, p(*FAR), f"(4{t['sep']} 2)", 'end', -4, -12)
    s.text(p(7.7, 0)[0], p(0, -2.9)[1] + 6, f"(36{t['sep']} −48)", ORANGE, at='start', size=15, bold=True)
    s.text(p(3.2, 0)[0], p(0, -.35)[1] + 6, f"(9{t['sep']} −12)", ORANGE, at='start', size=15, bold=True)
    s.text(p(-2.2, 2.2)[0] - 4, p(0, 2.35)[1] - 4, t['old'], at='end', size=14)
    s.text(p(-4.6, 4.4)[0] - 6, p(0, 4.4)[1], t['new'], at='end', size=15, bold=True)
    s.arrow(640, 420, 640, 372, GREY, 2)
    s.text(640, 362, t['north'], size=14)
    return s


def cheese(s, x, y):
    s.path(f'M{x - 17} {y}v10a17 7 0 0 0 34 0v-10z', CHEESE, INK, 1.5)
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="7" fill="#f8e3a0" stroke="{INK}" stroke-width="1.5"/>')
    s.dot(x - 6, y + 10, '#d9ad3a', 2.5)
    s.dot(x + 7, y + 11, '#d9ad3a', 2)


def goat(s, x, y):
    s.path(f'M{x - 9} {y + 4}v11M{x - 5} {y + 4}v11M{x + 5} {y + 4}v11M{x + 9} {y + 4}v11', stroke=INK, width=2)
    s.add(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="7" fill="#fff" stroke="{INK}" stroke-width="1.5"/>',
          f'<ellipse cx="{x + 15}" cy="{y - 8}" rx="6" ry="4.5" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    s.path(f'M{x + 12} {y - 12}q-3 -6 -8 -6M{x + 15} {y - 12}q-2 -7 -7 -9M{x + 18} {y - 4}l1 5', stroke=INK, width=1.5)
    s.dot(x + 16, y - 9, INK, 1)


def dairy(t, num):
    s = Sheet(700, 330)
    n, m = int(HELPERS * PER_HELPER), 4
    assert n + m == 12
    for k in range(HELPERS):
        x = 50 + 40 * k
        cheese(s, x, 60)
        s.dot(x, 140, '#e8bd94', 10)
        s.ring(x, 140, INK, 10)
        s.path(f'M{x - 14} 196v-30q0 -14 14 -14t14 14v30z', GREEN if k % 2 else BLUE, INK, 1.5)
        s.path(f'M{x - 6} 196v24M{x + 6} 196v24', stroke=INK, width=3)
    for k in range(m):
        cheese(s, 454 + 52 * k, 60)
    for k in range(GOATS):
        goat(s, 404 + 31 * (k % 9), 138 + 44 * (k // 9))
    s.path('M34 98q156 16 312 0M392 98q140 16 282 0', stroke=GREY, width=2)
    s.text(190, 300, t['helpers'], size=16, bold=True)
    s.text(530, 300, t['goats'], size=16, bold=True)
    s.text(190, 38, '8 · 1 = 8', size=17, bold=True)
    s.text(530, 38, '27 · 4/27 = 4', size=17, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((scene, views, profile, degrees, board, dairy, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
