"""The eight pictures of N2 11.6. The bell, the shares of the discs and the two exponents come from sums.py."""
from math import cos, erf, exp, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import bell, disc, lean

SNOW, DEEP = '#dcebf5', '#7fb0d6'
TEXT = {
    'en': dict(
        mistake='mistake in millimetres', ask='area?', known='area 0.32', bell='bell', xbell='x · bell', floor='the floor from above', slices='the heap in slices',
        side='the heap from the side', square='square', inner='radius a', outer='radius a√2', half='a', ground='on the ground: 3.63', paper='on the paper: 3.14',
        sink='−(x² + xy + y²)', climb='−(x² + 3xy + y²)', height='height', on='along y = −x',
        road=[('One bell', 'no formula'), ('Two bells', 'one round heap'), ('Slices', 'J · J'),
              ('Rings', 'factor r, sum π'), ('The bell', 'area √π'), ('A leaning heap', 'one determinant')],
        titles=['Eighty dots in columns under a bell curve, most of them near the mistake 0',
                'Two curves. The first is the bell with a question mark over the piece from 0 to 1, the second starts at 0, rises and sinks again',
                'Nine bell slices one behind the other, the highest in the middle, and beside them nine lines on a round floor',
                'The heap from the side in three shades, and from above three rings with the shares 63.2, 98.2 and 99.99 per cent',
                'A square. One circle touches its sides from inside, another circle goes through its corners',
                'Left three slanting ovals with the axes x and y, right three circles with the axes u and v',
                'Two curves with the height 1 in the middle. The one sinks on both sides, the other rises out of the picture',
                'Six steps: one bell, two bells, slices, rings, the bell, a leaning heap']),
    'vi': dict(
        mistake='sai số tính bằng milimét', ask='diện tích?', known='diện tích 0,32', bell='quả chuông', xbell='x · quả chuông', floor='sàn nhìn từ trên', slices='đống tuyết cắt lát',
        side='đống tuyết nhìn từ bên', square='hình vuông', inner='bán kính a', outer='bán kính a√2', half='a', ground='trên mặt đất: 3,63', paper='trên giấy: 3,14',
        sink='−(x² + xy + y²)', climb='−(x² + 3xy + y²)', height='chiều cao', on='dọc theo y = −x',
        road=[('Một quả chuông', 'không có công thức'), ('Hai quả chuông', 'một đống tuyết tròn'), ('Cắt lát', 'J · J'),
              ('Cắt vòng', 'hệ số r, tổng π'), ('Quả chuông', 'diện tích √π'), ('Đống nghiêng', 'một định thức')],
        titles=['Tám mươi chấm xếp thành cột dưới đường cong hình chuông, phần lớn ở gần sai số 0',
                'Hai đường cong. Đường đầu là quả chuông có dấu hỏi trên đoạn từ 0 đến 1, đường sau bắt đầu từ 0, lên cao rồi lại hạ xuống',
                'Chín lát cắt hình chuông xếp sau nhau, lát ở giữa cao nhất, bên cạnh là chín đường cắt trên sàn tròn',
                'Đống tuyết nhìn từ bên với ba sắc độ, và nhìn từ trên là ba vòng với tỉ lệ 63,2, 98,2 và 99,99 phần trăm',
                'Một hình vuông. Một đường tròn chạm các cạnh từ bên trong, một đường tròn khác đi qua các góc',
                'Bên trái là ba elip nghiêng với trục x và y, bên phải là ba đường tròn với trục u và v',
                'Hai đường cong cùng cao 1 ở giữa. Một đường hạ xuống ở hai phía, đường kia vọt ra khỏi hình',
                'Sáu bước: một quả chuông, hai quả chuông, cắt lát, cắt vòng, quả chuông, đống nghiêng']),
}


def span(a, b, n=80):
    return [a + (b - a) * i / n for i in range(n + 1)]


def evenings(t, num):
    s, cx, base, u, high = Sheet(700, 340), 350, 280, 130, 232
    s.poly([(cx + u * x, base - high * bell(x)) for x in span(-2.5, 2.5)], PALE, 'none', 0)
    s.curve([(cx + u * x, base - high * bell(x)) for x in span(-2.5, 2.5)], BLUE, 3)
    pitch = high * 1.7725 / 80 * 4                               # eighty dots fill the area under the curve
    half = [40 * (erf((k + 1) / 4) - erf(k / 4)) for k in range(10)]
    counts = [int(v) for v in half]                              # forty dots on each side: the largest remainders get one more
    for k in sorted(range(10), key=lambda k: counts[k] - half[k])[:40 - sum(counts)]:
        counts[k] += 1
    assert sum(counts) == 40 and sum(counts[:4]) == round(40 * erf(1))
    counts = {**dict(enumerate(counts)), **{-1 - k: c for k, c in enumerate(counts)}}
    for k, count in counts.items():
        for i in range(count):
            s.dot(cx + u * (k + .5) / 4, base - pitch * (i + .5), ORANGE if -4 <= k < 4 else GREY, 8)
    s.line(20, base, 680, base, INK, 2)
    for x in range(-2, 3):
        s.line(cx + u * x, base, cx + u * x, base + 7, INK, 2)
        s.text(cx + u * x, base + 26, num(x, 0))
    s.text(cx, base + 52, t['mistake'], bold=True)
    s.add(kit.person('oliver', 70, base, 1.1, 1, 20))
    return s


def trifle(t, num):
    s, u = Sheet(700, 300), 105
    for k, (x0, f, name, label) in enumerate(((50, bell, t['bell'], t['ask']), (400, lambda x: x * bell(x), t['xbell'], t['known']))):
        base, high = 230, 180
        s.poly([(x0, base)] + [(x0 + u * x, base - high * f(x)) for x in span(0, 1, 40)] + [(x0 + u, base)], ORANGE if k else GREY, 'none', 0, .45 if k else .3)
        s.curve([(x0 + u * x, base - high * f(x)) for x in span(0, 2.5)], BLUE, 3.5)
        s.line(x0 - 10, base, x0 + 265, base, INK, 2)
        s.line(x0, base + 6, x0, 34, INK, 2)
        for x in (1, 2):
            s.line(x0 + u * x, base, x0 + u * x, base + 7, INK, 2)
            s.text(x0 + u * x, base + 25, num(x), size=16)
        s.line(x0 - 6, base - high, x0, base - high, INK, 2)
        s.text(x0 - 12, base - high + 6, '1', at='end', size=16)
        s.text(x0, base + 25, '0', size=16)
        s.text(x0 + 125, 292, name, bold=True)
        if k:
            s.line(x0 + u * .7, base - 40, x0 + u * 1.15, base - 112, INK, 1.2)
        s.text(x0 + u * (1.5 if k else .52), base - (120 if k else 70), label, size=15, bold=True)
    return s


def slices(t, num):
    s, cx, base, u, high = Sheet(700, 360), 205, 215, 62, 135
    for k in range(8, -1, -1):
        y = -2 + k / 2
        ox, oy = cx + 20 * y, base - 42 * y
        line = [(ox + u * x, oy - high * bell(x) * bell(y)) for x in span(-2.3, 2.3)]
        s.poly(line, ORANGE if y == 0 else SNOW, 'none', 0)
        s.curve(line, INK, 1.8)
        s.line(ox - 2.3 * u, oy, ox + 2.3 * u, oy, INK, 1.2)
        s.text(ox + 2.3 * u + 8, oy + 5, f'y = {num(y, 0 if y == int(y) else 1)}', at='start', size=14)
    s.text(cx, 345, t['slices'], bold=True)
    fx, fy, v = 560, 180, 52
    for r, c in ((2.3, '#eef5fa'), (2, '#dcebf5'), (1.5, '#c3dcee'), (1, '#a3c8e4'), (.5, DEEP)):
        s.dot(fx, fy, c, v * r)
    for k in range(9):
        y = -2 + k / 2
        s.line(fx - 120, fy - v * y, fx + 120, fy - v * y, ORANGE if y == 0 else INK, 3 if y == 0 else 1.2)
    s.text(fx, 345, t['floor'], bold=True)
    return s


def rings(t, num):
    s, cx, base, u, high = Sheet(700, 360), 180, 230, 50, 170
    shades = (DEEP, '#b4d2e8', '#e2eef6')
    for a, b, c in ((2, 3, shades[2]), (1, 2, shades[1]), (0, 1, shades[0])):
        for side in (-1, 1):
            s.poly([(cx + side * u * a, base)] + [(cx + side * u * x, base - high * bell(x)) for x in span(a, b, 30)] + [(cx + side * u * b, base)], c, 'none', 0)
    s.curve([(cx + u * x, base - high * bell(x)) for x in span(-3.1, 3.1)], INK, 2.5)
    s.line(cx - 3.2 * u, base, cx + 3.2 * u, base, INK, 2)
    for x in range(-3, 4):
        s.text(cx + u * x, base + 24, num(abs(x)), size=16)
    s.text(cx, 345, t['side'], bold=True)
    fx, fy = 530, 170
    for r in (3, 2, 1):
        s.dot(fx, fy, shades[r - 1], u * r)
        s.ring(fx, fy, u * r, u * r, INK, 1.8, '')
    s.dot(fx, fy, INK, 4)
    for r, y in ((1, fy - 16), (2, fy - 68), (3, fy - 118)):
        s.text(fx, y, f'{num(100 * disc(r), 2 if r == 3 else 1)} %', size=16, bold=True)
    s.text(fx, 345, t['floor'], bold=True)
    return s


def squeeze(t, num):
    s, cx, cy, a = Sheet(700, 330), 260, 165, 105
    s.dot(cx, cy, '#eef5fa', a * sqrt(2))
    s.ring(cx, cy, a * sqrt(2), a * sqrt(2), BLUE, 3, '')
    s.rect(cx - a, cy - a, 2 * a, 2 * a, '#b4d2e8', INK, 3)
    s.dot(cx, cy, DEEP, a)
    s.ring(cx, cy, a, a, ORANGE, 3, '')
    s.line(cx, cy, cx + a, cy, INK, 2)
    s.text(cx + a / 2, cy - 9, t['half'], bold=True)
    s.dot(cx, cy, INK, 4)
    for y, words, colour, x, yy in ((62, t['outer'], BLUE, cx + a * sqrt(2) * cos(.72), cy - a * sqrt(2) * sin(.72)), (130, t['square'], INK, cx + a, cy - 50),
                                    (236, t['inner'], ORANGE, cx + a * cos(-.5), cy - a * sin(-.5))):
        s.line(462, y - 6, x, yy, GREY, 1.4)
        s.dot(x, yy, colour, 4)
        s.text(470, y, words, colour=colour, at='start', bold=True)
    return s


def leaning(t, num):
    s, u = Sheet(700, 360), 70
    lx, rx, cy = 180, 530, 165
    shades = ((1.5, '#dcebf5'), (1, '#b4d2e8'), (.5, DEEP))
    # a place (u, v) on the paper belongs to y = 2v / sqrt 3 and x = u - y / 2 on the ground
    back = lambda a, b: (a - b / sqrt(3), 2 * b / sqrt(3))
    for r, c in shades:
        points = [back(r * cos(w), r * sin(w)) for w in span(0, 2 * pi, 90)]
        assert all(abs(lean(*p) - r * r) < 1e-9 for p in points)
        s.poly([(lx + u * x, cy - u * y) for x, y in points], c, INK, 2)
        s.dot(rx, cy, c, u * r)
        s.ring(rx, cy, u * r, u * r, INK, 2, '')
    for x, names in ((lx, 'xy'), (rx, 'uv')):
        s.arrow(x - 142, cy, x + 142, cy, GREY, 1.6)
        s.arrow(x, cy + 142, x, cy - 142, GREY, 1.6)
        s.text(x + 150, cy + 20, names[0], bold=True)
        s.text(x - 14, cy - 134, names[1], bold=True)
    s.arrow(325, 60, 385, 60, ORANGE, 3)
    s.text(lx, 345, t['ground'], bold=True)
    s.text(rx, 345, t['paper'], bold=True)
    return s


def valley(t, num):
    s, cx, base, u, high = Sheet(700, 340), 330, 280, 105, 62
    top = 1.17                                                    # here the second curve leaves the picture
    s.curve([(cx + u * x, base - high * exp(-lean(x, -x, 3))) for x in span(-top, top)], ORANGE, 3.5)
    s.poly([(cx + u * x, base - high * exp(-lean(x, -x))) for x in span(-2.6, 2.6)], SNOW, 'none', 0)
    s.curve([(cx + u * x, base - high * exp(-lean(x, -x))) for x in span(-2.6, 2.6)], BLUE, 3.5)
    s.line(cx - 2.7 * u, base, cx + 2.7 * u, base, INK, 2)
    for x in range(-2, 3):
        s.line(cx + u * x, base, cx + u * x, base + 7, INK, 2)
        s.text(cx + u * x, base + 25, num(x), size=16)
    s.line(cx, base, cx, 24, GREY, 1.5, '5 4')
    for h in (1, 2, 3, 4):
        s.text(cx - 2.85 * u, base - high * h + 5, num(h), size=16)
        s.line(cx - 2.78 * u, base - high * h, cx + 2.6 * u, base - high * h, '#ddd', 1)
    for y, name, colour in ((64, 'climb', ORANGE), (248, 'sink', BLUE)):  # the heights, with the exponent raised
        s.text(cx + 1.3 * u, y, 'e', colour=colour, at='start', size=22, bold=True)
        s.text(cx + 1.3 * u + 13, y - 11, t[name], colour=colour, at='start', size=15, bold=True)
    s.text(cx, base + 52, t['on'], bold=True)
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    pictures = [evenings(t, num), trifle(t, num), slices(t, num), rings(t, num), squeeze(t, num), leaning(t, num), valley(t, num), road]
    for i, (s, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        s.save(f'{i:02}', lang, title)


both(draw, TEXT)
