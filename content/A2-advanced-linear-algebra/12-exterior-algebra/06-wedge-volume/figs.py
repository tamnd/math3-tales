"""The six pictures of A2 12.6, drawn from the missing edges, the rods and the Gram determinant in sums.py."""
from math import cos, radians, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import WRONG, U, V, arrow, dot, gram, label, rest, sign

COPPER, GREEN, RED = '#d98a5b', '#398d76', '#b5482e'
TEXT = {
    'en': dict(
        sheet='sheet', empty='empty box', wrong='first rod', right='star', lean='leans', stand='stands upright',
        base='base² = 5', height='height² = 46/5', area='area² = 46', floor='floor', wall='wall', own='the sheet',
        road=[('What is missing', 'sheet 12 gets a 3'), ('The sign', '13 gets a minus 2'), ('A rod upright', '(6, −3, 1)'),
              ('The ruler', '5 · 10 − 2² = 46'), ('Squares of shadows', '1 + 9 + 36 = 46'), ('Four edges', 'a sheet lacks a sheet')],
        titles=['Three sheets in the corner of three edges, each with a label of the missing edge, and an empty box with the label 1 2 3',
                'The leaning sheet twice: with the rod (6, 3, 1), which leans, and with (6, −3, 1), which stands at a right angle',
                'The sheet in its own plane with the base u, the edge v and the height at a right angle',
                'Three squares made of 1, 9 and 36 tiles, and a strip of 46 tiles',
                'Three drawings of four dots: 12 lacks 34, 13 lacks 24 with a minus, 14 lacks 23',
                'Six steps: what is missing, the sign, a rod upright, the ruler, squares of shadows, four edges']),
    'vi': dict(
        sheet='tấm', empty='hộp rỗng', wrong='thanh đầu tiên', right='sao Hodge', lean='ngả nghiêng', stand='đứng thẳng',
        base='đáy² = 5', height='chiều cao² = 46/5', area='diện tích² = 46', floor='sàn', wall='tường', own='tấm',
        road=[('Cái còn thiếu', 'tấm 12 được ghi số 3'), ('Dấu', '13 được ghi trừ 2'), ('Thanh đứng thẳng', '(6, −3, 1)'),
              ('Cây thước', '5 · 10 − 2² = 46'), ('Bình phương các bóng', '1 + 9 + 36 = 46'), ('Bốn cạnh', 'tấm thiếu một tấm')],
        titles=['Ba tấm trong góc ba cạnh, mỗi tấm có nhãn ghi cạnh còn thiếu, và một hộp rỗng có nhãn 1 2 3',
                'Tấm xiên vẽ hai lần: với thanh (6, 3, 1) bị nghiêng, và với thanh (6, −3, 1) vuông góc với tấm',
                'Tấm đặt trong mặt phẳng của nó, có đáy u, cạnh v và chiều cao vuông góc',
                'Ba hình vuông gồm 1, 9 và 36 ô, và một dải 46 ô',
                'Ba hình bốn chấm: 12 thiếu 34, 13 thiếu 24 với dấu trừ, 14 thiếu 23',
                'Sáu bước: cái còn thiếu, dấu, thanh đứng thẳng, cây thước, bình phương các bóng, bốn cạnh']),
}


def tag(s, x, y, words, w=54):
    s.poly([(x - w / 2, y + 9), (x - w / 2 + 10, y), (x + w / 2 - 10, y), (x + w / 2, y + 9), (x + w / 2, y + 36), (x - w / 2, y + 36)], '#fbf4df', INK, 1.5)
    s.text(x, y + 27, words, size=18, bold=True)


def missing(t, num):
    s = Sheet(700, 290)
    ends = {1: (-46, 34), 2: (72, 14), 3: (0, -78)}
    for k, pair in enumerate(((1, 2), (1, 3), (2, 3))):
        x0, y0 = 80 + 168 * k, 128
        a, b = ends[pair[0]], ends[pair[1]]
        s.poly([(x0, y0), (x0 + a[0], y0 + a[1]), (x0 + a[0] + b[0], y0 + a[1] + b[1]), (x0 + b[0], y0 + b[1])], COPPER, INK, 1.5, .8)
        for n, (x, y) in ends.items():
            gone = n not in pair
            s.line(x0, y0, x0 + x, y0 + y, GREY if gone else INK, 2 if gone else 3.5, '5 5' if gone else '')
            dx, dy = {1: (-12, 14), 2: (14, 12), 3: (0, -9)}[n]
            s.text(x0 + x + dx, y0 + y + dy, str(n), GREY if gone else INK, size=17, bold=not gone)
        s.text(x0 + 10, 206, f"{t['sheet']} {pair[0]}{pair[1]}", size=16)
        (m,) = rest(pair, 3)
        tag(s, x0 + 10, 226, str(m))
    x0, y0 = 590, 128
    for a, b, c in ((1, 2, 3), (2, 3, 1), (1, 3, 2)):
        for o in ((0, 0), ends[c]):
            p = [(x0 + o[0], y0 + o[1])]
            for v in (ends[a], (ends[a][0] + ends[b][0], ends[a][1] + ends[b][1]), ends[b]):
                p.append((x0 + o[0] + v[0], y0 + o[1] + v[1]))
            s.poly(p, 'none', GREY, 1.5)
    s.text(x0 + 10, 206, t['empty'], size=16)
    tag(s, x0 + 10, 226, '1, 2, 3', 92)
    return s


def rods(t, num):
    """A true view in which the sheet lies like a floor: the eye looks 25 degrees down on its plane."""
    s = Sheet(700, 370)
    unit, n = 31, arrow(U, V)
    along = tuple(x / sqrt(dot(U, U)) for x in U)
    up = tuple(x / sqrt(dot(n, n)) for x in n)
    back = (up[1] * along[2] - up[2] * along[1], up[2] * along[0] - up[0] * along[2], up[0] * along[1] - up[1] * along[0])
    turn, tilt = radians(28), radians(25)
    for k, rod in enumerate((WRONG, n)):
        x0, y0 = (120, 470)[k], 262

        def p(v):
            x, y, z = dot(v, along), dot(v, back), dot(v, up)
            far = -x * sin(turn) + y * cos(turn)
            return x0 + unit * (x * cos(turn) + y * sin(turn)), y0 - unit * (z * cos(tilt) + far * sin(tilt))
        o, a, b = p((0, 0, 0)), p(U), p(V)
        s.poly([o, a, p(tuple(x + y for x, y in zip(U, V, strict=True))), b], COPPER, INK, 2, .8)
        colour = GREEN if k else RED
        s.arrow(*o, *p(rod), colour, 5, head=16)
        q = p(rod)
        s.text(q[0] + (62 if k else 0), q[1] + (8 if k else -12), f"({', '.join(num(x) for x in rod)})", size=17, bold=True, colour=colour)
        for (x, y), w, dx, dy in ((a, 'u', 12, 14), (b, 'v', 22, -1)):
            s.text(x + dx, y + dy, w, size=17, bold=True)
        products = [dot(rod, e) for e in (U, V)]
        assert (products == [0, 0]) == bool(k)
        s.text(x0 + 60, 334, t['right'] if k else t['wrong'], bold=True, size=17)
        s.text(x0 + 60, 358, t['stand'] if k else t['lean'], size=15)
    s.add(kit.cat(370, 322, 1.1, look=-1))
    return s


def flat(t, num):
    s = Sheet(700, 290)
    unit, x0, y0 = 66, 150, 236
    lu, along = sqrt(dot(U, U)), dot(U, V) / sqrt(dot(U, U))
    h = sqrt(gram(U, V)) / lu

    def p(x, y):
        return x0 + unit * x, y0 - unit * y
    s.poly([p(0, 0), p(lu, 0), p(lu + along, h), p(along, h)], COPPER, INK, 2, .55)
    s.line(*p(along, 0), *p(along, h), GREEN, 4, '8 6')
    x, y = p(along, 0)
    s.path(f'M{x + 14:.1f} {y:.1f}V{y - 14:.1f}H{x:.1f}', stroke=GREEN, width=2)
    s.arrow(*p(0, 0), *p(lu, 0), ORANGE, 5, head=15)
    s.arrow(*p(0, 0), *p(along, h), BLUE, 5, head=15)
    s.text(*(p(lu, 0)[0] + 16, p(0, 0)[1] + 6), 'u', size=19, bold=True)
    s.text(p(along, h)[0] - 14, p(along, h)[1] - 6, 'v', size=19, bold=True)
    s.text(p(lu / 2, 0)[0], y0 + 34, t['base'], size=17)
    for j, (w, c) in enumerate(((t['height'], GREEN), (t['area'], INK))):
        s.text(470, 110 + 36 * j, w, size=20, bold=True, colour=c, at='start')
    return s


def squares(t, num):
    s = Sheet(700, 330)
    size = 24
    colours, x = (ORANGE, BLUE, GREEN), 60
    for k, (n, c) in enumerate(zip(label(U, V), colours, strict=True)):
        for i in range(n):
            for j in range(n):
                s.rect(x + size * i, 200 - size * (j + 1), size, size, c, '#fff', 1.5, 2, .75)
        s.text(x + size * n / 2, 226, f'{n}² = {n * n}', size=17, bold=True)
        s.text(x + size * n / 2, 250, t['floor'] if not k else t['wall'], size=15)
        x += size * n + 118
    small, x, count = 12.6, 60, 0
    for n, c in zip(label(U, V), colours, strict=True):
        for _ in range(n * n):
            s.rect(x + small * count, 274, small, 24, c, '#fff', 1, 1, .75)
            count += 1
    assert count == gram(U, V)
    s.text(x + small * count / 2, 322, f"{t['own']}: {num(count)}", size=17, bold=True)
    return s


def dots(t, num):
    s = Sheet(700, 270)
    at = {1: (0, 130), 2: (0, 0), 3: (130, 0), 4: (130, 130)}
    low = '₀₁₂₃₄'
    for k, pair in enumerate(((1, 2), (1, 3), (1, 4))):
        x0, y0, other = 75 + 210 * k, 34, rest(pair, 4)
        s.line(x0 + at[other[0]][0], y0 + at[other[0]][1], x0 + at[other[1]][0], y0 + at[other[1]][1], BLUE, 5, '9 7')
        s.line(x0 + at[pair[0]][0], y0 + at[pair[0]][1], x0 + at[pair[1]][0], y0 + at[pair[1]][1], ORANGE, 7)
        for n, (x, y) in at.items():
            s.dot(x0 + x, y0 + y, INK, 16, str(n))
        minus = '−' if sign(pair, 4) < 0 else ''
        s.text(x0 + 65, 232, f'★e{low[pair[0]]}{low[pair[1]]} = {minus}e{low[other[0]]}{low[other[1]]}', size=21, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=202)
    return s


def draw(lang, t, num):
    for n, (title, one) in enumerate(zip(t['titles'], (missing, rods, flat, squares, dots, road), strict=True), 1):
        one(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
