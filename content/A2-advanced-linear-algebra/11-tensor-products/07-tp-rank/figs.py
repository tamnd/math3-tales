"""The six pictures of A2 11.7. The numbers come from sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import ANSWER, LEFT, RIGHT, SEVEN, SIGNS, TABLE, VALUES, WANTED, pattern

GREEN, PLUM = '#398d76', '#8a5aa0'
FOUR = (BLUE, ORANGE, GREEN, PLUM)
TEXT = {
    'en': dict(
        corner='corner', all='all four squares', left='left plate', right='right plate', product='product {}', minus='minus product {}', sum='the sum {}',
        block='block {}', used='{} products', spared='{} spared',
        road=[('A penny too many', 'eight or seven?'), ('Only sums count', '45 − 8 − 15 = 22'), ('The bill', 'seven products'),
              ('Square by square', 'the proof'), ('Blocks', '49 in place of 64'), ('The box', 'its rank is 7')],
        titles=['A table with the squares 8, 10, 12, 15 and the sum: 45 minus 8 minus 15 is 22',
                'The table of the sixteen products of 1, 2, 3, 4 with 5, 6, 7, 8. Eight squares are coloured in pairs: 19, 22, 43, 50',
                'Two tables of signs are added. 1 times 8 cancels, 1 times 6 and 2 times 8 are left',
                'Products 1, 4, minus 5 and 7 as tables of signs. In the sum only 1 times 5 and 2 times 7 are left',
                'Left a plate of size 4 in four blocks. Right a field of 8 by 8 squares, in which 7 by 7 squares are filled',
                'The road of the tale in six boxes']),
    'vi': dict(
        corner='góc', all='cả bốn ô', left='tấm bên trái', right='tấm bên phải', product='tích số {}', minus='trừ tích số {}', sum='tổng {}',
        block='mảnh {}', used='{} phép nhân', spared='bớt được {}',
        road=[('Thừa một xu', 'tám hay bảy?'), ('Chỉ cần các tổng', '45 − 8 − 15 = 22'), ('Tờ hóa đơn', 'bảy phép nhân'),
              ('Dò từng ô', 'chứng minh'), ('Chia mảnh', '49 thay cho 64'), ('Cái hộp', 'có hạng 7')],
        titles=['Bảng có các ô 8, 10, 12, 15 và phép tính: 45 trừ 8 trừ 15 còn 22',
                'Bảng mười sáu tích của 1, 2, 3, 4 với 5, 6, 7, 8. Tám ô được tô màu theo từng đôi: 19, 22, 43, 50',
                'Cộng hai bảng dấu. 1 nhân 8 triệt tiêu, còn lại 1 nhân 6 và 2 nhân 8',
                'Các tích số 1, số 4, trừ số 5 và số 7 dưới dạng bảng dấu. Trong tổng chỉ còn 1 nhân 5 và 2 nhân 7',
                'Bên trái là tấm biển cỡ 4 chia bốn mảnh. Bên phải là bảng 8 nhân 8 ô, trong đó 7 nhân 7 ô được tô',
                'Con đường của truyện trong sáu ô'])}


def show(n):
    return str(n).replace('-', '−')


def heads(s, x, y, c, size=15):
    for k in range(4):
        s.text(x + c * k + c / 2 - 2, y - 8, RIGHT[k], GREY, size=size)
        s.text(x - 12, y + c * k + c / 2 + 3, LEFT[k], GREY, size=size)


def small(t, num):
    s = Sheet(700, 210)
    table = ((8, 10), (12, 15))
    for j, b in enumerate((4, 5)):
        s.text(139 + 84 * j, 30, b, GREY, size=17)
    for i, a in enumerate((2, 3)):
        s.text(76, 76 + 70 * i, a, GREY, size=17)
        for j in (0, 1):
            s.cell(100 + 84 * j, 40 + 70 * i, 78, 64, table[i][j], BLUE if i == j else ORANGE, .28, bold=True)
    s.text(460, 62, '(2 + 3) · (4 + 5) = 45', size=18, bold=True)
    s.text(460, 86, t['all'], GREY, size=15)
    s.text(460, 134, '45 − 8 − 15 = 22', ORANGE, size=22, bold=True)
    s.text(460, 160, '10 + 12', ORANGE, size=16)
    return s


def sixteen(t, num):
    s = Sheet(700, 300)
    x, y, c = 140, 60, 58
    colour = {q: FOUR[k] for k, squares in enumerate(WANTED) for q in squares}
    s.text(x + 2 * c, 24, t['right'], GREY, size=15)
    s.text(62, y + 2 * c + 4, t['left'], GREY, size=15)
    heads(s, x, y, c, 17)
    for i in range(4):
        for j in range(4):
            tint = colour.get((i, j))
            s.cell(x + c * j, y + c * i, c - 4, c - 4, TABLE[i][j], tint or '#ffffff', .32 if tint else 1, INK if tint else GREY, bool(tint))
    for k, squares in enumerate(WANTED):
        a, b = (TABLE[i][j] for i, j in squares)
        s.rect(450, 66 + 54 * k, 24, 24, FOUR[k], None, 1, 4, .5)
        s.text(490, 84 + 54 * k, f'{a} + {b} = {ANSWER[k]}', FOUR[k], 'start', 18, True)
    return s


def signs(s, x, y, c, table, sign=1, goal=False):
    heads(s, x, y, c, 14)
    for i in range(4):
        for j in range(4):
            n = sign * table[i][j]
            fill = GREEN if goal and n else {1: BLUE, -1: ORANGE}.get(n, SAND)
            s.rect(x + c * j, y + c * i, c - 3, c - 3, fill, None, 1, 3, .75 if n else .8)
            if n:
                s.text(x + c * j + (c - 3) / 2, y + c * i + c / 2 + 4, '+' if n > 0 else '−', '#fff', size=18, bold=True)


def row(t, k, used):
    """The answer k as a sum of tables of signs. used = [(number of the product, sign)]."""
    n = len(used) + 1
    c = 37 if n == 3 else 25
    wide, step = 4 * c, 226 if n == 3 else 136
    s, x0 = Sheet(700, 4 * c + 92), (56 if n == 3 else 32)
    for m, (p, sign) in enumerate(used):
        signs(s, x0 + step * m, 56, c, SIGNS[p - 1], sign)
        s.text(x0 + step * m + wide / 2, 22, t['product' if sign > 0 else 'minus'].format(p), INK, size=15, bold=True)
        value, last = sign * VALUES[p - 1], m == n - 2
        s.text(x0 + step * m + wide / 2, 82 + wide, show(abs(value) if m else value), size=17, bold=True)
        after = 0 if last else used[m + 1][1] * VALUES[used[m + 1][0] - 1]
        s.text(x0 + step * m + wide / 2 + step / 2, 82 + wide, '=' if last else ('+' if after > 0 else '−'), size=17, bold=True)
    signs(s, x0 + step * (n - 1), 56, c, pattern(k), 1, True)
    s.text(x0 + step * (n - 1) + wide / 2, 22, t['sum'].format(ANSWER[k]), GREEN, size=15, bold=True)
    s.text(x0 + step * (n - 1) + wide / 2, 82 + wide, ANSWER[k], GREEN, size=17, bold=True)
    return s


def used_for(k):
    return [(p + 1, w[k]) for p, (_, _, w) in enumerate(SEVEN) if w[k]]


def three(t, num):
    return row(t, 1, used_for(1))


def five(t, num):
    return row(t, 0, used_for(0))


def blocks(t, num):
    s = Sheet(700, 290)
    for i in range(4):
        for j in range(4):
            s.rect(64 + 48 * j + 8 * (j > 1), 44 + 48 * i + 8 * (i > 1), 45, 45, FOUR[2 * (i > 1) + (j > 1)], None, 1, 4, .35)
    for k in range(4):
        s.text(111 + 104 * (k % 2), 96 + 104 * (k // 2), t['block'].format(k + 1), INK, size=15, bold=True)
    for i in range(8):
        for j in range(8):
            inside = i < 7 and j < 7
            s.rect(390 + 25 * j, 44 + 25 * i, 22, 22, BLUE if inside else '#fff', None if inside else GREY, 1.2, 3, .6 if inside else 1)
    s.text(478, 268, t['used'].format(49), BLUE, size=16, bold=True)
    s.text(600, 268, t['spared'].format(15), GREY, 'start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 226)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for i, make in enumerate((small, sixteen, three, five, blocks, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
