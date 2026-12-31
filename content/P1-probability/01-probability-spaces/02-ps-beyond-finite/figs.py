"""The six pictures of P1 1.2: a strip that gets full, the book of all evenings, and crumbs on a tray."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CRUMBS, HITS, MISSING, RADIUS, ROWS, crumbs, on_plate

TEXT = {
    'en': dict(
        after='after line {}', rest='rest {}', line='line', odd='odd: 2/3', even='even: 1/3', letters={'H': 'H', 'T': 'T'},
        throw='throw', eve='evening {}', new='on no line', share='share of all evenings', begin='all evenings that begin with',
        plate='on the plate: {}', beside='beside it: {}', area='area of the plate: about 0.283', all_='all evenings',
        road=[('Lines', '1, 2, 3 and so on'), ('Endless sum', 'a strip gets full'), ('A new rule', 'for endless lists'), ('Evenings', 'no list is enough'), ('One evening', 'chance 0, yet it comes'), ('Sets', 'here are the chances')],
        titles=['A strip of length 1 after the lines 1, 2, 3 and 4. The rest is one half, one quarter, one eighth, one sixteenth',
                'The full strip with odd lines blue and even lines orange, and under it pairs in which the orange piece is half as long as the blue one',
                'Six rows of heads and tails with the slanted line marked. Under them the row of the turned letters',
                'Boxes that lie in each other: all evenings, then those that begin with H, with HH, with HHT and with HHTH. Each is half as wide as the one before',
                'A square with a round plate and 400 small dots, 105 of them on the plate',
                'Six steps: lines, endless sum, a new rule, evenings, one evening, sets']),
    'vi': dict(
        after='sau dòng {}', rest='còn {}', line='dòng', odd='lẻ: 2/3', even='chẵn: 1/3', letters={'H': 'N', 'T': 'S'},
        throw='lần tung', eve='đêm {}', new='không ở dòng nào', share='phần của mọi đêm', begin='mọi đêm bắt đầu bằng',
        plate='trên đĩa: {}', beside='ngoài đĩa: {}', area='diện tích đĩa: khoảng 0,283', all_='mọi đêm',
        road=[('Các dòng', '1, 2, 3, ...'), ('Tổng vô hạn', 'dải giấy đầy dần'), ('Quy tắc mới', 'cho danh sách vô hạn'), ('Các đêm', 'không lập nổi danh sách'), ('Một đêm', 'xác suất 0 mà vẫn đến'), ('Tập hợp', 'nơi có các xác suất')],
        titles=['Dải giấy dài 1 sau các dòng 1, 2, 3 và 4. Phần còn lại là một phần hai, một phần tư, một phần tám, một phần mười sáu',
                'Cả dải giấy với dòng lẻ màu xanh, dòng chẵn màu cam, bên dưới là từng cặp mảnh, mảnh cam dài bằng nửa mảnh xanh',
                'Sáu dãy mặt ngửa và mặt sấp, đường chéo được đánh dấu. Bên dưới là dãy các chữ đã lật ngược',
                'Các ô lồng vào nhau: mọi đêm, rồi những đêm bắt đầu bằng N, bằng NN, bằng NNS và bằng NNSN. Ô sau rộng bằng nửa ô trước',
                'Một hình vuông có chiếc đĩa tròn và 400 chấm nhỏ, trong đó 105 chấm nằm trên đĩa',
                'Sáu bước: các dòng, tổng vô hạn, quy tắc mới, các đêm, một đêm, tập hợp']),
}
X, W = 130, 540


def pieces(n):
    """The first n pieces of the strip: (start, length)."""
    x = 0
    for k in range(1, n + 1):
        yield k, x, .5 ** k
        x += .5 ** k


def colour(k):
    return BLUE if k % 2 else ORANGE


def strip(s, t):
    s.text(X, 24, '0', GREY)
    s.text(X + W, 24, '1', GREY)
    for n in range(1, 5):
        y = 38 + (n - 1) * 58
        s.text(X - 14, y + 25, t['after'].format(n), at='end', size=15)
        for k, x, w in pieces(n):
            s.rect(X + W * x, y, W * w, 38, BLUE, '#fff', opacity=.6 if k == n else .3)
            s.text(X + W * (x + w / 2), y + 25, f'1/{2 ** k}', size=16 if k < 4 else 14, bold=k == n)
        r = .5 ** n
        s.rect(X + W * (1 - r), y, W * r, 38, '#fff', GREY)
        if n < 3:
            s.text(X + W * (1 - r / 2), y + 25, t['rest'].format(f'1/{2 ** n}'), GREY)
        elif n == 3:
            s.text(X + W * (1 - r / 2), y + 25, f'1/{2 ** n}', GREY, size=14)
        else:
            s.text(X + W, y + 58, t['rest'].format(f'1/{2 ** n}'), GREY, at='end')


def odd_even(s, t):
    x0, w0 = 30, 640
    for k, x, w in pieces(9):
        s.rect(x0 + w0 * x, 30, w0 * w, 46, colour(k), '#fff', 1, opacity=.75)
        if k < 6:
            s.text(x0 + w0 * (x + w / 2), 96, k)
    s.text(x0, 20, t['line'], at='start', size=15)
    for i, k in enumerate((1, 3, 5)):
        x, w = [(30, 320), (440, 80), (610, 20)][i]
        s.rect(x, 126, w, 26, BLUE, opacity=.75)
        s.rect(x, 156, w / 2, 26, ORANGE, opacity=.75)
        s.text(x + w + 8, 145, k, at='start', size=14)
        s.text(x + w / 2 + 8, 175, k + 1, at='start', size=14)
    s.rect(200, 206, 18, 18, BLUE, opacity=.75)
    s.text(226, 221, t['odd'], at='start', bold=True)
    s.rect(400, 206, 18, 18, ORANGE, opacity=.75)
    s.text(426, 221, t['even'], at='start', bold=True)


def book(s, t):
    x0, y0, w, h = 190, 40, 56, 34
    s.text(x0 - 14, 26, t['throw'], at='end', size=15)
    for j in range(6):
        s.text(x0 + j * w + w / 2, 26, j + 1, GREY)
    for i, row in enumerate(ROWS):
        y = y0 + i * h
        s.text(x0 - 14, y + 22, t['eve'].format(i + 1), at='end', size=15)
        for j, c in enumerate(row):
            s.rect(x0 + j * w + 2, y + 2, w - 4, h - 4, ORANGE if i == j else SAND, r=4, opacity=.65 if i == j else 1)
            s.text(x0 + j * w + w / 2, y + 22, t['letters'][c], bold=i == j)
        s.text(x0 + 6 * w + 24, y + 22, '. . .', GREY)
    y = y0 + 6 * h + 24
    s.line(x0 - 110, y - 12, x0 + 6 * w + 60, y - 12, PALE, 2)
    s.text(x0 - 14, y + 22, t['new'], at='end', size=15)
    for j, c in enumerate(MISSING):
        s.rect(x0 + j * w + 2, y + 2, w - 4, h - 4, BLUE, r=4, opacity=.45)
        s.text(x0 + j * w + w / 2, y + 22, t['letters'][c], bold=True)
    s.text(x0 + 6 * w + 24, y + 22, '. . .', GREY)


def boxes(s, t):
    x0, w0 = 200, 480
    s.text(188, 24, t['begin'], at='end', size=14)
    s.text(x0 + w0 / 2, 24, t['share'], size=15)
    for n in range(5):
        y = 38 + n * 40
        w = w0 * .5 ** n
        word = ''.join(t['letters'][c] for c in MISSING[:n])
        s.text(188, y + 22, word or t['all_'], at='end', size=15, bold=bool(n))
        s.rect(x0, y, w0, 32, PALE, r=3, opacity=.5)
        # H is the left half and T the right half of each box
        left = sum(.5 ** (i + 1) for i in range(n) if MISSING[i] == 'T')
        s.rect(x0 + w0 * left, y, w, 32, BLUE, r=3, opacity=.25 + .12 * n)
        name = f'1/{2 ** n}' if n else '1'
        if n < 4:
            s.text(x0 + w0 * left + w / 2, y + 22, name, bold=True)
        else:
            s.text(x0 + w0 * left + w + 10, y + 22, name, at='start', bold=True)


def tray(s, t):
    x0, y0, a = 60, 16, 330
    s.rect(x0, y0, a, a, SAND, INK, 2, r=4)
    s.ring(x0 + a / 2, y0 + a / 2, a * RADIUS, colour=INK, width=2, dash='')
    for p in crumbs():
        s.dot(x0 + a * p[0], y0 + a * p[1], BLUE if on_plate(p) else GREY, 2.6)
    s.dot(440, 120, BLUE, 6)
    s.text(456, 126, t['plate'].format(HITS), at='start', bold=True)
    s.dot(440, 156, GREY, 6)
    s.text(456, 162, t['beside'].format(CRUMBS - HITS), at='start')
    s.text(432, 206, t['area'], at='start', size=15)


def draw(lang, t, _num):
    for i, (make, height) in enumerate([(strip, 282), (odd_even, 236), (book, 310), (boxes, 246), (tray, 362)]):
        s = Sheet(700, height)
        make(s, t)
        s.save(f'0{i + 1}', lang, t['titles'][i])
    s = Sheet(700, 215)
    s.road(t['road'])
    s.save('06', lang, t['titles'][5])


both(draw, TEXT)
