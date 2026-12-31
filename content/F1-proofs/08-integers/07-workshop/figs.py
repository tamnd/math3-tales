"""The five pictures of the workshop of F1 Chapter 8: three pairs of jugs, a sheet before and after the cutting, five cups, and the rods of the next chapter."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import CUPS, PAIRS, RODS, SHEET, TUB, cups, parts, squares

WATER, WOOD = '#9cc3e6', '#8a6b45'
TINTS = ['#d7e6f3', '#e9e2cd', '#fbe3cf']
TEXT = {
    'en': dict(
        litres='{} litres', tub='tub', goal='1 litre?', strip='the strip', square='the largest square', worth='counts',
        titles=['Three pairs of jugs, 4 and 7, 6 and 10, 9 and 14 litres, and an empty tub with the question: 1 litre?',
                'A sheet of 27 by 21. A square with side 21 is marked, and beside it lies a strip of 6 by 21 with a question mark',
                'The sheet of 27 by 21 cut into one square with side 21, three with side 6 and two with side 3',
                'Five cups that count 16, 8, 4, 2 and 1. For 11 the cups 8, 2 and 1 stand. For 12 the cups 8 and 4 stand. Three cups were turned',
                'The rods 2 to 13. The rods 4, 6, 8, 9, 10 and 12 are sawn into equal parts. The rods 2, 3, 5, 7, 11 and 13 are whole']),
    'vi': dict(
        litres='{} lít', tub='chậu', goal='1 lít?', strip='dải giấy', square='hình vuông lớn nhất', worth='tính là',
        titles=['Ba cặp bình, 4 và 7, 6 và 10, 9 và 14 lít, cùng một cái chậu cạn với câu hỏi: 1 lít?',
                'Tờ giấy 27 nhân 21. Hình vuông cạnh 21 đã được vạch, bên cạnh là dải giấy 6 nhân 21 có dấu hỏi',
                'Tờ giấy 27 nhân 21 cắt thành một hình vuông cạnh 21, ba hình cạnh 6 và hai hình cạnh 3',
                'Năm cái cốc tính là 16, 8, 4, 2 và 1. Với số 11, các cốc 8, 2 và 1 ngửa. Với số 12, các cốc 8 và 4 ngửa. Ba cốc đã bị lật',
                'Các thước số 2 đến số 13. Các thước 4, 6, 8, 9, 10 và 12 được cưa thành khúc bằng nhau. Các thước 2, 3, 5, 7, 11 và 13 còn nguyên']),
}


def jug(s, x, y, litres):
    """An empty jug without marks that stands with its middle at x, in the shape of 8.5. Its height grows with its litres."""
    w, h = 44, 34 + litres * 5.5

    def at(u, v):
        return f'{x - w / 2 + u * w:.1f} {y - v * h:.1f}'

    s.path(f'M{at(.8, .92)}C{at(1.3, 1)} {at(1.35, .5)} {at(.95, .36)}', stroke=INK, width=4)
    s.path(f'M{at(.2, 0)}C{at(-.12, .2)} {at(-.08, .6)} {at(.26, .74)}L{at(.24, .92)}L{at(.06, 1.04)}L{at(.8, 1.04)}L{at(.76, .74)}'
           f'C{at(1.08, .6)} {at(1.12, .2)} {at(.8, 0)}Z', '#e9dcc6', INK, 2.2)
    s.text(x, y - h * .3 + 5, litres, bold=True, size=20)


def pairs(t, num):
    s, y = Sheet(700, 210), 146
    s.line(8, y + 2, 692, y + 2, GREY, 2)
    for k, (a, b) in enumerate(PAIRS):
        x = 40 + k * 156
        jug(s, x, y, a)
        jug(s, x + 72, y, b)
        s.text(x + 40, 180, t['litres'].format(f'{a}, {b}'), size=15)
        s.line(x + 113, 26, x + 113, 190, PALE, 2)
    s.path(f'M508 40V{y}H676V40', stroke=WOOD, width=6)
    s.text(592, 104, t['goal'], bold=True, size=24, colour=BLUE)
    s.text(592, 180, f"{t['tub']}: " + t['litres'].format(TUB), size=15)
    return s


def first_cut(t, num):
    s, u, x0, y0 = Sheet(700, 292), 11, 200, 34
    long, short = SHEET
    s.rect(x0, y0, short * u, short * u, TINTS[0], INK, 1.8)
    s.rect(x0 + short * u, y0, (long - short) * u, short * u, '#fff', INK, 1.8)
    s.line(x0 + short * u, y0 - 12, x0 + short * u, y0 + short * u + 12, ORANGE, 3)
    s.text(x0 + short * u / 2, y0 + 120, t['square'])
    s.text(x0 + (short + long) * u / 2, y0 + 124, '?', bold=True, size=34)
    s.text(x0 + short * u / 2, 24, short)
    s.text(x0 + (short + long) * u / 2, 24, long - short)
    s.text(x0 - 14, y0 + 120, short, at='end')
    s.text(x0 + long * u + 14, y0 + 120, t['strip'], at='start')
    return s


def cut_up(t, num):
    s, u, x0, y0 = Sheet(700, 292), 11, 200, 30
    (long, short), x, y, across = SHEET, x0, y0, True
    for k, (_, side, count) in enumerate(squares(long, short)):
        for _ in range(count):
            s.rect(x, y, side * u, side * u, TINTS[k], INK, 1.8)
            s.text(x + side * u / 2, y + side * u / 2 + 6, side, bold=True, size=22 if k == 0 else 17)
            x, y = (x + side * u, y) if across else (x, y + side * u)
        across = not across
    # the marks of 3 along two sides show that the last square measures the whole sheet
    for k in range(long // 3 + 1):
        s.line(x0 + k * 3 * u, y0 + short * u + 6, x0 + k * 3 * u, y0 + short * u + 16, ORANGE, 2.5)
    for k in range(short // 3 + 1):
        s.line(x0 - 16, y0 + k * 3 * u, x0 - 6, y0 + k * 3 * u, ORANGE, 2.5)
    s.text(x0 - 26, y0 + 120, f'{short} = 7 · 3', at='end')
    s.text(x0 + long * u + 18, y0 + short * u + 16, f'{long} = 9 · 3', at='start')
    return s


def cup(s, x, y, stands, colour):
    """A cup with its middle at x on the table y. A cup that is upside down has its wide side below."""
    top, foot = (24, 16) if stands else (16, 24)
    s.path(f'M{x - top} {y - 50}L{x - foot} {y}H{x + foot}L{x + top} {y - 50}Z', fill=colour, stroke=INK, width=2)
    if stands:
        s.path(f'M{x - top} {y - 50}a{top} 6 0 0 0 {2 * top} 0a{top} 6 0 0 0 {-2 * top} 0Z', fill='#fff', stroke=INK, width=2)


def count(t, num):
    s = Sheet(700, 290)
    before, after = cups(11), cups(12)
    s.text(118, 26, t['worth'], at='end', size=15)
    for k, c in enumerate(CUPS):
        s.text(180 + k * 100, 26, c)
    for y, n, row in ((106, 11, before), (238, 12, after)):
        s.line(110, y + 1, 640, y + 1, GREY, 2)
        s.text(60, y - 16, n, bold=True, size=30)
        for k, stands in enumerate(row):
            turned = before[k] != after[k]
            cup(s, 180 + k * 100, y, stands, TINTS[2] if turned and n == 12 else TINTS[0])
            s.text(180 + k * 100, y + 26, stands, size=17)
    for k in range(5):
        if before[k] != after[k]:
            s.arrow(180 + k * 100, 142, 180 + k * 100, 176, ORANGE, 2.5)
    return s


def rods(t, num):
    s, u, y0 = Sheet(700, 300), 18, 256
    for k, n in enumerate(RODS):
        x = 48 + k * 55
        cuts = parts(n)
        s.rect(x - 13, y0 - n * u, 26, n * u, '#fff' if cuts else ORANGE, INK, 1.6, r=3, opacity=1 if cuts else .7)
        if cuts:
            m = cuts[0]
            for j in range(1, m):
                s.line(x - 19, y0 - j * n / m * u, x + 19, y0 - j * n / m * u, BLUE, 3.5)
        s.text(x, y0 + 26, n, bold=True)
    s.line(20, y0 + 1, 680, y0 + 1, GREY, 2)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((pairs, first_cut, cut_up, count, rods), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
