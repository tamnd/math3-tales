"""The six pictures of F1 6.3, drawn from the classes that sums.py finds."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import GUILDS, HOUSES, near, same

COLOURS = {0: ORANGE, 1: BLUE, 2: '#4d7c5a', 3: '#7a4a72'}
MAYOR = ('magnus', dict(h=136, coat='#7a3b2e', hair='#8a8078'))
WATCHMAN = ('edmund', dict(coat='#26365e', hair='#8a8a8a'))
TWIN = ('dealer', dict(h=128, coat='#f3ecd9', hair='#b08a5b'))
TEXT = {
    'en': dict(
        three=['no step', 'the way back', 'two walks joined'], names=['reflexive', 'symmetric', 'transitive'], count='thirteen chimneys', new='number 0', step='one arc is one step of four houses',
        book='The Guild of', of='Number', a='class of a', b='class of b', any='anybody in the class of a', left='steps of four houses', right='at most one house apart', same='the same book', other='not the same',
        first='reflexive', second='symmetric', third='transitive', out='Each one is in his own class.', lap='Classes with a common', lap2='element are equal.', all='Each person is in exactly one guild.',
        titles=['Three walks in the lane: standing still, there and back, and two walks joined to one',
                'A lane with thirteen houses and thirteen smoking chimneys, and arcs that join houses four apart',
                'The watchman and the mayor pull a man by the sleeves, and below him two open books show the same names',
                'Two overlapping clouds around a and b with the common person x, and arrows from y to a, to x and to b',
                'Two equal books on the left, two overlapping groups on the right',
                'Reflexive leads to nobody left out, symmetric and transitive lead to no overlap, and both lead to one guild each']),
    'vi': dict(
        three=['đứng yên', 'đi rồi về', 'nối hai chặng'], names=['phản xạ', 'đối xứng', 'bắc cầu'], count='mười ba ống khói', new='nhà số 0', step='mỗi vòng cung là một bước bốn nhà',
        book='Phường của', of='số', a='lớp của a', b='lớp của b', any='một người bất kỳ trong lớp của a', left='những bước dài bốn nhà', right='cách nhau nhiều nhất một nhà', same='cùng một cuốn sổ', other='không bằng nhau',
        first='phản xạ', second='đối xứng', third='bắc cầu', out='Ai cũng ở trong lớp của mình.', lap='Hai lớp có phần tử chung', lap2='thì bằng nhau.', all='Mỗi người ở trong đúng một phường.',
        titles=['Ba lối đi trong ngõ: đứng yên, đi rồi về, và hai chặng nối thành một',
                'Con ngõ mười ba nhà với mười ba ống khói bốc khói, và những vòng cung nối các nhà cách nhau bốn nhà',
                'Bác gác đêm và ông thị trưởng kéo tay áo một người, bên dưới là hai cuốn sổ mở ra có những tên giống nhau',
                'Hai đám mây chồng lên nhau quanh a và b có chung người x, và những mũi tên từ y đến a, đến x và đến b',
                'Bên trái là hai cuốn sổ bằng nhau, bên phải là hai nhóm chồng lên nhau',
                'Phản xạ dẫn đến không ai bị bỏ lại, đối xứng và bắc cầu dẫn đến không chung người, gộp lại thì mỗi người một phường']),
}


def head(s, x, y, dx, dy, colour, size=10):
    n = hypot(dx, dy)
    c, d, w = dx / n, dy / n, size * .45
    s.poly([(x, y), (x - size * c - w * d, y - size * d + w * c), (x - size * c + w * d, y - size * d - w * c)], fill=colour)


def link(s, p, q, colour=INK, r=22, bend=0, width=2, size=10):
    """An arrow from the dot p to the dot q. It keeps the distance r from both, and bend makes it a curve."""
    n = hypot(q[0] - p[0], q[1] - p[1])
    cx, cy = (p[0] + q[0]) / 2 - (q[1] - p[1]) / n * bend, (p[1] + q[1]) / 2 + (q[0] - p[0]) / n * bend
    ends = []
    for x, y in (p, q):
        m = hypot(cx - x, cy - y)
        ends.append((x + (cx - x) / m * r, y + (cy - y) / m * r, (x - cx) / m, (y - cy) / m))
    (x1, y1, _, _), (x2, y2, dx, dy) = ends
    s.path(f'M{x1:.1f} {y1:.1f}Q{cx:.1f} {cy:.1f} {x2 - dx * size * .7:.1f} {y2 - dy * size * .7:.1f}', stroke=colour, width=width)
    head(s, x2, y2, dx, dy, colour, size)


def loop(s, p, angle, colour=INK, r=22, reach=52, width=2, size=10):
    """A loop at the dot p. The angle says to which side it hangs, in degrees against the clock from the right."""
    a, b = radians(angle + 32), radians(angle - 32)
    (x1, y1), (x2, y2) = ((p[0] + r * cos(t), p[1] - r * sin(t)) for t in (a, b))
    (u1, v1), (u2, v2) = ((p[0] + reach * 1.25 * cos(t), p[1] - reach * 1.25 * sin(t)) for t in (a, b))
    m = hypot(x2 - u2, y2 - v2)
    dx, dy = (x2 - u2) / m, (y2 - v2) / m
    s.path(f'M{x1:.1f} {y1:.1f}C{u1:.1f} {v1:.1f} {u2:.1f} {v2:.1f} {x2 - dx * size * .7:.1f} {y2 - dy * size * .7:.1f}', stroke=colour, width=width)
    head(s, x2, y2, dx, dy, colour, size)


def hut(s, x, y, colour, k=1.0, smoke=True):
    """A small house. (x, y) is the middle of its base."""
    s.rect(x + 7 * k, y - 50 * k, 6 * k, 18 * k, '#8a5a44', INK, 1)
    s.rect(x - 16 * k, y - 28 * k, 32 * k, 28 * k, '#fffaf0', INK, 1.4)
    s.poly([(x - 20 * k, y - 28 * k), (x, y - 46 * k), (x + 20 * k, y - 28 * k)], fill=colour, stroke=INK, width=1.4)
    s.rect(x - 4 * k, y - 15 * k, 9 * k, 15 * k, '#a67c52', INK, 1)
    if smoke:
        s.path(f'M{x + 10 * k:.1f} {y - 54 * k:.1f}q{-9 * k:.1f} {-9 * k:.1f} 0 {-18 * k:.1f}t0 {-18 * k:.1f}', stroke='#a9a9a9', width=3)


def book(s, x, y, w, h, title, names, colour, size=17):
    s.rect(x - w / 2, y, w, h, '#fffdf7', INK, 1.8, r=5)
    s.rect(x - w / 2, y, w, 26 if isinstance(title, str) else 48, colour, INK, 1.8, r=5, opacity=.35)
    for i, words in enumerate([title] if isinstance(title, str) else title):
        s.text(x, y + 18 + 21 * i, words, size=15, bold=True)
    top = y + (26 if isinstance(title, str) else 48)
    for i, name in enumerate(names):
        s.text(x, top + 24 + 24 * i, name, size=size, bold=name == 0)
        s.line(x - w / 2 + 14, top + 30 + 24 * i, x + w / 2 - 14, top + 30 + 24 * i, PALE, 1)


def walks(t, num):
    s = Sheet(700, 310)
    rows = [(74, [(9, 9)]), (164, [(1, 9), (9, 1)]), (264, [(1, 9), (9, 5), (1, 5)])]
    for k, (y, arrows) in enumerate(rows):
        s.text(14, y - 8, t['three'][k], at='start', bold=True)
        s.text(14, y + 14, t['names'][k], '#555', at='start', size=15, italic=True)
        x = {n: 190 + 40 * n for n in range(13)}
        s.line(x[0], y, x[12], y, GREY, 1.5)
        for n in range(13):
            s.dot(x[n], y, '#d8d2c2', 5)
        for a, b in arrows:
            if a == b:
                loop(s, (x[a], y), 90, ORANGE, 14, 42)
            elif (a, b) == (1, 5):
                link(s, (x[a], y), (x[b], y), ORANGE, 15, 46, 2.4)
            else:
                link(s, (x[a], y), (x[b], y), BLUE, 15, -70 if (a, b) == (1, 9) else (-62 if b == 1 else -46), 2)
        for n in sorted({n for p in arrows for n in p}):
            s.dot(x[n], y, INK, 12)
            s.text(x[n], y + 5, n, '#fff', size=14, bold=True)
    s.line(14, 100, 686, 100, PALE, 1.5)
    s.line(14, 208, 686, 208, PALE, 1.5)
    return s


def lane(t, num):
    s = Sheet(700, 320)
    s.rect(0, 0, 700, 178, '#e9e3ee', None)
    s.poly([(0, 60), (90, 34), (210, 52), (330, 26), (470, 48), (600, 22), (700, 44), (700, 178), (0, 178)], fill='#d6cfc6')
    s.rect(0, 176, 700, 12, '#c9b79a', None)
    x = {n: 44 + 51 * n for n in HOUSES}
    s.text(350, 20, t['count'], size=15)
    for n in HOUSES:
        hut(s, x[n], 176, COLOURS[n % 4], 1.05)
        s.dot(x[n], 208, COLOURS[n % 4], 13)
        s.text(x[n], 213, n, '#fff', size=15, bold=True)
    for a in HOUSES:
        if a + 4 in x:
            s.path(f'M{x[a]} 224C{x[a] + 30} {262 + 8 * (a % 4)} {x[a + 4] - 30} {262 + 8 * (a % 4)} {x[a + 4]} 224', stroke=COLOURS[a % 4], width=2.4)
    s.text(12, 274, t['new'], ORANGE, at='start', bold=True, size=15)
    s.text(350, 306, t['step'], size=15)
    return s


def tug(t, num):
    s = Sheet(700, 370)
    s.add(kit.person(WATCHMAN, 262, 172, 1.1, 1, 0), kit.person(MAYOR, 438, 172, 1.05, -1, 0), kit.person(TWIN, 350, 172, 1.08, 1, 8))
    s.path('M424 82Q438 104 452 82', stroke='#d9dde2', width=4)
    s.line(338, 82, 312, 86, '#f3ecd9', 9)
    s.line(120, 173, 580, 173, GREY, 1.5)
    names = sorted(GUILDS[0])
    for x, n in ((236, 4), (464, 12)):
        book(s, x, 190, 190, 160, (t['book'], f"{t['of']} {n}"), names, ORANGE)
    for i in range(4):
        s.text(350, 262 + 24 * i, '=', size=18, bold=True)
    return s


def common(t, num):
    s = Sheet(700, 330)
    s.ring(250, 160, 200, 124, BLUE, 2)
    s.ring(450, 160, 200, 124, ORANGE, 2)
    s.text(150, 28, t['a'], BLUE, bold=True)
    s.text(550, 28, t['b'], ORANGE, bold=True)
    p = dict(a=(200, 110), x=(350, 170), b=(500, 110), y=(120, 200))
    link(s, p['y'], p['a'], INK, 20)
    link(s, p['a'], p['x'], INK, 20)
    link(s, p['x'], p['b'], INK, 20)
    link(s, p['a'], p['b'], ORANGE, 20, -34, 2.6)
    link(s, p['y'], p['b'], ORANGE, 20, 170, 2.6)
    for name, q in p.items():
        s.dot(*q, BLUE if name in 'ay' else (ORANGE if name == 'b' else '#4d7c5a'), 17)
        s.text(q[0], q[1] + 5, name, '#fff', size=18, bold=True, italic=True)
    s.text(16, 318, f"y: {t['any']}", at='start', size=15)
    return s


def books(t, num):
    s = Sheet(700, 320)
    for x, words in ((175, t['left']), (525, t['right'])):
        s.text(x, 30, words, size=17, bold=True)
    s.line(350, 14, 350, 306, PALE, 2)
    assert same(4, 12)
    for x, n in ((94, 4), (256, 12)):
        book(s, x, 62, 116, 136, str(n), sorted(GUILDS[0]), ORANGE)
    s.text(175, 140, '=', size=26, bold=True)
    s.text(175, 246, t['same'])
    p = {n: (430 + 63 * n, 126) for n in range(4)}
    for n, colour, dy in ((1, BLUE, 0), (2, ORANGE, 0)):
        xs = [p[m][0] for m in near(n)]
        s.ring(sum(xs) / 3, 126 + dy, 96, 58 if n == 1 else 48, colour, 2.4)
        s.text(xs[0] if n == 1 else max(xs), 210, n, colour, bold=True, size=18)
        s.line(xs[0] + 8 if n == 1 else max(xs) - 8, 196, sum(xs) / 3 - (34 if n == 1 else -34), 182 if n == 1 else 173, colour, 1.5)
    for n, q in p.items():
        s.dot(*q, INK, 15)
        s.text(q[0], q[1] + 5, n, '#fff', size=15, bold=True)
    s.text(525, 246, t['other'])
    s.text(175, 276, '{0, 4, 8, 12}' if num(.5) == '0.5' else '{0; 4; 8; 12}', size=16)
    s.text(525, 276, '{0, 1, 2}  ≠  {1, 2, 3}' if num(.5) == '0.5' else '{0; 1; 2}  ≠  {1; 2; 3}', size=16)
    return s


def fork(t, num):
    s = Sheet(700, 320)

    def box(x, y, w, h, words, colour, bold=False):
        s.rect(x - w / 2, y, w, h, colour, INK, 1.6, r=9, opacity=.2)
        for i, line in enumerate(words):
            s.text(x, y + h / 2 + 6 + 22 * (i - (len(words) - 1) / 2), line, bold=bold)

    box(150, 16, 160, 44, [t['first']], BLUE, True)
    box(410, 16, 150, 44, [t['second']], ORANGE, True)
    box(590, 16, 150, 44, [t['third']], ORANGE, True)
    s.arrow(150, 62, 150, 106)
    s.arrow(420, 62, 470, 106)
    s.arrow(580, 62, 530, 106)
    box(150, 112, 270, 64, [t['out']], BLUE)
    box(500, 112, 270, 64, [t['lap'], t['lap2']], ORANGE)
    s.arrow(170, 180, 280, 238)
    s.arrow(480, 180, 400, 238)
    box(350, 244, 420, 56, [t['all']], SAND, True)
    s.rect(140, 244, 420, 56, 'none', INK, 2.4, r=9)
    return s


PICTURES = (walks, lane, tug, common, books, fork)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
