"""The six pictures of the workshop of G1 8: the maps of the journals, the quarters, the sieves, the multiples, the palace."""
from fractions import Fraction as F

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CUTS, JOURNALS, SHEET, outside, sheets

RED = '#b3261e'
TEXT = {
    'en': dict(
        m='row m', n='place n', hit='in the ring', miss='outside', named='the page (4, 4)', frame='all later pages', found='the page (4, 20)',
        journals=['A', 'B', 'C'], under=['from page (10, 11) on', 'from page (5, 5) on', 'no page wins'],
        left='a third: 9.9 cm', top='a third: 7.0 cm', first='upper left', second='lower right',
        kept='in the sieve', other='not in the sieve', empty='empty', shelf='found:', entry='entry', suitcase='the suitcase', more='. . .',
        titles=['A map of 25 rows with 25 pages. A frame begins at page (4, 4), and far to the right in it the page (4, 20) is red',
                'Three maps with orange pages. In A and B a frame holds only orange pages, in C the orange pages lie below a slanted line',
                'A sheet with five nested pieces, upper left and lower right in turn, and a point at one third of the width and height',
                'The eight sets of three stones as slips of paper. The pair a, b and the set of all three are blue. Below, seven places, one of them filled',
                'Eight pages with the numbers 1, 2, 3, 4, 6, 8, 12, 24, joined by arrows up to 24. Odd pages have the entry 0, even pages 1',
                'A long palace with towers in the snow, whose row of doors goes on to the right. In front a wheelbarrow full of keys and a suitcase']),
    'vi': dict(
        m='hàng m', n='ô thứ n', hit='trong vòng', miss='ngoài vòng', named='trang (4, 4)', frame='mọi trang đứng sau', found='trang (4, 20)',
        journals=['A', 'B', 'C'], under=['kể từ trang (10, 11)', 'kể từ trang (5, 5)', 'không có trang thắng'],
        left='một phần ba: 9,9 cm', top='một phần ba: 7,0 cm', first='trên bên trái', second='dưới bên phải',
        kept='trong rây', other='ngoài rây', empty='trống', shelf='đã tìm được:', entry='ghi số', suitcase='chiếc vali', more='. . .',
        titles=['Bản đồ 25 hàng, mỗi hàng 25 trang. Khung bắt đầu từ trang (4, 4), và trong khung, xa về bên phải, trang (4, 20) màu đỏ',
                'Ba bản đồ có các trang màu cam. Ở A và B có khung chỉ chứa trang màu cam, ở C các trang màu cam nằm dưới một đường xiên',
                'Tờ giấy với năm mảnh lồng nhau, luân phiên trên bên trái và dưới bên phải, và một điểm ở một phần ba chiều rộng và chiều cao',
                'Tám tập hợp của ba viên đá viết trên tám mẩu giấy. Cặp a, b và tập cả ba viên màu lam. Bên dưới có bảy chỗ, một chỗ đã đầy',
                'Tám trang mang số 1, 2, 3, 4, 6, 8, 12, 24, nối bằng mũi tên lên đến 24. Trang lẻ ghi số 0, trang chẵn ghi số 1',
                'Một cung điện dài có tháp trong tuyết, dãy cửa kéo dài về bên phải. Phía trước là xe cút kít đầy chìa khóa và chiếc vali']),
}
RING, SIDE = F(1, 5), 25


def chart(s, x0, y0, u, name, page):
    """The map of a journal; (x0, y0) is the lower left corner. A frame holds the pages later than `page`."""
    for m in range(1, SIDE + 1):
        for n in range(1, SIDE + 1):
            s.rect(x0 + (n - 1) * u, y0 - m * u, u - 1, u - 1, ORANGE if JOURNALS[name](m, n) < RING else PALE)
    if page:
        m, n = page
        s.path(f'M{x0 + (n - 1) * u - 1} {y0 - SIDE * u - 5}V{y0 - (m - 1) * u}H{x0 + SIDE * u + 5}', stroke=INK, width=3)


def refuted(t, num):
    s, u, x0, y0 = Sheet(700, 350), 11, 62, 304
    named, found = (4, 4), outside('B', RING, 4, 4)
    chart(s, x0, y0, u, 'B', named)
    for (m, n), c in ((named, BLUE), (found, RED)):
        s.rect(x0 + (n - 1) * u - 1, y0 - m * u - 1, u + 1, u + 1, c, INK, 1.5)
    for k in (1, 4, 10, 20, 25):
        s.text(x0 + (k - .5) * u, y0 + 18, k, size=14)
        s.text(x0 - 10, y0 - (k - .5) * u + 5, k, at='end', size=14)
    s.text(x0 + 12.5 * u, y0 + 38, t['n'], size=15)
    s.text(14, 18, t['m'], at='start', size=15)
    for y, fill, stroke, words in ((56, ORANGE, None, 'hit'), (100, PALE, None, 'miss'), (144, BLUE, INK, 'named'), (188, 'none', INK, 'frame'), (232, RED, INK, 'found')):
        s.rect(400, y, 24, 24, fill, stroke, 3 if fill == 'none' else 1.5)
        s.text(438, y + 18, t[words], at='start', size=16)
    return s


def three(t, num):
    s, u = Sheet(700, 292), 8
    for k, (name, page) in enumerate((('A', (10, 11)), ('B', (5, 5)), ('C', None))):
        x0 = 22 + k * 228
        s.text(x0 + 100, 24, t['journals'][k], size=18, bold=True)
        chart(s, x0, 238, u, name, page)
        for at, side in zip(page or (1, 1), 'mn', strict=True):
            for i in sorted({1, at, SIDE}):
                if side == 'm':
                    s.text(x0 - 5, 238 - (i - .5) * u + 5, i, at='end', size=13)
                else:
                    s.text(x0 + (i - .5) * u, 254, i, size=13)
        s.text(x0 + 100, 280, t['under'][k], size=15)
    return s


def quarters(t, num):
    c, x0, y0 = 14, 92, 46
    s = Sheet(700, 362)
    w, h = SHEET[0] * c, SHEET[1] * c
    s.rect(x0, y0, w, h, '#fffdf6', INK, 2.5)
    for left, size in CUTS:
        a, b = float(left), float(size)
        s.rect(x0 + a * w, y0 + a * h, b * w, b * h, ORANGE, opacity=.17)
    left, size = F(0), F(1)
    for deeper, _ in CUTS:
        a, b = float(left), float(size)
        s.line(x0 + (a + b / 2) * w, y0 + a * h, x0 + (a + b / 2) * w, y0 + (a + b) * h, GREY, 1.6)
        s.line(x0 + a * w, y0 + (a + b / 2) * h, x0 + (a + b) * w, y0 + (a + b / 2) * h, GREY, 1.6)
        left, size = deeper, size / 2
    px, py = x0 + w / 3, y0 + h / 3
    # the piece after four answers, larger, with the fifth answer in it
    (a, b), (c4, d4) = CUTS[3], CUTS[4]
    a, b, z = float(a), float(b), .4
    x1, y1 = x0 + .55 * w, y0 + .56 * h
    for q, p in (((a + b) * w + x0, a * h + y0), (x1 + z * w, y1)), ((a * w + x0, (a + b) * h + y0), (x1, y1 + z * h)):
        s.line(*q, *p, GREY, 1.4, '3 4')
    s.rect(x1, y1, z * w, z * h, '#fbe3cd', INK, 1.6)
    e, g = (float(c4) - a) / b * z, float(d4) / b * z
    s.rect(x1 + e * w, y1 + e * h, g * w, g * h, ORANGE, opacity=.5)
    s.line(x1 + z / 2 * w, y1, x1 + z / 2 * w, y1 + z * h, GREY, 1.6)
    s.line(x1, y1 + z / 2 * h, x1 + z * w, y1 + z / 2 * h, GREY, 1.6)
    s.dot(x1 + (1 / 3 - a) / b * z * w, y1 + (1 / 3 - a) / b * z * h, BLUE, 5)
    s.dot(x1 + 22, y1 + 20, ORANGE, 12)
    s.text(x1 + 22, y1 + 25, 5, '#fff', size=14, bold=True)
    s.dot(px, py, BLUE, 5)
    s.line(px, y0 - 8, px, py, BLUE, 1.6, '4 4')
    s.line(x0 - 8, py, px, py, BLUE, 1.6, '4 4')
    s.arrow(x0, y0 - 14, px, y0 - 14, BLUE, 2)
    s.text((x0 + px) / 2, y0 - 22, t['left'], BLUE, size=15)
    s.arrow(x0 - 14, y0, x0 - 14, py, BLUE, 2)
    s.text(14, py + 26, '7.0'.replace('.', num(.5, 1)[1]) + ' cm', BLUE, 'start', 15)
    for k, words in enumerate(('first', 'second') * 2 + ('first',)):
        y = 92 + k * 42
        s.dot(540, y - 5, ORANGE, 12)
        s.text(540, y, k + 1, '#fff', size=14, bold=True)
        s.text(562, y, t[words], at='start', size=16)
    return s


def name(a, t):
    return '{' + ', '.join(sorted(a)) + '}' if a else t['empty']


def slips(t, num):
    s, at, every = Sheet(700, 420), {}, sheets('abc')
    kept = {a for a in every if a >= {'a', 'b'}}
    for a in every:
        line = [b for b in every if len(b) == len(a)]
        at[a] = (300 + (line.index(a) - (len(line) - 1) / 2) * 140, 280 - len(a) * 78)
    for a, (x1, y1) in at.items():
        for b, (x2, y2) in at.items():
            if b > a and len(b) == len(a) + 1:
                s.line(x1, y1 - 19, x2, y2 + 19, PALE, 2)
    for a, (x, y) in at.items():
        s.rect(x - 52, y - 19, 104, 38, BLUE if a in kept else '#fffdf6', INK, 1.6, 4)
        s.text(x, y + 6, name(a, t), '#fff' if a in kept else INK, bold=a in kept)
    for y, fill, words in ((36, BLUE, 'kept'), (66, '#fffdf6', 'other')):
        s.rect(530, y, 22, 20, fill, INK, 1.4, 3)
        s.text(562, y + 16, t[words], at='start', size=15)
    s.line(20, 322, 680, 322, PALE, 2)
    s.text(22, 350, t['shelf'], at='start', size=15, bold=True)
    for k in range(7):
        x = 22 + k * 95
        s.rect(x, 364, 86, 38, BLUE if k == 0 else 'none', INK if k == 0 else GREY, 1.6, 4)
        if k == 0:
            s.text(x + 43, 389, name({'a', 'b'}, t), '#fff', bold=True)
    return s


def multiples(t, num):
    s = Sheet(700, 344)
    at = {1: (350, 314), 2: (250, 242), 3: (450, 242), 4: (150, 170), 6: (350, 170), 8: (50, 98), 12: (250, 98), 24: (150, 26)}
    steps = [(a, b) for a in at for b in at if b % a == 0 and b // a in (2, 3)]
    for a, b in steps:
        (x1, y1), (x2, y2) = at[a], at[b]
        d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
        dx, dy = (x2 - x1) / d, (y2 - y1) / d
        near = min(38 / abs(dx), 25 / abs(dy))
        s.arrow(x1 + dx * near, y1 + dy * near, x2 - dx * (near + 3), y2 - dy * (near + 3), GREY, 2, head=10)
    for k, (x, y) in at.items():
        s.rect(x - 34, y - 22, 68, 44, '#fffdf6', INK, 1.6, 4)
        s.text(x - 14, y + 7, k, size=18, bold=True)
        s.dot(x + 17, y, ORANGE if k % 2 == 0 else BLUE, 11)
        s.text(x + 17, y + 5, 1 - k % 2, '#fff', size=14, bold=True)
    for y, c, v in ((200, ORANGE, 1), (240, BLUE, 0)):
        s.dot(570, y, c, 11)
        s.text(570, y + 5, v, '#fff', size=14, bold=True)
        s.text(590, y + 5, f"{t['entry']} {v}", at='start', size=15)
    return s


def key(s, x, y, turn, c):
    s.add(f'<g transform="translate({x} {y}) rotate({turn})" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round">'
          '<circle cx="0" cy="0" r="7"/><path d="M7 0H30M22 0V7M28 0V8"/></g>')


def palace(t, num):
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#e9eff6')
    s.path('M0 212Q180 188 360 208T700 200V340H0Z', '#fff')
    s.rect(40, 118, 660, 92, SAND, INK, 2)
    towers = ((40, 62, 88), (196, 50, 60), (352, 62, 96), (508, 50, 60), (650, 62, 88))
    for x, w, h in towers:
        s.rect(x, 118 - h + 30, w, h + 62, SAND, INK, 2)
        s.path(f'M{x - 6} {148 - h}L{x + w / 2} {148 - h - 44}L{x + w + 6} {148 - h}Z', BLUE, INK, 2)
        s.path(f'M{x + w / 2 - 10} {148 - h - 29}L{x + w / 2} {148 - h - 44}L{x + w / 2 + 10} {148 - h - 29}Q{x + w / 2} {148 - h - 23} {x + w / 2 - 10} {148 - h - 29}Z', '#fff', INK, 1)
    # the doors stand between the edges of the towers, so that no edge cuts a door
    edges = [e for x, w, _ in towers for e in (x, x + w)]
    doors = []
    for a, b in zip(edges, edges[1:], strict=False):
        some = round((b - a) / 38)
        gap = (b - a - 24 * some) / (some + 1)
        doors += [a + gap + i * (24 + gap) for i in range(some)]
    for k, x in enumerate(doors):
        s.path(f'M{x} 210V174Q{x + 12} 158 {x + 24} 174V210Z', ORANGE if k % 3 == 1 else '#8a5a2b', INK, 1.6)
        s.dot(x + 18, 192, '#fff', 1.8)
    s.path('M0 214Q180 204 360 212T700 208V226Q520 220 360 226T0 224Z', '#fff')
    for x, y in ((120, 30), (160, 66), (300, 24), (318, 88), (470, 36), (450, 92), (610, 26), (600, 78), (20, 70), (268, 60)):
        s.dot(x, y, '#fff', 3.5)
    # the wheelbarrow
    for k, (dx, dy, turn) in enumerate(((0, 0, -20), (26, -8, 35), (52, -2, -50), (76, -10, 15), (96, 0, 100), (34, -24, -10), (62, -26, 60))):
        key(s, 176 + dx, 246 + dy, turn, ('#a06b12', INK, '#8a8a8a')[k % 3])
    s.path('M150 252H300L272 296H186Z', '#8a5a2b', INK, 2.5)
    s.line(150, 252, 92, 238, INK, 5)
    s.line(186, 296, 176, 318, INK, 5)
    s.ring(290, 304, 15, 15, INK, 4, '')
    s.line(272, 294, 290, 304, INK, 4)
    # the suitcase
    s.path('M452 250V238Q452 230 460 230H496Q504 230 504 238V250', stroke=INK, width=4)
    s.rect(410, 250, 136, 72, '#a9683a', INK, 2.5, 8)
    for x in (434, 510):
        s.rect(x, 250, 12, 72, '#6d3f1f')
    s.text(562, 300, t['suitcase'], at='start', size=15)
    s.text(676, 262, t['more'], size=18, bold=True)
    s.arrow(630, 244, 690, 244, INK, 2.5)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((refuted, three, quarters, slips, multiples, palace), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
