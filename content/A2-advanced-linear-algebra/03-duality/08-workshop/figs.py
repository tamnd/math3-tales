"""The four pictures of the workshop of A2 3: the gauge that is not set yet, seven coins, an orange with three cuts, and the dials of Number Eight."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import ASKS, GROUPS, PAIRS, ROW, called, flip, read

GREEN = '#398d76'
TEXT = {
    'en': dict(
        gauge='gauge x', rod='rod', wanted='wanted', worth='worth', names=['first', 'second', 'third'], turned='turned', shows='shows',
        height='height', area='area of the cut', pair='(%s, %s)', amounts=['· 1', '· 4', '· 1'],
        titles=['Two arrows (1, 2) and (1, 1) and the upright lines 0 and 1 of the gauge x. It shows 1 for both rods, wanted are 1 and 0',
                'Seven coins 0 1 1 0 1 1 1 with three rows of marks below. The first and the third gauge show 1, the second shows 0',
                'An orange with three level cuts, and a curve that rises from 0 to 50.3 and falls back to 0',
                'Eight circles with arrows: 1 to 2, 2 to 3, 5 to 6 and back, 7 to 8 and back, 8 to itself. Circle 4 has no arrow']),
    'vi': dict(
        gauge='đồng hồ x', rod='thanh', wanted='cần', worth='đáng', names=['thứ nhất', 'thứ hai', 'thứ ba'], turned='bị lật', shows='chỉ',
        height='độ cao', area='diện tích mặt cắt', pair='(%s; %s)', amounts=['· 1', '· 4', '· 1'],
        titles=['Hai mũi tên (1; 2) và (1; 1) cùng đường số 0 và đường số 1 thẳng đứng của đồng hồ x. Nó chỉ 1 với cả hai thanh, trong khi cần 1 và 0',
                'Bảy đồng xu 0 1 1 0 1 1 1 với ba hàng dấu bên dưới. Đồng hồ thứ nhất và thứ ba chỉ 1, chiếc thứ hai chỉ 0',
                'Một quả cam với ba nhát cắt ngang, và một đường cong đi từ 0 lên 50,3 rồi về 0',
                'Tám vòng tròn với các mũi tên: 1 đến 2, 2 đến 3, 5 đến 6 và ngược lại, 7 đến 8 và ngược lại, 8 đến chính nó. Vòng 4 không có mũi tên']),
}


def still(t, num):
    s = Sheet(700, 330)
    p = s.plane(130, 270, 76, (-1, 4), (0, 3), num=num, names=('x', 'y'), numbers=False)
    for k in range(-1, 5):
        main = k in (0, 1)
        s.line(*p(k, -.3), *p(k, 2.9), GREEN if main else PALE, 3 if main else 1.5)
        if main:
            s.text(p(k, 0)[0], p(0, -.3)[1] + 20, num(k), GREEN, bold=True)
    for (x, y), colour in zip(PAIRS[0], (ORANGE, BLUE), strict=True):
        s.arrow(*p(0, 0), *p(x, y), colour, 4)
    s.text(570, 50, t['gauge'], GREEN, size=20, bold=True)
    for i, (rod, colour) in enumerate(zip(PAIRS[0], (ORANGE, BLUE), strict=True)):
        s.text(570, 108 + 104 * i, f'{t["rod"]} {i + 1}: ' + t['pair'] % rod, colour, bold=True)
        s.text(570, 146 + 104 * i, num(read((1, 0), rod)), size=30, bold=True)
        s.text(570, 168 + 104 * i, f'{t["wanted"]} {num(1 - i)}', GREY, size=15)
    return s


def coins(t, num):
    s = Sheet(700, 292)
    row, x0, step = flip(ROW, 5), 160, 62
    for k, r in enumerate(row, 1):
        x = x0 + step * (k - 1)
        s.text(x, 20, num(k), GREY, size=15)
        s.add(f'<circle cx="{x}" cy="58" r="25" fill="{ORANGE if r else SAND}" fill-opacity="{.55 if r else 1}" stroke="{INK}" stroke-width="{3.5 if k == 5 else 1.5}"/>')
        s.text(x, 64, num(r), size=18, bold=True)
    s.text(x0 + 4 * step, 104, t['turned'], size=15, bold=True)
    for i, (group, name, seen) in enumerate(zip(GROUPS, t['names'], called(row), strict=True)):
        y = 132 + 54 * i
        s.rect(x0 - 31, y, 7 * step, 40, SAND, r=4, opacity=.6)
        s.text(x0 - 42, y + 26, name, at='end', bold=True)
        for k in group:
            s.dot(x0 + step * (k - 1), y + 20, ORANGE if row[k - 1] else GREY, 9)
        s.text(x0 + 6.5 * step + 12, y + 26, f'{t["shows"]} {num(seen)}', BLUE if seen else INK, at='start', bold=True)
    return s


def orange(t, num):
    s = Sheet(700, 320)
    cx, cy, unit = 150, 160, 30
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{4 * unit}" fill="{ORANGE}" fill-opacity=".45" stroke="{INK}" stroke-width="2"/>')
    s.ring(cx, cy, 4 * unit, 22, INK, 2)
    for y in (cy - 4 * unit, cy + 4 * unit):
        s.dot(cx, y, INK, 5)
    for h, y in ((8, cy - 4 * unit), (4, cy), (0, cy + 4 * unit)):
        s.text(cx + 4 * unit + 14, y + 5, num(h), GREY, at='start', size=15)
    p = Plane(375, 270, 32)
    s.line(375, 270, 631, 270, GREY, 1.5)
    s.text(503, 313, t['height'], size=15)
    k = 200 / (16 * pi)
    points = [(p(x / 8, 0)[0], 270 - k * pi * (x / 8) * (8 - x / 8)) for x in range(65)]
    s.poly([(375, 270), *points, (p(8, 0)[0], 270)], fill=ORANGE, opacity=.3)
    s.curve(points, INK, 3)
    for x, area, word in zip((0, 4, 8), (0, 50.3, 0), t['amounts'], strict=True):
        s.line(p(x, 0)[0], 270, p(x, 0)[0], 270 - k * area, BLUE, 3)
        s.dot(p(x, 0)[0], 270 - k * area, BLUE, 6)
        s.text(p(x, 0)[0], 292, num(x), GREY, size=15)
        s.text(p(x, 0)[0] + (12 if x else -12), 150 if area else 275, f'{num(area)} {word}', BLUE, bold=True, at='start' if x else 'end')
    s.text(p(4, 0)[0], 40, t['area'], bold=True)
    return s


def dials(t, num):
    s = Sheet(700, 210)
    at = {1: (70, 105), 2: (160, 105), 3: (250, 105), 4: (335, 105), 5: (415, 105), 6: (500, 105), 7: (580, 105), 8: (665 - 15, 105)}
    groups = (((1, 2, 3), BLUE), ((4,), GREY), ((5, 6), ORANGE), ((7, 8), GREEN))
    for members, colour in groups:
        a, b = at[members[0]][0], at[members[-1]][0]
        s.rect(a - 32, 46, b - a + 64, 118, colour, r=14, opacity=.13)
    r = 21
    for new, old in ASKS.items():
        for k in old:
            (x, y), (u, v) = at[new], at[k]
            if new == k:
                s.path(f'M{x - 9},{y + r + 1} C{x - 20},{y + 62} {x + 20},{y + 62} {x + 11},{y + r + 8}', 'none', INK, 2.2)
                s.arrow(x + 11.5, y + r + 10, x + 9, y + r, INK, 2.2, head=9)
            else:
                both_ways = new in ASKS[k]
                tilt = (pi / 5 if u > x else pi + pi / 5) if both_ways else (0 if u > x else pi)
                back = pi - pi / 5 if u > x else -pi / 5
                s.arrow(x + r * cos(tilt), y - r * sin(tilt), u + (r * cos(back) if both_ways else -r - 2), v - (r * sin(back) if both_ways else 0), INK, 2.2, head=9)
    for members, colour in groups:
        for k in members:
            x, y = at[k]
            s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{colour}" stroke-width="3"/>')
            s.text(x, y + 6, num(k), size=18, bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((still, coins, orange, dials), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
