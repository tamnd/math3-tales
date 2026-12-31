"""The eight pictures of D1 9.2: the islands with eight bridges, the simple graph, neighbours, all pairs, and the contest."""
from collections import Counter
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BEST, ISLES, LINES, OLD, SQUARE, degrees, neighbours

NAMES = ('Allisk', 'Borrisk', 'Cattisk', 'Dunnisk', 'Emmisk')
TEXT = {
    'en': dict(
        stone='stone', wood='wood', rope='rope', back='comes back', cent='c', ring='neighbours of c', new='new lines', all='joined to all', none='joined to none', ask='A line here?',
        bell='bell', same='the same number: no bell', three='a ring of three', four='a ring of four',
        road=[('Eight bridges', 'twins and one that returns'), ('Simple graph', 'a set of pairs'), ('Neighbours', 'one line away'),
              ('At most n(n − 1)/2', 'each counted twice'), ('0 and n − 1', 'never on one map'), ('Two share', 'a number must repeat')],
        titles=['Five islands. Three bridges between Allisk and Borrisk, one each from Allisk and Borrisk to Cattisk, from Cattisk to Dunnisk, from Dunnisk to Emmisk, and one from Emmisk to itself',
                'Five dots a, b, c, d, e with the lines ab, ac, bc, cd, de',
                'The same graph. The dots a, b and d have a ring, because they are joined to c',
                'Five dots with all ten lines. The dots brought 0, 1, 2, 3 and 4 new lines',
                'A dot with lines to all four others beside a dot without lines, and a question mark between them',
                'The lines ab, ac, ad, ae, bc, bd with the degrees 4, 3, 2, 2, 1. Three dots have a bell',
                'Two graphs with the degrees 3, 2, 2, 2, 1. One has a ring of three dots, the other a ring of four',
                'Six steps from eight bridges to two islands with the same number']),
    'vi': dict(
        stone='đá', wood='gỗ', rope='dây', back='quay về', cent='c', ring='láng giềng của c', new='đường mới', all='nối với tất cả', none='không nối với ai', ask='Có đường ở đây?',
        bell='chuông', same='trùng số: không có chuông', three='vòng ba chấm', four='vòng bốn chấm',
        road=[('Tám cây cầu', 'trùng nhau và quay về'), ('Đơn đồ thị', 'một tập hợp các cặp'), ('Láng giềng', 'cách một đường nối'),
              ('Tối đa n(n − 1)/2', 'mỗi cầu bị đếm hai lần'), ('0 và n − 1', 'không ở chung bản đồ'), ('Hai đảo trùng', 'phải có số lặp lại')],
        titles=['Năm hòn đảo. Ba cây cầu giữa Allisk và Borrisk, từ Allisk và Borrisk mỗi đảo một cầu sang Cattisk, rồi Cattisk sang Dunnisk, Dunnisk sang Emmisk, và một cầu từ Emmisk về chính nó',
                'Năm chấm a, b, c, d, e với các đường ab, ac, bc, cd, de',
                'Vẫn đồ thị ấy. Các chấm a, b và d được khoanh tròn vì nối với c',
                'Năm chấm với đủ mười đường. Các chấm lần lượt đem đến 0, 1, 2, 3 và 4 đường mới',
                'Một chấm nối với cả bốn chấm kia đứng cạnh một chấm không có đường nào, giữa hai chấm là dấu hỏi',
                'Các đường ab, ac, ad, ae, bc, bd với các bậc 4, 3, 2, 2, 1. Ba chấm có chuông',
                'Hai đồ thị cùng có các bậc 3, 2, 2, 2, 1. Một đồ thị có vòng ba chấm, đồ thị kia có vòng bốn chấm',
                'Sáu bước từ tám cây cầu đến hai đảo trùng số']),
}
WATER, LAND, WOOD = '#cfe3ee', '#dfe8c8', '#a87b4f'
AT = {'a': (0, -1), 'b': (0, 1), 'c': (1.5, 0), 'd': (3, 0), 'e': (4.5, 0)}


def link(s, p, q, bend=0, colour=INK, width=3, dash=''):
    """A line between two places. bend pushes its middle to one side."""
    (a, b), (c, d) = p, q
    n = hypot(c - a, d - b)
    mx, my = (a + c) / 2 + 2 * bend * (d - b) / n, (b + d) / 2 - 2 * bend * (c - a) / n
    s.path(f'M{a:.1f} {b:.1f}Q{mx:.1f} {my:.1f} {c:.1f} {d:.1f}', stroke=colour, width=width, extra='stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else ''))


def graph(s, at, lines, r=15, colour=BLUE, line=INK, width=3):
    for x, y in lines:
        s.line(*at[x], *at[y], line, width)
    for v, (x, y) in at.items():
        s.dot(x, y, colour, r, v)


def place(x, y, w, h=None):
    return {v: (x + a * w, y + b * (h or w)) for v, (a, b) in AT.items()}


def circle(x, y, r, names, start=90):
    return {v: (x + r * cos((start - 360 * i / len(names)) * pi / 180), y - r * sin((start - 360 * i / len(names)) * pi / 180)) for i, v in enumerate(names)}


def bell(s, x, y):
    s.path(f'M{x - 12} {y + 8}C{x - 7} {y + 2} {x - 9} {y - 12} {x} {y - 13}C{x + 9} {y - 12} {x + 7} {y + 2} {x + 12} {y + 8}Z', fill='#c3c9d0', stroke=INK, width=1.5)
    s.dot(x, y + 11, INK, 3)


def islands(t, num):
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, WATER)
    at = {'a': (105, 80), 'b': (105, 270), 'c': (300, 175), 'd': (450, 175), 'e': (596, 175)}
    seen = Counter()
    for x, y in OLD:
        if x == y:
            s.path('M578 152C540 60 652 60 614 152', stroke=INK, width=15)
            s.path('M578 152C540 60 652 60 614 152', stroke=WOOD, width=11)
            continue
        push = 0 if (x, y) != ('a', 'b') else 34 * (seen[x + y] - 1)
        seen[x + y] += 1
        (p, q), (u, v) = at[x], at[y]
        colour = (['#b9b4aa', WOOD, '#e3cf9a'][seen['ab'] - 1]) if (x, y) == ('a', 'b') else WOOD
        s.line(p + push, q, u + push, v, INK, 15)
        s.line(p + push, q, u + push, v, colour, 11)
    for v, name in zip(ISLES, NAMES, strict=True):
        x, y = at[v]
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="36" fill="{LAND}" stroke="{GREY}" stroke-width="1.5"/>')
        s.text(x, y + 6, name, bold=True)
    s.text(54, 180, t['stone'], at='end')
    s.text(150, 180, t['rope'], at='start')
    s.text(105, 338, t['wood'])
    s.text(596, 66, t['back'])
    return s


def simple(t, num):
    s = Sheet(700, 240)
    graph(s, place(120, 120, 105, 75), LINES, 17)
    for v, name in zip(ISLES, NAMES, strict=True):
        x, y = place(120, 120, 105, 75)[v]
        s.text(*((x - 28, y + 6) if v in 'ab' else (x, y + 42)), name, at='end' if v in 'ab' else 'middle')
    return s


def ringed(t, num):
    s = Sheet(700, 240)
    at = place(120, 120, 105, 75)
    near = neighbours(LINES, 'c')
    for x, y in LINES:
        s.line(*at[x], *at[y], ORANGE if 'c' in (x, y) else GREY, 5 if 'c' in (x, y) else 3)
    for v, (x, y) in at.items():
        s.dot(x, y, ORANGE if v == 'c' else BLUE, 17, v)
        if v in near:
            s.ring(x, y, 25, colour=INK, width=2.5, dash='')
    s.text(435, 60, f'N(c) = {{{", ".join(sorted(near))}}}', bold=True)
    s.text(435, 84, t['ring'])
    return s


def whole(t, num):
    s = Sheet(700, 310)
    at = circle(350, 165, 110, ISLES)
    for i, v in enumerate(ISLES):
        for u in ISLES[:i]:
            s.line(*at[u], *at[v], INK, 3)
    for i, (v, (x, y)) in enumerate(at.items()):
        s.dot(x, y, BLUE, 16, v)
        u, w = [(30, -8), (30, 6), (30, 12), (-30, 12), (-30, 6)][i]
        s.text(x + u, y + w, f'+{i} {t["new"]}' if i else '0', at='start' if u > 0 else 'end')
    return s


def quarrel(t, num):
    s = Sheet(700, 260)
    at = {'4': (200, 130), 'x': (90, 50), 'y': (70, 160), 'z': (180, 230)}
    for v in 'xyz':
        s.line(*at['4'], *at[v], INK, 3)
        s.dot(*at[v], BLUE, 12)
    s.line(222, 130, 478, 130, ORANGE, 4, '8 10')
    s.dot(350, 130, '#fff', 20)
    s.text(350, 138, '?', size=24, bold=True)
    s.dot(200, 130, BLUE, 20, '4')
    s.dot(500, 130, BLUE, 20, '0')
    s.text(228, 98, t['all'], at='start')
    s.text(530, 136, t['none'], at='start')
    s.text(350, 180, t['ask'])
    return s


def best(t, num):
    s = Sheet(700, 290)
    at = {'a': (300, 80), 'b': (300, 210), 'c': (175, 145), 'd': (425, 145), 'e': (540, 80)}
    graph(s, at, BEST, 17)
    deg = degrees(BEST, ISLES)
    once = [v for v in ISLES if list(deg.values()).count(deg[v]) == 1]
    spot = {'a': (300, 48), 'b': (300, 250), 'c': (140, 151), 'd': (460, 151), 'e': (572, 86)}
    for v in ISLES:
        s.text(*spot[v], deg[v], bold=True, size=20)
        if v in once:
            bell(s, spot[v][0] + 28, spot[v][1] - 6)
    s.text(350, 280, t['same'].replace(':', ' (2):'))
    return s


def twolists(t, num):
    s = Sheet(700, 270)
    ring = {'a': (60, 60), 'b': (60, 190), 'c': (160, 125), 'd': (235, 125), 'e': (310, 125)}
    square = {'a': (420, 60), 'b': (420, 190), 'c': (530, 190), 'd': (530, 60), 'e': (640, 60)}
    for at, lines, words in ((ring, LINES, t['three']), (square, SQUARE, t['four'])):
        deg = degrees(lines, ISLES)
        for x, y in lines:
            loop = (x + y in ('ab', 'ac', 'bc')) if lines is LINES else (x + y != 'de')
            s.line(*at[x], *at[y], ORANGE if loop else INK, 5 if loop else 3)
        for v, (x, y) in at.items():
            s.dot(x, y, BLUE, 16, str(deg[v]))
        s.text(sum(x for x, _ in at.values()) / 5, 245, words, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((islands, simple, ringed, whole, quarrel, best, twolists, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
