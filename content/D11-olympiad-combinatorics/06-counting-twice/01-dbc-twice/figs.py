"""The pictures of D11 6.1: the bill, the star with five tables, the sheets of strokes, the plate with the triangle, and the latecomer."""
from itertools import combinations
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import BILL, SEVEN, STAR, met

TEXT = {
    'en': dict(
        people=['baker', 'diver', 'aunt', 'nephew'], dishes=['soup', 'fish', 'cake', 'tea'], across='across', down='down', table='Table', guest='guest',
        one='one table of four', six='six pairs', used='42 pairs', left='3 have not met', total='45 pairs that must meet', places='places on the rim', late='the latecomer', first='the first table',
        need='six tables needed', have='three tables', turn=['first table', 'after one turn', 'after two turns'],
        road=[('Bill', 'strokes, two sums'), ('Sheet', 'guests and tables'), ('10 at fours', '30 is no multiple of 4'),
              ('7 at threes', 'a turning triangle'), ('16 at sixes', 'whole, and no plan'), ('Two sums', 'necessary only')],
        titles=['A bill with four rows, four columns and ten strokes. Sums across 3, 2, 4, 1, sums down 2, 3, 2, 3',
                'A star of five straight lines with ten numbered crossings. Each line has four crossings. Guest 1 is marked',
                'A sheet with five rows and ten columns. Four strokes in each row, two in each column, twenty in all',
                'Four guests joined by six lines, and a bar of 45 cells: seven groups of six, and three cells for pairs that have not met',
                'Three plates with the places 0 to 6. A triangle lies at 0, 1, 3, then at 1, 2, 4, then at 2, 3, 5',
                'A sheet with seven rows and seven columns. Three strokes in each row and in each column',
                'Six people at one table and the latecomer outside. Six lines lead from him to them, and he has only three strokes',
                'Six steps: bill, sheet, ten guests, seven guests, sixteen guests, two sums are necessary only']),
    'vi': dict(
        people=['thợ làm bánh', 'thợ lặn', 'bà dì', 'cậu cháu'], dishes=['súp', 'cá', 'bánh', 'trà'], across='cộng ngang', down='cộng dọc', table='Bàn', guest='khách',
        one='một bàn bốn người', six='sáu cặp', used='42 cặp', left='còn sót 3 cặp', total='45 cặp phải gặp nhau', places='chỗ trên vành đĩa', late='người đến muộn', first='bàn thứ nhất',
        need='cần sáu bàn', have='chỉ có ba bàn', turn=['bàn thứ nhất', 'sau một lần xoay', 'sau hai lần xoay'],
        road=[('Hóa đơn', 'nét gạch, hai tổng'), ('Tờ bảng', 'khách và bàn'), ('10 khách, bàn 4', '30 không chia hết cho 4'),
              ('7 khách, bàn 3', 'xoay hình tam giác'), ('16 khách, bàn 6', 'chia hết, vẫn không có'), ('Hai tổng', 'chỉ là điều kiện cần')],
        titles=['Hóa đơn bốn hàng, bốn cột, mười nét gạch. Tổng ngang 3, 2, 4, 1, tổng dọc 2, 3, 2, 3',
                'Ngôi sao gồm năm đường thẳng và mười giao điểm đánh số. Trên mỗi đường có bốn giao điểm. Khách số 1 được đánh dấu',
                'Bảng năm hàng, mười cột. Mỗi hàng bốn nét, mỗi cột hai nét, tất cả hai mươi nét',
                'Bốn người khách nối với nhau bằng sáu đoạn, và một dải 45 ô: bảy nhóm sáu ô, còn sót ba ô',
                'Ba chiếc đĩa có các chỗ từ 0 đến 6. Hình tam giác nằm ở 0, 1, 3, rồi 1, 2, 4, rồi 2, 3, 5',
                'Bảng bảy hàng, bảy cột. Mỗi hàng và mỗi cột có ba nét gạch',
                'Sáu người ngồi một bàn, người đến muộn đứng ngoài. Từ người ấy có sáu đường nối tới họ, mà cột của người ấy chỉ có ba nét',
                'Sáu bước: hóa đơn, tờ bảng, mười khách, bảy khách, mười sáu khách, hai tổng chỉ là điều kiện cần']),
}


def strokes(s, x, y, w, h, marks, rows, cols, across=True, down=True, strong=()):
    """A sheet of strokes whose first cell has its corner at (x, y), with the sums of the rows on the right and of the columns below."""
    n, m = len(marks), len(marks[0])
    for i, row in enumerate(marks):
        s.text(x - 12, y + i * h + h / 2 + 5, rows[i], at='end', size=15)
        for j, mark in enumerate(row):
            s.rect(x + j * w, y + i * h, w, h, ORANGE if (i, j) in strong else '#fff', PALE, 1.5, opacity=.25 if (i, j) in strong else 1)
            if mark:
                cx, cy = x + j * w + w / 2, y + i * h + h / 2
                s.line(cx - 3, cy + h * .3, cx + 3, cy - h * .3, INK, 3.5)
        if across:
            s.cell(x + m * w + 12, y + i * h + 3, 34, h - 6, sum(row), BLUE, .18, bold=True)
    for j in range(m):
        s.text(x + j * w + w / 2, y - 10, cols[j], size=15)
        if down:
            s.cell(x + j * w + w / 2 - 15, y + n * h + 10, 30, 28, sum(r[j] for r in marks), ORANGE, .2, bold=True)
    s.rect(x, y, m * w, n * h, 'none', GREY, 1.5)
    if across and down:
        s.cell(x + m * w + 12, y + n * h + 10, 34, 28, sum(map(sum, marks)), INK, .12, bold=True)


def ways(s, t, x, y, w, h, n, m):
    """The words for the two ways of adding, with an arrow each."""
    s.arrow(x + m * w + 56, y + n * h / 2, x + m * w + 86, y + n * h / 2, BLUE)
    s.text(x + m * w + 94, y + n * h / 2 + 5, t['across'], at='start', size=15)
    s.arrow(x - 40, y + n * h + 6, x - 40, y + n * h + 34, ORANGE)
    s.text(x - 52, y + n * h + 29, t['down'], at='end', size=15)


def bill(t):
    s, x, y, w, h = Sheet(700, 282), 210, 50, 72, 44
    strokes(s, x, y, w, h, BILL, t['people'], t['dishes'])
    ways(s, t, x, y, w, h, 4, 4)
    return s


def star(t):
    s, cx, cy, big = Sheet(700, 400), 350, 218, 176
    tips = [(cx + big * sin(2 * pi * i / 5), cy - big * cos(2 * pi * i / 5)) for i in range(5)]
    lines = [(tips[i], tips[(i + 2) % 5]) for i in (0, 1, 2, 3, 4)]

    def cross(a, b):
        (x1, y1), (x2, y2) = a
        (x3, y3), (x4, y4) = b
        d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        p, q = x1 * y2 - y1 * x2, x3 * y4 - y3 * x4
        return (p * (x3 - x4) - (x1 - x2) * q) / d, (p * (y3 - y4) - (y1 - y2) * q) / d

    for i, (a, b) in enumerate(lines):
        s.line(*a, *b, BLUE if 1 in STAR[i] else GREY, 4)
    for g, (i, j) in enumerate(combinations(range(5), 2), start=1):
        x, y = cross(lines[i], lines[j])
        assert g in STAR[i] and g in STAR[j]
        s.dot(x, y, ORANGE if g in (1, 8, 9, 10) else INK, 15, g)
    return s


def star_sheet(t):
    s, x, y, w, h = Sheet(700, 306), 130, 50, 44, 38
    strokes(s, x, y, w, h, [[int(g in table) for g in range(1, 11)] for table in STAR], [f"{t['table']} {i + 1}" for i in range(5)], range(1, 11))
    s.text(x - 12, y - 10, t['guest'], GREY, at='end', size=14)
    return s


def pairs(t):
    s, c = Sheet(700, 300), [(120, 60), (240, 60), (240, 160), (120, 160)]
    for a, b in combinations(c, 2):
        s.line(*a, *b, BLUE, 3)
    for i, p in enumerate(c):
        s.dot(*p, INK, 15, i + 1)
    s.text(330, 100, t['one'], at='start', bold=True)
    s.text(330, 126, t['six'], at='start')
    for i in range(45):
        x = 26 + i * 13.6 + (i // 6) * 5
        s.rect(x, 210, 11, 30, ORANGE if i >= 42 else BLUE, r=2, opacity=1 if i >= 42 else .35 + .3 * (i // 6 % 2))
    s.text(300, 268, t['used'], bold=True)
    s.text(674, 268, t['left'], bold=True, at='end')
    s.text(300, 198, t['total'], GREY, size=14)
    return s


def rim(cx, cy, r, i):
    return cx + r * sin(2 * pi * i / 7), cy - r * cos(2 * pi * i / 7)


def plate(t):
    s = Sheet(700, 290)
    for k in range(3):
        cx, cy, r = 124 + 226 * k, 128, 82
        s.ring(cx, cy, r, colour=GREY, dash='')
        corners = [rim(cx, cy, r, (i + k) % 7) for i in (0, 1, 3)]
        s.poly(corners, BLUE, BLUE, 2.5, .2)
        for (a, b), far in zip(((0, 1), (1, 2), (2, 0)), (1, 2, 3), strict=True):
            mx, my = (corners[a][0] + corners[b][0]) / 2, (corners[a][1] + corners[b][1]) / 2
            gx, gy = (sum(p[i] for p in corners) / 3 for i in (0, 1))
            s.text(mx + (gx - mx) * .42, my + (gy - my) * .42 + 5, far, size=14)
        for i in range(7):
            x, y = rim(cx, cy, r, i)
            s.dot(x, y, INK if i in SEVEN[k] else GREY, 13, i)
        s.text(cx, 258, t['turn'][k], bold=True, size=15)
        s.text(cx, 280, ', '.join(map(str, ((i + k) % 7 for i in (0, 1, 3)))), size=15)
        if k < 2:
            s.arrow(cx + 100, cy, cx + 126, cy, ORANGE)
    return s


def seven_sheet(t):
    s, x, y, w, h = Sheet(700, 346), 210, 44, 48, 34
    marks = [[int((g - i) % 7 in (0, 1, 3)) for g in range(7)] for i in range(7)]
    assert [[g for g in range(7) if row[g]] for row in marks] == SEVEN and set(met(SEVEN).values()) == {1}
    strokes(s, x, y, w, h, marks, [f"{t['table']} {i + 1}" for i in range(7)], range(7))
    s.text(x - 12, y - 10, t['guest'], GREY, at='end', size=14)
    return s


def latecomer(t):
    s, cx, cy = Sheet(700, 330), 210, 160
    turn = pi * 8 / 180  # no dashed line touches another seat
    seats = [(cx + 104 * cos(pi * i / 3 + turn), cy + 104 * sin(pi * i / 3 + turn)) for i in range(6)]
    s.ring(cx, cy, 78, colour=GREY, dash='')
    lx, ly = 450, 160
    for p in seats:
        s.line(lx, ly, *p, ORANGE, 2.5, '7 6')
    for i, p in enumerate(seats):
        s.dot(*p, INK, 15, i + 1)
    s.dot(lx, ly, ORANGE, 17, '?')
    s.text(cx, 310, t['first'], bold=True)
    s.text(lx, 206, t['late'], bold=True)
    s.text(lx, 230, t['need'], size=15)
    for i in range(6):
        s.rect(600, 50 + i * 34, 48, 34, '#fff', PALE)
        if i < 3:
            s.line(621, 77 + i * 34, 627, 57 + i * 34, INK, 3.5)
        else:
            s.text(624, 73 + i * 34, '?', ORANGE, bold=True)
    s.rect(600, 50, 48, 204, 'none', GREY)
    s.text(624, 282, t['have'], size=15)
    return s


def road(t):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((bill, star, star_sheet, pairs, plate, seven_sheet, latecomer, road)):
        picture(t).save(f'{i + 1:02}', lang, t['titles'][i])


both(draw, TEXT)
