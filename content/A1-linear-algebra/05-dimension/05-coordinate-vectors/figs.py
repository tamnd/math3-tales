"""The pictures of A1 5.5, drawn from the numbers in sums.py."""
from math import hypot

from sheet import BLUE, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import BASIS, C1, C2, HOUSE, POLY, value

GREEN = '#398d76'
NAVY = '#1d3f66'
TEXT = {
    'en': dict(
        duke="the duke's map: 4, 1", fish="the fishermen's map: 2, 1", hall='town hall', pond='pond', door='green door',
        right='right angle: 2½, wrong', along='along the other street: 2', herring='Herring Street, c₁', rope='Rope Street, c₂',
        school='school', walks=['the duke: 4, 1 and 3, 0', 'the fishermen: 2, 1 and 1, 1'], low='the lowest point',
        x='x', y='y', heads=['1 at x = 0', '1 at x = 1', '1 at x = 2'],
        road=[('a vector v', 'a place, a picture, a polynomial'), ('a list of numbers', 'one weight for each basis vector'), ('a basis', 'streets in a certain order')],
        forth='solve a system', back='walk along the streets', change='another basis gives another list'),
    'vi': dict(
        duke='bản đồ của công tước: 4, 1', fish='bản đồ của dân chài: 2, 1', hall='tòa thị chính', pond='ao', door='cửa xanh',
        right='kẻ vuông góc: 2½, sai', along='kẻ dọc theo phố kia: 2', herring='phố Cá Trích, c₁', rope='phố Dây Chão, c₂',
        school='trường học', walks=['công tước: 4, 1 và 3, 0', 'dân chài: 2, 1 và 1, 1'], low='điểm thấp nhất',
        x='x', y='y', heads=['bằng 1 tại x = 0', 'bằng 1 tại x = 1', 'bằng 1 tại x = 2'],
        road=[('một vector v', 'một chỗ, một bức ảnh, một đa thức'), ('một dãy số', 'mỗi vector cơ sở một hệ số'), ('một cơ sở', 'các phố theo thứ tự')],
        forth='giải hệ phương trình', back='đi theo các phố', change='đổi cơ sở thì dãy số đổi theo'),
}
TITLES = {
    'en': ['The town twice, with straight streets and with slanted streets, and the same green door on both maps',
           'A slanted map with two lines from the door to the first street. The one that is parallel to the second street arrives at 2',
           'The way from the town hall to the green door and on to the school, on both maps, and a dashed way with the same blocks in another order',
           'The curve of the polynomial, with its lowest point at height 2 and its values 3, 6 and 11 marked',
           'Three curves. Each one has the value 1 at one of the places 0, 1 and 2, and the value 0 at the other two',
           'A vector and a list of numbers, with an arrow in each direction. An arrow goes from a basis below to the list'],
    'vi': ['Thị trấn vẽ hai lần, một lần với phố thẳng, một lần với phố chéo, và cùng một cánh cửa xanh trên cả hai bản đồ',
           'Bản đồ phố chéo với hai đường kẻ từ cánh cửa về phố thứ nhất. Đường song song với phố thứ hai gặp số 2',
           'Đường từ tòa thị chính đến cửa xanh rồi đến trường học trên cả hai bản đồ, và một đường gạch đứt đi từng ấy dãy nhà theo thứ tự khác',
           'Đồ thị của đa thức, có đánh dấu điểm thấp nhất ở độ cao 2 và các giá trị 3, 6, 11',
           'Ba đường cong. Mỗi đường có giá trị 1 tại một trong ba chỗ 0, 1, 2 và giá trị 0 tại hai chỗ kia',
           'Một vector và một dãy số, có mũi tên theo hai chiều. Từ cơ sở ở bên dưới có mũi tên đến dãy số'],
}


def cut(p, d, xs, ys):
    """The two ends of the line through p in the direction d inside the box, or None."""
    lo, hi = -99.0, 99.0
    for at, by, (a, b) in ((p[0], d[0], xs), (p[1], d[1], ys)):
        if by:
            u, v = sorted(((a - at) / by, (b - at) / by))
            lo, hi = max(lo, u), min(hi, v)
        elif not a <= at <= b:
            return None
    return ((p[0] + lo * d[0], p[1] + lo * d[1]), (p[0] + hi * d[0], p[1] + hi * d[1])) if hi - lo > 1e-6 else None


def town(s, x, y, unit, xs, ys, slanted):
    s.rect(x, y, (xs[1] - xs[0]) * unit, (ys[1] - ys[0]) * unit, SAND, INK, r=0)
    p = Plane(x - xs[0] * unit, y + ys[1] * unit, unit)
    for d, e, colour in ((C1, C2, '#8fb0d9'), (C2, C1, '#e8b88f')) if slanted else (((1, 0), (0, 1), '#8fb0d9'), ((0, 1), (1, 0), '#e8b88f')):
        for k in range(-9, 10):
            ends = cut((k * e[0], k * e[1]), d, xs, ys)
            if ends:
                s.line(*p(*ends[0]), *p(*ends[1]), colour, 2)
    return p


def go(s, p, a, b, colour, stop=0):
    """An arrow from a to b. It can stop some points earlier, so that a house does not cover its tip."""
    (x0, y0), (x1, y1) = p(*a), p(*b)
    k = 1 - stop / hypot(x1 - x0, y1 - y0)
    s.arrow(x0, y0, x0 + k * (x1 - x0), y0 + k * (y1 - y0), colour, 4.5, head=14)


def house(s, p, x, y):
    a, b = p(x, y)
    s.poly([(a - 15, b - 6), (a, b - 21), (a + 15, b - 6)], NAVY)
    s.rect(a - 12, b - 7, 24, 18, '#fff', NAVY, 2)
    s.rect(a - 4, b - 2, 8, 13, GREEN)


def hall(s, p):
    a, b = p(0, 0)
    s.rect(a - 8, b - 8, 16, 16, NAVY)


def tag(s, x, y, words, size=15, bold=False, at='middle'):
    w = len(words) * size * .56 + 8
    s.rect(x - (w / 2 if at == 'middle' else 4 if at == 'start' else w - 4), y - size, w, size + 6, '#fff', r=4, opacity=.88)
    s.text(x, y, words, at=at, size=size, bold=bold)


def two_maps(t, num):
    s, xs, ys = Sheet(700, 268), (-1, 6), (-2, 3)
    p = town(s, 14, 40, 44, xs, ys, False)
    s.text(168, 26, t['duke'], bold=True)
    for i in range(4):
        go(s, p, (i, 0), (i + 1, 0), BLUE)
    go(s, p, (4, 0), HOUSE, ORANGE, 13)
    hall(s, p)
    house(s, p, *HOUSE)
    s.ring(*p(2, 1), 15, 9, colour=BLUE, width=2, dash='')
    tag(s, p(2, 1)[0], p(2, 1)[1] - 16, t['pond'], 14)
    tag(s, p(0, 0)[0] + 6, p(0, 0)[1] + 28, t['hall'], 14)
    tag(s, p(4, 1)[0], p(4, 1)[1] - 28, t['door'], 14)
    p = town(s, 378, 40, 44, xs, ys, True)
    s.text(532, 26, t['fish'], bold=True)
    go(s, p, (0, 0), C1, BLUE)
    go(s, p, C1, (2, 2), BLUE)
    go(s, p, (2, 2), HOUSE, ORANGE, 21)
    hall(s, p)
    house(s, p, *HOUSE)
    tag(s, p(0, 0)[0] + 6, p(0, 0)[1] + 28, t['hall'], 14)
    tag(s, p(4, 1)[0] + 12, p(4, 1)[1] - 28, t['door'], 14)
    return s


def ruler(t, num):
    s, xs, ys = Sheet(700, 330), (-1, 6), (-1, 3.4)
    p = town(s, 24, 16, 66, xs, ys, True)
    s.line(*p(-1, -1), *p(3.4, 3.4), BLUE, 4)
    s.line(*p(*HOUSE), *p(2, 2), ORANGE, 4)
    s.line(*p(*HOUSE), *p(2.5, 2.5), INK, 2.5, dash='7 5')
    a = .16
    s.poly([p(2.5 - a, 2.5 - a), p(2.5, 2.5 - 2 * a), p(2.5 + a, 2.5 - a)], stroke=INK, width=1.5, closed=False)
    for k in (1, 2):
        s.dot(*p(k, k), BLUE, 6)
        tag(s, p(k, k)[0] - 18, p(k, k)[1] - 6, num(k), 16, True)
    s.dot(*p(2.5, 2.5), INK, 5)
    hall(s, p)
    house(s, p, *HOUSE)
    for y, colour, words, dash in ((60, BLUE, t['herring'], None), (100, '#e8b88f', t['rope'], None), (160, ORANGE, t['along'], None), (200, INK, t['right'], '6 4')):
        s.line(500, y - 5, 524, y - 5, colour, 4, **({'dash': dash} if dash else {}))
        s.text(532, y, words, at='start', size=14)
    return s


def school(s, p, t):
    a, b = p(7, 1)
    s.rect(a - 14, b - 11, 28, 22, '#fff', NAVY, 2)
    s.line(a, b - 11, a, b - 28, NAVY, 2)
    s.poly([(a, b - 28), (a + 13, b - 23), (a, b - 18)], ORANGE)
    tag(s, a - 10, b + 30, t['school'], 14)


def walks(t, num):
    s, xs, ys, u = Sheet(700, 246), (-.6, 7.8), (-1.6, 3.4), 40
    for k, slanted in enumerate((False, True)):
        x = 8 + k * 348
        p = town(s, x, 38, u, xs, ys, slanted)
        s.text(x + 4.2 * u, 25, t['walks'][k], bold=True)
        if slanted:
            s.line(*p(0, 0), *p(3, 3), GREEN, 3, dash='7 5')
            s.line(*p(3, 3), *p(7, 1), GREEN, 3, dash='7 5')
        steps = [C1, C1, C2, C1, C2] if slanted else [(1, 0)] * 4 + [(0, 1)] + [(1, 0)] * 3
        at = (0, 0)
        for d in steps:
            to = (at[0] + d[0], at[1] + d[1])
            go(s, p, at, to, BLUE if d in (C1, (1, 0)) else ORANGE, {HOUSE: 13 if d == (0, 1) else 20, (7, 1): 20}.get(to, 0))
            at = to
        hall(s, p)
        house(s, p, *HOUSE)
        school(s, p, t)
        tag(s, p(0, 0)[0] + 30, p(0, 0)[1] + 28, t['hall'], 14)
    return s


def curve(t, num):
    s, x0, y0, u, v = Sheet(700, 310), 350, 262, 74, 19
    s.arrow(x0 - 4.2 * u, y0, x0 + 3.4 * u, y0, INK, 1.5, head=8)
    s.arrow(x0, y0 + 14, x0, 14, INK, 1.5, head=8)
    s.text(x0 + 3.4 * u, y0 + 24, t['x'], size=15)
    s.text(x0 - 16, 24, t['y'], size=15)
    s.curve([(x0 + x / 20 * u, y0 - value(POLY, x / 20) * v) for x in range(-84, 45)], BLUE, 4)
    for x in (-1, 0, 1, 2):
        a, b = x0 + x * u, y0 - value(POLY, x) * v
        s.line(a, y0, a, b, ORANGE if x >= 0 else GREEN, 2, dash='5 4')
        s.dot(a, b, ORANGE if x >= 0 else GREEN, 7)
        s.text(a + (0 if x else 14), y0 + 24, num(x), size=15)
        s.text(a + (14 if x >= 0 else 0), b + (5 if x > 0 else 10 if x == 0 else -14), num(value(POLY, x)), at='start' if x >= 0 else 'middle', bold=True)
    s.text(x0 - 1.1 * u, y0 - 2 * v - 36, t['low'], size=15)
    return s


def bumps(t, num):
    s = Sheet(700, 240)
    for k, (coeffs, colour) in enumerate(zip(BASIS, (BLUE, ORANGE, GREEN), strict=True)):
        x0, y0, u = 56 + 232 * k, 172, 62
        s.text(x0 + 64, 24, f'\u2113{"₀₁₂"[k]}: ' + t['heads'][k], bold=True, size=15)
        s.arrow(x0 - 34, y0, x0 + 164, y0, INK, 1.5, head=8)
        s.arrow(x0, y0 + 44, x0, 46, INK, 1.5, head=8)
        s.text(x0 + 162, y0 + 22, t['x'], size=15)
        s.text(x0 - 14, 54, t['y'], size=15)
        s.line(x0, y0 - u, x0 + 140, y0 - u, PALE, 1.5)
        s.text(x0 - 10, y0 - u + 5, '1', size=14, at='end')
        pts = [(x / 40, float(value(coeffs, x / 40))) for x in range(-20, 101)]
        s.curve([(x0 + x * u, y0 - y * u) for x, y in pts if -.6 < y < 1.75], colour, 3.5)
        for x in (0, 1, 2):
            v = float(value(coeffs, x))
            s.dot(x0 + x * u, y0 - v * u, colour, 6)
            s.text(x0 + x * u + (11 if x == 0 else 0), y0 + 22, num(x), size=14)
    return s


def road(t, num):
    s, r = Sheet(700, 270), t['road']
    for x, y, w, k in ((14, 20, 260, 0), (426, 20, 260, 1), (220, 180, 260, 2)):
        s.rect(x, y, w, 72, '#fff' if k == 2 else SAND, INK, r=9)
        s.text(x + w / 2, y + 31, r[k][0], bold=True)
        s.text(x + w / 2, y + 55, r[k][1], size=14)
    s.arrow(278, 42, 420, 42, INK, 2)
    s.text(349, 32, t['forth'], size=14)
    s.arrow(422, 74, 280, 74, INK, 2)
    s.text(351, 94, t['back'], size=14)
    s.arrow(430, 178, 520, 98, INK, 2)
    s.text(446, 142, t['change'], at='end', size=14)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((two_maps, ruler, walks, curve, bumps, road), TITLES[lang], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
