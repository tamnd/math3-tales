"""The nine pictures of A1 3.1, drawn from the numbers of the machine with four windows."""
from math import cos, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FLIP, HOUSE, LEAN, ORDER, PRESS, SCALES, STRETCH, TURN, A, X, column, times, turn

TEXT = {
    'en': dict(
        before='before', after='after', first='first arrow', second='second arrow', origin='origin', x='to the right', y='up',
        names=['reflection', 'shear', 'quarter turn', 'shadow'], start='the house', want='What Oliver wanted', get='What the dials can do',
        nail='The nail: (0, 0) stays at (0, 0)', step='one square to the right', goods=['tea', 'sugar', 'flour'], order='order',
        out=['weight', 'price'], units=['9 kg', '13 coins'], col1='column 1', col2='column 2',
        road=[('Two short arrows', 'where do they land?'), ('Two columns', 'the matrix A'), ('A times x', 'keep the recipe'),
              ('Two promises', 'sums and multiples'), ('Limits', 'the origin stays'), ('Any size', '3 numbers in, 2 out')],
        titles=['A small house goes into a box with the numbers 2, 0, 0, 1 and comes out twice as wide and as tall as before',
                'The arrow (1, 0) lands at (2, 1) and the arrow (0, 1) lands at (-1, 1)',
                'The arrow (3, 1) is three first arrows and one second arrow, before the machine and after it, and it lands at (5, 4)',
                'A net of squares becomes a net of equal leaning windows, and the origin stays',
                'Five pictures of the same house: as it was, reflected, sheared, turned by a quarter, and pressed flat to its shadow',
                'A circle with two short arrows that are turned by 30 degrees',
                'On the left the house moves one square to the right. On the right two houses have changed, and their corner stays at the origin',
                'The order 2, 1, 1 goes into a box with two rows and three columns, and 9 kilograms and 13 coins come out',
                'Six steps: two short arrows, two columns, A times x, two promises, limits, any size']),
    'vi': dict(
        before='trước', after='sau', first='mũi tên thứ nhất', second='mũi tên thứ hai', origin='gốc', x='sang phải', y='lên trên',
        names=['đối xứng', 'trượt xiêu', 'quay ¼ vòng', 'ép thành bóng'], start='ngôi nhà', want='Điều Oliver muốn', get='Điều núm vặn làm được',
        nail='Cái đinh: (0, 0) vẫn ở (0, 0)', step='dời sang phải một ô', goods=['trà', 'đường', 'bột'], order='đơn hàng',
        out=['khối lượng', 'giá'], units=['9 kg', '13 đồng xu'], col1='cột 1', col2='cột 2',
        road=[('Hai mũi tên ngắn', 'dừng ở đâu?'), ('Hai cột', 'ma trận A'), ('A nhân x', 'giữ nguyên công thức'),
              ('Hai lời hứa', 'cộng và kéo giãn'), ('Giới hạn', 'gốc đứng yên'), ('Cỡ nào cũng được', 'vào 3 số, ra 2 số')],
        titles=['Một ngôi nhà nhỏ đi vào chiếc hộp có các số 2, 0, 0, 1 rồi đi ra rộng gấp đôi và cao như cũ',
                'Mũi tên (1, 0) dừng ở (2, 1), mũi tên (0, 1) dừng ở (-1, 1)',
                'Mũi tên (3, 1) gồm ba mũi tên thứ nhất và một mũi tên thứ hai, trước và sau cỗ máy, và dừng ở (5, 4)',
                'Lưới ô vuông trở thành lưới những khung cửa nghiêng bằng nhau, gốc đứng yên',
                'Năm hình của cùng một ngôi nhà: ban đầu, đối xứng, trượt, quay một phần tư vòng, và bẹp thành cái bóng',
                'Một đường tròn với hai mũi tên ngắn được quay 30 độ',
                'Bên trái ngôi nhà dời sang phải một ô. Bên phải hai ngôi nhà đã biến dạng, góc nhà vẫn ở gốc tọa độ',
                'Đơn hàng 2, 1, 1 đi vào hộp có hai hàng ba cột, ra 9 ki-lô-gam và 13 đồng xu',
                'Sáu bước: hai mũi tên ngắn, hai cột, A nhân x, hai lời hứa, giới hạn, cỡ nào cũng được']),
}


def machine(s, x, y, m, num, w=46, h=38):
    """The wooden box with its windows. (x, y) is its left upper corner. It returns the width and the height."""
    wide, high = len(m[0]) * (w + 8) + 22, len(m) * (h + 8) + 22
    s.rect(x, y, wide, high, SAND, INK, 2, r=8)
    for i, row in enumerate(m):
        for j, v in enumerate(row):
            s.rect(x + 15 + j * (w + 8), y + 15 + i * (h + 8), w, h, '#fff', INK, 1.5, r=4)
            s.text(x + 15 + j * (w + 8) + w / 2, y + 15 + i * (h + 8) + h / 2 + 7, num(v), size=19, bold=True)
    return wide, high


def net(s, x0, y0, u, xs, ys):
    """A sheet of squared paper with two thin axes. It returns the place of a point."""
    (a, b), (c, d) = xs, ys
    for i in range(a, b + 1):
        s.line(x0 + i * u, y0 - c * u, x0 + i * u, y0 - d * u, GREY if i == 0 else PALE, 1.5 if i == 0 else 1)
    for j in range(c, d + 1):
        s.line(x0 + a * u, y0 - j * u, x0 + b * u, y0 - j * u, GREY if j == 0 else PALE, 1.5 if j == 0 else 1)
    return lambda x, y: (x0 + x * u, y0 - y * u)


def house(s, p, m=((1, 0), (0, 1)), shift=(0, 0), colour=BLUE):
    """The small house after the matrix m. The door shows which side is the left one."""
    def at(q):
        a, b = times(m, q)
        return p(a + shift[0], b + shift[1])

    s.poly([at(q) for q in HOUSE], colour, colour, 2, .22)
    s.poly([at(q) for q in ((.3, 0), (.8, 0), (.8, .65), (.3, .65))], colour, colour, 1.5, .75)


def first(t, num):
    s = Sheet(700, 230)
    for x0, word, m, b in ((60, t['before'], ((1, 0), (0, 1)), 3), (470, t['after'], STRETCH, 5)):
        p = net(s, x0, 175, 38, (0, b), (0, 3))
        house(s, p, m)
        s.dot(*p(0, 0), INK, 4)
        s.text(p(b / 2, 0)[0], 210, word, size=16, bold=True)
    wide, high = machine(s, 250, 62, STRETCH, num)
    s.arrow(182, 62 + high / 2, 243, 62 + high / 2, INK, 2.5)
    s.arrow(250 + wide + 7, 62 + high / 2, 250 + wide + 66, 62 + high / 2, INK, 2.5)
    return s


def two_arrows(t, num):
    s = Sheet(700, 300)
    p = net(s, 70, 220, 46, (0, 3), (0, 3))
    s.arrow(*p(0, 0), *p(1, 0), BLUE, 4)
    s.arrow(*p(0, 0), *p(0, 1), ORANGE, 4)
    s.text(p(1, 0)[0] + 8, 212, '(1, 0)', at='start')
    s.text(p(0, 1)[0] + 9, p(0, 1)[1] - 6, '(0, 1)', at='start')
    s.text(p(1.5, 0)[0], 276, t['before'], bold=True)
    wide, high = machine(s, 262, 98, A, num)
    for j, (colour, word) in enumerate(((BLUE, t['col1']), (ORANGE, t['col2']))):
        s.rect(262 + 11 + j * 54, 108, 54, high - 20, 'none', colour, 3, r=7)
        s.text(262 + (6 if j == 0 else 124), 84, word, at='start' if j == 0 else 'end', size=14)
    s.arrow(214, 98 + high / 2, 254, 98 + high / 2)
    s.arrow(262 + wide + 8, 98 + high / 2, 262 + wide + 48, 98 + high / 2)
    q = net(s, 520, 220, 46, (-2, 3), (0, 3))
    s.arrow(*q(0, 0), *q(*column(A, 0)), BLUE, 4)
    s.arrow(*q(0, 0), *q(*column(A, 1)), ORANGE, 4)
    s.text(q(2, 1)[0] + 8, q(2, 1)[1] - 6, '(2, 1)', at='start')
    s.text(q(-1, 1)[0], q(-1, 1)[1] - 10, f'({num(-1)}, 1)')
    s.text(q(.5, 0)[0], 276, t['after'], bold=True)
    for z in (p, q):
        s.dot(*z(0, 0), INK, 4)
        s.text(z(0, 0)[0], 242, t['origin'], '#666', size=14)
    return s


def recipe(t, num):
    s = Sheet(700, 330)
    p = net(s, 40, 260, 46, (0, 4), (0, 3))
    q = net(s, 370, 260, 46, (0, 6), (0, 5))
    for z, a, b in ((p, (1, 0), (0, 1)), (q, column(A, 0), column(A, 1))):
        for i in range(X[0]):
            s.arrow(*z(i * a[0], i * a[1]), *z((i + 1) * a[0], (i + 1) * a[1]), BLUE, 4)
        end = (X[0] * a[0], X[0] * a[1])
        tip = (end[0] + b[0], end[1] + b[1])
        s.arrow(*z(*end), *z(*tip), ORANGE, 4)
        s.arrow(*z(0, 0), *z(*tip), INK, 2.5, '7 5')
        s.dot(*z(0, 0), INK, 4)
        s.text(z(*tip)[0] + (10 if z is p else 0), z(*tip)[1] - 11, f'({tip[0]}, {tip[1]})', bold=True)
    s.arrow(256, 175, 336, 175, INK, 2.5)
    s.text(296, 160, 'A', size=20, bold=True)
    s.text(p(2, 0)[0], 288, t['before'], bold=True)
    s.text(q(3, 0)[0], 288, t['after'], bold=True)
    s.line(150, 312, 180, 312, BLUE, 4)
    s.text(188, 317, '3 × ' + t['first'], at='start', size=15)
    s.line(390, 312, 420, 312, ORANGE, 4)
    s.text(428, 317, '1 × ' + t['second'], at='start', size=15)
    return s


def nets(t, num):
    s = Sheet(700, 340)
    for x0, y0, u, m, word in ((140, 165, 32, ((1, 0), (0, 1)), t['before']), (500, 165, 32, A, t['after'])):
        def p(x, y, m=m, x0=x0, y0=y0, u=u):
            a, b = times(m, (x, y))
            return x0 + a * u, y0 - b * u
        n = 2
        for i in range(-n, n + 1):
            s.line(*p(i, -n), *p(i, n), ORANGE, 2.5 if i == 0 else 1.1)
            s.line(*p(-n, i), *p(n, i), BLUE, 2.5 if i == 0 else 1.1)
        s.poly([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], INK, INK, 2, .16)
        s.dot(*p(0, 0), INK, 5)
        s.text(x0, 330, word, bold=True)
    s.arrow(235, 165, 295, 165, INK, 2.5)
    s.text(265, 150, 'A', size=20, bold=True)
    return s


def gallery(t, num):
    s, u = Sheet(700, 220), 32
    places = [(30, ((1, 0), (0, 1)), t['start']), (162, FLIP, t['names'][0]), (294, LEAN, t['names'][1]),
              (490, TURN, t['names'][2]), (558, PRESS, t['names'][3])]
    for x0, m, word in places:
        a = -2 if m is TURN else 0
        b = 1 if m is TURN else 3
        p = net(s, x0, 160, u, (a, b), (0, 4))
        house(s, p, m)
        if m is PRESS:
            s.line(*p(0, 0), *p(2, 0), BLUE, 6)
        s.dot(*p(0, 0), INK, 5)
        s.text(p((a + b) / 2, 0)[0], 198, word, size=15, bold=True)
    return s


def rotation(t, num):
    s, x0, y0, r, d = Sheet(700, 330), 330, 250, 190, 30
    c, sn = cos(radians(d)), sin(radians(d))
    s.line(x0 - r - 25, y0, x0 + r + 30, y0, GREY, 1.5)
    s.line(x0, y0 + 25, x0, y0 - r - 25, GREY, 1.5)
    s.arc(x0, y0, r, 0, 180, GREY, 1.5)
    s.arrow(x0, y0, x0 + r, y0, BLUE, 2.5, '6 5')
    s.arrow(x0, y0, x0, y0 - r, ORANGE, 2.5, '6 5')
    s.arrow(x0, y0, x0 + r * c, y0 - r * sn, BLUE, 4)
    s.arrow(x0, y0, x0 - r * sn, y0 - r * c, ORANGE, 4)
    s.arc(x0, y0, 62, 0, d)
    s.arc(x0, y0, 62, 90, 90 + d)
    s.text(x0 + 82, y0 - 14, '30°')
    s.text(x0 - 22, y0 - 78, '30°')
    s.text(x0 + r * c + 12, y0 - r * sn - 4, '(cos 30°, sin 30°)', at='start')
    s.text(x0 + r * c + 12, y0 - r * sn + 17, f'≈ ({num(turn(d)[0][0])}; {num(.5)})' if ',' in num(.5) else f'≈ ({num(turn(d)[0][0])}, {num(.5)})', at='start')
    s.text(x0 - r * sn - 26, y0 - r * c - 14, f'({num(-1)[0]}sin 30°, cos 30°)', at='end')
    s.text(x0 - r * sn - 26, y0 - r * c + 7, f'≈ ({num(-.5)}; {num(turn(d)[0][0])})' if ',' in num(.5) else f'≈ ({num(-.5)}, {num(turn(d)[0][0])})', at='end')
    s.text(x0 + r + 6, y0 + 22, '(1, 0)')
    s.text(x0 + 10, y0 - r - 12, '(0, 1)', at='start')
    s.dot(x0, y0, INK, 5)
    s.text(x0, y0 + 46, t['origin'], '#666', size=14)
    return s


def nail(t, num):
    s = Sheet(700, 270)
    p = net(s, 50, 200, 42, (0, 5), (0, 3))
    house(s, p, colour=GREY)
    house(s, p, shift=(1, 0), colour=ORANGE)
    s.dot(*p(0, 0), INK, 5)
    s.arrow(*p(0, 2.55), *p(1, 2.55), INK, 2.5)
    s.text(p(1.2, 0)[0], p(0, 2.55)[1] + 5, t['step'], at='start', size=14)
    s.text(p(2.5, 0)[0], 34, t['want'], bold=True)
    q = net(s, 420, 200, 42, (0, 5), (0, 3))
    house(s, q, ((1, 0), (0, 1)), colour=GREY)
    house(s, q, ((1.5, 1), (0, 1)), colour=BLUE)
    s.text(q(2.5, 0)[0], 34, t['get'], bold=True)
    x, y = q(0, 0)
    s.dot(x, y, INK, 7)
    s.line(x, y, x - 16, y - 16, INK, 3)
    s.text(q(2.4, 0)[0], 240, t['nail'], size=15)
    s.line(x + 2, y + 9, x + 6, y + 26, INK, 1.2)
    return s


def scales(t, num):
    s = Sheet(700, 250)
    s.text(74, 30, t['order'], bold=True)
    for i, (n, word) in enumerate(zip(ORDER, t['goods'], strict=True)):
        s.cell(82, 52 + i * 46, 46, 38, num(n), BLUE, .2, bold=True)
        s.text(74, 77 + i * 46, word, at='end', size=15)
    x, y = 210, 74
    wide, high = machine(s, x, y, SCALES, num)
    for j, word in enumerate(t['goods']):
        s.text(x + 38 + j * 54, y - 12, word, size=15)
    s.arrow(140, y + high / 2, x - 8, y + high / 2, INK, 2.5)
    s.arrow(x + wide + 8, y + high / 2, x + wide + 60, y + high / 2, INK, 2.5)
    for i, word in enumerate(t['out']):
        s.text(x + wide + 74, y + 40 + i * 46, f'{word}:', at='start', size=16)
        s.text(x + wide + 164, y + 40 + i * 46, t['units'][i], at='start', size=17, bold=True)
    total = times(SCALES, ORDER)
    rows = [' + '.join(f'{num(a)} × {num(b)}' for a, b in zip(row, ORDER, strict=True)) + f' = {num(v)}' for row, v in zip(SCALES, total, strict=True)]
    s.text(180, 220, rows[0], size=15)
    s.text(520, 220, rows[1], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [first, two_arrows, recipe, nets, gallery, rotation, nail, scales, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
