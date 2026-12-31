"""The six pictures of A2 9.3. Pieces, answers and eigenvalues come from sums.py."""
from math import pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import AXES, PLATE, SKEW, pieces, run

TEXT = {
    'en': dict(
        quiet='rods at a right angle', wobble='rods of Oliver', push='push (0, 1)', first='first row and column', then='then the second', last='then the third',
        same='one number in the column, so one in the row', out='answer (7, 5)', inn='push (3, 1)', real='real line', circle='circle of radius 1', imag='imaginary line',
        names=['M: 3 and 1', 'skew: 2i and −2i', 'quarter turn: i and −i', 'A: 2 + i and 2 − i'],
        road=[('Mark', 'equal lengths at each push'), ('Set-up of 9.1', '0 below the diagonal'), ('First knock', 'row as long as column'), ('Corner is 0', 'nothing above either'),
              ('Good set-up', 'rods on kept lines, 90°'), ('Split, stretch, add', 'each piece by its number')],
        titles=['Two mugs of tea. The left one is smooth, the right one has rings',
                'The arrow (0, 1). On the left it is the sum of two short arrows at a right angle, on the right of two longer arrows',
                'Three plates with three rows. Step by step the places above the diagonal become 0',
                'A plane with the push (3, 1) and the answer (7, 5). The long piece goes from (2, 2) to (6, 6), the short piece (1, −1) is the same for both',
                'The plane of complex numbers with a real line, an imaginary line and a circle, and four pairs of points',
                'Six steps from the mark to split, stretch and add']),
    'vi': dict(
        quiet='hai thanh vuông góc', wobble='hai thanh của Oliver', push='cú đẩy (0, 1)', first='hàng và cột thứ nhất', then='rồi thứ hai', last='rồi thứ ba',
        same='cột có một số nên hàng cũng có một số', out='câu trả lời (7, 5)', inn='cú đẩy (3, 1)', real='trục thực', circle='đường tròn bán kính 1', imag='trục ảo',
        names=['M: 3 và 1', 'phản liên hợp: 2i và −2i', 'quay góc vuông: i và −i', 'A: 2 + i và 2 − i'],
        road=[('Dấu phấn', 'cú đẩy nào cũng khớp'), ('Bộ gá ở truyện đầu', 'dưới đường chéo là 0'), ('Cú gõ thứ nhất', 'hàng dài bằng cột'), ('Góc trên là 0', 'phía trên cũng trống'),
              ('Bộ gá tốt', 'thanh được giữ, vuông góc'), ('Tách, kéo giãn, cộng', 'mảnh nào theo số ấy')],
        titles=['Hai cốc trà. Cốc bên trái phẳng lặng, cốc bên phải gợn vòng',
                'Mũi tên (0, 1). Bên trái nó là tổng của hai mũi tên ngắn vuông góc, bên phải là tổng của hai mũi tên dài hơn',
                'Ba tấm biển ba hàng. Từng bước một, các ô phía trên đường chéo thành 0',
                'Mặt phẳng có cú đẩy (3, 1) và câu trả lời (7, 5). Mảnh dài đi từ (2, 2) đến (6, 6), mảnh ngắn (1, −1) thì chung cho cả hai',
                'Mặt phẳng số phức có trục thực, trục ảo và một đường tròn, cùng bốn cặp điểm',
                'Sáu bước từ dấu phấn đến tách, kéo giãn và cộng']),
}


def tea(t, num):
    s = Sheet(700, 250)
    for x, word, rings in ((200, t['quiet'], 0), (500, t['wobble'], 5)):
        s.path(f'M {x + 82} 92 C {x + 132} 80 {x + 132} 142 {x + 82} 130', 'none', INK, 8)
        s.ring(x, 110, 88, 88, INK, 3, '')
        s.dot(x, 110, '#e3c39a', 78)
        for k in range(rings):
            s.ring(x, 110, 12 + 14 * k, 12 + 14 * k, '#8a5a2b', 2, '')
        s.text(x, 232, word, size=15, bold=True)
    return s


def split(t, num):
    s = Sheet(700, 330)
    for x, axes, word in ((180, AXES, t['quiet']), (500, SKEW, t['wobble'])):
        def p(a, b, x=x):
            return x + 130 * a, 210 - 130 * b
        one, two = pieces((0, 1), axes)
        a, b = p(0, 0), p(0, 1)
        s.line(*p(*one), *b, GREY, 1.5, '6 5')
        s.line(*p(*two), *b, GREY, 1.5, '6 5')
        for d in axes:
            low = d == (1, -1)
            s.line(*p(*((.45 if low else 1.12 if axes is SKEW else .85) * z for z in d)), *p(*((-.85 if low else -.3) * z for z in d)), PALE, 6)
        s.arrow(*a, *p(*one), BLUE, 4)
        s.arrow(*a, *p(*two), ORANGE, 4)
        s.arrow(*a, *b, INK, 4)
        s.text(b[0], b[1] - 14, t['push'], size=15)
        s.text(x, 300, word, size=15, bold=True)
        for q, colour in ((one, BLUE), (two, ORANGE)):
            n = q[0] ** 2 + q[1] ** 2
            x0, y0 = p(*q)
            s.text(x0 + (16 if q[0] > 0 else -14), y0 + (22 if q[1] else 6), num(float(n)) if n.denominator > 1 else num(int(n)), colour, 'start' if q[0] > 0 else 'end', 16, True)
    return s


def corners(t, num):
    s = Sheet(700, 236)
    plates = [([['a', '0', '0'], ['0', '?', '?'], ['0', '0', '?']], 1), ([['a', '0', '0'], ['0', 'b', '0'], ['0', '0', '?']], 2), ([['a', '0', '0'], ['0', 'b', '0'], ['0', '0', 'c']], 3)]
    for n, (rows, k) in enumerate(plates):
        x = 34 + n * 234
        s.text(x + 88, 28, (t['first'], t['then'], t['last'])[n], size=15, bold=True)
        s.matrix(x, 46, rows, 52, 42, lambda i, j, k=k: (BLUE, .35) if i == j == k - 1 else (ORANGE, .28) if min(i, j) == k - 1 else (SAND, 1))
        if n < 2:
            s.arrow(x + 180, 114, x + 216, 114, INK, 2)
    s.text(350, 220, t['same'], size=15)
    return s


def add(t, num):
    s = Sheet(700, 470)
    p = s.plane(120, 390, 50, (0, 8), (-1, 7), num=num)
    one, two = pieces((3, 1), AXES)
    assert (one, two) == ((2, 2), (1, -1))
    s.arrow(*p(0, 0), *p(6, 6), BLUE, 3)
    s.arrow(*p(0, 0), *p(2, 2), BLUE, 7, head=18)
    s.arrow(*p(0, 0), *p(1, -1), ORANGE, 5)
    s.line(*p(2, 2), *p(3, 1), ORANGE, 2.5, '6 5')
    s.line(*p(6, 6), *p(7, 5), ORANGE, 2.5, '6 5')
    s.arrow(*p(0, 0), *p(3, 1), INK, 3)
    s.arrow(*p(0, 0), *p(*run(PLATE, (3, 1))), INK, 3)
    s.text(p(3, 1)[0] + 10, p(3, 1)[1] + 16, t['inn'], at='start', size=15)
    s.text(p(7, 5)[0] + 12, p(7, 5)[1] + 6, t['out'], at='start', size=15)
    s.text(p(2, 2)[0] - 14, p(2, 2)[1] - 6, '(2, 2)', BLUE, 'end', 15)
    s.text(p(6, 6)[0] - 14, p(6, 6)[1] - 4, '3 · (2, 2)', BLUE, 'end', 15)
    s.text(p(1, -1)[0] + 14, p(1, -1)[1] + 6, '(1, −1)', ORANGE, 'start', 15)
    return s


def spectrum(t, num):
    s = Sheet(700, 430)
    x, y, u = 200, 215, 78
    s.line(x - 130, y, x + 300, y, BLUE, 3)
    s.line(x, y - 195, x, y + 195, ORANGE, 3)
    s.ring(x, y, u, u, INK, 3)
    for k in (-1, 1, 2, 3):
        s.line(x + k * u, y - 5, x + k * u, y + 5, GREY, 1.5)
        s.text(x + k * u + (8 if k == 1 else -8 if k == -1 else 0), y + 24, num(k), size=14, at='start' if k == 1 else 'end' if k == -1 else 'middle')
    for k, w in ((2, '2i'), (1, 'i'), (-1, '−i'), (-2, '−2i')):
        s.text(x - 12, y - k * u - (8 if abs(k) == 1 else -5), w, size=14, at='end')
    s.text(x + 300, y - 12, t['real'], BLUE, 'end', 15)
    s.text(x + 12, y - 184, t['imag'], ORANGE, 'start', 15)
    c = u * sin(pi / 4)
    s.line(x + c, y + c, x + 120, y + 118, GREY, 1.2)
    s.text(x + 124, y + 130, t['circle'], at='start', size=15)

    def mark(kind, a, b):
        if kind == 0:
            s.rect(a - 7, b - 7, 14, 14, BLUE, '#fff', 1.5)
        elif kind == 1:
            s.poly([(a, b - 10), (a + 9, b + 6), (a - 9, b + 6)], ORANGE, '#fff', 1.5)
        elif kind == 2:
            s.dot(a, b, INK, 8)
        else:
            for d in (-1, 1):
                s.line(a - 8, b - 8 * d, a + 8, b + 8 * d, INK, 3.5)
    for kind, points in enumerate((((3, 0), (1, 0)), ((0, 2), (0, -2)), ((0, 1), (0, -1)), ((2, 1), (2, -1)))):
        for a, b in points:
            mark(kind, x + a * u, y - b * u)
        mark(kind, 530, 60 + 34 * kind)
        s.text(548, 65 + 34 * kind, t['names'][kind], at='start', size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (tea, split, corners, add, spectrum, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
