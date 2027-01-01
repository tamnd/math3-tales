"""Pictures of N2 9.2: the path that is moved, the bill of Oliver, steps to the moved path, the yard with round corners and the path with a tip."""
from math import cos, hypot, pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import best, h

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


def moved(t, num):
    s = Sheet(700, 430)
    p = Plane(70, 380, 172)
    box = (-.12, 2.2, -.16, 2.1)
    lines(s, p, h, range(1225, 1600, 25), box, '#c4c4c4', 1.1)
    s.arrow(*p(-.12, 0), *p(2.35, 0), GREY, 1.5, head=8)
    s.arrow(*p(0, -.16), *p(0, 2.16), GREY, 1.5, head=8)
    s.text(p(2.35, 0)[0] + 8, 386, t['east'], at='start', size=14)
    s.text(p(0, 0)[0] + 12, 20, t['north'], at='start', size=14)
    s.line(*p(0, 0), *p(1, 1), INK, 2, '7 6')
    for c, width in ((1, 5), (1.5, 3.5), (2, 3.5)):
        a = min(c + .12, 2.1)
        s.line(*p(c - a, a), *p(a, c - a), ORANGE, width)
        X, Y = p(c / 2, c / 2)
        s.dot(X, Y, INK, 7)
        s.text(X - (11 if c == 1.5 else 18), Y + 5, num(round(best(c), 1), 1 if c == 1.5 else 0) + ' m', at='end', bold=True, size=14 if c == 1.5 else 16)
        s.text(p(c, 0)[0] - 4, 412, f'c = {num(c)}', bold=True, size=15)
    s.text(62, 412, t['hut'], size=14)
    s.add(kit.person(MENDER, 590, 300, 1.25, -1, arm=0))
    s.arrow(500, 130, 545, 85, ORANGE, 4)
    s.text(554, 82, t['move'], at='start', size=15)
    return s


def bill(t, num):
    s = Sheet(700, 372)
    left, unit, ground = 80, 270, 320

    def q(c, height):
        return left + c * unit, ground - (height - 1180) * .53

    for height in (1200, 1300, 1400, 1500, 1600, 1700):
        Y = q(0, height)[1]
        s.line(left, Y, left + 2 * unit + 12, Y, '#e6e6e6', 1)
        s.text(left - 10, Y + 5, num(height), GREY, at='end', size=14)
    s.line(left, ground, left + 2 * unit + 20, ground, GREY, 1.5)
    for c in (0, .5, 1, 1.5, 2):
        s.text(q(c, 0)[0], ground + 21, num(c), GREY, size=14)
    s.text(left + 2 * unit + 30, ground + 21, 'c', at='start', size=16, italic=True)
    s.line(*q(1, 1475), *q(2, 1700), ORANGE, 3.5, '9 6')
    s.curve([q(k / 40, best(k / 40)) for k in range(81)], BLUE, 4)
    for c, height, colour in ((1, 1475, INK), (1.5, best(1.5), BLUE), (2, 1600, BLUE), (2, 1700, ORANGE)):
        s.dot(*q(c, height), colour, 7)
    for c, height, dx, dy in ((1, 1475, 10, 24), (1.5, best(1.5), 6, 26), (2, 1600, 14, 6), (2, 1700, 14, 6)):
        s.text(q(c, height)[0] + dx, q(c, height)[1] + dy, num(height, 3 if c == 1.5 else 0), at='start', bold=True)
    s.text(q(1.5, 1590)[0] - 14, q(1.5, 1610)[1], t['bill'], at='end')
    s.text(q(.42, 1300)[0] + 26, q(0, 1290)[1], t['curve'], at='start')
    s.text(20, 20, t['metres'], GREY, at='start', size=14)
    return s


def steps(t, num):
    s = Sheet(700, 372)
    X, Y, k = 250, 232, 150  # k is the length of a step of 0.01 kilometres
    for d, width in ((0, 5), (k, 4)):
        s.line(X + d - 200, Y - 200, X + d + 112, Y + 112, ORANGE, width, '12 7' if d else '')
    for u, v in ((1, 0), (0, 1), (.5, .5)):
        s.arrow(X, Y, X + k * u, Y - k * v, BLUE, 4)
    s.dot(X, Y, INK, 8)
    s.text(X - 14, Y + 24, t['bench'], at='end', bold=True)
    s.text(X + 92, Y + 24, t['e'], size=15)
    s.text(X - 10, Y - 102, t['n'], at='end', size=15)
    s.text(X + 88, Y - 76, t['ne'], at='start', size=15)
    s.text(X + 112, Y + 134, 'c = 1', bold=True)
    s.text(X + k + 120, Y + 134, f'c = {num(1.01)}', bold=True)
    s.rect(520, 40, 164, 76, SAND, r=9)
    s.text(602, 68, t['each'])
    s.text(602, 98, f'{num(2.25)} m', bold=True, size=20)
    return s


def yard(t, num):
    s = Sheet(700, 372)
    p = Plane(215, 186, 128)
    turns = [k * pi / 120 for k in range(241)]
    edge = [(abs(cos(a)) ** .5 * (1 if cos(a) >= 0 else -1), abs(sin(a)) ** .5 * (1 if sin(a) >= 0 else -1)) for a in turns]
    corner = 2 ** -.25
    s.poly([p(*q) for q in edge], fill=SAND, stroke=ORANGE, width=5)
    for r, colour, width in ((.4, '#c4c4c4', 1.2), (.7, '#c4c4c4', 1.2), (1, INK, 2), (sqrt(sqrt(2)), INK, 2)):
        s.ring(*p(0, 0), 128 * r, colour=colour, width=width, dash='')
    s.line(*p(0, 0), *p(corner, corner), BLUE, 3)
    s.line(*p(0, 0), *p(1, 0), INK, 2)
    for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1), (corner, corner), (-corner, corner), (corner, -corner), (-corner, -corner)):
        s.dot(*p(x, y), BLUE if hypot(x, y) > 1.1 else INK, 7)
    s.dot(*p(0, 0), INK, 8)
    s.text(p(0, 0)[0], p(0, 0)[1] + 26, t['well'], bold=True)
    s.text(p(.62, 0)[0], p(0, 0)[1] + 20, '10 m', size=15)
    s.text(p(.36, .5)[0], p(0, .5)[1], num(11.9) + ' m', size=15, at='end')
    for k, (colour, words, more) in enumerate(((BLUE, t['corner'], t['far']), (INK, t['side'], t['near']))):
        Y = 140 + 84 * k
        s.dot(440, Y - 5, colour, 7)
        s.text(460, Y, words, at='start', bold=True)
        s.text(460, Y + 24, more, at='start', size=15)
    return s


def tip(t, num):
    s = Sheet(700, 372)
    p = Plane(170, 186, 165)
    s.arrow(60, 186, 470, 186, GREY, 1.3, head=8)
    s.text(478, 191, t['east'], at='start', size=14)
    xs = [(k / 60) ** 1.4 for k in range(61)]
    s.curve([p(x, sqrt(x ** 3)) for x in xs[::-1]] + [p(x, -sqrt(x ** 3)) for x in xs], ORANGE, 5)
    for x in (.35, .6, .85):  # the arrow (-3x^2, 2y) of the rule, on the scale 30 to 1
        for sign in (1, -1):
            y = sign * sqrt(x ** 3)
            X, Y = p(x, y)
            s.arrow(X, Y, X - 30 * 3 * x * x, Y - 30 * 2 * y, INK, 3)
            s.dot(X, Y, INK, 5)
    s.arrow(*p(0, 0), 262, 186, BLUE, 5)
    s.dot(*p(0, 0), INK, 8)
    s.text(150, 168, '(0, 0)' if t['sep'] == ',' else '(0; 0)', at='end', bold=True)
    s.text(150, 222, t['tip'], at='end', size=15)
    s.text(150, 242, t['tip2'], at='end', size=15)
    s.arrow(430, 74, 486, 74, INK, 3)
    s.text(498, 79, t['rule'], at='start', size=15)
    s.arrow(430, 108, 486, 108, BLUE, 5)
    s.text(498, 113, t['f'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


TEXT = {
    'en': {'sep': ',', 'hut': 'hut', 'east': 'east', 'north': 'north', 'move': 'the path is moved', 'metres': 'metres', 'bill': "Oliver's bill", 'curve': 'height of the best place', 'bench': 'the bench', 'e': '10 m east', 'n': '10 m north',
           'ne': '5 m and 5 m', 'each': 'each step gains', 'well': 'well', 'corner': 'the corners', 'far': 'farthest, about 11.9 m', 'side': 'the middles of the sides', 'near': 'nearest, 10 m', 'tip': 'here the rule', 'tip2': 'has no arrow',
           'rule': 'arrow of the rule', 'f': 'arrow of f = x',
           'road': [('a letter', 'what does moving bring?'), ('the bill', '225 and only 125'), ('a price', 'for the first small piece'), ('any step', 'the same gain'), ('four steps', 'a rope for the market'), ('the tip', 'an arrow that is 0')],
           'titles': ['Three parallel paths on the map, with their best places at 1475, 1565.6 and 1600 metres on a dashed line from the hut to the summit', 'A curve of best heights and a straight line that leaves it at c = 1 and ends at 1700',
                      'Two parallel paths and three steps from the bench, each reaching the second path', 'A square with round corners, two circles round its middle and eight places where they touch the edge',
                      'A curve with a sharp tip, arrows square to it that shrink towards the tip, and an arrow to the east at the tip', 'Six boxes with the steps of the tale']},
    'vi': {'sep': ';', 'hut': 'nhà gỗ', 'east': 'đông', 'north': 'bắc', 'move': 'dời con đường', 'metres': 'mét', 'bill': 'hóa đơn của Oliver', 'curve': 'độ cao của chỗ cao nhất', 'bench': 'cái ghế', 'e': '10 m về đông', 'n': '10 m về bắc',
           'ne': '5 m và 5 m', 'each': 'bước nào cũng lên', 'well': 'giếng', 'corner': 'các góc', 'far': 'xa nhất, khoảng 11,9 m', 'side': 'giữa các cạnh', 'near': 'gần nhất, 10 m', 'tip': 'ở đây quy định', 'tip2': 'không có mũi tên',
           'rule': 'mũi tên của quy định', 'f': 'mũi tên của f = x',
           'road': [('một lá thư', 'dời đường thì được gì?'), ('tờ hóa đơn', '225 mà chỉ có 125'), ('cái giá', 'của đoạn đầu tiên'), ('bước nào cũng thế', 'lên thêm chừng ấy'), ('bốn bước', 'sợi dây cho cái chợ'), ('mũi nhọn', 'mũi tên bằng 0')],
           'titles': ['Ba con đường song song trên bản đồ, chỗ cao nhất của chúng ở 1475, 1565,6 và 1600 mét, nằm trên đường đứt nét từ nhà gỗ lên đỉnh', 'Đường cong các độ cao tốt nhất và một đường thẳng rời nó ở c = 1, kết thúc ở 1700',
                      'Hai con đường song song và ba bước từ cái ghế, bước nào cũng sang tới đường thứ hai', 'Hình vuông góc tròn, hai vòng tròn quanh tâm và tám chỗ chúng chạm mép',
                      'Đường cong có mũi nhọn, các mũi tên vuông góc với nó ngắn dần về phía mũi nhọn, và một mũi tên về phía đông tại mũi nhọn', 'Sáu ô ghi các bước của truyện']},
}


def draw(lang, t, num):
    for n, picture in enumerate((moved, bill, steps, yard, tip, road), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
