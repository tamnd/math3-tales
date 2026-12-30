"""The eight pictures of A1 3.4: the cigar box, the tool from the left and from the right, and the machine that comes apart."""
from fractions import Fraction

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BIG, FIRST, LEAN, LIFT, SECOND, SLY, STATES, SWAP, THIRD, WIDE, A, I, product, times

HOUSE = ((0, 0), (2, 0), (2, 1), (1, 2), (0, 1))
TEXT = {
    'en': dict(
        tools=['1. change places', '2. multiply', '3. add a multiple'], tool='tool', changed='what it changed', machine='machine', result='result',
        recipe=['1 × row 1 + 0 × row 2', '−1 × row 1 + 1 × row 2'], left='on the left: rows', right='on the right: columns',
        steps=['row 2 − row 1', 'row 1 − row 2', '½ of row 1'], house=['the house', 'twice as wide', 'shear to the right', 'shear upwards'],
        minus='row 2 − 2 × row 1', good='comes apart', bad='a row of zeros',
        big=['rows 1 and 3', 'change places', '4 times row 2', '', 'row 3 minus', '2 times row 1'],
        road=[('Three tools', 'swap, multiply, add'), ('A tool is a matrix', 'use it on I'), ('Left and right', 'rows or columns'),
              ('Come apart', 'the tools give I'), ('Build again', 'last tool first'), ('Every machine', 'with a way back')],
        titles=['An open box with three small matrices: change places, multiply, add a multiple',
                'The rows of the tool, 1, 0 and -1, 1, say how the rows of the machine are mixed',
                'The tool on the left changes a row of the machine, and the tool on the right changes a column',
                'The machine 2, 1, 2, 2 becomes the identity in three steps',
                'A house, twice as wide, then sheared to the right, then sheared upwards',
                'One machine comes apart to the identity, and the press ends with a row of zeros',
                'Three matrices with three rows that differ from the identity only in the coloured numbers',
                'Six steps: three tools, a tool is a matrix, left and right, come apart, build again, every machine with a way back']),
    'vi': dict(
        tools=['1. đổi chỗ', '2. nhân', '3. cộng bội một hàng'], tool='đồ nghề', changed='chỗ thay đổi', machine='cỗ máy', result='kết quả',
        recipe=['1 × hàng 1 + 0 × hàng 2', '−1 × hàng 1 + 1 × hàng 2'], left='bên trái: hàng', right='bên phải: cột',
        steps=['hàng 2 − hàng 1', 'hàng 1 − hàng 2', '½ hàng 1'], house=['ngôi nhà', 'rộng gấp đôi', 'trượt sang phải', 'trượt lên trên'],
        minus='hàng 2 − 2 × hàng 1', good='tháo được', bad='hàng toàn số 0',
        big=['hàng 1 và hàng 3', 'đổi chỗ', 'hàng 2 nhân 4', '', 'hàng 3 trừ', '2 lần hàng 1'],
        road=[('Ba món đồ nghề', 'đổi chỗ, nhân, cộng'), ('Đồ nghề là ma trận', 'làm với I'), ('Trái và phải', 'hàng hay cột'),
              ('Tháo ra', 'chỉ còn lại I'), ('Lắp lại', 'tháo sau lắp trước'), ('Máy có đường về', 'đều lắp được')],
        titles=['Chiếc hộp mở có ba ma trận nhỏ: đổi chỗ, nhân, cộng bội',
                'Các hàng của món đồ nghề, 1, 0 và -1, 1, cho biết cách trộn các hàng của cỗ máy',
                'Món đồ ở bên trái làm đổi một hàng của cỗ máy, ở bên phải làm đổi một cột',
                'Cỗ máy 2, 1, 2, 2 trở thành ma trận đơn vị sau ba bước',
                'Ngôi nhà, rộng gấp đôi, rồi trượt sang phải, rồi trượt lên trên',
                'Một cỗ máy tháo được đến ma trận đơn vị, còn máy ép thì ra một hàng toàn số 0',
                'Ba ma trận ba hàng chỉ khác ma trận đơn vị ở những số được tô màu',
                'Sáu bước: ba món đồ nghề, đồ nghề là ma trận, trái và phải, tháo ra, lắp lại, máy có đường về đều lắp được']),
}


def words(m, num):
    return [['½' if v == Fraction(1, 2) else num(v) for v in row] for row in m]


def marked(m, num, s, x, y, test, colour=ORANGE, w=44, h=38):
    return s.matrix(x, y, words(m, num), w, h, fill=lambda i, j: (colour, .38) if test(i, j) else (SAND, 1))


def box(t, num):
    s = Sheet(700, 230)
    s.poly([(60, 16), (640, 16), (670, 56), (30, 56)], SAND, INK, 2)
    s.rect(30, 56, 640, 160, SAND, INK, 2.5, r=6)
    for n, m in enumerate((SWAP, THIRD, FIRST)):
        x = 48 + n * 208
        s.rect(x, 72, 188, 130, '#fff', INK, 1.5, r=5)
        s.text(x + 94, 94, t['tools'][n], size=15, bold=True)
        s.matrix(x + 48, 112, words(m, num), 44, 36, fill=lambda i, j, m=m: (ORANGE, .38) if m[i][j] != I[i][j] else (SAND, 1))
    return s


def rows(t, num):
    s = Sheet(700, 250)

    def fill(i, j):
        return (BLUE, .25) if i == 0 else (ORANGE, .35)

    c = product(FIRST, A)
    for x, m, f, word in ((130, FIRST, None, t['tool']), (310, A, fill, t['machine']), (500, c, None, t['result'])):
        s.matrix(x, 62, words(m, num), 50, 44, fill=f)
        s.text(x + 52, 40, word, bold=True)
    s.text(278, 114, '×', size=22)
    s.text(462, 114, '=', size=22)
    for i, colour in enumerate((BLUE, ORANGE)):
        s.line(130, 196 + i * 32, 160, 196 + i * 32, colour, 5)
        s.text(172, 202 + i * 32, t['recipe'][i] + f" = ({', '.join(num(v) for v in c[i])})", at='start', size=17)
    return s


def sides(t, num):
    s = Sheet(700, 210)
    left, right = product(FIRST, A), product(A, FIRST)
    for x0, parts, word in ((14, (FIRST, A, left), t['left']), (364, (A, FIRST, right), t['right'])):
        for k, m in enumerate(parts):
            x = x0 + 7 + k * 112
            tool, last = m is FIRST, k == 2
            if last:
                s.matrix(x, 70, words(m, num), 38, 38, fill=lambda i, j, a=x0: (ORANGE, .38) if (i == 1 if a == 14 else j == 0) else (SAND, 1))
            else:
                s.matrix(x, 70, words(m, num), 38, 38, fill=lambda i, j, a=tool: (BLUE, .25) if a else (SAND, 1))
            if k:
                s.text(x - 16, 116, '=' if last else '×', size=20)
        s.text(x0 + 160, 40, word, bold=True)
    s.line(350, 24, 350, 170, PALE, 2)
    s.line(230, 192, 260, 192, BLUE, 6)
    s.text(268, 197, t['tool'], at='start', size=15)
    s.line(400, 192, 430, 192, ORANGE, 6)
    s.text(438, 197, t['changed'], at='start', size=15)
    return s


def apart(t, num):
    s = Sheet(700, 190)
    changed = [lambda i, j: False, lambda i, j: i == 1, lambda i, j: i == 0, lambda i, j: i == 0]
    for n, m in enumerate(STATES):
        x = 24 + n * 186
        marked(m, num, s, x, 74, changed[n], w=42, h=42)
        if n < 3:
            s.arrow(x + 104, 118, x + 172, 118, INK, 2.5)
            s.text(x + 138, 40, f'E{"₁₂₃"[n]}', BLUE, bold=True, size=18)
            s.text(x + 138, 60, t['steps'][n], size=14)
    s.text(24 + 30, 60, 'A', bold=True, size=18)
    s.text(24 + 558 + 58, 60, 'I', bold=True, size=18)
    return s


def net(s, x0, y0, u, xs, ys):
    (a, b), (c, d) = xs, ys
    for i in range(a, b + 1):
        s.line(x0 + i * u, y0 - c * u, x0 + i * u, y0 - d * u, GREY if i == 0 else PALE, 1.5 if i == 0 else 1)
    for j in range(c, d + 1):
        s.line(x0 + a * u, y0 - j * u, x0 + b * u, y0 - j * u, GREY if j == 0 else PALE, 1.5 if j == 0 else 1)
    return lambda x, y: (x0 + x * u, y0 - y * u)


def house(t, num):
    s, u = Sheet(700, 312), 27
    for n, m in enumerate((I, WIDE, product(LEAN, WIDE), product(LIFT, LEAN, WIDE))):
        p = net(s, 14 + n * 178, 196, u, (0, 5), (0, 6))
        s.poly([p(*times(m, q)) for q in HOUSE], BLUE, BLUE, 2, .22)
        s.poly([p(*times(m, q)) for q in ((.3, 0), (.8, 0), (.8, .65), (.3, .65))], BLUE, BLUE, 1.5, .75)
        s.dot(*p(0, 0), INK, 4)
        s.text(p(2.5, 0)[0], 222, t['house'][n], size=15, bold=True)
        if n:
            s.matrix(p(2.5, 0)[0] - 36, 238, words((None, WIDE, LEAN, LIFT)[n], num), 30, 26)
    return s


def ends(t, num):
    s = Sheet(700, 200)
    marked(A, num, s, 20, 64, lambda i, j: False)
    s.arrow(126, 104, 196, 104, INK, 2.5)
    s.text(161, 90, 'E₃E₂E₁', BLUE, size=15, bold=True)
    marked(I, num, s, 212, 64, lambda i, j: False)
    s.text(160, 182, t['good'], bold=True)
    s.line(336, 30, 336, 180, PALE, 2)
    marked(SLY, num, s, 366, 64, lambda i, j: False)
    s.arrow(472, 104, 572, 104, INK, 2.5)
    s.text(522, 44, t['minus'], BLUE, size=15, bold=True)
    marked(product(((1, 0), (-2, 1)), SLY), num, s, 588, 64, lambda i, j: i == 1)
    s.text(522, 182, t['bad'], bold=True)
    return s


def bigger(t, num):
    s = Sheet(700, 230)
    unit = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for n, m in enumerate(BIG):
        x = 42 + n * 236
        marked(m, num, s, x, 24, lambda i, j, m=m: m[i][j] != unit[i][j], w=42, h=36)
        s.text(x + 68, 184, t['big'][2 * n], size=15, bold=True)
        s.text(x + 68, 206, t['big'][2 * n + 1], size=15, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert product(SECOND, LEAN) == I
    pictures = [box, rows, sides, apart, house, ends, bigger, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
