"""The seven pictures of A2 9.4. The places after each beat, the plates and the egg come from sums.py."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EGG, FLAT, RODS, ROUND, SHIFT, TIDY, beats, dot, run

TEXT = {
    'en': dict(
        when=['before', 'after 1 beat', 'after 2 beats', 'after 3 beats'], line='kept line', plane='kept plane: sum 0', turn='one beat', nails='dials: the three nails', rods='dials: the three rods',
        a='line', b='first plane', c='second plane', d='on the line a number, on each plane a turn with a stretch', n='N: a circle again', e='E: an ellipse', push='push (1, 0)',
        road=[('Mark', 'the machine is normal'), ('Kept line', '(1, 1, 1), number 1'), ('Kept plane', 'at a right angle to it'), ('One turn', '120 degrees in the plane'),
              ('Two real rods', 'in one complex line'), ('Lines and planes', 'each real normal machine')],
        titles=['Four walls with three nails. Cap, square and mug move one nail on at each beat, and after three beats they hang as before',
                'A slanted disc with a rod through its middle. Three arrows of the same length lie in the disc',
                'Three arrows from one point, at 120 degrees to one another, with a round arrow from each to the next',
                'Two plates with three rows. The left one has three ones off the diagonal, the right one a corner 1 and a block of size 2',
                'A plate of five rows with one place and two blocks of size 2 on the diagonal, all other places 0',
                'A dashed circle twice. On the left a larger circle around it, on the right a slanted ellipse',
                'Six steps from the mark to lines and planes']),
    'vi': dict(
        when=['ban đầu', 'sau 1 nhịp', 'sau 2 nhịp', 'sau 3 nhịp'], line='đường máy giữ nguyên', plane='mặt phẳng máy giữ nguyên: tổng 0', turn='một nhịp', nails='mặt số: ba cái đinh',
        rods='mặt số: ba thanh', a='đường thẳng', b='mặt phẳng thứ nhất', c='mặt phẳng thứ hai', d='trên đường là một số, trên mỗi mặt phẳng là phép quay kèm kéo giãn', n='N: vẫn là đường tròn',
        e='E: hình elip', push='cú đẩy (1, 0)',
        road=[('Dấu phấn', 'cỗ máy chuẩn tắc'), ('Đường giữ nguyên', '(1, 1, 1), số 1'), ('Mặt phẳng giữ nguyên', 'vuông góc với đường'), ('Một phép quay', '120 độ trong mặt phẳng'),
              ('Hai thanh thực', 'trong một đường phức'), ('Đường và mặt phẳng', 'mọi máy chuẩn tắc thực')],
        titles=['Bốn bức tường có ba cái đinh. Mỗi nhịp, mũ, ê ke và cốc dời sang một đinh, sau ba nhịp chúng treo như ban đầu',
                'Một đĩa nằm nghiêng có một thanh xuyên qua tâm. Ba mũi tên dài bằng nhau nằm trong đĩa',
                'Ba mũi tên từ một điểm, đôi một làm với nhau góc 120 độ, có mũi tên cong từ mũi này đến mũi kế tiếp',
                'Hai tấm biển ba hàng. Tấm bên trái có ba số 1 ngoài đường chéo, tấm bên phải có số 1 ở góc và một khối cỡ 2',
                'Tấm biển năm hàng có một ô và hai khối cỡ 2 trên đường chéo, mọi chỗ khác bằng 0',
                'Hai lần một đường tròn nét đứt. Bên trái có đường tròn lớn hơn bao quanh, bên phải là một hình elip nghiêng',
                'Sáu bước từ dấu phấn đến các đường thẳng và mặt phẳng']),
}


def thing(s, kind, x, y):
    s.line(x, y - 8, x, y + 2, INK, 3)
    if kind == 0:                                       # the cap
        s.path(f'M {x - 17} {y + 26} C {x - 17} {y - 2} {x + 17} {y - 2} {x + 17} {y + 26} Z', BLUE, INK, 1.5)
        s.line(x - 17, y + 27, x + 22, y + 27, INK, 4)
    elif kind == 1:                                     # the square
        s.poly([(x - 14, y), (x - 5, y), (x - 5, y + 31), (x + 17, y + 31), (x + 17, y + 40), (x - 14, y + 40)], PALE, INK, 1.8)
    else:                                               # the mug
        s.rect(x - 13, y + 6, 26, 28, ORANGE, INK, 1.8, 4)
        s.path(f'M {x + 13} {y + 12} C {x + 25} {y + 10} {x + 25} {y + 30} {x + 13} {y + 28}', 'none', INK, 3)


def nails(t, num):
    s = Sheet(700, 150)
    for n, row in enumerate(beats((0, 1, 2), 3)):
        x = 14 + 174 * n
        s.rect(x, 14, 150, 92, SAND, INK, 1.5, 6)
        for k, kind in enumerate(row):
            s.text(x + 28 + 47 * k, 32, num(k + 1), size=14)
            thing(s, kind, x + 28 + 47 * k, 50)
        s.text(x + 75, 134, t['when'][n], size=15, bold=True)
        if n < 3:
            s.arrow(x + 153, 60, x + 171, 60, INK, 2, head=8)
    return s


def flat(v):
    """The place of v in the plane, measured along the two rods in it."""
    return dot(v, RODS[1]), dot(v, RODS[2])


def axis(t, num):
    s = Sheet(700, 340)
    x, y = 310, 180

    def p(v):
        a, b = flat(v)
        a, b = a * cos(pi / 18) - b * sin(pi / 18), a * sin(pi / 18) + b * cos(pi / 18)
        return x + 60 * a, y - 26 * b - 38 * sum(v)

    s.path(f'M {x - 250} {y} A 250 88 0 1 0 {x + 250} {y} A 250 88 0 1 0 {x - 250} {y} Z', SAND, INK, 1.5)
    s.line(x, y + 88, x, y + 135, GREY, 6)
    s.line(x, y, x, 18, GREY, 6)
    s.arrow(x, y, x, 66, INK, 3.5)
    for k in range(3):
        a, b = p([2.2 * (k == j) for j in range(3)])
        s.arrow(x, y, a, b, GREY, 1.8, head=10)
        s.text(a + (8 if k == 0 else -8), b + (4 if k else -4), num(k + 1), at='end' if k else 'start', size=14)
    s.text(x + 14, 78, '(1, 1, 1)', at='start', size=15, bold=True)
    s.text(x + 14, 32, t['line'], at='start', size=15)
    for v in beats(FLAT[0], 2):
        s.arrow(x, y, *p(v), BLUE, 3.5)
    for v, dx, dy, at in ((FLAT[0], 8, 5, 'start'), ((-1, 2, -1), -8, 0, 'end'), ((-1, -1, 2), -8, 12, 'end')):
        s.text(p(v)[0] + dx, p(v)[1] + dy, '(' + ', '.join(num(k) for k in v) + ')', BLUE, at, 14, True)
    s.text(x + 110, y + 110, t['plane'], at='start', size=15)
    return s


def above(t, num):
    s = Sheet(700, 340)
    x, y, u = 330, 170, 50
    s.ring(x, y, u * 6 ** .5, u * 6 ** .5, GREY, 1.5)
    for k, v in enumerate(beats(FLAT[0], 2)):
        a, b = flat(v)
        s.arrow(x, y, x + u * a, y - u * b, BLUE, 4)
        s.arc(x, y, 62, 120 * k + 8, 120 * k + 104, ORANGE, 2.5)
        end = (120 * k + 104) * pi / 180
        px, py = x + 62 * cos(end), y - 62 * sin(end)
        s.arrow(px, py, px - 11 * sin(end + .1), py - 11 * cos(end + .1), ORANGE, 2.5, head=10)
        s.text(x + u * a * 1.07 - (10 if k else 0), y - u * b * 1.1 + (6 if k != 1 else 0), '(' + ', '.join(num(c) for c in v) + ')', BLUE, 'end' if k else 'start', 15, True)
    s.dot(x, y, INK, 7)
    s.text(x + 108, y - 92, t['turn'] + ': 120°', ORANGE, 'start', 15)
    s.line(x + 103, y - 92, x + 48, y - 48, ORANGE, 1.2)
    return s


def plates(t, num):
    s = Sheet(700, 216)
    s.matrix(70, 14, [[num(k) for k in row] for row in SHIFT], 60, 46, lambda i, j: (ORANGE, .28) if SHIFT[i][j] else (SAND, 1))
    s.arrow(296, 88, 364, 88, INK, 2.5)
    rows = [[num(int(round(k))) if abs(k - round(k)) < 1e-9 else num(round(k, 2)) for k in row] for row in TIDY]
    s.matrix(400, 14, rows, 70, 46, lambda i, j: (BLUE, .35) if i == j == 0 else (ORANGE, .28) if i and j else (SAND, 1))
    s.text(165, 200, t['nails'], size=15)
    s.text(510, 200, t['rods'], size=15)
    return s


def blocks(t, num):
    s = Sheet(700, 286)
    rows = [['0'] * 5 for _ in range(5)]
    rows[0][0] = 'c'
    rows[1][1:3], rows[2][1:3] = ['a', '−b'], ['b', 'a']
    rows[3][3:], rows[4][3:] = ['p', '−q'], ['q', 'p']
    room = [0, 1, 1, 2, 2]
    colours = [(GREY, .35), (BLUE, .32), (ORANGE, .32)]
    s.matrix(60, 14, rows, 60, 40, lambda i, j: colours[room[i]] if room[i] == room[j] else ('#fff', 1))
    for y, word, k in ((36, t['a'], 0), (104, t['b'], 1), (194, t['c'], 2)):
        s.rect(430, y - 13, 20, 20, colours[k][0], INK, 1, 3, colours[k][1])
        s.text(462, y + 3, word, at='start', size=15)
    s.text(350, 272, t['d'], size=15)
    return s


def egg(t, num):
    s = Sheet(700, 330)
    for x, m, colour, word in ((160, ROUND, BLUE, t['n']), (500, EGG, ORANGE, t['e'])):
        y, u = 145, 52
        s.line(x - 158, y, x + 158, y, GREY, 1)
        s.line(x, y - 130, x, y + 130, GREY, 1)
        turn = [(cos(pi * k / 60), sin(pi * k / 60)) for k in range(121)]
        s.ring(x, y, u, u, INK, 2)
        s.curve([(x + u * a, y - u * b) for a, b in (run(m, v) for v in turn)], colour, 3.5)
        for v, dot_ in (((1, 0), INK), (run(m, (1, 0)), colour)):
            s.dot(x + u * v[0], y - u * v[1], dot_, 6)
        s.line(x + u, y, x + u * m[0][0], y - u * m[1][0], GREY, 1.5, '4 4')
        s.text(x, 312, word, size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (nails, axis, above, plates, blocks, egg, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
