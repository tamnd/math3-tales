"""The six pictures of N1 4.7, drawn from the floor and the lines in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BAD, LINES

NAMES = ['1', '1/2', '1/4', '1/8', '1/16', '1/32', '1/64']

TEXT = {
    'en': dict(
        metres='metres', column='column', row='row', line='line', whole='the whole floor: 4', square='the square: 3.754', triangle='the triangle: 3.957',
        ones='ones: 12', tens='tens: 11', hundreds='hundreds: 2', first='first die', second='second die', seven='total 7',
        mayor='the floor of the mayor', his='the floor of Oliver', number='number of the line', size='size of the line',
        road=[('Two endless sums', 'they converge to A and B'), ('Each with each', 'a floor of slabs'), ('Along the slant', 'each line has an end'),
              ('Neither is absolute', 'the lines may not go to 0'), ('One is absolute', 'the total is A · B')],
        titles=['A square floor with sides of 2 metres. The strips halve in both directions, and the slabs carry their prices',
                'A table with 5 rows and 5 columns and slanted lines numbered 0 to 4',
                'A table with 9 rows and 9 columns. The triangle of the lines 0 to 8 is coloured, and a square of 5 by 5 lies in it',
                'Left, a table with 2, 8, 3 and 12. Right, a table with 36 totals, and the six sevens are on one slant',
                'Two rows of bars. One goes to 0, the other stays above 1',
                'Two endless sums that converge, then each with each, then along the slant. If one of the two converges absolutely, the total is A times B. If neither does, the lines may not go to 0']),
    'vi': dict(
        metres='mét', column='cột', row='hàng', line='đường', whole='cả mặt sàn: 4', square='hình vuông: 3,754', triangle='tam giác: 3,957',
        ones='hàng đơn vị: 12', tens='hàng chục: 11', hundreds='hàng trăm: 2', first='con thứ nhất', second='con thứ hai', seven='tổng 7',
        mayor='mặt sàn của ông trưởng làng', his='mặt sàn của Oliver', number='đường số', size='độ lớn của đường',
        road=[('Hai chuỗi hội tụ', 'có tổng A và B'), ('Số nào cũng gặp số nào', 'một mặt sàn lát đá'), ('Theo đường xiên', 'đường nào cũng có điểm cuối'),
              ('Không có chuỗi nào', 'đường có thể không về 0'), ('Có một chuỗi', 'hội tụ tuyệt đối: tổng A · B')],
        titles=['Mặt sàn vuông cạnh 2 mét. Các dải hẹp đi một nửa theo cả hai chiều, trên phiến đá có ghi giá',
                'Bảng 5 hàng 5 cột với các đường xiên đánh số từ 0 đến 4',
                'Bảng 9 hàng 9 cột. Tam giác gồm các đường 0 đến 8 được tô màu, trong đó có hình vuông 5 nhân 5',
                'Bên trái, bảng có 2, 8, 3 và 12. Bên phải, bảng 36 tổng, sáu số bảy nằm trên một đường xiên',
                'Hai hàng cột. Một hàng tiến về 0, hàng kia luôn trên 1',
                'Hai chuỗi hội tụ, rồi số nào cũng gặp số nào, rồi đi theo đường xiên. Nếu một trong hai chuỗi hội tụ tuyệt đối thì tổng là A nhân B. Nếu không chuỗi nào như thế thì các đường có thể không về 0']),
}


def floor(t, num):
    s = Sheet(700, 430)
    x0, y0, u = 170, 50, 180
    at = [0]
    for i in range(7):
        at.append(at[-1] + 1 / 2 ** i)
    s.rect(x0, y0, 2 * u, 2 * u, SAND, INK, 1.8)
    for i in range(7):
        for k in range(7):
            w, h = u / 2 ** k, u / 2 ** i
            s.rect(x0 + at[k] * u, y0 + at[i] * u, w, h, ('#cfc9bb', SAND)[(i + k) % 2], INK, 1)
            if i + k <= 3 and max(i, k) <= 2:
                s.text(x0 + at[k] * u + w / 2, y0 + at[i] * u + h / 2 + 5, NAMES[i + k], size=14 if max(i, k) else 20, bold=True)
    for i in range(4):
        s.text(x0 + (at[i] + .5 / 2 ** i) * u, y0 - 12, NAMES[i] if i < 3 else '...', size=15)
        s.text(x0 - 12, y0 + (at[i] + .5 / 2 ** i) * u + 5, NAMES[i] if i < 3 else '...', at='end', size=15)
    s.text(x0 + 2 * u + 14, y0 - 12, t['metres'], at='start', size=15)
    s.text(x0 - 12, y0 + 2 * u + 14, t['metres'], at='end', size=15)
    return s


def slants(t, num):
    s = Sheet(700, 390)
    x0, y0, w, h = 150, 66, 100, 58
    for i in range(5):
        s.text(x0 + (i + .5) * w, y0 - 14, f"{t['column']} {i}", size=15)
        s.text(x0 - 14, y0 + (i + .5) * h + 5, f"{t['row']} {i}", at='end', size=15)
        for k in range(5):
            s.rect(x0 + k * w, y0 + i * h, w, h, SAND if i + k <= 4 else 'none', GREY, 1)
            s.text(x0 + (k + .5) * w, y0 + (i + .5) * h - 10, NAMES[i + k] if i + k < 7 else f'1/{2 ** (i + k)}', INK if i + k <= 4 else GREY, size=15, bold=i + k <= 4)
    for n in range(5):
        a = (x0 + (n + .5) * w + 16, y0 + .5 * h + 6 - 9)
        b = (x0 + .5 * w - 26, y0 + (n + .5) * h + 6 + 15)
        if n == 0:
            a, b = (x0 + .5 * w + 20, y0 + .5 * h + 2), (x0 + .5 * w - 26, y0 + .5 * h + 21)
        s.arrow(*a, *b, ORANGE if n % 2 == 0 else BLUE, 2.4)
        s.dot(x0 + (n + .5) * w + 32, a[1], ORANGE if n % 2 == 0 else BLUE, 11)
        s.text(x0 + (n + .5) * w + 32, a[1] + 5, n, '#ffffff', size=14, bold=True)
    s.text(x0 + 2.5 * w, y0 + 5 * h + 24, '...', size=20)
    s.text(x0 + 5 * w + 20, y0 + 2.5 * h, '...', size=20)
    return s


def squeeze(t, num):
    s = Sheet(700, 350)
    x0, y0, w = 60, 44, 28
    for i in range(10):
        for k in range(10):
            inside, small = i + k <= 8, i <= 4 and k <= 4
            fill = BLUE if small else ORANGE if inside else 'none'
            s.rect(x0 + k * w, y0 + i * w, w, w, fill, GREY, .8, opacity=.5 if inside else 1)
    s.rect(x0, y0, 5 * w, 5 * w, 'none', BLUE, 3)
    s.text(x0 + 10 * w + 14, y0 + 5 * w, '...', size=20)
    s.text(x0 + 5 * w, y0 + 10 * w + 18, '...', size=20)
    for y, colour, words in ((110, BLUE, t['square']), (160, ORANGE, t['triangle']), (210, INK, t['whole'])):
        s.rect(410, y - 15, 20, 20, colour if colour != INK else 'none', colour, 1.6, opacity=.6 if colour != INK else 1)
        s.text(442, y, words, at='start', size=17, bold=True)
    for k in (0, 4, 8):
        s.text(x0 + (k + .5) * w, y0 - 10, k, size=14)
        s.text(x0 - 10, y0 + (k + .5) * w + 5, k, at='end', size=14)
    return s


def known(t, num):
    s = Sheet(700, 330)
    x0, y0, w = 90, 80, 70
    for k, d in enumerate((1, 4)):
        s.text(x0 + (k + .5) * w, y0 - 12, d, size=18, bold=True)
    for i, d in enumerate((2, 3)):
        s.text(x0 - 16, y0 + (i + .5) * w + 6, d, size=18, bold=True)
        for k, e in enumerate((1, 4)):
            colour = (BLUE, ORANGE, BLUE)[i + k]
            s.rect(x0 + k * w, y0 + i * w, w, w, colour, INK, 1.2, opacity=.3)
            s.text(x0 + (k + .5) * w, y0 + (i + .5) * w + 6, d * e, size=18, bold=True)
    s.text(x0 + w, y0 + 2 * w + 34, t['hundreds'], BLUE, size=16, bold=True)
    s.text(x0 + w, y0 + 2 * w + 58, t['tens'], ORANGE, size=16, bold=True)
    s.text(x0 + w, y0 + 2 * w + 82, t['ones'], BLUE, size=16, bold=True)
    s.text(x0 + w, 40, '23 · 14 = 322', size=17, bold=True)
    x0, y0, w = 390, 70, 36
    for i in range(6):
        s.text(x0 + (i + .5) * w, y0 - 10, i + 1, size=14, bold=True)
        s.text(x0 - 14, y0 + (i + .5) * w + 5, i + 1, size=14, bold=True)
        for k in range(6):
            total = i + k + 2
            s.rect(x0 + k * w, y0 + i * w, w, w, ORANGE if total == 7 else SAND, GREY, 1, opacity=.6 if total == 7 else 1)
            s.text(x0 + (k + .5) * w, y0 + (i + .5) * w + 5, total, size=14, bold=total == 7)
    s.text(x0 + 3 * w, 34, t['first'], size=15)
    s.text(x0 - 34, y0 + 3 * w + 5, t['second'], at='end', size=15)
    s.text(x0 + 3 * w, y0 + 6 * w + 28, f"{t['seven']}: 6 / 36", ORANGE, size=16, bold=True)
    return s


def bars(t, num):
    s = Sheet(700, 340)
    x0, y0, h, w = 80, 270, 80, 44
    for v in (0, 1, 2):
        s.line(x0, y0 - v * h, x0 + 590, y0 - v * h, INK if v == 0 else GREY if v == 1 else PALE, 1.5 if v < 2 else 1, '7 5' if v == 1 else None)
        s.text(x0 - 10, y0 - v * h + 5, v, at='end', size=14)
    for n in range(13):
        x = x0 + 10 + n * w
        for dx, v, colour in ((0, float(LINES[n]), BLUE), (18, abs(BAD[n]), ORANGE)):
            s.rect(x + dx, y0 - v * h, 16, v * h, colour, colour, opacity=.65)
        s.text(x + 17, y0 + 20, n, size=14)
    s.text(x0 + 290, y0 + 46, t['number'], size=15)
    s.text(20, 28, t['size'], at='start', size=15)
    s.rect(200, 14, 16, 16, BLUE, BLUE, opacity=.65)
    s.text(224, 28, t['mayor'], at='start', size=15)
    s.rect(460, 14, 16, 16, ORANGE, ORANGE, opacity=.65)
    s.text(484, 28, t['his'], at='start', size=15)
    return s


def tree(s, boxes, links, w=208, h=68, down=118, y=14):
    """Boxes at (column, row) and arrows between them. A box with several arrows below it is a question, and each arrow is one answer."""
    at = [(350 + c * 234, y + r * down) for c, r, *_ in boxes]
    for (x, top), (_, _, title, line, *fill) in zip(at, boxes, strict=True):
        s.rect(x - w / 2, top, w, h, fill[0] if fill else SAND, INK, r=9, opacity=.18 if fill else 1)
        s.text(x, top + 29, title, bold=True)
        s.text(x, top + 51, line, size=14)
    for a, ends in links:
        x, top = at[a]
        for b in ends:
            bx, below = at[b]
            if below == top:
                side = 1 if bx > x else -1
                s.arrow(x + side * (w / 2 + 3), top + h / 2, bx - side * (w / 2 + 3), top + h / 2, INK, 2)
                continue
            s.line(x, top + h + 3, x, top + h + 22, INK, 2)
            s.line(x, top + h + 22, bx, top + h + 22, INK, 2)
            s.arrow(bx, top + h + 22, bx, below - 3, INK, 2)


def map_(t, num):
    s = Sheet(700, 214)
    a, b, c, d, e = t['road']
    tree(s, [(-1, 0, *a), (0, 0, *b), (1, 0, *c), (0, 1, *d, ORANGE), (1, 1, *e, BLUE)], [(0, [1]), (1, [2]), (2, [3, 4])])
    return s


def draw(lang, t, num):
    for i, make in enumerate((floor, slants, squeeze, known, bars, map_)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
