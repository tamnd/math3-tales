"""The seven pictures of N2 8.7, calculated from the two rules of the book and from the map of three goals."""
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import GOAL, THREE, goal, walk

GREEN = '#398d76'
TWIN = GOAL[::-1]
TEXT = {
    'en': dict(
        semi=', ', axes=('east', 'north'), corner='corner (0, 0)', one='circle: x² + y² = 4', two='x · y = 1', guess='guess', board='board', sheet='sheet', over='along y = 1',
        floor='on the floor', next='next guess', goal='goal', wide=['1.2 m wide', '160 mm wide', '4 mm wide'], count='guess {}', none='no step', touch='only touching', start='start',
        spoon='spoon', key='key', line='x = y', here='starts on this side', there='starts on this side',
        titles=['A part of the kitchen floor with a piece of a circle and a bent line that cross twice. A dot at (2, 1)',
                'Left a bent line and a straight line that touches it at the guess. Right the two bent lines and two dashed straight lines that cross',
                'Three windows, each with the last guess, the next guess and the goal',
                'Five numbers one below another, with more and more coloured digits',
                'Left two parallel dashed lines, right a circle that touches the bent line',
                'A square map in three colours. Three large countries, and between them chains of islands',
                'The plan of the floor with two planks, a spoon and a key, and the line x = y between them']),
    'vi': dict(
        semi='; ', axes=('đông', 'bắc'), corner='góc nhà (0; 0)', one='đường tròn: x² + y² = 4', two='x · y = 1', guess='chỗ đoán', board='tấm ván', sheet='tấm màn', over='dọc theo y = 1',
        floor='trên sàn', next='chỗ đoán tiếp', goal='đích', wide=['rộng 1,2 m', 'rộng 160 mm', 'rộng 4 mm'], count='lần đoán {}', none='không có bước', touch='chỉ chạm nhau', start='xuất phát',
        spoon='thìa', key='chìa khóa', line='x = y', here='xuất phát ở phía này', there='xuất phát ở phía này',
        titles=['Một phần sàn bếp với một phần đường tròn và một đường cong cắt nhau hai lần. Một chấm ở (2; 1)',
                'Bên trái một đường cong và một đường thẳng chạm nó ở chỗ đoán. Bên phải hai đường cong và hai đường thẳng đứt nét cắt nhau',
                'Ba khung, mỗi khung có chỗ đoán trước, chỗ đoán sau và đích',
                'Năm số viết chồng lên nhau, số chữ số tô màu tăng dần',
                'Bên trái hai đường đứt nét song song, bên phải một đường tròn chạm đường cong',
                'Bản đồ hình vuông ba màu. Ba vùng lớn, ở giữa là những chuỗi đảo',
                'Sơ đồ sàn bếp với hai thanh sàn, một cái thìa và một chiếc chìa khóa, ở giữa là đường thẳng x = y']),
}


def circle(p, r=2., a0=0., a1=pi / 2):
    return [p(r * cos(a0 + (a1 - a0) * i / 90), r * sin(a0 + (a1 - a0) * i / 90)) for i in range(91)]


def bent(p, lo, hi):
    return [p(lo * (hi / lo) ** (i / 90), 1 / (lo * (hi / lo) ** (i / 90))) for i in range(91)]


def kitchen(s, x0, y0, u, t, num, w=3., h=2.5):
    """The floor with its planks, the two walls and the numbers of the axes."""
    s.rect(x0, y0 - h * u, w * u, h * u, '#fff', SAND, 1.5)
    k = .2
    while k < h - .01:
        s.line(x0 + 2, y0 - k * u, x0 + w * u - 2, y0 - k * u, SAND, 1.5)
        k += .2
    s.line(x0, y0, x0 + w * u, y0, INK, 4)
    s.line(x0, y0, x0, y0 - h * u, INK, 4)
    for i in range(int(w) + 1):
        s.line(x0 + i * u, y0, x0 + i * u, y0 + 6, GREY, 2)
        s.text(x0 + i * u, y0 + 24, num(i, 0), GREY, size=14)
    for i in range(1, int(h) + 1):
        s.line(x0 - 6, y0 - i * u, x0, y0 - i * u, GREY, 2)
        s.text(x0 - 12, y0 - i * u + 5, num(i, 0), GREY, size=14, at='end')
    s.text(x0 + w * u - 4, y0 + 42, t['axes'][0], size=15, at='end')
    s.text(x0 - 10, y0 - h * u + 14, t['axes'][1], size=15, at='end')

    def p(x, y):
        return x0 + x * u, y0 - y * u
    return p


def floor(t, num):
    s = Sheet(700, 430)
    p = kitchen(s, 120, 380, 142, t, num)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(.3, 0)[0], p(0, .06)[1], t['corner'], size=14, at='start')
    s.curve(circle(p), BLUE, 4)
    s.curve(bent(p, .4, 3), GREEN, 4)
    s.text(p(1.28, 1.72)[0], p(1.28, 1.72)[1], t['one'], BLUE, bold=True, at='start', size=15)
    s.text(p(2.3, .53)[0], p(2.3, .53)[1], t['two'], GREEN, bold=True, at='start', size=15)
    s.dot(*p(2, 1), ORANGE, 8)
    s.text(p(2, 1)[0] + 14, p(2, 1)[1] + 5, f'Oliver (2{t["semi"]}1)', ORANGE, bold=True, at='start', size=15)
    return s


def boards(t, num):
    s = Sheet(700, 400)
    def p(x, z):
        return 70 + (x - 1.3) * 300, 202 - z * 110
    s.rect(70, 52, 240, 300, '#fff', INK, 2.5)
    for i in (1.5, 2):
        s.line(p(i, 0)[0], 352, p(i, 0)[0], 358, GREY, 2)
        s.text(p(i, 0)[0], 376, num(i, 1), GREY, size=14)
    for i in (-1, 0, 1):
        s.line(64, p(0, i)[1], 70, p(0, i)[1], GREY, 2)
        s.text(60, p(0, i)[1] + 5, num(i, 0), GREY, size=14, at='end')
    s.curve([p(x, x * x - 3) for x in (1.35 + i * .01 for i in range(73))], BLUE, 4)
    s.line(*p(1.44, -1.24), *p(2.07, 1.28), ORANGE, 3, '8 5')
    s.line(*p(1.3, 0), *p(2.1, 0), INK, 3)
    s.dot(*p(2, 1), ORANGE, 7)
    s.dot(*p(1.75, 0), INK, 5.5)
    s.text(p(2, 1)[0] - 14, p(2, 1)[1] - 2, t['guess'], ORANGE, bold=True, at='end', size=15)
    s.text(p(1.69, 0)[0], p(1.69, 0)[1] - 10, num(1.75, 2), INK, at='end', size=15, bold=True)
    s.text(p(1.65, -.72)[0], p(1.65, -.72)[1], t['board'], ORANGE, bold=True, at='start', size=15)
    s.text(p(1.56, -.42)[0], p(1.56, -.42)[1], t['sheet'], BLUE, bold=True, at='end', size=15)
    s.text(190, 28, t['over'], bold=True, size=15)
    x0, y0, u = 420 - 1.2 * 210, 352, 210

    def q(x, y):
        return x0 + x * u, y0 - y * u
    s.rect(420, 52, 252, 300, '#fff', INK, 2.5)
    s.text(546, 28, t['floor'], bold=True, size=15)
    for i in (1.5, 2):
        s.line(q(i, 0)[0], 352, q(i, 0)[0], 358, GREY, 2)
        s.text(q(i, 0)[0], 376, num(i, 1), GREY, size=14)
    for i in (.5, 1):
        s.line(414, q(0, i)[1], 420, q(0, i)[1], GREY, 2)
        s.text(410, q(0, i)[1] + 5, num(i, 1), GREY, size=14, at='end')
    s.curve(circle(q, 2, 0, .795), BLUE, 4)
    s.curve(bent(q, 1.2, 2.4), GREEN, 4)
    s.line(*q(2.25, 0), *q(1.55, 1.4), BLUE, 2.5, '8 5')
    s.line(*q(1.2, .9), *q(2.4, .3), GREEN, 2.5, '8 5')
    s.arrow(*q(2, 1), *q(2, .54), ORANGE, 4)
    s.dot(*q(2, 1), ORANGE, 7)
    s.dot(*q(2, .5), INK, 6)
    s.text(q(2, 1)[0] + 12, q(2, 1)[1] + 5, f'(2{t["semi"]}1)', ORANGE, bold=True, at='start', size=15)
    s.dot(*q(1.75, 1), INK, 5.5)
    s.text(q(1.75, 1)[0] - 9, q(1.75, 1)[1] + 18, num(1.75, 2), INK, at='end', size=15, bold=True)
    s.text(q(2, .5)[0] + 12, q(2, .5)[1] - 12, f'(2{t["semi"]}{num(.5, 1)})', INK, bold=True, at='start', size=15)
    return s


def glasses(t, num):
    s = Sheet(700, 318)
    w = walk(2., 1., 4)
    for i, (wide, side) in enumerate(((1.2, 200), (.16, 200), (.004, 200))):
        cx, cy = 120 + 230 * i, 146

        def q(a, cx=cx, cy=cy, k=side / wide):
            return cx + (a[0] - GOAL[0]) * k, cy - (a[1] - GOAL[1]) * k
        s.rect(cx - 100, cy - 100, 200, 200, '#fff', INK, 3, 30)
        s.ring(*q(GOAL), 15, None, GREEN, 3, '')
        a, b = q(w[i]), q(w[i + 1])
        s.arrow(*a, *b, GREY, 2.5, '5 4')
        s.dot(*a, ORANGE, 7)
        s.dot(*b, BLUE, 6)
        low = a[1] > cy
        s.text(a[0] + (0 if low else 20), a[1] + (26 if low else 6), str(i + 1), ORANGE, bold=True, size=18)
        s.text(b[0] + 28, b[1] + (-12 if i else 22), str(i + 2), BLUE, bold=True, size=18)
        s.text(cx, 272, t['wide'][i], bold=True, size=15)
    s.ring(290, 298, 9, None, GREEN, 3, '')
    s.text(308, 303, t['goal'], GREEN, bold=True, size=15, at='start')
    return s


def digits(t, num):
    s = Sheet(700, 246)
    from decimal import Decimal, getcontext
    getcontext().prec = 40
    x, y = Decimal(2), Decimal(1)
    rows = []
    for _ in range(5):
        rows.append(x)
        a, b, det = 4 - x * x - y * y, 1 - x * y, 2 * (x * x - y * y)
        x, y = x + (a * x - 2 * y * b) / det, y + (2 * x * b - y * a) / det
    exact = (Decimal(6).sqrt() + Decimal(2).sqrt()) / 2
    cut = [f'{v:.14f}'[:-1] for v in (*rows, exact)]
    found = []
    for i, word in enumerate(cut):
        y0 = 34 + 38 * i
        good = 0
        while good < len(word) and word[good] == cut[-1][good]:
            good += 1
        found.append(len(word[:good].replace('.', '')))
        last = i == 5
        s.text(200, y0, t['goal'] if last else t['count'].format(i + 1), GREEN if last else INK, at='end', bold=last)
        for j, c in enumerate(word):
            s.text(232 + 24 * j, y0, ',' if c == '.' and t['semi'] == '; ' else c, GREEN if last else ORANGE if j < good else GREY, size=22, bold=j < good)
    print('right digits', found)
    return s


def stuck(t, num):
    s = Sheet(700, 372)
    for i, r in enumerate((2., sqrt(2))):
        x0, y0, u = 50 + 345 * i, 312, 122
        s.rect(x0, y0 - 2.25 * u, 2.4 * u, 2.25 * u, '#fff', INK, 2.5)

        def p(x, y, x0=x0, y0=y0, u=u):
            return x0 + x * u, y0 - y * u
        for k in (0, 1, 2):
            s.line(p(k, 0)[0], y0, p(k, 0)[0], y0 + 6, GREY, 2)
            s.text(p(k, 0)[0], y0 + 24, str(k), GREY, size=14)
            if k:
                s.line(x0 - 6, p(0, k)[1], x0, p(0, k)[1], GREY, 2)
                s.text(x0 - 12, p(0, k)[1] + 5, str(k), GREY, size=14, at='end')
        s.curve(circle(p, r), BLUE, 4)
        s.curve(bent(p, 1 / 2.25, 2.4), GREEN, 4)
        if i == 0:
            s.line(*p(2, 0), *p(0, 2), GREEN, 2.5, '8 5')
            s.line(*p(2.4, .6), *p(.75, 2.25), BLUE, 2.5, '8 5')
            s.dot(*p(1, 1), ORANGE, 7)
            s.text(p(1, 1)[0] - 4, p(1, 1)[1] + 28, f'(1{t["semi"]}1)', ORANGE, bold=True, size=15, at='end')
        else:
            w = walk(2., 1., 4, 2)
            for a in w:
                s.dot(*p(*a), ORANGE, 5)
            s.dot(*p(1, 1), INK, 6)
            s.text(p(2, 1)[0] + 2, p(2, 1)[1] - 12, t['start'], ORANGE, bold=True, size=15)
        s.text(x0 + 1.2 * u, 24, (t['none'], t['touch'])[i], bold=True, size=15)
    return s


def colours(t, num):
    s = Sheet(700, 448)
    n, half, side = 120, 1.8, 400
    x0, y0, c = 150, 10, side / n
    m = 60
    count = 0
    paint = ('#f2b38c', '#a9c3e6', '#3f6f63')
    d = [[], [], []]
    for j in range(n):
        y = half - (j + .5) * 2 * half / n
        row = [goal(-half + (i + .5) * 2 * half / n, y) for i in range(n)]
        count += len(row)
        i = 0
        while i < n:
            k = i
            while k < n and row[k] == row[i]:
                k += 1
            if row[i] is not None:
                d[row[i]].append(f'M{i} {j}h{k - i}v1h{i - k}z')
            i = k
    assert m == n // 2
    print('squares', count)
    for k in range(3):
        s.add(f'<path d="{"".join(d[k])}" fill="{paint[k]}" transform="translate({x0} {y0}) scale({c:.5f})" shape-rendering="crispEdges"/>')

    def p(x, y):
        return x0 + (x + half) * side / (2 * half), y0 + (half - y) * side / (2 * half)
    s.rect(x0, y0, side, side, 'none', INK, 2.5)
    for k in (-1, 0, 1):
        s.line(p(k, 0)[0], y0 + side, p(k, 0)[0], y0 + side + 6, GREY, 2)
        s.text(p(k, 0)[0], y0 + side + 24, num(k, 0), GREY, size=14)
        s.line(x0 - 6, p(0, k)[1], x0, p(0, k)[1], GREY, 2)
        s.text(x0 - 12, p(0, k)[1] + 5, num(k, 0), GREY, size=14, at='end')
    for k, name in enumerate('ABC'):
        x, y = p(*THREE[k])
        s.dot(x, y, '#fff' if k == 2 else INK, 6)
        s.text(x + 16, y - 10, name, '#fff' if k == 2 else INK, bold=True, size=20)
    s.dot(*p(.3, .5), '#fff', 7)
    s.ring(*p(.3, .5), 7, None, INK, 3, '')
    s.text(x0 + side + 14, p(0, .5)[1] + 5, t['start'], size=15, at='start')
    s.line(p(.3, .5)[0] + 9, p(0, .5)[1], x0 + side + 10, p(0, .5)[1], INK, 1.5)
    return s


def plan(t, num):
    s = Sheet(700, 430)
    p = kitchen(s, 120, 380, 142, t, num)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(.3, 0)[0], p(0, .06)[1], t['corner'], size=14, at='start')
    for a, colour in ((GOAL, BLUE), (TWIN, ORANGE)):
        k = int(a[1] / .2) * .2
        x, y = p(a[0] - .34, k + .2)
        s.rect(x, y, .68 * 142, .2 * 142, colour, INK, 2, 2, .45)
    s.line(*p(0, 0), *p(2.5, 2.5), INK, 2.5, '9 6')
    for start, colour in (((2., 1.), BLUE), ((.2, 1.2), ORANGE)):
        w = walk(*start, 3)
        s.curve([p(*a) for a in w], GREY, 2)
        for a in w[:-1]:
            s.dot(*p(*a), colour, 5.5)
        s.dot(*p(*w[-1]), INK, 4.5)
    s.text(p(2.36, .56)[0], p(0, .56)[1], t['spoon'], BLUE, bold=True, at='start', size=17)
    s.text(p(.95, 1.9)[0], p(0, 1.83)[1], t['key'], ORANGE, bold=True, at='start', size=17)
    s.text(p(2.4, 2.2)[0] + 4, p(0, 2.2)[1], t['line'], at='start', size=15, bold=True)
    s.text(p(2, 1)[0] + 12, p(2, 1)[1] + 5, f'(2{t["semi"]}1)', BLUE, at='start', size=15)
    s.text(p(.2, 1.2)[0] - 6, p(.2, 1.2)[1] + 24, f'({num(.2, 1)}{t["semi"]}{num(1.2, 1)})', ORANGE, at='start', size=15)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((floor, boards, glasses, digits, stuck, colours, plan)):
        picture(t, num).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
