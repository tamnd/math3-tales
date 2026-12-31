"""The six pictures of N1 12.1, drawn from the functions in sums.py."""
from math import cos, exp, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DEEP

TEXT = {
    'en': dict(depth='depth x, metres', rate='hours for a metre', work='9 hours', tool='the tool:', opens='it opens', gives='it gives', at='3³/3 − 0³/3 = 9',
               back='find the derivative: this always works', forth='find an antiderivative: search in the drawer', has='on the slip', out='what comes out',
               wide='from 0 to 2', narrow='from 0 to 1', area1='area 6.39', area2='area 3.19',
               alice='Alice: sin²x', oliver='Oliver: −cos²x', both_='both rise by 0.995', one='1', bottom='bottom, 1.5 m', half='½ hour', gap='rock at 0', way='the curve has no top',
               road=[('Is it in the table?', 'x², 1/x, sin x, ...'), ('Yes', 'take F(b) − F(a)'), ('Straight inside?', 'e^(2x), cos(3x + 1)'), ('Yes', 'divide by the factor'),
                     ('A partner beside it?', 'x above 1 + x²'), ('Yes', 'logarithm or power'), ('None of these', 'another drawer,'), ('or', '')],
               other='another drawer, or no formula at all', no='no',
               titles=['The curve x² from 0 to 3 with the area 9 below it, and beside it a tool that turns x² into x³/3',
                       'Two boxes, x ln x − x and ln x. One arrow finds the derivative, the other goes back',
                       'The area under e^x from 0 to 2 beside the area under e^(2x) from 0 to 1, with equal heights and half the width',
                       'Two parallel curves, one above the other by 1, from 0 to 1.5',
                       'The curve 1/x² rises without end on both sides of 0. The areas from −2 to −1 and from 1 to 2 are one half each',
                       'Three questions one under the other. Each yes leads to its own tool, and the last no leads to another drawer']),
    'vi': dict(depth='độ sâu x, mét', rate='số giờ cho một mét', work='9 giờ', tool='dụng cụ:', opens='mở được', gives='cho ra', at='3³/3 − 0³/3 = 9',
               back='tính đạo hàm: lúc nào cũng làm được', forth='tìm nguyên hàm: phải lục ngăn kéo', has='trên phiếu', out='kết quả',
               wide='từ 0 đến 2', narrow='từ 0 đến 1', area1='diện tích 6,39', area2='diện tích 3,19',
               alice='Alice: sin²x', oliver='Oliver: −cos²x', both_='cả hai cùng tăng 0,995', one='1', bottom='đáy giếng, 1,5 m', half='½ giờ', gap='vỉa đá ở 0', way='lên mãi không có đỉnh',
               road=[('Có trong bảng không?', 'x², 1/x, sin x, ...'), ('Có', 'lấy F(b) − F(a)'), ('Bên trong là đường thẳng?', 'e^(2x), cos(3x + 1)'), ('Có', 'chia cho hệ số'),
                     ('Có bạn đi kèm không?', 'x ở trên 1 + x²'), ('Có', 'logarit hoặc lũy thừa'), ('Đều không', 'sang ngăn khác,'), ('hay', '')],
               other='sang ngăn khác, hoặc không có công thức nào', no='không',
               titles=['Đường cong x² từ 0 đến 3 với diện tích 9 ở dưới, bên cạnh là dụng cụ biến x² thành x³/3',
                       'Hai ô x ln x − x và ln x. Một mũi tên tính đạo hàm, mũi tên kia đi ngược lại',
                       'Diện tích dưới e^x từ 0 đến 2 đặt cạnh diện tích dưới e^(2x) từ 0 đến 1, cao bằng nhau mà bề ngang chỉ một nửa',
                       'Hai đường cong song song, đường này cao hơn đường kia đúng 1, từ 0 đến 1,5',
                       'Đường cong 1/x² lên cao mãi ở cả hai bên số 0. Diện tích từ −2 đến −1 và từ 1 đến 2 đều bằng một nửa',
                       'Ba câu hỏi xếp từ trên xuống. Mỗi câu trả lời có dẫn đến một dụng cụ, câu không cuối cùng dẫn sang ngăn khác']),
}


def axes(s, x0, y0, right, top, xs=(), ys=(), names=('', '')):
    """Two axes. xs and ys are pairs (place on the sheet, words)."""
    for x, words in xs:
        s.line(x, y0, x, y0 + 5, INK, 1.5)
        s.text(x, y0 + 21, words, size=14)
    for y, words in ys:
        s.line(x0, y, right, y, PALE, 1)
        s.text(x0 - 10, y + 5, words, at='end', size=14)
    s.arrow(x0, y0, right + 14, y0, INK, 1.5, head=8)
    s.arrow(x0, y0, x0, top - 14, INK, 1.5, head=8)
    s.text((x0 + right) / 2, y0 + 44, names[0], size=15)
    s.text(x0 - 24, top - 24, names[1], at='start', size=15)


def under(s, points, y0, colour, opacity=.2):
    s.poly([(points[0][0], y0), *points, (points[-1][0], y0)], colour, opacity=opacity)
    s.curve(points, colour, 3)


def well(t, num):
    s = Sheet(700, 330)
    x0, y0, u, v = 70, 265, 95, 23
    axes(s, x0, y0, x0 + 3.2 * u, y0 - 9.2 * v, [(x0 + i * u, i) for i in range(4)], [(y0 - j * v, j) for j in (1, 4, 9)], (t['depth'], t['rate']))
    under(s, [(x0 + i * u / 40, y0 - (i / 40) ** 2 * v) for i in range(121)], y0, BLUE)
    s.text(x0 + 2.35 * u, y0 - 44, t['work'], bold=True)
    X = 430
    s.text(X, 66, t['tool'], at='start', bold=True)
    for k, (a, b, c) in enumerate(((t['opens'], 'x²', BLUE), (t['gives'], 'x³/3', ORANGE))):
        s.rect(X + k * 130, 92, 110, 78, c, c, 1.6, r=9, opacity=.15)
        s.text(X + 55 + k * 130, 118, a, size=15)
        s.text(X + 55 + k * 130, 150, b, size=20, bold=True)
    s.arrow(X + 185, 178, X + 185, 212, INK, 2)
    s.text(X + 120, 238, t['at'], size=18)
    return s


def books(t, num):
    s = Sheet(700, 210)
    for x, head, words, c in ((40, t['has'], 'ln x', BLUE), (430, t['out'], 'x ln x − x', ORANGE)):
        s.rect(x, 66, 230, 80, c, c, 1.8, r=9, opacity=.15)
        s.text(x + 115, 95, head, size=15)
        s.text(x + 115, 127, words, size=20, bold=True)
    s.path('M155 62C200 16 500 16 540 58', stroke=GREY, width=2.5, extra='stroke-dasharray="7 6"')
    s.arrow(536, 48, 545, 63, GREY, 2.5)
    s.text(350, 20, t['forth'], size=15)
    s.path('M545 150C500 196 200 196 160 154', stroke=INK, width=2.5)
    s.arrow(164, 164, 155, 149, INK, 2.5)
    s.text(350, 206, t['back'], size=15)
    return s


def squeeze(t, num):
    s = Sheet(700, 330)
    y0, u, v = 270, 140, 28
    for x0, wide, a, c, words, area in ((70, 2, 1, BLUE, 'eˣ', t['area1']), (460, 1, 2, ORANGE, 'e²ˣ', t['area2'])):
        axes(s, x0, y0, x0 + wide * u + 14, y0 - 7.6 * v, [(x0 + i * u, i) for i in range(wide + 1)], [(y0 - j * v, j) for j in (1, 7)], (t['wide'] if wide == 2 else t['narrow'], ''))
        under(s, [(x0 + i * wide * u / 80, y0 - exp(a * i * wide / 80) * v) for i in range(81)], y0, c)
        s.text(x0 + (.75 if wide == 2 else .16) * wide * u, y0 - (4.7 if wide == 2 else 3.9) * v, words, at='end' if wide == 2 else 'start', size=20, bold=True)
        s.text(x0 + .5 * wide * u, 26, area, size=16, bold=True)
        # one strip, in both pictures at the same height
        w = wide * u / 10
        s.rect(x0 + 8 * w, y0 - exp(a * .8 * wide) * v, w, exp(a * .8 * wide) * v, c, c, 1.2, opacity=.35)
    s.arrow(390, 150, 430, 150, INK, 2.5)
    return s


def bills(t, num):
    s = Sheet(700, 330)
    x0, y0, u, v = 90, 170, 300, 120
    axes(s, x0, y0, x0 + 1.62 * u, y0 - 1.1 * v, [], [(y0 - j * v, num(j)) for j in (-1, 1)], ('', ''))
    s.line(x0, y0, x0, y0 + 1.1 * v, INK, 1.5)
    s.text(x0 - 10, y0 + 5, '0', at='end', size=14)
    for f, c in ((lambda x: sin(x) ** 2, BLUE), (lambda x: -cos(x) ** 2, ORANGE)):
        s.curve([(x0 + i * DEEP * u / 90, y0 - f(i * DEEP / 90) * v) for i in range(91)], c, 3)
    for x in (.4, .8, 1.2):
        X, top = x0 + x * u, y0 - sin(x) ** 2 * v
        s.size(X, top, X, top + v)
        s.text(X + 10, top + v * (.36 if x != .8 else .3), '1', at='start', size=15, bold=True)
    X = x0 + DEEP * u
    s.line(X, y0 - 1.05 * v, X, y0 + 1.05 * v, GREY, 1.2, '5 5')
    s.text(X, y0 + 1.05 * v + 20, t['bottom'], size=15)
    s.text(X + 24, y0 - .96 * v, t['alice'], at='start', size=15, bold=True)
    s.text(X + 24, y0 + 28, t['oliver'], at='start', size=15, bold=True)
    s.text(x0 + .55 * u, 26, t['both_'], size=15)
    return s


def gap(t, num):
    s = Sheet(700, 330)
    x0, y0, u, v = 350, 280, 140, 62
    for x in (-2, -1, 1, 2):
        s.text(x0 + x * u, y0 + 21, num(x), size=14)
        s.line(x0 + x * u, y0 - 3, x0 + x * u, y0 + 3, INK, 1.5)
    s.arrow(x0 - 2.2 * u, y0, x0 + 2.25 * u, y0, INK, 1.5, head=8)
    s.text(x0 + 2.25 * u + 10, y0 - 10, 'x', size=15)
    s.rect(x0 - 5, 20, 10, y0 - 20, ORANGE, opacity=.35)
    for sign in (1, -1):
        s.curve([(x0 + sign * x * u, y0 - v / x ** 2) for x in (.5 + i / 40 for i in range(61))], BLUE, 3)
        strip = [(x0 + sign * x * u, y0 - v / x ** 2) for x in [1 + i / 20 for i in range(21)]]
        s.poly([(strip[0][0], y0), *strip, (strip[-1][0], y0)], BLUE, opacity=.2)
        s.text(x0 + sign * 1.45 * u, y0 - 48, t['half'], size=16, bold=True)
    s.text(x0, y0 + 21, '0', size=14)
    s.text(x0 + 88, 42, t['way'], at='start', size=15)
    s.text(x0 - 88, 42, t['gap'], at='end', size=16, bold=True)
    s.text(x0 + .82 * u, y0 - 105, '1/x²', at='start', size=17, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 372)
    r = t['road']
    for i in range(3):
        y = 12 + i * 104
        (a, b), (c, d) = r[2 * i], r[2 * i + 1]
        s.rect(40, y, 270, 66, SAND, INK, r=9)
        s.text(175, y + 28, a, bold=True)
        s.text(175, y + 50, b, size=14)
        s.rect(430, y, 230, 66, BLUE, INK, r=9, opacity=.16)
        s.text(545, y + 28, c, bold=True)
        s.text(545, y + 50, d, size=14)
        s.arrow(314, y + 33, 426, y + 33, INK, 2)
        s.arrow(175, y + 70, 175, y + 100, INK, 2)
        s.text(190, y + 91, t['no'], at='start', size=14)
    s.rect(40, 324, 420, 40, ORANGE, INK, r=9, opacity=.18)
    s.text(250, 350, t['other'], bold=True)
    return s


def draw(lang, t, num):
    for i, make in enumerate((well, books, squeeze, bills, gap, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
