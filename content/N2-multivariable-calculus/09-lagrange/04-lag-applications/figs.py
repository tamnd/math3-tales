"""Pictures of N2 9.4: the box in the egg, the shares, the well beside the stream and the ring in the hollow."""
from math import cos, hypot, pi, radians, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import EGG, LONG, NEAR, SHARES, SHORT, corner, hollow, volume

BROWN = '#8a5a2b'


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


def egg(t, num):
    s = Sheet(700, 400)
    cx, cy, unit, turn, up = 320, 205, 118, radians(28), radians(20)
    front = (sin(turn), -cos(turn))
    r = (cos(turn), sin(turn), 0)
    u = (-front[0] * sin(up), -front[1] * sin(up), cos(up))

    def q(m):
        return cx + unit * sum(a * b for a, b in zip(m, r, strict=True)), cy - unit * sum(a * b for a, b in zip(m, u, strict=True))

    outline = []
    for k in range(120):
        m = [cos(k * pi / 60) * a + sin(k * pi / 60) * b for a, b in zip(r, u, strict=True)]
        size = sqrt(sum((a * d) ** 2 for a, d in zip(m, EGG, strict=True)))
        outline.append(q([a * d * d / size for a, d in zip(m, EGG, strict=True)]))
    s.poly(outline, fill=SAND, stroke=INK, width=2.5)
    a, b, c = EGG
    s.poly([q((a * cos(k * pi / 60), b * sin(k * pi / 60), 0)) for k in range(120)], stroke='#c9bfa8', width=1.5)
    x, y, z = corner(SHARES[3])
    far = (-x if front[0] > 0 else x, y, -z)
    for i, j in ((i, j) for i in range(8) for j in (1, 2, 4) if not i & j):
        ends = [[(v if k & bit else -v) for v, bit in zip((x, y, z), (1, 2, 4), strict=True)] for k in (i, i | j)]
        hidden = any(all(abs(v - w) < 1e-9 for v, w in zip(e, far, strict=True)) for e in ends)
        s.line(*q(ends[0]), *q(ends[1]), BLUE, 2 if hidden else 4, '6 6' if hidden else '')
    for k in range(8):
        s.dot(*q([(v if k & bit else -v) for v, bit in zip((x, y, z), (1, 2, 4), strict=True)]), ORANGE, 6)
    s.dot(cx, cy, INK, 4)
    X, Y = q((x, y, z))
    s.line(X + 8, Y - 5, 532, 92, GREY, 1.5)
    s.text(536, 76, t['corner'], at='start', bold=True)
    s.text(536, 98, '(x; y; z)' if t['semi'] else '(x, y, z)', at='start')
    s.text(20, 384, t['inside'], at='start', size=15)
    s.add(kit.cat(630, 372, .8))
    return s


def boxes(t, num):
    s = Sheet(700, 270)
    unit, x0, ground = 42, 16, 128
    for shares in SHARES:
        l, w, h = (2 * v * unit for v in corner(shares))
        dx, dy = .5 * w, .36 * w
        front = [(x0, ground), (x0 + l, ground), (x0 + l, ground - h), (x0, ground - h)]
        last = shares == SHARES[3]
        s.poly([front[3], front[2], (x0 + l + dx, ground - h - dy), (x0 + dx, ground - h - dy)], fill=BLUE, stroke=INK, width=1.8, opacity=.12)
        s.poly([front[1], front[2], (x0 + l + dx, ground - h - dy), (x0 + l + dx, ground - dy)], fill=BLUE, stroke=INK, width=1.8, opacity=.4)
        s.poly(front, fill=BLUE, stroke=INK, width=1.8, opacity=.25)
        if shares == SHARES[0]:
            s.line(x0 + 5, ground - 12, x0 + l - 5, ground - 12, ORANGE, 4)
            s.text(x0 + l / 2, ground - h - 32, t['rod'], size=15)
            s.line(x0 + l / 2, ground - h - 26, x0 + l / 2, ground - 16, GREY, 1.2)
        s.text(x0 + l / 2, ground + 26, num(volume(shares), 2) + ' m\u00b3', bold=True, size=18 if last else 16)
        start = x0
        for part, colour, opacity in zip(shares, (BLUE, ORANGE, GREY), (.55, .55, .45), strict=True):
            wide = float(part) * 120
            s.rect(start, 174, wide, 26, colour, '#fff', 1.5, opacity=opacity)
            start += wide
        x0 += l + dx + 16
    for k, (colour, opacity) in enumerate(((BLUE, .55), (ORANGE, .55), (GREY, .45))):
        s.rect(20 + 225 * k, 228, 20, 20, colour, opacity=opacity)
        s.text(48 + 225 * k, 244, t['to'][k], at='start', size=15)
    return s


def triangle(t, num):
    s = Sheet(700, 420)
    left, base, side = 130, 360, 380

    def q(p, w):
        """p is the share of the length (left corner), w the share of the width (right corner)."""
        r = 1 - p - w
        return left + side * (w + r / 2), base - side * sqrt(3) / 2 * r

    s.poly([q(1, 0), q(0, 1), q(0, 0)], fill=SAND, stroke=INK, width=2.5)
    for level in (1, 2, 3, 4):
        for piece in contour(lambda p, w: p * w * (1 - p - w), (level / 24) ** 2, (0, 1, 0, 1), 90):
            s.curve([q(*m) for m in piece], BLUE, 1.8)
    s.text(q(1, 0)[0], base + 26, t['to'][0], size=15)
    s.text(q(0, 1)[0], base + 26, t['to'][1], size=15)
    s.text(q(0, 0)[0], q(0, 0)[1] - 12, t['to'][2], size=15)
    for shares in SHARES:
        X, Y = q(float(shares[0]), float(shares[1]))
        s.dot(X, Y, ORANGE, 8 if shares == SHARES[3] else 6)
    s.text(530, 120, t['lines'], at='start', size=15)
    s.text(530, 141, t['lines2'], at='start', size=15)
    s.text(530, 162, num(1) + ', ' + num(2) + ', ' + num(3) + (' v\u00e0 ' if t['semi'] else ' and ') + num(4) + ' m\u00b3', at='start', size=15)
    X, Y = q(1 / 3, 1 / 3)
    s.line(X + 9, Y - 2, 524, 226, GREY, 1.3)
    s.text(530, 231, num(4.62) + ' m\u00b3', at='start', bold=True)
    s.text(530, 253, t['equal'], at='start', size=15)
    X, Y = q(.8, .1)
    s.line(X - 7, Y - 5, 130, 262, GREY, 1.3)
    s.text(126, 250, t['his'], at='end', size=15)
    s.text(126, 229, num(2.15) + ' m\u00b3', at='end', bold=True)
    for shares, x1, y1, x2, y2, at in ((SHARES[1], 263, 382, 263, 367, 'middle'), (SHARES[2], 150, 186, 156, 188, 'end')):
        X, Y = q(float(shares[0]), float(shares[1]))
        s.line(X - (6 if at == 'end' else 0), Y + (-4 if at == 'end' else 8), x2, y2, GREY, 1.3)
        s.text(x1, y1 + (5 if at == 'end' else 0), num(volume(shares), 2) + ' m\u00b3', at=at, bold=True)
    s.text(14, 30, t['edge'], at='start', size=15)
    return s


def well(t, num):
    s = Sheet(700, 410)
    p = Plane(300, 378, 88)
    s.ring(*p(0, 2), 2 * 88, colour=GREY, width=1.8)
    s.ring(*p(0, 2), sqrt(7) / 2 * 88, colour=ORANGE, width=2.5, dash='')
    s.curve([p(k / 40, (k / 40) ** 2) for k in range(-82, 83)], BLUE, 6)
    X, Y = p(0, 2)
    s.line(X, Y, *p(0, 0), GREY, 3, '8 6')
    for sign in (-1, 1):
        x, y = p(sign * NEAR, 1.5)
        s.line(X, Y, x, y, INK, 4)
        a, b = (X - x) / hypot(X - x, Y - y) * 13, (Y - y) / hypot(X - x, Y - y) * 13
        m, n = (-b, a) if sign > 0 else (b, -a)
        s.path(f'M{x + a:.1f} {y + b:.1f}L{x + a - m:.1f} {y + b - n:.1f}L{x - m:.1f} {y - n:.1f}', stroke=INK, width=1.8)
        s.dot(x, y, INK, 7)
    s.dot(*p(0, 0), GREY, 8)
    s.dot(X, Y, ORANGE, 12)
    s.text(X, Y - 22, t['well'], bold=True)
    s.text(p(.72, 0)[0], p(0, 1.9)[1], '132 m', bold=True)
    s.text(X + 10, p(0, .95)[1], '200 m', at='start')
    s.text(X + 130, 398, t['bend'], at='start', size=15)
    s.line(X + 12, 380, X + 124, 393, GREY, 1.3)
    s.text(p(2, 0)[0] + 14, 66, t['stream'], at='start', bold=True)
    s.line(20, 380, 108, 380, INK, 2)
    s.text(64, 370, '100 m', size=14)
    return s


def ring(t, num):
    s = Sheet(700, 410)
    p = Plane(270, 205, 78)
    for level in (1, 2, 3, 4, 5, 6):
        strong = level in (1, 6)
        for piece in contour(hollow, level, (-2.45, 2.45, -2.45, 2.45), 110):
            s.curve([p(*m) for m in piece], BLUE if strong else '#b9cde4', 3 if strong else 1.3)
    s.ring(*p(0, 0), 78, colour=ORANGE, width=5, dash='')
    for (x, y), number in ((LONG, 6), (SHORT, 1)):
        for sign in (1, -1):
            s.dot(*p(sign * x, sign * y), INK, 6)
        X, Y = p(x, y)
        if number == 6:
            s.arrow(X, Y, X + 2 * number * 15 * x, Y - 2 * number * 15 * y, BROWN, 3.5)
            s.text(X + 84, Y - 8, t['ah'], at='start', size=15)
            s.text(X + 84, Y + 13, t['six'], at='start', size=15, bold=True)
        else:  # the arrow of the height beside that of the ring, for the two are equal
            s.arrow(X + 11 * y, Y + 11 * x, X + 30 * x + 11 * y, Y - 30 * y + 11 * x, BROWN, 3.5, head=12)
        s.arrow(X, Y, X + 30 * x, Y - 30 * y, INK, 5, head=12)
    X, Y = p(*SHORT)
    s.line(X + 20, Y + 21, 424, Y + 8, GREY, 1.3)
    s.text(430, Y + 12, t['one'], at='start', size=15, bold=True)
    s.dot(*p(0, 0), GREY, 4)
    for level in (1, 6):  # the numbers at the two lines
        x, y = (-.28, 0) if level == 1 else SHORT
        scale = sqrt(level) if level == 6 else 1
        X, Y = p(x * scale, y * scale)
        s.text(X + (24 if level == 6 else 0), Y + 5, num(level), BLUE, bold=True, size=18, at='start' if level == 6 else 'middle')
    s.text(470, 330, t['ring'], at='start', size=15)
    s.text(470, 352, t['cont'], at='start', size=15)
    s.line(430, 325, 462, 325, ORANGE, 5)
    s.line(430, 347, 462, 347, BLUE, 3)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


TEXT = {
    'en': {'semi': False, 'corner': 'corner on the shell', 'inside': 'inside 4 m long, 3 m wide, 2 m high', 'rod': 'fishing rod', 'to': ['share of the length', 'share of the width', 'share of the height'],
           'lines': 'On each blue line', 'lines2': 'one volume:', 'equal': 'equal shares', 'his': "Oliver's box", 'edge': 'on the border: volume 0', 'well': 'well', 'bend': "Oliver's place", 'stream': 'stream',
           'ah': 'arrow of the height:', 'six': '6 times as long', 'one': 'both arrows equally long', 'ring': 'the ring', 'cont': 'heights 1 and 6',
           'road': [('the best place', 'on something that holds it'), ('shares', 'three numbers, sum 1'), ('equal shares', 'the largest box'), ('product and sum', 'inequality of the means'), ('the pipe', 'a right angle, and compare'), ('the ring', 'multiplier = eigenvalue')],
           'titles': ['A stone egg with a box in it whose eight corners lie on the shell', 'Four boxes from long and thin to equal shares, with volumes from 2.15 to 4.62 cubic metres and bars that show the shares',
                      'A triangle with closed lines of equal volume round its middle and four dots, the best one in the middle', 'A bent stream, a well above it, two pipes of 132 metres that meet it at right angles and a dashed line of 200 metres to the place of Oliver',
                      'A circle between two ellipses: the larger one touches it from outside at two places, the smaller one from inside at two places', 'Six boxes with the steps of the tale']},
    'vi': {'semi': True, 'corner': 'góc nằm trên vỏ', 'inside': 'bên trong dài 4 m, rộng 3 m, cao 2 m', 'rod': 'cần câu', 'to': ['phần chia cho dài', 'phần chia cho rộng', 'phần chia cho cao'],
           'lines': 'Trên mỗi đường xanh', 'lines2': 'thể tích như nhau:', 'equal': 'chia đều', 'his': 'hộp của Oliver', 'edge': 'trên cạnh: thể tích 0', 'well': 'giếng', 'bend': 'chỗ của Oliver', 'stream': 'suối',
           'ah': 'mũi tên của độ cao:', 'six': 'dài gấp 6 lần', 'one': 'hai mũi tên dài bằng nhau', 'ring': 'chiếc vòng', 'cont': 'độ cao 1 và 6',
           'road': [('chỗ tốt nhất', 'nằm trên một thứ giữ nó'), ('các phần chia', 'ba số, tổng bằng 1'), ('chia đều', 'cái hộp lớn nhất'), ('tích và tổng', 'hai trung bình'), ('ống nước', 'góc vuông, rồi so sánh'), ('chiếc vòng', 'nhân tử là trị riêng')],
           'titles': ['Quả trứng đá với cái hộp bên trong, tám góc hộp nằm trên vỏ', 'Bốn cái hộp, từ dài và hẹp đến chia đều, thể tích từ 2,15 đến 4,62 mét khối, và các thanh cho thấy phần chia',
                      'Hình tam giác với những đường khép kín có cùng thể tích quanh điểm giữa và bốn chấm, chấm tốt nhất ở chính giữa', 'Con suối uốn cong, cái giếng phía trên, hai ống dài 132 mét gặp suối theo góc vuông và một đường đứt 200 mét tới chỗ của Oliver',
                      'Đường tròn nằm giữa hai elip: elip lớn chạm nó từ phía ngoài ở hai chỗ, elip nhỏ chạm từ phía trong ở hai chỗ', 'Sáu ô ghi các bước của truyện']},
}


def draw(lang, t, num):
    for n, picture in enumerate((egg, boxes, triangle, well, ring, road), 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
