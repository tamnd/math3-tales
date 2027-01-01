"""The pictures of the workshop of N2 Chapter 3: the arch of a lid, the triangle and the ring that become stairs, a road in pieces, and the meadow."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import MEADOW, arch, walked

TEXT = {
    'en': dict(ruler='along the ruler: 31.4 cm', arch='over the arch: 40 cm', strings=['blue strings:', '39.1 cm'], lid='lid of 10 cm', high='18.8 cm', once='once round: 25.1 cm', long='31.4 cm', one='one way round', other='the other way round',
               cut='cut away: 72°', hole='6.25 cm', left='288° are left', pulled='pulled up', start='start', bend='bend number', metres='metres', level='level',
               pieces=['L, bend number 1', 'S, bend number 0', 'R, bend number −1'], winds=['E', 'NE', 'N', 'NW', 'W', 'SW', 'S', 'SE'],
               titles=['A lid rolls along a ruler, and the dot on its rim draws an arch', 'A paper triangle wound round a bottle makes stairs', 'A flat ring, cut open and pulled up, becomes stairs of cardboard',
                       'The road L, S, L, R and its bend numbers', 'The three pieces from which the road is made', 'Eight directions from one place on a meadow']),
    'vi': dict(ruler='dọc theo thước: 31,4 cm', arch='theo hình vòm: 40 cm', strings=['dây màu lam:', '39,1 cm'], lid='nắp rộng 10 cm', high='18,8 cm', once='một vòng quanh chai: 25,1 cm', long='31,4 cm', one='quấn chiều này', other='quấn chiều kia',
               cut='cắt bỏ 72°', hole='6,25 cm', left='còn lại 288°', pulled='kéo lên', start='xuất phát', bend='số cong', metres='mét', level='không dốc',
               pieces=['L, số cong 1', 'S, số cong 0', 'R, số cong −1'], winds=['Đ', 'ĐB', 'B', 'TB', 'T', 'TN', 'N', 'ĐN'],
               titles=['Cái nắp lăn dọc theo thước, và cái chấm trên vành vẽ ra hình vòm', 'Tam giác giấy quấn quanh chai thành cầu thang', 'Cái vành phẳng, cắt đứt rồi kéo lên, thành cầu thang bằng bìa',
                       'Con đường L, S, L, R và các số cong của nó', 'Ba mẩu làm nên con đường', 'Tám hướng đi từ một chỗ trên bãi cỏ']),
}
R, C, TILT = 4, 3, .3


def lid(t, num):
    s = Sheet(700, 330)
    p = Plane(122, 262, 145)
    s.rect(40, 262, 620, 26, SAND, GREY, 1.3, 3)
    for turned in (0, pi, 2 * pi):
        x, y = p(turned / 2, .5)
        s.ring(x, y, 72.5, 72.5, GREY, 1.8, '')
        s.line(x, y, *p(*arch(turned)), GREY, 1.2, '4 4')
    s.curve([p(*arch(k * pi / 40)) for k in range(81)], ORANGE, 4)
    marks = [p(*arch(k * pi / 2)) for k in range(5)]
    for a, b in zip(marks, marks[1:], strict=False):
        s.line(*a, *b, BLUE, 2.4, '7 4')
    for a in marks:
        s.dot(*a, INK, 6)
    s.text(350, 82, t['arch'], ORANGE, bold=True)
    for k, words in enumerate(t['strings']):
        s.text(350, 212 + 20 * k, words, BLUE, size=15)
    s.text(350, 281, t['ruler'], size=15)
    s.text(122, 100, t['lid'], size=15)
    return s


def bottle(s, x0, y0, u, high, hand=1, tilt=TILT):
    """A bottle of radius 4; returns the function that puts a place (angle, distance, height) on the page. hand = -1 is the mirror image."""
    half, top = R * u, y0 - high * u
    s.rect(x0 - half, top, 2 * half, y0 - top, SAND)
    foot = [(x0 - half * cos(k * pi / 30), y0 + half * tilt * sin(k * pi / 30)) for k in range(31)]
    s.poly(foot, SAND, SAND, 1, closed=True)
    s.curve(foot, GREY, 1.3)
    for side in (-1, 1):
        s.line(x0 + side * half, top, x0 + side * half, y0, GREY, 1.3)
        s.curve([(x0 + side * half, top), (x0 + side * half * .9, top - 14), (x0 + side * 12, top - 26), (x0 + side * 12, top - 52)], GREY, 1.3)
    s.ring(x0, top - 52, 12, 4, GREY, 1.3, '')
    return lambda a, far, z: (x0 + hand * u * far * cos(a), y0 - u * z - tilt * u * far * sin(a))


def triangle(t, num):
    s = Sheet(700, 360)
    u = 9.2
    p = Plane(40, 300, u)
    s.poly([p(0, 0), p(8 * pi, 0), p(8 * pi, 6 * pi)], PALE, GREY, 1.3, closed=True)
    s.line(*p(0, 0), *p(8 * pi, 6 * pi), ORANGE, 4)
    s.curve([p(8 * pi - 1.3, 0), p(8 * pi - 1.3, 1.3), p(8 * pi, 1.3)], GREY, 1.3)
    s.text(p(4 * pi, 0)[0], 326, t['once'], size=15)
    s.text(p(8 * pi, 0)[0] + 8, p(0, 3 * pi)[1], t['high'], at='start', size=15)
    s.text(p(4 * pi, 0)[0] - 10, p(0, 3 * pi)[1] - 20, t['long'], ORANGE, at='end', bold=True)
    for x0, hand, name in ((430, 1, t['one']), (600, -1, t['other'])):
        q = bottle(s, x0, 300, u, 6 * pi + 2, hand)
        place = lambda a, q=q: q(a - pi / 2, R, C * a)
        for lo, hi, colour, width, dash in ((20, 60, GREY, 2, 1), (0, 20, ORANGE, 4, 0), (60, 80, ORANGE, 4, 0)):
            dots = [place(k * pi / 40) for k in range(lo, hi + 1)]
            if dash:
                for j in range(0, len(dots) - 2, 4):
                    s.curve(dots[j:j + 3], colour, width)
            else:
                s.curve(dots, colour, width)
        s.text(x0, 342, name, size=15)
    return s


def ring(t, num):
    s = Sheet(700, 400)
    u = 17
    p = Plane(175, 180, u)
    part = .8 * 2 * pi
    at = lambda a, far: p(far * cos(a + .2 * pi - pi / 2), far * sin(a + .2 * pi - pi / 2))
    edge = lambda far, lo, hi: [at(lo + (hi - lo) * k / 60, far) for k in range(61)]
    s.poly(edge(6.25, 0, part) + edge(7.25, 0, part)[::-1], PALE, GREY, 1.3, closed=True)
    for far in (6.25, 7.25):
        line = edge(far, part, 2 * pi)
        for j in range(0, 60, 6):
            s.curve(line[j:j + 4], GREY, 1.3)
    s.curve(edge(6.25, 0, part), ORANGE, 4)
    s.line(*p(0, 0), *at(part * .6, 6.25), GREY, 1.2, '5 4')
    s.dot(*p(0, 0), GREY, 4)
    x, y = at(part * .6, 3.1)
    s.text(x + 10, y - 2, t['hole'], at='start', size=15)
    s.text(175, 182 + 5.2 * u, t['cut'], size=15)
    s.text(175, 345, t['left'], bold=True)
    v, tilt = 12.5, .5
    x0, y0 = 500, 325
    half, high = R * v, 6 * pi + .8
    q = lambda a, far, z: (x0 + v * far * cos(a), y0 - v * z - tilt * v * far * sin(a))
    strip = lambda lo, hi: [q(k * pi / 40 - pi / 2, R, C * k * pi / 40) for k in range(lo, hi + 1)] + [q(k * pi / 40 - pi / 2, R + 1, C * k * pi / 40) for k in range(hi, lo - 1, -1)]
    s.poly(strip(20, 60), PALE, GREY, 1.3, closed=True)
    bottle(s, x0, y0, v, high, tilt=tilt)
    for far in (R, R + 1):  # the part behind the bottle
        hidden = [a for a in (q(k * pi / 160 - pi / 2, far, C * k * pi / 160) for k in range(80, 241)) if abs(a[0] - x0) <= half]
        for j in range(0, len(hidden) - 4, 8):
            s.curve(hidden[j:j + 5], ORANGE if far == R else GREY, 2 if far == R else 1.3)
    for lo, hi in ((0, 20), (60, 80)):
        s.poly(strip(lo, hi), PALE, GREY, 1.3, closed=True)
        s.curve([q(k * pi / 40 - pi / 2, R, C * k * pi / 40) for k in range(lo, hi + 1)], ORANGE, 4)
    base, top = q(-pi / 2, R + 1, 0), q(-pi / 2, R + 1, 6 * pi)
    x = x0 + half + 36
    s.arrow(x, base[1], x, top[1], BLUE, 2.2)
    s.text(x + 10, (base[1] + top[1]) / 2, t['high'], BLUE, 'start', 15)
    s.text(x0, 385, t['pulled'], bold=True)
    return s


def grid(s, p, x0, x1, y0, y1):
    for x in range(x0, x1 + 1):
        s.line(*p(x, y0), *p(x, y1), SAND, 1)
    for y in range(y0, y1 + 1):
        s.line(*p(x0, y), *p(x1, y), SAND, 1)


def road(t, num):
    s = Sheet(700, 395)
    p = Plane(190, 350, 64)
    grid(s, p, -2, 2, 0, 5)
    names = 'LSLR'
    colours = {'L': ORANGE, 'S': INK, 'R': BLUE}
    for n, name in enumerate(names):
        places = walked(names[:n + 1])[0][-41:]
        s.curve([p(*a) for a in places], colours[name], 5)
        x, y = p(*places[20])
        s.text(x + (22 if n < 2 else 20 if n == 2 else -20), y + (16 if n == 0 else 5 if n == 1 else -8 if n == 2 else 18), name, size=18, bold=True)
    for n in range(1, 5):
        s.dot(*p(*walked(names[:n])[0][-1]), INK, 6)
    s.dot(*p(0, 0), INK, 7)
    s.text(p(0, 0)[0] - 12, p(0, 0)[1] + 24, t['start'], size=15)
    end = p(-1, 2 + pi / 2 + 1)
    s.arrow(end[0], end[1], end[0], end[1] - 34, INK, 2.5)
    c = Plane(400, 200, 42, 70)
    s.arrow(*c(0, 0), *c(6.75, 0), GREY, 1.4)
    s.arrow(*c(0, -1.5), *c(0, 1.7), GREY, 1.4)
    for v in (-1, 0, 1):
        s.text(c(0, v)[0] - 8, c(0, v)[1] + 5, num(v, 0), at='end', size=15)
    for n, (name, v) in enumerate(zip(names, (1, 0, 1, -1), strict=True)):
        a, b = n * pi / 2, (n + 1) * pi / 2
        s.line(*c(a, v), *c(b, v), colours[name], 5)
        if n:
            s.line(*c(a, -1.2), *c(a, 1.2), GREY, 1, '3 4')
        s.text(c((a + b) / 2, 0)[0], c(0, v)[1] - 12, name, size=18, bold=True)
    for n in range(1, 5):
        s.text(c(n * pi / 2, 0)[0] + (16 if n < 4 else 0), c(0, 0)[1] + 20, num(n * pi / 2, 2), size=13)
    s.text(c(6.3, 0)[0], c(0, 0)[1] + 42, t['metres'], size=15)
    s.text(c(0, 0)[0], c(0, 1.7)[1] - 12, t['bend'], size=15)
    return s


def pieces(t, num):
    s = Sheet(700, 330)
    p = Plane(260, 165, 105)
    grid(s, p, -1, 2, -1, 1)
    for name, colour, words, place in zip('LSR', (ORANGE, INK, BLUE), t['pieces'], ((1, 1), (pi / 2, 0), (1, -1)), strict=True):
        path = [p(*a) for a in walked(name)[0]]
        s.curve(path, colour, 6)
        x, y = p(*place)
        dx, dy = {'L': (0, -32), 'S': (32, 0), 'R': (0, 32)}[name]
        s.arrow(x, y, x + dx, y + dy, colour, 2.6)
        s.text(x + (18 if name != 'S' else 42), y + 5, words, colour, 'start', bold=True)
    s.line(*p(1, -.07), *p(1, .07), INK, 2)
    for v, digits in ((1, 0), (pi / 2, 2)):
        s.text(p(v, 0)[0], p(0, 0)[1] + 27, num(v, digits), size=15)
    s.arrow(*p(-.42, 0), *p(0, 0), INK, 3)
    s.dot(*p(0, 0), INK, 8)
    s.text(p(-.5, 0)[0], p(0, 0)[1] + 32, t['start'], size=15)
    return s


def meadow(t, num):
    s = Sheet(700, 400)
    x0, y0, far = 350, 200, 120
    size = hypot(*MEADOW)
    for k in range(-3, 4):
        # the lines of equal height stand square to the steepest direction
        mx, my = x0 + 44 * k * MEADOW[0] / size, y0 - 44 * k * MEADOW[1] / size
        dx, dy = MEADOW[1] / size, MEADOW[0] / size
        s.line(mx - 150 * dx, my - 150 * dy, mx + 150 * dx, my + 150 * dy, '#d8c6a3', 5)
        if k == 3:
            s.text(mx + 150 * dx + 12, my + 150 * dy + 10, t['level'], '#7a6232', 'start', 15, True)
    for k, name in enumerate(t['winds']):
        a = k * pi / 4
        gain = round(MEADOW[0] * cos(a) + MEADOW[1] * sin(a))
        colour = ORANGE if gain > 0 else BLUE
        s.arrow(x0 + 12 * cos(a), y0 - 12 * sin(a), x0 + far * cos(a), y0 - far * sin(a), colour, 3, '' if gain > 0 else '8 5')
        words = f'{name}: ' + ('+' if gain > 0 else '') + num(gain, 0)
        side = 'middle' if k in (2, 6) else 'start' if k in (0, 1, 7) else 'end'
        x, y = x0 + (far + 14) * cos(a), y0 - (far + (20 if k in (2, 6) else 14)) * sin(a) + 5
        s.rect(x - {'start': 4, 'middle': 32, 'end': 66}[side], y - 17, 70 if side != 'middle' else 64, 23, '#ffffff', 'none', 0)
        s.text(x, y, words, colour, side, 17, True)
    s.dot(x0, y0, INK, 8)
    return s


PICTURES = [lid, triangle, ring, road, pieces, meadow]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
