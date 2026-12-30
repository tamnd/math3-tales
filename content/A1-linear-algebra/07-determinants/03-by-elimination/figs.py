"""The eight pictures of A1 7.3, drawn from the two stores, the field and the race."""
from math import log10

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import BOX, FIELD, FIELD2, FIELD3, RACE, SECOND, SECOND1, SECOND2, SECOND3, STAIRS, STEP1, STEP2, STORE, TIDY, formula, work

GRASS, STRAW, GREEN = '#7fa65a', '#e3bd62', '#4f8a3c'
TEXT = {
    'en': dict(first='first edge', second='second edge', third='third edge', east='east', north='north', up='up', cart='one cart, 1 cubic metre', ask='How many carts?', area='area', carts='4 carts', two='2 carts',
               row='row', price='the sign turns', swap='exchange', first2='rows 1 and 2', size='size', long='steps of the long formula', short='steps of elimination', one='1', thousand='thousand', million='million', big=['10⁹', '10¹²', '10¹⁵', '10¹⁸', '10²¹'],
               stairs='stairs', push='push', times=['1 push', '2 more', '3 more'],
               road=[('Three edges', 'in three rows'), ('Push', 'to make zeros'), ('Exchange', 'only if a stair is 0'), ('Multiply', 'stair by stair'), ('The volume', 'with every price')],
               titles=['A crooked store with the edges (2, 1, 1), (4, 3, 3) and (2, 2, 4), and a cart that holds one cubic metre',
                       'A field with the sides (2, 1) and (1, 3), then with an upright second side, then a rectangle, 2 by 2.5. The area is 5 each time',
                       'Three pushes change the matrix of the store into a matrix with zeros below the diagonal 2, 1, 2',
                       'The store after no push, one push, three pushes and all pushes. The last one is an upright box, 2 by 1 by 2',
                       'The store with the third edge (2, 2, 4) holds 4 carts. With the edge (1, 1, 2) it holds 2 carts',
                       'Rows 1 and 2 of the second matrix change places and a minus sign appears. Two pushes give the stairs 1, 2, 2',
                       'Bars for the sizes 3, 5, 10 and 20. The long formula grows from 17 to more than 10 to the power 19, elimination from 15 to 5,149',
                       'Five steps: three edges, push, exchange only if a stair is 0, multiply, the volume']),
    'vi': dict(first='cạnh thứ nhất', second='cạnh thứ hai', third='cạnh thứ ba', east='đông', north='bắc', up='cao', cart='một xe, 1 mét khối', ask='Mấy xe thóc?', area='diện tích', carts='4 xe', two='2 xe',
               row='hàng', price='dấu đổi', swap='đổi chỗ', first2='hàng 1 và 2', size='cỡ', long='số phép tính của công thức dài', short='số phép tính khi khử', one='1', thousand='nghìn', million='triệu', big=['10⁹', '10¹²', '10¹⁵', '10¹⁸', '10²¹'],
               stairs='bậc thang', push='đẩy', times=['đẩy 1 lần', 'thêm 2 lần', 'thêm 3 lần'],
               road=[('Ba cạnh', 'viết thành ba hàng'), ('Đẩy', 'để có số 0'), ('Đổi chỗ', 'chỉ khi có bậc bằng 0'), ('Nhân', 'từng bậc thang'), ('Thể tích', 'tính đủ mọi giá')],
               titles=['Kho thóc nghiêng có ba cạnh (2, 1, 1), (4, 3, 3) và (2, 2, 4), bên cạnh là chiếc xe chứa một mét khối',
                       'Mảnh ruộng có hai cạnh (2, 1) và (1, 3), rồi cạnh thứ hai đứng thẳng, rồi thành hình chữ nhật 2 nhân 2,5. Diện tích luôn bằng 5',
                       'Ba lần đẩy biến ma trận của kho thành ma trận có số 0 dưới đường chéo chính 2, 1, 2',
                       'Kho lúc chưa đẩy, sau một lần, sau ba lần và sau mọi lần đẩy. Cuối cùng là cái hộp thẳng 2 nhân 1 nhân 2',
                       'Kho có cạnh thứ ba (2, 2, 4) chứa 4 xe. Kho có cạnh thứ ba (1, 1, 2) chỉ chứa 2 xe',
                       'Hàng 1 và hàng 2 của ma trận thứ hai đổi chỗ và hiện ra dấu trừ. Hai lần đẩy cho bậc thang 1, 2, 2',
                       'Các thanh cho cỡ 3, 5, 10 và 20. Công thức dài tăng từ 17 lên hơn 10 mũ 19, phép khử từ 15 lên 5149',
                       'Năm bước: ba cạnh, đẩy, chỉ đổi chỗ khi có bậc bằng 0, nhân, thể tích']),
}


def space(x0, y0, k):
    """East goes to the right, north goes back, up goes up."""
    return lambda x, y, z: (x0 + k * (x + .35 * float(y)), y0 - k * (z + .3 * float(y)))


def body(s, at, rows, width=3.5):
    u, v, w = ([float(c) for c in r] for r in rows)

    def p(i, j, k):
        return at(*[i * a + j * b + k * c for a, b, c in zip(u, v, w, strict=True)])
    for face in (((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)), ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), ((0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1)),
                 ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)), ((0, 1, 0), (1, 1, 0), (1, 1, 1), (0, 1, 1)), ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1))):
        s.poly([p(*c) for c in face], STRAW, INK, 1.2, .22)
    for corner, colour in (((1, 0, 0), BLUE), ((0, 1, 0), ORANGE), ((0, 0, 1), GREEN)):
        s.arrow(*p(0, 0, 0), *p(*corner), colour, width, head=12)


def store(t, num):
    s = Sheet(700, 360)
    body(s, space(40, 335, 31), STORE, 4)
    s.text(430, 34, t['ask'], bold=True, size=19, at='start')
    for i, (row, colour, word) in enumerate(zip(STORE, (BLUE, ORANGE, GREEN), (t['first'], t['second'], t['third']), strict=True)):
        s.rect(400, 62 + 28 * i, 16, 5, colour)
        s.text(424, 69 + 28 * i, word, at='start', size=16)
        s.text(560, 69 + 28 * i, f'({row[0]}, {row[1]}, {row[2]})', at='start', size=16)
    x, y = 300, 330
    at = space(x, y, 42)
    for p, word, where in (((1, 0, 0), t['east'], 'start'), ((0, 1.6, 0), t['north'], 'start'), ((0, 0, 1), t['up'], 'middle')):
        px, py = at(*p)
        s.arrow(x, y, px, py, INK, 2, head=9)
        s.text(px + (0 if where == 'middle' else 5), py + (-6 if where == 'middle' else 4), word, at=where, size=14)
    s.rect(505, 225, 92, 52, STRAW, INK, 2, 3)
    s.poly([(505, 225), (530, 205), (572, 205), (597, 225)], STRAW, INK, 2, .7)
    s.line(597, 262, 650, 250, kit.WOOD, 5)
    for cx in (528, 574):
        s.ring(cx, 286, 15, 15, INK, 3, None)
        s.dot(cx, 286, INK, 3)
    s.text(551, 328, t['cart'], size=15)
    s.add(kit.cat(455, 300, .7))
    return s


def field(t, num):
    s, k = Sheet(700, 300), 46
    names = ((40, FIELD, '(2, 1)', '(1, 3)'), (285, FIELD2, '(2, 1)', f'(0, {num(2.5)})'), (515, FIELD3, '(2, 0)', f'(0, {num(2.5)})'))
    if num(2.5) == '2,5':
        names = ((40, FIELD, '(2, 1)', '(1, 3)'), (285, FIELD2, '(2, 1)', '(0; 2,5)'), (515, FIELD3, '(2, 0)', '(0; 2,5)'))
    for x0, (u, v), a, b in names:
        u, v = [float(c) for c in u], [float(c) for c in v]

        def at(x, y, x0=x0):
            return x0 + x * k, 232 - y * k
        s.line(x0 - 12, 232, x0 + 3.2 * k, 232, GREY, 1.2)
        s.line(x0, 244, x0, 232 - 4.1 * k, GREY, 1.2)
        s.poly([at(0, 0), at(*u), at(u[0] + v[0], u[1] + v[1]), at(*v)], GRASS, GRASS, 1.5, .35)
        s.arrow(*at(0, 0), *at(*u), BLUE, 4, head=13)
        s.arrow(*at(0, 0), *at(*v), ORANGE, 4, head=13)
        s.text(at(*u)[0] + 8, at(*u)[1] + (20 if u[1] else -10), a, at='start', size=15)
        s.text(at(*v)[0] + (4 if v[0] else -8), at(*v)[1] - (12 if v[0] else 2), b, at='end', size=15)
        s.text(x0 + 1.2 * k, 266, f"{t['area']} 5", bold=True)
    for x in (222, 452):
        s.arrow(x, 185, x + 38, 185, INK, 3.5, head=13)
        s.text(x + 18, 173, t['push'], size=15)
    for x, colour, word in ((180, BLUE, t['first']), (380, ORANGE, t['second'])):
        s.rect(x, 286, 16, 5, colour)
        s.text(x + 24, 293, word, at='start', size=15)
    return s


def chain(s, mats, steps, y, w, gap, x=8, h=36, signs=(), first=()):
    """Matrices in a row, with the step over each arrow. A sign may stand before a matrix."""
    for i, m in enumerate(mats):
        changed = first[i] if first else None

        def fill(a, b, m=m, i=i, changed=changed):
            if i == len(mats) - 1 and a == b:
                return ORANGE, .35
            if a > b and m[a][b] == 0 and changed is None:
                return BLUE, .16
            return ('#ffffff', 0) if changed is None or a not in changed else (STRAW, .5)
        s.matrix(x, y, [[str(int(c)).replace('-', '−') for c in r] for r in m], w, h, fill)
        x += 3 * w
        if i < len(steps):
            one, two = steps[i]
            s.text(x + gap / 2, y - 34, one, size=15, bold=True)
            s.text(x + gap / 2, y - 15, two, size=15)
            minus = signs and signs[i]
            s.arrow(x + 10, y + 1.5 * h, x + gap - (28 if minus else 10), y + 1.5 * h, INK, 3, head=11)
            if minus:
                s.text(x + gap - 16, y + 1.5 * h + 7, '−', size=22, bold=True)
            x += gap


def pushes(t, num):
    s, r = Sheet(700, 230), t['row']
    chain(s, (STORE, STEP1, STEP2, STAIRS), ((f'{r} 2', f'− 2 × {r} 1'), (f'{r} 3', f'− {r} 1'), (f'{r} 3', f'− {r} 2')), 66, 36, 72, 14)
    s.text(620, 212, '2 × 1 × 2 = 4', bold=True, size=17)
    s.rect(8, 198, 16, 16, BLUE, opacity=.16)
    s.text(32, 212, '0', bold=True)
    s.rect(500, 198, 16, 16, ORANGE, opacity=.35)
    s.text(490, 212, t['stairs'], at='end', size=15)
    return s


def crooked(t, num):
    s, k = Sheet(700, 310), 23
    for x0, rows in ((10, STORE), (300, STEP1), (490, STAIRS), (628, BOX)):
        body(s, space(x0, 265, k), rows, 3.5)
        s.text(x0 + (90 if x0 < 100 else 40 if x0 < 590 else 28), 298, t['carts'], bold=True)
    for x, word in zip((240, 436, 590), t['times'], strict=True):
        s.arrow(x - 18, 225, x + 20, 225, INK, 3, head=11)
        s.text(x, 212, word, size=14)
    return s


def halved(t, num):
    s = Sheet(700, 330)
    for x0, rows, word in ((20, STORE, t['carts']), (385, TIDY, t['two'])):
        body(s, space(x0, 290, 27), rows, 4)
        s.text(x0 + 150, 318, word, bold=True, size=18)
    for x0, y, word in ((104, 158, '(2, 2, 4)'), (412, 218, '(1, 1, 2)')):
        s.text(x0 - 12, y, word, at='end' if x0 < 300 else 'middle', size=15, colour=GREEN, bold=True)
    s.arrow(315, 180, 370, 180, INK, 4, head=14)
    s.text(342, 162, '× ½', size=17, bold=True)
    s.rect(270, 306, 16, 5, GREEN)
    s.text(294, 314, t['third'], at='start', size=15)
    return s


def second(t, num):
    s, r = Sheet(700, 230), t['row']
    chain(s, (SECOND, SECOND1, SECOND2, SECOND3), ((t['swap'], t['first2']), (f'{r} 3', f'− 2 × {r} 1'), (f'{r} 3', f'+ {r} 2')), 66, 36, 72, 14, signs=(1, 1, 1),
          first=((0, 1), (0, 1), None, None))
    s.text(158, 212, t['price'], size=15)
    s.text(692, 212, 'det B = −(1 × 2 × 2) = −4', bold=True, size=17, at='end')
    return s


def race(t, num):
    s, k, x0 = Sheet(700, 380), 28, 80
    for e in range(0, 22, 3):
        x = x0 + e * k
        s.line(x, 30, x, 318, GREY, 1, '3 5')
        s.text(x, 340, (t['one'], t['thousand'], t['million'], *t['big'])[e // 3], size=14)
    for i, n in enumerate(RACE):
        y = 38 + i * 70
        s.text(66, y + 31, f"{t['size']} {n}" if i == 0 else str(n), at='end', bold=True, size=16)
        for value, colour, dy in ((formula(n), ORANGE, 0), (work(n), BLUE, 25)):
            s.rect(x0, y + dy, log10(value) * k, 21, colour, opacity=.75)
            word = f'{value:,}' if num(2.5) == '2.5' else (f'{value:,}'.replace(',', '\u00a0') if value > 9999 else str(value))
            if value > 1e15:
                s.text(x0 + log10(value) * k - 10, y + dy + 16, word, at='end', size=15, bold=True, colour='#ffffff')
            else:
                s.text(x0 + log10(value) * k + 8, y + dy + 16, word, at='start', size=15)
    for x, colour, word in ((80, ORANGE, t['long']), (400, BLUE, t['short'])):
        s.rect(x, 358, 16, 12, colour, opacity=.75)
        s.text(x + 24, 369, word, at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (store, field, pushes, crooked, halved, second, race, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
