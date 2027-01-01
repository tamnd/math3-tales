"""The pictures of D11 8.6. All patterns and numbers are the data of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CUT, OVER, TWO, F, G, floor

WOOD, DARK, SEA = '#e6c48f', '#c08a4a', '#d8ebf5'
TEXT = {
    'en': dict(row='row', hole='3 rows of 8 squares, no floor yet', two='length 2: three patterns', cloak='cloakroom', line='the middle line', yes='works', no='four squares stay open',
               rows=['rows 1 and 2', 'rows 2 and 3', 'rows 1 and 3'], full='full edge', bitten='bitten edge', left='left:', fulls=['three along', 'one across, above', 'one across, below'],
               bites=['one across', 'two along, and a third'], less=['two columns less', 'one column less'], columns='columns', along='along the corridor',
               road=[('Length two', 'three patterns'), ('A cut in the middle', '3 · 3 = 9'), ('Over the line', '9 + 2 = 11'),
                     ('Only the edge', 'full or bitten'), ('Two rules', '3, 11, 41, 153'), ('Five months', '153 mornings')],
               titles=['A corridor of three by eight squares without boards, and the three patterns of a corridor of length two',
                       'Eleven patterns of three by four squares. In two of them boards lie over the middle line',
                       'Three plans of three by four squares with two boards over the middle line. In the third four squares stay open',
                       'Three holes with a full edge. After the first boards the rest is framed',
                       'Two holes with a bitten edge. After the first boards the rest is framed',
                       'The numbers 1, 3, 11, 41, 153 above and 1, 4, 15, 56 below, joined by arrows',
                       'Six boxes: length two, a cut in the middle, over the line, only the edge, two rules, five months']),
    'vi': dict(row='hàng', hole='3 hàng, mỗi hàng 8 ô, chưa có ván', two='dài 2 ô: ba kiểu lát', cloak='phòng gửi áo', line='vạch giữa', yes='được', no='bốn ô vẫn hở',
               rows=['hàng 1 và 2', 'hàng 2 và 3', 'hàng 1 và 3'], full='mép nguyên', bitten='mép khuyết', left='còn lại:', fulls=['ba tấm dọc', 'một tấm ngang ở trên', 'một tấm ngang ở dưới'],
               bites=['một tấm ngang', 'hai tấm dọc và tấm thứ ba'], less=['bớt hai cột', 'bớt một cột'], columns='số cột', along='chiều dọc hành lang',
               road=[('Dài hai ô', 'ba kiểu lát'), ('Nhát cắt ở giữa', '3 · 3 = 9'), ('Vắt qua vạch', '9 + 2 = 11'),
                     ('Chỉ nhìn cái mép', 'nguyên hoặc khuyết'), ('Hai quy tắc', '3, 11, 41, 153'), ('Năm tháng', '153 buổi sáng')],
               titles=['Hành lang ba hàng tám cột chưa có ván, và ba kiểu lát của hành lang dài hai ô',
                       'Mười một kiểu lát ba hàng bốn cột. Ở hai kiểu, ván nằm vắt qua vạch giữa',
                       'Ba bản vẽ ba hàng bốn cột có hai tấm ván vắt qua vạch giữa. Ở bản thứ ba, bốn ô vẫn hở',
                       'Ba cái hố có mép nguyên. Sau những tấm ván đầu tiên, phần còn lại được đóng khung',
                       'Hai cái hố có mép khuyết. Sau những tấm ván đầu tiên, phần còn lại được đóng khung',
                       'Các số 1, 3, 11, 41, 153 ở trên và 1, 4, 15, 56 ở dưới, nối với nhau bằng mũi tên',
                       'Sáu khung: dài hai ô, nhát cắt ở giữa, vắt qua vạch, chỉ nhìn cái mép, hai quy tắc, năm tháng']),
}


def at(x, y, u, q):
    return x + (q[1] - 1) * u, y + (q[0] - 1) * u


def ground(s, x, y, u, cells, fill=SEA):
    for q in cells:
        s.rect(*at(x, y, u, q), u, u, fill, INK, 1)


def board(s, x, y, u, b, fill=WOOD):
    (r, c), (p, q) = b
    px, py = at(x, y, u, (r, c))
    s.rect(px + 2.5, py + 2.5, (q - c + 1) * u - 5, (p - r + 1) * u - 5, fill, INK, 2, r=3)


def frame(s, x, y, u, cells, colour=ORANGE, width=5):
    for r, c in cells:
        px, py = at(x, y, u, (r, c))
        for a, b, line in ((-1, 0, (px, py, px + u, py)), (1, 0, (px, py + u, px + u, py + u)), (0, -1, (px, py, px, py + u)), (0, 1, (px + u, py, px + u, py + u))):
            if (r + a, c + b) not in cells:
                s.line(*line, colour, width)


def hole(s, x, y, u, n, gone, boards, forced=()):
    """A hole of n columns, some squares covered before, the first boards, and a frame round the rest."""
    cells = [q for q in floor(3, n) if q not in gone]
    ground(s, x, y, u, gone, '#f3e3c3')
    ground(s, x, y, u, cells)
    for b in boards:
        board(s, x, y, u, b, DARK if b in forced else WOOD)
    rest = [q for q in cells if not any(q in b for b in boards)]
    for r in range(1, 4):  # the corridor goes on to the right
        s.line(x + n * u + 6, y + (r - .5) * u, x + n * u + 20, y + (r - .5) * u, GREY, 2, '3 4')
    frame(s, x, y, u, rest)


def draw(lang, t, num):
    titles = iter(t['titles'])
    # 1: the corridor, and the three patterns of length two
    s, u = Sheet(700, 372), 50
    ground(s, 120, 40, u, floor(3, 8))
    for r in range(1, 4):
        s.text(108, 40 + (r - .5) * u + 5, r, at='end', size=15)
    s.text(84, 40 + 1.5 * u + 5, t['row'], at='end', size=15)
    s.text(120 + 4 * u, 26, t['hole'], size=16, bold=True)
    s.arrow(530, 40 + 1.5 * u, 566, 40 + 1.5 * u, INK, 3)
    s.text(572, 40 + 1.5 * u + 5, t['cloak'], at='start', size=15)
    s.text(350, 228, t['two'], size=16, bold=True)
    for k, p in enumerate(TWO):
        x = 170 + 140 * k
        for b in p:
            board(s, x, 242, 40, b)
    s.save('01', lang, next(titles))

    # 2: all eleven
    s, u = Sheet(700, 384), 33
    for k, p in enumerate(CUT + OVER):
        x, y = 30 + 170 * (k % 4), 30 + 116 * (k // 4)
        for b in p:
            board(s, x, y, u, b)
        s.line(x + 2 * u, y - 9, x + 2 * u, y + 3 * u + 9, BLUE, 3, '6 4')
        if p in OVER:
            s.rect(x - 9, y - 10, 4 * u + 18, 3 * u + 20, 'none', ORANGE, 5, r=6)
    s.text(30 + 510, 30 + 232 + 1.5 * u + 5, '9 + 2 = 11', at='start', size=20, bold=True)
    s.save('02', lang, next(titles))

    # 3: two boards over the line
    s, u = Sheet(700, 250), 46
    for k, (rows, fill) in enumerate((((1, 2), ((3, 1), (1, 1))), ((2, 3), ((1, 1), (2, 1))), ((1, 3), None))):
        x, y = 24 + 234 * k, 54
        ground(s, x, y, u, floor(3, 4))
        for r in rows:
            board(s, x, y, u, ((r, 2), (r, 3)), DARK)
        if fill:
            lone, top = fill
            for b in ((lone, (lone[0], 2)), ((lone[0], 3), (lone[0], 4)), (top, (top[0] + 1, 1)), ((top[0], 4), (top[0] + 1, 4))):
                board(s, x, y, u, b)
        else:
            board(s, x, y, u, ((2, 1), (2, 2)))
            board(s, x, y, u, ((2, 3), (2, 4)))
            for q in ((1, 1), (3, 1), (1, 4), (3, 4)):
                px, py = at(x, y, u, q)
                s.rect(px + 1, py + 1, u - 2, u - 2, SEA, ORANGE, 4)
        s.line(x + 2 * u, y - 8, x + 2 * u, y + 3 * u + 8, BLUE, 3, '6 4')
        s.text(x + 2 * u, 36, t['rows'][k], size=16, bold=True)
        s.text(x + 2 * u, y + 3 * u + 32, t['yes'] if fill else t['no'], size=16)
    s.save('03', lang, next(titles))

    # 4: full edge
    s, u = Sheet(700, 306), 42
    opening = (([((r, 1), (r, 2)) for r in (1, 2, 3)], 0), ([((1, 1), (2, 1)), ((3, 1), (3, 2))], 1), ([((2, 1), (3, 1)), ((1, 1), (1, 2))], 1))
    for k, (boards, kind) in enumerate(opening):
        x, y = 22 + 234 * k, 46
        hole(s, x, y, u, 4, [], boards)
        s.text(x + 2 * u, 30, t['fulls'][k], size=16, bold=True)
        s.text(x + 2 * u, y + 3 * u + 30, t['left'], size=15)
        s.text(x + 2 * u, y + 3 * u + 52, t['bitten'] if kind else t['full'], size=16, bold=True)
        s.text(x + 2 * u, y + 3 * u + 74, t['less'][kind], size=15)
    s.text(340, 290, t['along'], at='end', size=15)
    s.arrow(352, 285, 452, 285, INK, 3)
    s.save('04', lang, next(titles))

    # 5: bitten edge
    s, u = Sheet(700, 314), 46
    forced = ((1, 2), (1, 3))
    for k, (boards, kind) in enumerate((([((2, 1), (3, 1))], 1), ([((2, 1), (2, 2)), ((3, 1), (3, 2)), forced], 0))):
        x, y = 76 + 320 * k, 46
        hole(s, x, y, u, 5, [(1, 1)], boards, (forced,))
        s.text(x + 2.5 * u, 30, t['bites'][k], size=16, bold=True)
        s.text(x + 2.5 * u, y + 3 * u + 30, t['left'], size=15)
        s.text(x + 2.5 * u, y + 3 * u + 52, t['full'] if kind else t['bitten'], size=16, bold=True)
        s.text(x + 2.5 * u, y + 3 * u + 74, t['less'][kind], size=15)
    s.text(340, 300, t['along'], at='end', size=15)
    s.arrow(352, 295, 452, 295, INK, 3)
    s.save('05', lang, next(titles))

    # 6: the numbers as a road
    s, step = Sheet(700, 290), 65
    place = {(0, n): (140 + step * n, 84) for n in range(0, 9, 2)} | {(1, n): (140 + step * n, 206) for n in range(1, 8, 2)}

    def go(p, q, colour, words=None):
        (a, b), (c, d) = place[p], place[q]
        length = ((c - a) ** 2 + (d - b) ** 2) ** .5
        e, f = (c - a) / length, (d - b) / length
        s.arrow(a + 30 * e, b + 30 * f, c - 32 * e, d - 32 * f, colour, 3)
        if words:
            s.text((a + c) / 2 + 13, (b + d) / 2 + 14, words, colour, size=17, bold=True)
    for n in range(2, 9, 2):
        go((0, n - 2), (0, n), INK)
        go((1, n - 1), (0, n), ORANGE, '2')
    for n in range(1, 8, 2):
        go((0, n - 1), (1, n), INK)
        if n > 1:
            go((1, n - 2), (1, n), INK)
    for (kind, n), (x, y) in place.items():
        s.add(f'<circle cx="{x}" cy="{y}" r="27" fill="{"#fff" if kind else WOOD}" stroke="{INK}" stroke-width="2"/>')
        s.text(x, y + 7, (F, G)[kind][n], size=20, bold=True)
    for n in range(9):
        s.text(140 + step * n, 272, n, size=15)
    s.line(110, 250, 690, 250, GREY, 1.5)
    s.text(104, 272, t['columns'], at='end', size=15)
    s.text(104, 89, t['full'], at='end', size=15)
    s.text(104, 211, t['bitten'], at='end', size=15)
    s.save('06', lang, next(titles))

    # 7: the road
    s = Sheet(700, 214)
    s.road(t['road'], w=212)
    s.save('07', lang, next(titles))


both(draw, TEXT)
