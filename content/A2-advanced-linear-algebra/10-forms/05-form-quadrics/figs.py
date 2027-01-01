"""The pictures of A2 10.5: places of rest, their quadratic forms, and shores."""
from math import cos, cosh, pi, sin, sinh, sqrt

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FLAT, RESTS, f, mixed

TEXT = {
    'en': dict(
        true='floor', short='short formula', up='up', down='down', stay='stays', go='leaves', q='Q = {}',
        kinds=['one sheet', 'cone', 'two sheets'], pts=['(−1, 0)', '(0, 0)', '(1, 0)'], low='(1, −1): −1',
        road=[('At rest', 'no slope'), ('One small step', 'height, form, crumb'), ('Two signs', 'bowl, hill, saddle'),
              ('Cross term', 'two pushes lie'), ('A zero', 'look closer'), ('Shores', 'ellipse, hyperbola')],
        titles=['A floor with two bowls and a saddle between them, and three marbles',
                'The curve x⁴ − 2x² with a parabola that opens up at 1 and one that opens down at 0',
                'The plane divided into parts where x² + 3xy + y² is positive and parts where it is negative',
                'Two floors that are alike in one direction, one goes up in the other direction and one goes down',
                'Seven level curves of the floor with two bowls',
                'A hyperboloid of one sheet, a cone and a hyperboloid of two sheets',
                'Six steps from a marble at rest to shores']),
    'vi': dict(
        true='nền thật', short='công thức ngắn', up='lên', down='xuống', stay='ở lại', go='bỏ đi', q='Q = {}',
        kinds=['một tầng', 'mặt nón', 'hai tầng'], pts=['(−1; 0)', '(0; 0)', '(1; 0)'], low='(1; −1): −1',
        road=[('Đứng yên', 'không có dốc'), ('Một bước nhỏ', 'độ cao, dạng, vụn thừa'), ('Hai cái dấu', 'bát, đồi, yên ngựa'),
              ('Số hạng chéo', 'đẩy hai lần chưa đủ'), ('Có số 0', 'phải nhìn kỹ hơn'), ('Mép nước', 'elip, hypebol')],
        titles=['Cái nền có hai cái bát, giữa là yên ngựa, và ba viên bi',
                'Đường x⁴ − 2x² cùng một parabol mở lên ở 1 và một parabol mở xuống ở 0',
                'Mặt phẳng chia thành phần x² + 3xy + y² dương và phần âm',
                'Hai cái nền giống nhau theo một hướng, theo hướng kia một cái đi lên, một cái đi xuống',
                'Bảy đường mức của cái nền có hai cái bát',
                'Hypeboloit một tầng, mặt nón và hypeboloit hai tầng',
                'Sáu bước từ viên bi đứng yên đến mép nước']),
}


def mix(a, b, t):
    p, q = ([int(c[i:i + 2], 16) for i in (1, 3, 5)] for c in (a, b))
    return '#' + ''.join(f'{round(u + (v - u) * t):02x}' for u, v in zip(p, q, strict=True))


def surface(s, g, ox, oy, unit, rise, rx=1.0, ry=1.0, n=14, high=1.0, flip=False, turn=45, tilt=.6):
    """The floor z = g(x, y) over a rectangle, drawn from the back to the front."""
    c0, s0 = cos(turn * pi / 180), sin(turn * pi / 180)

    def at(x, y):
        a, b = (y, -x) if flip else (x, y)
        return ox + (a * c0 + b * s0) * unit * 1.23, oy + (a * s0 - b * c0) * unit * tilt - g(x, y) * rise
    dx, dy = 2 * rx / n, 2 * ry / n
    cells = [(-rx + i * dx, -ry + j * dy) for i in range(n) for j in range(n)]
    for x, y in sorted(cells, key=lambda c: (c[1] * s0 + c[0] * c0) if flip else (c[0] * s0 - c[1] * c0)):
        t = max(0, min(1, g(x + dx / 2, y + dy / 2) / high / 2 + .5))
        fill = mix('#3f7fbf', '#f4efe6', 2 * t) if t < .5 else mix('#f4efe6', '#e58a2e', 2 * t - 1)
        s.poly([at(x, y), at(x + dx, y), at(x + dx, y + dy), at(x, y + dy)], fill, '#8a8a8a', .5)
    return at


def beside(s, p, xs, ys, low, left, num):
    """The numbers of a plane below and to the left of the curves."""
    for x in xs:
        s.text(p(x, 0)[0], low, num(x), size=14)
    for y in ys:
        s.text(left, p(0, y)[1] + 5, num(y), at='end', size=14)


def floor(t, num):
    s = Sheet(700, 330)

    def at(x, y):
        return 350 + 185 * x + 25 * y, 170 - 130 * y - 45 * f(x, y)
    n, m, rx, ry = 30, 14, 1.45, .85
    for j in reversed(range(m)):
        for i in range(n):
            x, y, dx, dy = -rx + 2 * rx * i / n, -ry + 2 * ry * j / m, 2 * rx / n, 2 * ry / m
            v = max(-1, min(1, f(x + dx / 2, y + dy / 2)))
            fill = mix('#f4efe6', '#e58a2e', v) if v > 0 else mix('#f4efe6', '#3f7fbf', -v)
            s.poly([at(x, y), at(x + dx, y), at(x + dx, y + dy), at(x, y + dy)], fill, '#8a8a8a', .5)
    for (a, b), name in zip(RESTS, t['pts'], strict=True):
        x, y = at(a, b)
        s.dot(x, y - 8, INK, 9)
        s.text(x, y - 26, name, bold=True)
    return s


def cut(t, num):
    s = Sheet(700, 350)
    p = s.plane(300, 165, 130, (-2, 2), (-1, 1), numbers=False)
    beside(s, p, range(-2, 3), range(-1, 2), 325, 30, num)

    def line(g, a, b, colour, width):
        pts = [(a + (b - a) * k / 80) for k in range(81)]
        return [p(x, g(x)) for x in pts], colour, width
    for g, a, b in ((lambda x: -1 + 4 * (x - 1) ** 2, .31, 1.69), (lambda x: -2 * x * x, -.7, .7)):
        pts, _, _ = line(g, a, b, BLUE, 3)
        s.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts), 'none', BLUE, 2.5, extra='stroke-dasharray="8 5"')
    s.curve(line(lambda x: x ** 4 - 2 * x * x, -1.55, 1.55, ORANGE, 3)[0], ORANGE, 3.5)
    for a, _ in RESTS:
        x, y = p(a, a ** 4 - 2 * a * a)
        s.dot(x, y - 9, INK, 9)
    s.line(575, 60, 610, 60, ORANGE, 3.5)
    s.text(592, 84, t['true'])
    s.line(575, 120, 610, 120, BLUE, 2.5, dash='8 5')
    s.text(592, 144, t['short'], size=15)
    return s


def top(t, num):
    s = Sheet(700, 350)
    x0, y0, u, r = 300, 175, 80, 1.95
    k1, k2 = (-3 + sqrt(5)) / 2, (-3 - sqrt(5)) / 2

    def p(x, y):
        return x0 + x * u, y0 - y * u
    for m in (1, -1):
        s.poly([p(0, 0), p(3 * m, 3 * m * k1), p(3 * m, m * r), p(m * r / k2, m * r)], ORANGE, None, opacity=.25)
    p = s.plane(x0, y0, u, (-3, 3), (-2, 2), num=num)
    for k in (k1, k2):
        a = min(3, r / abs(k))
        s.line(*p(-a, -a * k), *p(a, a * k), INK, 1.8, dash='6 5')
    for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        s.arrow(*p(0, 0), *p(1.35 * x, 1.35 * y), ORANGE, 4, head=13)
    for m in (1, -1):
        s.arrow(*p(0, 0), *p(m, -m), BLUE, 4, head=13)
    s.text(p(1.4, 0)[0] + 6, y0 - 12, t['up'], at='start', bold=True)
    s.text(x0 + 12, p(0, 1.35)[1] + 4, t['up'], at='start', bold=True)
    assert mixed(1, -1) == -1
    s.text(p(1, -1)[0] + 8, p(1, -1)[1] + 20, t['low'], at='start', bold=True)
    s.text(p(-1, 1)[0] - 8, p(-1, 1)[1] - 10, t['down'], at='end', bold=True)
    return s


def twins(t, num):
    s = Sheet(700, 300)
    for ox, (name, g), word in zip((180, 520), FLAT, (t['stay'], t['go']), strict=True):
        at = surface(s, g, ox, 150, 88, 34, rx=.82, high=1.1, flip=True, turn=22, tilt=.8)
        line = [at(.82 * k / 14, 0) for k in range(-14, 15)]
        for p, q in zip(line, line[1:], strict=False):
            s.line(*p, *q, INK, 3)
        x, y = at(0, 0)
        s.dot(x, y - 6, INK, 7)
        s.text(ox, 276, f'{name}: {word}', bold=True, size=17)
    return s


def shores(t, num):
    s = Sheet(700, 385)
    p = s.plane(360, 180, 120, (-2, 2), (-1, 1), numbers=False)
    beside(s, p, range(-2, 3), range(-1, 2), 375, 110, num)

    def y2(x, c):
        return c - x ** 4 + 2 * x * x
    for c in (-.9, -.7, -.35, 0, .25, .6, 1):
        n = 800
        xs = [-1.9 + 3.8 * k / n for k in range(n + 1)]
        parts, now = [], []
        for x in xs:
            if y2(x, c) >= 0:
                now.append(x)
            elif now:
                parts, now = [*parts, now], []
        colour, width = (INK, 3.5) if c == 0 else (BLUE, 2.2) if c < 0 else (ORANGE, 2.2)
        for part in parts:
            pts = [(part[0], 0), *((x, sqrt(y2(x, c))) for x in part), (part[-1], 0)]
            s.curve([p(x, y) for x, y in pts], colour, width)
            s.curve([p(x, -y) for x, y in pts], colour, width)
    for a, b in RESTS:
        s.dot(*p(a, b), INK, 5)
    for x, c, word, side in ((-1, -.9, '−0.9', 1), (1, -.7, '−0.7', 1), (-1, -.35, '−0.35', 1), (1, 0, '0', 1),
                             (0, .25, '0.25', -1), (0, .6, '0.6', 1), (0, 1, '1', -1)):
        q = p(x, side * sqrt(y2(x, c)))
        if num(.5) != '0.5':
            word = word.replace('.', ',')
        s.rect(q[0] - 19, q[1] - 9, 38, 18, 'white')
        s.text(q[0], q[1] + 5, word, size=14, bold=True)
    return s


def quadrics(t, num):
    s = Sheet(700, 330)
    u, e, h = 46, .28, 2.1

    def net(cx, cy, r, z, sign):
        """Circles and meridians of (r(a) cos b, r(a) sin b, z(a)) with a in [0, 1]."""
        for k in range(9):
            a = k / 8
            if r(a) > .01:
                s.ring(cx, cy - sign * z(a) * u, r(a) * u, r(a) * u * e, colour=ORANGE if sign > 0 else BLUE, width=1.6, dash='')
        for j in range(12):
            b = j * pi / 6
            s.curve([(cx + r(k / 20) * cos(b) * u, cy - sign * z(k / 20) * u - r(k / 20) * sin(b) * u * e) for k in range(21)], GREY, 1.1)
        for m in (1, -1):
            s.curve([(cx + m * r(k / 20) * u, cy - sign * z(k / 20) * u) for k in range(21)], INK, 2)
    top = 1.45
    for sign in (1, -1):
        net(120, 145, lambda a: cosh(a * top), lambda a: sinh(a * top), sign)
        net(350, 145, lambda a: a * h, lambda a: a * h, sign)
        net(580, 145, lambda a: sinh(a * top), lambda a: cosh(a * top), sign)
    for x, v, name in zip((120, 350, 580), (1, 0, -1), t['kinds'], strict=True):
        s.text(x, 292, t['q'].format(num(v)), bold=True, size=17)
        s.text(x, 315, name)
    return s


def draw(lang, t, num):
    road = Sheet(700, 210)
    road.road(t['road'])
    for k, picture in enumerate([floor(t, num), cut(t, num), top(t, num), twins(t, num), shores(t, num), quadrics(t, num), road]):
        picture.save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
