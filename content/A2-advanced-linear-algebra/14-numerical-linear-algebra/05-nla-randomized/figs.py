"""The six pictures of A2 14.5, drawn from the six jars and the large table."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BOWLS, DICE, JARS, SIGMA, K, mean_error

EXTRA = range(11)
PLAIN, PASS = ([mean_error(p, q) for p in EXTRA] for q in (0, 1))
TEXT = {
    'en': dict(
        jar='jar {}', bowl='bowl', spoons='spoons', pot=['pot 1', 'pot 2'], bowls='bowl {}', one='one line, one soup',
        extra='extra bowls', error='mean error', plain='bowls', again='with one more pass', best='the best possible',
        space='all mixtures of the bowls', new='new bowl y', shadow='its shadow', rest='the rest',
        face='spoons from the wrong jar', err='error of the test bowl', zero='only here it is 0',
        road=[('Two jars', 'the shelf can deceive'), ('Two bowls', 'all jars have a say'), ('The same soup twice', 'once in 144'),
              ('Dice fall last', 'no shelf is a trap'), ('The test bowl', 'at most 1/6'), ('Extra bowls', 'for the dust')],
        titles=['Six jars with two colours of soup, under each the number of its die, and a bowl into which all pour',
                'A plane with the amounts from pot 1 and pot 2. Bowls 1 and 2 lie on one dashed line through 0, bowl 3 lies beside it',
                'Six points on a slanting line: the error of the test bowl for one to six spoons. Only one of them is 0',
                'A slanted sheet with the shadow of a new bowl in it, and the rest at a right angle to the sheet',
                'Three falling curves for 0 to 10 extra bowls. The bowls begin at 2.3 and end at 0.7, with one more pass they begin at 1.3 and end at 0.25, the best possible begins at 1 and ends at 0.2',
                'Six steps: two jars, two bowls, the same soup twice, dice fall last, the test bowl, extra bowls']),
    'vi': dict(
        jar='hũ {}', bowl='bát', spoons='số thìa', pot=['nồi 1', 'nồi 2'], bowls='bát {}', one='một đường, một vị canh',
        extra='số bát thêm', error='sai số trung bình', plain='các bát', again='thêm một lượt', best='tốt nhất có thể',
        space='mọi tổ hợp của các bát', new='bát mới y', shadow='bóng của nó', rest='phần dư',
        face='số thìa từ hũ sai', err='sai số của bát thử', zero='chỉ ở đây bằng 0',
        road=[('Hai cái hũ', 'cái kệ có thể lừa'), ('Hai cái bát', 'hũ nào cũng có phần'), ('Hai lần một vị', '144 lần có một'),
              ('Gieo sau cùng', 'không kệ nào bẫy nổi'), ('Bát để thử', 'nhiều nhất 1/6'), ('Bát thêm', 'để đối phó với bụi')],
        titles=['Sáu hũ canh hai màu, dưới mỗi hũ là số chấm xúc xắc của nó, và một cái bát mà tất cả cùng đổ vào',
                'Mặt phẳng ghi lượng từ nồi 1 và nồi 2. Bát 1 và bát 2 nằm trên cùng một đường nét đứt đi qua 0, bát 3 nằm bên cạnh',
                'Sáu điểm trên một đường xiên: sai số của bát thử khi múc một đến sáu thìa. Chỉ một điểm bằng 0',
                'Một tấm phẳng nghiêng chứa bóng của bát mới, và phần dư vuông góc với tấm ấy',
                'Ba đường đi xuống khi thêm 0 đến 10 bát. Các bát đi từ 2,3 xuống 0,7, thêm một lượt thì từ 1,3 xuống 0,25, tốt nhất có thể thì từ 1 xuống 0,2',
                'Sáu chặng: hai cái hũ, hai cái bát, hai lần một vị, gieo sau cùng, bát để thử, bát thêm']),
}
PIPS = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)]}


def draw(lang, t, num):
    title = iter(t['titles'])
    # 1 jars, dice, bowl
    s = Sheet(700, 330)
    for i, (a, b) in enumerate(JARS):
        x = 30 + i * 112
        high = 20 * (a + b)
        y = 130
        s.rect(x, y - 20 * b, 76, 20 * b, ORANGE, r=0, opacity=.7)
        s.rect(x, y - high, 76, 20 * a, BLUE, r=0, opacity=.7)
        s.path(f'M{x} 38v82q0 12 12 12h52q12 0 12 -12v-82', stroke=INK, width=2)
        s.text(x + 38, 26, t['jar'].format(i + 1), size=15)
        s.rect(x + 23, 146, 30, 30, '#fff', INK, 1.5, 6)
        for px, py in PIPS[DICE[i]]:
            s.dot(x + 38 + 8 * px, 161 + 8 * py, INK, 3)
        s.line(x + 38, 182, 350 + (x + 38 - 350) * .42, 232, GREY, 1.5)
    s.path('M215 236h270q-8 72 -90 74h-90q-82 -2 -90 -74z', fill=SAND, stroke=INK, width=2.5)
    for k, (pot, colour, v) in enumerate(((t['pot'][0], BLUE, 12), (t['pot'][1], ORANGE, 9))):
        s.text(350, 264 + 26 * k, f'{v} \u00d7 {pot}', colour, bold=True, size=18)
    s.save('01', lang, next(title))

    # 2 the three bowls
    s = Sheet(700, 330)
    p = s.plane(90, 280, 15, (0, 30), (0, 20), unit_y=12, grid=False, numbers=False, names=t['pot'])
    for v in (10, 20, 30):
        s.line(*p(v, 0), p(v, 0)[0], 286, GREY, 1.5)
        s.text(p(v, 0)[0], 304, v, GREY, size=14)
    for v in (10, 20):
        s.line(84, p(0, v)[1], *p(0, v), GREY, 1.5)
        s.text(78, p(0, v)[1] + 5, v, GREY, 'end', 14)
    s.line(*p(0, 0), *p(27, 20.25), GREY, 1.5, '6 5')
    for n, b in enumerate(BOWLS):
        colour = BLUE if n < 2 else ORANGE
        s.arrow(*p(0, 0), *p(*b), colour, 3)
    s.dot(*p(*BOWLS[0]), BLUE, 6)
    c = ';' if lang == 'vi' else ','
    for n, (b, dx, dy, at) in enumerate(zip(BOWLS, (-10, 14, 14), (-8, 4, 14), ('end', 'start', 'start'), strict=True)):
        s.text(p(*b)[0] + dx, p(*b)[1] + dy, f"{t['bowls'].format(n + 1)} ({b[0]}{c} {b[1]})", BLUE if n < 2 else ORANGE, at, bold=True)
    s.text(p(17.5, 16)[0], p(17.5, 16)[1], t['one'], GREY, 'end')
    s.save('02', lang, next(title))

    # 3 the error of the test bowl against one die: the others leave -3 times m
    s = Sheet(700, 250)
    s.arrow(110, 130, 600, 130, GREY, 1.5)
    s.arrow(110, 232, 110, 30, GREY, 1.5)
    s.text(122, 40, t['err'], at='start', size=15)
    s.line(140, 130 + 28 * 2.27, 560, 130 - 28 * 3.33, PALE, 2)
    for d in range(1, 7):
        x, y = 110 + 75 * d - 15, 130 - 28 * (d - 3)
        s.dot(x, y, ORANGE if d == 3 else BLUE, 7)
        s.text(x, 154 if d > 2 else 120, d, GREY, size=15)
    s.text(350, 236, t['face'], size=15)
    s.text(345, 186, t['zero'], ORANGE, 'start', bold=True)
    s.line(322, 138, 342, 172, ORANGE, 1.2, '3 3')
    s.save('03', lang, next(title))

    # 4 the rest
    s = Sheet(700, 300)
    s.poly([(70, 250), (450, 270), (630, 180), (250, 160)], SAND, GREY, 1.5)
    s.text(110, 244, t['space'], at='start', size=15)
    s.arrow(220, 205, 470, 205, GREY, 3)
    s.arrow(220, 205, 470, 62, BLUE, 3.5)
    s.arrow(470, 205, 470, 62, ORANGE, 3.5)
    s.path('M456 205v-14h14', stroke=GREY, width=1.5)
    s.text(330, 118, t['new'], BLUE, 'end', bold=True)
    s.text(350, 226, t['shadow'], GREY, bold=True)
    s.text(482, 132, t['rest'], ORANGE, 'start', bold=True)
    s.save('04', lang, next(title))

    # 5 the errors
    s = Sheet(700, 340)
    p = s.plane(90, 280, 40, (0, 10), (0, 3), unit_y=80, grid=False, numbers=False, names=('', ''))
    for v in (0, 1, 2):
        s.line(*p(0, v), *p(10.2, v), PALE, 1.5)
        s.text(78, p(0, v)[1] + 5, v, GREY, 'end', 15)
    for v in range(0, 11, 2):
        s.text(p(v, 0)[0], 302, v, GREY, size=15)
    s.text(p(5, 0)[0], 328, t['extra'], size=15)
    s.text(104, 34, t['error'], at='start', size=15)
    for data, c, name, dy in ((PLAIN, ORANGE, 'plain', 0), (PASS, BLUE, 'again', -12), ([SIGMA[K + e] / SIGMA[K] for e in EXTRA], INK, 'best', 14)):
        pts = [p(n, v) for n, v in enumerate(data)]
        s.curve(pts, c, 2)
        for z in pts:
            s.dot(*z, c, 4.5)
        s.text(pts[-1][0] + 24, pts[-1][1] + 5 + dy, t[name], c, 'start', bold=True)
    s.save('05', lang, next(title))

    s = Sheet(700, 218)
    s.road(t['road'])
    s.save('06', lang, next(title))


both(draw, TEXT)
