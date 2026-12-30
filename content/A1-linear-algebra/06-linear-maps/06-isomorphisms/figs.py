"""The six pictures of A1 6.6, drawn from the numbers of sums.py."""
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import FIRST, SECOND, add, cubed, value

BRASS = '#b58b45'
SUM = add(FIRST, SECOND)
TEXT = {
    'en': dict(
        add='add', ticket='write the ticket', curves='the curves', tickets='the tickets',
        bad=['one ticket, two curves', 'a ticket without a curve', 'tickets that do not add up'], names=['not injective', 'not surjective', 'not linear'], nohook='no hook', last='the last numbers:',
        plane='z = x + y', floor='the floor', x='x', y='y', z='z',
        worlds=['a list', 'a curve', 'a matrix', 'a cash book'], account='account', one='one ticket for all four',
        bells=['isomorphism', 'inverse', 'only zero|vanishes', 'no column|is a mixture', 'columns reach|everything', 'rank n', 'one solution|for each b'], rope='n = nullity + rank, for a square matrix',
        road=[('Tickets', 'they add up like curves'), ('Lose nothing', 'injective'), ('Miss nothing', 'surjective'), ('Isomorphic', 'two worlds, one ticket'), ('Equal dimension', 'if both are finite'), ('Seven bells', 'for square matrices')],
        titles=['Two curves on hooks with the tickets (2, 3, 5) and (1, 0, 4) and the curve of their sum with the ticket (3, 3, 9)',
                'Three faults: two curves with one ticket, a ticket without a hook, and cubed numbers 125 and 64 whose sum is 189 and not 729',
                'The plane z = x + y leans above the floor, and straight under its arrow (1, 2, 3) lies the arrow (1, 2)',
                'A list, a curve, a matrix and a cash book, all with the ticket (5, 0, 2, 7)',
                'Seven bells that hang on one rope, each with a sentence about a square matrix',
                'The steps of the tale: tickets, lose nothing, miss nothing, isomorphic, equal dimension, seven bells']),
    'vi': dict(
        add='cộng', ticket='viết vé', curves='các đường cong', tickets='các tấm vé',
        bad=['một vé, hai đường cong', 'vé không có đường cong', 'vé cộng lại thì sai'], names=['không đơn ánh', 'không toàn ánh', 'không tuyến tính'], nohook='không có móc', last='số cuối trên vé:',
        plane='z = x + y', floor='sàn nhà', x='x', y='y', z='z',
        worlds=['bộ số', 'đường cong', 'ma trận', 'sổ tiền'], account='mục', one='một vé cho cả bốn',
        bells=['đẳng cấu', 'có nghịch đảo', 'chỉ vector 0|biến mất', 'không cột nào|ghép từ cột khác', 'các cột tới được|mọi chỗ', 'hạng n', 'mỗi b có|đúng một nghiệm'], rope='n = số khuyết + hạng, với ma trận vuông',
        road=[('Vé', 'cộng y như đường cong'), ('Không mất gì', 'đơn ánh'), ('Không sót gì', 'toàn ánh'), ('Đẳng cấu', 'hai thế giới, một vé'), ('Số chiều bằng nhau', 'khi cả hai hữu hạn'), ('Bảy quả chuông', 'với ma trận vuông')],
        titles=['Hai đường cong trên móc với vé (2, 3, 5) và (1, 0, 4), cùng đường cong tổng với vé (3, 3, 9)',
                'Ba lỗi: hai đường cong chung một vé, một vé không có móc, và lập phương 125 cộng 64 được 189 chứ không phải 729',
                'Mặt phẳng z = x + y nằm nghiêng phía trên sàn, ngay dưới mũi tên (1, 2, 3) là mũi tên (1, 2)',
                'Một bộ số, một đường cong, một ma trận và một sổ tiền, đều có vé (5, 0, 2, 7)',
                'Bảy quả chuông treo chung một dây, mỗi quả nói một câu về ma trận vuông',
                'Các bước của truyện: vé, không mất gì, không sót gì, đẳng cấu, số chiều bằng nhau, bảy quả chuông']),
}


def pt(v):
    return f'({", ".join(str(x) for x in v)})'.replace('-', '−')


def tag(s, x, y, words, colour=INK, w=92):
    """A paper ticket with a hole."""
    s.rect(x - w / 2, y - 15, w, 30, '#fbf3df', colour, r=5)
    s.dot(x - w / 2 + 9, y, colour, 2.5)
    s.text(x + 5, y + 5, words, colour, size=15, bold=True)


def hung(s, x, y, coeffs, colour, scale=2.6, half=42):
    """A curve that hangs from a hook at (x, y): it is drawn for x from -1 to 1 on a small sheet."""
    s.path(f'M{x} {y}v10a6 6 0 1 0 6 6', 'none', GREY, 3)
    s.rect(x - half - 6, y + 24, 2 * half + 12, 72, '#ffffff', GREY, r=3)
    base = y + 88
    s.line(x - half, base, x + half, base, GREY, 1)
    s.curve([(x + half * k / 20, base - scale * value(coeffs, k / 20)) for k in range(-20, 21)], colour, 3)


def two_ways(t, num):
    s = Sheet(700, 296)
    s.line(20, 34, 680, 34, BRASS, 6)
    spots = [(180, FIRST, BLUE), (330, SECOND, ORANGE), (590, SUM, INK)]
    for x, c, colour in spots:
        hung(s, x, 34, c, colour, 4)
        tag(s, x, 262, pt(c), colour)
        s.arrow(x, 138, x, 240, GREY, 2, dash='5 5')
    s.text(255, 104, '+', size=26, bold=True)
    s.text(255, 270, '+', size=26, bold=True)
    s.arrow(402, 96, 520, 96, INK, 2.6)
    s.text(460, 84, t['add'], size=16, bold=True)
    s.arrow(392, 262, 530, 262, INK, 2.6)
    s.text(460, 250, t['add'], size=16, bold=True)
    s.text(460, 194, t['ticket'], GREY, size=15)
    s.text(12, 101, t['curves'], GREY, at='start', size=14)
    s.text(12, 267, t['tickets'], GREY, at='start', size=14)
    return s


def faults(t, num):
    s = Sheet(700, 290)
    for k, x in enumerate((116, 350, 584)):
        s.text(x, 26, t['bad'][k], size=15, bold=True)
        s.text(x, 278, t['names'][k], ORANGE, size=16, bold=True)
        if k:
            s.line(x - 117, 40, x - 117, 262, GREY, 1, dash='4 5')
    hung(s, 62, 44, (2, 3, 5), BLUE, 4, 38)
    hung(s, 172, 44, (2, 8, 5), BLUE, 4, 38)
    s.arrow(62, 146, 104, 200, INK, 2)
    s.arrow(172, 146, 130, 200, INK, 2)
    tag(s, 117, 220, '(2, 5)')
    s.path('M292 78h116v72h-116z', 'none', ORANGE, 1.8, extra='stroke-dasharray="6 5"')
    s.text(350, 119, t['nohook'], ORANGE, size=15)
    s.arrow(350, 200, 350, 164, INK, 2)
    tag(s, 350, 220, '(1, 1, 1, 7)', w=112)
    a, b, c = (cubed(v)[-1] for v in (FIRST, SECOND, SUM))
    s.text(584, 62, t['last'], GREY, size=15)
    s.text(584, 92, f'5³ + 4³ = {a} + {b}', size=17)
    s.text(584, 124, f'= {a + b}', ORANGE, size=20, bold=True)
    s.text(584, 178, '(5 + 4)³ = 9³', size=17)
    s.text(584, 210, f'= {c}', BLUE, size=20, bold=True)
    return s


def solid(x0, y0, u):
    """A room seen from the front: x to the lower left, y to the right, z up."""
    return lambda x, y, z: (x0 - .62 * u * x + u * y, y0 + .5 * u * x - u * z)


def leaning(t, num):
    s = Sheet(700, 340)
    p = solid(280, 262, 52)
    floor = [(0, 0), (2, 0), (2, 3), (0, 3)]
    s.poly([p(x, y, 0) for x, y in floor], fill=SAND, stroke=GREY, width=1.5)
    for v, name, dx, dy in (((2.5, 0, 0), 'x', -10, 10), ((0, 3.6, 0), 'y', 12, 5), ((0, 0, 3), 'z', 0, -10)):
        s.arrow(*p(0, 0, 0), *p(*v), GREY, 1.5, head=9)
        s.text(p(*v)[0] + dx, p(*v)[1] + dy, t[name], GREY, size=16, italic=True)
    s.poly([p(x, y, x + y) for x, y in floor], fill=BLUE, stroke=BLUE, width=1.5, opacity=.3)
    for k in range(1, 3):
        s.line(*p(0, k, k), *p(2, k, 2 + k), BLUE, 1)
    s.line(*p(1, 0, 1), *p(1, 3, 4), BLUE, 1)
    for x, y in floor[1:]:
        s.line(*p(x, y, 0), *p(x, y, x + y), GREY, 1.3, dash='3 5')
    s.line(*p(1, 2, 0), *p(1, 2, 3), INK, 2, dash='6 5')
    s.arrow(*p(0, 0, 0), *p(1, 2, 0), ORANGE, 4.5, head=13)
    s.arrow(*p(0, 0, 0), *p(1, 2, 3), INK, 4.5, head=13)
    for v, w in (((1, 2, 3), 74), ((1, 2, 0), 52)):
        s.rect(p(*v)[0] + 10, p(*v)[1] - 10, w, 22, '#ffffff', r=4, opacity=.9)
    s.text(p(1, 2, 3)[0] + 14, p(1, 2, 3)[1] + 7, '(1, 2, 3)', at='start', size=17, bold=True)
    s.text(p(1, 2, 0)[0] + 14, p(1, 2, 0)[1] + 7, '(1, 2)', ORANGE, at='start', size=17, bold=True)
    s.text(p(0, 3, 3)[0] + 12, p(0, 3, 3)[1] - 34, t['plane'], BLUE, at='start', size=17, bold=True)
    s.text(p(1.4, 3, 0)[0] + 16, p(1.4, 3, 0)[1] + 8, t['floor'], GREY, at='start', size=15)
    return s


def counter(t, num):
    s = Sheet(700, 330)
    for k, x in enumerate((95, 265, 435, 605)):
        s.rect(x - 74, 14, 148, 136, '#ffffff', GREY, r=8)
        s.text(x, 40, t['worlds'][k], size=16, bold=True)
        s.arrow(x, 156, 350 + (x - 350) * .36, 212, INK, 2)
    s.text(95, 102, '5, 0, 2, 7', size=20)
    s.line(212, 128, 318, 128, GREY, 1)
    s.curve([(265 + 46 * k / 20, 128 - 5 * value((5, 0, 2, 7), k / 20)) for k in range(-20, 21)], BLUE, 3)
    s.matrix(395, 62, [['5', '0'], ['2', '7']], w=37, h=30)
    for i, v in enumerate((5, 0, 2, 7)):
        s.text(560, 68 + 22 * i, f"{t['account']} {i + 1}", GREY, at='start', size=14)
        s.text(664, 68 + 22 * i, str(v), at='end', size=15, bold=True)
    tag(s, 350, 236, '(5, 0, 2, 7)', w=130)
    s.rect(120, 262, 460, 52, BRASS, INK, r=4, opacity=.55)
    s.text(350, 294, t['one'], size=17, bold=True)
    return s


def bells(t, num):
    s = Sheet(700, 260)
    s.line(10, 24, 690, 24, BRASS, 7)
    places = [48 + 98 * k for k in range(7)]
    s.path('M14 62' + ''.join(f'Q{x - 40} 78 {x} 58' for x in places) + 'Q664 66 684 122', 'none', ORANGE, 4)
    for k, x in enumerate(places):
        s.line(x, 24, x, 74, INK, 2)
        s.path(f'M{x-8} 74h16c10 6 10 34 20 46h-56c10 -12 10 -40 20 -46z', BRASS, INK, 1.5)
        s.dot(x, 126, INK, 5)
        s.text(x, 106, str(k + 1), size=17, bold=True)
        if k % 2:
            s.line(x, 134, x, 176, GREY, 1.2, dash='3 4')
        for i, part in enumerate(t['bells'][k].split('|')):
            s.text(x, 158 + 34 * (k % 2) + 18 * i, part, size=14)
    s.text(350, 246, t['rope'], ORANGE, size=16, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


PICTURES = [two_ways, faults, leaning, counter, bells, road]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
