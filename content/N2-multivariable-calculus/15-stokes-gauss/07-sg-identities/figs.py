"""The seven pictures of N2 15.7. The heights and the climbs come from sums.py."""
from math import cos, hypot, pi, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CORNERS, HEIGHTS, RISES, arrow

GRASS = '#e4ecd6'
TEXT = {
    'en': dict(
        east='east, hundreds of metres', north='north, hundreds of metres', above='from above', walls=('south', 'east', 'top'), fields=('height', 'wind', 'turnings', 'springs'), kinds=('a number', 'an arrow', 'an arrow', 'a number'),
        steps=('gradient', 'curl', 'divergence'), land='land with a place A', stair='round the hole', hole='hole', plates=('like a plate', 'west in layers', 'north in layers'),
        road=[('The still pinwheel', 'in a strong wind'), ('Once round on a slope', '3 + 4 − 6 − 1 = 0'), ('The cage', 'each edge twice'),
              ('Is there a hill?', 'yes, if A sees everything'), ('Is it a turning?', 'yes, in a box'), ('Round the holes', '2π and 4π say no')],
        titles=['Oliver lies in the grass and blows at a pinwheel, which turns. Further up the slope another pinwheel stands still in the wind, and Euclid sits beside it. A frame shows from above that the breath passes the stick on one side only',
                'A map with lines of equal height, the wind as blue arrows, and a square with the heights 1, 4, 8, 2 at its corners and the climbs +3, +4, −6, −1 on its sides',
                'A cube with a walk on its south wall, its east wall and its top. Along the common edge of two walls the walks go in opposite directions',
                'Four boxes from left to right: height, wind, turnings, springs. Between them gradient, curl and divergence. Two bows below join every second box, each with 0',
                'Left a land with a triangle from the place A to two neighbouring places p and q. Right a line that climbs by 2π in one round about a hole',
                'Three fields of arrows: one goes round, one goes west and faster further north, one goes north and faster further east',
                'Six boxes: the still pinwheel, once round on a slope, the cage, is there a hill, is it a turning, round the holes']),
    'vi': dict(
        east='đông, trăm mét', north='bắc, trăm mét', above='nhìn từ trên', walls=('nam', 'đông', 'nắp'), fields=('độ cao', 'gió', 'trường rot', 'mạch nước'), kinds=('một số', 'một mũi tên', 'một mũi tên', 'một số'),
        steps=('gradient', 'rot', 'div'), land='vùng đất có chỗ A', stair='quanh cái lỗ', hole='lỗ', plates=('như cái đĩa', 'về tây, từng lớp', 'về bắc, từng lớp'),
        road=[('Chong chóng đứng yên', 'giữa gió mạnh'), ('Đi vòng trên sườn dốc', '3 + 4 − 6 − 1 = 0'), ('Cái lồng', 'mỗi cạnh đi hai lần'),
              ('Có ngọn đồi không?', 'có, nếu từ A thấy hết'), ('Có phải là rot không?', 'phải, trong một cái hộp'), ('Quanh chỗ thiếu', '2π và 4π bảo là không')],
        titles=['Oliver nằm trên cỏ và thổi một chiếc chong chóng, nó quay. Phía trên dốc, một chiếc khác đứng yên trong gió, Euclid ngồi bên cạnh. Một khung nhỏ nhìn từ trên cho thấy hơi thở chỉ đi qua một bên que',
                'Bản đồ có các đường cùng độ cao, gió là các mũi tên xanh, và một hình vuông có độ cao 1, 4, 8, 2 ở các đỉnh, phần leo được +3, +4, −6, −1 trên các cạnh',
                'Hình lập phương có lối đi trên mặt nam, mặt đông và nắp. Dọc cạnh chung của hai mặt, hai lối đi ngược chiều nhau',
                'Bốn ô từ trái sang phải: độ cao, gió, trường rot, mạch nước. Ở giữa là gradient, rot và div. Hai đường cong phía dưới nối các ô cách nhau một ô, mỗi đường có số 0',
                'Bên trái là vùng đất có tam giác từ chỗ A tới hai chỗ p và q cạnh nhau. Bên phải là một đường leo lên 2π trong một vòng quanh lỗ',
                'Ba trường mũi tên: một trường đi vòng, một trường về tây và càng lên bắc càng nhanh, một trường về bắc và càng sang đông càng nhanh',
                'Sáu ô: chong chóng đứng yên, đi vòng trên sườn dốc, cái lồng, có ngọn đồi không, có phải là rot không, quanh chỗ thiếu']),
}
CIRCLE = [2 * pi * k / 72 for k in range(73)]


class Space:
    """A view from above and from the south: east goes right, north goes back, up goes up."""

    def __init__(self, x0, y0, unit, az=28, el=24):
        self.o, self.u, self.a, self.e = (x0, y0), unit, radians(az), radians(el)

    def __call__(self, x, y, z=0):
        x, y, z = float(x), float(y), float(z)
        right, back = x * cos(self.a) + y * sin(self.a), y * cos(self.a) - x * sin(self.a)
        return self.o[0] + self.u * right, self.o[1] - self.u * (z * cos(self.e) + back * sin(self.e))


def way(s, points, colour=ORANGE, width=3.5, head=13, heads=(1,)):
    """A curve with arrow heads at the given parts of its length."""
    s.curve(points if 1 not in heads else points[:-1], colour, width)
    for part in heads:
        k = max(2, round(part * (len(points) - 1)))
        j = k - 1
        while j and hypot(points[k][0] - points[j][0], points[k][1] - points[j][1]) < 1.4 * head:
            j -= 1
        (a, b), (c, d) = points[j], points[k]
        size = hypot(c - a, d - b)
        u, v = (c - a) / size * head, (d - b) / size * head
        s.poly([(c, d), (c - u - .45 * v, d - v + .45 * u), (c - u + .45 * v, d - v - .45 * u)], colour)


def pinwheel(s, x, y, turn):
    """A pinwheel with flat upright blades. Its stick stands at (x, y). When it turns, an arrow goes round it."""
    s.line(x, y, x, y - 104, INK, 3)
    s.poly([(x, y - 98), (x + 16, y - 90), (x + 16, y - 48), (x, y - 56)], SAND, INK, 1.8)
    s.rect(x - 34, y - 98, 34, 42, ORANGE, INK, 1.8, opacity=.35), s.rect(x, y - 98, 34, 42, ORANGE, INK, 1.8, opacity=.35)
    s.poly([(x, y - 98), (x - 16, y - 90), (x - 16, y - 48), (x, y - 56)], '#ffffff', INK, 1.8)
    if turn:
        way(s, [(x + 40 * cos(a), y - 118 - 11 * sin(a)) for a in (radians(-200 + 3 * k) for k in range(104))], ORANGE, 3, 12)


def scene(t, num):
    s = Sheet(700, 360)
    def ground(x):
        return 320 - .3 * max(x - 330, 0)
    s.poly([(0, 360), (0, 320), (330, 320), (700, ground(700)), (700, 360)], GRASS, None)
    s.line(0, 320, 330, 320, INK, 2), s.line(330, 320, 700, ground(700), INK, 2)
    s.add(f'<g transform="translate(28 314) rotate(78)">{kit.person("oliver", 0, 0, 1.2, 1, None)}</g>')
    pinwheel(s, 290, 320, True)
    for k in range(3):
        s.arrow(178, 262 - 9 * k, 250, 256 - 13 * k, GREY, 2, head=8)
    pinwheel(s, 540, ground(540), False)
    for x, up in ((370, 50), (380, 100), (390, 150), (590, 102), (590, 152)):
        s.arrow(x, ground(x) - up, x + 84, ground(x + 84) - up, BLUE, 3.5, head=13)
    s.add(kit.cat(660, ground(660) + 3, .95, INK, -1))
    s.rect(24, 14, 296, 150, '#ffffff', GREY, 1.5, r=8), s.text(38, 38, t['above'], at='start', size=15)
    x, y = 214, 92
    for k in range(4):
        a = radians(25 + 90 * k)
        s.line(x, y, x + 38 * cos(a), y - 38 * sin(a), ORANGE, 6)
    s.dot(x, y, INK, 5)
    for k in range(3):
        s.arrow(58, y + 13 + 10 * k, x - 42, y + 13 + 10 * k, GREY, 2, head=8)
    way(s, [(x + 54 * cos(a), y - 54 * sin(a)) for a in (radians(-60 + 3 * k) for k in range(70))], ORANGE, 3, 12)
    return s


def chart(t, num):
    s = Sheet(700, 480)
    u = 146
    p = s.plane(150, 424, u, (0, 3), (0, 2), True, 1, None, ('', ''), True, num)
    s.text(24, 424 - 2.2 * u - 4, t['north'], at='start', size=15)
    s.text(150 + 3.1 * u, 470, t['east'], at='end', size=15)
    for c in (1, 2, 4, 8, 12):
        low, high = (c / 2.45)**.5, min(3, (c / .12)**.5)
        s.curve([p(x, c / x**2) for x in [low + (high - low) * k / 80 for k in range(81)]], GREY, 1.2)
    for x, y in ((.5, .5), (.5, 1.5), (1.5, .5), (1.5, 1.5), (2.5, .5), (2.5, 1.5)):
        a, b = arrow(x, y)
        s.arrow(*p(x, y), *p(x + .062 * a, y + .062 * b), BLUE, 3.5, head=12)
    pairs = list(zip(CORNERS, CORNERS[1:] + CORNERS[:1], RISES, strict=True))
    for (a, b), (c, d), rise in pairs:
        x, y = p(a, b)
        z, w = p(c, d)
        long = hypot(z - x, w - y)
        e, g = (z - x) / long, (w - y) / long
        s.arrow(x + 17 * e, y + 17 * g, z - 17 * e, w - 17 * g, ORANGE, 4, head=14)
        m, n = (x + z) / 2 - 24 * g, (y + w) / 2 + (26 if e > 0 else -12 if e < 0 else 6)
        s.rect(m - 14, n - 15, 28, 19, '#ffffff'), s.text(m, n, num(rise, 0, True), size=17, bold=True)
    for q, height in zip(CORNERS, HEIGHTS, strict=True):
        s.dot(*p(*q), INK, 14, height)
    return s


def cube(t, num):
    s = Sheet(700, 400)
    q = Space(210, 300, 210, az=32, el=26)
    c = [(0, 0), (1, 0), (1, 1), (0, 1)]
    south, east, top = [(a, 0, b) for a, b in c], [(1, a, b) for a, b in c], [(a, b, 1) for a, b in c]
    for wall, o in ((south, .10), (east, .2), (top, .05)):
        s.poly([q(*v) for v in wall], BLUE, INK, 2.2, o)
    for wall, name in zip((south, east, top), t['walls'], strict=True):
        m = [sum(v[i] for v in wall) / 4 for i in range(3)]
        inner = [[m[i] + .76 * (v[i] - m[i]) for i in range(3)] for v in wall]
        for a, b in zip(inner, inner[1:] + inner[:1], strict=True):
            (x, y), (z, w) = q(*a), q(*b)
            s.arrow(x, y, z - .07 * (z - x), w - .07 * (w - y), ORANGE, 3.5, head=12)
        x, y = q(*m)
        s.text(x, y + 6, name, bold=True)
    s.line(*q(1, 0, 0), *q(1, 0, 1), BLUE, 6)
    return s


def chain(t, num):
    s = Sheet(700, 270)
    w, gap = 118, 68
    for k, (name, kind) in enumerate(zip(t['fields'], t['kinds'], strict=True)):
        x = 12 + k * (w + gap)
        s.rect(x, 66, w, 70, SAND, INK, r=9)
        s.text(x + w / 2, 96, name, bold=True), s.text(x + w / 2, 120, kind, size=14)
        if k < 3:
            s.arrow(x + w + 5, 101, x + w + gap - 5, 101, INK, 2.5)
            s.text(x + w + gap / 2, 48, t['steps'][k], size=15)
    for k, drop in ((0, 62), (1, 62)):
        a, b = 12 + k * (w + gap) + w / 2 + (18 if k else 0), 12 + (k + 2) * (w + gap) + w / 2 - (0 if k else 18)
        pts = [(a + (b - a) * (1 - cos(pi * j / 60)) / 2, 146 + drop * sin(pi * j / 60)) for j in range(61)]
        way(s, pts, ORANGE, 3, 12)
        s.text((a + b) / 2, 146 + drop + 30, '0', bold=True, size=20)
    return s


def lands(t, num):
    s = Sheet(700, 380)
    edge = [(14, 6), (9, 3.1), (12.6, 1), (8, -1), (6.2, 1), (3, -1.2), (2.2, 2), (-.6, 3), (1.6, 5.6), (1, 9), (4.6, 8), (7, 10), (9.2, 8.2)]
    def q(x, y):
        return 46 + 20 * x, 300 - 22 * y
    s.poly([q(*v) for v in edge], GRASS, INK, 2)
    a, b, c = q(5.4, 4.2), q(11.3, 5.4), q(9.9, 6.1)
    s.poly([a, b, c], ORANGE, None, opacity=.25)
    for g, h in ((a, b), (b, c), (c, a)):
        s.arrow(*g, h[0] - .04 * (h[0] - g[0]), h[1] - .04 * (h[1] - g[1]), ORANGE, 3, head=10)
    for v in ((-.1, 3.1), (1.4, 8.5), (7, 9.5), (3, -.7), (7.9, -.5), (12.1, 1.2)):
        s.line(*a, *q(*v), GREY, 1.2, '4 4')
    s.dot(*a, INK, 6), s.text(a[0] - 16, a[1] - 8, 'A', bold=True, size=18)
    s.dot(*b, INK, 4), s.text(b[0] + 13, b[1] + 8, 'p', bold=True), s.dot(*c, INK, 4), s.text(c[0] - 2, c[1] - 12, 'q', bold=True)
    s.text(190, 364, t['land'], bold=True), s.text(535, 364, t['stair'], bold=True)
    p = Space(525, 268, 92, az=0, el=24)
    s.poly([p(cos(a), sin(a)) for a in CIRCLE], PALE, GREY, 1.5, .5)
    s.poly([p(.16 * cos(a), .16 * sin(a)) for a in CIRCLE], INK, None), s.line(525, 268, 525, 314, GREY, 1.2), s.text(525, 330, t['hole'], size=15)
    rise = [(a, p(cos(a), sin(a), .28 * a)) for a in CIRCLE]
    for a, v in rise[::6]:
        s.line(*p(cos(a), sin(a)), *v, GREY, 1.2)
    way(s, [v for _, v in rise], ORANGE, 4, 14)
    low, high = p(1, 0), p(1, 0, .28 * 2 * pi)
    s.size(low[0] + 26, low[1], low[0] + 26, high[1], '2π')
    s.dot(*low, INK, 5)
    return s


def three(t, num):
    s = Sheet(700, 268)
    for k, name in enumerate(t['plates']):
        x0, y0, u = 120 + 230 * k, 112, 42
        for i in range(-2, 3):
            for j in range(-2, 3):
                a, b = ((-j / 2, i / 2), (-j, 0), (0, i))[k]
                x, y = x0 + u * i, y0 - u * j
                if a or b:
                    s.arrow(x - 8.5 * a, y + 8.5 * b, x + 8.5 * a, y - 8.5 * b, BLUE, 2.5, head=8)
                else:
                    s.dot(x, y, BLUE, 2.5)
        way(s, [(x0 + 17 * cos(a), y0 - 17 * sin(a)) for a in CIRCLE[6:66]], ORANGE, 3, 9)
        s.text(x0, 250, name, bold=True)
    return s


def draw(lang, t, num):
    for i, make in enumerate((scene, chart, cube, chain, lands, three)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
