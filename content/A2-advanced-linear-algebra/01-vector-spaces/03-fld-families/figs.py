"""The seven pictures of A2 1.3: jars and a basket, lists of ones, two bills, stairs of powers, four curves, tails of lists, the road."""
from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ORDER, STAIRS, four, pack

POWERS = ['1', 'x', 'x²', 'x³', 'x⁴', 'x⁵', 'x⁶', 'x⁷']
WOOD = '#8a6a45'
TEXT = {
    'en': dict(
        order='the order', basket='the basket', jars='{} jars', bill='bill', amounts='amounts of', less='less the row above',
        value='value', mix=['2 of the ones, some e₁, e₂', '−1 of the ones, some e₁'], wanted='the next order',
        road=[('A small basket', 'finitely many jars'), ('One of each', 'then only zeros'), ('Reach all', 'the span'),
              ('One bill only', 'independent'), ('A basis', 'both, and a choice'), ('One more jar?', 'never enough of them')],
        titles=['Eight jars on a shelf with the labels 1, x, x² to x⁷, the shelf goes on. Below a basket with three jars and the amounts 3, −1 and 2, and Oliver beside it',
                'Four rows of cells. In the first all are full. In the others the first 3, 23 and 43 are full, and the rest is empty',
                'A basket with 1 + x. On the left a bill with one jar 1 and one jar x, on the right a bill with one jar 1 + x',
                'A table of rows 1; 1, 1; 1, 1, 1; 1, 1, 1, 1, and beside it the differences, each with a single 1',
                'Four curves between x = 0 and x = 1: one falls from 1 to 0, two have a hill in the middle, one rises from 0 to 1',
                'Three rows of numbers: 5, 0, 2, 2, 2, 2, 2; then 3, −1, −1, −1, −1, −1, −1; then 1, 2, 3, 4, 5, 6, 7',
                'Six steps: a small basket, one of each, reach all, one bill only, a basis, one more jar']),
    'vi': dict(
        order='đơn đặt', basket='cái giỏ', jars='{} lọ', bill='hóa đơn', amounts='lượng của', less='trừ hàng ngay trên',
        value='giá trị', mix=['2 phần toàn số 1, thêm e₁, e₂', '−1 phần toàn số 1, thêm e₁'], wanted='đơn kế tiếp',
        road=[('Giỏ nhỏ xíu', 'hữu hạn lọ'), ('Mỗi thứ một lọ', 'sau đó toàn số 0'), ('Với tới tất cả', 'không gian sinh'),
              ('Chỉ một hóa đơn', 'độc lập tuyến tính'), ('Cơ sở', 'cả hai, và tùy ta chọn'), ('Thêm lọ nữa?', 'chẳng bao giờ đủ')],
        titles=['Tám cái lọ trên kệ, nhãn ghi 1, x, x² tới x⁷, kệ còn kéo dài. Bên dưới là cái giỏ có ba lọ với các lượng 3, −1 và 2, cạnh đó là Oliver',
                'Bốn hàng ô. Hàng đầu mọi ô đều tô kín. Ở các hàng sau chỉ 3, 23 và 43 ô đầu được tô, phần còn lại để trống',
                'Cái giỏ đựng 1 + x. Bên trái là hóa đơn gồm một lọ 1 và một lọ x, bên phải là hóa đơn gồm một lọ 1 + x',
                'Bảng gồm các hàng 1; 1, 1; 1, 1, 1; 1, 1, 1, 1, bên cạnh là các hiệu, mỗi hiệu chỉ có một số 1',
                'Bốn đường cong giữa x = 0 và x = 1: một đường đi từ 1 xuống 0, hai đường nhô lên ở giữa, một đường đi từ 0 lên 1',
                'Ba hàng số: 5, 0, 2, 2, 2, 2, 2; rồi 3, −1, −1, −1, −1, −1, −1; rồi 1, 2, 3, 4, 5, 6, 7',
                'Sáu bước: giỏ nhỏ xíu, mỗi thứ một lọ, với tới tất cả, chỉ một hóa đơn, cơ sở, thêm lọ nữa']),
}


def jar(s, x, y, label, w=52, h=54, colour=SAND):
    """A jar with its foot at y and its label."""
    s.rect(x - w / 2, y - h, w, h, colour, INK, 1.8, 8)
    s.rect(x - w / 2 + 5, y - h - 8, w - 10, 9, WOOD, INK, 1.5, 2)
    s.rect(x - w / 2 + 4, y - h + 14, w - 8, 25, '#fff', r=3)
    s.text(x, y - h + 32, label, bold=True)


def basket(s, x, y, w, h):
    """A basket with its foot at y, drawn before the things that lie in it."""
    s.path(f'M{x - w / 2} {y - h}C{x - w / 2} {y - h - 118} {x + w / 2} {y - h - 118} {x + w / 2} {y - h}', stroke=WOOD, width=6)
    s.poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 - 22, y), (x - w / 2 + 22, y)], '#d9b98a', INK, 2)
    for k in (1, 2):
        s.line(x - w / 2 + 7 * k, y - h + k * h / 3, x + w / 2 - 7 * k, y - h + k * h / 3, WOOD, 2)


def shelf(t, num):
    s = Sheet(700, 330)
    for k, name in enumerate(POWERS):
        jar(s, 52 + 80 * k, 92, name, colour='#f3dcc0' if k < 5 and ORDER[k] else SAND)
    s.rect(12, 92, 640, 10, WOOD, INK, 1.5)
    s.line(652, 97, 692, 97, WOOD, 8, '4 12')
    for k, x in ((0, 306), (1, 370), (4, 434)):
        s.arrow(52 + 80 * k, 110, x, 170, ORANGE, 2, '6 5')
    basket(s, 370, 312, 250, 74)
    for k, x in ((0, 306), (1, 370), (4, 434)):
        jar(s, x, 238, POWERS[k], colour='#f3dcc0')
        s.dot(x, 278, ORANGE, 17, num(ORDER[k]))
    s.text(520, 282, t['basket'], at='start')
    s.add(person('oliver', 160, 316, 1.0, 1, 40))
    return s


def ones(t, num):
    s = Sheet(700, 236)
    for r, n in enumerate((None, 3, 23, 43)):
        y = 22 + r * 54
        s.text(12, y + 20, t['order'] if n is None else t['jars'].format(n), at='start', bold=True)
        for k in range(52):
            full = n is None or k < n
            s.rect(108 + 10.8 * k, y, 9, 28, (BLUE if n is None else ORANGE) if full else '#fff', None if full else '#c9c3b5', 1)
        s.text(684, y + 19, '...', GREY, bold=True)
        if n:
            s.text(108 + 10.8 * (n + 52) / 2, y + 43, '0, 0, 0, ...', GREY, size=14)
    return s


def bills(t, num):
    s = Sheet(700, 270)
    basket(s, 350, 250, 170, 66)
    s.text(350, 224, '1 + x', size=22, bold=True)
    for x, lines, side in ((104, (('1', 1), ('x', 1)), 1), (596, (('1 + x', 1),), -1)):
        s.rect(x - 90, 20, 180, 204, '#fff', INK, 1.8, 4)
        s.text(x, 46, t['bill'], bold=True)
        s.line(x - 74, 58, x + 74, 58, GREY, 1.2)
        for k, (name, a) in enumerate(lines):
            jar(s, x - 26, 134 + 78 * k, name, w=64, h=50)
            s.text(x + 26, 114 + 78 * k, f'× {a}', at='start', size=18)
        s.arrow(x + side * 96, 160, 350 - side * 98, 196, BLUE, 2.5)
    return s


def stairs(t, num):
    s = Sheet(700, 290)
    for left, single in ((150, False), (460, True)):
        for j, name in enumerate(POWERS[:4]):
            s.text(left + 24 + 53 * j, 44, name, GREY, bold=True)
        for i in range(4):
            row = [(STAIRS[i] + (0,) * 4)[j] for j in range(4)]
            if single and i:
                row = pack((-1, 1), [STAIRS[i - 1] + (0,) * (4 - i), STAIRS[i] + (0,) * (3 - i)])
            for j, a in enumerate(row):
                s.cell(left + 53 * j, 58 + 53 * i, 48, 48, a, ORANGE if a else PALE, .35 if a else .5, INK if a else GREY, bold=bool(a))
    for i, name in enumerate(('1', '1 + x', '1 + x + x²', '1 + x + x² + x³')):
        s.text(140, 88 + 53 * i, name, at='end')
    for i in range(1, 4):
        s.arrow(372, 82 + 53 * i, 448, 82 + 53 * i, BLUE, 2.5)
    s.text(254, 24, t['amounts'], size=14)
    s.text(564, 24, t['less'], BLUE, size=15, bold=True)
    return s


def curves(t, num):
    s = Sheet(700, 330)
    p = s.plane(110, 280, 500, (0, 1), (0, 1), unit_y=230, names=('x', t['value']))
    for k in range(1, 10):
        s.line(*p(k / 10, 0), *p(k / 10, 1), PALE, 1)
    s.text(p(.5, 0)[0], 300, num(.5), GREY, size=14)
    xs = [k / 50 for k in range(51)]
    names = (('(1 − x)³', .21, .7), ('3x(1 − x)²', .34, .52), ('3x²(1 − x)', .66, .52), ('x³', .87, .8))
    for k, (name, x, y) in enumerate(names):
        colour = (BLUE, ORANGE)[k % 2]
        s.curve([p(x, four(x)[k]) for x in xs], colour, 3)
        s.text(*p(x, y), name, colour, bold=True)
    return s


def tails(t, num):
    s = Sheet(700, 262)
    size = 7
    single = [tuple(int(i == k) for i in range(size)) for k in range(2)]
    rows = [pack((3, -2, 2), [*single, (1,) * size]), pack((4, 0, -1), [*single, (1,) * size]), tuple(range(1, size + 1))]
    for r, (name, row) in enumerate(zip([*t['mix'], t['wanted']], rows, strict=True)):
        y = 34 + r * 82
        s.text(14, y - 9, name, at='start', size=15, bold=r == 2)
        for k, a in enumerate(row):
            steady = r < 2 and k >= 2 - r
            s.cell(14 + 88 * k, y, 82, 40, num(a), BLUE if steady else ORANGE if r == 2 else PALE, .22 if steady or r == 2 else .8, bold=steady or r == 2)
        s.text(662, y + 25, '...', GREY, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((shelf, ones, bills, stairs, curves, tails, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
