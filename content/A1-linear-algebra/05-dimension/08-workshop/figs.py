"""The three pictures of the workshop of Chapter 5, drawn from the numbers in sums.py."""
from math import atan2, cos, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CUSTOMERS, EAST, ENDS, FORK, KNIFE, NORTH, SIDES, UP, corner, plus

GREEN = '#398d76'
BRASS = '#a8811f'
TEXT = {
    'en': dict(
        rule='One comes in, one goes out', old=['east', 'north', 'up'], asks='May it go?', new='the new key',
        flat='on the table', high='the spoon points upwards', knife='knife', fork='fork, backwards', fork2='fork', spoon='spoon', start='start', pea='pea', book='book',
        side='left = right', end='top = bottom', total='their sum', test='corners: '),
    'vi': dict(
        rule='Một chiếc vào, một chiếc ra', old=['sang đông', 'lên bắc', 'lên cao'], asks='Cho đi được không?', new='chìa mới',
        flat='trên mặt bàn', high='chiếc thìa chếch lên cao', knife='dao', fork='nĩa, đi lùi', fork2='nĩa', spoon='thìa', start='xuất phát', pea='hạt đậu', book='sách',
        side='trái = phải', end='trên = dưới', total='tổng', test='bốn góc: '),
}
TITLES = {
    'en': ['A board with three keys on three hooks, a question under each, and a new key with the numbers 0, 2, 1 below',
           'On the left a knife, a spoon and a fork make a closed triangle. On the right the spoon points up from the table',
           'Three squares with nine numbers each: one with equal sides, one with equal top and bottom, and their sum'],
    'vi': ['Tấm bảng có ba chìa trên ba móc, dưới mỗi chiếc một câu hỏi, và bên dưới là chìa mới mang ba số 0, 2, 1',
           'Bên trái: dao, thìa và nĩa nối thành một tam giác kín. Bên phải: chiếc thìa chếch lên khỏi mặt bàn',
           'Ba hình vuông, mỗi hình chín số: một hình hai bên bằng nhau, một hình trên dưới bằng nhau, và tổng của chúng'],
}


def key(s, x, y, colour, size=1.0):
    """A key that hangs from the hook at (x, y)."""
    s.line(x, y - 16 * size, x, y - 6 * size, INK, 3)
    s.ring(x, y + 8 * size, 13 * size, colour=colour, width=6 * size, dash='')
    s.line(x, y + 21 * size, x, y + 66 * size, colour, 7 * size)
    s.line(x, y + 62 * size, x + 17 * size, y + 62 * size, colour, 7 * size)
    s.line(x, y + 48 * size, x + 12 * size, y + 48 * size, colour, 6 * size)


def triple(v):
    return '(' + ', '.join(str(c).replace('-', '−') for c in v) + ')'


def counter(t, num):
    s = Sheet(700, 372)
    s.rect(60, 14, 580, 218, SAND, INK, r=10)
    s.text(350, 46, t['rule'], bold=True, size=18)
    for i, (v, colour) in enumerate(((EAST, BLUE), (NORTH, GREEN), (UP, BRASS))):
        x = 130 + 190 * i
        key(s, x, 88, colour, 1.05)
        s.text(x + 34, 108, t['old'][i], at='start', bold=True)
        s.text(x + 34, 133, triple(v), at='start')
        s.text(x + 24, 208, t['asks'], size=15)
    key(s, 270, 276, ORANGE, 1.05)
    s.text(306, 300, t['new'], at='start', bold=True)
    s.text(306, 326, triple(CUSTOMERS[0]), at='start')
    return s


def cutlery(s, kind, a, b, colour):
    """A knife, a fork or a spoon that lies from its handle at a to its tip at b."""
    (x0, y0), (x1, y1) = a, b
    turn = atan2(y1 - y0, x1 - x0)
    size = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5

    def at(u, v):
        return x0 + u * cos(turn) - v * sin(turn), y0 + u * sin(turn) + v * cos(turn)
    long, neck = size - 10, size - 58
    s.line(*at(12, 0), *at(neck, 0), colour, 6)
    if kind == 'knife':
        s.poly([at(neck - 34, -5), at(long, -5), at(long - 12, 7), at(neck - 34, 7)], colour, colour, 2)
    elif kind == 'spoon':
        s.poly([at(neck + 24 + 25 * cos(k * .3142), 11 * sin(k * .3142)) for k in range(20)], '#fff', colour, 4)
    else:
        s.line(*at(neck, -9), *at(neck, 9), colour, 5)
        for v in (-9, 0, 9):
            s.line(*at(neck, v), *at(long, v), colour, 4)


def pea(t, num):
    s = Sheet(700, 306)
    a = [(50, 246), (50 + 78 * KNIFE[0], 246)]
    top = (a[0][0] + 78 * FORK[0], 246 - 78 * FORK[1])
    s.text(175, 34, t['flat'], bold=True)
    cutlery(s, 'knife', a[0], a[1], BLUE)
    cutlery(s, 'spoon', a[1], top, ORANGE)
    cutlery(s, 'fork', a[0], top, GREEN)
    s.dot(*a[0], BRASS, 9)
    s.text(a[0][0] - 4, 276, t['start'], size=15)
    s.text(170, 276, t['knife'], size=15)
    s.text(a[1][0] - 22, 166, t['spoon'], at='start', size=15)
    s.text(118, 142, t['fork'], at='end', size=15)
    s.line(350, 30, 350, 280, PALE, 2)
    s.poly([(366, 268), (650, 268), (694, 176), (430, 176)], SAND, INK, 1.5)
    s.text(528, 34, t['high'], bold=True)
    o, corner_, up = (410, 240), (530, 240), (640, 112)
    cutlery(s, 'knife', o, corner_, BLUE)
    cutlery(s, 'fork', o, (490, 184), GREEN)
    s.poly([(606, 154), (618, 143), (680, 143), (680, 217), (668, 228), (606, 228)], '#fff', INK, 1.5)
    s.rect(606, 154, 62, 74, '#fff', INK, 1.5)
    s.line(668, 154, 680, 143, INK, 1.5)
    s.text(637, 212, t['book'], size=14)
    cutlery(s, 'spoon', corner_, up, ORANGE)
    s.dot(*o, BRASS, 9)
    s.dot(618, 136, BRASS, 9)
    s.text(598, 128, t['pea'], at='end', size=15)
    s.text(470, 262, t['knife'], size=15)
    s.text(500, 200, t['fork2'], at='start', size=15)
    s.text(562, 248, t['spoon'], at='start', size=15)
    return s


def squares(t, num):
    s = Sheet(700, 300)
    total = plus(SIDES, ENDS)
    for k, (p, head) in enumerate(((SIDES, t['side']), (ENDS, t['end']), (total, t['total']))):
        x, side = 40 + 235 * k, 50
        s.text(x + 1.5 * side, 34, head, bold=True)
        for r in range(3):
            for c in range(3):
                angle = r != 1 and c != 1
                s.rect(x + side * c, 52 + side * r, side, side, '#fff' if not angle else '#f6dfc6' if r == c else '#d5e2f2', INK, 1.5)
                s.text(x + side * (c + .5), 52 + side * (r + .5) + 6, str(p[r][c]), size=18)
        if k < 2:
            s.text(x + 192, 133, '+='[k], bold=True, size=24)
        assert corner(p) == 0
        s.text(x + 1.5 * side, 236, f'{p[0][0]} + {p[2][2]} − {p[0][2]} − {p[2][0]} = 0', size=16)
    s.rect(196, 264, 18, 18, '#f6dfc6', INK, 1)
    s.text(222, 279, '+', at='start', bold=True)
    s.rect(300, 264, 18, 18, '#d5e2f2', INK, 1)
    s.text(326, 279, '−', at='start', bold=True)
    s.text(180, 279, t['test'].strip(), at='end', size=15, colour=GREY)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((counter(t, num), pea(t, num), squares(t, num)), TITLES[lang], strict=True), 1):
        picture.save(f'{n:02d}', lang, title)


both(draw, TEXT)
