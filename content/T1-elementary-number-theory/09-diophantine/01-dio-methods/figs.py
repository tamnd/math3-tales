"""The seven pictures of T1 9.1, drawn from the coins, the tiles and the painters."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import PRICE, borders, painters, payable, payments

TEXT = {
    'en': dict(
        shop='can be paid in the shop', queue='only if a coin comes back', never='never',
        small='small coins', large='large coins', step='5 right, 3 down', pay=lambda x, y: f'({x}, {y})',
        l1='15 new tiles in an L', l2='the same 15 tiles', diff='difference: 4 − 1 = 3', total='sum: 4 + 1 = 5', old='old',
        board='two rows and two columns away', twice='taken away twice',
        even='side 6: no tile is left', odd='side 7: one tile is left', quarter=lambda n: f'{n} days',
        road=[('Which numbers?', 'positive, or all integers'), ('A product?', 'a few pairs of parts'), ('A remainder?', 'a "no" is a proof'), ('Too large?', 'a few cases are left')],
        titles=['The prices from 1 to 30: the even prices from 16 on can be paid in the shop, and below them only 6, 10 and 12',
                'The whole payments of 14: dots on a falling line, and none in the corner where both numbers are positive',
                'An L of 15 tiles is cut and becomes a rectangle of 3 by 5 tiles',
                'A table top of 3 by 6 with two rows and two columns marked: 1 by 4 squares are left',
                'A square of side 6 in boxes of four, and a square of side 7 with one tile in the middle and four strips round it',
                'Three walls, shared as 2, 3, 6 days, as 2, 4, 4 days and as 3, 3, 3 days',
                'The road: which numbers, a product, a remainder, the size']),
    'vi': dict(
        shop='trả được ở tiệm', queue='chỉ khi có đồng đưa lại', never='ai cũng chịu',
        small='số đồng nhỏ', large='số đồng lớn', step='5 sang phải, 3 xuống', pay=lambda x, y: f'({x}; {y})',
        l1='15 viên mới xếp thành chữ L', l2='vẫn 15 viên ấy', diff='hiệu: 4 − 1 = 3', total='tổng: 4 + 1 = 5', old='cũ',
        board='bớt hai hàng và hai cột', twice='bị bớt hai lần',
        even='cạnh 6: vừa hết gạch', odd='cạnh 7: còn thừa một viên', quarter=lambda n: f'{n} ngày',
        road=[('Dùng số nào?', 'số dương hay mọi số nguyên'), ('Thành tích?', 'chỉ có vài cặp số'), ('Còn dư mấy?', '"không" là chắc chắn'), ('Có quá lớn?', 'chỉ còn vài trường hợp')],
        titles=['Các giá từ 1 đến 30: từ 16 trở lên, giá chẵn nào cũng trả được ở tiệm, còn dưới đó chỉ có 6, 10 và 12',
                'Các cách trả 14 bằng số đồng nguyên: những chấm trên một đường thẳng đi xuống, không chấm nào ở góc hai số cùng dương',
                'Chữ L gồm 15 viên gạch được cắt ra và ghép thành hình chữ nhật 3 nhân 5',
                'Mặt bàn 3 nhân 6 có hai hàng và hai cột được tô: còn lại 1 nhân 4 ô',
                'Hình vuông cạnh 6 chia thành các hộp bốn viên, và hình vuông cạnh 7 có một viên ở giữa cùng bốn dải xung quanh',
                'Ba bức tường, chia theo 2, 3, 6 ngày, theo 2, 4, 4 ngày và theo 3, 3, 3 ngày',
                'Con đường: dùng số nào, thành tích, số dư, độ lớn']),
}


def prices(t, num):
    s = Sheet(700, 190)
    for p in range(1, 31):
        x, y = 62 + (p - 1) % 15 * 41, 52 + (p - 1) // 15 * 56
        if payable(p):
            s.dot(x, y, BLUE, 16, p)
        elif p % 2 == 0:
            s.ring(x, y, 16, colour=ORANGE, width=3, dash='')
            s.text(x, y + 5.5, p, bold=True)
        else:
            s.text(x, y + 5.5, p, GREY)
            s.line(x - 10, y + 10, x + 10, y - 10, GREY, 1.5)
    for x, words, kind in ((60, t['shop'], 0), (290, t['queue'], 1), (545, t['never'], 2)):
        if kind == 0:
            s.dot(x, 165, BLUE, 8)
        elif kind == 1:
            s.ring(x, 165, 8, colour=ORANGE, width=3, dash='')
        else:
            s.line(x - 7, 172, x + 7, 158, GREY, 1.5)
        s.text(x + 16, 170, words, at='start', size=15)
    return s


def dots(t, num):
    s = Sheet(700, 360)
    u = 27
    ox, oy = 290, 190
    s.rect(ox, oy - 5.4 * u, 11.6 * u, 5.4 * u, SAND)
    p = s.plane(ox, oy, u, (-7, 11), (-5, 5), numbers=False)
    for k in (-6, -4, -2, 2, 4, 6, 8, 10):
        s.text(p(k, 0)[0], oy + 19, num(k), GREY, size=14)
    for k in (-4, -2, 2, 4):
        s.text(ox - 9, p(0, k)[1] + 5, num(k), GREY, at='end', size=14)
    s.text(p(11, 0)[0] + 24, oy - 12, t['small'], size=15)
    s.text(ox + 12, 32, t['large'], at='start', size=15)
    s.line(*p(-6.6, (PRICE + 6 * 6.6) / 10), *p(10.3, (PRICE - 61.8) / 10), GREY, 1.5)
    ways = payments(PRICE, -6, 9)
    for x, y in ways:
        s.dot(*p(x, y), ORANGE, 7)
        if x in (-1, 4):
            s.text(p(x, y)[0] - 8, p(x, y)[1] + 22, t['pay'](num(x), num(y)), at='end', bold=True)
        else:
            s.text(p(x, y)[0] + 9, p(x, y)[1] - 12, t['pay'](num(x), num(y)), at='start', bold=True)
    (a, b), (c, d) = p(4, -1), p(9, -4)
    s.line(a, b + 10, a, d, BLUE, 2, '5 4')
    s.arrow(a, d, c - 10, d, BLUE, 2)
    s.text((a + c) / 2 - 4, d + 22, t['step'], size=15)
    return s


def tiles(t, num):
    s = Sheet(700, 292)
    u, (x, y) = 46, borders(15)[0]
    assert (x, y) == (4, 1)
    ox, oy = 60, 60
    for i in range(x):
        for j in range(x):
            if i < y and j >= x - y:
                s.cell(ox + j * u, oy + i * u, u - 3, u - 3, t['old'], SAND, 1, GREY)
            else:
                s.rect(ox + j * u, oy + i * u, u - 3, u - 3, ORANGE if i < y else BLUE, INK, 1, 3, .65 if i < y else .4)
    s.line(ox - 14, oy + u - 1.5, ox + 3 * u, oy + u - 1.5, INK, 2.5, '7 5')
    s.text(ox - 14, oy + u - 14, '✂', at='end', size=18)
    s.text(ox + 2 * u, 34, t['l1'], bold=True)
    s.arrow(275, 175, 345, 175, INK, 2.5)
    qx, qy = 400, oy + u
    for i in range(x - y):
        for j in range(x + y):
            new = j >= x
            s.rect(qx + j * u, qy + i * u, u - 3, u - 3, ORANGE if new else BLUE, INK, 1, 3, .65 if new else .4)
    s.text(qx + 2.5 * u, 34, t['l2'], bold=True)
    s.size(qx, qy - 16, qx + (x + y) * u - 3, qy - 16)
    s.text(qx + 2.5 * u, qy - 28, t['total'], size=15)
    s.text(qx + 2.5 * u, qy + 3 * u + 26, t['diff'], size=15)
    s.size(qx - 16, qy, qx - 16, qy + 3 * u - 3)
    return s


def table_top(t, num):
    s = Sheet(700, 250)
    u, ox, oy = 48, 130, 52
    for i in range(3):
        for j in range(6):
            row, col = i < 2, j < 2
            fill, op = (ORANGE, .75) if row and col else (ORANGE, .25) if row or col else (BLUE, .55)
            s.rect(ox + j * u, oy + i * u, u - 3, u - 3, fill, INK, 1, 3, op)
    s.size(ox, oy - 14, ox + 6 * u - 3, oy - 14)
    s.text(ox + 3 * u, oy - 24, 'x = 6', size=15)
    s.size(ox - 16, oy, ox - 16, oy + 3 * u - 3)
    s.text(ox - 28, oy + 1.5 * u + 4, 'y = 3', at='end', size=15)
    s.text(ox + 4 * u, oy + 3 * u + 24, '(6 − 2) · (3 − 2) = 4', bold=True)
    for k, (fill, op, words) in enumerate(((ORANGE, .25, t['board']), (ORANGE, .75, t['twice']), (BLUE, .55, '(x − 2)(y − 2)'))):
        s.rect(446, oy + 6 + k * 40, 22, 22, fill, INK, 1, 3, op)
        s.text(478, oy + 23 + k * 40, words, at='start', size=15)
    return s


def floors(t, num):
    s = Sheet(700, 300)
    u = 32
    ox, oy = 70, 30
    for i in range(6):
        for j in range(6):
            s.rect(ox + j * u, oy + i * u, u - 2, u - 2, BLUE if (i // 2 + j // 2) % 2 else ORANGE, r=3, opacity=.4)
    for i in range(3):
        for j in range(3):
            s.rect(ox + 2 * j * u - 1, oy + 2 * i * u - 1, 2 * u, 2 * u, stroke=INK, width=2, r=4)
    s.text(ox + 3 * u, 272, t['even'], bold=True)
    ox, u = 410, 30
    for i in range(7):
        for j in range(7):
            if i == j == 3:
                s.rect(ox + j * u, oy + i * u, u - 2, u - 2, INK, r=3)
                continue
            strip = 0 if i < 3 and j <= 3 else 1 if j > 3 and i <= 3 else 2 if i > 3 and j >= 3 else 3
            s.rect(ox + j * u, oy + i * u, u - 2, u - 2, BLUE if strip % 2 else ORANGE, r=3, opacity=.4)
    for x, y, w, h in ((0, 0, 4, 3), (4, 0, 3, 4), (3, 4, 4, 3), (0, 3, 3, 4)):
        s.rect(ox + x * u - 1, oy + y * u - 1, w * u, h * u, stroke=INK, width=2, r=4)
        s.text(ox + (x + w / 2) * u, oy + (y + h / 2) * u + 6, f'{w}·{h}', bold=True)
    s.text(ox + 3.5 * u, 272, t['odd'], bold=True)
    return s


def walls(t, num):
    s = Sheet(700, 236)
    wide = 620
    for k, days in enumerate(painters()):
        x, y = 40, 20 + k * 70
        for d, (colour, op) in zip(days, ((BLUE, .55), (ORANGE, .5), (GREY, .35)), strict=True):
            s.rect(x, y, wide / d, 52, colour, INK, 1.5, 3, op)
            s.text(x + wide / d / 2, y + 32, t['quarter'](d), bold=True)
            x += wide / d
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], each=2, w=290)
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((prices, dots, tiles, table_top, floors, walls, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
