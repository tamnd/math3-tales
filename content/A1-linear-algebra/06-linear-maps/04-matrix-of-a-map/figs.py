"""The six pictures of A1 6.4, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import SLOPE, A, S, T, use

BRASS = '#b58b45'
TEXT = {
    'en': dict(
        inn='before the gate', out='after the gate', first='where (1, 0) lands', second='where (0, 1) lands', one='first number', two='second number',
        take='take this column 4 times', take2='and this one 2 times', turn='Order 1: a quarter turn', same='Order 2: the same place twice', both='both at (2, 1)', brick=['1', 'x', 'x²'], slope=['0', '1', '2x'],
        how=['how much of 1', 'how much of x'], T='T', S='stretch', orders=['first T, then stretch', 'first stretch, then T'], end='end',
        road=[('A thick book', 'a line for each arrow'), ('A basis', 'keep only these lines'), ('Columns', 'where the basis lands'), ('Any arrow', 'mix the columns'), ('Two gates', 'move the columns again')],
        titles=['The arrow (4, 2) made of four short arrows and two others, and after the gate the arrow (10, 10) made in the same way',
                'The matrix with rows 1 3 and 2 1; its first column is where (1, 0) lands, its second where (0, 1) lands',
                'The basis arrows and their sum before the gate, after a quarter turn, and after a gate that sends both to (2, 1)',
                'The blocks 1, x and x² go into the slope gate and come out as 0, 1 and 2x, which fill the three columns of a matrix',
                'The arrow (1, 0) goes through T and then the stretch gate to (2, 2), and in the other order to (2, 4)',
                'The steps of the tale: thick book, basis, columns, any arrow, two gates']),
    'vi': dict(
        inn='trước cổng', out='sau cổng', first='chỗ (1, 0) rơi xuống', second='chỗ (0, 1) rơi xuống', one='số thứ nhất', two='số thứ hai',
        take='lấy cột này 4 lần', take2='và cột này 2 lần', turn='Đơn 1: quay một phần tư vòng', same='Đơn 2: hai lần cùng một chỗ', both='cả hai ở (2, 1)', brick=['1', 'x', 'x²'], slope=['0', '1', '2x'],
        how=['có bao nhiêu 1', 'có bao nhiêu x'], T='T', S='kéo giãn', orders=['T trước, kéo giãn sau', 'kéo giãn trước, T sau'], end='đích',
        road=[('Cuốn sổ dày', 'mỗi mũi tên một dòng'), ('Cơ sở', 'chỉ giữ mấy dòng này'), ('Các cột', 'chỗ cơ sở rơi xuống'), ('Mũi tên khác', 'ghép từ các cột'), ('Hai cổng', 'biến đổi cột lần nữa')],
        titles=['Mũi tên (4, 2) ghép từ bốn mũi tên ngắn và hai mũi tên khác; sau cổng, mũi tên (10, 10) cũng ghép như thế',
                'Ma trận có hai hàng 1 3 và 2 1; cột đầu là chỗ (1, 0) rơi xuống, cột sau là chỗ (0, 1) rơi xuống',
                'Hai mũi tên cơ sở và tổng của chúng trước cổng, sau khi quay một phần tư vòng, và sau cổng đưa cả hai tới (2, 1)',
                'Ba viên 1, x và x² đi vào cổng tính độ dốc, ra thành 0, 1 và 2x, lấp đầy ba cột của ma trận',
                'Mũi tên (1, 0) qua T rồi qua cổng kéo giãn thì tới (2, 2), theo thứ tự ngược lại thì tới (2, 4)',
                'Các bước của truyện: cuốn sổ dày, cơ sở, các cột, mũi tên khác, hai cổng']),
}


def arch(s, x, y, w=50, h=96, colour=BRASS):
    r = w / 2
    s.path(f'M{x-r} {y}V{y-h+r}A{r} {r} 0 0 1 {x+r} {y-h+r}V{y}', '#fbf3df', colour, 7)
    s.line(x, y - 4, x, y - h + 6, colour, 1.5)
    s.dot(x + 7, y - h * .42, colour, 3)


def pt(v):
    return f'({", ".join(str(x) for x in v)})'.replace('-', '−')


def chain(s, p, steps):
    """Arrows one after the other: steps is a list of (vector, how many times, colour). It returns the end."""
    x = y = 0
    for (a, b), many, c in steps:
        for _ in range(many):
            s.arrow(*p(x, y), *p(x + a, y + b), c, 3, head=9)
            x, y = x + a, y + b
    return x, y


def mixture(t, num):
    s = Sheet(700, 400)
    e1, e2 = (1, 0), (0, 1)
    p = s.plane(40, 340, 42, (0, 5), (0, 3), num=num)
    q = s.plane(400, 340, 26, (0, 10), (0, 11), step=2, num=num)
    s.text(p(2.5, 0)[0], 26, t['inn'], size=16, bold=True)
    s.text(q(5, 0)[0], 26, t['out'], size=16, bold=True)
    arch(s, 318, 340, 46, 104)
    s.text(318, 366, 'T', size=17, bold=True)
    for plane, (a, b) in ((p, (e1, e2)), (q, (T(e1), T(e2)))):
        end = (4 * a[0] + 2 * b[0], 4 * a[1] + 2 * b[1])
        s.line(*plane(0, 0), *plane(*end), GREY, 1.6, dash='6 5')
        assert chain(s, plane, [(a, 4, BLUE), (b, 2, ORANGE)]) == end
        s.dot(*plane(*end), INK, 6)
    s.text(p(4, 2)[0], p(4, 2)[1] - 14, pt((4, 2)), size=16, bold=True)
    s.text(q(10, 10)[0] - 14, q(10, 10)[1] - 12, pt(T((4, 2))), size=16, bold=True)
    s.text(p(2, 0)[0], 382, f'4 · {pt(e1)}', BLUE, size=16, bold=True)
    s.text(p(4, 1)[0] + 12, p(4, 1)[1] + 6, f'2 · {pt(e2)}', ORANGE, at='start', size=16, bold=True)
    s.text(q(3.9, 0)[0], q(0, 6.6)[1], f'4 · {pt(T(e1))}', BLUE, at='start', size=16, bold=True)
    s.text(q(6, 0)[0], q(0, 9.5)[1], f'2 · {pt(T(e2))}', ORANGE, size=16, bold=True)
    return s


def reading(t, num):
    s = Sheet(700, 290)
    s.matrix(280, 96, [[str(x) for x in row] for row in A], w=66, h=50, fill=lambda i, j: (ORANGE if j else BLUE, .28))
    s.text(300, 34, t['first'], BLUE, at='end', size=16, bold=True)
    s.arrow(304, 40, 311, 82, BLUE, 2.2)
    s.text(396, 34, t['second'], ORANGE, at='start', size=16, bold=True)
    s.arrow(392, 40, 385, 82, ORANGE, 2.2)
    s.text(256, 127, t['one'], GREY, at='end', size=15)
    s.text(256, 182, t['two'], GREY, at='end', size=15)
    s.text(300, 266, t['take'], BLUE, at='end', size=16)
    s.arrow(304, 254, 311, 216, BLUE, 2.2)
    s.text(396, 266, t['take2'], ORANGE, at='start', size=16)
    s.arrow(392, 254, 385, 216, ORANGE, 2.2)
    s.text(450, 155, f'{pt((4, 2))} → {pt(T((4, 2)))}', at='start', size=17, bold=True)
    return s


def orders(t, num):
    s = Sheet(700, 220)
    u = 44
    jobs = [(60, (0, 3), t['inn'], (1, 0), (0, 1)), (330, (-2, 2), t['turn'], (0, 1), (-1, 0)), (490, (0, 4), t['same'], (2, 1), (2, 1))]
    for k, (x, xs, name, a, b) in enumerate(jobs):
        p = s.plane(x, 170, u, xs, (0, 2), numbers=False, num=num)
        mid = p((xs[0] + xs[1]) / 2, 0)[0]
        s.text(mid, 30, name, size=15, bold=True)
        total = (a[0] + b[0], a[1] + b[1])
        s.arrow(*p(0, 0), *p(*total), INK, 2.4, dash='6 4')
        s.arrow(*p(0, 0), *p(*b), ORANGE, 7 if k == 2 else 4, head=13)
        s.arrow(*p(0, 0), *p(*a), BLUE, 3 if k == 2 else 4, head=8 if k == 2 else 13)
        s.text(p(*total)[0] + (6 if k != 1 else -4), p(*total)[1] - 9, pt(total), size=14, bold=True)
        if k == 0:
            s.text(p(1, 0)[0], 194, pt(a), BLUE, size=14, bold=True)
            s.text(p(0, 1)[0] - 10, p(0, 1)[1] + 6, pt(b), ORANGE, at='end', size=14, bold=True)
        elif k == 1:
            s.text(p(0, 1)[0] + 10, p(0, 1)[1] - 2, pt(a), BLUE, at='start', size=14, bold=True)
            s.text(p(-1, 0)[0], 194, pt(b), ORANGE, size=14, bold=True)
        else:
            s.text(p(2, 1)[0] + 4, p(2, 1)[1] + 26, t['both'], ORANGE, at='start', size=14, bold=True)
    return s


def slope(t, num):
    s = Sheet(700, 330)
    arch(s, 348, 124, 150, 110)
    for j in range(3):
        y = 34 + 34 * j
        s.rect(176, y - 17, 60, 28, SAND, GREY, r=5)
        s.text(206, y + 3, t['brick'][j], size=17, bold=True)
        s.arrow(240, y - 3, 266, y - 3, GREY, 2)
        s.arrow(430, y - 3, 456, y - 3, GREY, 2)
        s.rect(460, y - 17, 60, 28, ORANGE if j else 'none', GREY, r=5, opacity=.28 if j else 1)
        s.text(490, y + 3, t['slope'][j], size=17, bold=True)
    x = 254
    s.matrix(x, 198, [[str(v) for v in row] for row in SLOPE], w=60, h=44, fill=lambda i, j: (ORANGE, .28) if SLOPE[i][j] else (SAND, 1))
    for j in range(3):
        s.text(x + 30 + 65 * j, 172, f"{t['brick'][j]} → {t['slope'][j]}", size=15, bold=True)
        s.arrow(x + 30 + 65 * j, 178, x + 30 + 65 * j, 192, GREY, 1.6, head=7)
    for i in range(2):
        s.text(x + 212, 226 + 49 * i, t['how'][i], GREY, at='start', size=15)
    return s


def twice(t, num):
    s = Sheet(700, 420)
    u = 30
    for row, gates in enumerate(('TS', 'ST')):
        y = 180 + 200 * row
        v = (1, 0)
        s.text(16, y - 144, t['orders'][row], at='start', size=16, bold=True)
        for k in range(3):
            x = 40 + 250 * k
            p = s.plane(x, y, u, (0, 3), (0, 4), step=1, numbers=True, num=num)
            s.arrow(*p(0, 0), *p(*v), (INK, BLUE if gates[0] == 'T' else ORANGE, INK)[k], 4, head=12)
            s.text(p(*v)[0] + 9, p(*v)[1] + (4 if v[1] else -9), pt(v), at='start', size=16, bold=True)
            if k < 2:
                g = gates[k]
                arch(s, x + 176, y, 40, 84, BLUE if g == 'T' else ORANGE)
                s.text(x + 176, y + 24, t[g], BLUE if g == 'T' else ORANGE, size=15, bold=True)
                v = T(v) if g == 'T' else use(S, v)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


PICTURES = [mixture, reading, orders, slope, twice, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
