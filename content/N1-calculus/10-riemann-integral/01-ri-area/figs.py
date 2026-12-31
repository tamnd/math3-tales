"""The pictures of tale 10.1: the meadow, boards and sheets, the middle that moves, the doubt, the corner in its square, the cube, a bent river, the road."""
import os
import sys
from math import cos, pi, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meadow import BLUE, DARK, GRASS, GREY, INK, ORANGE, RUST, WATER, Field, big, depth, flow, key
from sheet import Sheet, both
from sums import FOUR, ROWS

TEXT = {
    'en': dict(titles=['The meadow between the road and the river, 20 metres deep at the gate and 120 at the far end', 'Four strips with a board and a sheet in each',
                       'The bars between boards and sheets for 4, 10, 100 and 1000 strips, with their middles', 'The depths of the boards and of the sheets side by side',
                       'The meadow cut into a straight strip and a crooked corner in a square', 'A cube of two blocks with three plates of four, a cube of three blocks, and a cube of two blocks with three plates of nine',
                       'A river that comes and goes, with four strips of different widths', 'The road of the tale: boards and sheets lead to one number'],
               road='road, metres from the gate', river='the Long River', meadow='the meadow', board='board', sheet='sheet', strips='{} strips',
               boards='boards', sheets='sheets', none='no partner', strip='straight strip: 2000 m²', corner='crooked corner', square='square, 10,000 m²',
               plates='less: 8 and three of 4', cube='8 and the skin of 19', more='more: 8 and three of 9', parts='slices: 14 and 30 of 64',
               flow=[('Boards inside', 'never too large'), ('Sheets outside', 'never too small'), ('The area', 'lies between them'),
                     ('The doubt', 'as small as you like'), ('The cubes', 'one third always fits'), ('Only one number', '5333 and a third')]),
    'vi': dict(titles=['Cánh đồng nằm giữa con đường và dòng sông, ở cổng sâu 20 mét, ở đầu kia sâu 120 mét', 'Bốn dải đất, mỗi dải có một tấm ván và một tấm vải',
                       'Khúc nằm giữa ván và vải khi có 4, 10, 100 và 1000 dải, cùng với điểm chính giữa', 'Độ sâu của các tấm ván và của các tấm vải đặt cạnh nhau',
                       'Cánh đồng chia thành một dải thẳng và một góc cong nằm trong hình vuông', 'Khối lập phương cạnh hai thêm ba tấm bốn viên, khối lập phương cạnh ba, và khối cạnh hai thêm ba tấm chín viên',
                       'Con sông lúc xa lúc gần, và bốn dải rộng hẹp khác nhau', 'Đường đi của câu chuyện: ván và vải cùng dẫn đến một số'],
               road='con đường, số mét tính từ cổng', river='sông Dài', meadow='cánh đồng', board='tấm ván', sheet='tấm vải', strips='{} dải',
               boards='ván', sheets='vải', none='không có cặp', strip='dải thẳng: 2000 m²', corner='góc cong', square='hình vuông, 10\u2009000 m²',
               plates='ít hơn: 8 và ba tấm 4', cube='8 và lớp vỏ 19 viên', more='nhiều hơn: 8 và ba tấm 9', parts='số lát: 14 và 30, trong 64',
               flow=[('Ván ở trong', 'không bao giờ quá lớn'), ('Vải ở ngoài', 'không bao giờ quá bé'), ('Diện tích', 'nằm giữa hai bên'),
                     ('Phần còn ngờ', 'bé bao nhiêu cũng được'), ('Khối lập phương', 'một phần ba luôn lọt'), ('Chỉ một số', '5333 và một phần ba')]),
}


def meadow(s, lang, t, num):
    m = Field(s, 90, 290, 5.2, 2.1, top=132)
    m.edge()
    m.road()
    m.marks(FOUR)
    for x in FOUR:
        px, py = m.at(x, depth(x))
        s.line(px, py, *m.at(x, 0), RUST, 2.5)
        s.text(px + 8, (py + 290) / 2 + 6, f'{num(float(depth(x)))} m', at='start', size=16, bold=True)
    s.text(350, 335, t['road'], size=15)
    s.text(230, 70, t['river'], DARK, bold=True, size=18)
    s.text(418, 280, t['meadow'], '#4a5d23', size=16)


def pair(s, lang, t, num):
    m = Field(s, 60, 290, 4.6, 2.1, top=132)
    m.boards(FOUR)
    m.sheets(FOUR)
    m.edge()
    m.road()
    m.marks(FOUR)
    for i, a in enumerate(FOUR[:-1]):
        x = m.at(a + 12.5, 0)[0]
        s.text(x, m.at(0, depth(a))[1] + 20, num(float(depth(a))), RUST, size=16, bold=True)
        s.text(x, m.at(0, depth(FOUR[i + 1]))[1] - 8, num(float(depth(FOUR[i + 1]))), DARK, size=16, bold=True)
    key(s, 568, 60, t['board'], t['sheet'])
    s.text(290, 335, t['road'], size=15)


def middle(s, lang, t, num):
    x = lambda v: 165 + (float(v) - 4000) * .16
    for i, n in enumerate((4, 10, 100, 1000)):
        y, (low, high) = 32 + 52 * i, ROWS[n]
        s.text(100, y + 6, t['strips'].format(n), at='end', size=16, bold=True)
        s.rect(x(low), y - 9, x(high) - x(low), 18, GREY, opacity=.28)
        s.rect(x(low) - 5, y - 13, 5, 26, ORANGE)
        s.rect(x(high), y - 13, 5, 26, BLUE)
        s.text(x(low) - 12, y + 6, big(low, lang), RUST, at='end', size=16)
        s.text(x(high) + 12, y + 6, big(high, lang), DARK, at='start', size=16)
        mid = x((low + high) / 2)
        for d in (-1, 1):
            s.line(mid - 6, y - 6 * d, mid + 6, y + 6 * d, INK, 3)
    s.line(x(4000), 224, x(7000), 224, GREY, 1.5)
    for v in range(4000, 7001, 500):
        s.line(x(v), 219, x(v), 229, GREY, 1.5)
        s.text(x(v), 248, v, GREY, size=14)
    s.text(x(7000) + 14, 229, 'm²', GREY, at='start', size=15)


def partners(s, lang, t, num):
    y0, w = 236, 70
    for row, (name, values, first) in enumerate(((t['boards'], FOUR[:-1], 0), (t['sheets'], FOUR[1:], 1))):
        x0 = 50 + 330 * row
        for i, x in enumerate(values):
            h = float(depth(x)) * 1.5
            left = x0 + i * w
            alone = (row == 0 and i == 0) or (row == 1 and i == 3)
            s.rect(left, y0 - h, w - 10, h, BLUE if row else ORANGE, (DARK if row else RUST), 3 if alone else 1.2, opacity=.2 if row else .42)
            s.text(left + (w - 10) / 2, y0 - h - 8, num(float(depth(x))), size=16, bold=alone)
            if alone:
                s.text(left + (w - 10) / 2 + (8 if row == 0 else 0), y0 + 48, t['none'], size=15, bold=True)
            else:
                s.dot(left + (w - 10) / 2, y0 + 17, INK, 12, 'abc'[i - 1 + first])
        s.line(x0 - 8, y0, x0 + 4 * w, y0, INK, 3)
        s.text(x0 + 2 * w - 5, y0 + 78, name, bold=True, size=18)


def corner(s, lang, t, num):
    k, x0, y0 = 2.9, 110, 372
    m = Field(s, x0, y0, k, k, top=120)
    s.rect(x0, y0 - 20 * k, 100 * k, 20 * k, '#b7cf95')
    m.edge()
    m.road()
    s.path(f'M{x0} {y0 - 20 * k}V{y0 - 120 * k}H{x0 + 100 * k}V{y0 - 20 * k}Z', stroke=RUST, width=2.5, extra='stroke-dasharray="7 5"')
    s.size(x0 - 14, y0, x0 - 14, y0 - 20 * k)
    s.text(x0 - 26, y0 - 10 * k + 5, '20 m', at='end', size=16)
    s.size(x0 - 14, y0 - 20 * k, x0 - 14, y0 - 120 * k)
    s.text(x0 - 26, y0 - 70 * k + 5, '100 m', at='end', size=16)
    s.size(x0, y0 + 14, x0 + 100 * k, y0 + 14, '100 m')
    s.text(x0 + 140, y0 - 24, t['strip'], size=16)
    s.text(x0 + 220, y0 - 82, t['corner'], size=16, bold=True)
    s.text(x0 + 18, y0 - 310, t['square'], at='start', size=16)
    # the right half: the corner alone, in four strips, counted in parts of the square
    x1, y1, u = 440, 330, 232
    s.rect(x1, y1 - u, u, u, WATER)
    s.poly([(x1, y1), *[(x1 + u * i / 60, y1 - u * (i / 60) ** 2) for i in range(61)], (x1 + u, y1)], fill=GRASS)
    s.curve([(x1 + u * i / 60, y1 - u * (i / 60) ** 2) for i in range(61)], DARK, 2.5)
    for k in range(1, 16):
        s.line(x1, y1 - u * k / 16, x1 + u, y1 - u * k / 16, '#c9d2d9', .7)
    for i in range(4):
        low, high = u * i * i / 16, u * (i + 1) ** 2 / 16
        s.rect(x1 + i * u / 4, y1 - low, u / 4, low, ORANGE, RUST, 1.5, opacity=.42)
        s.path(f'M{x1 + i * u / 4} {y1}V{y1 - high}h{u / 4}V{y1}', stroke=BLUE, width=2, extra='stroke-dasharray="6 4"', fill=BLUE, opacity=.1)
        s.text(x1 + (i + .5) * u / 4, y1 - low + (18 if i != 1 else -1), i * i, RUST, bold=True, size=17)
        s.text(x1 + (i + .5) * u / 4, y1 - high - 8, (i + 1) ** 2, DARK, bold=True, size=17)
    s.rect(x1, y1 - u, u, u, 'none', RUST, 2.5)
    s.text(x1 + u / 2, y1 + 44, t['parts'], size=17, bold=True)


def block(s, x, y, a, tone):
    """One block of the isometric drawing with its front corner at (x, y)."""
    c, h = a * cos(pi / 6), a * sin(pi / 6)
    top, left, right = tone
    s.poly([(x, y - a), (x + c, y - a - h), (x, y - a - 2 * h), (x - c, y - a - h)], top, INK, 1)
    s.poly([(x, y), (x, y - a), (x - c, y - a - h), (x - c, y - h)], left, INK, 1)
    s.poly([(x, y), (x, y - a), (x + c, y - a - h), (x + c, y - h)], right, INK, 1)


def stack(s, x, y, a, cells, tone):
    """Blocks at the cells (i, j, k), i to the left back, j to the right back, k up. The far ones come first."""
    c, h = a * cos(pi / 6), a * sin(pi / 6)
    for i, j, k in sorted(cells, key=lambda q: (-q[0] - q[1], q[2])):
        block(s, x + (j - i) * c, y - (i + j) * h - k * a, a, tone)


WOOD, SKIN = ('#f0dfc0', '#d9bd8b', '#c7a669'), ('#cfe0f2', '#9dbfe3', '#7ba6d4')


def cubes(s, lang, t, num):
    a, two = 27, range(2)
    for x, side, g, words in ((116, two, .55, t['plates']), (584, range(-1, 2), .75, t['more'])):
        y = 200
        stack(s, x, y, a, [(i, j, k) for i in two for j in two for k in two], WOOD)
        up = [k + (side[0] < 0) for k in side]
        stack(s, x, y, a, [(i, j, 2 + g) for i in side for j in side], SKIN)
        stack(s, x, y, a, [(i, -1 - g, k) for i in side for k in up], SKIN)
        stack(s, x, y, a, [(-1 - g, j, k) for j in side for k in up], SKIN)
        s.text(x, 292, words, bold=True, size=16)
    three = range(-1, 2)
    stack(s, 350, 200, a, [(i, j, k + 1) for i in three for j in three for k in three], SKIN)
    s.text(350, 292, t['cube'], bold=True, size=16)
    for x in (232, 464):
        s.text(x, 162, '<', bold=True, size=30)


def shore(x):
    return 62 + 34 * sin(2 * pi * float(x) / 78 - .35) - 9 * cos(2 * pi * float(x) / 40)


def bent(s, lang, t, num):
    posts = [0, 15, 60, 80, 100]
    m = Field(s, 60, 280, 4.6, 2.1, f=shore, top=122)
    ends = [[shore(a + (b - a) * k / 400) for k in range(401)] for a, b in zip(posts, posts[1:], strict=False)]
    m.boards(posts, [min(e) for e in ends])
    m.sheets(posts, [max(e) for e in ends])
    m.edge()
    m.road()
    m.marks(posts)
    key(s, 568, 60, t['board'], t['sheet'])
    s.text(290, 325, t['road'], size=15)


def road(s, lang, t, num):
    b = t['flow']
    flow(s, {'in': (180, 14, *b[0]), 'out': (520, 14, *b[1]), 'area': (350, 116, *b[2]), 'doubt': (180, 218, *b[3]), 'cube': (520, 218, *b[4]), 'one': (350, 320, *b[5])},
         [('in', 'area'), ('out', 'area'), ('area', 'doubt'), ('area', 'cube'), ('doubt', 'one'), ('cube', 'one')], w=210)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((meadow, 350), (pair, 350), (middle, 260), (partners, 326), (corner, 412), (cubes, 310), (bent, 340), (road, 400))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
