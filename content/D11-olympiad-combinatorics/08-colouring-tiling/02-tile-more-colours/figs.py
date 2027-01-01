"""The pictures of D11 8.2. Coverings, counts and marks are the data of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BACK, COVERING, FOUND, PLACES, SLASH, SQUARES, TRIES, floor, left_open, turned, word

WOOD, SEA, BRASS = '#e6c48f', '#d8ebf5', '#f0b429'
SHADES = {1: '#ffffff', 2: '#b9d3ea', 3: '#9aa4b0', 4: '#e7d9c0'}
TEXT = {
    'en': dict(row='row', column='column', along='along a row', across='along a column', boards='21 boards', tile='the small tile',
               left='one board is left over', open='still open', each='each board: 1, 2, 3', lefts='from the left: 22', rights='from the right: 22', cross='both: 4 places',
               strip='a strip of 4 rows', strip2='a strip of 4 columns', corner='the corner: 1, 2, 2, 3', counts=['1: 9 squares', '2: 10 squares', '3: 9 squares', '4: 8 squares'],
               turns=['Figure 2', 'one quarter', 'two quarters', 'three quarters'],
               road=[('One floor', 'tile in row 6, column 3'), ('The corner', '20 boards and a hook'), ('Black and white', 'two answers, no help'),
                     ('Count to three', 'the tile is a "two": 22'), ('From the other side', 'both allow 4 places'), ('Boards of any length', 'as many colours')],
               titles=['A bare floor of eight by eight squares with a board of three along a row, one along a column and a small brass tile beside it',
                       'A floor covered with twenty-one boards of three and the small tile in row six and column three',
                       'The tile lies in the upper left corner. Three squares in the lower right corner are open and form a hook',
                       'The floor with the numbers one, two, three in turn. Two boards are drawn as frames',
                       'Two plans with strokes. On the left they rise to the right, on the right they fall to the right',
                       'The two plans on top of each other. Four squares have a cross',
                       'Four small floors, each one turned by a quarter. The tile comes to four places',
                       'A floor of six by six with the numbers one to four. Two strips and a corner are framed',
                       'Six boxes: one floor, the corner, black and white, count to three, the other side, any length']),
    'vi': dict(row='hàng', column='cột', along='dọc theo hàng', across='dọc theo cột', boards='21 tấm ván', tile='viên gạch nhỏ',
               left='còn thừa một tấm', open='vẫn còn hở', each='tấm nào cũng: 1, 2, 3', lefts='từ bên trái: 22 ô', rights='từ bên phải: 22 ô', cross='cả hai: 4 chỗ',
               strip='dải 4 hàng', strip2='dải 4 cột', corner='góc còn lại: 1, 2, 2, 3', counts=['số 1: 9 ô', 'số 2: 10 ô', 'số 3: 9 ô', 'số 4: 8 ô'],
               turns=['Hình 2', 'xoay một lần', 'xoay hai lần', 'xoay ba lần'],
               road=[('Một mặt sàn', 'gạch ở hàng 6, cột 3'), ('Trong góc', '20 tấm và một cái móc'), ('Đen và trắng', 'hai câu trả lời, không cấm'),
                     ('Đếm đến ba', 'gạch ở một ô "hai": 22 ô'), ('Từ phía bên kia', 'cả hai cho phép 4 chỗ'), ('Ván dài bao nhiêu', 'dùng bấy nhiêu màu')],
               titles=['Mặt sàn trống tám hàng tám cột với một tấm ván ba ô dọc theo hàng, một tấm dọc theo cột và một viên gạch nhỏ bên cạnh',
                       'Mặt sàn lát kín bằng hai mươi mốt tấm ván ba ô và viên gạch ở hàng sáu, cột ba',
                       'Viên gạch nằm ở góc trên bên trái. Ba ô ở góc dưới bên phải còn hở và làm thành cái móc',
                       'Mặt sàn ghi lần lượt các số một, hai, ba. Hai tấm ván được vẽ thành khung',
                       'Hai bản vẽ có nét gạch. Bên trái nét đi lên về bên phải, bên phải nét đi xuống về bên phải',
                       'Hai bản vẽ chồng lên nhau. Bốn ô có dấu chéo',
                       'Bốn mặt sàn nhỏ, mỗi lần xoay một phần tư vòng. Viên gạch đến bốn chỗ',
                       'Mặt sàn sáu hàng sáu cột ghi các số từ một đến bốn. Hai dải và một góc được đóng khung',
                       'Sáu khung: một mặt sàn, trong góc, đen và trắng, đếm đến ba, phía bên kia, ván dài bao nhiêu']),
}


def at(x, y, u, s):
    return x + (s[1] - 1) * u, y + (s[0] - 1) * u


def ground(s, x, y, u, cells, fill='#fff'):
    for q in cells:
        s.rect(*at(x, y, u, q), u, u, fill, INK, 1)


def board(s, x, y, u, b, fill=WOOD, stroke=INK, width=1.5, inset=3, **more):
    (x1, y1), (x2, y2) = at(x, y, u, min(b)), at(x, y, u, max(b))
    s.rect(x1 + inset, y1 + inset, x2 - x1 + u - 2 * inset, y2 - y1 + u - 2 * inset, fill, stroke, width, r=3, **more)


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


def numbers(s, t, x, y, u, n=8):
    for k in range(1, n + 1):
        s.text(x + (k - .5) * u, y - 7, k, size=14)
        s.text(x - 9, y + (k - .5) * u + 5, k, at='end', size=14)
    s.text(x + n * u / 2, y - 25, t['column'], size=15)
    s.text(x - 26, y + n * u / 2 + 5, t['row'], at='end', size=15)


def words(s, x, y, u, cells, k):
    for q in cells:
        px, py = at(x, y, u, q)
        s.rect(px, py, u, u, SHADES[word(*q, k)], INK, 1)
        s.text(px + u / 2, py + u / 2 + 6, word(*q, k), size=17)


def strokes(s, x, y, u, up, down, width=3.5):
    ground(s, x, y, u, SQUARES)
    for marks, rising, colour in ((up, True, BLUE), (down, False, ORANGE)):
        for q in marks:
            px, py = at(x, y, u, q)
            a, b = .2 * u, .8 * u
            s.line(px + a, py + (b if rising else a), px + b, py + (a if rising else b), colour, width)


def draw(lang, t, num):
    titles = iter(t['titles'])
    u, x, y = 40, 90, 46
    # 1: the bare floor
    s = Sheet(700, 380)
    numbers(s, t, x, y, u)
    ground(s, x, y, u, SQUARES, SEA)
    board(s, x, y, u, [(3, 2), (3, 3), (3, 4)])
    board(s, x, y, u, [(4, 6), (5, 6), (6, 6)])
    s.line(x + 4 * u - 3, y + 2.5 * u, x + 8 * u + 14, y + 2.5 * u, GREY, 1.5)
    s.text(x + 8 * u + 20, y + 2.5 * u + 5, t['along'], at='start', size=16)
    s.line(x + 6 * u - 3, y + 4.5 * u, x + 8 * u + 14, y + 4.5 * u, GREY, 1.5)
    s.text(x + 8 * u + 20, y + 4.5 * u + 5, t['across'], at='start', size=16)
    for k in range(21):
        s.rect(566 + 5 * k, 46 + (k % 3) * 3, 5, 120, WOOD, INK, .8)
    s.line(558, 175, 680, 175, INK, 2)
    s.text(619, 198, t['boards'], size=16)
    tile(s, 599, 262, 40, (1, 1))
    s.text(619, 326, t['tile'], size=16)
    s.save('01', lang, next(titles))

    # 2: one covering
    s = Sheet(700, 380)
    numbers(s, t, x + 80, y, u)
    ground(s, x + 80, y, u, SQUARES)
    for b in COVERING:
        board(s, x + 80, y, u, b)
    tile(s, x + 80, y, u, FOUND)
    s.save('02', lang, next(titles))

    # 3: the tile in the corner
    s = Sheet(700, 380)
    numbers(s, t, x, y, u)
    ground(s, x, y, u, SQUARES)
    for b in TRIES[1, 1]:
        board(s, x, y, u, b)
    tile(s, x, y, u, (1, 1))
    for q in left_open(TRIES[1, 1], (1, 1)):
        wet(s, x, y, u, q)
    s.rect(540, 80, 40, 120, WOOD, INK, 1.5, r=3)
    s.text(560, 228, t['left'], size=16)
    s.arrow(486, y + 7.5 * u, x + 8 * u + 6, y + 7.5 * u, ORANGE)
    s.text(492, y + 7.5 * u + 5, t['open'], at='start', size=16)
    s.save('03', lang, next(titles))

    # 4: the floor counts to three
    s = Sheet(700, 380)
    numbers(s, t, x, y, u)
    words(s, x, y, u, SQUARES, 3)
    for b in ([(2, 3), (2, 4), (2, 5)], [(4, 7), (5, 7), (6, 7)], [(7, 2), (7, 3), (7, 4)]):
        board(s, x, y, u, b, 'none', ORANGE, 4, 2)
    for k, w in enumerate((1, 2, 3)):
        s.rect(470 + 44 * k, 110, 44, 44, SHADES[w], INK, 1)
        s.text(492 + 44 * k, 139, w, size=18)
    s.rect(472, 112, 128, 40, 'none', ORANGE, 4, r=3)
    s.text(536, 184, t['each'], size=16)
    for k, w in enumerate((1, 2, 3)):
        s.rect(470, 226 + 36 * k, 26, 26, SHADES[w], INK, 1)
        s.text(483, 245 + 36 * k, w, size=16)
        s.text(508, 245 + 36 * k, {1: 21, 2: 22, 3: 21}[w], at='start', size=17, bold=w == 2)
    s.save('04', lang, next(titles))

    # 5: two plans with strokes
    s, v = Sheet(700, 382), 34
    for px, up, down, name in ((66, SLASH, (), t['lefts']), (414, (), BACK, t['rights'])):
        numbers(s, t, px, 46, v)
        strokes(s, px, 46, v, up, down)
        s.text(px + 4 * v, 354, name, size=17, bold=True)
    s.save('05', lang, next(titles))

    # 6: one on the other
    s = Sheet(700, 380)
    numbers(s, t, x, y, u)
    strokes(s, x, y, u, SLASH, BACK)
    for q in PLACES:
        s.rect(*at(x, y, u, q), u, u, 'none', INK, 4)
    s.rect(476, 180, 40, 40, 'none', INK, 4)
    s.line(484, 212, 508, 188, BLUE, 3.5)
    s.line(484, 188, 508, 212, ORANGE, 3.5)
    s.text(530, 206, t['cross'], at='start', size=17, bold=True)
    s.save('06', lang, next(titles))

    # 7: the turns
    s, v = Sheet(700, 212), 20
    boards, hole = COVERING, FOUND
    for k, name in enumerate(t['turns']):
        px = 12 + 172 * k
        ground(s, px, 12, v, SQUARES)
        for b in boards:
            board(s, px, 12, v, b, width=1, inset=1.5)
        tile(s, px, 12, v, hole)
        s.text(px + 4 * v, 198, name, size=16)
        boards, hole = turned(boards), (hole[1], 9 - hole[0])
    s.save('07', lang, next(titles))

    # 8: the balcony counts to four
    s, v = Sheet(700, 334), 46
    words(s, 40, 20, v, floor(6, 6), 4)
    s.rect(42, 22, 6 * v - 4, 4 * v - 4, 'none', BLUE, 4)
    s.rect(42, 22 + 4 * v, 4 * v - 4, 2 * v - 4, 'none', BLUE, 4)
    s.rect(42 + 4 * v, 22 + 4 * v, 2 * v - 4, 2 * v - 4, 'none', ORANGE, 5)
    s.text(334, 20 + 2 * v + 5, t['strip'], at='start', size=16)
    s.text(40 + 2 * v, 317, t['strip2'], size=16)
    s.text(334, 20 + 5 * v + 5, t['corner'], at='start', size=16, bold=True)
    for k, line in enumerate(t['counts']):
        s.rect(540, 30 + 34 * k, 24, 24, SHADES[k + 1], INK, 1)
        s.text(574, 48 + 34 * k, line, at='start', size=16, bold=k in (1, 3))
    s.save('08', lang, next(titles))

    # 9: the road
    s = Sheet(700, 214)
    s.road(t['road'], w=212)
    s.save('09', lang, next(titles))


both(draw, TEXT)
