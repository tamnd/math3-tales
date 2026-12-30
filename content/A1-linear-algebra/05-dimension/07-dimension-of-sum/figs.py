"""The seven pictures of A1 5.7, drawn from the numbers in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import LEVEL, NORTH, ORDER, STEEP, THREE, UP, add

GREEN = '#398d76'
BRASS = '#a8811f'
LAND, WALL = '#dfeadb', '#d5e2f2'
TEXT = {
    'en': dict(
        level='Level Country, U', steep='Steep Country, W', road='the road', axes=['east', 'north', 'up'],
        one='(0, 1, 0)', two='(0, 0, 1)', far='(0, 1, 1), in neither', meeting='(2, 0, 0)',
        u='U: 5 keys', w='W: 4 keys', shared='2 keys in both', total='5 + 4 − 2 = 7',
        kinds=['two lines', 'a line and a plane', 'two planes'], common=['common: 0', 'common: 0', 'common: 1'], stone='stone',
        roads=['east', 'north', 'north-east'],
        steps=[('Find U ∩ W', 'what do both reach?'), ('Basis of U ∩ W', 'the common keys'), ('Fill up for U', 'and again for W'), ('dim (U + W)', 'dim U + dim W − common')], third='a third space: use U + W as the new U'),
    'vi': dict(
        level='nước Bằng, U', steep='nước Dốc, W', road='con đường', axes=['đông', 'bắc', 'cao'],
        one='(0, 1, 0)', two='(0, 0, 1)', far='(0, 1, 1), không thuộc nước nào', meeting='(2, 0, 0)',
        u='U: 5 chìa', w='W: 4 chìa', shared='2 chìa ở cả hai bên', total='5 + 4 − 2 = 7',
        kinds=['hai đường thẳng', 'đường thẳng và mặt phẳng', 'hai mặt phẳng'], common=['phần chung: 0', 'phần chung: 0', 'phần chung: 1'], stone='hòn đá',
        roads=['đông', 'bắc', 'đông bắc'],
        steps=[('Tìm U ∩ W', 'cả hai cùng đến đâu?'), ('Cơ sở của U ∩ W', 'các chìa chung'), ('Thêm cho đủ U', 'rồi cho đủ W'), ('dim (U + W)', 'dim U + dim W − chung')], third='còn không gian thứ ba: coi U + W là U mới'),
}
TITLES = {
    'en': ['A plane that lies and a plane that stands on it. They cross in a road',
           'One arrow to the north in the lying plane, one arrow upwards in the standing plane, and their sum outside both',
           'Two long frames that overlap. Three keys, two keys and two keys, seven in all',
           'Two arrows in each country. Both pairs lead to the same place on the road',
           'Three pairs of spaces: two lines that share a point, a line and a plane that share a point, two planes that share a line',
           'Three roads through one stone in one plane, to the east, to the north and to the north-east',
           'Four boxes in a row, from the common part to the dimension of the sum, and a way back for a third space'],
    'vi': ['Một mặt phẳng nằm và một mặt phẳng đứng trên nó. Hai mặt cắt nhau ở một con đường',
           'Một mũi tên lên bắc trong mặt phẳng nằm, một mũi tên lên cao trong mặt phẳng đứng, và tổng của chúng ở ngoài cả hai',
           'Hai khung dài chồng lên nhau một phần. Ba chìa, hai chìa và hai chìa, tất cả là bảy',
           'Mỗi nước có hai mũi tên. Cả hai cặp cùng dẫn đến một chỗ trên con đường',
           'Ba cặp không gian: hai đường thẳng chung một điểm, một đường thẳng và một mặt phẳng chung một điểm, hai mặt phẳng chung một đường thẳng',
           'Ba con đường qua một hòn đá trong một mặt phẳng, về phía đông, phía bắc và đông bắc',
           'Bốn ô nối nhau, từ phần chung đến số chiều của tổng, và một lối quay lại cho không gian thứ ba'],
}


def space(x, y, a, b, c, d):
    """An oblique view. The function gives the place on the sheet of the point (east, north, up)."""
    def p(e, n, u=0):
        return x + e * a + n * b, y - n * c - u * d
    return p


def go(s, a, b, colour, dash=''):
    s.arrow(*a, *b, colour, 4.5, head=14, **({'dash': dash} if dash else {}))


def countries(s, p, e, n, u):
    """The two planes with the road, cut off at e, n and u in both directions."""
    s.poly([p(-e, 0), p(e, 0), p(e, n), p(-e, n)], LAND, INK, 1.5)
    s.poly([p(-e, 0, -u), p(e, 0, -u), p(e, 0, 0), p(-e, 0, 0)], WALL, INK, 1.5)
    s.poly([p(-e, 0, 0), p(e, 0, 0), p(e, 0, u), p(-e, 0, u)], WALL, INK, 1.5, opacity=.72)
    s.poly([p(-e, 0), p(e, 0), p(e, -n), p(-e, -n)], LAND, INK, 1.5, opacity=.82)
    s.line(*p(-e, 0), *p(e, 0), ORANGE, 7)


def compass(s, t, x, y):
    for (dx, dy), word, at, (ox, oy) in (((42, 0), t['axes'][0], 'start', (6, 5)), ((26, -22), t['axes'][1], 'start', (6, 3)), ((0, -46), t['axes'][2], 'middle', (0, -7))):
        s.arrow(x, y, x + dx, y + dy, GREY, 1.5, head=8)
        s.text(x + dx + ox, y + dy + oy, word, at=at, size=14)


def two_countries(t, num):
    s = Sheet(700, 330)
    p = space(320, 176, 62, 46, 40, 66)
    countries(s, p, 3, 1.9, 1.9)
    s.dot(*p(0, 0), BRASS, 8)
    s.text(p(0, 0)[0], p(0, 0)[1] + 25, t['stone'], size=15)
    s.text(p(-2.8, 0, 1.45)[0], p(-2.8, 0, 1.45)[1], t['steep'], at='start', bold=True)
    s.text(p(-2.1, -1.7)[0], p(-2.1, -1.7)[1] - 6, t['level'], at='start', bold=True)
    s.text(p(3, 0)[0] + 12, p(3, 0)[1] + 6, t['road'], at='start', bold=True)
    compass(s, t, 606, 306)
    return s


def outside(t, num):
    s = Sheet(700, 330)
    p = space(290, 214, 78, 74, 58, 118)
    s.poly([p(-2.4, 0), p(3, 0), p(3, 1.7), p(-2.4, 1.7)], LAND, INK, 1.5)
    s.poly([p(-2.4, 0), p(3, 0), p(3, 0, 1.4), p(-2.4, 0, 1.4)], WALL, INK, 1.5, opacity=.6)
    s.poly([p(-2.4, 0), p(3, 0), p(3, -1.3), p(-2.4, -1.3)], LAND, INK, 1.5)
    s.line(*p(-2.4, 0), *p(3, 0), ORANGE, 6)
    o, n, u, x = p(0, 0), p(*NORTH), p(*UP), p(*add(NORTH, UP))
    s.line(*n, *x, GREY, 2, dash='6 5')
    s.line(*u, *x, GREY, 2, dash='6 5')
    go(s, o, n, GREEN)
    go(s, o, u, BLUE)
    go(s, o, x, INK)
    s.dot(*o, BRASS, 8)
    s.text(n[0] + 12, n[1] + 14, t['one'], at='start', bold=True, size=15)
    s.text(u[0] - 12, u[1] + 10, t['two'], at='end', bold=True, size=15)
    s.text(x[0] + 12, x[1] + 2, t['far'], at='start', bold=True, size=15)
    s.text(p(-1.9, -1.1)[0] - 6, p(-1.9, -1.1)[1] - 4, t['level'], at='start', size=15)
    s.text(p(-2.3, 0, 1.2)[0], p(-2.3, 0, 1.2)[1], t['steep'], at='start', size=15)
    s.text(p(3, 0)[0] + 12, p(3, 0)[1] + 8, t['road'], at='start', size=15)
    return s


def key(s, x, y, colour, size=1.0):
    """A key that hangs from the hook at (x, y)."""
    s.line(x, y - 16 * size, x, y - 6 * size, INK, 3)
    s.ring(x, y + 8 * size, 13 * size, colour=colour, width=6 * size, dash='')
    s.line(x, y + 21 * size, x, y + 66 * size, colour, 7 * size)
    s.line(x, y + 62 * size, x + 17 * size, y + 62 * size, colour, 7 * size)
    s.line(x, y + 48 * size, x + 12 * size, y + 48 * size, colour, 6 * size)


def overlap(t, num):
    s = Sheet(700, 262)
    first, second, common = ORDER
    x = [56 + 98 * k for k in range(first + second - common)]
    a, b = x[first - common], x[first - 1]
    s.rect(x[0] - 44, 52, x[first - 1] - x[0] + 88, 140, LAND, INK, 2, r=16, opacity=.8)
    s.rect(a - 36, 68, x[-1] - a + 80, 140, WALL, INK, 2, r=16, opacity=.8)
    for k, v in enumerate(x):
        key(s, v, 104, ORANGE if first - common <= k < first else GREEN if k < first else BLUE, .95)
    s.text(x[0] - 40, 38, t['u'], at='start', bold=True)
    s.text(x[-1] + 40, 38, t['w'], at='end', bold=True)
    s.text((a + b) / 2, 38, t['shared'], bold=True, size=15)
    s.text(350, 242, t['total'], bold=True, size=18)
    return s


def lists(t, num):
    s = Sheet(700, 340)
    p = space(230, 196, 118, 62, 50, 96)
    s.poly([p(-1.1, 0), p(3.2, 0), p(3.2, 1.4), p(-1.1, 1.4)], LAND, INK, 1.5)
    s.poly([p(-1.1, 0, -1.3), p(3.2, 0, -1.3), p(3.2, 0), p(-1.1, 0)], WALL, INK, 1.5)
    s.poly([p(-1.1, 0), p(3.2, 0), p(3.2, 0, 1.4), p(-1.1, 0, 1.4)], WALL, INK, 1.5, opacity=.6)
    s.poly([p(-1.1, 0), p(3.2, 0), p(3.2, -1.4), p(-1.1, -1.4)], LAND, INK, 1.5, opacity=.8)
    s.line(*p(-1.1, 0), *p(3.2, 0), ORANGE, 6)
    o, goal = p(0, 0), p(*add(*LEVEL))
    for first, colour, one, two, low in ((LEVEL[1], GREEN, 'u₂', 'u₁', 20), (STEEP[0], BLUE, 'w₁', 'w₂', -6)):
        middle = p(*first)
        go(s, o, middle, colour)
        go(s, middle, goal, colour)
        s.text((o[0] + middle[0]) / 2 - 12, (o[1] + middle[1]) / 2 + low, one, bold=True)
        s.text((goal[0] + middle[0]) / 2 + (14 if low < 0 else 40), (goal[1] + middle[1]) / 2 + (low if low < 0 else 12), two, bold=True)
    s.dot(*o, BRASS, 8)
    s.ring(*goal, 11, colour=INK, width=2.5, dash='')
    s.text(goal[0] + 16, goal[1] + 22, t['meeting'], at='start', bold=True)
    s.text(p(-1.05, 0, 1.2)[0], p(-1.05, 0, 1.2)[1] + 6, t['steep'], at='start', size=15)
    s.text(p(3.1, -1.3)[0] - 12, p(3.1, -1.3)[1] - 7, t['level'], at='end', size=15)
    s.text(o[0] - 10, o[1] + 22, t['stone'], at='end', size=15)
    return s


def pairs(t, num):
    s = Sheet(700, 262)
    for k, (kind, common) in enumerate(zip(t['kinds'], t['common'], strict=True)):
        x = 122 + 228 * k
        p = space(x, 118, 34, 20, 17, 34)
        if k == 0:
            s.line(x - 88, 154, x + 88, 82, BLUE, 4)
            s.line(x - 70, 66, x + 70, 170, GREEN, 4)
        if k == 1:
            s.line(*p(0, 0), *p(-.7, 0, -2.4), BLUE, 4)
            s.poly([p(-2, -2), p(2, -2), p(2, 2), p(-2, 2)], LAND, INK, 1.5, opacity=.85)
            s.line(*p(0, 0), *p(.7, 0, 2.7), BLUE, 4)
        if k == 2:
            countries(s, space(x - 4, 118, 32, 20, 18, 34), 2, 1.9, 1.9)
        else:
            s.dot(x, 118, ORANGE, 8)
        s.text(x, 226, kind, bold=True, size=15)
        s.text(x, 248, common, size=15)
    return s


def roads(t, num):
    s = Sheet(700, 290)
    p = space(336, 146, 112, 80, 72, 0)
    s.poly([p(-2, -1.35), p(2.05, -1.35), p(2.05, 1.35), p(-2, 1.35)], LAND, INK, 1.5)
    for v, colour, word, far in zip(THREE, (BLUE, GREEN, INK), t['roads'], (1.5, 1.1, 1.15), strict=True):
        s.line(*p(*(-far * c for c in v)), *p(*(far * c for c in v)), colour, 4)
        go(s, p(0, 0), p(*v), colour)
        x, y = p(*(far * c for c in v))
        s.text(x + (8 if v != (1, 0) else -10), y + (10 if v != (1, 0) else 22), word, at='start' if v != (1, 0) else 'middle', bold=True, size=15)
    s.dot(*p(0, 0), ORANGE, 9)
    s.text(p(0, 0)[0] - 12, p(0, 0)[1] - 14, t['stone'], at='end', size=15)
    return s


def way(t, num):
    s = Sheet(700, 190)
    x, middles = 6, []
    for k, (head, words) in enumerate(t['steps']):
        w = 190 if k == 3 else 148
        s.rect(x, 20, w, 76, '#fff' if k == 3 else SAND, INK, r=9)
        s.text(x + w / 2, 52, head, bold=True, size=15)
        s.text(x + w / 2, 76, words, size=14)
        if k:
            s.arrow(x - 17, 58, x - 2, 58, INK, 2, head=9)
        middles.append(x + w / 2)
        x += w + 18
    a, b = middles[0], middles[-1]
    s.line(b, 98, b, 144, GREY, 2, dash='6 5')
    s.line(b, 144, a, 144, GREY, 2, dash='6 5')
    s.arrow(a, 144, a, 99, GREY, 2, dash='6 5')
    s.text(350, 170, t['third'], size=15)
    return s


def draw(lang, t, num):
    pictures = (two_countries, outside, overlap, lists, pairs, roads, way)
    for n, (picture, title) in enumerate(zip(pictures, TITLES[lang], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
