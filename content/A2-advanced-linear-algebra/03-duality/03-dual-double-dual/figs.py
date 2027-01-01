"""The six pictures of A2 3.3: a page read by rows and by columns, a push as a stack of lines, and two clerks."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import GAUGES, PAGE, PUSHES, V, read

NAMES = ['x + 2y', 'x − y', 'x']
CLERK1 = ('dealer', dict(coat='#4a5560', hair='#3b2b20'))
CLERK2 = ('edmund', dict(coat='#7a4a72', hair='#8a8a8a'))
TEXT = {
    'en': dict(
        page='As he wrote it', turned='Rows and columns exchanged', gauges='gauges', pushes='pushes', pairs=['(1, 1)', '(3, 1)', '(2, −1)'],
        a='a', b='b', task='push (1, 0)', rods1='rods (1, 0), (0, 1)', rods2='rods (2, 1), (1, 1)', wrote='writes', basis='needs a basis', free='needs no basis: v ↦ the reading at v',
        v='pushes', vs='gauges', vss='inspectors', coefficients='coefficient gauges', sum='their sum', says='he says', recipe='polynomial 0',
        road=[('Book on its side', '(3, 1) reads 5, 2, 3'), ('Inspector', 'for ax + by he says 3a + b'), ('Finite dimension', 'says 5 and 1: push (5, 1)'),
              ('Two clerks', '(1, 0): x or 2x − 3y'), ('One rule', 'V** = V, no basis'), ('Endless shelf', '0, 0, 0, … but 1 for σ')],
        titles=['The same nine numbers twice: on the left with a row for each gauge, on the right with a row for each push',
                'A plane whose points are gauges, with the lines 3a + b = 0 to 6 and the three points (1, 2), (1, −1) and (1, 0)',
                'Two clerks get the push (1, 0). One writes x, the other writes 2x − 3y',
                'Three boxes V, V* and V**. Dashed arrows go from V to V* and from V* to V**, a solid arrow goes from V to V**',
                'A row of zeros under the coefficient gauges and a 1 under their sum. The polynomial 0 would give 0 there',
                'Six steps with an example each: book on its side, inspector, finite dimension, two clerks, one rule, endless shelf']),
    'vi': dict(
        page='Như bác đã ghi', turned='Đổi hàng với cột', gauges='đồng hồ', pushes='cú đẩy', pairs=['(1; 1)', '(3; 1)', '(2; −1)'],
        a='a', b='b', task='cú đẩy (1; 0)', rods1='thanh (1; 0), (0; 1)', rods2='thanh (2; 1), (1; 1)', wrote='viết', basis='cần cơ sở', free='không cần cơ sở: v ↦ số chỉ tại v',
        v='cú đẩy', vs='đồng hồ', vss='thanh tra', coefficients='các đồng hồ hệ số', sum='tổng', says='ông nói', recipe='đa thức 0',
        road=[('Sổ nằm ngang', '(3; 1) đọc được 5, 2, 3'), ('Viên thanh tra', 'với ax + by nói 3a + b'), ('Hữu hạn chiều', 'nói 5 và 1: cú đẩy (5; 1)'),
              ('Hai nhân viên', '(1; 0): x hay 2x − 3y'), ('Một quy tắc', 'V** = V, không cần cơ sở'), ('Kệ vô tận', '0, 0, 0, … mà σ lại 1')],
        titles=['Chín con số ấy hiện ra hai lần: bên trái mỗi đồng hồ một hàng, bên phải mỗi cú đẩy một hàng',
                'Mặt phẳng có mỗi điểm là một đồng hồ, các đường 3a + b = 0 đến 6 và ba điểm (1; 2), (1; −1), (1; 0)',
                'Hai nhân viên nhận cú đẩy (1; 0). Người này viết x, người kia viết 2x − 3y',
                'Ba ô V, V* và V**. Mũi tên nét đứt đi từ V sang V* và từ V* sang V**, mũi tên nét liền đi từ V sang V**',
                'Một dãy số 0 dưới các đồng hồ hệ số và số 1 dưới tổng của chúng. Đa thức 0 thì phải cho 0 ở đó',
                'Sáu bước, mỗi bước một ví dụ: sổ nằm ngang, viên thanh tra, hữu hạn chiều, hai nhân viên, một quy tắc, kệ vô tận']),
}


def pages(t, num):
    s = Sheet(700, 260)
    turned = [list(column) for column in zip(*PAGE, strict=True)]
    for x0, title, rows, left, top, mark in ((90, 'page', PAGE, NAMES, t['pairs'], lambda i, j: j == 1), (450, 'turned', turned, t['pairs'], NAMES, lambda i, j: i == 1)):
        s.text(x0 + 100, 30, t[title], bold=True)
        for j, name in enumerate(top):
            s.text(x0 + 32 + 69 * j, 72, name, size=15)
        for i, name in enumerate(left):
            s.text(x0 - 12, 112 + 53 * i, name, at='end', size=15)
        s.matrix(x0, 82, [[num(v) for v in row] for row in rows], w=64, h=48, fill=lambda i, j, mark=mark: (ORANGE, .32) if mark(i, j) else (BLUE, .1), brackets=False)
    s.arrow(306, 158, 352, 158, INK, 2.5)
    return s


def lines(t, num):
    s = Sheet(700, 390)
    x0, y0, u = 200, 250, 78
    p = s.plane(x0, y0, u, (-1, 4), (-1, 2), grid=False, names=(t['a'], t['b']), num=num)
    for k in range(7):
        low, high = (k + 1.2) / 3, (k - 2.2) / 3    # the values of a where 3a + b = k meets b = -1.2 and b = 2.2
        s.line(*p(low, -1.2), *p(high, 2.2), BLUE, 3 if k == 0 else 1.8)
        x, y = p(low, -1.2)
        s.text(x + 4, y + 20, num(k), bold=True)
    for i in (1, 2):
        x, y = p(i, 0)
        s.rect(x - 7, y + 6, 14, 17, '#fff')
        s.text(x, y + 20, num(i), GREY, size=14)
    for (a, b), name, height in zip(GAUGES, NAMES, (1.9, -.7, .6), strict=True):
        (x, y), (x2, y2) = p(a, b), p(2.75, height)
        s.line(x, y, x2, y2, ORANGE, 1.5, '4 4')
        s.dot(x, y, ORANGE, 8)
        s.text(x2 + 8, y2 + 6, f"{name}  →  {num(read((a, b), V))}", at='start', bold=True)
    s.text(676, 40, f"{t['pairs'][1]}:  3a + b", at='end', bold=True)
    return s


def clerks(t, num):
    s = Sheet(700, 320)
    s.line(20, 300, 680, 300, GREY, 2)
    s.rect(265, 14, 170, 40, ORANGE, INK, 1.2, r=8, opacity=.25)
    s.text(350, 40, t['task'], bold=True)
    for x, who, look, rods, answer in ((250, CLERK1, -1, 'rods1', 'x'), (450, CLERK2, 1, 'rods2', '2x − 3y')):
        s.add(kit.person(who, x, 300, 1.25, look, 25))
        side = 110 if look < 0 else 590
        s.arrow(350 + 50 * look, 58, x, 118, INK, 2)
        s.text(side, 116, t[rods], bold=True)
        s.arrow(side, 130, side, 176, INK, 2)
        s.text(side + 12, 158, t['wrote'], at='start', size=15)
        s.rect(side - 62, 184, 124, 54, '#fff', INK, 1.6, r=4)
        s.text(side, 218, answer, size=20, bold=True)
    s.text(350, 180, '≠', size=30)
    return s


def triangle(t, num):
    s = Sheet(700, 300)
    for x, y, name, below in ((120, 190, 'V', 'v'), (350, 50, 'V*', 'vs'), (580, 190, 'V**', 'vss')):
        s.rect(x - 70, y - 36, 140, 72, SAND, INK, 1.8, r=10)
        s.text(x, y - 4, name, size=22, bold=True)
        s.text(x, y + 22, t[below])
    s.arrow(150, 150, 276, 72, ORANGE, 2.5, '7 5')
    s.arrow(424, 72, 550, 150, ORANGE, 2.5, '7 5')
    s.text(190, 90, t['basis'], at='end', size=15)
    s.text(510, 90, t['basis'], at='start', size=15)
    s.arrow(194, 190, 506, 190, BLUE, 4)
    s.text(350, 222, t['free'], bold=True)
    return s


def empty(t, num):
    s = Sheet(700, 250)
    s.text(355, 30, t['coefficients'], bold=True)
    s.text(630, 30, t['sum'], bold=True)
    for k, name in enumerate(('1', 't', 't²', 't³', 't⁴')):
        x = 150 + 76 * k
        s.cell(x, 44, 64, 38, name, BLUE, .14)
        s.cell(x, 100, 64, 44, '0', SAND, 1, bold=True)
        s.cell(x, 170, 64, 44, '0', SAND, 1)
    for y in (68, 127, 197):
        s.text(545, y, '…', size=20)
    s.cell(598, 44, 64, 38, 'σ', BLUE, .3, bold=True)
    s.cell(598, 100, 64, 44, '1', ORANGE, .35, bold=True)
    s.cell(598, 170, 64, 44, '0', ORANGE, .35)
    s.text(136, 128, t['says'], at='end', bold=True)
    s.text(136, 198, t['recipe'], at='end')
    s.text(630, 163, '≠', size=18, bold=True)
    return s


def way(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((pages, lines, clerks, triangle, empty, way), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


assert len(PUSHES) == 3
both(draw, TEXT)
