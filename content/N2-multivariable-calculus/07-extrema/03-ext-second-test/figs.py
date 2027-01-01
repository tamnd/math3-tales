"""The six pictures of N2 7.3, from the map of the hut and from the meadow behind it."""
import runpy
from math import cos, hypot, pi, sin
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PLACES, g, h

land = runpy.run_path(str(Path(__file__).parent.with_name('01-ext-critical') / 'land.py'))
Space, tone = land['Space'], land['tone']
TEXT = {
    'en': dict(
        hut='hut', x='km east', y='km north', which='Which wood belongs on which pole?', places=['(1, 1)', '(−1, −1)', '(1, −1)'], all=['all ways down', 'all ways up', 'two up, two down'],
        loss='height against the summit (m)', r='distance from the summit (km)', square='only the square', best='highest possible', least='lowest possible', gx='100 m east', gy='100 m north', top='(0, 0)', low='(1, 1)',
        map='the map', space='from the south', wa='to the northeast', wb='to the southeast', we='to the east', way='distance from (0, 0)', q0='Bends a, b, c at a level place', q1='D = ac − b²', neg='D < 0', pos='D > 0', zero='D = 0',
        saddle='saddle', bowl='a > 0: bowl', cap='a < 0: cap', silent='no answer', s1='no top, no hollow', s2='hollow', s3='top', s4='look again',
        titles=['The map with four poles, and three wooden shapes beside it', 'The ground around a summit, a hollow and a pass, in space and as maps', 'The square pulls the height down. What the cubes add stays inside a band and wins only at 3 kilometres',
                'The meadow behind the hut: contour map and space picture, with two level places', 'Three walks over the place (0, 0) of the meadow', 'A chart: from three bends to one number, and from its sign to the shape']),
    'vi': dict(
        hut='nhà gỗ', x='km về đông', y='km về bắc', which='Miếng gỗ nào gắn lên cọc nào?', places=['(1; 1)', '(−1; −1)', '(1; −1)'], all=['hướng nào cũng xuống', 'hướng nào cũng lên', 'hai lên, hai xuống'],
        loss='độ cao so với đỉnh (m)', r='khoảng cách đến đỉnh (km)', square='chỉ kể bình phương', best='cao nhất có thể', least='thấp nhất có thể', gx='100 m về đông', gy='100 m về bắc', top='(0; 0)', low='(1; 1)',
        map='bản đồ', space='nhìn từ phía nam', wa='về phía đông bắc', wb='về phía đông nam', we='về phía đông', way='khoảng cách đến (0; 0)', q0='Các độ cong a, b, c ở chỗ ván nằm ngang', q1='D = ac − b²', neg='D < 0', pos='D > 0', zero='D = 0',
        saddle='cái yên', bowl='a > 0: cái bát', cap='a < 0: cái mũ', silent='chưa trả lời', s1='không đỉnh, không trũng', s2='chỗ trũng', s3='đỉnh', s4='phải xem thêm',
        titles=['Bản đồ có bốn cây cọc, bên cạnh là ba miếng gỗ', 'Mặt đất quanh một đỉnh, một chỗ trũng và một cái đèo, trong không gian và trên bản đồ', 'Bình phương kéo độ cao xuống. Phần lập phương chỉ nằm trong một dải, và chỉ thắng khi cách đỉnh 3 kilômét',
                'Đồng cỏ sau nhà gỗ: bản đồ đường mức và hình trong không gian, có hai chỗ nằm ngang', 'Ba lần đi qua điểm (0; 0) của đồng cỏ', 'Sơ đồ: từ ba độ cong đến một con số, rồi từ dấu của nó đến hình dạng']),
}


def dish(s, f, cx, cy, unit, up, low, high, size=1, turn=-28, tilt=30, n=18, rings=6):
    """The ground over a disc, in patches along circles and spokes."""
    sp = Space(cx, cy, unit, up, turn, tilt)
    todo = []
    for i in range(rings):
        for j in range(2 * n):
            r, u = [size * (i + k) / rings for k in (0, 1)], [pi * (j + k) / n for k in (0, 1)]
            m = ((r[0] + r[1]) / 2, (u[0] + u[1]) / 2)
            todo.append((-sp.depth(m[0] * cos(m[1]), m[0] * sin(m[1])), m, [(r[0], u[0]), (r[1], u[0]), (r[1], u[1]), (r[0], u[1])]))
    for _, (r, u), ring in sorted(todo):
        s.poly([sp(a * cos(b), a * sin(b), f(a * cos(b), a * sin(b))) for a, b in ring], tone((f(r * cos(u), r * sin(u)) - low) / (high - low)), '#9a958a', .6)
    return sp


def disc(s, f, cx, cy, radius, size, levels, zero):
    """A round map with contour lines: orange above the height zero and blue below it."""
    for level in levels:
        for chain in land['contour'](f, level + 1e-9, (-size, size, -size, size), 80):
            piece = []
            for q in [*chain[::2], chain[-1], None]:
                if q and hypot(*q) <= size:
                    piece.append((cx + q[0] * radius / size, cy - q[1] * radius / size))
                elif piece:
                    if len(piece) > 1:
                        s.curve(piece, INK if level == zero else ORANGE if level > zero else BLUE, 1.8)
                    piece = []
    s.ring(cx, cy, radius, colour=GREY, dash='')
    s.dot(cx, cy, INK, 4)


SHAPES = [lambda x, y: x * x - y * y, lambda x, y: -x * x - y * y, lambda x, y: x * x + y * y]


def poles(t, num, lang):
    s = Sheet(700, 370)
    q = Sheet().plane(190, 180, 66, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
    for i in range(-2, 3):
        s.line(*q(i, -2), *q(i, 2), PALE, 1)
        s.line(*q(-2, i), *q(2, i), PALE, 1)
        s.text(q(i, 0)[0], q(0, -2)[1] + 20, num(i), GREY, size=14)
        s.text(q(-2, 0)[0] - 10, q(0, i)[1] + 5, num(i), GREY, at='end', size=14)
    s.rect(*q(-2, 2), 264, 264, stroke=GREY)
    s.text(190, q(0, -2)[1] + 42, t['x'], size=15)
    s.text(36, 34, t['y'], at='start', size=15)
    s.rect(*(c - 5 for c in q(0, 0)), 10, 10, INK)
    s.text(q(0, 0)[0], q(0, 0)[1] + 24, t['hut'], size=14)
    for x, y in PLACES:
        a, b = q(x, y)
        s.line(a, b, a, b - 34, INK, 5)
        s.text(a + 12, b - 20, '?', at='start', bold=True)
    s.text(525, 56, t['which'], bold=True)
    for k, f in enumerate(SHAPES):
        cx = 420 + 105 * k
        s.line(cx, 150, cx, 290, '#8a6d46', 9)
        dish(s, f, cx, (150, 140, 160)[k], 44, 26, -1.2, 1.2)
    s.save('01', lang, t['titles'][0])


def near(x, y):
    return lambda u, v: h(x + u, y + v) - h(x, y)


def shapes(t, num, lang):
    s = Sheet(700, 440)
    for k, (x, y) in enumerate(PLACES[:3]):
        cx, f = 120 + 230 * k, near(x, y)
        s.text(cx, 30, t['places'][k], bold=True)
        sp = dish(s, f, cx, (110, 170, 142)[k], 160, .8, -75, 75, size=.5)
        s.dot(*sp(0, 0, 0), INK, 4)
        disc(s, f, cx, 322, 72, .5, [-60, -40, -20, -7, 0, 7, 20, 40, 60] if k == 2 else [-60, -40, -20, -7, 7, 20, 40, 60], 0)
        for a, b in ((.36, 0), (-.36, 0), (0, .36), (0, -.36)):
            up = f(a, b) > 0
            s.text(cx + a * 144, 322 - b * 144 + 6, '+' if up else '−', INK, size=18, bold=True)
        s.text(cx, 426, t['all'][k], size=15)
    s.save('02', lang, t['titles'][1])


def band(t, num, lang):
    s = Sheet(700, 380)
    x0, y0, u, v = 100, 60, 150, 260 / 5400

    def q(r, z):
        return x0 + u * r, y0 - v * z
    for z in range(0, -5401, -900):
        s.line(*q(0, z), *q(3, z), PALE if z else GREY, 1)
        s.text(x0 - 10, q(0, z)[1] + 5, num(z), GREY, at='end', size=14)
    for r in range(4):
        s.line(*q(r, 0), *q(r, -5400), PALE, 1)
        s.text(q(r, 0)[0], q(0, -5400)[1] + 22, num(r), GREY, size=14)
    rs = [i / 30 for i in range(91)]
    up, down = [q(r, -300 * r * r + 100 * r ** 3) for r in rs], [q(r, -300 * r * r - 100 * r ** 3) for r in rs]
    s.poly(up + down[::-1], BLUE, opacity=.14)
    s.curve(up, BLUE, 2.5)
    s.curve(down, BLUE, 2.5)
    s.curve([q(r, -300 * r * r) for r in rs], ORANGE, 3)
    s.dot(*q(3, 0), INK, 6)
    s.text(q(3, 0)[0] + 14, q(3, 0)[1] + 6, '(1; −2)' if lang == 'vi' else '(1, −2)', at='start', bold=True)
    for z, key in ((-900, 'best'), (-2700, 'square'), (-5200, 'least')):
        s.text(566, q(0, z)[1] - (0 if z > -2000 else -5), t[key], at='start', size=14)
    s.text(36, 30, t['loss'], at='start', size=15)
    s.text(q(1.5, 0)[0], 362, t['r'], size=15)
    s.save('03', lang, t['titles'][2])


def meadow(t, num, lang):
    s = Sheet(700, 360)
    s.text(170, 26, t['map'], bold=True)
    s.text(520, 26, t['space'], bold=True)
    q = Sheet().plane(125, 230, 78, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
    for i in range(-1, 3):
        s.line(*q(i, -1), *q(i, 2), PALE, 1)
        s.line(*q(-1, i), *q(2, i), PALE, 1)
        s.text(q(i, 0)[0], q(0, -1)[1] + 20, num(i), GREY, size=14)
        s.text(q(-1, 0)[0] - 8, q(0, i)[1] + 5, num(i), GREY, at='end', size=14)
    box = (-1, 2, -1, 2)
    for level in (-4, -3, -2, -1, -.5, 0, .5, 1, 2, 4, 6):
        for chain in land['contour'](g, level + 1e-9, box, 120):
            s.curve([q(*c) for c in [*chain[::2], chain[-1]]], INK if level == 0 else ORANGE if level > 0 else BLUE, 1.8)
    s.rect(*q(-1, 2), 234, 234, stroke=GREY)
    s.text(q(.5, 0)[0], q(0, -1)[1] + 42, t['gx'], size=15)
    s.text(24, 58, t['gy'], at='start', size=15)
    sp = Space(495, 232, 74, 13, 24, 32)
    sp.surface(s, lambda x, y: max(g(x, y), -6), (-1, 1.8, -1, 1.8), 18, -5, 5)
    for a, b, key, dy in ((0, 0, 'top', -14), (1, 1, 'low', -12)):
        for c, d in (q(a, b), sp(a, b, g(a, b))):
            s.dot(c, d, INK, 5)
            s.rect(c - 25, d + dy - 14, 50, 19, '#fff', r=4, opacity=.85)
            s.text(c, d + dy + 1, t[key], bold=True, size=15)
    s.save('04', lang, t['titles'][3])


def walks(t, num, lang):
    s = Sheet(700, 300)
    for k, (key, f, colour) in enumerate((('we', lambda w: w ** 3, GREY), ('wa', lambda w: 2 * w ** 3 - 3 * w * w, BLUE), ('wb', lambda w: 3 * w * w, ORANGE))):
        cx, step = 125 + 225 * k, 1 if k == 0 else .5 ** .5
        q = Sheet().plane(cx, 165, 110, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
        s.text(cx, 30, t[key], bold=True)
        s.line(*q(-.8, 0), *q(.8, 0), GREY, 1.5)
        s.line(*q(0, -.95), *q(0, .95), GREY, 1.5)
        for x in (-.5, .5):
            s.line(q(x, 0)[0], 161, q(x, 0)[0], 169, GREY, 1.5)
            s.text(q(x, 0)[0], 165 + (-10 if k == 1 or (k == 0 and x < 0) else 22), num(x), GREY, size=14)
        pts = [(w / 40, f(w / 40 * step)) for w in range(-32, 33)]
        s.curve([q(x, z) for x, z in pts if abs(z) <= .95], colour if k else INK, 3.5)
        s.dot(*q(0, 0), INK, 5)
    s.text(350, 288, t['way'] + ' (100 m)', size=15)
    s.save('05', lang, t['titles'][4])


def chart(t, num, lang):
    s = Sheet(700, 300)
    s.rect(180, 14, 340, 62, SAND, INK, r=9)
    s.text(350, 39, t['q0'], size=15)
    s.text(350, 64, t['q1'], bold=True)
    spots = [(20, 'neg', 'saddle', 's1'), (192, 'pos', 'bowl', 's2'), (364, 'pos', 'cap', 's3'), (536, 'zero', 'silent', 's4')]
    for x, key, name, line in spots:
        s.arrow(350 + (x - 278) * .35, 80, x + 72, 128, INK, 2)
        s.rect(x - 8, 132, 160, 30, '#fff')
        s.text(x + 72, 153, t[key], bold=True)
        s.rect(x - 8, 176, 160, 74, SAND, INK, r=9)
        s.text(x + 72, 207, t[name], bold=True)
        s.text(x + 72, 232, t[line], size=14)
    s.save('06', lang, t['titles'][5])


def draw(lang, t, num):
    poles(t, num, lang)
    shapes(t, num, lang)
    band(t, num, lang)
    meadow(t, num, lang)
    walks(t, num, lang)
    chart(t, num, lang)


both(draw, TEXT)
