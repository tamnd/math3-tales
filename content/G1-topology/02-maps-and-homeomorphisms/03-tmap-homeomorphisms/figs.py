"""Pictures of tale 2.3: a cup that turns to a ring, a knot, a strip and a circle, scissors, a pantry and a lamp on a hoop."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import grow, hoop, shrink

TEXT = {
    'en': dict(cup='a cup, cut open', dent='the hollow shrinks', lump='a lump with a handle', ring='a ring', finger='the orange dot is the finger', seam='the cut', plain='the ring', knot='the ring with the knot',
               strip='the strip', circle='the circle', bend='bend', u='U', uu='the image of U', noroom='on the circle, but not in the image of U', oneless='one point taken out', one='one piece', two='two pieces',
               pantry='the pantry', road_='the road without an end', lamp='the lamp', line='the line', place='place', hoop_='the hoop',
               found='found', road=[('Two spaces, X and Y', 'are they the same?'), ('Look for a map', 'one partner for each point'), ('Look for a property', 'that such maps must keep'), ('No tear, there and back', 'X and Y are homeomorphic'), ('Nothing found yet', 'this proves nothing'), ('Only one of them has it', 'they are not homeomorphic')],
               titles=['Four stages in clay. The hollow of a cup gets shallower and is gone, and the lump goes into the handle, in which a finger stays.',
                       'Twelve numbered beads on a plain ring and on a knotted ring, in the same order.',
                       'A strip from 0 to 1 with its first quarter painted, and the circle into which it is bent, with the painted quarter above the seam.',
                       'A circle without one point is one arc. A strip without its middle point is two strips.',
                       'Points of a short line from minus 1 to 1 are joined to the whole numbers from minus 9 to 9 on a long line.',
                       'A lamp on top of a hoop with rays through points of the hoop to the places 0, 1, 2 and minus 3 of a line through the middle.',
                       'A chart. Two spaces: on the left one looks for a map that does not tear there or back, on the right for a property that only one of them has. Nothing found proves nothing.']),
    'vi': dict(cup='chiếc cốc cắt đôi', dent='lòng cốc nông dần', lump='cục đất có quai', ring='chiếc nhẫn', finger='chấm màu cam là ngón tay', seam='chỗ cắt', plain='chiếc nhẫn', knot='chiếc nhẫn có nút thắt',
               strip='dải đồng', circle='đường tròn', bend='uốn', u='U', uu='ảnh của U', noroom='thuộc đường tròn, nhưng ngoài ảnh của U', oneless='bỏ đi một điểm', one='một mảnh', two='hai mảnh',
               pantry='buồng kho', road_='con đường dài vô tận', lamp='ngọn đèn', line='đường thẳng', place='vị trí', hoop_='chiếc vòng',
               found='tìm được', road=[('Hai không gian X, Y', 'có là một không?'), ('Tìm một ánh xạ', 'mỗi điểm đúng một bạn'), ('Tìm một tính chất', 'mà ánh xạ ấy phải giữ'), ('Đi, về đều không rách', 'X và Y đồng phôi'), ('Chưa tìm ra', 'chưa chứng minh được gì'), ('Chỉ một bên có', 'X và Y không đồng phôi')],
               titles=['Bốn chặng nặn đất sét. Lòng cốc nông dần rồi mất, cục đất dồn vào quai, và ngón tay vẫn ở trong quai.',
                       'Mười hai hạt có đánh số trên một chiếc nhẫn trơn và trên một chiếc nhẫn có nút thắt, theo cùng thứ tự.',
                       'Dải từ 0 đến 1 với một phần tư đầu được tô màu, và đường tròn uốn từ dải ấy, phần tô màu nằm phía trên mối nối.',
                       'Đường tròn bỏ một điểm là một cung. Dải đồng bỏ điểm giữa là hai dải.',
                       'Các điểm của một đoạn ngắn từ âm 1 đến 1 được nối với các số nguyên từ âm 9 đến 9 trên một đường dài.',
                       'Ngọn đèn trên đỉnh vòng, các tia đi qua những điểm của vòng đến các vị trí 0, 1, 2 và âm 3 của đường thẳng qua giữa vòng.',
                       'Sơ đồ. Hai không gian: bên trái tìm một ánh xạ đi và về đều không rách, bên phải tìm một tính chất chỉ một bên có. Chưa tìm ra thì chưa chứng minh được gì.']),
}


def edge(s, x, y1, y2, solid, width=3):
    s.line(x, y1, x, y2, INK, width, '' if solid else '4 5')


def clay(t, num):
    s = Sheet(700, 214)
    top, low = 48, 148
    # a body and the place on its right side where the handle grows
    shapes = (('cup', f'M34 {top}V{low}H112V{top}H98V{low - 16}H48V{top}Z', 105, 13),
              ('dent', f'M210 {top + 10}V{low}H288V{top + 10}H270Q249 {top + 58} 228 {top + 10}Z', 280, 14),
              ('lump', f'M396 {top + 34}Q382 {low - 4} 406 {low}T462 {low - 12}Q470 {top + 36} 460 {top + 14}T396 {top + 34}Z', 456, 16))
    for k, (name, body, x, w) in enumerate(shapes):
        ear = f'M{x} 70C{x + 56} 58 {x + 56} 138 {x} 126'
        s.path(ear, stroke=INK, width=w + 5)
        s.path(body, fill=INK, stroke=INK, width=5)
        s.path(ear, stroke=SAND, width=w)
        s.path(body, fill=SAND)
        s.dot(x + (21 if k < 2 else 23), 98, ORANGE, 8)
        s.text((92, 262, 446)[k], 182, t[name], size=15)
        s.arrow((166, 342, 520)[k], 98, (196, 376, 552)[k], 98, GREY, 2.5)
    for colour, w in ((INK, 26), (SAND, 21)):
        s.ring(620, 98, 32, 34, colour, w, '')
    s.dot(620, 98, ORANGE, 9)
    s.text(620, 182, t['ring'], size=15)
    s.text(350, 206, t['finger'], size=14)
    return s


def knot(t, num):
    s = Sheet(700, 316)
    n = 12
    r = 92
    cx, cy = 168, 146
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="15"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{SAND}" stroke-width="11"/>')
    for k in range(n):
        a = 2 * pi * (k + .5) / n - pi / 2
        s.dot(cx + r * cos(a), cy + r * sin(a), '#fff', 12)
        s.ring(cx + r * cos(a), cy + r * sin(a), 12, 12, BLUE, 2, '')
        s.text(cx + r * cos(a), cy + r * sin(a) + 5, k + 1, size=14)
    s.line(cx, cy - r - 13, cx, cy - r + 13, ORANGE, 4)
    s.text(cx, cy - r - 20, t['seam'], size=14)
    s.text(cx, 304, t['plain'], bold=True)
    ox, oy, z = 500, 138, 43
    shift = pi / 3  # so no bead sits where the string crosses itself

    def at(u):
        return ox + z * (sin(u) + 2 * sin(2 * u)), oy - z * (cos(u) - 2 * cos(2 * u))

    pieces = 120
    arcs = sorted(range(pieces), key=lambda k: round(-sin(3 * 2 * pi * (k + .5) / pieces), 6))
    for k in arcs:
        pts = [at(2 * pi * (k + j / 4) / pieces) for j in range(-2, 7)]
        s.curve(pts, INK, 15)
        s.curve([at(2 * pi * (k + j / 4) / pieces) for j in range(-3, 8)], SAND, 11)
    for k in range(n):
        x, y = at(2 * pi * k / n + shift)
        s.dot(x, y, '#fff', 12)
        s.ring(x, y, 12, 12, BLUE, 2, '')
        s.text(x, y + 5, k + 1, size=14)
    x, y = at(shift - pi / n)
    x1, y1 = at(shift - pi / n + .01)
    long = hypot(x1 - x, y1 - y) / 13
    s.line(x - (y1 - y) / long, y + (x1 - x) / long, x + (y1 - y) / long, y - (x1 - x) / long, ORANGE, 4)
    s.text(x + 18, y + 5, t['seam'], at='start', size=14)
    s.text(ox, 304, t['knot'], bold=True)
    return s


def strip(t, num):
    s = Sheet(700, 300)
    x = lambda v: 40 + 250 * v
    y = 150
    s.text(x(.5), 34, t['strip'], bold=True)
    s.line(x(0), y, x(1), y, INK, 3)
    s.rect(x(0), y - 9, x(.25) - x(0), 18, BLUE, opacity=.6)
    edge(s, x(0), y - 15, y + 15, True)
    edge(s, x(.25), y - 15, y + 15, False)
    edge(s, x(1), y - 15, y + 15, False)
    for v, w in ((0, '0'), (.25, '¼'), (.5, '½'), (.75, '¾'), (1, '1')):
        s.text(x(v), y + 40, w, size=15)
    s.text(x(.125), y - 24, t['u'], BLUE, bold=True)
    s.arrow(326, y - 10, 386, y - 10, GREY, 2.5)
    s.text(356, y - 24, t['bend'], size=15)
    cx, r = 500, 88
    s.text(cx, 34, t['circle'], bold=True)
    s.add(f'<circle cx="{cx}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="3"/>')
    s.path(f'M{cx + r} {y}A{r} {r} 0 0 0 {cx} {y - r}', stroke=BLUE, width=14, opacity=.6)
    s.line(cx + r - 17, y, cx + r + 17, y, INK, 3)
    s.line(cx, y - r - 15, cx, y - r + 15, INK, 3, '4 5')
    s.path(f'M{cx + r} {y + 3}A{r} {r} 0 0 1 {cx + r * cos(.42):.1f} {y + r * sin(.42):.1f}', stroke=ORANGE, width=8)
    s.text(cx + 78, y - 78, t['uu'], BLUE, 'start', 14)
    s.text(cx + r - 26, y + 5, '0', at='end', size=15)
    s.text(cx, y - r + 34, '¼', size=15)
    s.text(cx - r + 14, y + 5, '½', at='start', size=15)
    s.text(cx, y + r - 14, '¾', size=15)
    s.text(cx + 44, y + r + 34, t['noroom'], ORANGE, size=14)
    s.line(cx + 60, y + r + 18, cx + r * cos(.42) + 4, y + r * sin(.42) + 8, ORANGE, 1.5)
    return s


def scissors(t, num):
    s = Sheet(700, 250)
    s.text(350, 26, t['oneless'], bold=True)
    cx, cy, r = 170, 130, 68
    gap = .12
    s.path(f'M{cx + r * cos(gap):.1f} {cy - r * sin(gap):.1f}A{r} {r} 0 1 0 {cx + r * cos(gap):.1f} {cy + r * sin(gap):.1f}', stroke=BLUE, width=7)
    s.ring(cx + r, cy, 6, 6, INK, 2, '')
    s.text(cx, 236, t['one'], size=15)
    s.line(350, 46, 350, 226, PALE, 2)
    a, m, b, y = 410, 530, 650, 130
    s.line(a, y, m - 9, y, BLUE, 7)
    s.line(m + 9, y, b, y, ORANGE, 7)
    s.ring(m, y, 6, 6, INK, 2, '')
    edge(s, a, y - 14, y + 14, True)
    edge(s, b, y - 14, y + 14, False)
    s.text(m, 236, t['two'], size=15)
    return s


def pantry(t, num):
    s = Sheet(700, 268)
    top = lambda v: 350 + 170 * v
    low = lambda v: 350 + 36 * v
    y1, y2 = 80, 204
    s.line(top(-1), y1, top(1), y1, INK, 3)
    for e in (-1, 1):
        edge(s, top(e), y1 - 14, y1 + 14, False)
    s.line(low(-9.5), y2, low(9.5), y2, INK, 3)
    for k in (-1, 1):
        s.arrow(low(9 * k), y2, low(9.6 * k), y2, INK, 3)
    for k in range(-9, 10):
        u = float(shrink(k))
        colour = ORANGE if k in (0, 1, 9) else BLUE
        s.line(top(u), y1, low(k), y2, colour, 2.4 if k in (0, 1, 9) else 1.3)
        s.dot(top(u), y1, colour, 3.4)
        s.dot(low(k), y2, colour, 4)
        if k % 3 == 0 or abs(k) == 1:
            s.text(low(k), y2 + 26, num(k), size=14)
    for u in (0, .5, .9):
        assert round(grow(u), 6) in (0, 1, 9)
        s.text(top(u) - (6 if u == .9 else 0), y1 - 20, num(u), ORANGE, size=14)
    s.text(top(-1), y1 - 22, num(-1), size=14)
    s.text(top(1) + 6, y1 - 22, 1, size=14)
    s.text(350, 28, t['pantry'], bold=True)
    s.text(350, 260, t['road_'], bold=True)
    return s


def lamp(t, num):
    s = Sheet(700, 290)
    k = 100
    p = lambda u, v: (350 + k * float(u), 156 - k * float(v))
    s.line(*p(-3.3, 0), *p(3.3, 0), INK, 2.5)
    s.ring(*p(0, 0), k, k, INK, 3, '')
    sun = p(0, 1)
    for v in (0, 1, 2, -3):
        u = hoop(v)
        s.line(*sun, *p(*(u if v == 0 else (v, 0))), ORANGE, 2)
        s.dot(*p(*u), BLUE, 6)
        if v != 1:
            s.dot(*p(v, 0), ORANGE, 5)
        s.text(p(v, 0)[0] + (13 if v in (0, 1) else 0), p(v, 0)[1] + 24, num(v), size=15)
        if v in (2, -3):
            x, y = p(*u)
            side = 1 if v > 0 else -1
            s.line(x + 7 * side, y - 5, x + 46 * side, y - 22, GREY, 1.2)
            s.text(x + 50 * side, y - 22, f'({num(float(u[0]))}{" ; " if num(.5) == "0,5" else ", "}{num(float(u[1]))})', BLUE, 'start' if v > 0 else 'end', 15)
    s.dot(*sun, '#fff', 11)
    s.ring(*sun, 11, 11, ORANGE, 3, '')
    s.text(sun[0], sun[1] - 20, t['lamp'], size=15)
    s.text(p(3.3, 0)[0], p(0, 0)[1] - 14, t['line'], at='end', size=15)
    s.text(p(.75, 0)[0] + 10, p(0, -1)[1] - 6, t['hoop_'], at='start', size=15)
    return s


def chart(s, boxes, links, w=196, h=62):
    """Boxes with a title and a short line at (x, y), and arrows between them. An arrow leaves on the side that looks at the other box."""
    for x, y, fill, (title, line) in boxes:
        s.rect(x, y, w, h, fill, INK, r=9)
        s.text(x + w / 2, y + 26, title, bold=True)
        s.text(x + w / 2, y + 47, line, size=14)
    for i, j, words in links:
        (x1, y1), (x2, y2) = boxes[i][:2], boxes[j][:2]
        if y1 == y2:
            right = x2 > x1
            a, b = (x1 + w + 4, x2 - 4) if right else (x1 - 4, x2 + w + 4)
            s.arrow(a, y1 + h / 2, b, y2 + h / 2, INK, 2)
            s.text((a + b) / 2, y1 + h / 2 - 9, words, size=14, bold=True)
        else:
            a, b = (y1 + h + 4, y2 - 4) if y2 > y1 else (y1 - 4, y2 + h + 4)
            s.arrow(x1 + w / 2, a, x2 + w / 2, b, INK, 2)
            s.text((x1 + x2 + w) / 2 + 12, (a + b) / 2 + 5, words, at='start', size=14, bold=True)


def road(t, num):
    s = Sheet(700, 312)
    at = [(243, 14), (12, 126), (474, 126), (12, 238), (243, 238), (474, 238)]
    chart(s, [(x, y, PALE if i in (3, 5) else SAND, words) for i, ((x, y), words) in enumerate(zip(at, t['road'], strict=True))],
          [(0, 1, ''), (0, 2, ''), (1, 3, t['found']), (1, 4, ''), (2, 4, ''), (2, 5, t['found'])], w=214)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((clay, knot, strip, scissors, pantry, lamp, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
