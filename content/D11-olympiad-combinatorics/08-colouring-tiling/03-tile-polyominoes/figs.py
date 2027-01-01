"""The pictures of D11 8.3. Pieces, open squares, counts and hooks are the data of sums.py."""
from sheet import BLUE, INK, ORANGE, Sheet, both
from sums import FIVE, SMALL, TRIES, black, floor, hooks, left_open

WOOD, DARK, SEA, BRASS, HOOKS = '#e6c48f', '#98a2ae', '#d8ebf5', '#f0b429', ('#e6c48f', '#f3e3c3')
TEXT = {
    'en': dict(row='row', column='column', nine='nine pieces', turn='a piece may be turned', left='the ninth piece', open='still open', black='black', white='white',
               middle=['middle white: 3 black', 'middle black: 1 black'], tries=['first try', 'second try', 'third try'],
               opened=['2 black, 2 white', '0 black, 4 white', '4 black, 0 white'], four='4 by 4', eight='8 by 8', sum='3 + 1 + 3 + 1 = 8',
               names=dict(bar='bar', square='square', T='T', L='L', S='S'), two='2 and 2', three='3 and 1', first='the first hook', done='21 hooks and the tile',
               road=[('Nine pieces', '9 · 4 = 36 squares'), ('Each try', '8 pieces, 4 open squares'), ('Ask one piece', '3 black squares or 1'),
                     ('Nine odd numbers', 'never give 18'), ('The small floor', '3 + 1 + 3 + 1 = 8'), ('Hooks of three', 'the tile lies anywhere')],
               titles=['A bare balcony of six by six squares over the sea, and nine pieces in the shape of a T beside it',
                       'Eight T pieces on the balcony. Four single squares are open, and the ninth piece stands beside it',
                       'Four small chessboards. On each of them a T in another position is framed',
                       'Three chessboard plans. Only the four open squares of each try are marked',
                       'A chessboard of four by four squares with four framed T pieces, and one of eight by eight squares with sixteen of them',
                       'Five small chessboards with the bar, the square, the L, the S and the T',
                       'Left a floor in four quarters with one hook in the middle and a tile in the corner. Right the same floor full of hooks',
                       'Six boxes: nine pieces, each try, ask one piece, nine odd numbers, the small floor, hooks']),
    'vi': dict(row='hàng', column='cột', nine='chín miếng', turn='có thể xoay miếng gỗ', left='miếng thứ chín', open='vẫn còn hở', black='đen', white='trắng',
               middle=['ô giữa trắng: 3 ô đen', 'ô giữa đen: 1 ô đen'], tries=['lần thứ nhất', 'lần thứ hai', 'lần thứ ba'],
               opened=['2 đen, 2 trắng', '0 đen, 4 trắng', '4 đen, 0 trắng'], four='4 hàng 4 cột', eight='8 hàng 8 cột', sum='3 + 1 + 3 + 1 = 8',
               names=dict(bar='thanh thẳng', square='hình vuông', T='chữ T', L='chữ L', S='chữ S'), two='2 và 2', three='3 và 1', first='miếng đầu tiên', done='21 miếng và viên gạch',
               road=[('Chín miếng gỗ', '9 · 4 = 36 ô'), ('Lần thử nào cũng', '8 miếng, 4 ô hở'), ('Hỏi một miếng', '3 ô đen hoặc 1'),
                     ('Chín số lẻ', 'không bao giờ bằng 18'), ('Mặt sàn nhỏ', '3 + 1 + 3 + 1 = 8'), ('Miếng hình móc', 'gạch nằm đâu cũng được')],
               titles=['Ban công trống sáu hàng sáu cột trên mặt biển, bên cạnh là chín miếng gỗ hình chữ T',
                       'Tám miếng chữ T trên ban công. Bốn ô lẻ loi còn hở, miếng thứ chín đứng bên cạnh',
                       'Bốn bàn cờ nhỏ. Trên mỗi bàn có một chữ T nằm theo một hướng khác được đóng khung',
                       'Ba bản vẽ bàn cờ. Chỉ bốn ô hở của mỗi lần thử được đánh dấu',
                       'Bàn cờ bốn hàng bốn cột với bốn miếng chữ T đóng khung, và bàn cờ tám hàng tám cột với mười sáu miếng',
                       'Năm bàn cờ nhỏ với thanh thẳng, hình vuông, chữ L, chữ S và chữ T',
                       'Bên trái là mặt sàn chia bốn phần, một miếng hình móc ở giữa và viên gạch trong góc. Bên phải là mặt sàn ấy đã kín',
                       'Sáu khung: chín miếng gỗ, lần thử nào cũng, hỏi một miếng, chín số lẻ, mặt sàn nhỏ, miếng hình móc']),
}


def at(x, y, u, s):
    return x + (s[1] - 1) * u, y + (s[0] - 1) * u


def ground(s, x, y, u, cells, fill='#fff', painted=False):
    for q in cells:
        s.rect(*at(x, y, u, q), u, u, DARK if painted and black([q]) else fill, INK, 1)


def piece(s, x, y, u, cells, fill=WOOD, width=1.5, inset=3):
    """One piece of wood: first all squares with a thick line, then once more without it, so only the outline stays."""
    blocks = [(r, c, r, c) for r, c in cells] + [(r, c, r + a, c + b) for r, c in cells for a, b in ((0, 1), (1, 0), (1, 1))
                                               if {(r, c), (r + a, c + b), (r, c + b), (r + a, c)} <= set(cells)]
    for stroke in (INK, None):
        for r, c, p, q in blocks:
            px, py = at(x, y, u, (r, c))
            s.rect(px + inset, py + inset, (q - c + 1) * u - 2 * inset, (p - r + 1) * u - 2 * inset, fill, stroke, 2 * width)


def outline(s, x, y, u, cells, colour=ORANGE, width=5):
    for r, c in cells:
        px, py = at(x, y, u, (r, c))
        for a, b, line in ((-1, 0, (px, py, px + u, py)), (1, 0, (px, py + u, px + u, py + u)), (0, -1, (px, py, px, py + u)), (0, 1, (px + u, py, px + u, py + u))):
            if (r + a, c + b) not in cells:
                s.line(*line, colour, width)


def tile(s, x, y, u, q):
    px, py = at(x, y, u, q)
    s.rect(px + 2, py + 2, u - 4, u - 4, BRASS, INK, 2)
    for a, b in ((.2, .2), (.8, .2), (.2, .8), (.8, .8)):
        s.dot(px + a * u, py + b * u, INK, 1.6)


def wet(s, x, y, u, q):
    px, py = at(x, y, u, q)
    s.rect(px, py, u, u, SEA, ORANGE, 3)
    for k in (.36, .64):
        s.path(f'M{px + .18 * u:.1f} {py + k * u:.1f}q{.11 * u:.1f} {-.16 * u:.1f} {.21 * u:.1f} 0t{.21 * u:.1f} 0t{.21 * u:.1f} 0', stroke=BLUE, width=2)


def numbers(s, t, x, y, u, n=6):
    for k in range(1, n + 1):
        s.text(x + (k - .5) * u, y - 7, k, size=14)
        s.text(x - 9, y + (k - .5) * u + 5, k, at='end', size=14)
    s.text(x + n * u / 2, y - 25, t['column'], size=15)
    s.text(x - 26, y + n * u / 2 + 5, t['row'], at='end', size=15)


def draw(lang, t, num):
    titles = iter(t['titles'])
    u, x, y = 48, 90, 46
    plain = floor(6, 6)
    # 1: the balcony and the nine pieces
    s = Sheet(700, 350)
    numbers(s, t, x, y, u)
    ground(s, x, y, u, plain, SEA)
    forms = [((1, 1), (1, 2), (1, 3), (2, 2)), ((1, 2), (2, 1), (2, 2), (2, 3)), ((1, 1), (2, 1), (3, 1), (2, 2)), ((1, 2), (2, 2), (3, 2), (2, 1))]
    v = 26
    for k in range(9):
        piece(s, 424 + 90 * (k % 3), 44 + 88 * (k // 3), v, forms[k % 4], inset=1)
    s.text(549, 318, t['nine'], size=17, bold=True)
    s.text(549, 340, t['turn'], size=15)
    s.save('01', lang, next(titles))

    # 2: the first try
    s = Sheet(700, 350)
    numbers(s, t, x, y, u)
    ground(s, x, y, u, plain)
    for b in TRIES[0]:
        piece(s, x, y, u, b)
    opened = left_open(TRIES[0], plain)
    for q in opened:
        wet(s, x, y, u, q)
    piece(s, 488, 72, 40, forms[2])
    s.text(528, 224, t['left'], size=16)
    wet(s, 456, 264, 40, (1, 1))
    s.text(508, 290, t['open'], at='start', size=16)
    s.save('02', lang, next(titles))

    # 3: four positions on the chessboard
    s, v = Sheet(700, 246), 38
    shown = [((1, 3), (2, 3), (2, 4), (3, 3)), ((2, 1), (2, 2), (2, 3), (3, 2)), ((1, 3), (2, 2), (2, 3), (3, 3)), ((2, 3), (3, 2), (3, 3), (3, 4))]
    shown = sorted(shown, key=lambda b: -black(b))
    for k, b in enumerate(shown):
        px = 14 + 174 * k
        ground(s, px, 14, v, floor(4, 4), painted=True)
        outline(s, px, 14, v, b)
        for q in b:
            cx, cy = at(px, 14, v, q)
            if black([q]):
                s.dot(cx + v / 2, cy + v / 2, INK, 5)
        s.text(px + 2 * v, 192, black(b), size=20, bold=True)
    half = [sum(black(b) == w for b in shown) for w in (3, 1)]
    for k, line in enumerate(t['middle']):
        start, wide = 14 + 174 * sum(half[:k]), 174 * half[k] - 22
        s.size(start, 208, start + wide, 208)
        s.text(start + wide / 2, 234, line, size=16)
    s.save('03', lang, next(titles))

    # 4: the open squares
    s, v = Sheet(700, 268), 32
    for k, boards in enumerate(TRIES):
        px = 30 + 224 * k
        ground(s, px, 12, v, plain, painted=True)
        for q in left_open(boards, plain):
            cx, cy = at(px, 12, v, q)
            s.rect(cx, cy, v, v, 'none', ORANGE, 5)
            if black([q]):
                s.dot(cx + v / 2, cy + v / 2, INK, 5)
        s.text(px + 3 * v, 232, t['tries'][k], size=16)
        s.text(px + 3 * v, 256, t['opened'][k], size=16, bold=True)
    s.save('04', lang, next(titles))

    # 5: the small floor and four copies
    s, v, w = Sheet(700, 366), 60, 38
    ground(s, 60, 46, v, floor(4, 4), painted=True)
    for b in SMALL:
        r, c = next(q for q in b if sum(abs(q[0] - p[0]) + abs(q[1] - p[1]) == 1 for p in b) == 3)
        outline(s, 60, 46, v, b)
        cx, cy = at(60, 46, v, (r, c))
        s.text(cx + v / 2, cy + v / 2 + 8, black(b), size=24, bold=True)
    s.text(60 + 2 * v, 32, t['four'], size=17, bold=True)
    s.text(60 + 2 * v, 318, t['sum'], size=17)
    ground(s, 372, 46, w, floor(8, 8), painted=True)
    for a in (0, 4):
        for c in (0, 4):
            for b in SMALL:
                outline(s, 372 + c * w, 46 + a * w, w, b, width=4)
    s.text(372 + 4 * w, 32, t['eight'], size=17, bold=True)
    s.save('05', lang, next(titles))

    # 6: the five shapes
    s, v = Sheet(700, 220), 31
    places = {'bar': (2, 1), 'square': (2, 2), 'L': (1, 2), 'S': (2, 1), 'T': (2, 1)}
    for k, (name, (r, c)) in enumerate(places.items()):
        px = 8 + 140 * k
        ground(s, px, 12, v, floor(4, 4), painted=True)
        b = [(r + a, c + d) for a, d in FIVE[name]]
        outline(s, px, 12, v, b)
        two = black(b)
        s.text(px + 2 * v, 166, t['names'][name], size=16)
        s.text(px + 2 * v, 194, t['two'] if two == 2 else t['three'], size=18, bold=True)
    s.save('06', lang, next(titles))

    # 7: hooks
    s, v, hole = Sheet(700, 360), 38, (1, 1)
    laid = hooks(8, hole)
    for px in (24, 372):
        ground(s, px, 14, v, floor(8, 8))
        tile(s, px, 14, v, hole)
    piece(s, 24, 14, v, laid[0], inset=2)
    for k in (0, 4):
        s.line(24 + k * v, 14, 24 + k * v, 14 + 8 * v, BLUE, 4)
        s.line(24, 14 + k * v, 24 + 8 * v, 14 + k * v, BLUE, 4)
    s.line(24 + 8 * v, 14, 24 + 8 * v, 14 + 8 * v, BLUE, 4)
    s.line(24, 14 + 8 * v, 24 + 8 * v, 14 + 8 * v, BLUE, 4)
    piece(s, 24, 14, v, laid[0], inset=2)
    for b in laid:
        piece(s, 372, 14, v, b, WOOD if b == laid[0] else HOOKS[1], inset=2)
    s.text(24 + 4 * v, 344, t['first'], size=17, bold=True)
    s.text(372 + 4 * v, 344, t['done'], size=17, bold=True)
    s.save('07', lang, next(titles))

    # 8: the road
    s = Sheet(700, 214)
    s.road(t['road'], w=212)
    s.save('08', lang, next(titles))


both(draw, TEXT)
