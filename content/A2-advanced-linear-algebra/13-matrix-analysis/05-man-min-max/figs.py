"""The seven pictures of A2 13.5: a rim whose height is x^T A x, and the eigenvalues of sums.py."""
from math import atan2, cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LOW, PUSHES, RANGES, TOP, U2, U3, A, angle, height

TEXT = {
    'en': dict(
        angle='angle of the push, in degrees', height='height', high='highest', low='lowest', floor='the floor',
        planes=['dials 1 and 2', 'dials 1 and 3', 'eigenvectors 1 and 2', 'eigenvectors 2 and 3'], yours='your plane', last='the plane of the last row', meet='both circles meet here',
        dials=['three dials', 'two dials', 'one dial'],
        road=[('A rim', 'a height for each push'), ('New axes', 'eigenvectors at right angles'), ('An average', 'highest 3, lowest 1'),
              ('A game with planes', 'the eigenvalue between'), ('Symmetric dust', 'no further than its size'), ('A covered dial', 'new ones in the gaps')],
        titles=['A wavy rim over a circle on the floor, with the height 2 at four marks, 3 at 45 degrees and 1 at 135 degrees. A cat sleeps at the highest point',
                'A wave over the angle from 0 to 360 degrees. It is 2 at 0, 3 at 45, 2 at 90, 1 at 135, and then the same again',
                'A circle with two axes at 45 and 135 degrees, and the arrow (0.6, 0.8) with a long part along the first and a short one along the second',
                'A ball with two great circles that meet in two points on opposite sides',
                'Four bars: from 1 to 3, a point at 2, from 2 to 3.41, from 0.59 to 2, and a vertical line at 2',
                'Three number lines with points at 3.41, 2, 0.59, then at 3 and 1, then at 2',
                'Six steps: a rim, new axes, an average, a game with planes, dust, a covered dial']),
    'vi': dict(
        angle='góc của cú đẩy, tính bằng độ', height='độ cao', high='cao nhất', low='thấp nhất', floor='sàn nhà',
        planes=['mặt số 1 và 2', 'mặt số 1 và 3', 'vector riêng 1 và 2', 'vector riêng 2 và 3'], yours='mặt phẳng của bạn', last='mặt phẳng ở dòng cuối', meet='hai đường tròn gặp nhau ở đây',
        dials=['ba mặt số', 'hai mặt số', 'một mặt số'],
        road=[('Vành trống', 'mỗi cú đẩy một độ cao'), ('Hai trục mới', 'vector riêng vuông góc'), ('Trung bình', 'cao nhất 3, thấp nhất 1'),
              ('Chơi với mặt phẳng', 'trị riêng ở giữa'), ('Đám bụi đối xứng', 'không xô quá cỡ của nó'), ('Che một mặt số', 'số mới vào chỗ trống')],
        titles=['Cái vành nhấp nhô phía trên một đường tròn trên sàn, cao 2 ở bốn chỗ, cao 3 ở 45 độ và cao 1 ở 135 độ. Con mèo ngủ ở chỗ cao nhất',
                'Đường lượn sóng theo góc từ 0 đến 360 độ. Ở 0 độ là 2, ở 45 là 3, ở 90 là 2, ở 135 là 1, rồi lặp lại',
                'Đường tròn với hai trục ở 45 và 135 độ, và mũi tên (0,6; 0,8) có phần dài dọc trục thứ nhất, phần ngắn dọc trục thứ hai',
                'Quả cầu với hai đường tròn lớn gặp nhau ở hai điểm đối diện',
                'Bốn thanh: từ 1 đến 3, một điểm ở 2, từ 2 đến 3,41, từ 0,59 đến 2, và một vạch đứng ở số 2',
                'Ba đường thẳng số với các điểm 3,41, 2, 0,59, rồi 3 và 1, rồi 2',
                'Sáu bước: vành trống, hai trục mới, trung bình, chơi với mặt phẳng, đám bụi đối xứng, che một mặt số']),
}


def pair(num, v):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x)) for x in v) + ')'


def drum(t, num):
    s, x0, y0, r, v = Sheet(700, 372), 350, 282, 200, 54

    def at(a, h):
        return x0 + r * cos(a * pi / 180), y0 - .32 * r * sin(a * pi / 180) - h * v

    s.poly([at(a, 0) for a in range(0, 360, 4)], SAND, GREY, 1.5)
    s.text(x0 + .8 * r, y0 + .32 * r + 12, t['floor'], GREY, 'start', 15)
    for a in range(0, 360, 15):
        s.line(*at(a, 0), *at(a, angle(a)), PALE, 1.5)
    for a in (0, 45, 90, 135, 180, 225, 270, 315):
        s.line(*at(a, 0), *at(a, angle(a)), INK if a % 90 == 0 else ORANGE, 2, '4 4')
    s.curve([at(a, angle(a)) for a in range(181)], INK, 4)
    s.curve([at(a, angle(a)) for a in range(180, 361)], INK, 6)
    for a, dx, dy, put in ((0, 14, 5, 'start'), (90, -10, 24, 'end'), (180, -14, 5, 'end'), (270, 12, 22, 'start')):
        s.dot(*at(a, angle(a)), BLUE, 7)
        s.text(at(a, 2)[0] + dx, at(a, 2)[1] + dy, num(2), BLUE, put, 18, True)
    for a, dx, dy, put in ((45, 44, -2, 'start'), (225, -10, -12, 'end'), (135, -12, 20, 'end'), (315, 12, 20, 'start')):
        s.dot(*at(a, angle(a)), ORANGE, 7)
        s.text(at(a, angle(a))[0] + dx, at(a, angle(a))[1] + dy, num(round(angle(a), 9)), ORANGE, put, 18, True)
    x, y = at(45, 3)
    for ear in (-26, -14):
        s.poly([(x + ear - 5, y - 22), (x + ear, y - 36), (x + ear + 5, y - 22)], INK, INK, 1)
    s.add(f'<ellipse cx="{x + 4}" cy="{y - 13}" rx="28" ry="13" fill="{INK}"/><circle cx="{x - 20}" cy="{y - 17}" r="11" fill="{INK}"/>')
    s.path(f'M{x + 28} {y - 10} q16 4 6 15 q-10 6 -22 2', stroke=INK, width=5)
    for eye in (-25, -15):
        s.line(x + eye - 3, y - 18, x + eye + 3, y - 18, '#fff', 1.5)
    return s


def wave(t, num):
    s, x0, y0, u, v = Sheet(700, 320), 74, 250, 1.6, 62
    for h in range(4):
        s.line(x0, y0 - h * v, x0 + 360 * u + 16, y0 - h * v, PALE if h else GREY, 1)
        s.text(x0 - 12, y0 - h * v + 5, num(h), GREY, 'end', 15)
    for a in range(0, 361, 45):
        s.line(x0 + a * u, y0, x0 + a * u, y0 + 5, GREY, 1.5)
        s.text(x0 + a * u, y0 + 23, num(a), GREY, size=14)
    s.curve([(x0 + a * u, y0 - angle(a) * v) for a in range(361)], BLUE, 3)
    for a, name in ((45, 'high'), (135, 'low')):
        s.line(x0 + a * u, y0, x0 + a * u, y0 - (angle(a) if a == 45 else .5) * v, ORANGE, 1.5, '5 5')
        s.text(x0 + a * u, y0 - angle(a) * v + (-14 if a == 45 else 26), f'{t[name]} {num(round(angle(a), 9))}', size=15, bold=True)
    for p in PUSHES:
        a = atan2(p[1], p[0]) * 180 / pi
        s.dot(x0 + a * u, y0 - float(height(A, p)) * v, ORANGE, 6)
    s.text(24, 26, t['height'], at='start', size=15)
    s.text(x0 + 180 * u, y0 + 50, t['angle'], size=15)
    return s


def parts(t, num):
    s, x0, y0, r = Sheet(700, 360), 350, 184, 130
    s.add(f'<circle cx="{x0}" cy="{y0}" r="{r}" fill="{SAND}" stroke="{INK}" stroke-width="3"/>')
    k = r * .5 ** .5
    for sign, colour in ((1, ORANGE), (-1, BLUE)):
        s.line(x0 - 1.22 * k, y0 + sign * 1.22 * k, x0 + 1.22 * k, y0 - sign * 1.22 * k, colour, 2, '7 5')
    s.text(x0 + 1.3 * k, y0 - 1.3 * k, f"{t['high']} {num(3)}", ORANGE, 'start', 16, True)
    s.text(x0 - 1.3 * k, y0 + 1.3 * k + 14, f"{t['high']} {num(3)}", ORANGE, 'end', 16, True)
    s.text(x0 - 1.3 * k, y0 - 1.3 * k, f"{t['low']} {num(1)}", BLUE, 'end', 16, True)
    s.text(x0 + 1.3 * k, y0 + 1.3 * k + 14, f"{t['low']} {num(1)}", BLUE, 'start', 16, True)
    a = .7 * r
    s.arrow(x0, y0, x0 + .6 * r, y0 - .8 * r, INK, 3)
    s.line(x0, y0, x0 + a, y0 - a, ORANGE, 5)
    s.line(x0 + a, y0 - a, x0 + .6 * r, y0 - .8 * r, BLUE, 5)
    s.text(x0 + .5 * a + 12, y0 - .5 * a + 12, 'a', ORANGE, size=18, bold=True, italic=True)
    s.line(x0 + a - 2, y0 - a - 12, x0 + a + 2, y0 - a - 40, GREY, 1)
    s.text(x0 + a + 4, y0 - a - 46, 'b', BLUE, size=18, bold=True, italic=True)
    s.text(x0 + .6 * r - 4, y0 - .8 * r - 38, pair(num, PUSHES[1]), at='end', size=16, bold=True)
    return s


def ball(t, num):
    """Two great circles, seen in a parallel projection. The dashed half lies behind."""
    s, x0, y0, r = Sheet(700, 350), 350, 176, 148
    s.add(f'<circle cx="{x0}" cy="{y0}" r="{r}" fill="{SAND}" stroke="{GREY}" stroke-width="2"/>')
    c, d = cos(-.7), sin(-.7)
    east, up, near = (c, -d, 0), (-d * sin(.42), -c * sin(.42), cos(.42)), (d * cos(.42), c * cos(.42), sin(.42))

    def eye(v):
        return tuple(sum(a * b for a, b in zip(v, w, strict=True)) for w in (east, up, near))

    line = []
    for (v, w), colour in (((U2, U3), BLUE), (((1, 0, 0), (0, 1, 0)), ORANGE)):
        points = [eye([cos(a * pi / 90) * p + sin(a * pi / 90) * q for p, q in zip(v, w, strict=True)]) for a in range(181)]
        for a, b in zip(points, points[1:], strict=False):
            if a[2] + b[2] > 0:
                s.line(x0 + r * a[0], y0 - r * a[1], x0 + r * b[0], y0 - r * b[1], colour, 4)
        back = [(x0 + r * p[0], y0 - r * p[1]) if p[2] <= 0 else None for p in points]
        for k in range(0, 180, 6):
            if back[k] and back[min(k + 3, 180)]:
                s.line(*back[k], *back[min(k + 3, 180)], colour, 2)
        n = [v[1] * w[2] - v[2] * w[1], v[2] * w[0] - v[0] * w[2], v[0] * w[1] - v[1] * w[0]]
        line.append(n)
    a, b = line
    m = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    size = sum(q * q for q in m) ** .5
    for sign in (1, -1):
        p = eye([sign * q / size for q in m])
        s.dot(x0 + r * p[0], y0 - r * p[1], INK, 7)
        front = p if p[2] > 0 else None
        if front:
            s.line(x0 + r * p[0] + 7, y0 - r * p[1] - 5, 520, 70, GREY, 1)
    s.text(524, 66, t['meet'].split(' ', 2)[0] + ' ' + ' '.join(t['meet'].split(' ')[1:3]), at='start', size=15)
    s.text(524, 85, ' '.join(t['meet'].split(' ')[3:]), at='start', size=15)
    s.text(188, 250, t['yours'], ORANGE, 'end', 16, True)
    s.text(188, 120, t['last'], BLUE, 'end', 16, True)
    return s


def bars(t, num):
    s, x0, y0, u = Sheet(700, 310), 210, 246, 120
    for k in range(4):
        s.line(x0 + k * u, 26, x0 + k * u, y0, PALE, 1)
        s.text(x0 + k * u, y0 + 22, num(k), GREY, size=15)
    s.line(x0, y0, x0 + 3.7 * u, y0, GREY, 1.5)
    s.line(x0 + 2 * u, 22, x0 + 2 * u, y0, ORANGE, 2.5, '7 5')
    for k, (lo, hi) in enumerate(RANGES):
        y = 50 + 52 * k
        s.text(x0 - 20, y + 5, t['planes'][k], at='end', size=15)
        if hi - lo > .01:
            s.line(x0 + lo * u, y, x0 + hi * u, y, BLUE, 12)
            s.text(x0 + lo * u - 10, y - 11, num(lo, 2) if k == 3 else num(round(lo, 9)), size=15, bold=True)
            s.text(x0 + hi * u + 10, y - 11, num(hi, 2) if k == 2 else num(round(hi, 9)), size=15, bold=True)
        else:
            s.dot(x0 + 2 * u, y, BLUE, 8)
            s.text(x0 + 2 * u + 16, y - 11, num(2), size=15, bold=True)
    s.text(x0 + 1.85 * u, y0 + 50, t['height'], size=15)
    return s


def gaps(t, num):
    s, x0, u = Sheet(700, 250), 180, 125
    rows = ((LOW, 2, TOP), (1, 3), (2,))
    for k, row in enumerate(rows):
        y = 48 + 70 * k
        s.line(x0, y, x0 + 3.8 * u, y, GREY, 1.5)
        s.text(x0 - 22, y + 5, t['dials'][k], at='end', size=16, bold=True)
        if k:
            for x in row:
                for w in rows[k - 1]:
                    if abs(w - x) < 1.45:
                        s.line(x0 + x * u, y, x0 + w * u, y - 70, GREY, 1.2, '3 4')
    for k, row in enumerate(rows):
        y = 48 + 70 * k
        for x in row:
            s.dot(x0 + x * u, y, (BLUE, ORANGE, INK)[k], 8)
            s.text(x0 + x * u, y - 14 if k == 0 else y + 26, num(x, 2) if x in (LOW, TOP) else num(x), size=16, bold=True)
    for k in range(4):
        s.text(x0 + k * u, 242, num(k), GREY, size=14)
        s.line(x0 + k * u, 222, x0 + k * u, 228, GREY, 1)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (drum, wave, parts, ball, bars, gaps, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
