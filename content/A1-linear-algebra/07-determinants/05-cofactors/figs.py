"""The eight pictures of A1 7.5, drawn from the tower and the castle of size 4."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CASTLE, TOWER, minor, parts

STRAW, GREEN, RED = '#e3bd62', '#4f8a3c', '#b8442f'
TEXT = {
    'en': dict(east='east', north='north', up='up', edges=['first edge', 'second edge', 'third edge'], sack='1 sack', ask='How many sacks?', lake='the lake', whole='42', sum='together', forgot='without the signs', right='with the signs',
               row='row', col='column', white='white: plus', black='black: minus', size='size', number='single numbers', zero='× 0', old='the old tower', volume='volume',
               road=[('Choose a line', 'with many zeros'), ('Cross out', 'its row and column'), ('Minor', 'measure what is left'), ('Chessboard', 'gives the sign'), ('Add up', 'every line agrees')],
               titles=['A tower that leans, with the edges (2, 0, 1), (3, 4, 0) and (1, 2, 5), and a sack that holds one cubic metre',
                       'Three copies of the matrix. In each, row 1 and one column are crossed out, and the minors are 20, 15 and 2',
                       'The tower with volume 42 is a tower with volume 40 and a tower with volume 2', 'A chessboard of plus and minus, 5 by 5, with a path from the first corner to row 4 and column 3',
                       'Expansion along column 1. Without signs 40 - 6 - 4 = 30, with signs 40 + 6 - 4 = 42', 'A matrix of size 4. The last column has three zeros and a 3. The remaining 3 by 3 block is the tower',
                       'A tree with 1, 4, 12 and 24 branches', 'Five steps: choose a line, cross out, minor, chessboard, add up']),
    'vi': dict(east='đông', north='bắc', up='cao', edges=['cạnh thứ nhất', 'cạnh thứ hai', 'cạnh thứ ba'], sack='1 bao', ask='Mấy bao lông vũ?', lake='mặt hồ', whole='42', sum='gộp lại', forgot='khi quên dấu', right='khi đủ dấu',
               row='hàng', col='cột', white='trắng: cộng', black='đen: trừ', size='cỡ', number='số đứng riêng', zero='× 0', old='tòa tháp lúc nãy', volume='thể tích',
               road=[('Chọn một hàng', 'hoặc cột, nhiều số 0'), ('Gạch bỏ', 'hàng và cột của số'), ('Định thức con', 'đo phần còn lại'), ('Bàn cờ', 'cho biết dấu'), ('Cộng lại', 'lối nào cũng ra một số')],
               titles=['Cái tháp nghiêng có ba cạnh (2, 0, 1), (3, 4, 0) và (1, 2, 5), và một bao chứa một mét khối',
                       'Ba bản của ma trận. Mỗi bản gạch bỏ hàng 1 và một cột, các định thức con là 20, 15 và 2',
                       'Tháp có thể tích 42 bằng tháp có thể tích 40 gộp với tháp có thể tích 2', 'Bàn cờ dấu cộng và dấu trừ, 5 nhân 5, có đường đi từ góc đầu tiên đến hàng 4, cột 3',
                       'Khai triển theo cột 1. Quên dấu thì 40 - 6 - 4 = 30, đủ dấu thì 40 + 6 - 4 = 42', 'Ma trận cỡ 4. Cột cuối có ba số 0 và số 3. Khối 3 nhân 3 còn lại là tòa tháp',
                       'Một cái cây có 1, 4, 12 và 24 nhánh', 'Năm bước: chọn một hàng hoặc cột, gạch bỏ, định thức con, bàn cờ, cộng lại']),
}


def space(x0, y0, k):
    """East goes to the right, north goes back, up goes up."""
    return lambda x, y, z: (x0 + k * (x + .35 * y), y0 - k * (z + .3 * y))


def body(s, at, rows, width=3.5):
    u, v, w = rows

    def p(i, j, k):
        return at(*[i * a + j * b + k * c for a, b, c in zip(u, v, w, strict=True)])
    for face in (((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)), ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), ((0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)),
                 ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)), ((0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)), ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1))):
        s.poly([p(*c) for c in face], STRAW, INK, 1.2, .22)
    for corner, colour in (((1, 0, 0), BLUE), ((0, 1, 0), ORANGE), ((0, 0, 1), GREEN)):
        s.arrow(*p(0, 0, 0), *p(*corner), colour, width, head=12)


def tower(t, num):
    s = Sheet(700, 350)
    s.path('M150 318 q14 -8 28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0', 'none', BLUE, 2)
    s.text(262, 340, t['lake'], size=15, colour=BLUE)
    body(s, space(50, 306, 34), TOWER, 4)
    s.text(395, 36, t['ask'], bold=True, size=19, at='start')
    for i, (row, colour, word) in enumerate(zip(TOWER, (BLUE, ORANGE, GREEN), t['edges'], strict=True)):
        s.rect(395, 64 + 28 * i, 16, 5, colour)
        s.text(419, 71 + 28 * i, word, at='start', size=16)
        s.text(560, 71 + 28 * i, f'({row[0]}, {row[1]}, {row[2]})', at='start', size=16)
    at = space(400, 270, 38)
    for p, word, where in (((1, 0, 0), t['east'], 'start'), ((0, 1.6, 0), t['north'], 'start'), ((0, 0, 1), t['up'], 'middle')):
        px, py = at(*p)
        s.arrow(400, 270, px, py, INK, 2, head=9)
        s.text(px + (0 if where == 'middle' else 5), py + (-6 if where == 'middle' else 4), word, at=where, size=14)
    s.path('M520 290 q-16 -40 8 -78 q22 -10 44 0 q24 38 8 78 q-30 8 -60 0 z', '#ffffff', INK, 2)
    s.line(528, 212, 572, 212, INK, 3)
    for x, y in ((512, 200), (594, 206), (612, 262)):
        s.path(f'M{x} {y} q8 -14 20 -12 q-2 12 -20 12 z', '#ffffff', GREY, 1.5)
    s.text(550, 258, t['sack'], size=15)
    s.add(kit.person('oliver', 655, 300, .9, -1))
    return s


def cross(s, x, y, n, i, j, w, h):
    """Two red lines through row i and column j. They stop at the chosen number, so that it can be read."""
    cx, cy, right, foot = x + j * (w + 5) + w / 2, y + i * (h + 5) + h / 2, x + n * (w + 5) - 5, y + n * (h + 5) - 5
    for a, b in ((x, cx - w / 2), (cx + w / 2, right)):
        if b - a > 6:
            s.line(a, cy, b, cy, RED, 2)
    for a, b in ((y, cy - h / 2), (cy + h / 2, foot)):
        if b - a > 6:
            s.line(cx, a, cx, b, RED, 2)


def crossed(s, x, y, m, i, j, w=42, h=36):
    """A matrix with row i and column j crossed out."""
    n = len(m)
    s.matrix(x, y, [[str(c).replace('-', '−') for c in r] for r in m], w, h,
             lambda a, b: (ORANGE, .4) if (a, b) == (i, j) else (BLUE, .2) if a != i and b != j else ('#ffffff', 0))
    cross(s, x, y, n, i, j, w, h)


def first_row(t, num):
    s = Sheet(700, 230)
    for j in range(3):
        x = 40 + j * 232
        crossed(s, x, 24, TOWER, 0, j)
        m = minor(TOWER, 0, j)
        s.text(x + 68, 170, f'M₁{"₁₂₃"[j]} = {m}', bold=True, size=17)
        s.text(x + 68, 196, f'{"+−+"[j]} {TOWER[0][j]} × {m}', size=17)
    s.text(350, 224, '40 − 0 + 2 = 42', bold=True, size=17)
    return s


def split(t, num):
    s = Sheet(700, 290)
    for x0, rows, v, word in ((10, TOWER, 42, '(2, 0, 1)'), (270, [[2, 0, 0], *TOWER[1:]], 40, '(2, 0, 0)'), (525, [[0, 0, 1], *TOWER[1:]], 2, '(0, 0, 1)')):
        body(s, space(x0, 238, 25), rows, 3.5)
        s.text(x0 + 88, 282, f"{t['volume']} {v}", bold=True)
        s.rect(x0 + 40, 258 - 7, 14, 5, BLUE)
        s.text(x0 + 60, 258, word, at='start', size=14)
    s.text(238, 150, '=', bold=True, size=26)
    s.text(490, 150, '+', bold=True, size=26)
    return s


def board(t, num):
    s, w = Sheet(700, 330), 52
    x0, y0 = 90, 44
    for i in range(5):
        s.text(x0 - 16, y0 + (i + .5) * w + 6, str(i + 1), size=16)
        s.text(x0 + (i + .5) * w, y0 - 12, str(i + 1), size=16)
        for j in range(5):
            white = (i + j) % 2 == 0
            s.rect(x0 + j * w, y0 + i * w, w, w, '#ffffff' if white else '#4a4a55', INK, 1.5)
            s.text(x0 + (j + .5) * w, y0 + (i + .5) * w + 9, '+' if white else '−', INK if white else '#ffffff', size=26, bold=True)
    s.text(x0 - 40, y0 + 2.5 * w, t['row'], size=15, at='middle', colour=GREY)
    s.text(x0 + 2.5 * w, 14, t['col'], size=15, colour=GREY)

    def mid(i, j):
        return x0 + (j + .5) * w, y0 + (i + .5) * w
    steps = [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2)]
    for n, (a, b) in enumerate(zip(steps, steps[1:], strict=False)):
        (x1, y1), (x2, y2) = mid(*a), mid(*b)
        dx, dy = (x2 - x1) / w, (y2 - y1) / w
        side = -18 if dy else 0
        up = 18 if dx else 0
        s.arrow(x1 + 13 * dx + side, y1 + 13 * dy + up, x2 - 13 * dx + side, y2 - 13 * dy + up, ORANGE, 3.5, head=10)
        s.text(445 + n * 44, 178, '−+'[n % 2], bold=True, size=26)
        s.text(445 + n * 44, 146, str(n + 1), size=15, colour=GREY)
    s.text(400, 178, '+', bold=True, size=26)
    s.text(400, 60, 'C₄₃', at='start', bold=True, size=19)
    s.text(400, 92, '4 + 3 − 2 = 5', at='start', size=17)
    s.text(400, 218, '(−1)⁴⁺³ = −1', at='start', size=17)
    for y, fill, word in ((250, '#ffffff', t['white']), (282, '#4a4a55', t['black'])):
        s.rect(400, y, 20, 20, fill, INK, 1.5)
        s.text(430, y + 16, word, at='start')
    return s


def column(t, num):
    s, x0, k = Sheet(700, 270), 190, 9.5
    for y0, signs, word in ((26, False, t['forgot']), (140, True, t['right'])):
        s.text(x0 - 14, y0 + 30, word, at='end', bold=True)
        at = 0
        for n, v in enumerate(parts(TOWER, col=0, signs=signs)):
            y = y0 + n * 24
            a, b = sorted((at, at + v))
            s.rect(x0 + a * k, y, (b - a) * k, 20, BLUE if v > 0 else RED, opacity=.75)
            if v > 9:
                s.text(x0 + b * k - 10, y + 16, num(v, sign=True), '#ffffff', at='end', size=15, bold=True)
            else:
                s.text(x0 + b * k + 8, y + 16, num(v, sign=True), at='start', size=15)
            at += v
        s.line(x0 + at * k, y0 - 6, x0 + at * k, y0 + 84, INK, 2.5)
        s.text(x0 + at * k, y0 + 102, str(at), bold=True, size=19)
    s.line(x0, 14, x0, 230, GREY, 1.5)
    s.text(x0, 250, '0', size=15)
    return s


def last_column(t, num):
    s = Sheet(700, 230)
    w, h = 54, 42
    s.matrix(60, 24, [[str(c) for c in r] for r in CASTLE], w, h, lambda i, j: (BLUE, .2) if i < 3 and j < 3 else (ORANGE, .4) if (i, j) == (3, 3) else ('#ffffff', 0))
    cross(s, 60, 24, 4, 3, 3, w, h)
    for i in range(3):
        s.text(312, 24 + i * (h + 5) + h / 2 + 6, t['zero'], GREY, at='start', size=16)
    s.text(312, 165 + h / 2 + 6, '+ 3 ×', at='start', bold=True, size=18)
    s.arrow(372, 180, 424, 135, INK, 2.5, head=11)
    s.matrix(440, 60, [[str(c) for c in r] for r in TOWER], 48, 38, lambda i, j: (BLUE, .2))
    s.text(512, 40, t['old'], size=16)
    s.text(516, 218, '3 × 42 = 126', bold=True, size=18)
    s.text(620, 128, '= 42', at='start', size=18)
    return s


def tree(t, num):
    s = Sheet(700, 300)
    rows = [(1, 30), (4, 105), (12, 180), (24, 255)]
    spots = [[120 + 520 * (i + .5) / n for i in range(n)] for n, _ in rows]
    for a in range(3):
        for i, x in enumerate(spots[a + 1]):
            s.line(spots[a][i * rows[a][0] // rows[a + 1][0]], rows[a][1], x, rows[a + 1][1], GREY, 1.5)
    for a, (n, y) in enumerate(rows):
        s.text(690, y + 6, str(n), at='end', bold=True, colour=ORANGE, size=18)
        for x in spots[a]:
            r = (40, 26, 16, 8)[a]
            if a < 3:
                s.rect(x - r, y - 14, 2 * r, 28, ('#ffffff', '#dbe7f6', '#fbe3cd')[a], INK, 1.5, 4)
                s.text(x, y + 6, str(4 - a), bold=True, size=16)
            else:
                s.dot(x, y, INK, r - 2)
        s.text(8, y + 6, f"{t['size']} {4 - a}" if a < 3 else t['number'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (tower, first_row, split, board, column, last_column, tree, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
