"""The six pictures of N2 14.5, drawn from the numbers in sums.py."""
import sys
from math import cos, pi, sin
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import pole, sash

sys.path.append(str(Path(__file__).resolve().parents[1]))
from space import Space, add, steps  # noqa: E402

GREEN = '#3f7d4e'
TEXT = {
    'en': dict(
        wind='wind, 2 m/s', flux='flux', inward='+36: it comes to me', outward='−36: it goes away', net='net, 1 m²', one='pole (1, 0, 0)', two='pole (0.6, 0, 0.8)', thru='m³ per second', high='height', rain='rain', shadow='the shadow, 28.27 m²',
        cloth='cloth', plain='a sash without a twist', twisted='Nell’s sash',
        road=[('Two candles', 'plus or minus?'), ('A net', 'only along the pole'), ('Rain', 'the shadow counts'),
              ('Closed skin', 'the box lets out 3'), ('The sash', 'one side only'), ('The label', 'first choose a side')],
        titles=['Wind blows into the western side of the round tent. Alice inside with a candle counts plus 36, Oliver outside with a candle counts minus 36',
                'Blocks of air seen from the side: through the net square to the wind go 2 cubic metres in a second, through the slanted net 1.2',
                'The tent cut through the middle with evenly spaced lines of rain. The same rain meets a short piece of cloth near the top and a long one near the edge',
                'A box whose six faces are pulled apart. The faces x = 1, y = 1 and z = 1 let out 1 each, the other three let out 0',
                'Two sashes on a circle with poles on them. On the left all poles point the same way. On the right the pole turns on the way round and ends opposite to its start',
                'Six boxes: two candles, a net, rain, closed skin, the sash, the label']),
    'vi': dict(
        wind='gió, 2 m/s', flux='thông lượng', inward='+36: gió tới chỗ tớ', outward='−36: gió đi mất', net='lưới, 1 m²', one='sào (1; 0; 0)', two='sào (0,6; 0; 0,8)', thru='m³ mỗi giây', high='chiều cao', rain='mưa', shadow='bóng của lều, 28,27 m²',
        cloth='vải', plain='dải khăn không xoắn', twisted='dải khăn của bà Nell',
        road=[('Hai ngọn nến', 'cộng hay trừ?'), ('Tấm lưới', 'chỉ tính dọc cây sào'), ('Mưa', 'cái bóng mới đáng kể'),
              ('Lớp vỏ kín', 'hộp cho thoát ra 3'), ('Dải khăn', 'chỉ có một phía'), ('Cái nhãn', 'trước hết, chọn phía')],
        titles=['Gió thổi vào phía tây của chiếc lều tròn. Alice cầm nến trong lều đếm cộng 36, Oliver cầm nến bên ngoài đếm trừ 36',
                'Những khối khí nhìn từ bên: qua tấm lưới vuông góc với gió có 2 mét khối mỗi giây, qua tấm lưới nghiêng có 1,2',
                'Chiếc lều cắt qua giữa, các vạch mưa cách đều. Cùng một lượng mưa gặp mảnh vải ngắn ở gần đỉnh và mảnh vải dài ở gần mép',
                'Chiếc hộp có sáu mặt tách rời. Các mặt x = 1, y = 1 và z = 1 mỗi mặt cho thoát ra 1, qua ba mặt kia không có gì',
                'Hai dải khăn vòng theo đường tròn, trên khăn có các cây sào. Bên trái mọi sào chỉ cùng một phía. Bên phải cây sào xoay dần trên đường đi và cuối cùng ngược với lúc đầu',
                'Sáu ô: hai ngọn nến, tấm lưới, mưa, lớp vỏ kín, dải khăn, cái nhãn']),
}


def candle(s, x, y):
    s.rect(x - 3, y, 6, 20, '#f7f1e3', INK, 1), s.path(f'M{x} {y - 15} q8 9 0 14 q-8 -5 0 -14 Z', ORANGE)


def candles(t, num):
    s = Sheet(700, 320)
    g, k, x0 = 280, 52, 450
    shape = [(x0 + k * u, g - k * (4.5 - u * u / 2)) for u in steps(-3, 3, 60)]
    s.poly(shape, SAND), s.line(20, g, 680, g, INK, 2), s.curve(shape, INK, 3)
    for y in (90, 125, 160, 195):
        u = -(2 * (4.5 - (g - y) / k)) ** .5
        s.arrow(x0 + k * u - 88, y, x0 + k * u + 58, y, BLUE, 2.5)
    s.text(90, 66, t['wind'], BLUE, bold=True)
    s.add(kit.person('oliver', 150, g, .9, 1, 20), kit.person('alice', 470, g, .9, -1, 20))
    candle(s, 190, 178), candle(s, 430, 192)
    s.text(150, 305, t['outward'], ORANGE, bold=True), s.text(470, 305, t['inward'], GREEN, bold=True)
    return s


def nets(t, num):
    s = Sheet(700, 330)
    k = 92
    for x0, y0, (nx, nz), name, flow in ((100, 170, (1, 0), 'one', 2), (400, 170, (.6, .8), 'two', 1.2)):
        half = (-nz * k / 2, -nx * k / 2)     # along the net on the page, from its middle
        a, b = (x0 + half[0], y0 + half[1]), (x0 - half[0], y0 - half[1])
        s.poly([a, b, (b[0] + 2 * k, b[1]), (a[0] + 2 * k, a[1])], BLUE, BLUE, 1.5, .18)
        for f in (.15, .5, .85):
            p = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
            s.arrow(*p, p[0] + 2 * k - 2, p[1], BLUE, 1.8)
        s.line(*a, *b, INK, 6)
        s.arrow(x0, y0, x0 + nx * k * 1.15, y0 - nz * k * 1.15, GREEN, 4)
        s.text(x0 + 60, 34, t[name], GREEN, bold=True)
        s.text(x0 + 60, 300, num(flow, 1 if flow != 2 else 0) + ' ' + t['thru'], ORANGE, bold=True)
        s.text(a[0] - 12, a[1] - 14, t['net'], size=15)
    x0, y0, nx, nz = 400, 170, .6, .8
    c = (x0 + nz * k / 2 + 2 * k, y0 + nx * k / 2)
    d = 1.2 * k
    s.line(*c, c[0] - d * nx, c[1] + d * nz, GREEN, 2, '6 5')
    e = (x0 + nz * k / 2, y0 + nx * k / 2)
    far = 2 * k * nz
    s.line(*e, e[0] + far * nz, e[1] + far * nx, GREY, 1.5, '4 4')
    s.text(c[0] - d * nx / 2 + 14, c[1] + d * nz / 2 + 10, t['high'] + ' ' + num(1.2, 1), GREEN, at='start', size=15)
    return s


def rain(t, num):
    s = Sheet(700, 370)
    g, k, x0 = 306, 50, 350
    shape = [(x0 + k * u, g - k * (4.5 - u * u / 2)) for u in steps(-3, 3, 60)]
    s.poly(shape, SAND), s.curve(shape, ORANGE, 5)
    s.line(20, g, 680, g, INK, 2)
    for i in range(-10, 11):
        u = i / 2
        y = g - k * (4.5 - u * u / 2) if abs(u) < 3 else g
        s.line(x0 + k * u, 20, x0 + k * u, y - 3, GREY, 1.5)
    for a, b, c in ((0, .5, BLUE), (2.5, 3, GREEN)):
        part = [(x0 + k * u, g - k * (4.5 - u * u / 2)) for u in steps(a, b, 8)]
        s.curve(part, c, 9), s.line(x0 + k * a, g, x0 + k * b, g, c, 9)
    s.rect(426, 84, 64, 22, '#ffffff'), s.rect(510, 214, 64, 22, '#ffffff')
    s.text(430, 100, num(length(0, .5), 2) + ' m', BLUE, at='start', bold=True)
    s.text(514, 230, num(length(2.5, 3), 2) + ' m', GREEN, at='start', bold=True)
    s.text(x0, 340, t['shadow'], bold=True), s.text(60, 120, t['rain'], GREY, bold=True)
    return s


def length(a, b, n=400):
    """The way over the cloth, cut through the middle, between two distances from the mast."""
    h = (b - a) / n
    return sum((1 + (a + (i + .5) * h) ** 2) ** .5 for i in range(n)) * h


def box(t, num):
    s = Sheet(700, 400)
    p = Space(s, 238, 262, 150, 28, 24)
    gap = .3
    f = lambda k, v: [tuple((a, b)[j] if j < k else v if j == k else (a, b)[j - 1] for j in range(3)) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]  # noqa: E731
    faces = []
    for k in range(3):
        for v in (0, 1):
            n = tuple((1 if v else -1) if j == k else 0 for j in range(3))
            faces.append((k, v, n, [add(q, n, gap) for q in f(k, v)]))
    for k, v, n, pts in sorted(faces, key=lambda c: sum(sum(a * b for a, b in zip(q, p.eye, strict=True)) for q in c[3])):
        mid = tuple(sum(q[j] for q in pts) / 4 for j in range(3))
        hidden = sum(a * b for a, b in zip(n, p.eye, strict=True)) < 0
        tip = add(mid, n, 1.15 if k == 1 else .42)
        if hidden:
            p.arrow(mid, tip, GREEN, 3)
        s.poly([p(*q) for q in pts], ORANGE if v else BLUE, INK, 1.5, .5 if v else .3)
        if not hidden:
            p.arrow(mid, tip, GREEN, 3)
        if not v:
            p.dot(add((0, 0, 0), n, gap), INK, 5)
        x, y = p(*tip)
        dx, dy, at = {(0, 1): (10, 8, 'start'), (0, 0): (-10, 2, 'end'), (1, 1): (12, -2, 'start'), (1, 0): (-10, 8, 'end'), (2, 1): (12, 6, 'start'), (2, 0): (12, 12, 'start')}[(k, v)]
        s.text(x + dx, y + dy, f'{"xyz"[k]} = {v}, ' + t['flux'] + f' {1 if v else 0}', ORANGE if v else BLUE, at=at, bold=True)
    return s


def sashes(t, num):
    s = Sheet(700, 360)
    for x0, half, name in ((178, 0, 'plain'), (526, 1, 'twisted')):
        p = Space(s, x0, 200, 66, 62, 34)
        quads = [[sash(a, c, half), sash(b, c, half), sash(b, d, half), sash(a, d, half)] for a, b in zip(steps(0, 2 * pi, 72), steps(0, 2 * pi, 72)[1:], strict=False)
                 for c, d in ((-.5, 0), (0, .5))]
        p.faces(quads, '#d8b98a', edge='none', width=0, shade=.7)
        for v in (-.5, .5):
            p.curve([sash(u, v, half) for u in steps(0, 2 * pi, 120)], INK, 1.3)
        n = 8
        for i in range(n + 1):
            u = 2 * pi * i / n
            way = pole(u) if half else (0, 0, 1)
            if not half and i == n:
                continue
            c = BLUE if i == 0 else ORANGE if i == n else GREEN
            at = sash(u, 0, half)
            behind = sum(a * b for a, b in zip(way, p.eye, strict=True)) < 0
            s.arrow(*p(*at), *p(*add(at, way, .85)), c, 4 if i in (0, n) else 2.6, '5 4' if behind else '', 10), p.dot(at, c, 4)
        s.text(x0, 30, t[name], bold=True)
        x, y = p(2, 0, 0)
        if half:
            s.text(*[q + d for q, d in zip(p(2, 0, -.85), (-8, 20), strict=True)], 'u = 0', BLUE, bold=True)
            s.text(*[q + d for q, d in zip(p(2, 0, .85), (0, -10), strict=True)], 'u = 2π', ORANGE, bold=True)
            for name, u, dx, dy in (('π/2', pi / 2, -22, 6), ('π', pi, 14, 6), ('3π/2', 3 * pi / 2, 26, 6)):
                x, y = p(2 * cos(u), 2 * sin(u), 0)
                s.text(x + dx, y + dy, name, size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


assert abs(cos(0) + sin(0) - 1) < 1e-12


def draw(lang, t, num):
    for i, make in enumerate((candles, nets, rain, box, sashes, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
