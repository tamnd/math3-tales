"""The pictures of D11 4.3: the five on the floor, their throws, the two cases, three pairs, the seven pegs and the shortest distance."""
from math import hypot, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import APART, FIVE, PEGS, SIX, closest, dry, lines, square, throws

TEXT = {
    'en': dict(names=dict(cat='the cat', alice='Alice', oliver='Oliver', abel='the professor', sailor='the sailor'), step='1 step', dry='stays dry', out='these two go out',
               left='three are left', two='exactly two pegs', peg='the two nearest pegs', g='g', short='shorter',
               road=[('The shortest distance', 'finitely many distances'), ('Two hit each other', 'nobody is nearer to them'), ('The others', 'too few sponges, or a smaller puzzle'), ('Somebody is dry', 'if the number is odd')],
               titles=['A floor of squares with the places of the cat, Alice, Oliver, the professor and the sailor', 'The same floor with five arrows. The professor and the sailor throw at each other',
                       'Five people. P and Q throw at each other, R and S throw at each other, and T throws at S', 'Three pairs of people, each pair throws at each other',
                       'Seven pegs in a triangle with nine lines. Three dashed lines join the middles of the sides', 'The line g with the pegs A, B and C, the peg P above it, and the slanted line from P to C',
                       'Four boxes: the shortest distance, two hit each other, the others, somebody is dry']),
    'vi': dict(names=dict(cat='con mèo', alice='Alice', oliver='Oliver', abel='giáo sư', sailor='bác thủy thủ'), step='1 bước', dry='còn khô', out='hai người này đi ra',
               left='còn lại ba người', two='đúng hai chốt', peg='hai chốt gần nhau nhất', g='g', short='ngắn hơn',
               road=[('Khoảng cách ngắn nhất', 'chỉ có hữu hạn khoảng cách'), ('Hai người ném trúng nhau', 'không ai gần họ hơn'), ('Những người khác', 'thiếu mút, hoặc câu đố nhỏ lại'), ('Có người còn khô', 'nếu số người là số lẻ')],
               titles=['Sàn nhà kẻ ô với chỗ đứng của con mèo, Alice, Oliver, giáo sư và bác thủy thủ', 'Vẫn sàn nhà ấy với năm mũi tên. Giáo sư và bác thủy thủ ném vào nhau',
                       'Năm người. P và Q ném vào nhau, R và S ném vào nhau, còn T ném vào S', 'Ba cặp người, hai người trong mỗi cặp ném vào nhau',
                       'Bảy cái chốt trong một tam giác với chín đường thẳng. Ba đường nét đứt nối các điểm giữa cạnh', 'Đường thẳng g với các chốt A, B và C, chốt P ở phía trên, và đường xiên từ P đến C',
                       'Bốn chiếc hộp: khoảng cách ngắn nhất, hai người ném nhau, những người khác, có người còn khô']),
}
SIDE = dict(cat=(0, -20, 'middle'), alice=(0, -20, 'middle'), oliver=(0, -20, 'middle'), abel=(-4, 32, 'middle'), sailor=(6, -18, 'middle'))


def squares(s, x0, y0, unit, xs, ys):
    """A floor of squares, and the place of a point on it."""
    s.rect(x0 + xs[0] * unit, y0 - ys[1] * unit, (xs[1] - xs[0]) * unit, (ys[1] - ys[0]) * unit, SAND)
    for i in range(xs[0], xs[1] + 1):
        s.line(x0 + i * unit, y0 - ys[0] * unit, x0 + i * unit, y0 - ys[1] * unit, '#ddd5c3' if i else '#cbbf9f', 1)
    for j in range(ys[0], ys[1] + 1):
        s.line(x0 + xs[0] * unit, y0 - j * unit, x0 + xs[1] * unit, y0 - j * unit, '#ddd5c3' if j else '#cbbf9f', 1)
    return lambda p: (x0 + p[0] * unit, y0 - p[1] * unit)


def fly(s, a, b, r=14, beside=0, colour=ORANGE):
    """An arrow from one person to another that stops before the dot. beside moves it to its left side."""
    d = hypot(b[0] - a[0], b[1] - a[1])
    c, e = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    s.arrow(a[0] + r * c + beside * e, a[1] + r * e - beside * c, b[0] - r * c + beside * e, b[1] - r * e - beside * c, colour, 3.5)


def all_throws(s, place, at):
    hit = throws(place)
    for a, b in hit.items():
        fly(s, at(place[a]), at(place[b]), beside=5 if hit[b] == a else 0)


def five(t, num, arrows):
    s = Sheet(700, 330)
    at = squares(s, 502, 262, 44, (-11, 4), (-1, 5))
    if arrows:
        all_throws(s, FIVE, at)
        for a, b in throws(FIVE).items():
            if a != 'sailor':
                (x1, y1), (x2, y2) = at(FIVE[a]), at(FIVE[b])
                s.text((x1 + x2) / 2 + (30 if a == 'oliver' else 0), (y1 + y2) / 2 + (-18 if a == 'abel' else 5 if a == 'oliver' else 28), num(sqrt(square(FIVE[a], FIVE[b])), 1), bold=True, size=15)
    for who, p in FIVE.items():
        x, y = at(p)
        s.dot(x, y, INK if who == 'cat' else BLUE, 10)
        dx, dy, a = SIDE[who]
        if arrows and who == 'sailor':
            dy = 32
        if arrows and who == 'abel':
            dx, dy = -14, 32
        s.text(x + dx, y + dy, t['names'][who], at=a, size=15)
    if not arrows:
        x, y = at((-9, 0))
        s.size(x, y, x + 44, y, t['step'])
    return s


def problem(t, num):
    return five(t, num, False)


def aimed(t, num):
    return five(t, num, True)


def apart(t, num):
    s = Sheet(700, 400)
    at = squares(s, 92, 338, 52, (-1, 10), (-1, 6))
    x, y = at((.5, 0))
    s.ring(x, y, 62, 34)
    s.text(x + 14, y - 48, t['out'], size=15)
    s.ring(*at((7, 2.6)), 112, 156, turn=-8)
    s.text(*at((4.5, 5.1)), t['left'], size=15)
    all_throws(s, APART, at)
    for who, p in APART.items():
        x, y = at(p)
        s.dot(x, y, ORANGE if who in dry(APART) else BLUE, 13, who)
        if who in dry(APART):
            s.text(x - 12, y + 32, t['dry'], at='end', size=15, bold=True)
    return s


def pairs(t, num):
    s = Sheet(700, 372)
    at = squares(s, 150, 322, 44, (-1, 10), (-1, 7))
    all_throws(s, SIX, at)
    for who, p in SIX.items():
        s.dot(*at(p), BLUE, 13, who)
    return s


def pegs(t, num):
    s = Sheet(700, 380)
    unit, x0, y0 = 34, 90, 342

    def at(p):
        return x0 + p[0] * unit, y0 - p[1] * unit
    for line in lines(PEGS):
        a, b = min(PEGS[k] for k in line), max(PEGS[k] for k in line)
        (x1, y1), (x2, y2) = at(a), at(b)
        d = hypot(x2 - x1, y2 - y1)
        c, e = (x2 - x1) / d * 26, (y2 - y1) / d * 26
        two = len(line) == 2
        s.line(x1 - c, y1 - e, x2 + c, y2 + e, ORANGE if two else GREY, 3.5 if two else 1.8, '10 7' if two else '')
    near = closest(dict(enumerate(PEGS)))
    for k, p in enumerate(PEGS):
        s.dot(*at(p), BLUE if k in near else INK, 9)
    s.line(470, 110, 520, 110, ORANGE, 3.5, '10 7')
    s.text(532, 115, t['two'], at='start', size=15)
    s.dot(484, 146, BLUE, 8)
    s.dot(506, 146, BLUE, 8)
    s.text(532, 151, t['peg'], at='start', size=15)
    return s


def shortest(t, num):
    s = Sheet(700, 320)
    y, px, py, bx, cx = 250, 170, 60, 300, 560
    s.line(40, y, 680, y, INK, 2)
    s.text(670, y - 12, t['g'], size=18, italic=True)
    d = hypot(cx - px, y - py)
    c, e = (cx - px) / d, (y - py) / d
    s.line(px - 50 * c, py - 50 * e, cx + 60 * c, y + 60 * e, GREY, 2)
    k = (bx - px) * c + (y - py) * e
    fx, fy = px + k * c, py + k * e
    s.poly([(bx, y), (fx, fy), (cx, y)], fill=ORANGE, opacity=.18)
    s.line(px, py, px, y, BLUE, 5)
    s.line(bx, y, fx, fy, ORANGE, 6)
    for x, y1, (ux, uy), (vx, vy) in ((px, y, (11, 0), (0, -11)), (fx, fy, (c * 11, e * 11), (-e * 11, c * 11))):     # the marks of the right angles
        s.poly([(x + ux, y1 + uy), (x + ux + vx, y1 + uy + vy), (x + vx, y1 + vy)], stroke=INK, width=1.5, closed=False)
    for x, y1, name, dx, dy in ((px, py, 'P', 18, -6), (80, y, 'A', 0, 30), (bx, y, 'B', 0, 30), (cx, y, 'C', -4, 30)):
        s.dot(x, y1, INK, 8)
        s.text(x + dx, y1 + dy, name, size=18, bold=True)
    s.text(px, y + 30, 'F', size=18, bold=True)
    s.text((bx + fx) / 2 - 12, (y + fy) / 2 + 6, t['short'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 222)
    s.road(t['road'], each=2, w=300)
    return s


def draw(lang, t, num):
    for k, make in enumerate((problem, aimed, apart, pairs, pegs, shortest, road)):
        make(t, num).save(f'{k + 1:02}', lang, t['titles'][k])


both(draw, TEXT)
