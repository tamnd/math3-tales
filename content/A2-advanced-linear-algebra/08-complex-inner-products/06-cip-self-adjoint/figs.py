"""The pictures of A2 8.6: two eigenvectors, the numbers between 1 and 4, the eigenvalues of two plates, the quarter turn, and a machine in the box of its two parts."""
from fractions import Fraction
from math import cos, pi, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HIGH, LOW, QUARTER, TESTED, A, T, Z, act, number, share

TEXT = {
    'en': dict(
        goes='goes in', comes='comes out', t1='Two eigenvectors of A before and after the machine', mean='the ruler between v and Av, divided by the square of the length of v', t2='Every arrow gives a number between 1 and 4', a='plate A', o="Oliver's plate", real='real numbers', t3='The eigenvalues of two plates in the plane of the complex numbers', partA='sides from A', partB='sides from B', dots='one dot for each arrow v', eig='eigenvalue', only='real arrows', more='an arrow with i', shows='the ruler shows', t45='The quarter turn, asked with real arrows and with an arrow that has i in it',
        t4='The numbers between v and Tv lie in a rectangle that belongs to the two parts of T',
        road=[('A lost biscuit', 'eigenvalues 1 and 4'), ('One line', 'its own mirror image'), ('The mirror', 'turned over is too little'), ('From the numbers', 'the way back needs i'), ('A dictionary', 'machines like numbers')], t5='The steps of the tale'),
    'vi': dict(
        goes='đi vào', comes='đi ra', t1='Hai vector riêng của A trước và sau khi qua máy', mean='số thước chỉ giữa v và Av, chia cho bình phương độ dài của v', t2='Mũi tên nào cũng cho một số từ 1 đến 4', a='tấm biển A', o='tấm biển của Oliver', real='số thực', t3='Các trị riêng của hai tấm biển trên mặt phẳng số phức', partA='hai cạnh của A', partB='hai cạnh của B', dots='một chấm: một mũi tên v', eig='trị riêng', only='mũi tên với số thực', more='mũi tên có số i', shows='cây thước chỉ', t45='Phép quay một phần tư vòng, hỏi bằng mũi tên thực và bằng mũi tên có số i',
        t4='Các số giữa v và Tv nằm trong hình chữ nhật của hai phần của T',
        road=[('Cái bánh thua cược', 'trị riêng 1 và 4'), ('Một dòng thôi', 'ảnh gương của chính nó'), ('Phải có gương', 'chỉ lật thì chưa đủ'), ('Đi ngược trở lại', 'phải có số i'), ('Cuốn từ điển', 'máy giống như số')], t5='Các bước của câu chuyện'),
}


def dial(s, x, y, r, z, unit, colour=ORANGE):
    """A round dial with one hand. The hand is the complex number z, and unit is the length of 1 on the sheet."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    s.line(x - r, y, x + r, y, PALE, 1.5)
    s.line(x, y - r, x, y + r, PALE, 1.5)
    long = unit * float(z.re ** 2 + z.im ** 2) ** .5
    s.arrow(x, y, x + float(z.re) * unit, y - float(z.im) * unit, colour, 4 if long > 14 else 2.5, head=min(12, long * .6))
    s.dot(x, y, INK, 3.5 if long > 14 or not long else 2)


def box(s, x, y, hands, r=40, unit=28, colour=ORANGE):
    """The flat box with its dials. (x, y) is the left upper corner. It returns the width."""
    wide = len(hands) * (2 * r + 14) + 14
    s.rect(x, y, wide, 2 * r + 28, SAND, INK, 2, r=8)
    for k, z in enumerate(hands):
        dial(s, x + 14 + r + k * (2 * r + 14), y + 14 + r, r, z, unit, colour)
    return wide


def says(z):
    """2 - 6i as words with a real minus sign."""
    re, im = z.re, z.im
    part = {1: 'i', -1: '−i'}.get(im, f'{im}i'.replace('-', '−'))
    if not im:
        return str(re).replace('-', '−')
    if not re:
        return part
    return f'{re} {"+" if im > 0 else "−"} {part.lstrip("−")}'.replace('-', '−')




def draw(lang, t, num):
    # 1: two eigenvectors
    s = Sheet(700, 342)
    s.text(129, 22, t['goes'], bold=True)
    s.text(571, 22, t['comes'], bold=True)
    for k, (v, colour) in enumerate(((LOW, BLUE), (HIGH, ORANGE))):
        y, size = 34 + k * 156, (1, Fraction(1, 2))[k]
        out = act(A, v)
        for x, w in ((16, v), (458, out)):
            box(s, x, y, [z * Z(size) for z in w], 46, 11, colour)
            s.text(x + 113, y + 142, ('½ · ' if k else '') + f'({says(w[0])}, {says(w[1])})')
        s.matrix(298, y + 30, [[says(z) for z in row] for row in A], 48, 32, lambda i, j: (GREY, .16))
        s.arrow(250, y + 60, 286, y + 60, INK, 2)
        s.arrow(414, y + 60, 450, y + 60, INK, 2)
    s.save('01', lang, t['t1'])

    # 2: the numbers between 1 and 4
    s = Sheet(700, 168)

    def at(x):
        return 80 + (x - .5) * 135
    s.rect(at(1), 84, at(4) - at(1), 16, BLUE, opacity=.18)
    s.line(at(.5), 92, at(4.5), 92, GREY, 2)
    for k in range(1, 5):
        s.line(at(k), 84, at(k), 100, INK, 2)
        s.text(at(k), 122, num(k))
    s.text(350, 154, t['mean'], GREY, size=15)
    names = {0: '(1, 0)', 1: '(1, 1), (1, i)', 3: '(1, −1)', 4: '(i − 1, 1)', 5: '(1 − i, 2)'}
    for k, words in names.items():
        x = at(float(share(A, TESTED[k])))
        s.dot(x, 92, ORANGE if k > 3 else BLUE, 8)
        s.line(x, 82, x, 50 if k in (1, 3) else 72, GREY, 1.2)
        s.text(x, 42 if k in (1, 3) else 64, words, bold=k > 3)
    s.save('02', lang, t['t2'])

    # 3: eigenvalues of two plates
    s = Sheet(700, 262)
    p = s.plane(150, 134, 92, (-1, 4), (-1, 1), names=('', 'i'), numbers=False, grid=True)
    s.line(*p(-1, 0), *p(4, 0), BLUE, 3)
    s.text(p(3, 0)[0] - 4, p(0, 0)[1] - 12, t['real'])
    for x in (1, 4):
        s.dot(*p(x, 0), BLUE, 9)
        s.text(p(x, 0)[0] + (12 if x == 1 else 0), p(0, 0)[1] + 26, num(x), bold=True, size=18)
    s.text(p(2, 0)[0], p(0, 0)[1] + 26, t['a'], BLUE, bold=True)
    for y, words in ((1, '1 + i'), (-1, '1 − i')):
        s.dot(*p(1, y), ORANGE, 9)
        s.text(p(1, y)[0] + 16, p(1, y)[1] + (22 if y > 0 else -10), words, at='start', bold=True, size=18)
    s.text(p(1, 1)[0] + 82, p(1, 1)[1] + 22, t['o'], ORANGE, at='start', bold=True)
    s.text(p(0, 0)[0] - 12, p(0, 0)[1] + 20, '0', size=14)
    s.save('03', lang, t['t3'])

    # 4: the quarter turn, asked with real arrows and with (1, i)
    s = Sheet(700, 258)
    s.text(150, 24, t['only'], bold=True)
    s.text(510, 24, t['more'], bold=True)
    x0, y0, u = 150, 138, 44
    s.line(x0 - 110, y0, x0 + 110, y0, PALE, 2)
    s.line(x0, y0 - 98, x0, y0 + 98, PALE, 2)
    for a, b, colour in ((2, 1, BLUE), (-1, -1.6, ORANGE)):
        s.arrow(x0, y0, x0 + a * u, y0 - b * u, colour, 4)
        s.arrow(x0, y0, x0 - b * u, y0 - a * u, colour, 3, dash='7 5')
    s.text(150, 250, f"{t['shows']} 0", bold=True)
    v = (Z(1), Z(0, 1))
    out = act(QUARTER, v)
    box(s, 304, 80, v, 32, 24, BLUE)
    s.text(389, 194, '(1, i)')
    s.text(488, 132, ',', size=26, bold=True)
    box(s, 506, 80, out, 32, 24, ORANGE)
    s.text(591, 194, f'({says(out[0])}, {says(out[1])})')
    s.text(500, 250, f"{t['shows']} {says(number(QUARTER, v))}", bold=True)
    s.save('04', lang, t['t45'])

    # 5: the box of the two parts
    s = Sheet(700, 392)
    p = s.plane(150, 196, 110, (0, 3), (-1, 1), numbers=False)
    top = p(0, 1.6)[1]
    s.line(p(0, 0)[0], p(0, -1.6)[1], p(0, 0)[0], top, GREY, 1.5)
    low, high, side = (3 - sqrt(5)) / 2, (3 + sqrt(5)) / 2, sqrt(2)
    plate = [[complex(float(z.re), float(z.im)) for z in row] for row in T]
    for j in range(1, 24):
        for k in range(48):
            a, b = cos(j / 24 * pi / 2), sin(j / 24 * pi / 2) * complex(cos(k * pi / 24), sin(k * pi / 24))
            z = a * (plate[0][0] * a + plate[0][1] * b) + b.conjugate() * (plate[1][0] * a + plate[1][1] * b)
            assert low - 1e-9 <= z.real <= high + 1e-9 and abs(z.imag) <= side + 1e-9
            s.add(f'<circle cx="{p(z.real, 0)[0]:.1f}" cy="{p(0, z.imag)[1]:.1f}" r="1.7" fill="{BLUE}" opacity=".6"/>')
    x1, x2, y1, y2 = p(low, 0)[0], p(high, 0)[0], p(0, side)[1], p(0, -side)[1]
    s.rect(x1, y1, x2 - x1, y2 - y1, 'none', INK, 2.5)
    for z, words in ((plate[0][0], '1 + i'), (plate[1][1], '2 − i')):
        x, y = p(z.real, z.imag)
        s.dot(x, y, ORANGE, 8)
        s.rect(x + 12, y - 12, 48, 22, '#fff', opacity=.85)
        s.text(x + 15, y + 5, words, at='start', bold=True)
    for k in (1, 2):
        s.text(p(k, 0)[0], y2 + 20, num(k), size=14)
    for y, words in ((1, 'i'), (-1, '−i')):
        s.text(p(0, 0)[0] - 10, p(0, y)[1] + 5, words, at='end', size=14)
    s.text(p(0, 0)[0] - 10, p(0, 0)[1] + 5, '0', at='end', size=14)
    s.text(x1, y2 + 20, num(low, 2), size=14, bold=True)
    s.text(x2, y2 + 20, num(high, 2), size=14, bold=True)
    s.text(x2 + 10, y1 + 5, num(side, 2) + 'i', at='start', size=14, bold=True)
    s.text(x2 + 10, y2 + 5, num(-side, 2).replace('-', '−') + 'i', at='start', size=14, bold=True)
    s.dot(516, 100, BLUE, 3)
    s.text(528, 105, t['dots'], at='start', size=14)
    s.dot(516, 128, ORANGE, 7)
    s.text(528, 133, t['eig'], at='start', size=14)
    s.save('05', lang, t['t4'])

    # 6: the road
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('06', lang, t['t5'])


both(draw, TEXT)
