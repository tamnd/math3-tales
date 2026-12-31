"""The pictures of D1 14.1, drawn from the plans in sums.py."""
from itertools import combinations
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, Sheet, both
from sums import FIVE, RING5, RING6

RED = '#c2362b'
TEXT = {
    'en': dict(
        know='know each other', strange='strangers', fears=['three who know each other', 'three strangers', 'harmless'], ring='red: a ring', star='blue: a star',
        both='both together', six=['a red ring of six', 'and two blue trios'], prof='professor', counts='{} red, {} blue', three=['at least three alike'],
        cases=['X and Y know each other:', 'nobody of the three knows another:'], trio=['a red trio with the professor', 'X, Y, Z are a blue trio'],
        mixed='mixed corner', road=[('Six guests', '15 lines, two colours'), ('One guest', 'five lines'), ('Three lines alike', '2 + 2 is only 4'),
                                    ('Look at three ends', 'X, Y and Z'), ('One line alike?', 'yes: a trio with him'), ('If not', 'X, Y, Z are a trio')],
        titles=['Three triangles: one with three full red lines, one with three dashed blue lines, and one with two red lines and one blue line',
                'Five guests: a red ring, a blue star, and both in one plan', 'Six guests in a red ring, and the two blue triangles A C E and B D F',
                'The six ways to colour five lines: with 0, 1, 2, 3, 4 and 5 red lines', 'The professor with three red lines to X, Y and Z, in two cases',
                'A group of three with two red lines and one blue line. Two corners are marked', 'Six steps from six guests to a trio']),
    'vi': dict(
        know='quen nhau', strange='người lạ', fears=['ba người quen nhau', 'ba người lạ', 'vô hại'], ring='nét đỏ: một vòng', star='nét xanh: ngôi sao',
        both='gộp cả hai', six=['vòng đỏ sáu người', 'và hai bộ ba xanh'], prof='giáo sư', counts='{} đỏ, {} xanh', three=['ít nhất ba nét cùng màu'],
        cases=['X và Y quen nhau:', 'trong ba người, không ai quen ai:'], trio=['bộ ba đỏ, có giáo sư', 'X, Y, Z là bộ ba xanh'],
        mixed='góc lẫn màu', road=[('Sáu vị khách', '15 nét, hai màu'), ('Một vị khách', 'năm nét đi ra'), ('Ba nét cùng màu', 'vì 2 + 2 mới là 4'),
                                   ('Nhìn ba đầu kia', 'X, Y và Z'), ('Có nét cùng màu?', 'có: bộ ba với ông'), ('Nếu không', 'X, Y, Z là bộ ba')],
        titles=['Ba tam giác: một có ba nét đỏ liền, một có ba nét xanh đứt, một có hai nét đỏ và một nét xanh',
                'Năm vị khách: vòng đỏ, ngôi sao xanh, và cả hai trong một sơ đồ', 'Sáu vị khách trong vòng đỏ, và hai tam giác xanh A C E và B D F',
                'Sáu cách tô năm nét: có 0, 1, 2, 3, 4 và 5 nét đỏ', 'Giáo sư có ba nét đỏ tới X, Y và Z, trong hai trường hợp',
                'Một nhóm ba người có hai nét đỏ và một nét xanh. Hai góc được đánh dấu', 'Sáu bước từ sáu vị khách đến một bộ ba cùng màu']),
}


def link(s, p, q, red, width=3):
    s.line(*p, *q, RED if red else BLUE, width, '' if red else '7 6')


def ring(letters, cx, cy, r):
    n = len(letters)
    return {c: (cx + r * sin(2 * pi * i / n), cy - r * cos(2 * pi * i / n)) for i, c in enumerate(letters)}


def guests(s, at, r=14, faint=()):
    for c, p in at.items():
        s.dot(*p, GREY if c in faint else INK, r, c)


def key(s, t, x, y, gap=230):
    s.line(x, y, x + 46, y, RED, 3)
    s.text(x + 56, y + 5, t['know'], at='start', size=15)
    s.line(x + gap, y, x + gap + 46, y, BLUE, 3, '7 6')
    s.text(x + gap + 56, y + 5, t['strange'], at='start', size=15)


def fears(t):
    s = Sheet(700, 270)
    for x, colours, word in ((125, (1, 1, 1), t['fears'][0]), (350, (0, 0, 0), t['fears'][1]), (575, (1, 1, 0), t['fears'][2])):
        at = [(x, 45), (x + 72, 165), (x - 72, 165)]
        for (p, q), c in zip(((0, 1), (0, 2), (1, 2)), colours, strict=True):
            link(s, at[p], at[q], c)
        for p in at:
            s.dot(*p, INK, 11)
        s.text(x, 206, word, bold=True)
    key(s, t, 165, 246)
    return s


def five(t):
    s = Sheet(700, 270)
    for cx, which, word in ((125, (1,), t['ring']), (350, (0,), t['star']), (575, (0, 1), t['both'])):
        at = ring(FIVE, cx, 120, 88)
        for p, q in combinations(FIVE, 2):
            red = frozenset((p, q)) in RING5
            if red in which:
                link(s, at[p], at[q], red)
        guests(s, at)
        s.text(cx, 250, word, bold=True)
    return s


def six(t):
    s = Sheet(700, 290)
    for cx, group, word in ((190, None, t['six'][0]), (510, ('ACE', 'BDF'), t['six'][1])):
        at = ring('ABCDEF', cx, 125, 96)
        if group:
            for g in group:
                for p, q in combinations(g, 2):
                    link(s, at[p], at[q], 0)
        else:
            for e in sorted(map(sorted, RING6)):
                p, q = e
                link(s, at[p], at[q], 1)
        guests(s, at)
        s.text(cx, 272, word, bold=True)
    return s


def greetings(t):
    s = Sheet(700, 300)
    for i in range(6):
        cx, cy = 125 + 225 * (i % 3), 28 + 145 * (i // 3)
        for j in range(5):
            x = cx - 72 + 36 * j
            link(s, (cx, cy), (x, cy + 70), j < i)
            s.dot(x, cy + 70, GREY, 7)
        s.dot(cx, cy, INK, 14, 'F')
        s.text(cx, cy + 106, t['counts'].format(i, 5 - i), size=15)
    return s


def cases(t):
    s = Sheet(700, 330)
    for cx, inner, word, trio in ((185, 1, t['cases'][0], t['trio'][0]), (515, 0, t['cases'][1], t['trio'][1])):
        f, x, y, z = (cx, 62), (cx - 105, 165), (cx + 10, 240), (cx + 115, 165)
        if inner:
            s.poly([f, x, y], fill=RED, opacity=.13)
        else:
            s.poly([x, y, z], fill=BLUE, opacity=.13)
        for p in (x, y, z):
            link(s, f, p, 1)
        link(s, x, y, inner)
        if not inner:
            link(s, y, z, 0)
            link(s, x, z, 0)
        else:
            for p, q in ((y, z), (x, z)):
                s.line(*p, *q, GREY, 2.5, '2 6')
        s.dot(*f, INK, 14, 'F')
        for p, c in ((x, 'X'), (y, 'Y'), (z, 'Z')):
            s.dot(*p, INK, 14, c)
        s.text(cx, 24, word, size=15)
        s.text(cx, 300, trio, bold=True)
    return s


def corners(t):
    s = Sheet(700, 220)
    a, b, c = (350, 40), (460, 180), (240, 180)
    for p, q, r in ((b, a, c), (c, a, b)):
        k = .24
        s.poly([p, (p[0] + k * (q[0] - p[0]), p[1] + k * (q[1] - p[1])), (p[0] + k * 1.2 * (r[0] - p[0]), p[1])], fill=INK, opacity=.18)
    link(s, a, b, 1)
    link(s, a, c, 1)
    link(s, b, c, 0)
    for p in (a, b, c):
        s.dot(*p, INK, 11)
    s.text(224, 185, t['mixed'], at='end', bold=True)
    s.text(476, 185, t['mixed'], at='start', bold=True)
    return s


def draw(lang, t, num):
    road = Sheet(700, 206)
    road.road(t['road'])
    for i, s in enumerate((fears(t), five(t), six(t), greetings(t), cases(t), corners(t), road)):
        s.save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
