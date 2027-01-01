"""The six pictures of the workshop of A2 Chapter 12, drawn from the turned rows, the coins, the cards and the plate in sums.py."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CARD, PLATE, A, U, V, det, label, rounds, test, turned

COPPER, GREEN, RED = '#d98a5b', '#398d76', '#b5482e'
THREADS = (ORANGE, BLUE, GREEN, RED, '#7a5ba6', '#8a6d3b', '#4f7f8f')
THROW = (1, 1, 0, 0, 1, 1)
PLACES = ('12', '13', '14', '23', '24', '34')
TEXT = {
    'en': dict(edges='edges', cross='crossings', cm='cm', floor='floor', wall='wall', walls=['right wall', 'left wall', 'floor'], tile='tile', area='area', length='length',
               titles=['Five pins above and five pins below in the other order, and a card with a question mark over the threads between them',
                       'Rows of three, four and five edges turned round, with 3, 6 and 10 crossings',
                       'Six coins in a row with the numbers 1, 1, 0, 0, 1, 1 and three arcs that join the outer, the second and the inner pair',
                       'A card 10 wide leans against a wall. Its foot is 6 from the wall and its top is at the height 8. The strips on floor and wall are coloured',
                       'A square card in the corner of a carton, with its three shadows on the floor and the two walls, the three directions, and the corners (0, 0, 2), (2, 1, 0) and (1, 2, 4)',
                       'One tile, and the leaning sheet with the edges (3, 4) and (0, 5) that the plate makes of it']),
    'vi': dict(edges='cạnh', cross='chỗ cắt', cm='cm', floor='sàn', wall='tường', walls=['vách phải', 'vách trái', 'đáy thùng'], tile='viên gạch', area='diện tích', length='dài',
               titles=['Năm đinh ghim ở trên và năm đinh ghim ở dưới theo thứ tự ngược lại, giữa là tấm bìa có dấu hỏi che các sợi chỉ',
                       'Những hàng ba, bốn và năm cạnh quay ngược, có 3, 6 và 10 chỗ cắt',
                       'Sáu đồng xu xếp hàng với các số 1, 1, 0, 0, 1, 1 và ba vòng cung nối cặp ngoài cùng, cặp thứ hai và cặp ở giữa',
                       'Tấm bìa rộng 10 dựa vào tường. Chân cách tường 6, mép trên ở độ cao 8. Hai dải trên sàn và trên tường được tô màu',
                       'Tấm bìa vuông trong góc thùng, với ba cái bóng trên đáy và trên hai vách, ba hướng, và các góc (0, 0, 2), (2, 1, 0), (1, 2, 4)',
                       'Một viên gạch, và tấm xiên có hai cạnh (3, 4) và (0, 5) mà tấm biển biến nó thành']),
}


def threads(s, x0, y0, n, gap, step, dots=True):
    """The threads of a turned row: in each round neighbours change places, and a dot marks each crossing."""
    place, paths, marks = list(range(n)), [[(x0 + gap * k, y0)] for k in range(n)], []
    for r, (swaps, _) in enumerate(rounds(n)):
        for i in swaps:
            place[i], place[i + 1] = place[i + 1], place[i]
            marks.append((x0 + gap * (i + .5), y0 + step * (r + .5)))
        for k, t in enumerate(place):
            paths[t].append((x0 + gap * k, y0 + step * (r + 1)))
    for t, p in enumerate(paths):
        s.poly(p, 'none', THREADS[t], 3.5, closed=False)
        for (x, y), dy in ((p[0], -12), (p[-1], 26)):
            s.dot(x, y, INK, 4.5)
            s.text(x, y + dy, str(t + 1), size=17, bold=True)
    if dots:
        for x, y in marks:
            s.dot(x, y, INK, 5)
    return len(marks)


def covered(t, num):
    s = Sheet(700, 320)
    threads(s, 200, 50, 5, 75, 44, False)
    s.rect(160, 74, 380, 172, '#f5ecd7', INK, 2, 8)
    s.text(350, 178, '?', size=52, bold=True)
    return s


def rows(t, num):
    s = Sheet(700, 290)
    for n, x in ((3, 50), (4, 230), (5, 460)):
        gap = 48
        assert threads(s, x, 46, n, gap, 166 / n) == turned(n)
        sign = '−' if turned(n) % 2 else '+'
        s.text(x + gap * (n - 1) / 2, 274, f"{turned(n)} {t['cross']}: {sign}", size=17, bold=True, colour=RED if sign == '−' else GREEN)
    return s


def coins(t, num):
    s = Sheet(700, 290)
    xs = [110 + 96 * k for k in range(6)]
    for (i, j), h, c in (((0, 5), 128, ORANGE), ((1, 4), 84, BLUE), ((2, 3), 42, GREEN)):
        y = 168
        s.path(f'M{xs[i]} {y}C{xs[i]} {y - h * 1.3:.0f} {xs[j]} {y - h * 1.3:.0f} {xs[j]} {y}', stroke=c, width=3.5)
        s.text(350, y - h * .975 - 9, f'{THROW[i]} · {THROW[j]} = {THROW[i] * THROW[j]}', size=16, bold=True, colour=c)
    for x, v, p in zip(xs, THROW, PLACES, strict=True):
        s.dot(x, 196, INK, 29.5)
        s.dot(x, 196, '#dcb65c' if v else '#cfc9bb', 28)
        s.text(x, 204, str(v), size=23, bold=True)
        s.text(x, 250, p, GREY, size=16)
    assert test(THROW) == 0
    s.text(350, 278, '1 − 1 + 0 = 0', size=18, bold=True)
    return s


def postcard(t, num):
    s = Sheet(700, 330)
    length, width, foot, high = CARD
    k, ox, oy = 17, 200, 222

    def p(along, out, up):
        return ox + k * along + k * .62 * -out, oy + k * .62 * out - k * up
    s.poly([p(0, 0, 0), p(length + 4, 0, 0), p(length + 4, 0, 10.5), p(0, 0, 10.5)], '#f6f0e1', GREY, 1.2)
    s.poly([p(0, 0, 0), p(length + 4, 0, 0), p(length + 4, 8.5, 0), p(0, 8.5, 0)], '#efe7d3', GREY, 1.2)
    a, b = 2, 2 + length
    s.poly([p(a, 0, 0), p(b, 0, 0), p(b, 0, high), p(a, 0, high)], GREEN, 'none', 0, .45)
    s.poly([p(a, 0, 0), p(b, 0, 0), p(b, foot, 0), p(a, foot, 0)], BLUE, 'none', 0, .5)
    s.poly([p(a, foot, 0), p(b, foot, 0), p(b, 0, high), p(a, 0, high)], '#ffffff', INK, 2.5, .3)
    q, r, c = p(b, foot, 0), p(b, 0, high), p(b, 0, 0)
    s.line(*c, *q, INK, 1.5, '5 5')
    s.line(*c, *r, INK, 1.5, '5 5')
    s.text((c[0] + q[0]) / 2 + 20, (c[1] + q[1]) / 2 + 10, str(foot), size=17, bold=True)
    s.text(c[0] + 15, (c[1] + r[1]) / 2 + 6, str(high), size=17, bold=True)
    m = p(a + length / 2, foot, 0)
    s.text(m[0], m[1] + 22, str(length), size=17, bold=True)
    m = p(a, foot / 2, high / 2)
    s.text(m[0] - 20, m[1] + 4, str(width), size=17, bold=True)
    for j, (w, n, col) in enumerate(((t['wall'], length * high, GREEN), (t['floor'], length * foot, BLUE))):
        s.rect(556, 60 + 32 * j, 18, 18, col, INK, 1.2, 0, .55)
        s.text(584, 75 + 32 * j, f'{w}: {n}', size=17, at='start')
    return s


def corner(t, num):
    s = Sheet(700, 452)
    k, ox, oy, a, e = 68, 270, 318, radians(16), radians(24)

    def p(v):
        x, y, z = v
        return ox + k * (y * cos(a) - x * sin(a)), oy + k * (sin(e) * (x * cos(a) + y * sin(a)) - z * cos(e))
    m, top = 3.35, 4.35
    for frame in (((0, 0, 0), (m, 0, 0), (m, m, 0), (0, m, 0)), ((0, 0, 0), (m, 0, 0), (m, 0, top), (0, 0, top)), ((0, 0, 0), (0, m, 0), (0, m, top), (0, 0, top))):
        s.poly([p(v) for v in frame], '#f3ead6', GREY, 1.5)
    card = [A, tuple(a + b for a, b in zip(A, U, strict=True)), tuple(a + b + c for a, b, c in zip(A, U, V, strict=True)), tuple(a + b for a, b in zip(A, V, strict=True))]
    areas = [abs(x) for x in label(U, V)]
    for gone, c, n in ((2, BLUE, areas[0]), (1, GREEN, areas[1]), (0, ORANGE, areas[2])):
        flat = [p(tuple(0 if i == gone else x for i, x in enumerate(v))) for v in card]
        s.poly(flat, c, INK, 1.2, .55)
        x, y = min(flat) if gone == 1 else max(flat)
        end = 136 if gone == 1 else 570
        s.line(x, y, end, y, c, 1.5)
        s.text(end + (-10 if gone == 1 else 10), y + 6, f"{t['walls'][gone]}: {n}", size=17, bold=True, colour=c, at='end' if gone == 1 else 'start')
    # the three directions, with the units on them
    for i, (dx, dy) in enumerate(((-8, 20), (14, 16), (0, -10))):
        axis = tuple(m + .25 if j == i else 0 for j in range(3)) if i < 2 else (0, 0, top + .25)
        s.arrow(*p((0, 0, 0)), *p(axis), INK, 2.2, head=10)
        q = p(axis)
        s.text(q[0] + dx, q[1] + dy, str(i + 1), size=18, bold=True)
    for z in (1, 2, 3, 4):
        x, y = p((0, 0, z))
        s.line(x - 5, y, x + 5, y, INK, 2)
    s.poly([p(v) for v in card], '#ffffff', INK, 3, .45)
    for v, dx, dy, at in ((card[0], -38, 0, 'end'), (card[1], -36, -13, 'middle'), (card[3], -12, 20, 'end')):
        x, y = p(v)
        s.dot(x, y, INK, 5)
        s.text(x + dx, y + dy, f"({', '.join(map(str, v))})", size=15, bold=True, at=at)
    return s


def plate(t, num):
    s = Sheet(700, 350)
    cols = list(zip(*PLATE, strict=True))
    assert det(PLATE) == 15
    k, oy = 31, 316
    for x0, es in ((70, ((1, 0), (0, 1))), (360, cols)):
        u, v = es
        s.line(x0 - 20, oy, x0 + (70 if x0 < 200 else 160), oy, GREY, 1.5)
        s.line(x0, oy + 14, x0, oy - (70 if x0 < 200 else 290), GREY, 1.5)
        s.poly([(x0, oy), (x0 + k * u[0], oy - k * u[1]), (x0 + k * (u[0] + v[0]), oy - k * (u[1] + v[1])), (x0 + k * v[0], oy - k * v[1])], COPPER, INK, 1.5, .55)
        s.arrow(x0, oy, x0 + k * u[0], oy - k * u[1], ORANGE, 4, head=12)
        s.arrow(x0, oy, x0 + k * v[0], oy - k * v[1], BLUE, 4, head=12)
    s.arrow(165, 232, 255, 232, INK, 3, head=14)
    s.matrix(168, 142, [[num(x) for x in r] for r in PLATE], 42, 34)
    s.text(470, 170, f"{t['area']} 15", size=18, bold=True, at='start')
    s.text(345, 245, f"{t['length']} 5", size=17, bold=True, colour=BLUE, at='end')
    s.text(440, 275, f"{t['length']} 5", size=17, bold=True, colour=ORANGE, at='start')
    s.text(44, 234, t['tile'], size=16, at='start')
    s.add(kit.cat(620, 318, 1.1, look=-1))
    s.line(560, 318, 680, 318, SAND, 3)
    return s


def draw(lang, t, num):
    for n, (title, one) in enumerate(zip(t['titles'], (covered, rows, coins, postcard, corner, plate), strict=True), 1):
        one(t, num).save(f'{n:02d}', lang, title)


if __name__ == '__main__':
    both(draw, TEXT)
