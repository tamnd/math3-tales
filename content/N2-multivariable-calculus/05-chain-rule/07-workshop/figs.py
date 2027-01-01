"""The four pictures of the workshop of N2 Chapter 5: the machine, the houses of sugar, the plate and the line of the number 10."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import keep, machine

GREEN = '#398d76'
TEXT = {
    'en': dict(
        sep=',', left='handle 1', right='handle 2', one='dial 1', two='dial 2', edge='edge {}', guess='edge 4: ?', start='start', end='end',
        slope='by the slopes at the start', line='dial 1 shows 10',
        titles=['The machine with two handles at 1 and 2, two wheels with 5 and 2, two dials with 10 and 7',
                'Three houses of sugar cubes with the edges 1, 2 and 3, and an empty frame with the edge 4',
                'Four circles about one middle and eight rays. Four neighbouring fields have the numbers 1 to 4',
                'A falling curved line of handle places. From the start at (1, 2) the straight line runs to 1.54, the curve to 1.62']),
    'vi': dict(
        sep=';', left='tay quay 1', right='tay quay 2', one='mặt số 1', two='mặt số 2', edge='cạnh {}', guess='cạnh 4: ?', start='lúc đầu', end='lúc cuối',
        slope='theo các độ dốc lúc đầu', line='mặt số 1 chỉ 10',
        titles=['Chiếc máy có hai tay quay ở 1 và 2, hai bánh răng chỉ 5 và 2, hai mặt số chỉ 10 và 7',
                'Ba ngôi nhà bằng đường viên cạnh 1, 2 và 3, và một cái khung trống cạnh 4',
                'Bốn đường tròn cùng tâm và tám tia. Bốn ô liền nhau mang số 1 đến 4',
                'Một đường cong đi xuống gồm các chỗ của hai tay quay. Từ lúc đầu ở (1; 2), đường thẳng chạy tới 1,54, đường cong tới 1,62']),
}


def face(s, x, y, value, top, step, mark, words, num):
    r = 62
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    for v in range(0, top + 1, step):
        a = pi * (1.2 - 1.4 * v / top)
        s.line(x + r * .8 * cos(a), y - r * .8 * sin(a), x + r * .92 * cos(a), y - r * .92 * sin(a), ORANGE if v == mark else INK, 5 if v == mark else 2)
    a = pi * (1.2 - 1.4 * value / top)
    s.arrow(x, y, x + r * .72 * cos(a), y - r * .72 * sin(a), ORANGE, 3, head=9)
    s.dot(x, y, INK, 5)
    s.text(x, y + 46, num(value), size=19, bold=True)
    s.text(x + r + 12, y + 5, words, at='start', size=15)


def gear(s, x, y, value, colour, num):
    pts = []
    for k in range(64):
        a, r = 2 * pi * k / 64, 46 if k % 4 < 2 else 39
        pts.append((x + r * cos(a), y + r * sin(a)))
    s.poly(pts, colour, INK, 1.5)
    s.add(f'<circle cx="{x}" cy="{y}" r="28" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    s.text(x, y + 7, num(value), size=20, bold=True)


def start(t, num):
    s = Sheet(700, 340)
    s.rect(196, 8, 384, 324, SAND, None, r=12)
    for a in (88, 250):
        for b in (88, 250):
            s.line(100, a, 312, b, GREY, 2.5)
            s.line(312, a, 500, b, GREY, 2.5)
    p, q = machine(1, 2)
    for y, v, words in ((88, 1, t['left']), (250, 2, t['right'])):
        s.line(100, y, 100, y - 40, INK, 9)
        s.dot(100, y - 42, ORANGE, 11)
        s.dot(100, y, INK, 9)
        s.text(100, y + 34, num(v), size=20, bold=True)
        s.text(100, y + 56, words, size=15)
    gear(s, 312, 88, 5, BLUE, num)
    gear(s, 312, 250, 2, GREEN, num)
    face(s, 500, 88, p, 14, 1, 10, t['one'], num)
    face(s, 500, 250, q, 14, 1, 7, t['two'], num)
    return s


def house(s, x, y, n, u, empty=False):
    """A house of n by n by n cubes. (x, y) is the lower corner in front."""
    a, b = (u * .866, -u * .5), (-u * .866, -u * .5)

    def q(i, j, k):
        return x + i * a[0] + j * b[0], y + i * a[1] + j * b[1] - k * u
    m = range(1) if empty else range(n)
    w = n if empty else 1
    for i in m:
        for j in m:
            for c, pts in (('#ffffff', [q(i, 0, j), q(i + w, 0, j), q(i + w, 0, j + w), q(i, 0, j + w)]),
                           ('#dfe7ee', [q(0, i, j), q(0, i + w, j), q(0, i + w, j + w), q(0, i, j + w)]),
                           ('#f8f1e2', [q(i, j, n), q(i + w, j, n), q(i + w, j + w, n), q(i, j + w, n)])):
                s.poly(pts, 'none' if empty else c, GREY if empty else INK, 1.5)


def sugar(t, num):
    s = Sheet(700, 312)
    for x, n in ((70, 1), (200, 2), (370, 3), (580, 4)):
        house(s, x, 262, n, 30, n == 4)
        s.text(x, 294, t['edge'].format(num(n)) if n < 4 else t['guess'], bold=True)
    return s


def plate(t, num):
    s = Sheet(700, 390)
    x, y, u = 330, 195, 21
    s.add(f'<circle cx="{x}" cy="{y}" r="186" fill="#eef4f8" stroke="{GREY}" stroke-width="2"/>')
    for r in (8, 6, 4, 2):
        s.add(f'<circle cx="{x}" cy="{y}" r="{r * u}" fill="{"#fff" if r == 8 else "none"}" stroke="{INK}" stroke-width="1.5"/>')
        if r == 8:
            for k in range(8):
                s.line(x, y, x + 8 * u * cos(k * pi / 4), y - 8 * u * sin(k * pi / 4), INK, 1.5)
    for k in range(4):
        r, a = (2 * k + (1.15 if k else 1.45)) * u, pi / 8
        s.text(x + r * cos(a), y - r * sin(a) + 6, num(k + 1), ORANGE, size=17 if k else 14, bold=True)
    for r in (2, 4, 6, 8):
        s.text(x + 4, y + r * u - 5, num(r), at='start', size=14)
    s.text(x + 4, y + 8 * u + 14, 'cm', at='start', size=14)
    return s


def tens(t, num):
    s = Sheet(700, 430)
    p = Plane(-290, 620, 500, 260)
    for k in range(5):
        v = .8 + .2 * k
        s.line(*p(v, .9), *p(v, 2.25), PALE, 1)
        s.text(p(v, 0)[0], p(0, .9)[1] + 20, num(v), GREY, size=14)
    for k in range(7):
        v = 1 + .2 * k
        s.line(*p(.8, v), *p(1.62, v), PALE, 1)
        s.text(p(.8, 0)[0] - 8, p(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.text(p(1.62, 0)[0] + 10, p(0, .9)[1] + 4, t['left'], at='start', size=15)
    s.text(p(.8, 0)[0] - 30, p(0, 2.25)[1] - 10, t['right'], at='start', size=15)
    s.line(*p(.85, 2 + .15 * 12 / 13), *p(1.6, 2 - .6 * 12 / 13), ORANGE, 2.5)
    s.curve([p(.87 + k / 100, keep(.87 + k / 100)) for k in range(74)], GREEN, 4)
    a, b, c = p(1, 2), p(1.5, keep(1.5)), p(1.5, 2 - .5 * 12 / 13)
    s.line(*p(1.5, .9), *b, GREY, 1.5, '5 5')
    s.dot(*a, INK, 7)
    s.dot(*b, GREEN, 7)
    s.dot(*c, ORANGE, 7)
    s.text(a[0] + 12, a[1] - 8, f"{t['start']} (1{t['sep']} 2)", at='start', size=15, bold=True)
    s.text(b[0] + 12, b[1] - 6, num(1.62), GREEN, at='start', bold=True)
    s.text(c[0] - 12, c[1] + 16, num(1.54), ORANGE, at='end', bold=True)
    s.text(p(1.22, 0)[0] + 8, p(0, keep(1.22))[1] - 14, t['line'], GREEN, at='start', size=15, bold=True)
    s.text(p(1.33, 0)[0], p(0, 1.57)[1], t['slope'], ORANGE, at='end', size=15, bold=True)
    return s


def draw(lang, t, num):
    for i, make in enumerate((start, sugar, plate, tens)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
