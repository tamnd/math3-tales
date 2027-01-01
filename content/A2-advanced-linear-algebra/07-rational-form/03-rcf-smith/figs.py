"""The pictures of A2 7.3, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ALICE, FIRST_WAY, KNOCKS, OLIVER, SIX_WAY

TEXT = {
    'en': dict(
        go=[['row 2 minus', '3 times row 1'], ['column 2 minus', '2 times column 1']], back=[['row 2 plus', '3 times row 1'], ['column 2 plus', '2 times column 1']],
        corner='the corner', mess='first a mess', moves=[['row 1 plus', 'row 2'], ['column 2 minus', 'column 1'], 'exchange the columns', ['row 2 minus', '3 times row 1'], ['column 2 minus', '2 times column 1']], names=['Alice', 'Oliver'], left='left: 2 and 10',
        arrow=['knock 1', 'knock 2'], order=['order 1', 'order 2'], reads=['a beat, minus 2 copies: nothing', 'a beat of knock 2, minus 2 copies,', 'minus 1 copy of knock 1: nothing'],
        beside='knocks', track=[['row 2 is added to row 1:', 'knock 1 is subtracted from knock 2'], ['(x − 3) times row 1 is added to row 2:', '(x − 3) times knock 2 is subtracted from knock 1']],
        machines=['2 and 3', '2 and 2', 'stairs 2 and 1'], counts=['1 knock', '2 knocks', '2 knocks'], y='y = x − 2',
        road=[('A way back', '4 − 2·2 = 0,  0 + 2·2 = 4'), ('Each divides the next', '2, 3 becomes 1, 6'), ('The result is fixed', 'divisor 2, size 20: 2, 10'), ('Empty orders', '(x − 2) · (1, 0) = (0, 0)'), ('Knocks change', '(0, 1) becomes (−1, 1)'), ('Count', '1, y, y²: two knocks')],
        titles=['The table 2, 4, 6, 8 becomes 2, 0, 0, −4 in two moves, with arrows forwards above and backwards below',
                'Six tables from 2, 0, 0, 3 to 1, 0, 0, −6, with the corner marked: 2, 2, 2, 1, 1, 1',
                'Above the three tables of Alice, below the five tables of Oliver, both from 2, 6, 4, 2 to 2, 0, 0, −10',
                'The table x − 2, −1, 0, x − 2 with a knock beside each row and an order below each column',
                'Three tables of recipes with the knocks beside their rows: first (1, 0) and (0, 1), then (1, 0) and (−1, 1), at the end (0, 0) and (−1, 1)',
                'Three stacks of boxes: 1 and (x − 2)(x − 3), then x − 2 twice, then 1, y and y²',
                'The steps of the tale, each with its example: way back, each divides the next, fixed result, empty orders, knocks change, count']),
    'vi': dict(
        go=[['hàng 2 trừ', '3 lần hàng 1'], ['cột 2 trừ', '2 lần cột 1']], back=[['hàng 2 cộng', '3 lần hàng 1'], ['cột 2 cộng', '2 lần cột 1']],
        corner='số ở góc', mess='bày bừa trước đã', moves=[['hàng 1 cộng', 'hàng 2'], ['cột 2 trừ', 'cột 1'], 'đổi chỗ hai cột', ['hàng 2 trừ', '3 lần hàng 1'], ['cột 2 trừ', '2 lần cột 1']], names=['Alice', 'Oliver'], left='còn lại: 2 và 10',
        arrow=['cú gõ 1', 'cú gõ 2'], order=['đơn 1', 'đơn 2'], reads=['một nhịp, trừ 2 bản: rỗng', 'một nhịp của cú gõ 2, trừ 2 bản,', 'trừ 1 bản của cú gõ 1: rỗng'],
        beside='cú gõ', track=[['cộng hàng 2 vào hàng 1:', 'trừ cú gõ 1 khỏi cú gõ 2'], ['cộng (x − 3) lần hàng 1 vào hàng 2:', 'trừ (x − 3) lần cú gõ 2 khỏi cú gõ 1']],
        machines=['2 và 3', '2 và 2', 'cầu thang 2 và 1'], counts=['1 cú gõ', '2 cú gõ', '2 cú gõ'], y='y = x − 2',
        road=[('Có đường về', '4 − 2·2 = 0,  0 + 2·2 = 4'), ('Số trước là ước', '2, 3 thành 1, 6'), ('Một kết quả', 'ước 2, cỡ 20: còn 2, 10'), ('Đơn rỗng', '(x − 2) · (1, 0) = (0, 0)'), ('Cú gõ đổi theo', '(0, 1) thành (−1, 1)'), ('Đếm', '1, y, y²: hai cú gõ')],
        titles=['Bảng 2, 4, 6, 8 thành 2, 0, 0, −4 sau hai phép, mũi tên đi ở trên và mũi tên về ở dưới',
                'Sáu bảng từ 2, 0, 0, 3 tới 1, 0, 0, −6, số ở góc được tô màu: 2, 2, 2, 1, 1, 1',
                'Hàng trên là ba bảng của Alice, hàng dưới là năm bảng của Oliver, đều đi từ 2, 6, 4, 2 tới 2, 0, 0, −10',
                'Bảng x − 2, −1, 0, x − 2, cạnh mỗi hàng là một cú gõ, dưới mỗi cột là một đơn hàng',
                'Ba bảng công thức, cạnh mỗi hàng là cú gõ của nó: đầu tiên (1, 0) và (0, 1), rồi (1, 0) và (−1, 1), cuối cùng (0, 0) và (−1, 1)',
                'Ba chồng ô: 1 và (x − 2)(x − 3), rồi hai lần x − 2, rồi 1, y và y²',
                'Các bước của truyện, mỗi bước một ví dụ: có đường về, số trước là ước, một kết quả, đơn rỗng, cú gõ đổi theo, đếm']),
}


def table(s, x, y, m, w=44, h=40, mark=()):
    rows = [[str(v).replace('-', '−') for v in r] for r in m]
    s.matrix(x, y, rows, w=w, h=h, fill=lambda i, j: (ORANGE, .35) if (i, j) in mark else ('none', 1))


def there_and_back(t, num):
    s = Sheet(700, 240)
    for k, m in enumerate(FIRST_WAY):
        table(s, 30 + 270 * k, 80, m, 46, 42)
    for k in range(2):
        x = 140 + 270 * k
        s.arrow(x, 104, x + 142, 104, BLUE, 3)
        s.arrow(x + 142, 142, x, 142, ORANGE, 3)
        for i in range(2):
            s.text(x + 70, 68 + 20 * i, t['go'][k][i], BLUE, size=15, bold=True)
            s.text(x + 70, 168 + 20 * i, t['back'][k][i], ORANGE, size=15, bold=True)
    return s


def corner(t, num):
    s = Sheet(700, 330)
    for k, m in enumerate(SIX_WAY):
        r, c = divmod(k, 3)
        x, y = 70 + 230 * c, 46 + 150 * r
        table(s, x, y, m, 48, 42, {(0, 0)})
        if c < 2:
            s.arrow(x + 116, y + 42, x + 206, y + 42, INK, 2.5)
        s.text(x + 48, y + 112, f"{t['corner']}: {m[0][0]}", ORANGE, size=15, bold=True)
    for k, (x, y) in enumerate([(231, 66), (461, 66), (0, 0), (231, 216), (461, 216)]):
        if k != 2:
            s.text(x, y, t['moves'][k][0], BLUE, size=13)
            s.text(x, y + 42, t['moves'][k][1], BLUE, size=12)
    s.text(463, 168, t['moves'][2], BLUE, size=13)
    s.text(300 + 48, 30, t['mess'], size=15)
    s.path('M642 88H676V174H20V238H46', stroke=INK, width=2.5)
    s.poly([(58, 238), (44, 231), (44, 245)], fill=INK)
    return s


def race(t, num):
    s = Sheet(700, 330)
    for y, way, name, colour in ((40, ALICE, t['names'][0], BLUE), (190, OLIVER, t['names'][1], ORANGE)):
        s.text(20, y + 46, name, colour, at='start', size=17, bold=True)
        step = 454 / (len(way) - 1)
        for k, m in enumerate(way):
            x = 108 + step * k
            table(s, x, y, m, 38, 38)
            if k:
                s.arrow(x - step + 90, y + 38, x - 12, y + 38, colour, 2.5, head=9)
    s.text(562 + 38, 168, t['left'], size=17, bold=True)
    return s


def orders(t, num):
    s = Sheet(700, 330)
    s.matrix(300, 60, [['x − 2', '−1'], ['0', 'x − 2']], w=100, h=60, fill=lambda i, j: (ORANGE, .28) if j else (BLUE, .22))
    for i in range(2):
        s.text(278, 96 + 60 * i, t['arrow'][i], at='end', size=16)
    for j, colour in enumerate((BLUE, ORANGE)):
        s.text(350 + 100 * j, 42, t['order'][j], colour, size=16, bold=True)
    s.path('M350 188V222H306', stroke=BLUE, width=2)
    s.text(298, 227, t['reads'][0], BLUE, at='end', size=16)
    s.path('M450 188V226', stroke=ORANGE, width=2)
    s.text(450, 252, t['reads'][1], ORANGE, size=16)
    s.text(450, 276, t['reads'][2], ORANGE, size=16)
    return s


def knocks(t, num):
    s = Sheet(700, 430)
    stages = [[['x − 2', '0'], ['0', 'x − 3']], [['x − 2', 'x − 3'], ['0', 'x − 3']], [['1', '0'], ['0', '(x − 2)(x − 3)']]]
    s.text(96, 26, t['beside'], ORANGE, size=16, bold=True)
    for k, (m, pair) in enumerate(zip(stages, KNOCKS, strict=True)):
        y = 40 + 140 * k
        new = (None, 1, 0)[k]
        for i, (a, b) in enumerate(pair):
            if i == new:
                s.rect(58, y + 4 + 42 * i, 76, 34, ORANGE, r=6, opacity=.35)
            s.text(96, y + 27 + 42 * i, f'({a}, {b})'.replace('-', '−'), ORANGE if i != new else INK, size=17, bold=True)
        s.matrix(160, y, m, w=118 if k == 2 else 70, h=42)
        if k < 2:
            s.arrow(230, y + 92, 230, y + 132, BLUE, 3)
            s.text(250, y + 108, t['track'][k][0], BLUE, at='start', size=15, bold=True)
            s.text(250, y + 129, t['track'][k][1], ORANGE, at='start', size=15, bold=True)
    return s


def stacks(t, num):
    s = Sheet(700, 290)
    lists = [['1', '(x − 2)(x − 3)'], ['x − 2', 'x − 2'], ['1', 'y', 'y²']]
    for k, entries in enumerate(lists):
        x = 30 + 226 * k
        s.text(x + 94, 32, t['machines'][k], size=17, bold=True)
        for i, e in enumerate(entries):
            y = 52 + 56 * i
            on = e != '1'
            s.rect(x, y, 188, 46, ORANGE if on else SAND, INK if on else GREY, 1.4, r=7, opacity=.35 if on else 1)
            s.text(x + 94, y + 30, e, INK if on else GREY, size=18, bold=on)
        s.text(x + 94, 250, t['counts'][k], ORANGE, size=18, bold=True)
    s.text(576, 278, t['y'], GREY, size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


PICTURES = [there_and_back, corner, race, orders, knocks, stacks, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
