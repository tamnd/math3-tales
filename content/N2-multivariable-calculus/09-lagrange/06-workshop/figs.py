"""Pictures of the workshop of N2 9: the round path, the loop, the marble, the trail, the height of one round and the snow."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import LOOPS, TOUCH, TRAIL, R, h, height, hill, marble, place

BROWN = '#8a5a2b'
BOX = (-2, 2, -2, 2)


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


def label(s, x, y, words, colour=INK, bold=False):
    """Words round the height y, on a piece of the colour of the map, so that no line crosses them."""
    wide = (9.4 if bold else 8.4) * len(words)
    s.rect(x - wide / 2 - 2, y - 9, wide + 4, 18, SAND)
    s.text(x, y + 5, words, colour, size=16 if bold else 14, bold=bold)


def walk(t, num):
    s = Sheet(700, 452)
    p = Plane(240, 222, 104)
    s.rect(*p(-2, 2), 416, 416, SAND)
    for level in range(850, 1600, 50):
        for piece in contour(h, level, BOX):
            s.curve([p(*q) for q in piece], GREY, 1)
    lines(s, p, h, (1000, 1200, 1400), BOX, '#777', 1.8)
    for piece in contour(h, height(200), BOX, 80):
        s.curve([p(*q) for q in piece], BLUE, 3)
    s.rect(*p(-2, 2), 416, 416, stroke=INK)
    for place_, level in (((1, 3 ** .5), 1400), ((-.5, .5), 1200)):
        assert abs(h(*place_) - level) < 1e-6
        label(s, *p(*place_), num(level), '#555')
    for v in (1, -1):
        s.dot(*p(v, v), INK, 4)
        label(s, p(v, v)[0], p(v, v)[1] + 18, num(h(v, v)), bold=True)
    s.ring(*p(0, 0), R * 104, colour=ORANGE, width=4.5, dash='')
    x, y = p(0, 0)
    s.poly([(x - 9, y + 7), (x - 9, y - 3), (x, y - 12), (x + 9, y - 3), (x + 9, y + 7)], fill=INK)
    s.dot(*p(*place(200)), INK, 10)
    for v in (-2, -1, 0, 1, 2):
        s.text(p(v, 0)[0], 447, num(v), GREY, size=14)
        s.text(24, p(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    x = 482
    s.line(x, 90, x + 40, 90, ORANGE, 5)
    s.text(x + 52, 95, t['path'], at='start')
    s.line(x, 126, x + 40, 126, GREY, 1.3)
    s.text(x + 52, 131, t['line'], at='start')
    s.line(x, 162, x + 40, 162, BLUE, 3)
    s.text(x + 52, 167, t['same'], at='start')
    s.dot(x + 20, 198, INK, 9)
    s.text(x + 52, 203, t['you'], at='start')
    X, Y = x + 90, 325
    s.arc(X, Y, 62, 20, 120, GREY, 2)
    a = 120 * pi / 180
    s.arrow(X + 62 * cos(a - .05), Y - 62 * sin(a - .05), X + 62 * cos(a + .12), Y - 62 * sin(a + .12), GREY, 2)
    s.text(X + 74, Y + 5, '0°', at='start', size=15)
    s.text(X, Y - 74, '90°', size=15)
    s.text(X - 74, Y + 5, '180°', at='end', size=15)
    s.text(X, Y + 84, '270°', size=15)
    s.dot(X, Y, INK, 4)
    return s


def loops(t, num):
    s = Sheet(700, 304)
    k, x = 12, 34
    for a, b in LOOPS:
        top = 262 - b * k
        for i in range(a + 1):
            s.line(x + i * k, top, x + i * k, 262, '#cfd9e6', 1)
        for j in range(b + 1):
            s.line(x, top + j * k, x + a * k, top + j * k, '#cfd9e6', 1)
        s.rect(x, top, a * k, b * k, BLUE, BROWN, 3.5, r=3, opacity=.1)
        if a > 1:
            s.rect(x + a * k / 2 - 22, top + b * k / 2 - 15, 44, 27, '#fff', r=5)
            s.text(x + a * k / 2, top + b * k / 2 + 5, num(a * b), bold=True, size=18)
        else:
            s.text(x + 22, top + b * k / 2 + 5, num(a * b), at='start', bold=True, size=18)
        s.text(x + a * k / 2, 288, f'{a} × {b}', size=15)
        x += a * k + (88 if a == 1 else 96)
    return s


def bowl(t, num):
    s = Sheet(700, 434)
    for n, d in enumerate((6, 2, -3)):
        X, k = 118 + 232 * n, 11.5
        # from the side: the bowl, the cardboard at the distance d to the right of the middle, the marble on its outer side
        side = [(X + v * k, 176 - v * v / 20 * 2.1 * k) for v in (i / 4 - 8 for i in range(65))]
        s.curve(side, INK, 3.5)
        at = X + d * k
        s.line(at, 176 - marble(d)[0] * 2.1 * k - 2, at, 42, BROWN, 5)
        r, free = 9, d < 0
        mx = X if free else at + r + 3
        v = (mx - X) / k
        my = 176 - v * v / 20 * 2.1 * k - r - 3
        s.dot(mx, my, ORANGE, r)
        s.line(X, 190, X, 182, GREY, 1.5)
        s.text(X, 24, t['cap'][n], size=15, bold=True)
        # from above: circles of equal height, the cardboard as a line, the marble
        cy = 308
        s.dot(X, cy, '#fff', 8 * k)
        for radius in (2, 4, 6, 8):
            s.ring(X, cy, radius * k, colour=INK if radius == 8 else '#9fbbdc', width=3 if radius == 8 else 1.5, dash='')
        half = (64 - d * d) ** .5 * k
        s.line(at, cy - half, at, cy + half, BROWN, 5)
        s.line(X - 4, cy, X + 4, cy, GREY, 1.5)
        s.line(X, cy - 4, X, cy + 4, GREY, 1.5)
        s.dot(mx, cy, ORANGE, r)
    s.text(8, 200, t['side'], GREY, at='start', size=14)
    s.text(8, 428, t['above'], GREY, at='start', size=14)
    return s


def trail(t, num):
    s = Sheet(700, 372)
    p = Plane(350, 190, 64)
    for level in range(100, 500, 40):
        radius = ((500 - level) / 20) ** .5
        way = [p(radius * cos(i * pi / 90), radius * sin(i * pi / 90)) for i in range(181)]
        piece = []
        for q in way:  # only what lies on the sheet
            if 6 < q[1] < 366:
                piece.append(q)
            elif piece:
                s.curve(piece, '#9fbbdc', 1.6)
                piece = []
        if piece:
            s.curve(piece, '#9fbbdc', 1.6)
        for angle in {100: (.42, 2.96), 140: (2.53,), 220: (.42,), 340: (.42,), 420: (.42,)}.get(level, ()):
            X, Y = p(-radius * cos(angle), -radius * sin(angle))
            s.rect(X - 17, Y - 10, 34, 20, '#fff')
            s.text(X, Y + 5, num(level), BLUE, size=14)
    s.dot(*p(0, 0), INK, 4)
    s.text(*[v + e for v, e in zip(p(0, 0), (-10, 18), strict=True)], '500', at='end', size=15)
    s.poly([p(*TRAIL[k]) for k in 'ACDE'], stroke=ORANGE, width=5, closed=False)
    for k, (dx, dy) in {'A': (0, -20), 'B': (0, -20), 'C': (18, -14), 'D': (-22, 14), 'E': (22, 8)}.items():
        X, Y = p(*TRAIL[k])
        s.dot(X, Y, INK, 7)
        s.text(X + dx, Y + dy + 2, k, bold=True, size=20)
    assert hill(*TRAIL['B']) == 420 and hypot(*TRAIL['B']) == 2
    return s


def round_trip(t, num):
    s = Sheet(700, 340)

    def q(deg, v):
        return 70 + deg * 600 / 360, 290 - (v - 800) * .3

    for v in (800, 1000, 1200, 1400, 1600):
        s.line(70, q(0, v)[1], 670, q(0, v)[1], PALE, 1.3)
        s.text(60, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    for deg in (0, 90, 180, 270, 360):
        s.line(*q(deg, 800), q(deg, 800)[0], 296, GREY, 1.5)
        s.text(q(deg, 0)[0], 314, f'{deg}°', GREY, size=14)
    s.curve([q(k, height(k)) for k in range(0, 361, 2)], ORANGE, 4)
    for deg, up in zip(TOUCH, (1, 0, 1, 0, 1, 0), strict=True):
        X, Y = q(deg, height(deg))
        s.dot(X, Y, INK, 7)
        s.text(X + (30 if deg == 339.1 else 0), Y + (-14 if up else 26), num(round(height(deg))), bold=True)
    for deg, words in ((90, t['n']), (180, t['w']), (270, t['s'])):
        s.text(q(deg, 0)[0], 332, words, GREY, size=14)
    s.text(70, 332, t['e'], GREY, size=14)
    s.text(70, 26, t['metres'], GREY, at='start', size=14)
    X, Y = q(200, height(200))
    s.dot(X, Y, '#fff', 6)
    s.ring(X, Y, 6, colour=INK, width=2, dash='')
    s.text(X - 8, Y + 26, t['start'], at='end', size=15)
    return s


def snow(t, num):
    s = Sheet(700, 318)

    def q(x, depth):
        return 90 + (x + 2) * 125, 262 - depth * 2.5

    line = [(i / 20, h(i / 20, 0) / 20) for i in range(-40, 41)]
    s.poly([q(-2, 0), *(q(*m) for m in line), q(2, 0)], fill='#dbe8f6')
    s.curve([q(*m) for m in line], BLUE, 3.5)
    for depth in (40, 80):
        s.line(*q(-2, depth), *q(2, depth), INK, 2.5, '9 6')
        s.text(q(2, depth)[0] + 12, q(2, depth)[1] + 5, f'{depth} cm', at='start', bold=True)
    for x in (-2, 2):
        s.line(*q(x, 0), *q(x, 80), INK, 2.5, '9 6')
    s.line(*q(-2, 0), *q(2, 0), BROWN, 5)
    s.text(q(0, 80)[0], q(0, 80)[1] - 12, t['high'], size=15)
    s.text(q(0, 20)[0], q(0, 20)[1] + 5, t['low'], size=15)
    for x in (-2, -1, 0, 1, 2):
        s.text(q(x, 0)[0], 284, num(x), GREY, size=14)
    s.text(q(-2, 0)[0], 306, t['w'], GREY, size=14)
    s.text(q(0, 0)[0], 306, t['hut'], GREY, size=14)
    s.text(q(2, 0)[0], 306, t['e'], GREY, size=14)
    return s


TEXT = {
    'en': {'path': 'the round path', 'line': 'contour lines', 'same': '986 m, like the walker', 'you': 'the walker', 'cap': ['6 cm before the middle', '2 cm before it', 'beyond the middle'], 'side': 'from the side', 'above': 'from above',
           'n': 'north', 'w': 'west', 's': 'south', 'e': 'east', 'metres': 'height in metres', 'start': 'black point of Figure 1', 'high': 'the high box holds too much', 'low': 'the low box holds too little', 'hut': 'hut',
           'titles': ['The map of the hut with contour lines and a round path about the hut; a walker stands on it in the west, a little to the south', 'Four rectangles on squared paper, 1 by 19, 5 by 15, 8 by 12 and 10 by 10, with 19, 75, 96 and 100 squares',
                      'A bowl from the side and from above with a piece of cardboard at three places; the marble leans on it twice, and the third time it lies free in the middle', 'Round contour lines about a top of 500 metres and a trail with the places A, B, C, D and E',
                      'The height along the round path from 0 to 360 degrees, a curve with three tops and three low places', 'The snow along a line of 4 kilometres, between a dashed box of 40 centimetres and a dashed box of 80']},
    'vi': {'path': 'con đường tròn', 'line': 'đường mức', 'same': '986 m, bằng người đi', 'you': 'người đi đường', 'cap': ['cách tâm 6 cm', 'cách tâm 2 cm', 'đã quá tâm'], 'side': 'nhìn từ bên cạnh', 'above': 'nhìn từ trên xuống',
           'n': 'bắc', 'w': 'tây', 's': 'nam', 'e': 'đông', 'metres': 'độ cao (mét)', 'start': 'chấm đen ở Hình 1', 'high': 'hộp cao chứa quá nhiều', 'low': 'hộp thấp chứa quá ít', 'hut': 'nhà gỗ',
           'titles': ['Bản đồ quanh nhà gỗ với các đường mức và một con đường tròn; người đi đường đứng ở phía tây, hơi chếch về nam', 'Bốn hình chữ nhật trên giấy kẻ ô, 1 nhân 19, 5 nhân 15, 8 nhân 12 và 10 nhân 10, với 19, 75, 96 và 100 ô',
                      'Một cái bát nhìn từ bên cạnh và từ trên xuống, với một miếng bìa ở ba chỗ; hai lần hòn bi tựa vào bìa, lần thứ ba nó nằm tự do ở giữa', 'Các đường mức tròn quanh một đỉnh cao 500 mét và một lối mòn có các chỗ A, B, C, D và E',
                      'Độ cao dọc theo con đường tròn từ 0 đến 360 độ, một đường cong có ba chỗ nhô và ba chỗ trũng', 'Lớp tuyết dọc theo một đường dài 4 ki-lô-mét, nằm giữa một hộp nét đứt cao 40 xen-ti-mét và một hộp cao 80']},
}


def draw(lang, t, num):
    for n, picture in enumerate((walk, loops, bowl, trail, round_trip, snow), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
