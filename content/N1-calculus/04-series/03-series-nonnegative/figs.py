"""The seven pictures of N1 4.3, drawn from the two bills, the room and the ratios in sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CEILING, RATIOS, SLABS, neighbour, slab

GREEN = '#398d76'
TEXT = {
    'en': dict(
        side='side, m', cost='coins', lines='lines paid', coins='total, coins', ceiling='a ceiling', line='line', us='Dolsemm', them='the baker', each='coins on this line',
        none='1/n: no total', half='1/(2n): no total', sq='1/n²: a total', long='2 m', wide='1 m', ratio='ratio', item='line n',
        road=[('No minus lines', 'a ceiling is enough'), ('Lay two bills', 'compare line by line'), ('Any other way', 'nothing follows'),
              ('Below a good bill', 'there is a total'), ('The ratio goes to c > 0', 'both have one, or neither'), ('Above a bad bill', 'there is no total')],
        titles=['Square slabs with sides 1, 1/2, 1/3, 1/4 and 1/5, with their costs 1, 1/4, 1/9, 1/16 and 1/25 below',
                'Twenty dots that rise more and more slowly towards about 1.6. A dashed line is at the height 2',
                'Pairs of bars for the lines 1 to 6. The bar of the baker is higher in each pair after the first',
                'Three rows of dots. The upper one belongs to 1/n and rises, the middle one to 1/(2n), and one for 1/n squared becomes flat',
                'A rectangle 2 long and 1 high with the slabs in columns of the widths 1, 1/2, 1/4, 1/8, 1/16',
                'Dots that go to the height 2 and lie between dashed lines at 1 and 3',
                'Two bills are compared line by line, and four arrows lead to the answers. Below a bill with a total there is a total, above one without a total there is none, with a ratio that goes to a positive number both have one or neither, and any other way nothing follows']),
    'vi': dict(
        side='cạnh, m', cost='giá, đồng', lines='số dòng đã trả', coins='tổng riêng, đồng', ceiling='một cái trần', line='dòng', us='bác Dolsemm', them='ông hàng xóm', each='số đồng ở dòng này',
        none='1/n: không có tổng', half='1/(2n): không có tổng', sq='1/n²: có tổng', long='2 m', wide='1 m', ratio='tỉ số', item='dòng n',
        road=[('Không có dòng âm', 'có trần là có tổng'), ('Đặt hai tờ cạnh nhau', 'so từng dòng'), ('Các kiểu so khác', 'chưa biết được gì'),
              ('Dưới tờ có tổng', 'thì cũng có tổng'), ('Tỉ số tiến về c > 0', 'cùng có, hoặc cùng không'), ('Trên tờ không có tổng', 'thì cũng không có')],
        titles=['Các phiến đá vuông cạnh 1, 1/2, 1/3, 1/4 và 1/5, bên dưới là giá 1, 1/4, 1/9, 1/16 và 1/25',
                'Hai mươi chấm lên chậm dần tới khoảng 1,6. Đường đứt nét nằm ở mức 2',
                'Từng cặp cột cho dòng 1 đến dòng 6. Sau cặp đầu, cột của ông hàng xóm lúc nào cũng cao hơn',
                'Ba dãy chấm. Dãy trên cùng là 1/n và cứ lên, dãy giữa là 1/(2n), còn dãy của 1/n bình phương nằm ngang dần',
                'Hình chữ nhật dài 2 cao 1, các phiến đá xếp thành cột rộng 1, 1/2, 1/4, 1/8, 1/16',
                'Các chấm tiến về mức 2 và nằm giữa hai đường đứt nét ở mức 1 và 3',
                'So hai tờ hóa đơn theo từng dòng, bốn mũi tên dẫn đến bốn câu trả lời. Dưới tờ có tổng thì có tổng, trên tờ không có tổng thì không có, tỉ số tiến về một số dương thì cùng có hoặc cùng không, các kiểu khác thì chưa biết gì']),
}


def frac(q):
    return str(q)


def shop(t, num):
    s = Sheet(700, 270)
    x, base, u = 90, 190, 165
    s.text(20, base + 28, t['side'], at='start', size=15, bold=True)
    s.text(20, base + 56, t['cost'], at='start', size=15, bold=True)
    for n in range(1, 7):
        w = u / n
        s.rect(x, base - w, w, w, '#cfc9bb' if n % 2 else SAND, INK, 1.6)
        s.text(x + w / 2, base + 28, '1' if n == 1 else f'1/{n}', size=15)
        s.text(x + w / 2, base + 56, frac(slab(n)), ORANGE, size=16, bold=True)
        x += w + 26
    s.text(x + 6, base + 28, '...', at='start', size=16)
    s.text(x + 6, base + 56, '...', at='start', size=16)
    return s


def ceiling(t, num):
    s = Sheet(700, 320)
    x0, y0, w, h = 80, 260, 28, 100
    for v in (0.5, 1, 1.5):
        s.line(x0, y0 - v * h, x0 + 590, y0 - v * h, PALE, 1)
    for v in (0, 0.5, 1, 1.5, 2):
        s.text(x0 - 10, y0 - v * h + 5, num(v), at='end', size=14)
    s.line(x0, y0, x0 + 590, y0, INK, 1.5)
    s.line(x0, y0, x0, 40, INK, 1.5)
    s.line(x0, y0 - CEILING * h, x0 + 590, y0 - CEILING * h, ORANGE, 2.5, '7 5')
    s.text(x0 + 580, y0 - CEILING * h - 10, t['ceiling'], ORANGE, 'end', 15, True)
    for n, v in enumerate(SLABS, 1):
        s.dot(x0 + n * w, y0 - v * h, BLUE, 5)
        if n in (1, 5, 10, 15, 20):
            s.text(x0 + n * w, y0 + 20, n, size=14)
    s.text(x0 + 295, y0 + 44, t['lines'], size=15)
    s.text(20, 26, t['coins'], at='start', size=15)
    return s


def two_bills(t, num):
    s = Sheet(700, 310)
    x0, y0, w, h = 70, 240, 100, 180
    s.line(x0 - 20, y0, x0 + 6 * w, y0, INK, 1.5)
    for n in range(1, 7):
        a, b = slab(n), neighbour(n)
        x = x0 + (n - 1) * w
        s.rect(x, y0 - float(a) * h, 34, float(a) * h, BLUE, INK, 1, opacity=.8)
        s.rect(x + 40, y0 - float(b) * h, 34, float(b) * h, ORANGE, INK, 1, opacity=.75)
        s.text(x + 17, y0 - float(a) * h - 8, frac(a), BLUE, size=14, bold=True)
        s.text(x + 57, y0 - float(b) * h - 8, frac(b), ORANGE, size=14, bold=True)
        s.text(x + 37, y0 + 20, n, size=15)
    s.text(x0 + 2.9 * w, y0 + 46, t['line'], size=15)
    s.rect(380, 24, 18, 18, BLUE, INK, 1, opacity=.8)
    s.text(406, 39, t['us'], at='start', size=15)
    s.rect(380, 52, 18, 18, ORANGE, INK, 1, opacity=.75)
    s.text(406, 67, t['them'], at='start', size=15)
    s.text(20, 24, t['each'], at='start', size=15)
    return s


def three(t, num):
    s = Sheet(700, 330)
    x0, y0, w, h = 60, 275, 10, 50
    for v in range(1, 5):
        s.line(x0, y0 - v * h, x0 + 41 * w, y0 - v * h, PALE, 1)
        s.text(x0 - 10, y0 - v * h + 5, v, at='end', size=14)
    s.line(x0, y0, x0 + 41 * w, y0, INK, 1.5)
    s.line(x0, y0, x0, 40, INK, 1.5)
    a = b = c = 0
    for n in range(1, 41):
        a, b, c = a + 1 / n, b + .5 / n, c + 1 / n ** 2
        for v, colour in ((a, ORANGE), (b, GREEN), (c, BLUE)):
            s.dot(x0 + n * w, y0 - v * h, colour, 3.2)
        if n % 10 == 0:
            s.text(x0 + n * w, y0 + 20, n, size=14)
    for v, colour, name in ((a, ORANGE, t['none']), (b + .08, GREEN, t['half']), (c - .12, BLUE, t['sq'])):
        s.text(x0 + 41 * w + 10, y0 - v * h + 5, name, colour, 'start', 15, True)
    s.text(x0 + 20 * w, y0 + 43, t['lines'], size=15)
    s.text(20, 26, t['coins'], at='start', size=15)
    return s


def room(t, num):
    s = Sheet(700, 372)
    x0, top, u = 70, 20, 290
    s.rect(x0, top, 2 * u, u, '#fff', INK, 2.5)
    x = x0
    colours = ['#cfc9bb', SAND, '#cfdcea', '#f3dcc6', '#cde2da', '#dddddd']
    for k in range(6):
        y = top + u
        width = u / 2 ** k
        for j in range(2 ** k, 2 ** (k + 1)):
            a = u / j
            y -= a
            s.rect(x, y, a, a, colours[k], INK, 1.4 if k < 4 else .6)
            if j < 8:
                s.text(x + a / 2, y + a / 2 + 6, '1' if j == 1 else f'1/{j}', size=22 if j == 1 else 18 if j < 4 else 14, bold=j < 4)
        if k:
            s.line(x, top, x, top + u, GREY, 1, '4 4')
        x += width
    s.size(x0, top + u + 18, x0 + 2 * u, top + u + 18, t['long'], gap=18)
    s.text(x0 - 12, top + u / 2, t['wide'], at='end', size=15)
    return s


def alike(t, num):
    s = Sheet(700, 300)
    x0, y0, w, h = 80, 240, 28, 62
    for v, colour in ((1, ORANGE), (2, GREY), (3, ORANGE)):
        s.line(x0, y0 - v * h, x0 + 590, y0 - v * h, colour, 2, '' if v == 2 else '7 5')
    for v in range(4):
        s.text(x0 - 10, y0 - v * h + 5, v, at='end', size=14)
    s.line(x0, y0, x0 + 590, y0, INK, 1.5)
    s.line(x0, y0, x0, 40, INK, 1.5)
    for n, v in enumerate(RATIOS, 1):
        s.dot(x0 + n * w, y0 - v * h, BLUE, 5)
        if n in (1, 5, 10, 15, 20):
            s.text(x0 + n * w, y0 + 20, n, size=14)
    s.text(x0 + 295, y0 + 44, t['item'], size=15)
    s.text(20, 26, t['ratio'], at='start', size=15)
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
    a, b, c, d, e, g = t['road']
    tree(s, [(-1, 0, *a), (0, 0, *b), (1, 0, *c), (-1, 1, *d, BLUE), (0, 1, *e), (1, 1, *g, ORANGE)], [(0, [1]), (1, [2, 3, 4, 5])])
    return s


def draw(lang, t, num):
    for i, make in enumerate((shop, ceiling, two_bills, three, room, alike, map_)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
