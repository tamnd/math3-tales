"""The six pictures of A2 12.4, drawn from the crossings, the table and the rods in sums.py."""
import math

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import OUTSIDE, U, V, crossings, edge, kinds, table, wedge

COPPER, GREEN = '#d98a5b', '#398d76'
PORTER = ('edmund', dict(coat='#5f7565', hair='#8c8c8c'))
TEXT = {
    'en': dict(
        slip=['Order 1', 'Order 2'], ask=[('edge 2,', 'behind it sheet 13'), ('sheet 13,', 'behind it edge 2')],
        order=['order 1', 'order 2'], cross='crossings', kinds=['sheet and sheet', 'box and box'],
        first='first', second='second', plane='in the plane', out='sticks out',
        road=[('Two orders', 'one row of edges'), ('Threads that cross', 'k · l times'), ('Edge and sheet', 'change places for free'),
              ('A sum of two sheets', 'its square is not 0'), ('One store', '1 + 3 + 3 + 1 = 8 kinds'), ('Wrap, and look', '0 means dependent')],
        titles=['A table with two order slips and a question mark between them. Thread runs from the table to the porter',
                'Three pins 2, 1, 3 above and three pins 1, 3, 2 below, joined by threads that cross at two points',
                'Two threads cross two threads at 4 points, three threads cross three at 9 points',
                'A table of 8 by 8 with the products of all kinds for three edges. Five places have a minus',
                'On the left a rod lies in the plane of the sheet, on the right a rod sticks out and makes a box',
                'Six steps: two orders, threads that cross, edge and sheet, a sum of two sheets, one store, wrap and look']),
    'vi': dict(
        slip=['Đơn 1', 'Đơn 2'], ask=[('cạnh 2,', 'theo sau là tấm 13'), ('tấm 13,', 'theo sau là cạnh 2')],
        order=['đơn 1', 'đơn 2'], cross='chỗ cắt', kinds=['tấm và tấm', 'hộp và hộp'],
        first='trước', second='sau', plane='trong mặt phẳng', out='chìa ra ngoài',
        road=[('Hai tờ đơn', 'cùng một dãy cạnh'), ('Sợi chỉ cắt nhau', 'k · l lần'), ('Cạnh và tấm', 'đổi chỗ không mất gì'),
              ('Tổng của hai tấm', 'bình phương khác 0'), ('Một kho chung', '1 + 3 + 3 + 1 = 8 loại'), ('Ghép rồi xem', '0 là phụ thuộc')],
        titles=['Cái bàn có hai tờ đơn và một dấu hỏi ở giữa. Sợi chỉ nối từ bàn sang bác gác kho',
                'Ba đinh ghim 2, 1, 3 ở trên và ba đinh ghim 1, 3, 2 ở dưới, nối bằng những sợi chỉ cắt nhau ở hai chỗ',
                'Hai sợi chỉ cắt hai sợi ở 4 chỗ, ba sợi cắt ba sợi ở 9 chỗ',
                'Bảng 8 nhân 8 ghi tích của mọi loại với ba cạnh. Có năm chỗ mang dấu trừ',
                'Bên trái là thanh nằm trong mặt phẳng của tấm, bên phải là thanh chìa ra ngoài và làm thành hộp',
                'Sáu bước: hai tờ đơn, sợi chỉ cắt nhau, cạnh và tấm, tổng của hai tấm, một kho chung, ghép rồi xem']),
}


def meet(a, b, c, d):
    """The point where the lines ab and cd cross."""
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = a, b, c, d
    n = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    p, q = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
    return (p * (x3 - x4) - (x1 - x2) * q) / n, (p * (y3 - y4) - (y1 - y2) * q) / n


def threads(s, top, bottom, x, y0, y1, step, colours, r=15):
    """Threads from the order above to the order below. The crossings are counted from the picture."""
    a = {k: (x + step * i, y0) for i, k in enumerate(top)}
    b = {k: (x + step * i, y1) for i, k in enumerate(bottom)}
    for k in top:
        s.line(*a[k], *b[k], colours[k], 4)
    points = [meet(a[j], b[j], a[k], b[k]) for i, j in enumerate(top) for k in top[i + 1:] if (a[j][0] - a[k][0]) * (b[j][0] - b[k][0]) < 0]
    for p in points:
        s.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="8" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    for spots in (a, b):
        for k, p in spots.items():
            s.dot(*p, colours[k], r, str(k))
    return len(points)


def slips(t, num):
    s = Sheet(700, 310)
    s.rect(0, 0, 700, 310, '#efece4')
    s.rect(0, 280, 700, 30, '#cfc8b8')
    for x in (62, 494):
        s.rect(x, 206, 16, 78, '#8a6239')
    s.rect(36, 190, 500, 18, '#a9773f', INK, 1.5, 3)
    for k, x in enumerate((60, 334)):
        s.rect(x, 52, 180, 126, '#fbf4df', INK, 1.8, 3)
        s.text(x + 90, 82, t['slip'][k], bold=True, size=17)
        s.line(x + 18, 94, x + 162, 94, GREY, 1)
        s.text(x + 90, 124, t['ask'][k][0], size=16)
        s.text(x + 90, 150, t['ask'][k][1], size=16)
    s.text(287, 136, '?', size=48, bold=True)
    for i in range(3):
        s.path(f'M502 {222 + 14 * i}C552 {210 + 20 * i} 580 {196 + 14 * i} 646 {192 + 14 * i}', stroke=(ORANGE, BLUE, GREEN)[i], width=2.5)
    s.add(kit.person(PORTER, 622, 296, 1.6, -1))
    for i in range(3):
        s.path(f'M601 {188 + 14 * i}C614 {197 + 14 * i} 632 {197 + 14 * i} 646 {189 + 14 * i}', stroke=(ORANGE, BLUE, GREEN)[i], width=2.5)
    return s


def two(t, num):
    s = Sheet(700, 270)
    n = threads(s, (2, 1, 3), (1, 3, 2), 230, 50, 214, 120, {1: BLUE, 2: ORANGE, 3: GREEN}, 17)
    s.text(130, 56, t['order'][0], bold=True)
    s.text(130, 220, t['order'][1], bold=True)
    s.text(596, 126, num(n), size=36, bold=True)
    s.text(596, 154, t['cross'], size=15)
    return s


def many(t, num):
    s = Sheet(700, 300)
    for k, x, step in ((2, 34, 78), (3, 352, 62)):
        first, second = tuple(range(1, k + 1)), tuple(range(k + 1, 2 * k + 1))
        colours = {i: ORANGE if i <= k else BLUE for i in first + second}
        n = threads(s, first + second, second + first, x, 40, 216, step, colours)
        assert n == crossings(second, first)
        s.text(x + step * (k - .5), 262, t['kinds'][k - 2], bold=True)
        s.text(x + step * (k - .5), 286, f"{num(n)} {t['cross']}", size=15)
    return s


def store(t, num):
    s = Sheet(700, 430)
    names = [''.join(map(str, k)) if k else None for k in kinds(3)]
    w, h, x0, y0 = 66, 42, 112, 66
    s.text(x0 + 4 * w, 22, t['second'], GREY, size=15)
    s.text(38, y0 + 4 * h, t['first'], GREY, size=15)

    def name(k):
        return 'e' + ''.join('₀₁₂₃'[int(c)] for c in k) if k else '1'
    for i, n in enumerate(names):
        s.text(x0 + w * i + w / 2, y0 - 12, name(n), bold=True, size=16)
        s.text(x0 - 26, y0 + h * i + 27, name(n), bold=True, size=16)
    for i, row in enumerate(table()):
        for j, v in enumerate(row):
            word = '0' if v is None else ('−' if v[0] < 0 else '') + name(''.join(map(str, v[1])))
            fill = GREY if v is None else ORANGE if v[0] < 0 else BLUE
            s.cell(x0 + w * j, y0 + h * i, w - 4, h - 4, word, fill, .12 if v is None else .5 if v[0] < 0 else .2, colour=GREY if v is None else INK, bold=bool(v and v[0] < 0))
    return s


def rods(t, num):
    s = Sheet(700, 330)
    label = wedge(edge(U), edge(V))
    turn, lift = math.radians(135), math.radians(20)
    eye = math.cos(turn) * math.cos(lift), math.sin(turn) * math.cos(lift), math.sin(lift)

    def plus(*vs):
        return tuple(sum(c) for c in zip(*vs, strict=True))
    for k, w in enumerate(((1, 3, 3), OUTSIDE)):
        x0 = 250 + 330 * k

        def p(v):
            """A true view of space from the direction of the eye."""
            x, y, z = v
            right = -x * math.sin(turn) + y * math.cos(turn)
            up = z * math.cos(lift) - math.sin(lift) * (x * math.cos(turn) + y * math.sin(turn))
            return x0 + 52 * right, 236 - 52 * up
        o = (0, 0, 0)
        if k:
            # an edge c leads to the eye if the face of the other two edges, moved by c, is the nearer one
            def toward(a, b, c):
                face = wedge(edge(a), edge(b))
                side = [sum(x * (-1 if k == (1, 3) else 1) * v[(set((1, 2, 3)) - set(k)).pop() - 1] for k, x in face.items()) for v in (c, eye)]
                return side[0] * side[1] > 0
            far = [c for a, b, c in ((V, w, U), (U, w, V), (U, V, w)) if toward(a, b, c)]
            assert far == [U, V]
            # the three edges at the hidden corner come first, dashed
            hidden = plus(*(a for a in (U, V, w) if a not in far), o)
            for a in (U, V, w):
                s.line(*p(hidden), *p(plus(hidden, a) if a in far else tuple(x - y for x, y in zip(hidden, a, strict=True))), GREY, 1.8, '5 5')
            near = plus(*far, o)
            for a, b in ((U, V), (U, w), (V, w)):
                c = next(c for c in (U, V, w) if c not in (a, b))
                q = c if c in far else o
                s.poly([p(q), p(plus(q, a)), p(plus(q, a, b)), p(plus(q, b))], BLUE, INK, 2, .16)
            assert len({hidden, near}) == 2
        s.poly([p(o), p(U), p(plus(U, V)), p(V)], COPPER, INK, 2, .6)
        for v, name, colour, dx, dy in ((U, 'u', INK, 4, 22), (V, 'v', INK, 18, 6), (w, 'w', BLUE if k else GREEN, 12 if k else 4, -6 if k else 30)):
            s.arrow(*p(o), *p(v), colour, 5 if v is w else 3.5, head=15 if v is w else 12)
            m = p(tuple(.55 * c for c in v))
            s.text(m[0] + dx, m[1] + dy, name, colour, size=19, bold=True)
        value = wedge(edge(w), label).get((1, 2, 3), 0)
        s.text(x0 - 80, 292, f"w = ({', '.join(map(str, w))}): {num(value)}", size=18, bold=True)
        s.text(x0 - 80, 316, t['out'] if k else t['plane'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'], w=200)
    return s


def draw(lang, t, num):
    for n, (title, one) in enumerate(zip(t['titles'], (slips, two, many, store, rods, road), strict=True), 1):
        one(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
