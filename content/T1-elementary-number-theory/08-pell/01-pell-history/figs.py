"""The six pictures of T1 8.1. The numbers come from sums.py. Blue is a miss of 1 or a small field, orange is the one tile."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LEAST, MISSES

TEXT = {
    'en': dict(plus='+ 1 =', small='two fields, side 2', large='one field, side 3', side='side 6', next='side 7', stone='the one stone', border='13 tiles are needed',
               line='x = √2 · y, miss 0', good='miss 1', bad='miss −1', lens='(3, 2) magnified', y='y', x='x', goal='miss 1', side_y='side y', miss='miss', least='least y', d='d',
               titles=['Two squares of 2 by 2 tiles and one orange tile together make a square of 3 by 3 tiles.',
                       'Four squares of 3 by 3 tiles make a square of 6 by 6. A border of 13 tiles, 6 and 6 and 1, leads to the next square. One orange stone lies beside it.',
                       'A grid with y to the right and x upwards. The points (1, 0), (3, 2) and (17, 12) lie just above the slanted line, the points (1, 1) and (7, 5) just below it. A magnifying glass shows the gap between (3, 2) and the line.',
                       'The sides y from 1 to 40. Some of them have a stem whose end shows a miss between −20 and 20, and none ends at 1.',
                       'Bars of the least y for d from 2 to 15. All are at most 6, but the bar of 13 leaves the picture and has the label 180. 4 and 9 have no bar.',
                       'Six boxes: the will, x² − d y² = 1, no square d, the miss, a fraction, 61 stays open.'],
               road=[('The will', 'one square metre more'), ('x² − d y² = 1', 'an answer is a pair'), ('d is not a square', 'or nothing is to be found'),
                     ('The miss', 'never 0, at best 1'), ('A fraction', 'x/y is close to the root'), ('61 stays open', 'neighbours do not help')]),
    'vi': dict(plus='+ 1 =', small='hai thửa cạnh 2', large='một thửa cạnh 3', side='cạnh 6', next='cạnh 7', stone='viên gạch duy nhất', border='phải có 13 viên',
               line='x = √2 · y, độ lệch 0', good='độ lệch 1', bad='độ lệch −1', lens='(3; 2) phóng to', y='y', x='x', goal='độ lệch 1', side_y='cạnh y', miss='độ lệch', least='y nhỏ nhất', d='d',
               titles=['Hai hình vuông 2 nhân 2 và một viên gạch màu cam gộp lại thành hình vuông 3 nhân 3.',
                       'Bốn hình vuông 3 nhân 3 ghép thành hình vuông 6 nhân 6. Đường viền 13 viên, gồm 6 với 6 với 1, dẫn tới hình vuông kế tiếp. Bên cạnh là một viên gạch màu cam.',
                       'Lưới điểm với y sang phải và x lên trên. Các điểm (1; 0), (3; 2), (17; 12) nằm sát phía trên đường xiên, các điểm (1; 1) và (7; 5) nằm sát phía dưới. Kính lúp cho thấy khe hở giữa điểm (3; 2) và đường xiên.',
                       'Các cạnh y từ 1 đến 40. Một số cạnh có đoạn thẳng đứng cho thấy độ lệch từ −20 đến 20, và không đoạn nào dừng ở 1.',
                       'Các cột y nhỏ nhất với d từ 2 đến 15. Tất cả cao nhất là 6, riêng cột của 13 vượt ra ngoài hình và ghi 180. Số 4 và số 9 không có cột.',
                       'Sáu ô: bản di chúc, x² − d y² = 1, d không là số chính phương, độ lệch, phân số, số 61 còn bỏ ngỏ.'],
               road=[('Bản di chúc', 'thừa một mét vuông'), ('x² − d y² = 1', 'đáp số là một cặp'), ('Điều kiện của d', 'không là số chính phương'),
                     ('Độ lệch', 'khác 0, nhỏ nhất là 1'), ('Phân số', 'x/y nằm sát căn'), ('Số 61 còn bỏ ngỏ', 'hàng xóm không giúp được')]),
}


def tiles(s, x, y, n, m, u, colour=BLUE, opacity=.3):
    for i in range(n):
        for j in range(m):
            s.rect(x + i * u, y + j * u, u, u, colour, '#fff', 2, opacity=opacity)


def small(t):
    s = Sheet(700, 230)
    u = 44
    tiles(s, 40, 70, 2, 2, u)
    tiles(s, 150, 70, 2, 2, u)
    s.text(139, 195, t['small'])
    s.text(292, 120, '+', size=26)
    s.rect(316, 92, u, u, ORANGE)
    s.text(392, 120, '=', size=26)
    x, y = 440, 40
    for i in range(3):
        for j in range(3):
            last = (i, j) == (2, 0)
            s.rect(x + i * u, y + j * u, u, u, ORANGE if last else BLUE, '#fff', 2, opacity=1 if last else .3)
    s.text(x + 66, 195, t['large'])
    return s


def border(t):
    s = Sheet(700, 350)
    u, x, y = 36, 70, 60
    for a in range(2):
        for b in range(2):
            tiles(s, x + a * 3 * u, y + u + b * 3 * u, 3, 3, u, BLUE, .4 if (a + b) % 2 else .22)
    for i in range(7):
        s.rect(x + i * u, y, u, u, SAND, GREY, 1.5)
        if i < 6:
            s.rect(x + 6 * u, y + (i + 1) * u, u, u, SAND, GREY, 1.5)
    s.size(x, y + 7 * u + 14, x + 6 * u, y + 7 * u + 14, '')
    s.text(x + 3 * u, 344, t['side'])
    s.size(x, y - 16, x + 7 * u, y - 16, '')
    s.text(x + 3.5 * u, y - 26, t['next'])
    s.text(380, 110, t['border'], at='start', bold=True)
    s.text(380, 136, '6 + 6 + 1 = 13', at='start')
    s.rect(380, 210, u, u, ORANGE)
    s.text(430, 234, t['stone'], at='start', bold=True)
    return s


def grid(t):
    s = Sheet(700, 470)
    u = 22
    x0, y0 = 90, 430
    def p(y, x):
        return x0 + y * u * 1.75, y0 - x * u
    for i in range(0, 14):
        for j in range(0, 19):
            s.dot(*p(i, j), PALE, 2.5)
    s.arrow(x0, y0, x0 + 14 * u * 1.75, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, 15, GREY, 1.5, head=8)
    s.text(x0 + 14 * u * 1.75 + 14, y0 + 5, 'y')
    s.text(x0 - 18, 24, 'x')
    for i in (2, 5, 12):
        s.text(p(i, 0)[0], y0 + 22, i, GREY, size=14)
    for j in (1, 3, 7, 17):
        s.text(x0 - 14, p(0, j)[1] + 5, j, GREY, at='end', size=14)
    s.line(*p(0, 0), *p(12.9, 12.9 * sqrt(2)), INK, 2)
    for y, x, c, side in ((0, 1, BLUE, 0), (2, 3, BLUE, -1), (12, 17, BLUE, -1), (1, 1, GREY, 1), (5, 7, GREY, 1)):
        a, b = p(y, x)
        s.dot(a, b, c, 7)
        if side:
            pair = f'({x}; {y})' if t['bad'].startswith('độ') else f'({x}, {y})'
            s.text(a + 14 * side, b + (-6 if side < 0 else 18), pair, at='end' if side < 0 else 'start', bold=True)
    s.text(p(7.2, 0)[0], 280, t['line'], at='start')
    # the glass: (3, 2) lies 3 - 2 * sqrt(2) above the line, and the glass makes it eight times as large
    cx, cy, r, slope = 598, 150, 66, sqrt(2) / 1.75
    low = cy + (3 - 2 * sqrt(2)) * u * 8 / 2
    s.dot(cx, cy, '#fff', r)
    half = r * .74
    s.line(cx - half, low + half * slope, cx + half, low - half * slope, INK, 3)
    s.dot(cx, low - (3 - 2 * sqrt(2)) * u * 8, BLUE, 9)
    s.ring(cx, cy, r, colour=GREY, width=4, dash='')
    s.text(cx, cy + r + 26, t['lens'])
    s.dot(430, 330, BLUE, 7)
    s.text(446, 336, t['good'], at='start')
    s.dot(430, 360, GREY, 7)
    s.text(446, 366, t['bad'], at='start')
    return s


def stems(t, num):
    s = Sheet(700, 340)
    x0, y0, u, v = 70, 175, 14.4, 6.6
    for m in (-20, -10, 10, 20):
        s.line(x0, y0 - m * v, x0 + 41 * u, y0 - m * v, PALE, 1)
        s.text(x0 - 10, y0 - m * v + 5, num(m), GREY, at='end', size=14)
    s.line(x0, y0, x0 + 41 * u, y0, GREY, 1.5)
    s.text(x0 - 10, y0 + 5, '0', GREY, at='end', size=14)
    s.line(x0, y0 - v, x0 + 41 * u, y0 - v, ORANGE, 2.5)
    for y, (_, m) in enumerate(MISSES, 1):
        if abs(m) <= 20:
            a, b = x0 + y * u, y0 - m * v
            s.line(a, y0, a, b, BLUE, 2)
            s.dot(a, b, BLUE, 5)
            s.text(a, b + (-10 if m > 0 else 20), num(m), size=14)
    s.line(x0 + 41 * u - 130, 15, x0 + 41 * u - 104, 15, ORANGE, 3)
    s.text(x0 + 41 * u - 96, 20, t['goal'], at='start', bold=True)
    for y in (1, 5, 10, 16, 21, 30, 40):
        s.text(x0 + y * u, 334, y, GREY, size=14)
    s.text(x0 + 41 * u + 2, 334, 'y', at='start')
    s.text(x0 - 10, 20, t['miss'], size=15)
    return s


def bars(t):
    s = Sheet(700, 300)
    x0, y0, u, v = 60, 250, 44, 24
    s.line(x0, y0, x0 + 14 * u + 10, y0, GREY, 1.5)
    s.text(x0 - 12, 30, t['least'], at='start', size=15)
    for d in range(2, 16):
        x = x0 + (d - 2) * u + 10
        s.text(x + 13, y0 + 24, d, bold=d == 13)
        if d not in LEAST:
            s.text(x + 13, y0 - 8, '–', GREY)
            continue
        y = LEAST[d][1]
        if d == 13:
            s.poly([(x, y0), (x, 12), (x + 6, 4), (x + 13, 12), (x + 20, 4), (x + 26, 12), (x + 26, y0)], ORANGE)
            s.text(x - 8, 34, y, at='end', bold=True)
        else:
            s.rect(x, y0 - y * v, 26, y * v, BLUE, opacity=.75)
            s.text(x + 13, y0 - y * v - 7, y, size=15)
    s.text(x0 + 14 * u + 6, y0 + 24, 'd')
    return s


def road(t):
    s = Sheet(700, 208)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((small, border, grid, lambda t: stems(t, num), bars, road), t['titles'], strict=True), 1):
        make(t).save(f'{n:02d}', lang, title)


both(draw, TEXT)
