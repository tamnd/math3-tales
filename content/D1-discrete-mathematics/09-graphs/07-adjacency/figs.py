"""The seven pictures of D1 9.7: table and cards, the large table, few ones and many, the square, two rounds, another order, and the road."""
from math import hypot

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CARDS, ISLES, LINES, ORDER, SQUARE, A, table

TEXT = {
    'en': dict(
        cards='Alice: five cards', grid="Oliver: a table", metres='10 m', box='1000 cards', few='few lines: sparse', many='many lines: dense',
        one='one bridge: A', two='two bridges: A²', rounds=['a, b, c, a', 'a, c, b, a'], order=['from a to e', 'from e to a'],
        road=[('1000 islands', '1 000 000 cells, 6000 names'), ('A², row a, column d', '1 way over two bridges'), ('Diagonal of A³', 'sum 6: one triangle')],
        titles=['On the left a graph with five dots, in the middle its table with zeros and ones, on the right five cards with neighbours',
                'A square white sheet of ten by ten metres lies on the quay. Beside it stand Oliver, Alice and a small box with cards',
                'Two square patterns of twenty rows. On the left few dark cells, on the right nearly all cells are dark except the diagonal and a few more',
                'Two tables with five rows. On the left A with rows a and d in orange, on the right A squared with 2, 2, 3, 2, 1 on the diagonal and an orange cell in row a, column d',
                'The same graph two times. On the left the way a, b, c, a in orange, on the right the way a, c, b, a',
                'Two tables of the same graph, the left one with the names from a to e, the right one from e to a',
                'Three boxes. 1000 islands need 1 000 000 cells or 6000 names. A squared has 1 in row a, column d. The diagonal of the third power has the sum 6, so one triangle']),
    'vi': dict(
        cards='Alice: năm tấm thẻ', grid='Oliver: một cái bảng', metres='10 m', box='1000 tấm thẻ', few='ít đường nối: thưa', many='nhiều đường nối: dày',
        one='một cây cầu: A', two='hai cây cầu: A²', rounds=['a, b, c, a', 'a, c, b, a'], order=['từ a đến e', 'từ e về a'],
        road=[('1000 hòn đảo', '1 000 000 ô, 6000 tên'), ('A², hàng a, cột d', '1 cách qua hai cây cầu'), ('Đường chéo của A³', 'tổng 6: một tam giác')],
        titles=['Bên trái là đồ thị năm chấm, ở giữa là bảng các số 0 và 1, bên phải là năm tấm thẻ ghi láng giềng',
                'Tờ giấy trắng hình vuông mười mét nhân mười mét nằm trên bến cảng. Bên cạnh là Oliver, Alice và một chiếc hộp nhỏ đựng thẻ',
                'Hai bảng vuông hai mươi hàng. Bên trái có ít ô sẫm, bên phải gần như mọi ô đều sẫm, trừ đường chéo và vài ô khác',
                'Hai bảng năm hàng. Bên trái là A với hàng a và hàng d màu cam, bên phải là A bình phương với đường chéo 2, 2, 3, 2, 1 và một ô màu cam ở hàng a, cột d',
                'Cùng một đồ thị vẽ hai lần. Bên trái là lối a, b, c, a màu cam, bên phải là lối a, c, b, a',
                'Hai cái bảng của cùng một đồ thị, bảng bên trái ghi tên từ a đến e, bảng bên phải từ e về a',
                'Ba ô. 1000 hòn đảo cần 1 000 000 ô hoặc 6000 tên. A bình phương có số 1 ở hàng a, cột d. Đường chéo của lũy thừa ba có tổng 6, tức một tam giác']),
}
PAPER = '#fbf8f1'


def isles(x, y, k=1.0):
    return {'a': (x, y), 'b': (x, y + 100 * k), 'c': (x + 58 * k, y + 50 * k), 'd': (x + 116 * k, y + 50 * k), 'e': (x + 174 * k, y + 50 * k)}


def graph(s, at, lines, r=16):
    for a, b in lines:
        s.line(*at[a], *at[b], INK, 3.5)
    for v, (x, y) in at.items():
        s.dot(x, y, BLUE, r, v)


def grid(s, x, y, rows, names, colour, w=34, h=30):
    """A table with the names of the islands above its columns and before its rows. colour(i, j) gives (fill, opacity)."""
    for i, v in enumerate(names):
        s.text(x + i * (w + 4) + w / 2, y - 10, v, BLUE, bold=True)
        s.text(x - 16, y + i * (h + 4) + h / 2 + 6, v, BLUE, bold=True)
        for j in range(len(names)):
            fill, opacity = colour(i, j)
            s.cell(x + j * (w + 4), y + i * (h + 4), w, h, str(rows[i][j]), fill, opacity, bold=rows[i][j] > 0)


def both_ways(t, num):
    s = Sheet(700, 270)
    graph(s, isles(30, 75), LINES)
    grid(s, 272, 56, A, ISLES, lambda i, j: (BLUE, .28) if A[i][j] else (SAND, 1))
    s.text(365, 254, t['grid'], bold=True)
    for k, v in enumerate(ISLES):
        x, y = 494 + 68 * (k % 3) + 34 * (k // 3), 30 + 100 * (k // 3)
        s.rect(x, y, 58, 90, PAPER, GREY, 1.5, r=4)
        s.text(x + 29, y + 22, v, BLUE, bold=True)
        s.line(x + 8, y + 31, x + 50, y + 31, GREY, 1.2)
        s.text(x + 29, y + 56, ' '.join(CARDS[v]))
    s.text(591, 254, t['cards'], bold=True)
    return s


def large(t, num):
    s = Sheet(700, 330)
    s.rect(0, 282, 700, 48, '#cfe0ea')
    s.rect(0, 0, 700, 282, '#d8d2c4')
    # the sheet lies flat: its front edge is 400 wide, so one metre is 40, and all sides are ten metres
    x0, y0, w, dx, dy = 40, 262, 400, 110, -170
    s.poly([(x0, y0), (x0 + w, y0), (x0 + w + dx, y0 + dy), (x0 + dx, y0 + dy)], '#fff', INK, 1.8)
    for i in range(1, 10):
        q = i / 10
        s.line(x0 + w * q, y0, x0 + w * q + dx, y0 + dy, '#b9b4a8', 1)
        s.line(x0 + dx * q, y0 + dy * q, x0 + w + dx * q, y0 + dy * q, '#b9b4a8', 1)
    s.text(x0 + dx + w / 2, y0 + dy - 10, t['metres'], bold=True)
    s.text(x0 + dx / 2 - 14, y0 + dy / 2, t['metres'], at='end', bold=True)
    s.add(kit.person('oliver', 545, 178, .5, -1, 40))
    s.add(kit.person('alice', 520, 262, .5, 1, 30))
    s.rect(560, 250, 18, 11, '#c9a26b', INK, 1.3, r=1)
    s.rect(558, 247, 22, 4, '#b98e55', INK, 1.3, r=1)
    s.text(590, 262, t['box'], at='start', bold=True)
    s.add(kit.boat(620, 308, '#a87b4f', .7))
    return s


def crowd(t, num):
    n = 20
    few = {frozenset((i, i + 1)) for i in range(n - 1)} | {frozenset(e) for e in ((0, 4), (2, 9), (5, 13), (7, 18), (11, 16))}
    s = Sheet(700, 300)
    for x, dense, words in ((80, False, 'few'), (380, True, 'many')):
        s.rect(x - 2, 14, 244, 244, PAPER, GREY, 1.5)
        for i in range(n):
            for j in range(n):
                if i != j and (frozenset((i, j)) in few) != dense:
                    s.rect(x + 12 * i + .7, 16 + 12 * j + .7, 10.6, 10.6, BLUE)
        s.text(x + 120, 284, t[words], bold=True)
    return s


def square(t, num):
    s = Sheet(700, 260)
    grid(s, 110, 44, A, ISLES, lambda i, j: (ORANGE, .3) if i in (0, 3) else (SAND, 1))
    s.text(203, 244, t['one'], bold=True)
    s.arrow(325, 126, 385, 126, INK, 2.5)
    grid(s, 440, 44, SQUARE, ISLES, lambda i, j: (ORANGE, .55) if (i, j) == (0, 3) else (SAND, 1))
    s.text(533, 244, t['two'], bold=True)
    return s


def rounds(t, num):
    s = Sheet(700, 220)
    for x, way, words in ((70, 'abca', t['rounds'][0]), (430, 'acba', t['rounds'][1])):
        at = isles(x, 36, 1.12)
        for a, b in LINES:
            s.line(*at[a], *at[b], '#b9b4a8', 3)
        for k, (u, v) in enumerate(zip(way, way[1:], strict=False), 1):
            (a, b), (c, d) = at[u], at[v]
            long = hypot(c - a, d - b)
            ux, uy = (c - a) / long, (d - b) / long
            s.arrow(a + 18 * ux, b + 18 * uy, c - 19 * ux, d - 19 * uy, ORANGE, 4.5, head=12)
            mx, my = at['a'][0] + 24, at['c'][1]
            px, py = (a + c) / 2, (b + d) / 2
            far = hypot(px - mx, py - my)
            s.text(px + 17 * (px - mx) / far, py + 17 * (py - my) / far + 5, str(k), ORANGE, bold=True)
        for v, (a, b) in at.items():
            s.dot(a, b, BLUE, 16, v)
        s.text(x + 97, 204, words, bold=True)
    return s


def order(t, num):
    s = Sheet(700, 260)
    for x, names, words in ((110, ISLES, t['order'][0]), (440, ORDER, t['order'][1])):
        rows = table(names, LINES)
        grid(s, x, 44, rows, names, lambda i, j, rows=rows: (BLUE, .28) if rows[i][j] else (SAND, 1))
        s.text(x + 93, 244, words, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 96)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((both_ways, large, crowd, square, rounds, order, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
