"""The six pictures of tale 4.3: a board on a slope, the wedge in three glasses, the gap as a corner, and the tip of a tent."""
import os
import sys
from math import cos, pi, sin, sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mountain import LIGHT, SNOW, STONE, Map, Space, compass, mix
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import bad, good, ground

WOODY = '#c99b62'
TEXT = {
    'en': dict(
        N='N', E='E', map='the map, one unit is 10 m', snow='snow', board='board', glass=['naked eye', '10 times', '100 times'], wrong='wrong board', right='right board',
        names=['board: 2', 'h · 1', '2 · k', 'gap h · k'], side='2', up='1', h='h', k='k', far='distance from the stake, in units of 10 m', ratio='gap divided by distance',
        most='at most the distance', level='level board', tilted='tilted board', gap='gap', dist='distance', west='W', east='E',
        road=[('Two slopes', 'name the candidate'), ('Lay it down', 'at the foot of the stake'), ('Measure the gap', 'after some step'), ('Divide', 'by the distance'), ('To 0, on all ways?', 'then the board fits')],
        titles=['A curved slope in space with a flat board at the stake S. Beside it a map with curved lines of equal height and the straight lines of the board, which touch at S',
                'Three round glasses. In each the wrong board makes the same angle with the snow. The right board comes together with the snow',
                'A rectangle with the sides 2 and 1, two strips of the areas h and 2k, and a small corner hk',
                'Four lines for 24 directions that go to 0 with the distance, and a line for the wrong board that goes to 0.707',
                'The tip of a tent in two cuts: with a level board and with a board that is tilted to the east',
                'Five steps: two slopes, lay it down, measure the gap, divide, to 0 on all ways']),
    'vi': dict(
        N='bắc', E='đông', map='bản đồ, mỗi đơn vị 10 m', snow='tuyết', board='ván', glass=['mắt thường', '10 lần', '100 lần'], wrong='ván sai', right='ván đúng',
        names=['ván: 2', 'h · 1', '2 · k', 'khe h · k'], side='2', up='1', h='h', k='k', far='khoảng cách đến cọc, mỗi đơn vị 10 m', ratio='khe hở chia cho khoảng cách',
        most='không quá khoảng cách', level='ván nằm ngang', tilted='ván nghiêng', gap='khe hở', dist='khoảng cách', west='tây', east='đông',
        road=[('Hai độ dốc', 'cho biết thử tấm nào'), ('Kê ván', 'sát chân cọc'), ('Đo khe hở', 'sau một bước'), ('Chia', 'cho khoảng cách'), ('Mọi lối về 0?', 'vậy là ván vừa khít')],
        titles=['Một sườn dốc cong trong không gian, có tấm ván phẳng ở cọc S. Bên cạnh là bản đồ với các đường mức cong của tuyết và các đường thẳng của ván, tiếp xúc nhau tại S',
                'Ba kính tròn. Trong kính nào tấm ván sai cũng làm với tuyết cùng một góc. Tấm ván đúng nhập vào mặt tuyết',
                'Hình chữ nhật có cạnh 2 và 1, hai dải có diện tích h và 2k, và một góc nhỏ hk',
                'Bốn đường cho 24 hướng cùng tiến về 0 theo khoảng cách, và một đường cho tấm ván sai tiến về 0,707',
                'Chóp lều trong hai nhát cắt: với tấm ván nằm ngang và với tấm ván nghiêng về đông',
                'Năm bước: hai độ dốc, kê ván, đo khe hở, chia, về 0 trên mọi lối']),
}


def snow(x, y):
    return x * y


def wood(x, y):
    return good(x - 2, y - 1)


def one(s, t, num):
    q = Space(s, 168, 190, 92, 34, -32, 36)
    q.x0, q.y0 = 168 - q.at(2, 1)[0] + 168, 190 - q.at(2, 1, 2)[1] + 190
    n, half = 20, .7
    line = [i / 10 for i in range(n + 1)]
    cells = []
    for i in range(n):
        for j in range(n):
            x, y = 1 + line[i], line[j]
            four = [(x, y), (x + .1, y), (x + .1, y + .1), (x, y + .1)]
            layers = [('snow', [(a, b, snow(a, b)) for a, b in four])]
            if max(abs(a - 2) for a, _ in four) < half + .01 and max(abs(b - 1) for _, b in four) < half + .01:
                layers.append(('wood', [(a, b, wood(a, b)) for a, b in four]))
                layers.sort(key=lambda g: sum(c[2] for c in g[1]))
            cells.append((-q.near(x, y), layers))
    for _, layers in sorted(cells, key=lambda c: c[0]):
        for kind, four in layers:
            z = four[0][2]
            tone = mix('#c9d9e6', '#f8f3ea', min(1, z / 5)) if kind == 'snow' else WOODY
            at = ' '.join(f'{a:.1f},{b:.1f}' for a, b in (q.at(*c) for c in four))
            s.add(f'<polygon points="{at}" fill="{tone}" stroke="{"#fff" if kind == "snow" else tone}" stroke-width=".6"/>')
    q.wall(snow, ((1, 0), (3, 0)), -1.2)
    q.wall(snow, ((3, 0), (3, 2)), -1.2, '#c5cace')
    edge = [(1.3, .3), (2.7, .3), (2.7, 1.7), (1.3, 1.7), (1.3, .3)]
    for (a, b), (c, d) in zip(edge, edge[1:], strict=False):
        s.line(*q.at(a, b, wood(a, b)), *q.at(c, d, wood(c, d)), '#7a5a30', 1.3, '5 4')
    top = q.at(2, 1, 2)
    s.line(*top, top[0], top[1] - 60, '#6b4a2b', 4)
    s.dot(*top, '#b3261e', 5)
    s.text(top[0] + 14, top[1] - 48, 'S', bold=True)
    s.text(*q.at(2.5, 1.9, 6.3), t['snow'], size=15)
    a = q.at(1.5, 1.55, wood(1.5, 1.55))
    s.text(a[0] - 44, a[1] - 34, t['board'], size=15)
    s.line(a[0] - 34, a[1] - 28, a[0], a[1], GREY, 1.5)
    m = Map(s, 528 - 260, 300, 130, (1, 3), (0, 2))
    a, b = m.at(1.3, 1.7)
    s.rect(a, b, 1.4 * 130, 1.4 * 130, '#f0dfc6', WOODY, 1.5)
    m.contours(snow, [.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 5], width=1.5)
    for c in (1, 1.5, 2, 2.5, 3):
        # the line 2 + h + 2k = c inside the board
        ends = [(h, (c - 2 - h) / 2) for h in [-.7 + i * .01 for i in range(141)] if abs((c - 2 - h) / 2) <= .7]
        m.line((2 + ends[0][0], 1 + ends[0][1]), (2 + ends[-1][0], 1 + ends[-1][1]), BLUE, 3 if c == 2 else 1.6)
    m.dot(2, 1, '#b3261e', 6)
    m.text(2, 1, 'S', 12, -10, bold=True)
    for z, x in ((1, 2.82), (2, 2.82), (3, 2.82), (4, 2.82)):
        a, b = m.at(x, z / x)
        s.rect(a - 9, b - 10, 18, 20, SNOW, r=3)
        s.text(a, b + 5, num(z), GREY, size=14)
    m.numbers([1, 2, 3], [0, 1, 2], num)
    s.text(528, 348, t['map'], GREY, size=14)
    compass(s, 326, 60, t, 14)


def two(s, t, num):
    for i, w in enumerate((1, .1, .01)):
        x, y = 120 + 230 * i, 130
        s.ring(x, y, 104, 104, INK, 3, '')

        def at(u, z):
            return x + 86 * u, y - 24 * z
        ends = [u / 20 for u in range(-20, 21)]
        wedge = [at(0, 0), at(1, 3 + w), at(1, 2)]
        s.poly(wedge, ORANGE, opacity=.18)
        s.line(*at(-1, -2), *at(1, 2), ORANGE, 3)
        s.line(*at(-1, -3), *at(1, 3), BLUE, 5 if i else 3)
        s.curve([at(u, 3 * u + w * u * u) for u in ends], INK, 2)
        s.dot(x, y, '#b3261e', 5)
        s.text(x, 262, t['glass'][i], bold=True)
    for a, colour, key in ((70, INK, 'snow'), (250, ORANGE, 'wrong'), (480, BLUE, 'right')):
        s.line(a, 290, a + 34, 290, colour, 4)
        s.text(a + 42, 295, t[key], at='start', size=15)


def three(s, t, num):
    x, y, u, h, k = 170, 240, 130, .6, .4
    s.rect(x, y - u, 2 * u, u, LIGHT, INK, 1.5)
    s.rect(x + 2 * u, y - u, h * u, u, '#b9d2e8', INK, 1.5)
    s.rect(x, y - u - k * u, 2 * u, k * u, '#b9d2e8', INK, 1.5)
    s.rect(x + 2 * u, y - u - k * u, h * u, k * u, '#f3b27d', INK, 1.5)
    s.text(x + u, y - u / 2 + 6, '2 · 1 = 2')
    s.text(x + (2 + h / 2) * u, y - u / 2 + 6, t['names'][1])
    s.text(x + u, y - u - k * u / 2 + 6, t['names'][2])
    s.text(x + (2 + h) * u + 16, y - u - k * u / 2 + 6, t['names'][3], at='start', bold=True)
    s.size(x, y + 14, x + 2 * u, y + 14)
    s.text(x + u, y + 36, num(2))
    s.size(x + 2 * u, y + 14, x + (2 + h) * u, y + 14)
    s.text(x + (2 + h / 2) * u, y + 36, 'h')
    s.size(x - 14, y, x - 14, y - u)
    s.text(x - 30, y - u / 2 + 6, num(1))
    s.size(x - 14, y - u, x - 14, y - (1 + k) * u)
    s.text(x - 30, y - (1 + k / 2) * u + 6, 'k')


def four(s, t, num):
    x0, y0, a, b = 90, 290, 430, 200

    def at(d, r):
        return x0 + a * d, y0 - b * r
    s.poly([at(0, 0), at(1, 1), at(1, 0)], BLUE, opacity=.1)
    for r in (0, .5, 1):
        s.line(*at(0, r), *at(1, r), '#e3e7ea', 1)
        s.text(x0 - 10, at(0, r)[1] + 5, num(r), GREY, at='end', size=14)
    for d in (0, .5, 1):
        s.text(at(d, 0)[0], y0 + 20, num(d), GREY, size=14)
    for i in range(24):
        c, e = cos(pi * i / 12), sin(pi * i / 12)
        s.line(*at(0, 0), *at(1, abs(ground(c, e) - good(c, e))), BLUE, 2)
    way = [i / 20 for i in range(1, 21)]
    s.curve([at(d, abs(ground(d / sqrt(2), d / sqrt(2)) - bad(d / sqrt(2), d / sqrt(2))) / d) for d in way], ORANGE, 3)
    s.dot(*at(0, sqrt(.5)), '#fff', 5)
    s.ring(*at(0, sqrt(.5)), 5, 5, ORANGE, 2, '')
    s.text(x0 - 10, at(0, sqrt(.5))[1] + 5, num(.707, 3), INK, at='end', size=14)
    s.line(*at(0, 0), *at(1, 0), GREY, 1.5)
    s.line(*at(0, 0), *at(0, 1.2), GREY, 1.5)
    s.text(at(1, 0)[0] + 12, at(0, 1.17)[1], t['wrong'], at='start', bold=True)
    s.text(at(1, 0)[0] + 12, at(0, .43)[1], t['right'], at='start', bold=True)
    s.text(at(1, 0)[0] + 12, at(0, .9)[1], t['most'], at='start', size=14)
    s.text(x0 - 60, 34, t['ratio'], at='start', size=15)
    s.text(at(.5, 0)[0], y0 + 44, t['far'], size=15)


def five(s, t, num):
    for i, a in enumerate((0, .35)):
        x, y, u = 180 + 340 * i, 92, 130
        s.poly([(x, y), (x + u, y + u), (x - u, y + u)], STONE)
        s.line(x - u, y + u, x, y, INK, 3)
        s.line(x, y, x + u, y + u, INK, 3)
        s.line(x - u, y - a * u, x + u, y + a * u, WOODY, 6)
        for side in (-1, 1):
            v = side * .8 * u
            s.line(x + v, y + a * v + 5, x + v, y + .8 * u - 3, ORANGE, 2, '4 4')
            r = 1 + a if side < 0 else 1 - a
            s.text(x + v + side * 8, y + (a * v + .8 * u) / 2 + (18 if side > 0 and a else 6), num(r), at='start' if side > 0 else 'end', bold=True)
        s.dot(x, y, '#b3261e', 6)
        s.text(x, y - 16 - 0 * a, 'T', bold=True)
        s.text(x, 250, t['tilted' if a else 'level'], bold=True)
        s.text(x - u, 244, t['west'], GREY, size=14)
        s.text(x + u, 244, t['east'], GREY, size=14)
    s.text(350, 284, t['ratio'], size=15)


def draw(lang, t, num):
    for name, size, picture in (('01', 374, one), ('02', 312, two), ('03', 290, three), ('04', 350, four), ('05', 300, five)):
        s = Sheet(700, size)
        picture(s, t, num)
        s.save(name, lang, t['titles'][int(name) - 1])
    s = Sheet(700, 220)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


assert SAND and LIGHT
both(draw, TEXT)
