"""The seven pictures of N2 11.4. The blocks, the numbers c and the places in the race come from sums.py."""
from math import cos, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import RAMP, SHARE, TILTS, block, when_globe_arrives

WOOD, PALEWOOD, SNOW = '#d9b384', '#f0dcc0', '#e8f1f7'
TEXT = {
    'en': dict(
        names=['globe', 'roller', 'hoop'], means=['mean 2/5 · R²', 'mean 1/2 · R²', 'mean 1 · R²'], axis='axis', above='the floor from above',
        sides=['dr', 'r dt', 'dz'], ball=['ds', 's dw', 's sin w dt'], cut='cut through the axis', away='s sin w', tilt='w', s='s', middle='middle',
        degrees='degrees', wide='wide', middleof='mean squared distance', fromm='from the middle: 3/5 · R²', froma='from the axis: 2/5 · R²',
        start='start', finish='finish', m='m',
        road=[('The race', 'who is hard to turn?'), ('The roller', 'factor r'), ('The globe', 'factor s² sin w'),
              ('4/3 π R³', 'two thirds of the barrel'), ('Mean distances', '2/5, 1/2, 1'), ('The finish', 'globe, roller, hoop')],
        titles=['Three circles of the same size: a globe with much wood near the axis, a solid roller with a dashed circle, and a thin hoop with nothing inside',
                'A tall solid cylinder with a small block in it, and beside it its round floor with rings and rays, one piece coloured',
                'A globe with a small block near its surface, and a half disc that shows the distance s, the tilt w and the distance from the axis',
                'Three blocks of the same height. The first is a thin strip, the second is half as wide as high, the third is a square',
                'A bar cut into three equal parts x², y², z², and below it a bar with only the first two parts',
                'A sloping board, 3 metres long. The globe is at the finish, the roller 20 centimetres behind it, the hoop 90 centimetres behind it. Oliver looks on',
                'Six steps: the race, the roller, the globe, the volume of the globe, the mean distances, the finish']),
    'vi': dict(
        names=['quả cầu', 'con lăn', 'cái vòng'], means=['trung bình 2/5 · R²', 'trung bình 1/2 · R²', 'trung bình 1 · R²'], axis='trục', above='mặt đáy nhìn từ trên',
        sides=['dr', 'r dt', 'dz'], ball=['ds', 's dw', 's sin w dt'], cut='bổ dọc qua trục', away='s sin w', tilt='w', s='s', middle='tâm',
        degrees='độ', wide='rộng', middleof='trung bình của bình phương khoảng cách', fromm='tới tâm: 3/5 · R²', froma='tới trục: 2/5 · R²',
        start='xuất phát', finish='đích', m='m',
        road=[('Cuộc đua', 'món nào khó quay?'), ('Con lăn', 'hệ số r'), ('Quả cầu', 'hệ số s² sin w'),
              ('4/3 π R³', 'hai phần ba cái thùng'), ('Các trung bình', '2/5, 1/2, 1'), ('Về đích', 'cầu, con lăn, vòng')],
        titles=['Ba hình tròn bằng nhau: quả cầu có nhiều gỗ ở gần trục, con lăn đặc có một đường tròn đứt nét, và cái vòng mỏng rỗng ruột',
                'Một hình trụ đặc, cao, có một khối nhỏ bên trong, bên cạnh là mặt đáy tròn chia bằng vòng và tia, một mẩu được tô màu',
                'Một quả cầu có một khối nhỏ gần mặt ngoài, và một nửa hình tròn cho thấy khoảng cách s, góc ngả w và khoảng cách tới trục',
                'Ba khối cao bằng nhau. Khối đầu là một dải hẹp, khối thứ hai rộng bằng nửa chiều cao, khối thứ ba là hình vuông',
                'Một thanh chia thành ba phần bằng nhau x², y², z², bên dưới là thanh chỉ có hai phần đầu',
                'Tấm ván dốc dài 3 mét. Quả cầu ở đích, con lăn cách nó 20 xentimét, cái vòng cách nó 90 xentimét. Oliver đứng xem',
                'Sáu bước: cuộc đua, con lăn, quả cầu, thể tích quả cầu, các trung bình, về đích']),
}


def runners(t, num):
    s, r, cy = Sheet(700, 290), 88, 120
    for k, cx in enumerate((125, 350, 575)):
        if k == 0:
            # the wood that one sees along the axis: at the distance q the globe is 2 sqrt(1 - q^2) thick
            for i in range(20, 0, -1):
                q = i / 20
                s.add(f'<circle cx="{cx}" cy="{cy}" r="{r * q:.1f}" fill="#fff"/>')
                s.add(f'<circle cx="{cx}" cy="{cy}" r="{r * q:.1f}" fill="#b07a3a" fill-opacity="{.1 + .75 * sqrt(1 - (q - .025) ** 2):.2f}"/>')
            s.ring(cx, cy, r, r, INK, 2, '')
        elif k == 1:
            s.dot(cx, cy, WOOD, r)
            s.ring(cx, cy, r, r, INK, 2, '')
            s.ring(cx, cy, r / sqrt(2), r / sqrt(2), INK, 1.8, '7 5')
        else:
            s.ring(cx, cy, r - 4, r - 4, '#b07a3a', 9, '')
            s.ring(cx, cy, r, r, INK, 1.5, '')
            s.ring(cx, cy, r - 8, r - 8, INK, 1.5, '')
        s.dot(cx, cy, INK, 5)
        s.text(cx, 246, t['names'][k], bold=True)
        s.text(cx, 271, t['means'][k], size=15)
    return s


def pipe(t, num):
    s, cx, base, u, k, tall = Sheet(700, 376), 180, 306, 120, .32, 225
    at = lambda r, w, z: (cx + u * r * cos(w), base - z - u * k * r * sin(w))
    oval = lambda r, z, a, b, n=60: [at(r, a + (b - a) * i / n, z) for i in range(n + 1)]
    s.poly(oval(1, tall, 0, -pi) + oval(1, 0, -pi, 0), PALEWOOD, INK, 2)
    s.poly(oval(1, tall, 0, 2 * pi), PALEWOOD, INK, 2)
    s.line(*at(0, 0, 0), *at(0, 0, tall + 43), GREY, 1.5, '6 5')
    s.text(cx, at(0, 0, tall + 48)[1], t['axis'], size=15)
    a, b, w0, w1, z0, z1 = .6, .85, -1.25, -.75, 85, 130
    s.line(*at(0, 0, z0), *at(a, w0, z0), GREY, 1.2)
    s.line(*at(0, 0, z0), *at(a, w1, z0), GREY, 1.2)
    front = [at(b, w0 + (w1 - w0) * i / 12, z1) for i in range(13)]
    under = [at(b, w1 + (w0 - w1) * i / 12, z0) for i in range(13)]
    top = front + [at(a, w1 + (w0 - w1) * i / 12, z1) for i in range(13)]
    s.poly(front + under, ORANGE, INK, 1.8)
    s.poly([at(a, w0, z1), at(b, w0, z1), at(b, w0, z0), at(a, w0, z0)], ORANGE, INK, 1.8)
    s.poly(top, '#f3cfa9', INK, 1.8)
    cx2, cy2 = 520, 175
    s.dot(cx2, cy2, PALEWOOD, 135)
    for i in range(1, 6):
        s.ring(cx2, cy2, 27 * i, 27 * i, '#fff' if i < 5 else INK, 1.5 if i < 5 else 2, '')
    for i in range(12):
        s.line(cx2, cy2, cx2 + 135 * cos(pi * i / 6), cy2 + 135 * sin(pi * i / 6), '#fff', 1.5)
    arc = lambda r, p, q: [(cx2 + 135 * r * cos(p + (q - p) * i / 12), cy2 - 135 * r * sin(p + (q - p) * i / 12)) for i in range(13)]
    s.poly(arc(a, w0, w1) + arc(b, w1, w0), ORANGE, INK, 2)
    s.line(cx2, cy2, *arc(a, w0, w1)[0], INK, 1.2)
    s.line(cx2, cy2, *arc(a, w0, w1)[-1], INK, 1.2)
    s.dot(cx2, cy2, INK, 4)
    x, y = arc((a + b) / 2, w1, w1)[0]
    s.text(x + 14, y - 2, t['sides'][0], at='start', bold=True)
    x, y = arc(b, (w0 + w1) / 2, w1)[0]
    s.line(x + 2, y + 2, x + 34, y + 34, INK, 1.2)
    s.text(x + 38, y + 44, t['sides'][1], at='start', bold=True)
    x, y = at(b, w1, (z0 + z1) / 2)
    s.text(x + 8, y + 6, t['sides'][2], at='start', bold=True)
    s.text(cx, 368, t['names'][1], bold=True)
    s.text(cx2, 368, t['above'], bold=True)
    return s


def net(t, num):
    s, cx, cy, u, lift = Sheet(700, 380), 180, 180, 140, .42
    cl, sl = cos(lift), sin(lift)

    def at(r, w, a):
        x, y, z = r * sin(w) * cos(a), r * sin(w) * sin(a), r * cos(w)
        return cx + u * x, cy - u * (z * cl + y * sl)
    s.dot(cx, cy, PALEWOOD, u)
    s.ring(cx, cy, u, u, INK, 2, '')

    def seen(points):
        """Only the front half of the globe."""
        run = []
        for w, a in points:
            y, z = sin(w) * sin(a), cos(w)
            if -y * cl + z * sl > 0:
                run.append(at(1, w, a))
            elif len(run) > 1:
                s.curve(run, '#b08a5b', 1.2)
                run = []
            else:
                run = []
        if len(run) > 1:
            s.curve(run, '#b08a5b', 1.2)
    for k in range(1, 8):
        seen([(pi * k / 8, pi / 2 + 2 * pi * i / 120) for i in range(121)])
    for k in range(12):
        seen([(pi * i / 60, 2 * pi * k / 12) for i in range(61)])
    w0, w1, a0, a1 = pi * .30, pi * .30 + .32, -1.2, -.72
    ray = lambda w, a: [at(.72, w, a), at(1.02, w, a)]
    edge = lambda r: ([at(r, w0, a0 + (a1 - a0) * i / 10) for i in range(11)] + [at(r, w0 + (w1 - w0) * i / 10, a1) for i in range(11)]
                      + [at(r, w1, a1 + (a0 - a1) * i / 10) for i in range(11)] + [at(r, w1 + (w0 - w1) * i / 10, a0) for i in range(11)])
    s.poly(edge(.72), ORANGE, INK, 1.2, .5)
    top = [at(.72, w0, a0 + (a1 - a0) * i / 10) for i in range(11)] + [at(1.02, w0, a1 + (a0 - a1) * i / 10) for i in range(11)]
    side = [at(.72, w0 + (w1 - w0) * i / 10, a0) for i in range(11)] + [at(1.02, w1 + (w0 - w1) * i / 10, a0) for i in range(11)]
    s.poly(side, '#e8a866', INK, 1.5)
    s.poly(top, '#f3cfa9', INK, 1.5)
    s.poly(edge(1.02), ORANGE, INK, 2)
    for w, a in ((w0, a0), (w1, a0)):
        s.line(*ray(w, a)[0], *ray(w, a)[1], INK, 1.2)
    s.line(*at(1, 0, 0), *at(1.22, 0, 0), INK, 2)
    s.text(at(1.3, 0, 0)[0], at(1.3, 0, 0)[1], t['axis'], size=15)
    s.text(cx, 366, t['names'][0], bold=True)
    # the cut through the axis
    x0, y0, v = 440, 180, 140
    s.path(f'M{x0} {y0 - v}A{v} {v} 0 0 1 {x0} {y0 + v}Z', PALEWOOD, INK, 2)
    s.line(x0, y0 - v - 30, x0, y0 + v + 12, GREY, 1.5, '6 5')
    s.text(x0 - 10, y0 - v - 18, t['axis'], at='end', size=15)
    w, q = .95, .8
    p = lambda r, a: (x0 + v * r * sin(a), y0 - v * r * cos(a))
    s.poly([p(q + .15 * j, a) for j, run in ((0, range(11)), (1, range(10, -1, -1))) for a in [w + .16 * i / 10 for i in run]], ORANGE, INK, 2)
    s.line(x0, y0, *p(q, w), BLUE, 3)
    s.text(p(.45, w)[0] + 6, p(.45, w)[1] + 20, t['s'], bold=True)
    s.line(x0, p(q, w)[1], *p(q, w), INK, 1.6, '4 4')
    s.text(x0 + 44, p(q, w)[1] - 9, t['away'], size=15, bold=True)
    s.path(f'M{x0} {y0 - 34}A34 34 0 0 1 {p(34 / v, w)[0]:.1f} {p(34 / v, w)[1]:.1f}', stroke=INK, width=1.6)
    s.text(x0 - 12, y0 - 24, t['tilt'], bold=True)
    s.dot(x0, y0, INK, 5)
    s.text(x0 - 12, y0 + 18, t['middle'], at='end', size=15)
    x, y = p(q + .1, w - .02)
    s.text(x0 + v + 18, 74, t['ball'][0], at='start', bold=True)
    s.line(x0 + v + 12, 72, *p(q + .08, w + .02), INK, 1.2)
    s.text(x0 + v + 18, 132, t['ball'][1], at='start', bold=True)
    s.line(x0 + v + 12, 128, *p(q + .15, w + .08), INK, 1.2)
    s.text(x0 + 60, 366, t['cut'], bold=True)
    return s


def blocks(t, num):
    s, u = Sheet(700, 270), 150
    for k, tilt in enumerate(TILTS):
        _, down, turn = block(10, tilt)
        cx = (115, 330, 560)[k]
        s.rect(cx - u * turn / 2, 30, u * turn, u * down, ORANGE, INK, 2, 0, .45)
        if k:
            s.text(cx, 30 + u * down / 2 + 6, num(turn, 2), bold=True)
        else:
            s.text(cx + 16, 30 + u * down / 2 + 6, num(turn, 2), at='start', bold=True)
        s.text(cx, 30 + u + 30, f"{num(tilt)} {t['degrees']}", bold=True)
        s.text(cx, 30 + u + 54, f"{t['wide']} {num(turn, 2)} cm", size=15)
    s.size(36, 30, 36, 30 + u, '')
    s.text(46, 30 + u / 2 + 5, '1 cm', at='start', size=15)
    return s


def thirds(t, num):
    s, x, w = Sheet(700, 260), 60, 190
    s.text(x, 34, f"{t['middleof']} {t['fromm']}", at='start', bold=True, size=15)
    for k, name in enumerate(('x²', 'y²', 'z²')):
        s.rect(x + w * k, 48, w - 4, 46, BLUE if k < 2 else GREY, INK, 1.5, 0, .35 if k < 2 else .25)
        s.text(x + w * (k + .5) - 2, 77, f'{name}:  1/5 · R²', size=17)
    s.text(x, 154, f"{t['middleof']} {t['froma']}", at='start', bold=True, size=15)
    for k, name in enumerate(('x²', 'y²')):
        s.rect(x + w * k, 168, w - 4, 46, BLUE, INK, 1.5, 0, .35)
        s.text(x + w * (k + .5) - 2, 197, f'{name}:  1/5 · R²', size=17)
    s.rect(x + 2 * w, 168, w - 4, 46, 'none', GREY, 1.5)
    s.body[-1] = s.body[-1].replace('/>', ' stroke-dasharray="6 5"/>')
    return s


def race(t, num):
    s, u, slope = Sheet(700, 330), 170, .1
    x0, y0 = 90, 190
    along = lambda q, up=0.: (x0 + u * q * cos(slope) + up * sin(slope), y0 + u * q * sin(slope) - up * cos(slope))
    s.line(*along(-.25), *along(RAMP + .35), '#b07a3a', 9)
    s.line(along(-.1)[0], along(-.1)[1] + 4, along(-.1)[0], 300, '#b07a3a', 7)
    s.line(20, 301, 680, 301, GREY, 2)
    r = 15                                                       # small enough that all three places can be seen
    for name, label in zip(SHARE, t['names'], strict=True):
        q = float(when_globe_arrives(name))
        x, y = along(q, r + 5)
        if name == 'hoop':
            s.ring(x, y, r - 2.5, r - 2.5, '#b07a3a', 5, '')
            s.ring(x, y, r, r, INK, 1.2, '')
        else:
            s.dot(x, y, ORANGE if name == 'globe' else WOOD, r)
            s.ring(x, y, r, r, INK, 2, '')
        high = {'globe': 76, 'roller': 130, 'hoop': 76}[name]
        tx = x + {'globe': 24, 'roller': -46, 'hoop': -60}[name]
        s.line(x, y - r - 2, tx, y - high + 26, GREY, 1.2)
        s.text(tx, y - high, label, bold=True)
        s.text(tx, y - high + 19, f"{num(q, 2)} {t['m']}", size=15)
    for q, name, far, dy in ((0, t['start'], 26, -8), (RAMP, t['finish'], -18, 18)):
        b = along(q, far)
        s.line(*along(q), *b, INK, 2)
        s.text(b[0], b[1] + dy, name, size=15)
    s.add(kit.person('oliver', 210, 300, 1.05, 1, 20))
    s.add(kit.cat(648, 300, .8))
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    pictures = [runners(t, num), pipe(t, num), net(t, num), blocks(t, num), thirds(t, num), race(t, num), road]
    for i, (s, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        s.save(f'{i:02}', lang, title)


both(draw, TEXT)
