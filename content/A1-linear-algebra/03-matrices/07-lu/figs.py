"""The seven pictures of A1 3.7: the three steps, the third row of the card, the two staircases, the cost, the rows that change places, the calculator, the road."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import EACH, FIRST, SLIPS, TINY, WORK, A, L, U, calculator, down, eliminate, up

GREEN = '#4d7c5a'
TEXT = {
    'en': dict(thousand=',',
        goods=['tea', 'sugar', 'candles'], table='the table', slip='slip', times='take away', row='row', of='row', card='row 3 of L', rest='rows of U', old='row 3 of the table',
        order='order b', boxes='boxes x', down='down by L', up='up by U',
        again=['begin again', 'each time'], keep=['keep', 'L and U'], unit='millions of steps', small='tea', large='sugar', before='before', after='after', zero='pivot 0', one='pivot 1',
        true='true answer', wrong=['with the', 'tiny pivot'],
        road=[('Two, one, three', 'steps of the table'), ('Card L', 'what was taken'), ('Rest U', 'a triangle'), ('Down and up', 'one unknown a step'),
              ('Pay once', 'then each slip is cheap'), ('Rows change places', 'if the pivot is small')],
        titles=['The table goes through three steps with the numbers 2, 1 and 3 to a triangle',
                'One times (1, 2, 1), three times (0, 1, 1) and one times (0, 0, 2) give (1, 5, 6)',
                'The order 7, 17, 20 becomes 7, 3, 4 on the way down and 3, 1, 2 on the way up',
                'A bar of 66,900 million steps above a bar of 870 million steps',
                'The rows of the table and the numbers of the slip change places together',
                'Two lines cross near the point (1, 1). The wrong answer of the calculator is the point (0, 1)',
                'Six steps: two one three, card, rest, down and up, pay once, rows change places']),
    'vi': dict(thousand='\u2009',
        goods=['trà', 'đường', 'nến'], table='bảng', slip='phiếu', times='bớt đi', row='hàng', of='hàng', card='hàng 3 của L', rest='các hàng của U', old='hàng 3 của bảng',
        order='đơn hàng b', boxes='số hộp x', down='xuống cầu thang L', up='lên cầu thang U',
        again=['làm lại', 'từ đầu'], keep=['giữ lại', 'L và U'], unit='triệu phép tính', small='trà', large='đường', before='trước', after='sau', zero='phần tử trụ 0', one='phần tử trụ 1',
        true='nghiệm đúng', wrong=['với phần tử', 'trụ quá nhỏ'],
        road=[('Hai, một, ba', 'các bước của bảng'), ('Tấm thẻ L', 'những gì đã bớt'), ('Phần còn lại U', 'một tam giác'), ('Xuống rồi lên', 'mỗi bậc một ẩn'),
              ('Làm một lần', 'rồi phiếu nào cũng nhanh'), ('Đổi chỗ hàng', 'khi phần tử trụ nhỏ')],
        titles=['Bảng qua ba bước với các số 2, 1 và 3 thì thành tam giác',
                'Một lần (1, 2, 1), ba lần (0, 1, 1) và một lần (0, 0, 2) cộng lại thành (1, 5, 6)',
                'Đơn hàng 7, 17, 20 thành 7, 3, 4 khi đi xuống và thành 3, 1, 2 khi đi lên',
                'Thanh 66\u2009900 triệu phép tính nằm trên thanh 870 triệu phép tính',
                'Các hàng của bảng và các số trên phiếu cùng đổi chỗ',
                'Hai đường thẳng cắt nhau gần điểm (1, 1). Kết quả sai của máy tính là điểm (0, 1)',
                'Sáu bước: hai một ba, tấm thẻ, phần còn lại, xuống rồi lên, làm một lần, đổi chỗ hàng']),
}


def words(m, num):
    return [[num(v) for v in row] for row in m]


def steps(t, num):
    """Four tables. The number of each step stands on its arrow and the slip changes below."""
    s = Sheet(700, 262)
    stages, used = eliminate(A)
    slips = [list(FIRST)]
    for i, k, f in used:
        b = list(slips[-1])
        b[i] -= f * b[k]
        slips.append(b)
    for n, (m, b) in enumerate(zip(stages, slips, strict=True)):
        x0 = 14 + n * 190
        s.matrix(x0, 44, words(m, num), w=32, h=42, fill=lambda i, j, m=m, n=n: (GREEN, .3) if n and i > j and m[i][j] == 0 else (SAND, 1))
        s.text(x0 + 50, 28, t['table'] if n == 0 else num(n) + '.', INK if n == 0 else '#666', size=15, bold=True)
        s.text(x0 + 50, 222, t['slip'], '#666', size=14)
        s.text(x0 + 50, 244, ', '.join(num(v) for v in b), BLUE, size=16)
        if n < 3:
            i, k, f = used[n]
            s.arrow(x0 + 112, 108, x0 + 176, 108, ORANGE, 3)
            s.text(x0 + 144, 94, num(f), ORANGE, size=26, bold=True)
            s.text(x0 + 144, 196, f'{t["row"]} {i + 1}', size=14)
            s.text(x0 + 144, 214, f'− {num(f)} × {t["of"]} {k + 1}', size=14)
    return s


def mix(t, num):
    s = Sheet(700, 250)
    for i, c in enumerate((BLUE, ORANGE, GREEN)):
        y = 44 + i * 62
        s.cell(60, y, 54, 44, num(L[2][i]), c, .3, bold=True)
        s.text(140, y + 28, '×', size=20)
        for j, v in enumerate(U[i]):
            s.cell(166 + j * 58, y, 54, 44, num(v), c, .3)
        s.path(f'M 350 {y + 22} C 400 {y + 22} 400 128 448 128', stroke=c, width=2.5)
    s.arrow(446, 128, 462, 128, INK, 2.5)
    for j, v in enumerate(A[2]):
        s.cell(474 + j * 58, 106, 54, 44, num(v), SAND, 1, bold=True)
    s.text(87, 28, t['card'], bold=True, size=15)
    s.text(253, 28, t['rest'], bold=True, size=15)
    s.text(561, 90, t['old'], bold=True, size=15)
    return s


def stairs(t, num):
    """Two real staircases. On each step stands its equation, and the numbers used there come from the steps before."""
    s = Sheet(700, 388)
    c, x = down(FIRST), up(down(FIRST))
    top, h, floor = 110, 62, 322
    first = [f'c₁ = {num(FIRST[0])}', f'c₂ = {num(FIRST[1])} − {num(L[1][0])} · {num(c[0])} = {num(c[1])}',
             f'c₃ = {num(FIRST[2])} − {num(L[2][0])} · {num(c[0])} − {num(L[2][1])} · {num(c[1])} = {num(c[2])}']
    second = [f'x₁ = {num(c[0])} − {num(U[0][1])} · {num(x[1])} − {num(U[0][2])} · {num(x[2])} = {num(x[0])}',
              f'x₂ = {num(c[1])} − {num(U[1][2])} · {num(x[2])} = {num(x[1])}', f'x₃ = {num(c[2])}/{num(U[2][2])} = {num(x[2])}']
    for i, (a, b) in enumerate(((14, 94), (94, 174), (174, 352))):
        y = top + i * h
        s.rect(a, y, b - a, floor - y, BLUE, BLUE, 1.5, opacity=.2)
        s.text(a + 4, y - 12, first[i], BLUE, at='start', size=16, bold=True)
    for i, (a, b) in enumerate(((606, 686), (526, 606), (352, 526))):
        y = top + i * h
        s.rect(a, y, b - a, floor - y, GREEN, GREEN, 1.5, opacity=.2)
        s.text(b - 4, y - 12, second[i], GREEN, at='end', size=16, bold=True)
    s.text(14, 34, f'{t["order"]} = ({", ".join(num(v) for v in FIRST)})', at='start', bold=True)
    s.text(686, 34, f'{t["boxes"]} = ({", ".join(num(v) for v in x)})', at='end', bold=True)
    s.text(352, 174, f'c = ({", ".join(num(v) for v in c)})', bold=True)
    s.arrow(30, 344, 336, 344, BLUE, 3)
    s.text(183, 370, f'{t["down"]}:  L c = b', BLUE, bold=True)
    s.arrow(368, 344, 670, 344, GREEN, 3)
    s.text(519, 370, f'{t["up"]}:  U x = c', GREEN, bold=True)
    return s


def cost(t, num):
    s = Sheet(700, 190)
    long, short = (WORK + EACH) * SLIPS / 1e6, (WORK + EACH * SLIPS) / 1e6
    full = 460
    for y, name, v, c, shown in ((26, t['again'], long, ORANGE, round(long, -2)), (100, t['keep'], short, GREEN, round(short, -1))):
        s.text(122, y + 20, name[0], at='end', size=15, bold=True)
        s.text(122, y + 38, name[1], at='end', size=15, bold=True)
        s.rect(136, y, full * v / long, 50, c, opacity=.75)
        s.text(146 + full * v / long, y + 31, f'{int(shown):,}'.replace(',', t['thousand']), c, at='start', size=17, bold=True)
    s.text(136, 176, t['unit'], '#666', at='start', size=15)
    return s


def swap(t, num):
    s = Sheet(700, 230)
    rows, slip = ((0, 1), (1, 1)), (3, 10)
    for x0, order, head, word, c in ((70, (0, 1), t['before'], t['zero'], ORANGE), (448, (1, 0), t['after'], t['one'], GREEN)):
        s.text(x0 + 56, 26, f'{t["table"]}, {head}', bold=True, size=15)
        s.text(x0 + 172, 26, t['slip'], bold=True, size=15)
        for k, r in enumerate(order):
            y, col = 46 + k * 62, (BLUE, ORANGE)[r]
            s.text(x0 - 10, y + 30, (t['small'], t['large'])[r], at='end')
            for j, v in enumerate(rows[r]):
                s.cell(x0 + j * 56, y, 52, 48, num(v), col, .28)
            s.cell(x0 + 146, y, 52, 48, num(slip[r]), col, .28, bold=True)
        s.ring(x0 + 26, 70, 22, 20, c, 2.5, dash='')
        s.text(x0 + 26, 194, word, c, bold=True, size=15)
        s.line(x0 + 26, 162, x0 + 26, 178, c, 2)
    for a, b in ((70, 132), (132, 70)):
        s.arrow(290, a, 380, b, INK, 2.5)
    return s


def calculator_picture(t, num):
    s = Sheet(700, 330)
    a, b = TINY[0]
    p = s.plane(260, 280, 105, xs=(-1, 3), ys=(0, 2), names=('x', 'y'), num=num)
    s.line(*p(-1, 1 + a), *p(3, 1 - 3 * a), BLUE, 3)
    s.line(*p(0, 2), *p(2, 0), GREEN, 3)
    s.dot(*p(1, 1), GREEN, 7)
    s.dot(*p(*calculator(TINY, (1, 2))), ORANGE, 8)
    s.arrow(p(1, 1)[0] + 50, 118, p(1, 1)[0] + 9, 168, INK, 1.8)
    s.text(p(1, 1)[0] + 56, 112, t['true'], GREEN, at='start', bold=True)
    s.arrow(150, 112, 250, 165, INK, 1.8)
    for k, line in enumerate(t['wrong']):
        s.text(142, 86 + 20 * k, line, ORANGE, at='end', bold=True)
    s.text(p(3, 1)[0] - 4, p(3, 1)[1] + 24, f'{num(a, 4)}x + y = 1', BLUE, at='end', size=15)
    s.text(*(p(2, 0)[0] + 2, p(2, .32)[1]), 'x + y = 2', GREEN, at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert PALE and GREY and b_is_one()
    pictures = [steps, mix, stairs, cost, swap, calculator_picture, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


def b_is_one():
    return TINY[0][1] == TINY[1][0] == TINY[1][1] == 1


both(draw, TEXT)
