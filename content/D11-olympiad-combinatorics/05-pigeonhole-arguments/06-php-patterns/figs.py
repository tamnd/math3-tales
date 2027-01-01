"""The eight pictures of D11 5.6, drawn from the nails of sums.py."""
from itertools import combinations
from math import hypot

from sheet import BLUE, INK, ORANGE, Sheet, both
from sums import EIGHT, FIVE, FOUR, HIGH, WIDE, A, B, C, P, Q, inside, string, turn

WOOD, CHALK = '#efe2c8', '#8d8272'
YELLOW, PINK, SKY = '#f5e08a', '#f2bdb0', '#b9d6f0'  # inside, behind a corner, beyond a side
BACK = [(1.8, 1.2), (10, 1.6), (8.8, 5.8), (2.8, 5.2)]
TEXT = {
    'en': dict(good='no dent', bad='a dent at each try', corners=['five corners', 'four corners', 'three corners'], ruler='ruler', one='two corners on this side', other='one corner on this side', frame='no dent',
               road=[('A fifth nail', 'can one spoil the cloth?'), ('Eighteen rooms', 'fail: only this board'), ('A tight string', '5, 4 or 3 corners'),
                     ('Ruler at a corner', 'a corner stays a corner'), ('Ruler through two nails', 'two sides for three corners'), ('The frame', 'two corners, two inner nails')],
               titles=['Two boards with four nails. The left frame has no dent, the right one runs inwards at the inner nail',
                       'Six chalk lines through four nails cut the board into eighteen numbered rooms, six yellow, six pink and six blue',
                       'Three boards with a tight string that has five, four and three corners',
                       'A ruler touches one corner nail of five. Another nail is crossed out',
                       'A triangle with two inner nails P and Q. The line through them has A and B below and C above',
                       'The frame from A, B, Q and P with a ruler at each corner',
                       'Eight nails on a board and the string round them. A frame through the four corners and one inner nail has a dent',
                       'Six steps from the fifth nail to the frame']),
    'vi': dict(good='không lõm', bad='kiểu nào cũng lõm', corners=['năm góc', 'bốn góc', 'ba góc'], ruler='thước', one='phía này có hai góc', other='phía này có một góc', frame='không lõm',
               road=[('Cái đinh thứ năm', 'có phá được tấm vải?'), ('Mười tám ô', 'hỏng: chỉ cho tấm gỗ này'), ('Sợi dây căng', '5, 4 hoặc 3 góc'),
                     ('Thước ở một góc', 'góc thì vẫn là góc'), ('Thước qua hai đinh', 'hai phía cho ba góc'), ('Cái khung', 'hai góc, hai đinh trong')],
               titles=['Hai tấm gỗ với bốn cái đinh. Khung bên trái không lõm, khung bên phải lõm vào ở cái đinh bên trong',
                       'Sáu đường phấn qua bốn cái đinh chia tấm gỗ thành mười tám ô có đánh số, sáu ô vàng, sáu ô hồng và sáu ô xanh',
                       'Ba tấm gỗ với vòng dây căng có năm, bốn và ba góc',
                       'Cây thước chạm một cái đinh góc trong năm cái. Một cái khác bị gạch chéo',
                       'Tam giác có hai cái đinh P và Q bên trong. Đường thẳng qua chúng có A và B ở dưới, C ở trên',
                       'Khung tạo bởi A, B, Q và P, mỗi góc có một cây thước',
                       'Tám cái đinh trên tấm gỗ và vòng dây quanh chúng. Khung qua bốn góc và một cái đinh bên trong bị lõm',
                       'Sáu bước từ cái đinh thứ năm đến cái khung']),
}


class Board:
    def __init__(self, s, x, y, u):
        self.s, self.x, self.y, self.u = s, x, y, u
        s.rect(x, y, WIDE * u, HIGH * u, WOOD, INK, 2, 4)

    def at(self, p):
        return self.x + self.u * p[0], self.y + self.u * p[1]

    def poly(self, nails, fill='none', colour=BLUE, width=3, opacity=1):
        self.s.poly([self.at(p) for p in nails], fill, colour, width, opacity)

    def nail(self, p, name='', dx=0, dy=-14, r=6, fill=INK):
        x, y = self.at(p)
        self.s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2"/>')
        if name:
            self.s.text(x + dx, y + dy, name, bold=True, size=18)

    def through(self, p, q, colour=CHALK, width=1.5, dash='', gap=0):
        """The line through p and q, cut off at the edge of the board."""
        dx, dy = q[0] - p[0], q[1] - p[1]
        cuts = []
        for start, way, high in ((p[0], dx, WIDE), (p[1], dy, HIGH)):
            if abs(way) > 1e-9:
                cuts.append(sorted(((gap - start) / way, (high - gap - start) / way)))
        a, b = max(c[0] for c in cuts), min(c[1] for c in cuts)
        ends = [(p[0] + t * dx, p[1] + t * dy) for t in (a, b)]
        self.s.line(*self.at(ends[0]), *self.at(ends[1]), colour, width, dash)

    def ruler(self, nails, k, half=1.2, colour=ORANGE):
        """A ruler at the corner k: it runs as the way from the corner before to the corner after."""
        p, a, z = nails[k], nails[k - 1], nails[(k + 1) % len(nails)]
        way = (z[0] - a[0], z[1] - a[1])
        n = hypot(*way)
        ends = [(p[0] + k * half * way[0] / n, p[1] + k * half * way[1] / n) for k in (-1, 1)]
        self.s.line(*self.at(ends[0]), *self.at(ends[1]), colour, 5)


def first(s, t):
    b = Board(s, 10, 10, 27)
    b.poly(BACK, '#9cc4e4', opacity=.7)
    for p in BACK:
        b.nail(p)
    s.text(10 + 6 * 27, 222, t['good'])
    b = Board(s, 366, 10, 27)
    b.poly([A, P, B, C], '#9cc4e4', opacity=.7)
    for p in (A, B, C, P):
        b.nail(p)
    s.text(366 + 6 * 27, 222, t['bad'])


def cut(room, p, q):
    """The two parts of a room on the two sides of the line through p and q. A part may be empty."""
    parts = [], []
    for a, z in zip(room, room[1:] + room[:1], strict=True):
        u, v = turn(p, q, a), turn(p, q, z)
        for k in (0, 1):
            if (u, -u)[k] > -1e-9:
                parts[k].append(a)
        if min(abs(u), abs(v)) > 1e-9 and u * v < 0:
            m = (a[0] + u / (u - v) * (z[0] - a[0]), a[1] + u / (u - v) * (z[1] - a[1]))
            for part in parts:
                part.append(m)
    return [part for part in parts if len(part) > 2]


def second(s, t):
    b = Board(s, 62, 10, 48)
    found = [[(0, 0), (WIDE, 0), (WIDE, HIGH), (0, HIGH)]]
    for p, q in combinations((A, B, C, P), 2):
        found = [part for room in found for part in cut(room, p, q)]
    assert len(found) == 18
    places = []
    for room in found:
        x, y = (sum(p[k] for p in room) / len(room) for k in (0, 1))
        places.append((y, x))
        b.poly(room, YELLOW if inside((x, y)) else PINK if len(string([A, B, C, P, (x, y)])) == 3 else SKY, 'none')
    for p, q in combinations((A, B, C, P), 2):
        b.through(p, q, INK)
    s.rect(62, 10, WIDE * 48, HIGH * 48, stroke=INK, width=2, r=4)
    for k, (y, x) in enumerate(sorted(places)):
        px, py = b.at((x, y))
        s.text(px, py + 5, k + 1, INK, size=14)
    for p in (A, B, C, P):
        b.nail(p, r=7)


def third(s, t):
    for k, nails in enumerate((FIVE, FOUR, [A, B, C, P, Q])):
        b = Board(s, 8 + 232 * k, 10, 18.3)
        b.poly(string(nails))
        for p in nails:
            b.nail(p, r=5, fill=INK if p in string(nails) else '#fff')
        s.text(118 + 232 * k, 164, t['corners'][k])


def fourth(s, t):
    b = Board(s, 130, 10, 36)
    b.poly(string(FIVE), width=2.5)
    b.ruler(FIVE, 1, 4.2)
    for p in FIVE:
        b.nail(p)
    x, y = b.at(FIVE[3])
    for d in (-1, 1):
        s.line(x - 13, y - 13 * d, x + 13, y + 13 * d, ORANGE, 4)
    x, y = b.at(FIVE[1])
    s.text(x + 118, y + 8, t['ruler'], at='start', bold=True)


def fifth(s, t):
    b = Board(s, 20, 10, 38)
    b.poly([A, B, C], width=2.5)
    b.through(P, Q, ORANGE, 5, gap=.15)
    names(b)
    s.text(490, 172, t['one'], at='start', size=15)
    s.text(490, 60, t['other'], at='start', size=15)


def names(b, c=True):
    for p, name, dx, dy in ((A, 'A', -16, 18), (B, 'B', 18, 16), (C, 'C', 18, 2), (P, 'P', -4, -16), (Q, 'Q', 4, 26 if c else -16)):
        if c or name != 'C':
            b.nail(p, name, dx, dy, fill='#fff' if name in 'PQ' else INK)


def sixth(s, t):
    b = Board(s, 120, 10, 38)
    b.poly([A, B, Q, P], '#9cc4e4', opacity=.7)
    for k in range(4):
        b.ruler([A, B, Q, P], k)
    names(b, c=False)
    s.text(*b.at((6, 4.6)), t['frame'])


def seventh(s, t):
    s.rect(110, 10, 480, 300, WOOD, INK, 2, 4)
    def at(nails):
        return [(140 + 35 * x, 34 + 36 * y) for x, y in nails]
    hull, dent = string(EIGHT), (8, 3)
    s.poly(at([*hull[:2], dent, *hull[2:]]), '#9cc4e4', BLUE, 3, .7)
    for a, z in zip(hull, hull[1:] + hull[:1], strict=True):
        s.line(*at([a])[0], *at([z])[0], INK, 2, '6 5')
    for x, y in at(EIGHT):
        s.dot(x, y, INK, 6.5)
    s.dot(*at([dent])[0], ORANGE, 8)


def eighth(s, t):
    s.road(t['road'], w=206)


def draw(lang, t, num):
    for k, (paint, high) in enumerate(((first, 236), (second, 356), (third, 176), (fourth, 272), (fifth, 286), (sixth, 286), (seventh, 320), (eighth, 214))):
        s = Sheet(700, high)
        paint(s, t)
        s.save(f'0{k + 1}', lang, t['titles'][k])


both(draw, TEXT)
