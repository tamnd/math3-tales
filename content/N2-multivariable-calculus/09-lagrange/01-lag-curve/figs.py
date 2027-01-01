"""Pictures of N2 9.1: the map of the hut, the heights along the path, crossing and touching, and the two arrows."""
from math import cos, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import HEIGHTS, PLACES, ROUND, arrow, h, pass_height

MENDER = ('clara', dict(coat='#3f6b4f', hair='#5a4632'))


def contour(fn, level, box, n=56):
    """The pieces of the line fn = level in the box (x0, x1, y0, y1), each as a list of places."""
    a, b, c, d = box
    at = [[(a + (b - a) * (i + .003) / (n + .006), c + (d - c) * (j + .003) / (n + .006)) for j in range(n + 1)] for i in range(n + 1)]
    v = [[fn(*q) - level for q in row] for row in at]
    ends = {}

    def cut(p, q):
        t = v[p[0]][p[1]] / (v[p[0]][p[1]] - v[q[0]][q[1]])
        (x, y), (z, w) = at[p[0]][p[1]], at[q[0]][q[1]]
        return x + t * (z - x), y + t * (w - y)

    for i in range(n):
        for j in range(n):
            for tri in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i, j + 1), (i + 1, j + 1))):
                edges = [(p, q) for p, q in zip(tri, (tri[1], tri[2], tri[0]), strict=True) if (v[p[0]][p[1]] > 0) != (v[q[0]][q[1]] > 0)]
                if edges:
                    e, g = (tuple(sorted(m)) for m in edges)
                    ends.setdefault(e, []).append(g)
                    ends.setdefault(g, []).append(e)
    pieces = []
    while ends:
        start = next((e for e in ends if len(ends[e]) == 1), next(iter(ends)))
        chain, here = [start], start
        while here in ends and ends[here]:
            there = ends[here].pop()
            ends[there].remove(here)
            if not ends[here]:
                del ends[here]
            here = there
            chain.append(here)
        ends.pop(here, None)
        pieces.append([cut(*e) for e in chain])
    return pieces


def lines(s, p, fn, levels, box, colour=GREY, width=1, n=56):
    for level in levels:
        for piece in contour(fn, level, box, n):
            s.curve([p(*q) for q in piece], colour, width)


def bench(s, x, y, k=1.0, turn=0):
    """A bench whose feet stand at (x, y)."""
    s.add(f'<g transform="translate({x} {y}) rotate({turn}) scale({k})" stroke="#8a5a2b" stroke-linecap="round" fill="none">'
          '<path d="M-20 0V-16M20 0V-16M-22 -34L-20 -14M22 -34L20 -14" stroke-width="4"/><path d="M-27 -16H27M-27 -26H27M-27 -34H27" stroke-width="5"/></g>')


BOX = (-2, 2, -2, 2)


def hut(s, x, y):
    s.poly([(x - 9, y + 7), (x - 9, y - 3), (x, y - 12), (x + 9, y - 3), (x + 9, y + 7)], fill=INK)


def label(s, x, y, words, colour=INK, at='middle', bold=False):
    """Words round the height y, on a piece of the colour of the map, so that no line crosses them."""
    wide = (9.4 if bold else 8.4) * len(words)
    left = {'start': x, 'middle': x - wide / 2, 'end': x - wide}[at]
    s.rect(left - 2, y - 9, wide + 4, 18, SAND)
    s.text(x, y + 5, words, colour, at=at, size=16 if bold else 14, bold=bold)


def map_picture(t, num):
    s = Sheet(700, 452)
    p = Plane(240, 222, 104)
    s.rect(*p(-2, 2), 416, 416, SAND)
    lines(s, p, h, range(850, 1600, 50), BOX)
    lines(s, p, h, (1000, 1200, 1400), BOX, '#777', 1.8)
    s.rect(*p(-2, 2), 416, 416, stroke=INK)
    for level, (x, y) in ((1400, (1, sqrt(3))), (1200, (-.5, .5)), (1000, (0, -1))):  # the heights of the stronger lines
        label(s, *p(x, y), num(level), '#555')
    for q in ((1, -1), (-1, 1)):
        s.dot(*p(*q), INK, 4)
        label(s, p(*q)[0], p(*q)[1] + 20, t['pass'])
    s.line(*p(-1, 2), *p(2, -1), ORANGE, 5)
    hut(s, *p(0, 0))
    for q, words, dx, dy, at in (((0, 0), t['hut'], -14, 20, 'end'), ((1, 1), '1600', 0, -12, 'middle'), ((-1, -1), '800', 0, -12, 'middle')):
        if q != (0, 0):
            s.dot(*p(*q), INK, 4)
        label(s, p(*q)[0] + dx, p(*q)[1] + dy - 5, words, INK, at, True)
    for q, dx, dy in (((0, 1), 10, -8), ((1, 0), 12, 0)):
        s.dot(*p(*q), ORANGE, 7)
        label(s, p(*q)[0] + dx, p(*q)[1] + dy - 5, t[str(q)], INK, 'start', True)
    for v in (-2, -1, 0, 1, 2):
        s.text(p(v, 0)[0], 447, num(v), GREY, size=14)
        s.text(24, p(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    x = 482
    s.line(x, 60, x + 44, 60, ORANGE, 5)
    s.text(x + 56, 65, t['path'], at='start')
    s.line(x, 96, x + 44, 96, '#777', 1.8)
    s.text(x + 56, 101, t['line'], at='start')
    s.arrow(x + 22, 180, x + 22, 136, INK, 2)
    s.text(x + 22, 126, t['N'], bold=True)
    s.add(kit.person(MENDER, x + 90, 405, 1.15, -1, arm=-40))
    bench(s, x + 168, 405, .95)
    return s


def profile(t, num):
    s = Sheet(700, 330)
    left, unit, ground = 90, 500, 290

    def q(x, height):
        return left + x * unit, ground - (height - 1390) * 1.9

    s.poly([(left, ground), *(q(k / 40, h(k / 40, 1 - k / 40)) for k in range(41)), (left + unit, ground)], fill=SAND)
    for height in (1400, 1425, 1450, 1475):
        s.line(left, q(0, height)[1], left + unit, q(0, height)[1], '#e0dccf', 1)
        s.text(left - 10, q(0, height)[1] + 5, num(height), GREY, at='end', size=14)
    s.curve([q(k / 40, h(k / 40, 1 - k / 40)) for k in range(41)], ORANGE, 4)
    for (x, y), height in zip(PLACES, HEIGHTS, strict=True):
        X, Y = q(float(x), float(height))
        s.dot(X, Y, ORANGE, 6)
        side = 22 * ((x == PLACES[1][0]) - (x == PLACES[3][0]))  # on the slope the number moves into the hill, away from the curve
        s.text(X + side, Y + (37 if side else 26), num(float(height)), bold=height == 1475)
        s.text(X, ground + 24, f'({num(float(x))}{t["sep"]} {num(float(y))})', size=15)
    X, Y = q(.5, 1475)
    bench(s, X + 2, Y - 6, .9)
    s.add(kit.person(MENDER, X + 66, Y - 1, .8, -1, arm=40))
    s.text(20, 24, t['metres'], GREY, at='start', size=14)
    s.text(left + 46, ground - 9, t['nw'], at='start', size=14)
    s.text(left + unit - 46, ground - 9, t['se'], at='end', size=14)
    return s


def close(t, num):
    s = Sheet(700, 372)
    for k, (x, y, words, height) in enumerate(((.25, .75, t['cross'], 1456.25), (.5, .5, t['touch'], 1475))):
        left, top, side, half = 20 + k * 345, 44, 315, .22
        p = Plane(left + side / 2 - x * side / 2 / half, top + side / 2 + y * side / 2 / half, side / 2 / half)
        box = (x - half, x + half, y - half, y + half)
        s.rect(left, top, side, side, '#fff')
        line = contour(h, height, box, 40)[0]
        # the higher ground: the line, closed by the corners of the picture whose height is greater
        corners = [c for c in ((box[0], box[3]), (box[1], box[3]), (box[1], box[2])) if h(*c) > height]
        line = line if line[0][0] < line[-1][0] else line[::-1]
        s.poly([p(*q) for q in line] + [p(*c) for c in corners[::-1]], fill=BLUE, opacity=.16)
        s.curve([p(*q) for q in line], BLUE, 3.5)
        # the path, cut off by the picture
        a, b = max(box[0], 1 - box[3]), min(box[1], 1 - box[2])
        s.line(*p(a, 1 - a), *p(b, 1 - b), ORANGE, 5)
        s.dot(*p(x, y), INK, 7)
        s.rect(left, top, side, side, stroke=INK)
        s.text(left + side / 2, 28, words, bold=True)
        s.text(left + side - 14, top + 26, t['higher'], at='end')
        s.text(left + 14, top + side - 16, t['lower'], at='start')
        s.text(left + side / 2 + 26, top + side / 2 - 22, num(height) + ' m', at='start')
        s.text(left + 14, top + 116, t['path'], at='start')
    return s


def arrows(t, num):
    s = Sheet(700, 408)
    p = Plane(150, 350, 290)
    box = (-.2, 1.5, -.12, 1.1)
    lines(s, p, h, range(1250, 1601, 25), box, '#c9c9c9', 1.2, 60)
    s.line(*p(-.12, 1.12), *p(1.12, -.12), ORANGE, 5)
    for x, y in PLACES:
        x, y = float(x), float(y)
        u, v = arrow(x, y)
        X, Y = p(x, y)
        s.arrow(X, Y, X + u * .3, Y - v * .3, BLUE, 4)
        s.dot(X, Y, INK, 6)
        s.text(X - 12, Y + 20, f'({num(x)}{t["sep"]} {num(y)})', at='end', size=15, bold=x == .5)
    X, Y = p(.5, .5)
    s.poly([(X + 10, Y - 10), (X + 20, Y), (X + 10, Y + 10)], stroke=INK, width=2, closed=False)
    s.arrow(590, 240, 680, 240, BLUE, 4)
    s.text(635, 264, t['scale'], size=14)
    s.line(590, 300, 680, 300, ORANGE, 5)
    s.text(635, 324, t['path'], size=14)
    return s


def round_path(t, num):
    s = Sheet(700, 452)
    p = Plane(230, 222, 100)
    box = (-2.05, 2.05, -2.05, 2.05)
    s.rect(*p(-2.05, 2.05), 410, 410, '#fff')
    s.rect(*p(0, 2.05), 205, 205, BLUE, opacity=.08)
    s.rect(*p(-2.05, 0), 205, 205, BLUE, opacity=.08)
    lines(s, p, pass_height, (-3, -2, -.5, .5, 2, 3), box, '#b5b5b5', 1.2, 61)
    lines(s, p, pass_height, (-1, 1), box, INK, 2.2, 61)
    s.line(*p(-2.05, 0), *p(2.05, 0), '#b5b5b5', 1.2)
    s.line(*p(0, -2.05), *p(0, 2.05), '#b5b5b5', 1.2)
    s.curve([p(ROUND * cos(k * pi / 60), ROUND * sin(k * pi / 60)) for k in range(121)], ORANGE, 5)
    for x, y in ((1, 1), (-1, -1), (-1, 1), (1, -1), (ROUND, 0)):
        X, Y = p(x, y)
        for (u, v), colour, d, size in (((x, y), ORANGE, 0, 74), ((y, x), BLUE, 0, 40)):
            L = sqrt(u * u + v * v)
            s.arrow(X + d, Y, X + d + size * u / L, Y - size * v / L, colour, 4)
        s.dot(X, Y, INK, 6)
    for (x, y), words, dx, dy, at in (((1, 1), '1', -14, 22, 'end'), ((-1, -1), '1', 14, -12, 'start'), ((-1, 1), num(-1), 36, 14, 'start'), ((1, -1), num(-1), -36, -2, 'end')):
        s.text(p(x, y)[0] + dx, p(x, y)[1] + dy, words, at=at, bold=True, size=18)
    s.text(p(ROUND, 0)[0] - 12, p(0, 0)[1] + 20, '0', at='end', bold=True, size=18)
    x = 462
    s.line(x, 60, x + 44, 60, ORANGE, 5)
    s.text(x + 54, 65, t['round'], at='start', size=15)
    s.line(x, 92, x + 44, 92, INK, 2.2)
    s.text(x + 54, 97, t['lines'], at='start', size=15)
    s.arrow(x, 124, x + 44, 124, BLUE, 4)
    s.text(x + 54, 129, t['ah'], at='start', size=15)
    s.arrow(x, 156, x + 44, 156, ORANGE, 4)
    s.text(x + 54, 161, t['ap'], at='start', size=15)
    s.rect(x, 180, 44, 24, BLUE, opacity=.08)
    s.text(x + 54, 197, t['up'], at='start', size=15)
    s.add(kit.person(MENDER, x + 120, 400, 1.1, -1))
    return s


def three(t, num):
    s = Sheet(700, 306)
    for k, words in enumerate((t['end'], t['through'], t['back'])):
        left, top, side = 14 + 229 * k, 40, 214
        cx, cy = left + side / 2, top + side / 2
        for j in range(-4, 5):
            if j:
                s.line(left, cy - 24 * j, left + side, cy - 24 * j, '#c4c4c4', 1.2)
        s.line(left, cy, left + side, cy, INK, 2.2)
        if k == 0:
            s.line(left + 20, top + side - 14, cx, cy, ORANGE, 5)
            s.line(cx - 16, cy - 15, cx + 16, cy + 15, INK, 6)
        elif k == 1:
            s.curve([(cx + 90 * v, cy - 95 * v ** 3) for v in (i / 20 - 1 for i in range(41))], ORANGE, 5)
        else:
            s.curve([(cx + 90 * v, cy + 90 * v ** 2) for v in (i / 20 - 1 for i in range(41))], ORANGE, 5)
        s.dot(cx, cy, INK, 6.5)
        s.arrow(cx, cy, cx, cy - 62, BLUE, 4)
        s.rect(left, top, side, side, stroke=INK)
        s.text(cx, 27, words, bold=True)
        s.text(cx, 282, (t['end2'], t['through2'], t['back2'])[k], size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


TEXT = {
    'en': {'sep': ',', 'hut': 'hut', 'pass': 'pass', '(0, 1)': '(0, 1)', '(1, 0)': '(1, 0)', 'path': 'the path', 'line': 'contour line', 'N': 'N', 'metres': 'metres', 'nw': 'northwest', 'se': 'southeast',
           'cross': 'crossing', 'touch': 'touching', 'higher': 'higher', 'lower': 'lower', 'scale': '300 m per km', 'round': 'the round path', 'lines': 'heights 1 and \u22121', 'ah': 'arrow of the height',
           'ap': 'arrow of the path', 'up': 'higher than the middle', 'end': 'an end', 'through': 'touches, goes through', 'back': 'touches, turns back', 'end2': 'the highest place', 'through2': 'not the highest place', 'back2': 'the highest place',
           'road': [('the plate', 'where does it belong?'), ('the bench', '1475 metres, and a slope'), ('crossing', 'one way still goes up'), ('touching', 'the step gives 0'), ('two arrows', 'both square to the path'), ('one number', '225 times (1, 1)')],
           'titles': ['A square map with contour lines, a hut in the middle and a straight orange path that runs past the summit of 1600 metres', 'The height along the path, with a bench at the highest place, 1475 metres',
                      'Two close views: on the left the path crosses a contour line, on the right it touches one', 'Five places on the path with the arrow of the height; only the middle arrow is square to the path',
                      'A round path on a pass, contour lines and two arrows at five places', 'Three paths at a contour line: one ends, one goes through and one turns back', 'Six boxes with the steps of the tale']},
    'vi': {'sep': ';', 'hut': 'nhà gỗ', 'pass': 'đèo', '(0, 1)': '(0; 1)', '(1, 0)': '(1; 0)', 'path': 'con đường', 'line': 'đường mức', 'N': 'B', 'metres': 'mét', 'nw': 'tây bắc', 'se': 'đông nam',
           'cross': 'cắt ngang', 'touch': 'chạm', 'higher': 'cao hơn', 'lower': 'thấp hơn', 'scale': '300 m mỗi km', 'round': 'con đường tròn', 'lines': 'độ cao 1 và \u22121', 'ah': 'mũi tên của độ cao',
           'ap': 'mũi tên của con đường', 'up': 'cao hơn giữa đèo', 'end': 'đường cụt', 'through': 'chạm rồi đi xuyên qua', 'back': 'chạm rồi quay lại', 'end2': 'chỗ cao nhất', 'through2': 'không phải chỗ cao nhất', 'back2': 'chỗ cao nhất',
           'road': [('tấm biển', 'chỗ của nó ở đâu?'), ('cái ghế', '1475 mét, trên dốc'), ('cắt ngang', 'còn một lối đi lên'), ('chạm', 'bước nhích cho 0'), ('hai mũi tên', 'cùng vuông góc với đường'), ('một con số', '225 lần (1; 1)')],
           'titles': ['Bản đồ hình vuông có các đường mức, nhà gỗ ở giữa và con đường thẳng màu cam đi ngang qua bên cạnh đỉnh cao 1600 mét', 'Độ cao dọc theo con đường, ghế đặt ở chỗ cao nhất, 1475 mét',
                      'Hai hình nhìn gần: bên trái con đường cắt ngang đường mức, bên phải nó chạm vào đường mức', 'Năm chỗ trên đường cùng mũi tên của độ cao; chỉ mũi tên ở giữa vuông góc với con đường',
                      'Con đường tròn trên đèo, các đường mức và hai mũi tên tại năm chỗ', 'Ba con đường bên một đường mức: một đường cụt, một đường đi xuyên qua, một đường quay lại', 'Sáu ô ghi các bước của truyện']},
}


def draw(lang, t, num):
    for n, picture in enumerate((map_picture, profile, close, arrows, round_path, three, road), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
