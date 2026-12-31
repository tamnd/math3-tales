"""The seven pictures of D1 9.7: table and cards, the large table, few ones and many, the square, two rounds, another order, and the road."""
from math import hypot

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CARDS, ISLES, LINES, ORDER, SQUARE, A, table

TEXT = {
    'en': dict(
        cards='Alice: five cards', grid="Oliver: a table", metres='10 m', box='1000 cards', few='few lines: sparse', many='many lines: dense',
        one='one bridge: A', two='two bridges: A²', rounds=['a, b, c, a', 'a, c, b, a'], order=['from a to e', 'from e to a'],
        road=[('One map', 'a table or cards'), ('Questions', 'each wins sometimes'), ('A thousand islands', 'a million cells'),
              ('Few or many lines', 'cards or table'), ('The square', 'common neighbours'), ('The third power', 'triangles times six')],
        titles=['On the left a graph with five dots, in the middle its table with zeros and ones, on the right five cards with neighbours',
                'A white sheet of ten metres comes down the steps of the town hall to the harbour. Beside it stands a small box with cards',
                'Two square patterns of twenty rows. On the left few dark cells, on the right nearly all cells are dark except the diagonal and a few more',
                'Two tables with five rows. On the left A, on the right A squared with 2, 2, 3, 2, 1 on the diagonal and an orange cell in row a, column d',
                'The same graph two times. On the left the way a, b, c, a in orange, on the right the way a, c, b, a',
                'Two tables of the same graph, the left one with the names from a to e, the right one from e to a',
                'Six steps from one map to the third power of its table']),
    'vi': dict(
        cards='Alice: năm tấm thẻ', grid='Oliver: một cái bảng', metres='10 m', box='1000 tấm thẻ', few='ít đường nối: thưa', many='nhiều đường nối: dày',
        one='một cây cầu: A', two='hai cây cầu: A²', rounds=['a, b, c, a', 'a, c, b, a'], order=['từ a đến e', 'từ e về a'],
        road=[('Một bản đồ', 'bảng hay thẻ'), ('Những câu hỏi', 'mỗi bên thắng một lúc'), ('Nghìn hòn đảo', 'một triệu ô'),
              ('Ít hay nhiều đường', 'thẻ hay bảng'), ('Bình phương', 'láng giềng chung'), ('Lũy thừa ba', 'sáu lần số tam giác')],
        titles=['Bên trái là đồ thị năm chấm, ở giữa là bảng các số 0 và 1, bên phải là năm tấm thẻ ghi láng giềng',
                'Tờ giấy trắng dài mười mét trải từ bậc thềm tòa thị chính xuống bến cảng. Bên cạnh là một chiếc hộp nhỏ đựng thẻ',
                'Hai bảng vuông hai mươi hàng. Bên trái có ít ô sẫm, bên phải gần như mọi ô đều sẫm, trừ đường chéo và vài ô khác',
                'Hai bảng năm hàng. Bên trái là A, bên phải là A bình phương với đường chéo 2, 2, 3, 2, 1 và một ô màu cam ở hàng a, cột d',
                'Cùng một đồ thị vẽ hai lần. Bên trái là lối a, b, c, a màu cam, bên phải là lối a, c, b, a',
                'Hai cái bảng của cùng một đồ thị, bảng bên trái ghi tên từ a đến e, bảng bên phải từ e về a',
                'Sáu bước từ một bản đồ đến lũy thừa bậc ba của bảng']),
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
    s = Sheet(700, 380)
    s.rect(0, 322, 700, 58, '#cfe0ea')
    s.poly([(0, 135), (150, 135), (150, 164), (190, 164), (190, 193), (230, 193), (230, 222), (270, 222), (270, 250), (560, 250), (560, 322), (0, 322)], '#d8d2c4', GREY, 1.5)
    top, low = [(60, 127), (150, 127), (270, 208), (430, 242)], [(20, 175), (120, 175), (240, 262), (400, 300)]
    s.poly([*top, *low[::-1]], '#fff', INK, 1.8)
    for q in range(1, 6):
        s.curve([(a + (c - a) * q / 6, b + (d - b) * q / 6) for (a, b), (c, d) in zip(top, low, strict=True)], '#b9b4a8', 1)
    for (a, b), (c, d), (e, f), (g, h) in zip(top, top[1:], low, low[1:], strict=False):
        n = round(hypot(c - a, d - b) / 13)
        for i in range(n):
            s.line(a + (c - a) * i / n, b + (d - b) * i / n, e + (g - e) * i / n, f + (h - f) * i / n, '#b9b4a8', 1)
    s.text(290, 190, t['metres'], bold=True)
    s.add(kit.person('oliver', 90, 137, .9, 1, 40))
    s.add(kit.person('alice', 480, 300, 1.0, -1, 30))
    s.rect(512, 274, 40, 24, '#c9a26b', INK, 1.5, r=2)
    s.rect(509, 268, 46, 8, '#b98e55', INK, 1.5, r=2)
    s.text(575, 236, t['box'], bold=True)
    s.add(kit.boat(640, 350, '#a87b4f', .9))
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
    grid(s, 110, 44, A, ISLES, lambda i, j: (BLUE, .28) if A[i][j] else (SAND, 1))
    s.text(203, 244, t['one'], bold=True)
    s.arrow(325, 126, 385, 126, INK, 2.5)
    grid(s, 440, 44, SQUARE, ISLES, lambda i, j: (ORANGE, .55) if (i, j) == (0, 3) else (BLUE, .28) if i == j else (SAND, 1))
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
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((both_ways, large, crowd, square, rounds, order, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
