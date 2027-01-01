"""The seven pictures of P1 7.2, drawn from the tables and the cord in sums.py."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import HEIGHTS, PULLS, TRADED, TRUE, edges

TEXT = {
    'en': dict(
        height='height', pull='pull', all='together', before='before', after='after the trade',
        true='true table', oliver='Oliver’s table', sum='x + y', product='x · y', mean='mean price', coins='coins',
        first='place u of the first ribbon', second='place v of the second', square='thickness 1', fold='fold', twice='thickness 2', left='left ribbon X', right='right ribbon Y',
        slice='the slice at x = 0.3', edge='the marginal density 2(1 − x)', added=['height 1.4:', 'the slice', 'added up'],
        knot='one knot', diag='all the chance lies here', area=['this line has', 'the area 0'],
        road=[('The cells', 'one chance for each pair'), ('The edge', 'add up a row or a column'), ('No way back', 'a trade of four'),
              ('Two means', 'sum: edge, product: inside'), ('A thickness', 'chance is a volume'), ('A slice', 'the edge of a thickness')],
        titles=['The table of the kites. The sums at the edge can be read. In the middle is a grey spot in the form of a cat',
                'The true table and the table after a trade: 1 becomes 3, 21 becomes 19, 17 becomes 15 and 2 becomes 4. All sums stay',
                'Two tables with the same edges, and bars for the mean prices: 4.14 and 4.14 for the sum, 4.63 and 4.29 for the product',
                'A square with a diagonal is folded, and a triangle above the diagonal is left, with the double thickness',
                'The triangle with a vertical slice at x = 0.3, and under it the line 2(1 − x) with the height 1.4 at 0.3',
                'A cord with one knot for two ribbons, and a square in which only the diagonal is marked',
                'Six steps: the cells, the edge, no way back, two means, a thickness, a slice']),
    'vi': dict(
        height='cao', pull='kéo', all='tổng', before='trước', after='sau khi đổi',
        true='bảng thật', oliver='bảng của Oliver', sum='x + y', product='x · y', mean='giá trung bình', coins='xu',
        first='chỗ u của dải buộc trước', second='chỗ v của dải sau', square='dày 1', fold='gấp', twice='dày 2', left='dải bên trái X', right='dải bên phải Y',
        slice='lát ở x = 0,3', edge='hàm mật độ biên 2(1 − x)', added=['cao 1,4:', 'cả lát', 'cộng lại'],
        knot='một nút', diag='tất cả xác suất nằm ở đây', area=['đường này có', 'diện tích 0'],
        road=[('Các ô', 'mỗi cặp một xác suất'), ('Mép bảng', 'cộng một hàng, một cột'), ('Không có đường về', 'đổi ở bốn góc'),
              ('Hai kỳ vọng', 'tổng: mép, tích: ruột'), ('Độ dày', 'xác suất là thể tích'), ('Một lát', 'mép của độ dày')],
        titles=['Bảng các con diều. Các tổng ở mép còn đọc được. Ở giữa là một vết xám hình con mèo',
                'Bảng thật và bảng sau khi đổi: 1 thành 3, 21 thành 19, 17 thành 15 và 2 thành 4. Mọi tổng giữ nguyên',
                'Hai bảng cùng mép và các thanh giá trung bình: 4,14 và 4,14 cho tổng, 4,63 và 4,29 cho tích',
                'Hình vuông có đường chéo được gấp lại, còn hình tam giác phía trên đường chéo, dày gấp đôi',
                'Hình tam giác với một lát dọc ở x = 0,3, và bên dưới là đường 2(1 − x), cao 1,4 ở 0,3',
                'Sợi dây có một nút cho hai dải ruy băng, và hình vuông chỉ có đường chéo được tô đậm',
                'Sáu bước: các ô, mép bảng, không có đường về, hai kỳ vọng, độ dày, một lát']),
}


def grid(s, t, table, x, y, w=54, h=40, fill=None, hidden=False):
    """The table of the kites with its edges; the first cell has its corner at (x, y)."""
    rows, columns = edges(table)
    for i, p in enumerate(PULLS):
        s.text(x - 8, y + i * (h + 4) + h / 2 + 5, f"{t['pull']} {p}", at='end', size=14)
        for j, _ in enumerate(HEIGHTS):
            if not hidden:
                c, o = fill(i, j) if fill else (BLUE, .14)
                s.cell(x + j * (w + 4), y + i * (h + 4), w, h, table[p][j], c, o)
        s.cell(x + 3 * (w + 4) + 6, y + i * (h + 4), w, h, rows[i], SAND, 1, bold=True)
    for j, k in enumerate(HEIGHTS):
        s.text(x + j * (w + 4) + w / 2, y - 10, f"{t['height']} {k}" if j == 0 or w > 60 else k, size=14)
        s.cell(x + j * (w + 4), y + 3 * (h + 4) + 6, w, h, columns[j], SAND, 1, bold=True)
    s.text(x + 3 * (w + 4) + 6 + w / 2, y - 10, t['all'], size=14)
    s.cell(x + 3 * (w + 4) + 6, y + 3 * (h + 4) + 6, w, h, 100, SAND, 1, bold=True)
    s.text(x - 8, y + 3 * (h + 4) + 6 + h / 2 + 5, t['all'], at='end', size=14)


def cat(t, num):
    s = Sheet(700, 330)
    s.rect(60, 14, 420, 302, '#fffdf7', GREY, 1.5, 4)
    grid(s, t, TRUE, 150, 62, 70, 52, hidden=True)
    s.add(f'<g opacity=".38" fill="{INK}"><path d="M150 176C140 120 176 74 232 76C250 74 262 80 268 88L272 66L292 84C304 80 316 80 326 86L344 68L350 92C372 110 374 140 362 160C366 196 330 222 270 222C200 226 158 212 150 176Z"/></g>')
    for a, b, w in ((180, 110, 26), (250, 118, 18), (318, 112, 24), (190, 160, 20), (262, 168, 26), (330, 164, 16), (186, 200, 16), (258, 204, 22), (316, 196, 20)):
        s.path(f'M{a} {b}q{w / 2} -7 {w} 0t{w / 2} 2', stroke='#fff', width=3)
    s.add(kit.cat(590, 300, 1.9, INK, -1))
    s.path('M500 300H688', stroke='#8a6a45', width=4)
    return s


def trade(t, num):
    s = Sheet(700, 286)
    marks = {(0, 0): 2, (0, 2): -2, (2, 0): -2, (2, 2): 2}
    for k, (table, x) in enumerate(((TRUE, 74), (TRADED, 436))):
        grid(s, t, table, x, 74, 52, 40, lambda i, j: (((BLUE if marks[i, j] > 0 else ORANGE), .4) if (i, j) in marks else (BLUE, .1)))
        s.text(x + 110, 32, t['before' if k == 0 else 'after'], bold=True)
    s.arrow(322, 138, 372, 138, INK, 2)
    s.text(352, 120, '+2', size=15, bold=True)
    s.text(352, 166, '−2', size=15, bold=True)
    s.dot(334, 115, BLUE, 5)
    s.dot(334, 161, ORANGE, 5)
    return s


def prices(t, num):
    s = Sheet(700, 270)
    unit, x0 = 92, 190
    s.text(x0, 26, f"{t['mean']} ({t['coins']})", at='start', size=15)
    for k, (words, values) in enumerate(((t['sum'], (4.14, 4.14)), (t['product'], (4.63, 4.29)))):
        y = 46 + 104 * k
        s.text(24, y + 38, words, at='start', size=20, bold=True)
        for j, v in enumerate(values):
            s.bar(x0, y + 36 * j, v * unit, 28, (BLUE, ORANGE)[j], .85)
            s.text(x0 - 8, y + 36 * j + 19, t[('true', 'oliver')[j]], at='end', size=14)
            s.text(x0 + v * unit + 8, y + 36 * j + 20, num(v, 2), at='start', size=16, bold=True)
    s.line(x0, 40, x0, 226, GREY, 1.5)
    for v in range(6):
        s.line(x0 + v * unit, 226, x0 + v * unit, 232, GREY, 1.5)
        s.text(x0 + v * unit, 250, v, GREY, size=14)
    s.line(x0, 226, x0 + 5 * unit, 226, GREY, 1.5)
    return s


def fold(t, num):
    s, a = Sheet(700, 340), 210
    y = 272
    for k, x in enumerate((90, 430)):
        if k == 0:
            s.poly([(x, y), (x + a, y - a), (x, y - a)], BLUE, opacity=.18)
            s.poly([(x, y), (x + a, y - a), (x + a, y)], ORANGE, opacity=.25)
            s.rect(x, y - a, a, a, stroke=INK, width=2)
            u, v = .75, .25
            s.dot(x + u * a, y - v * a, ORANGE, 6)
            s.dot(x + v * a, y - u * a, BLUE, 6)
            s.line(x + u * a, y - v * a, x + v * a, y - u * a, GREY, 1.5, '4 5')
            s.text(x + u * a, y - v * a + 24, '(u; v)' if num(.5) == '0,5' else '(u, v)', size=15)
            s.text(x + v * a, y - u * a - 14, '(v; u)' if num(.5) == '0,5' else '(v, u)', size=15)
            s.text(x + a / 2, y - a - 14, t['square'], bold=True)
            s.text(x + a / 2, y + 48, t['first'], size=14)
            s.add(f'<text x="{x - 34}" y="{y - a / 2}" text-anchor="middle" font-size="14" fill="{INK}" transform="rotate(-90 {x - 34} {y - a / 2})">{t["second"]}</text>')
        else:
            s.rect(x, y - a, a, a, stroke=GREY, width=1, r=0)
            s.poly([(x, y), (x + a, y - a), (x, y - a)], BLUE, INK, 2, .45)
            s.dot(x + .25 * a, y - .75 * a, BLUE, 6)
            s.text(x + a / 2, y - a - 14, t['twice'], bold=True)
            s.text(x + a / 2, y + 48, t['left'], size=14)
            s.add(f'<text x="{x - 34}" y="{y - a / 2}" text-anchor="middle" font-size="14" fill="{INK}" transform="rotate(-90 {x - 34} {y - a / 2})">{t["right"]}</text>')
        s.line(x, y, x + a, y - a, INK, 2, '7 5' if k == 0 else '')
        for w, dx, dy in (('0', -10, 18), ('1', a, 20)):
            s.text(x + dx, y + dy, w, GREY, size=14)
        s.text(x - 10, y - a + 5, '1', GREY, at='end', size=14)
    s.arrow(330, 168, 372, 168, INK, 2.5)
    s.text(351, 154, t['fold'], size=15)
    return s


def slices(t, num):
    s, a, x = Sheet(700, 470), 220, 150
    y, q = 250, .3
    s.poly([(x, y), (x + a, y - a), (x, y - a)], BLUE, INK, 2, .3)
    s.rect(x + q * a - 5, y - a, 10, (1 - q) * a, ORANGE, INK, 1, opacity=.9)
    s.text(x + a + 34, y - .72 * a, t['slice'], at='start', size=16, bold=True)
    s.arrow(x + a + 28, y - .72 * a - 5, x + q * a + 10, y - .72 * a - 5, INK, 1.5, head=9)
    s.text(x + a + 34, y - .72 * a + 24, f"1 − {num(q)} = {num(1 - q)}; {t['twice']}", at='start', size=15)
    s.arrow(x, y, x + a + 24, y, GREY, 1.5, head=8)
    s.arrow(x, y, x, y - a - 20, GREY, 1.5, head=8)
    s.text(x - 10, y - a + 5, '1', GREY, at='end', size=14)
    s.text(x - 10, y + 5, '0', GREY, at='end', size=14)
    s.text(x - 14, y - a / 2, 'y', at='end', size=15, italic=True)
    b, h = 440, 70
    s.poly([(x, b), (x, b - 2 * h), (x + a, b)], BLUE, INK, 2, .15)
    s.line(x + q * a, b, x + q * a, b - 1.4 * h, ORANGE, 6)
    s.line(x + q * a, y + 4, x + q * a, b - 1.4 * h - 6, ORANGE, 1.5, '4 5')
    s.arrow(x, b, x + a + 24, b, GREY, 1.5, head=8)
    s.arrow(x, b, x, b - 2 * h - 20, GREY, 1.5, head=8)
    for v in (1, 2):
        s.text(x - 10, b - v * h + 5, v, GREY, at='end', size=14)
    for v in (0, q, 1):
        s.text(x + v * a, b + 20, num(v), size=14)
    s.text(x + a + 34, b + 5, 'x', at='start', size=15, italic=True)
    s.text(x + a + 34, b - 110, t['edge'], at='start', size=16, bold=True)
    s.text(x + a + 34, b - 86, ' '.join(t['added']), at='start', size=15)
    s.arrow(x + a + 28, b - 91, x + q * a + 10, b - 91, INK, 1.5, head=9)
    return s


def knot(t, num):
    s, a = Sheet(700, 290), 200
    s.line(40, 150, 330, 150, INK, 4)
    s.text(40, 178, '0', size=14)
    s.text(330, 178, num(1) + ' m', size=14)
    for dx, c in ((-14, BLUE), (14, ORANGE)):
        s.path(f'M170 150q{dx * 1.4} 30 {dx} 62q{-dx * .4} 20 {dx * 1.2} 46', stroke=c, width=7)
    s.dot(170, 150, INK, 9)
    s.text(170, 128, t['knot'], size=16, bold=True)
    x, y = 440, 240
    s.rect(x, y - a, a, a, SAND, GREY, 1.5)
    s.line(x, y, x + a, y - a, ORANGE, 5)
    s.add(f'<text x="{x + a / 2 - 14}" y="{y - a / 2 - 14}" text-anchor="middle" font-size="15" font-weight="600" fill="{INK}" transform="rotate(-45 {x + a / 2 - 14} {y - a / 2 - 14})">{t["diag"]}</text>')
    for i, part in enumerate(t['area']):
        s.text(x + .7 * a, y - .28 * a + 21 * i, part, size=15)
    s.text(x + a / 2, y + 38, t['left'], size=14)
    s.text(x - 14, y - a / 2, 'Y', at='end', size=15, italic=True)
    s.text(x - 8, y + 18, '0', GREY, size=14)
    s.text(x + a, y + 20, '1', GREY, size=14)
    s.text(x - 10, y - a + 5, '1', GREY, at='end', size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((cat, trade, prices, fold, slices, knot, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
