"""The seven pictures of N2 15.3. The seams and the belts come from sums.py."""
from math import cos, hypot, pi, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PIECES, TOGETHER, band, half

TEXT = {
    'en': dict(
        seam='seam', flat='flat', bell='bell', sock='bell, hanging', half='half ball', hoop='hoop', each='through each net: π', east='east', north='north', west='west', south='south', unit='in quarters of π',
        up='half ball', down='flat net', out='both arrows point outwards', plain='no twist', twist='half twist', again='square 1 again', over='square 1 again, back up', fits='opposite: it fits', fails='the same way: it does not fit', two='two edges', one='one edge, twice round', hole='hole',
        road=[('Four nets', 'one hoop, one number'), ('Four pieces', 'each seam twice'), ('The closed bag', 'no hoop, so 0'),
              ('The last seam', 'a half twist'), ('Two belts', '0 and 4π round the hole'), ('The skin', 'what does it tell?')],
        titles=['Oliver stands in a bag of a half ball and a flat net, with the seam along the old hoop. The cat sits outside',
                'Side view of a flat net, a standing bell, a hanging bell and a half ball that end at the same hoop. Through each of them goes π',
                'Four quarter pieces seen from above with the numbers of their three threads in quarters of π. Together 3, 1, −1 and 1',
                'A half ball walked against the clock and a flat net below it walked with the clock. Both arrows point out of the bag',
                'Two strips of five squares with a walk in each square. In the first all seams fit, in the second the last seam is walked twice in the same direction',
                'A flat belt round the hole with two edges walked in opposite directions, and a belt with a half twist with one edge',
                'Six boxes: four nets, four pieces, the closed bag, the last seam, two belts, the skin']),
    'vi': dict(
        seam='đường khâu', flat='tấm phẳng', bell='chuông', sock='chuông thõng xuống', half='nửa quả cầu', hoop='vành', each='qua mỗi tấm lưới: π', east='đông', north='bắc', west='tây', south='nam', unit='đơn vị: một phần tư của π',
        up='nửa quả cầu', down='tấm phẳng', out='cả hai mũi tên đều chỉ ra ngoài', plain='không xoắn', twist='xoắn nửa vòng', again='lại là ô 1', over='lại là ô 1, mặt sau', fits='ngược chiều: khớp', fails='cùng chiều: không khớp', two='hai mép', one='một mép, đi hai vòng', hole='lỗ',
        road=[('Bốn tấm lưới', 'một vành, một con số'), ('Bốn mảnh', 'mỗi đường khâu hai lần'), ('Cái túi kín', 'không có vành nên bằng 0'),
              ('Đường khâu cuối', 'xoắn nửa vòng'), ('Hai thắt lưng', '0 và 4π quanh lỗ'), ('Lớp vỏ', 'nó nói được gì?')],
        titles=['Oliver đứng trong cái túi gồm nửa quả cầu và tấm lưới phẳng, đường khâu chạy theo cái vành cũ. Con mèo ngồi ở ngoài',
                'Nhìn từ bên cạnh: tấm phẳng, quả chuông dựng đứng, quả chuông thõng xuống và nửa quả cầu cùng kết thúc ở một cái vành. Qua mỗi tấm đều là π',
                'Bốn mảnh nhìn từ trên xuống, có ghi số của ba sợi chỉ theo đơn vị một phần tư của π. Cộng lại được 3, 1, −1 và 1',
                'Nửa quả cầu được đi ngược chiều kim đồng hồ, tấm phẳng ở dưới được đi thuận chiều. Cả hai mũi tên đều chỉ ra ngoài túi',
                'Hai dải năm ô vuông, mỗi ô có một lối đi. Ở dải đầu mọi đường khâu đều khớp, ở dải sau đường khâu cuối bị đi hai lần theo cùng một chiều',
                'Một thắt lưng phẳng quanh lỗ có hai mép đi ngược chiều nhau, và một thắt lưng xoắn nửa vòng chỉ có một mép',
                'Sáu ô: bốn tấm lưới, bốn mảnh, cái túi kín, đường khâu cuối, hai thắt lưng, lớp vỏ']),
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


def globe(s, q, colour=GREY, width=1.3, lift=0):
    for r in (.25, .5, .75):
        s.curve([q(*(c + lift * (i == 2) for i, c in enumerate(half(r, t)))) for t in CIRCLE], colour, width)
    for t in CIRCLE[:-1:9]:
        s.curve([q(*(c + lift * (i == 2) for i, c in enumerate(half(k / 20, t)))) for k in range(21)], colour, width)


def sewn(t, num):
    s = Sheet(700, 330)
    x0, y0, R = 300, 290, 190
    s.add(kit.person('oliver', x0 - 20, 362, 1.7, 1, 62)), s.rect(x0 - 70, 288, 100, 42, '#ffffff', None)
    for a, b in ((-1, 1), (1, -1)):
        s.curve([(x0 - 20 + 12 * a, 284), (x0 - 20 + 52 * a, 290), (x0 - 20 + 14 * b, 299)], '#4a4a55', 12)
    s.line(20, 306, 680, 306, INK, 2)
    for f in (-1, -.72, -.38, 0, .38, .72, 1):
        s.curve([(x0 + f * R * sin(k * pi / 40), y0 - R * cos(k * pi / 40)) for k in range(21)], GREY, 1.3 if abs(f) < 1 else 2)
    for a in (25, 48, 70):
        s.ring(x0, y0 - R * cos(radians(a)), R * sin(radians(a)), R * sin(radians(a)) * .1, GREY, 1.2, '')
    s.ring(x0, y0, R, R * .1, INK, 2.5, '')
    for k in range(-3, 4):
        s.line(x0 + k * 50, y0 - 18 * (1 - (k * 50 / R)**2)**.5, x0 + k * 50, y0 + 18 * (1 - (k * 50 / R)**2)**.5, GREY, 1.2)
    for a in CIRCLE[:-1:2]:
        x, y = x0 + R * cos(a), y0 - R * .1 * sin(a)
        s.line(x - 4, y - 6, x + 4, y + 6, ORANGE, 2.5)
    s.add(kit.cat(590, 306, 1, INK, -1))
    s.text(530, 226, t['seam'], at='start', bold=True), s.line(526, 230, x0 + R + 4, y0 - 6, GREY, 1.3)
    s.text(478, 126, t['half'], at='start', size=15), s.line(474, 126, x0 + R * sin(radians(52)) + 6, y0 - R * cos(radians(52)), GREY, 1.3)
    s.text(30, 240, t['down'], at='start', size=15), s.line(84, 248, x0 - R + 40, y0 + 2, GREY, 1.3)
    return s


def profiles(t, num):
    s = Sheet(700, 330)
    x0, y0, u = 260, 168, 130
    grid = [k / 20 - 1 for k in range(41)]
    s.curve([(x0 + u * cos(a), y0 - u * sin(a)) for a in (pi * k / 40 for k in range(41))], ORANGE, 3.5)
    s.curve([(x0 + u * r, y0 - u * (1 - r * r)) for r in grid], BLUE, 3.5)
    s.curve([(x0 + u * r, y0 + u * (1 - r * r)) for r in grid], BLUE, 3.5)
    s.line(x0 - u, y0, x0 + u, y0, INK, 3.5)
    for x in (x0 - u, x0 + u):
        s.dot(x, y0, INK, 8)
    s.text(x0 - u - 16, y0 + 6, t['hoop'], at='end', bold=True)
    for word, px, py, y in ((t['half'], x0 + u * cos(.9), y0 - u * sin(.9), 52), (t['bell'], x0 + .72 * u, y0 - u * (1 - .72**2), 102), (t['flat'], x0 + .8 * u, y0, 190), (t['sock'], x0 + .6 * u, y0 + u * .64, 246)):
        s.line(462, y - 5, px + 5, py + (3 if y == 190 else 0), GREY, 1.2), s.text(470, y, word, at='start')
    s.text(470, 306, t['each'], at='start', bold=True)
    return s


def pieces(t, num):
    s = Sheet(700, 440)
    R, gap = 150, 22
    x0, y0 = 350, 216
    names = (t['east'], t['north'], t['west'], t['south'])
    for k, (hoop, up, down) in enumerate(PIECES):
        a, b = k * pi / 2, (k + 1) * pi / 2
        m = (a + b) / 2
        cx, cy = x0 + gap * 2**.5 * cos(m), y0 - gap * 2**.5 * sin(m)
        arc = [(cx + R * cos(a + (b - a) * i / 24), cy - R * sin(a + (b - a) * i / 24)) for i in range(25)]
        s.poly([(cx, cy), *arc], BLUE, None, opacity=.09)
        way(s, arc, ORANGE, 3.5, 13)
        s.arrow(*arc[-1], cx + 4 * cos(b), cy - 4 * sin(b), BLUE, 3, head=12), s.arrow(cx, cy, *arc[0], BLUE, 3, head=12)
        s.text(cx + (R + 22) * cos(m), cy - (R + 22) * sin(m) + 6, num(hoop, 0, True), bold=True)
        s.text(cx + .5 * R * cos(m), cy - .5 * R * sin(m) + 8, num(TOGETHER[k], 0, True), bold=True, size=22)
        for angle, value, turn in ((b, up, -1), (a, down, 1)):
            x, y = cx + .74 * R * cos(angle) + turn * 15 * cos(angle + pi / 2), cy - .74 * R * sin(angle) - turn * 15 * sin(angle + pi / 2)
            s.text(x, y + 5, num(value, 0, True), size=15)
    for k, name in enumerate(names):
        a = k * pi / 2
        s.text(x0 + (R + 62) * cos(a), y0 - (R + 40) * sin(a) + 5, name, at=('start', 'middle', 'end', 'middle')[k], size=15)
    s.text(x0, 432, t['unit'], size=15)
    return s


def bag(t, num):
    s = Sheet(700, 360)
    q = Space(185, 205, 118)
    globe(s, q)
    way(s, [q(cos(a), sin(a)) for a in CIRCLE], ORANGE, 3.5, 14, (.12, .45, .72))
    low = -.75
    s.poly([q(cos(a), sin(a), low) for a in CIRCLE], SAND, GREY, 1)
    way(s, [q(cos(a), -sin(a), low) for a in CIRCLE], BLUE, 3.5, 14, (.28, .55, .88))
    s.arrow(*q(0, 0, 1), *q(0, 0, 1.55), INK, 3.5, head=13), s.arrow(*q(0, 0, low), *q(0, 0, low - .55), INK, 3.5, head=13)
    s.text(q(0, 0, 1.4)[0] + 14, q(0, 0, 1.4)[1], 'n', at='start', bold=True), s.text(q(0, 0, low - .4)[0] + 14, q(0, 0, low - .4)[1] + 22, 'n', at='start', bold=True)
    s.text(320, 130, t['up'], at='start', size=15), s.text(320, 158, '+π', at='start', bold=True, size=20)
    s.text(320, 290, t['down'], at='start', size=15), s.text(320, 318, '−π', at='start', bold=True, size=20)
    x0, y0, R = 560, 225, 88
    s.path(f'M{x0 - R} {y0}A{R} {R} 0 0 1 {x0 + R} {y0}Z', BLUE, INK, 3, .08)
    for a in (20, 55, 90, 125, 160):
        c, d = cos(radians(a)), -sin(radians(a))
        s.arrow(x0 + R * c, y0 + R * d, x0 + (R + 42) * c, y0 + (R + 42) * d, INK, 2.5, head=10)
    for k in (-.7, -.23, .23, .7):
        s.arrow(x0 + k * R, y0, x0 + k * R, y0 + 42, INK, 2.5, head=10)
    for x in (x0 - R, x0 + R):
        s.dot(x, y0, ORANGE, 7)
    s.text(x0, 346, t['out'], size=14)
    return s


def loop(s, x, y, w, against, colour):
    m = 13
    pts = [(x + m, y + w - m), (x + w - m, y + w - m), (x + w - m, y + m), (x + m, y + m)]
    pts = pts if against else pts[::-1]
    for i in range(4):
        s.arrow(*pts[i], *pts[(i + 1) % 4], colour, 2.6, head=11)


def strips(t, num):
    s = Sheet(700, 370)
    w = 88
    for row, word in enumerate((t['plain'], t['twist'])):
        x0, y0 = 60, 48 + 178 * row
        s.text(x0, y0 - 16, word, at='start', bold=True)
        for k in range(6):
            x = x0 + k * w
            s.rect(x, y0, w, w, SAND if k < 5 else '#dbe6f1' if row else '#ffffff', GREY, 1.5, opacity=1)
            loop(s, x, y0, w, k < 5 or not row, BLUE if k < 5 else GREY)
            s.text(x + w / 2, y0 + w / 2 + 6, k % 5 + 1, bold=True)
        s.text(x0 + 5 * w, y0 - 16, t['over'] if row else t['again'], at='start', size=14)
        x = x0 + 5 * w
        s.line(x, y0 - 4, x, y0 + w + 4, ORANGE, 5)
        s.line(x, y0 + w + 8, x, y0 + w + 16, ORANGE, 2), s.text(x, y0 + w + 34, t['fails'] if row else t['fits'], size=15, bold=bool(row))
    return s


def belts(t, num):
    s = Sheet(700, 320)
    for k, (x0, word, edge) in enumerate(((180, t['plain'], t['two']), (520, t['twist'], t['one']))):
        q = Space(x0, 180, 58, az=28, el=32)
        s.text(x0, 24, word, bold=True), s.text(x0, 306, edge, size=15)

        def near(p, q=q):
            back = p[1] * cos(q.a) - p[0] * sin(q.a)
            return p[2] * sin(q.e) - back * cos(q.e)
        n, parts = 72, []
        for i in range(n):
            a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n
            quad = [band(a, -.5, k), band(b, -.5, k), band(b, .5, k), band(a, .5, k)]
            parts.append((sum(map(near, quad)) / 4, [q(*p) for p in quad], [(q(*quad[0]), q(*quad[1])), (q(*quad[3]), q(*quad[2]))], i))
        pole = [(near((0, 0, z)), q(0, 0, z), q(0, 0, z + .1)) for z in (c / 10 for c in range(-16, 26))]
        items = [(d, 0, (quad, edges, i)) for d, quad, edges, i in parts] + [(d, 1, (u, v, j)) for j, (d, u, v) in enumerate(pole)]
        for _, kind, what in sorted(items, key=lambda item: item[0]):
            if kind:
                if what[2] % 4 < 2:
                    s.line(*what[0], *what[1], INK, 2.5)
                continue
            quad, edges, i = what
            side = sum(quad[c][0] * quad[(c + 1) % 4][1] - quad[(c + 1) % 4][0] * quad[c][1] for c in range(4))
            s.poly(quad, SAND if side > 0 else '#dbe6f1', PALE, .8)
            for j, (u, v) in enumerate(edges):
                colour = ORANGE if k or j else BLUE
                s.line(*u, *v, colour, 3.5)
        # arrow heads on the edges that lie in front
        for v, turn in (((-.5, -1), (.5, 1)) if not k else ((-.5, 1), (.5, 1))):
            for a in (-1.9, -.7) if not k else (-2.1, -.6):
                u, w = q(*band(a % (2 * pi), v, k)), q(*band((a + turn * .12) % (2 * pi), v, k))
                size = hypot(w[0] - u[0], w[1] - u[1])
                c, d = (w[0] - u[0]) / size * 15, (w[1] - u[1]) / size * 15
                s.poly([(u[0] + c, u[1] + d), (u[0] - .5 * d, u[1] + .5 * c), (u[0] + .5 * d, u[1] - .5 * c)], ORANGE if k or v > 0 else BLUE)
        s.text(q(0, 0, 2.4)[0] + 10, q(0, 0, 2.4)[1] + 6, t['hole'], at='start', size=14)
    return s


def draw(lang, t, num):
    for i, make in enumerate((sewn, profiles, pieces, bag, strips, belts)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
