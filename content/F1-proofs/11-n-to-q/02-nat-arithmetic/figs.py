"""The six pictures of F1 11.2: walks on the street, the table of sums, lamps and planks."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import plus, times

TEXT = {
    'en': dict(start='start at', one='one use of the second line', first='the first line', second='second line',
               planks=[[(160, 380, 'm + n = n + m', 'the third chain')], [(60, 280, '0 + n = n', 'the first chain'), (360, 280, 's(m) + n = s(m + n)', 'the second chain')],
                       [(60, 380, 'The two lines of plus', 'no step, and one step more'), (460, 180, 'The lamps', 'Chapter 7')], [(60, 380, 'Recursion on the street', 'tale 11.1'), (460, 180, 'Rule 3', 'no other houses')]],
               titles=['A street with two walks: from house 3 two steps, and from house 2 three steps. Both end at house 5', 'The table of the sums for the numbers 0 to 4, with an arrow from each cell to the next one on the right',
                       'Two walks with double steps: from house 3 to 5 and 7, and from house 2 to 4, 6 and 8', 'A row of lamps with the numbers 0 to 4. The first burns by the first line, and each one lights the next',
                       'Three walks of two steps on the street, from 0 to 2, from 2 to 4 and from 4 to 6', 'Planks: the swap lies on two chains, these lie on the two lines of plus and on the lamps of Chapter 7']),
    'vi': dict(start='xuất phát từ', one='một lần dùng dòng thứ hai', first='dòng thứ nhất', second='dòng thứ hai',
               planks=[[(160, 380, 'm + n = n + m', 'dãy đèn thứ ba')], [(60, 280, '0 + n = n', 'dãy đèn thứ nhất'), (360, 280, 's(m) + n = s(m + n)', 'dãy đèn thứ hai')],
                       [(60, 380, 'Hai dòng của phép cộng', 'đứng yên, và đi thêm một bước'), (460, 180, 'Những ngọn đèn', 'Chương 7')], [(60, 380, 'Định nghĩa đệ quy trên con phố', 'truyện 11.1'), (460, 180, 'Quy tắc 3', 'không còn nhà nào khác')]],
               titles=['Một con phố với hai chuyến đi: từ nhà 3 đi hai bước, từ nhà 2 đi ba bước. Cả hai dừng ở nhà 5', 'Bảng cộng của các số từ 0 đến 4, có mũi tên từ mỗi ô sang ô bên phải',
                       'Hai chuyến đi bước đôi: từ nhà 3 tới 5 rồi 7, và từ nhà 2 tới 4, 6 rồi 8', 'Một hàng đèn mang số từ 0 đến 4. Ngọn đầu cháy nhờ dòng thứ nhất, và ngọn nào cũng thắp ngọn kế tiếp',
                       'Ba chuyến đi hai bước trên phố, từ 0 tới 2, từ 2 tới 4 và từ 4 tới 6', 'Những tấm ván: việc đổi chỗ dựa trên hai dãy đèn, và chúng dựa trên hai dòng của phép cộng và những ngọn đèn của Chương 7']),
}


def house(s, x, y, label, w=46, fill=SAND):
    h = w * .72
    s.rect(x - w / 2, y - h, w, h, fill, INK, 1.8)
    s.poly([(x - w * .62, y - h), (x, y - h - w * .48), (x + w * .62, y - h)], ORANGE, INK, 1.8, .55)
    s.text(x, y - h / 2 + 7, label, size=18, bold=True)


def hop(s, x1, x2, y, high, colour):
    """An arrow in an arc from x1 to x2; high < 0 goes under the line."""
    s.path(f'M{x1} {y}C{x1 + 8} {y - high} {x2 - 8} {y - high} {x2} {y - (9 if high > 0 else -9)}', stroke=colour, width=2.8)
    d = 1 if high > 0 else -1
    s.poly([(x2, y), (x2 - 6, y - 12 * d), (x2 + 6, y - 12 * d)], colour)


def street(s, y, houses, gap, x0, marked=()):
    for k in houses:
        house(s, x0 + k * gap, y, k, 42, '#cfe0ee' if k in marked else SAND)


def two_walks(t, num):
    s, gap, x0, y = Sheet(700, 225), 98, 56, 140
    street(s, y, range(7), gap, x0, (5,))
    for a, b, up, colour in ((3, 5, True, BLUE), (2, 5, False, ORANGE)):
        for k in range(a, b):
            hop(s, x0 + k * gap + 5, x0 + (k + 1) * gap - 5, 84 if up else 148, 46 if up else -46, colour)
        if up:
            s.text(x0 + a * gap, 36, f"3 + 2: {t['start']} 3", colour, bold=True)
        else:
            s.text(x0 + a * gap, 206, f"2 + 3: {t['start']} 2", colour, bold=True)
    return s


def sums_table(t, num):
    s, x0, y0, w, h = Sheet(700, 370), 120, 64, 66, 38
    for n in range(5):
        s.text(x0 + n * (w + 26) + w / 2, y0 - 12, f'+ {n}', bold=True)
        s.text(x0 - 22, y0 + n * (h + 12) + 25, n, at='end', bold=True)
        for m in range(5):
            x, y, path = x0 + n * (w + 26), y0 + m * (h + 12), m == 3 and n <= 2
            s.cell(x, y, w, h, plus(m, n), ORANGE if path and n else BLUE, .4 if path and n else .3 if n == 0 else .08, bold=path)
            if n < 4:
                s.arrow(x + w + 4, y + h / 2, x + w + 22, y + h / 2, INK if path and n < 2 else GREY, 2, head=8)
    s.rect(x0, 332, 18, 18, BLUE, r=3, opacity=.3)
    s.text(x0 + 28, 347, t['first'], at='start', size=15)
    s.arrow(330, 341, 352, 341, INK, 2, head=8)
    s.text(362, 347, t['one'], at='start', size=15)
    return s


def double_steps(t, num):
    s, gap, x0, y = Sheet(700, 235), 75, 50, 140
    street(s, y, range(9), gap, x0, (7, 8))
    for a, ends, up, colour in ((3, (5, 7), True, BLUE), (2, (4, 6, 8), False, ORANGE)):
        at = a
        for b in ends:
            hop(s, x0 + at * gap + 5, x0 + b * gap - 5, 86 if up else 148, 56 if up else -56, colour)
            at = b
        s.text(x0 + a * gap - 6, 30 if up else 220, ('3 ○ 2' if up else '2 ○ 3') + f": {t['start']} {a}", colour, bold=True)
    return s


def lamps(t, num):
    s = Sheet(700, 220)
    for k in range(5):
        x = 90 + k * 128
        s.add(f'<circle cx="{x}" cy="70" r="34" fill="#f2c84b" opacity=".35"/>')
        s.poly([(x - 13, 86), (x - 17, 56), (x + 17, 56), (x + 13, 86)], '#fff3c4', INK, 1.8)
        s.poly([(x - 20, 56), (x, 40), (x + 20, 56)], ORANGE, INK, 1.8, .6)
        s.path(f'M{x} 82C{x - 9} 74 {x - 3} 68 {x} 60C{x + 3} 68 {x + 9} 74 {x} 82Z', ORANGE)
        s.rect(x - 16, 86, 32, 7, INK)
        s.text(x, 124, f'0 + {k} = {k}', bold=True)
        if k < 4:
            s.arrow(x + 40, 70, x + 88, 70, BLUE, 2.5)
            s.text(x + 64, 156, t['second'], BLUE, size=14)
            s.line(x + 64, 140, x + 64, 82, BLUE, 1, '3 4')
    s.arrow(90, 180, 90, 136, ORANGE, 2.5)
    s.text(90, 202, t['first'], ORANGE, size=15, bold=True)
    s.text(676, 76, '...', bold=True)
    return s


def three_walks(t, num):
    s, gap, x0, y = Sheet(700, 200), 98, 56, 130
    street(s, y, range(7), gap, x0)
    for w, colour in enumerate((BLUE, ORANGE, '#4d7c5a')):
        for k in (2 * w, 2 * w + 1):
            hop(s, x0 + k * gap + 6, x0 + (k + 1) * gap - 6, 76, 44, colour)
        a, b = x0 + 2 * w * gap + 8, x0 + (2 * w + 2) * gap - 8
        s.line(a, 150, b, 150, colour, 5)
        s.text(x0 + (2 * w + 2) * gap, 180, f'2 · {w + 1} = {times(2, w + 1)}', colour, bold=True, at='end' if w == 2 else 'middle')
    s.text(x0, 180, '2 · 0 = 0', '#666')
    return s


def planks(t, num):
    """Each plank lies on the planks that it touches."""
    s, rows = Sheet(700, 14 + 74 * len(t['planks'])), t['planks']
    for i, row in enumerate(rows):
        for x, w, title, line in row:
            s.rect(x, 8 + i * 74, w, 72, SAND, INK, r=5)
            s.text(x + w / 2, 38 + i * 74, title, bold=True)
            s.text(x + w / 2, 61 + i * 74, line, size=14)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((two_walks, sums_table, double_steps, lamps, three_walks, planks), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
