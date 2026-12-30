"""The seven pictures of G1 5.3: a column, the aisle, the windows, the strips, parts of the plane and shadows."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import COLUMN, LADDER, STRIPS, WINDOWS, room

GREEN = '#3f8f5b'
TEXT = {
    'en': dict(
        column='a column', nxt='the next one', rugs='3 rugs', floor='floor', high='height', aisle='without a ceiling', roof='with a ceiling at 8 m', wide='The width is drawn larger than the height.', ladder='ladder of 10 cm', m='m',
        narrow='the narrowest', strip='strip', every='A few rugs for each strip', nrugs='rugs', yes='compact', no='not compact',
        disc='disc with its edge', nodisc='disc without its edge', shelves='three shelves', curve='xy = 1', why1='its edge is missing', why2='it never ends',
        noroof='Without a ceiling', withroof='With a ceiling', hole='0 is missing', shut='closed', shadow='shadow',
        road=[('A column', 'a few rugs cover it'), ('The aisle', 'no narrowest place'), ('A few windows', 'one is the narrowest'),
              ('A strip', 'the same few rugs'), ('A few strips', '14 rugs, one wall'), ('A box', 'closed and bounded')],
        titles=['A wall with a thin column. Three rugs of different shape cover the column',
                'Two aisles between shelves that come nearer to each other. In the left one a ladder is stuck at 20 metres, the right one has a ceiling at 8 metres',
                'A column at 0.5 with three windows. The narrowest reaches from 0.42 to 0.58 and gives the strip',
                'The wall under four overlapping strips that need 3, 5, 2 and 4 rugs',
                'Four parts of the plane: a disc with its edge and three shelves are compact, a disc without its edge and the curve xy = 1 are not',
                'The curve xy = 1 and its shadow on the axis. Without a ceiling the shadow lacks the point 0, with a ceiling the shadow is closed',
                'Six steps from a column to the test closed and bounded']),
    'vi': dict(
        column='một cột', nxt='cột kế bên', rugs='3 tấm thảm', floor='sàn', high='độ cao', aisle='không có trần', roof='có trần ở 8 m', wide='Bề ngang được vẽ phóng to hơn bề cao.', ladder='thang 10 cm', m='m',
        narrow='hẹp nhất', strip='dải', every='Mỗi dải chỉ cần vài tấm thảm', nrugs='tấm', yes='compact', no='không compact',
        disc='hình tròn có viền', nodisc='hình tròn không viền', shelves='ba chiếc kệ', curve='xy = 1', why1='thiếu viền', why2='chạy mãi ra xa',
        noroof='Không có trần', withroof='Có trần', hole='thiếu điểm 0', shut='tập đóng', shadow='bóng',
        road=[('Một cột', 'vài tấm phủ kín'), ('Lối đi', 'không có chỗ hẹp nhất'), ('Vài ô cửa', 'một ô hẹp nhất'),
              ('Một dải', 'vẫn vài tấm ấy'), ('Vài dải', '14 tấm, một bức tường'), ('Cái hộp', 'đóng và bị chặn')],
        titles=['Bức tường có một cột mảnh. Ba tấm thảm hình khác nhau phủ kín cột',
                'Hai lối đi giữa những kệ sách càng lên càng sát nhau. Bên trái cái thang mắc kẹt ở 20 mét, bên phải có trần ở 8 mét',
                'Cột ở 0,5 với ba ô cửa. Ô hẹp nhất đi từ 0,42 đến 0,58 và cho ra dải',
                'Bức tường dưới bốn dải chồng lên nhau, cần 3, 5, 2 và 4 tấm thảm',
                'Bốn phần của mặt phẳng: hình tròn có viền và ba chiếc kệ là compact, hình tròn không viền và đường cong xy = 1 thì không',
                'Đường cong xy = 1 và bóng trên trục. Không có trần thì bóng thiếu điểm 0, có trần thì bóng là tập đóng',
                'Sáu bước từ một cột đến phép thử đóng và bị chặn']),
}
DASH = 'stroke-dasharray="6 5"'


def frame(s, x, y, w, h):
    s.rect(x, y, w, h, SAND, INK, 2.5)


def column(t, num):
    s = Sheet(700, 316)
    x0, y0, w = 60, 20, 250
    frame(s, x0, y0, w, w)
    cx = x0 + 120
    for d, colour in ((f'M{cx - 60} 262C{cx - 70} 200 {cx - 20} 176 {cx + 20} 186C{cx + 70} 196 {cx + 50} 262 {cx + 30} 268Z', ORANGE),
                      (f'M{cx - 24} 208C{cx - 50} 160 {cx - 30} 112 {cx + 10} 106C{cx + 60} 104 {cx + 74} 200 {cx + 24} 212Z', BLUE),
                      (f'M{cx - 80} 26C{cx - 20} 22 {cx + 30} 22 {cx + 44} 26C{cx + 50} 90 {cx + 20} 126 {cx - 6} 128C{cx - 50} 126 {cx - 86} 90 {cx - 80} 26Z', GREEN)):
        s.path(d, colour, INK, 1.8, .28, DASH)
    s.line(cx, y0, cx, y0 + w, INK, 4)
    s.line(cx + 84, y0, cx + 84, y0 + w, GREY, 2, '2 5')
    s.text(cx, 294, t['column'], bold=True)
    s.text(cx + 88, 294, t['nxt'], at='start', size=15)
    s.arrow(340, 150, cx + 58, 150, GREY, 2)
    s.text(350, 155, t['rugs'], at='start', bold=True)
    s.add(kit.person('bernard', 540, 290, 1.4, -1, 30))
    s.line(460, 292, 640, 292, GREY, 2)
    return s


def aisle(t, num):
    s = Sheet(700, 440)
    base, up, across = 380, 14, 118
    def walls(cx, top):
        ys = [.7 + (top - .7) * k / 160 for k in range(161)]
        for side in (-1, 1):
            edge = [(cx + side * across * min(1 / y, 1.25), base - up * y) for y in ys]
            s.poly([(cx + side * 153, base), (cx + side * 149, base), *edge, (cx + side * 153, base - up * top)], '#d9c7a3', INK, 1.5)
        s.line(cx, base, cx, base - up * top, '#fff', 1.5)
    walls(190, 25)
    walls(545, 8)
    s.rect(392, base - up * 8 - 14, 306, 14, '#b9a27e', INK)
    for cx, y in ((190, 20), (545, 8)):
        half = float(across * LADDER)
        for side in (-half, half):
            s.line(cx + side, base, cx + side, base - up * y, ORANGE, 2.5)
        for k in range(1, 2 * y):
            s.line(cx - half, base - up * k / 2, cx + half, base - up * k / 2, ORANGE, 1.3)
    s.add(kit.person('oliver', 190, base - up * 17, .32, 1, 70), kit.person('oliver', 545, base - up * 4, .32, 1, 20))
    s.line(20, base, 690, base, INK, 2.5)
    for y in (1, 2, 10, 20):
        s.line(351, base - up * y, 358, base - up * y, INK, 1.5)
        s.text(361, base - up * y + 5, f"{y} {t['m']}", at='start', size=14) if y != 1 else None
    s.line(354, base, 354, 30, INK, 1.5)
    s.text(190, 404, t['aisle'], bold=True)
    s.text(545, 404, t['roof'], bold=True)
    s.text(460, base - up * 20 + 5, t['ladder'], at='start', size=15)
    s.arrow(452, base - up * 20, 420, base - up * 20, GREY, 2)
    s.text(350, 432, t['wide'], size=14)
    return s


def windows(t, num):
    s = Sheet(700, 400)
    def at(x, y):
        return 60 + 560 * float(x), 340 - 300 * float(y)
    frame(s, 60, 40, 560, 300)
    least = min(w for _, _, w in WINDOWS)
    (a, _), (b, _) = at(COLUMN - least, 0), at(COLUMN + least, 0)
    s.rect(a, 40, b - a, 300, ORANGE, opacity=.35)
    for (lo, hi, w), colour in zip(WINDOWS, (BLUE, ORANGE, GREEN), strict=True):
        (p, q), (u, v) = at(COLUMN - w, max(lo, 0)), at(COLUMN + w, min(hi, 1))
        s.path(f'M{p} {q}V{v}H{u}V{q}Z', colour, INK, 1.8, .15, DASH)
        s.text(u + 8, (q + v) / 2 + 5, num(float(w)), at='start', bold=True)
    for x in (a, b):
        s.line(x, 40, x, 340, ORANGE, 2, '6 5')
        s.line(x, 340, x, 352, INK, 1.5)
    cx = at(COLUMN, 0)[0]
    s.line(cx, 40, cx, 340, INK, 4)
    s.text(a - 4, 370, num(.42), at='end', size=15)
    s.text(b + 4, 370, num(.58), at='start', size=15)
    s.text(cx, 370, num(.5), size=15)
    s.text(cx, 392, t['strip'], bold=True)
    s.text(cx, 28, t['column'], bold=True)
    s.text(at(COLUMN + least, 0)[0] + 50, at(0, .525)[1] + 5, t['narrow'], at='start', size=15)
    return s


def rug(s, a, b, top, low, colour):
    """An open rug with round corners, cut off where the wall ends."""
    def r(x, y):
        return 11 if 70 < x < 630 and 60 < y < 280 else 0
    d = f'M{a + r(a, top)} {top}'
    for (x, y), (u, v), (p, q) in (((b, top), (-1, 0), (0, 1)), ((b, low), (0, -1), (-1, 0)), ((a, low), (1, 0), (0, -1)), ((a, top), (0, 1), (1, 0))):
        k = r(x, y)
        d += f'L{x + u * k} {y + v * k}Q{x} {y} {x + p * k} {y + q * k}'
    s.path(d + 'Z', colour, colour, 1.8, .16, 'stroke-dasharray="4 3"')


def strips(t, num):
    s = Sheet(700, 386)
    def at(x):
        return 70 + 560 * float(x)
    s.text(350, 28, t['every'], bold=True)
    frame(s, 70, 60, 560, 220)
    for i, (a, b, n) in enumerate(STRIPS):
        p, q = at(max(a, 0)), at(min(b, 1))
        colour = (ORANGE, BLUE)[i % 2]
        for k in range(n):
            rug(s, max(p - 12, 70), min(q + 12, 630), max(60, 60 + 220 * k / n - 10), min(280, 60 + 220 * (k + 1) / n + 10), colour)
        for x, inside in ((p, a > 0), (q, b < 1)):
            if inside:
                s.line(x, 60, x, 280, INK, 2, '6 5')
        s.rect(p, 294 + 14 * (i % 2), q - p, 8, colour)
        s.text((p + q) / 2, 344, f"{n} {t['nrugs']}", bold=True)
    s.text(at(0) - 8, 300, '0', at='end', size=15)
    s.text(at(1) + 8, 300, '1', at='start', size=15)
    s.text(350, 372, '3 + 5 + 2 + 4 = 14', size=15)
    return s


def parts(t, num):
    s = Sheet(700, 262)
    for i, (name, good) in enumerate(((t['disc'], 1), (t['shelves'], 1), (t['nodisc'], 0), (t['curve'], 0))):
        cx, cy = 90 + 173 * i, 100
        s.line(cx - 70, cy, cx + 70, cy, PALE, 1.5)
        s.line(cx, cy - 70, cx, cy + 70, PALE, 1.5)
        if i in (0, 2):
            s.add(f'<circle cx="{cx}" cy="{cy}" r="50" fill="{BLUE}" fill-opacity=".22"/>')
            s.ring(cx, cy, 50, colour=INK, width=2.5, dash='' if good else '6 5')
        elif i == 1:
            for k in (-1, 0, 1):
                s.line(cx, cy + 36 * k - 20, cx + 56, cy + 36 * k - 20, BLUE, 5)
                s.dot(cx, cy + 36 * k - 20, INK, 5)
                s.dot(cx + 56, cy + 36 * k - 20, INK, 5)
        else:
            for side in (-1, 1):
                pts = [(cx + side * 22 * v, cy - side * 22 / v) for v in (.32 * (3.1 / .32) ** (k / 40) for k in range(41))]
                s.curve(pts, BLUE, 3.5)
        s.text(cx, 200, name, size=15)
        s.text(cx, 224, t['yes'] if good else t['no'], bold=True)
        s.text(cx, 246, '' if good else (t['why1'] if i == 2 else t['why2']), size=14)
    return s


def shadows(t, num):
    s = Sheet(700, 292)
    for x0, head, top in ((40, t['noroof'], None), (390, t['withroof'], 3)):
        cx, base, u = x0 + 60, 250, 56
        s.text(x0 - 16, 28, head, at='start', bold=True)
        s.line(cx, 44, cx, base, GREY, 1.5)
        s.line(cx - 50, base, x0 + 270, base, GREY, 1.5)
        first = 1 / 3 if top else 1 / 3.6
        pts = [(cx + u * v, base - u / v) for v in (first * (3.6 / first) ** (k / 60) for k in range(61))]
        s.curve(pts, BLUE, 3.5)
        if top:
            s.rect(cx - 50, base - u * top - 10, 270, 10, '#b9a27e', INK)
            s.dot(cx + u / 3, base - 3 * u, BLUE, 5)
            s.line(cx + u / 3, base - 3 * u, cx + u / 3, base, GREY, 1.5, '3 5')
            s.line(cx + u / 3, base, x0 + 270, base, ORANGE, 8)
            s.dot(cx + u / 3, base, ORANGE, 7)
            s.text(cx + u / 3 + 4, base + 28, t['shut'], bold=True, at='start')
        else:
            s.arrow(cx + u * first, base - 3.5 * u, cx + 13, 40, BLUE, 3)
            s.line(cx, base, x0 + 270, base, ORANGE, 8)
            s.dot(cx, base, INK, 8)
            s.dot(cx, base, '#fff', 5)
            s.text(cx - 6, base + 28, t['hole'], bold=True, at='start')
        s.text(x0 + 270, base + 28, t['shadow'], at='end', size=15)
        s.text(cx + 2.4 * u, base - .75 * u, 'xy = 1', size=15)
        for v in (.8, 1.5, 2.4):
            s.arrow(cx + u * v, base - u / v + 8, cx + u * v, base - 6, GREY, 1.3, head=7)
    return s


def way(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert room(20) == LADDER
    for i, (picture, title) in enumerate(zip((column, aisle, windows, strips, parts, shadows, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
