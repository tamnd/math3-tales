"""The six pictures of F1 6.4, drawn from the cuts and the pairs that sums.py counts."""
from math import cos, hypot, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BRIGADE, CHOIR, GUILDS, RING, THREE, pairs

GREEN, PLUM = '#4d7c5a', '#7a4a72'
COLOURS = [ORANGE, BLUE, GREEN, PLUM]
TEXT = {
    'en': dict(
        plans=['1: a gap', '2: an overlap', '3: an empty piece', '4: clean'], notes=['0 is on no piece', '3 is on two pieces', 'a piece for nobody', 'each one on exactly one piece'],
        choir='choir', brigade='fire brigade', rule='steps of four', cake='pieces', to='collect the classes', back='"on the same piece"',
        house='in the order of the houses', guild='guild by guild', way=['1 way', '3 ways', '1 way'], big=['largest piece: 1', 'largest piece: 2', 'largest piece: 3'],
        left=['no gap', 'no overlap', 'no empty piece'], mid=['reflexive', 'transitive', 'each piece is a class'], sym='"the same" goes both ways', symm='symmetric', all='partition and equivalence relation: two ways to say one thing',
        titles=['Four round cakes with thirteen figures: with a gap, with an overlap, with an empty piece, and clean',
                'Two overlapping clubs with five people. The smith, number 5, is in both',
                'On the left four groups of dots that are joined by lines, on the right a cake with four pieces, and an arrow each way',
                'Two tables with 169 cells: stripes on the left, four full squares on the right',
                'Five ways to divide three figures, each with a table of nine cells',
                'Four conditions on the left lead to four properties, and these lead to one sentence']),
    'vi': dict(
        plans=['1: có kẽ hở', '2: lấn lên nhau', '3: có miếng rỗng', '4: đúng cách'], notes=['0 không ở miếng nào', '3 ở hai miếng', 'một miếng không có ai', 'ai cũng ở đúng một miếng'],
        choir='đội hát', brigade='đội chữa cháy', rule='bước bốn nhà', cake='các miếng bánh', to='gom các lớp', back='"cùng một miếng"',
        house='theo thứ tự nhà', guild='theo từng phường', way=['1 cách', '3 cách', '1 cách'], big=['đông nhất: 1', 'đông nhất: 2', 'đông nhất: 3'],
        left=['không kẽ hở', 'không lấn nhau', 'không miếng rỗng'], mid=['phản xạ', 'bắc cầu', 'mỗi miếng là một lớp'], sym='"cùng" thì đúng cả hai chiều', symm='đối xứng', all='phân hoạch và quan hệ tương đương: hai cách nói về một điều',
        titles=['Bốn chiếc bánh tròn có mười ba hình: có kẽ hở, lấn lên nhau, có miếng rỗng, và đúng cách',
                'Hai đội có năm người lấn lên nhau. Bác thợ rèn, số 5, ở cả hai',
                'Bên trái là bốn nhóm chấm nối với nhau, bên phải là chiếc bánh bốn miếng, mỗi chiều một mũi tên',
                'Hai bảng 169 ô: bên trái là những sọc, bên phải là bốn hình vuông kín',
                'Năm cách chia ba hình, mỗi cách có một bảng chín ô',
                'Bốn điều kiện bên trái dẫn đến bốn tính chất, rồi dẫn đến một câu']),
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


STEP = 2 * pi / 13


def at(cx, cy, r, i):
    return cx + r * sin(i * STEP), cy - r * cos(i * STEP)


def sector(s, cx, cy, r, first, last, colour, opacity=.38):
    """A piece of the cake from the place first to the place last, in steps of the ring."""
    (x1, y1), (x2, y2) = at(cx, cy, r, first), at(cx, cy, r, last)
    s.path(f'M{cx} {cy}L{x1:.1f} {y1:.1f}A{r} {r} 0 {int(last - first > 6.5)} 1 {x2:.1f} {y2:.1f}z', colour, INK, 1.6, opacity)


def cake(s, cx, cy, r, pieces, mark=(), rad=11):
    s.dot(cx, cy + 6, '#a67c52', r + 3)
    s.dot(cx, cy, '#fffaf0', r)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    for first, last, colour in pieces:
        sector(s, cx, cy, r, first, last, colour)
    for i, n in enumerate(RING):
        x, y = at(cx, cy, r * .76, i)
        s.dot(x, y, '#c2410c' if n in mark else INK, rad)
        s.text(x, y + 5, n, '#fff', size=14, bold=True)


CLEAN = [(-.5, 3.5, ORANGE), (3.5, 6.5, BLUE), (6.5, 9.5, GREEN), (9.5, 12.5, PLUM)]


def plans(t, num):
    s = Sheet(700, 560)
    cuts = [[(.5, 3.5, ORANGE), *CLEAN[1:]], [*CLEAN[:2], (6.5, 10.45, GREEN), CLEAN[3]],
            [CLEAN[0], CLEAN[1], (6.5, 9.4, GREEN), (9.4, 9.72, '#fff'), (9.72, 12.5, PLUM)], CLEAN]
    for k, pieces in enumerate(cuts):
        cx, cy = 175 + 350 * (k % 2), 128 + 280 * (k // 2)
        s.text(cx, cy - 104, t['plans'][k], bold=True)
        cake(s, cx, cy, 90, pieces, {0: (0,), 1: (3,)}.get(k, ()))
        s.text(cx, cy + 124, t['notes'][k], size=15)
        if k == 2:
            x, y = at(cx, cy, 94, 9.56)
            s.arrow(x - 44, y - 14, x - 3, y, ORANGE, 2.4)
    return s


def clubs(t, num):
    s = Sheet(700, 290)
    s.ring(255, 140, 180, 100, BLUE, 2.2)
    s.ring(445, 140, 180, 100, ORANGE, 2.2)
    s.text(150, 26, t['choir'], BLUE, bold=True)
    s.text(550, 26, t['brigade'], ORANGE, bold=True)
    p = {9: (150, 100), 1: (190, 172), 5: (350, 130), 6: (510, 172), 2: (550, 100)}
    assert set(p) == CHOIR | BRIGADE
    link(s, p[1], p[5], INK, 20, 0, 2.4)
    link(s, p[5], p[6], INK, 20, 0, 2.4)
    s.path('M206 188Q350 262 494 188', stroke=GREY, width=2.2, extra='stroke-dasharray="7 6"')
    s.line(338, 213, 362, 237, '#c2410c', 4)
    s.line(362, 213, 338, 237, '#c2410c', 4)
    for n, q in p.items():
        s.dot(*q, INK if n != 5 else GREEN, 17)
        s.text(q[0], q[1] + 6, n, '#fff', size=17, bold=True)
    return s


def there(t, num):
    s = Sheet(700, 330)
    s.text(140, 28, t['rule'], bold=True)
    s.text(560, 28, t['cake'], bold=True)
    for k, g in enumerate(GUILDS):
        cx, cy = 74 + 132 * (k % 2), 104 + 128 * (k // 2)
        p = [(cx + 38 * sin(2 * pi * i / len(g) + (pi / 4 if len(g) == 4 else 0)), cy - 38 * cos(2 * pi * i / len(g) + (pi / 4 if len(g) == 4 else 0))) for i in range(len(g))]
        for i, a in enumerate(p):
            for b in p[:i]:
                s.line(*a, *b, COLOURS[k], 2.4)
        for n, q in zip(g, p, strict=True):
            s.dot(*q, INK, 13)
            s.text(q[0], q[1] + 5, n, '#fff', size=14, bold=True)
    cake(s, 560, 164, 112, CLEAN, rad=13)
    s.arrow(288, 122, 424, 122, INK, 3)
    s.text(356, 106, t['to'], size=15)
    s.arrow(424, 206, 288, 206, ORANGE, 3)
    s.text(356, 232, t['back'], size=15)
    return s


def tables(t, num):
    s, u = Sheet(700, 370), 22
    r = pairs(GUILDS)
    colour = {n: COLOURS[k] for k, g in enumerate(GUILDS) for n in g}
    for x0, order, words in ((44, list(range(13)), t['house']), (396, RING, t['guild'])):
        s.text(x0 + 6.5 * u, 24, words, bold=True)
        for i, a in enumerate(order):
            s.text(x0 - 8, 58 + i * u + 16, a, at='end', size=14)
            s.text(x0 + (i + .5) * u, 52, a, size=14)
            for j, b in enumerate(order):
                s.rect(x0 + j * u, 58 + i * u, u, u, colour[a] if (a, b) in r else '#fff', '#d8d2c2', .8, opacity=.75 if (a, b) in r else 1)
        s.rect(x0, 58, 13 * u, 13 * u, 'none', INK, 1.6)
    return s


def five(t, num):
    s = Sheet(700, 320)
    for k, cut in enumerate(THREE):
        cx = 76 + 137 * k
        p = {1: (cx, 86), 2: (cx + 34, 138), 3: (cx - 34, 138)}
        for piece in cut:
            q = [p[n] for n in piece]
            colour = '#a9c8ec' if len(piece) == 2 else '#b9d3bf'
            if len(q) == 1:
                s.dot(*q[0], PALE, 24)
            else:
                s.path('M' + 'L'.join(f'{x} {y}' for x, y in q) + 'z', colour, colour, 48, 1, 'stroke-linejoin="round"')
        for n, q in p.items():
            s.dot(*q, INK, 14)
            s.text(q[0], q[1] + 5, n, '#fff', size=15, bold=True)
        r = pairs(cut)
        for i in range(3):
            for j in range(3):
                on = (i + 1, j + 1) in r
                s.rect(cx - 39 + 26 * j, 190 + 26 * i, 26, 26, SAND if not on else BLUE, INK, 1, opacity=.55 if on else 1)
                s.text(cx - 26 + 26 * j, 208 + 26 * i, int(on), size=15)
    for k, (first, last) in enumerate(((0, 0), (1, 3), (4, 4))):
        x = 76 + 137 * (first + last) / 2
        s.text(x, 24, t['big'][k], size=15)
        s.text(x, 306, t['way'][k], bold=True)
    for x in (145, 555):
        s.line(x, 12, x, 306, PALE, 2)
    return s


def fork(t, num):
    s = Sheet(700, 350)
    rows = [(t['left'][0], t['mid'][0], BLUE), (t['sym'], t['symm'], GREY), (t['left'][1], t['mid'][1], ORANGE), (t['left'][2], t['mid'][2], GREEN)]
    for k, (a, b, colour) in enumerate(rows):
        y = 14 + 62 * k
        s.rect(40, y, 250, 44, colour, INK, 1.5, r=8, opacity=.2)
        s.text(165, y + 28, a)
        s.arrow(296, y + 22, 398, y + 22)
        s.rect(404, y, 256, 44, colour, INK, 1.5, r=8, opacity=.2)
        s.text(532, y + 28, b, bold=True)
    s.arrow(350, 256, 350, 282)
    s.rect(30, 288, 640, 46, '#fffdf7', INK, 2.2, r=8)
    s.text(350, 317, t['all'], bold=True)
    return s


PICTURES = (plans, clubs, there, tables, five, fork)


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
