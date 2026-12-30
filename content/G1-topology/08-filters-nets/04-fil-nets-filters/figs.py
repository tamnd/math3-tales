"""The seven pictures of G1 8.4, drawn from the camps, the journals of the huts and the pages in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOOK, JOURNALS, ROUND, SIEVE, built

RED = '#b3261e'
DASH = 'stroke-dasharray="7 6"'
TEXT = {
    'en': dict(
        ring='ring of 1/5 mile', froms=['from page 1 on', 'from page 3 on', 'from page 6 on'], camp='a camp', well='the well',
        who=['Moore', 'his cousin', 'a lazy member'], one='one sheet', sieve='sieve', journal='journal', first='first sieve', back='on the way back',
        sheet='sheet', note='note', upper='pages for {a, b, c}', lower='pages for {a, b}', later='later',
        same='the same sieve', other='another journal', limits='same limits', ten='ten years', all='all pages', evens='even pages only', keeps='the sieve keeps',
        road=[('Tails', 'journal to sieve'), ('Ten years', 'order is lost'), ('Pairs (x, A)', 'sieve to journal'),
              ('There and back', 'the same limits'), ('Fewer pages', 'more is certain'), ('A dictionary', 'use both shelves')],
        titles=['Camps on a spiral round the well, with three shaded areas, one inside the other, and a dashed ring that contains the smallest area',
                'Three rows of huts 0 and 1, and arrows from all three rows to a single sheet with 0 and 1',
                'The sheets a, b, c and a, b, a journal with the notes c and a, and four sheets on the way back',
                'Two boxes. In the upper box three pages, in the lower box two pages, with an arrow from the upper box down to the lower one',
                'Two rows. Above: sieve, journal with five pages, the same sieve. Below: journal 0, 1, 0, 1, sieve, journal with two pages',
                'Above the journal 1, 0, 1, 0 with one kept sheet. Below its even pages 0, 0, 0 with two kept sheets',
                'Six steps: tails, ten years, pairs, there and back, fewer pages, a dictionary']),
    'vi': dict(
        ring='vòng 1/5 dặm', froms=['kể từ trang 1', 'kể từ trang 3', 'kể từ trang 6'], camp='chỗ cắm trại', well='cái giếng',
        who=['ông Moore', 'ông anh họ', 'người lười'], one='một tờ', sieve='chiếc rây', journal='nhật ký', first='chiếc rây ban đầu', back='dịch ngược lại',
        sheet='tờ', note='ghi', upper='các trang của {a, b, c}', lower='các trang của {a, b}', later='đứng sau',
        same='vẫn chiếc rây ấy', other='cuốn nhật ký khác', limits='cùng giới hạn', ten='mười năm', all='mọi trang', evens='chỉ trang chẵn', keeps='chiếc rây giữ',
        road=[('Cái đuôi', 'nhật ký sang rây'), ('Mười năm', 'mất thứ tự'), ('Cặp (x, A)', 'rây sang nhật ký'),
              ('Sang rồi về', 'cùng giới hạn'), ('Ít trang hơn', 'thêm điều chắc chắn'), ('Cuốn từ điển', 'dùng cả hai giá')],
        titles=['Những chỗ cắm trại trên đường xoắn ốc quanh giếng, ba miền tô màu lồng nhau, và vòng nét đứt chứa miền nhỏ nhất',
                'Ba hàng gồm lều 0 và lều 1, mũi tên từ cả ba hàng tới một tờ giấy duy nhất có 0 và 1',
                'Các tờ a, b, c và a, b, cuốn nhật ký ghi c và a, và bốn tờ khi dịch ngược lại',
                'Hai khung. Khung trên có ba trang, khung dưới có hai trang, mũi tên từ khung trên xuống khung dưới',
                'Hai hàng. Trên: chiếc rây, nhật ký năm trang, vẫn chiếc rây ấy. Dưới: nhật ký 0, 1, 0, 1, chiếc rây, nhật ký hai trang',
                'Hàng trên là nhật ký 1, 0, 1, 0 với một tờ được giữ. Hàng dưới là các trang chẵn 0, 0, 0 với hai tờ được giữ',
                'Sáu bước: cái đuôi, mười năm, cặp số trang, sang rồi về, ít trang hơn, cuốn từ điển']),
}


def words(a):
    return '{' + ', '.join(map(str, sorted(a))) + '}'


def paper(s, x, y, text, w=104, hot=False):
    """A kept sheet, x and y are the middle."""
    s.rect(x - w / 2, y - 18, w, 36, ORANGE if hot else '#fff', INK, 1.8, 3)
    s.text(x, y + 6, text, '#fff' if hot else INK, bold=True)


def hut(s, x, y, k):
    s.rect(x - 17, y - 17, 34, 34, BLUE if k else SAND, INK, 1.4, 4)
    s.text(x, y + 6, k, '#fff' if k else INK, bold=True)


def hull(points):
    """The corners of the smallest region without dents that holds the points."""
    points = sorted(points)

    def half(row):
        out = []
        for p in row:
            while len(out) > 1 and (out[-1][0] - out[-2][0]) * (p[1] - out[-2][1]) - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0]) <= 0:
                out.pop()
            out.append(p)
        return out[:-1]
    return half(points) + half(points[::-1])


def spiral(t, num):
    s, x0, y0, u = Sheet(700, 360), 150, 270, 270
    at = [(x0 + x * u, y0 - y * u) for x, y in ROUND]
    for n, o in ((1, .14), (3, .22), (6, .4)):
        s.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in hull(at[n - 1:])) + 'Z', BLUE, opacity=o)
    s.ring(x0, y0, u / 5, u / 5, ORANGE, 3, '7 6')
    for k, (x, y) in enumerate(at[:28]):
        s.dot(x, y, INK, 5 if k < 8 else 2.5)
    s.line(at[5][0] + 7, at[5][1] + 1, at[5][0] + 38, at[5][1] + 6, INK, 1.4)
    s.dot(x0, y0, INK, 7)
    s.dot(x0, y0, '#fff', 4.6)
    for n, dx, dy in ((1, 15, 5), (2, -6, -12), (3, -15, 5), (4, -6, 22), (5, 12, 18), (6, 48, 13)):
        s.text(at[n - 1][0] + dx, at[n - 1][1] + dy, n, size=15, bold=True)
    x = 440
    for k, (o, label) in enumerate(zip((.14, .32, .6), t['froms'], strict=True)):
        s.rect(x, 52 + k * 44, 30, 24, '#fff')
        s.rect(x, 52 + k * 44, 30, 24, BLUE, GREY, 1, 3, o)
        s.text(x + 44, 70 + k * 44, label, at='start', size=16)
    s.line(x, 196, x + 30, 196, ORANGE, 3, '7 6')
    s.text(x + 44, 202, t['ring'], at='start', size=16)
    s.dot(x + 15, 240, INK, 5)
    s.text(x + 44, 246, t['camp'], at='start', size=16)
    s.dot(x + 15, 284, INK, 7)
    s.dot(x + 15, 284, '#fff', 4.6)
    s.text(x + 44, 290, t['well'], at='start', size=16)
    return s


def three(t, num):
    s = Sheet(700, 250)
    for k, (who, j) in enumerate(zip(t['who'], JOURNALS, strict=True)):
        y = 44 + k * 80
        s.text(14, y + 6, who, at='start')
        for i, h in enumerate(j[:8]):
            hut(s, 150 + i * 40, y, h)
        s.text(466, y + 4, '. . .', bold=True)
        s.arrow(492, y, 556, 124 + (k - 1) * 14, GREY, 2.4)
    paper(s, 616, 124, words({0, 1}))
    s.text(616, 168, t['one'], size=15)
    return s


def single(t, num):
    s = Sheet(700, 286)
    ab, abc = 'ab', 'abc'
    s.text(92, 30, t['first'], size=16, bold=True)
    s.text(330, 30, t['journal'], size=16, bold=True)
    s.text(588, 30, t['back'], size=16, bold=True)
    for y, a, x in ((86, abc, 'c'), (186, ab, 'a')):
        paper(s, 92, y, words(a))
        s.arrow(150, y, 236, y, GREY, 2.4)
        s.rect(244, y - 28, 172, 56, '#fffdf6', INK, 1.6, 5)
        s.text(256, y - 7, f'{t["sheet"]} {words(a)}', GREY, 'start', 14)
        s.text(256, y + 17, f'{t["note"]} {x}', at='start', size=16, bold=True)
    s.arrow(330, 118, 330, 152, INK, 2.4)
    s.text(342, 141, t['later'], at='start', size=14)
    s.arrow(422, 186, 510, 186, GREY, 2.4)
    s.path('M528 56H518V248H528', 'none', GREY, 2.4)
    for k, a in enumerate(sorted(built([frozenset('a')]), key=lambda a: (-len(a), sorted(a)))):
        paper(s, 588, 74 + k * 52, words(a), hot=a not in SIEVE)
    return s


def five(t, num):
    s = Sheet(700, 316)
    for y, size, name in ((24, 3, t['upper']), (190, 2, t['lower'])):
        row = [p for p in BOOK if len(p[1]) == size]
        w = 40 + len(row) * 160
        x0 = 350 - w / 2
        s.rect(x0, y, w, 108, SAND, INK, 1.6, 10)
        s.text(350, y + 24, name, size=15, bold=True)
        for k, (x, a) in enumerate(row):
            cx = x0 + 100 + k * 160
            s.rect(cx - 72, y + 38, 144, 56, '#fff', INK, 1.5, 5)
            s.text(cx, y + 60, f'({x}, {words(a)})', GREY, size=14)
            s.text(cx, y + 84, x, size=17, bold=True)
    s.arrow(350, 136, 350, 184, BLUE, 3)
    s.text(364, 165, t['later'], BLUE, 'start', 15, True)
    return s


def trips(t, num):
    s = Sheet(700, 330)

    def book(x, y, notes, below):
        s.rect(x - 92, y - 32, 184, 64, '#fffdf6', INK, 1.8, 6)
        s.text(x, y - 8, t['journal'], GREY, size=14)
        s.text(x, y + 17, notes, bold=True)
        s.text(x, y + 56, below, size=15)

    def heap(x, y, sheets, below):
        for k, a in enumerate(sheets):
            paper(s, x, y + (k - (len(sheets) - 1) / 2) * 42, words(a), 96)
        s.text(x, y + 56 + (len(sheets) - 1) * 4, below, size=15)
    heap(80, 76, ('ab', 'abc'), t['sieve'])
    s.arrow(138, 76, 244, 76, BLUE, 3)
    book(350, 76, ', '.join(p[0] for p in BOOK), '')
    s.arrow(450, 76, 556, 76, BLUE, 3)
    heap(618, 76, ('ab', 'abc'), t['same'])
    s.line(20, 164, 680, 164, PALE, 2)
    book(110, 230, '0, 1, 0, 1, . . .', t['ten'])
    s.arrow(210, 230, 288, 230, BLUE, 3)
    heap(350, 230, ({0, 1},), t['sieve'])
    s.arrow(410, 230, 490, 230, BLUE, 3)
    book(590, 230, '0, 1', t['other'])
    s.text(350, 318, t['limits'], size=16, bold=True)
    return s


def evens(t, num):
    s = Sheet(700, 250)
    s.text(582, 26, t['keeps'], size=15, bold=True)
    for i, h in enumerate(JOURNALS[1][:8]):
        x = 152 + i * 42
        hut(s, x, 74, h)
        s.text(x, 44, i + 1, GREY, size=14)
        if i % 2:
            s.arrow(x, 96, x, 152, GREY, 2.2)
            hut(s, x, 174, h)
    for y, name in ((74, t['all']), (174, t['evens'])):
        s.text(14, y + 6, name, at='start', size=15)
        s.text(482, y + 4, '. . .', bold=True)
    paper(s, 582, 74, words({0, 1}))
    paper(s, 582, 154, words({0, 1}))
    paper(s, 582, 198, words({0}), hot=True)
    return s


def draw(lang, t, num):
    road = Sheet(700, 215)
    road.road(t['road'], w=206)
    pictures = (spiral, three, single, five, trips, evens, lambda t, num: road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
