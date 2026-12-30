"""The nine pictures of A1 3.3: the lever, the press with two animals, the area, the two bills, the ribbon and the double table."""
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BACK, BILLS, BOTH, CHEESE, PRICES, SCALES, SLY, TURN, I, M, times

HOUSE = ((0, 0), (2, 0), (2, 1), (1, 2), (0, 1))
GIRAFFE = ((0, 1.7), (.15, 2), (1.2, 2.1), (1.55, 3.7), (1.5, 4.05), (1.6, 4.3), (1.68, 4.05), (2, 3.85), (2, 3.65), (1.8, 3.65), (1.62, 1.6),
           (1.62, 0), (1.42, 0), (1.35, 1.35), (.45, 1.35), (.38, 0), (.18, 0), (.18, 1.5), (0, 1.1))
HEDGEHOG = ((0, .3), (.12, .5), (.1, .62), (.3, .7), (.32, .86), (.52, .86), (.6, 1), (.8, .92), (.95, 1), (1.1, .88), (1.28, .86), (1.32, .7), (1.52, .62),
            (1.6, .45), (2, .28), (1.62, .12), (1.5, .12), (1.5, 0), (1.32, 0), (1.3, .1), (.6, .1), (.58, 0), (.4, 0), (.38, .12), (.14, .12))
TEXT = {
    'en': dict(
        forwards='forwards', back='BACK', land='they land here', same='the same line', press='the press', area='area', before='before', after='after', prices=['tea', 'biscuits'],
        bills=['first bill', 'second bill'], turn='turn', stretch='stretch', undo_s='undo the stretch', undo_r='undo the turn',
        steps=['at the start', 'row 1 minus row 2', 'row 2 minus row 1'], tea='11 tins of tea', flour='5 sacks of flour', sugar='18 bags of sugar',
        result='36 kg, 54 coins', out='go in',
        road=[('The lever', 'A inverse undoes A'), ('The press', 'two in, one out'), ('The area', 'ad − bc is not 0'),
              ('Two bills', 'solve A x = b'), ('The ribbon', 'last one first'), ('Double table', 'any size')],
        titles=['A small house goes through the machine 2, 0, 0, 3 and becomes large, and with the lever BACK it becomes small again',
                'The arrows (1, -1) and (-1, 2) are sent to (1, 0) and (0, 1)',
                'A tall giraffe and a low hedgehog of the same width become the same line under the press',
                'A square becomes a leaning window with the area 1 under one machine, and a line with the area 0 under another',
                'The prices 4 and 3 go in and the bills 11 and 7 come out, and the lever leads back',
                'The candle is turned and then stretched. On the way back the stretch is undone first and the turn second',
                'Three double tables: after two row steps the left half is the identity and the right half is 1, -1, -1, 2',
                'Eleven tins of tea with five sacks of flour, and eighteen bags of sugar, give the same 36 kilograms and 54 coins',
                'Six steps: the lever, the press, the area, two bills, the ribbon, the double table']),
    'vi': dict(
        forwards='chạy tới', back='TRỞ LẠI', land='hai mũi tên về đây', same='cùng một cái vạch', press='máy ép', area='diện tích', before='trước', after='sau', prices=['trà', 'bánh quy'],
        bills=['hóa đơn 1', 'hóa đơn 2'], turn='quay', stretch='kéo giãn', undo_s='xóa phép kéo giãn', undo_r='xóa phép quay',
        steps=['ban đầu', 'hàng 1 trừ hàng 2', 'hàng 2 trừ hàng 1'], tea='11 hộp trà', flour='5 bao bột', sugar='18 túi đường',
        result='36 kg, 54 đồng xu', out='đưa vào',
        road=[('Cần gạt', 'nghịch đảo xóa A'), ('Máy ép', 'hai vào, một ra'), ('Diện tích', 'ad − bc khác 0'),
              ('Hai hóa đơn', 'giải A x = b'), ('Cái nơ', 'sau cùng gỡ trước'), ('Bảng đôi', 'cỡ nào cũng được')],
        titles=['Ngôi nhà nhỏ qua cỗ máy 2, 0, 0, 3 thì lớn lên, gạt cần TRỞ LẠI thì nhỏ lại như cũ',
                'Hai mũi tên (1, -1) và (-1, 2) được đưa về (1, 0) và (0, 1)',
                'Hươu cao cổ cao và nhím thấp có cùng bề rộng, qua máy ép thành cùng một cái vạch',
                'Ô vuông qua cỗ máy này thành khung cửa nghiêng có diện tích 1, qua cỗ máy kia thành đoạn thẳng có diện tích 0',
                'Giá 4 và 3 đi vào, hóa đơn 11 và 7 đi ra, cần gạt đưa ngược trở lại',
                'Cây nến qua phép quay rồi phép kéo giãn. Trên đường về, xóa phép kéo giãn trước, xóa phép quay sau',
                'Ba bảng đôi: sau hai bước, nửa trái là ma trận đơn vị, nửa phải là 1, -1, -1, 2',
                'Mười một hộp trà với năm bao bột, và mười tám túi đường, cùng cho 36 ki-lô-gam và 54 đồng xu',
                'Sáu bước: cần gạt, máy ép, diện tích, hai hóa đơn, cái nơ, bảng đôi']),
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


def lever(s, x, y, word):
    """The lever at the right side of a machine, with its word."""
    s.line(x, y, x + 26, y - 26, INK, 5)
    s.dot(x + 28, y - 28, ORANGE, 8)
    s.text(x + 40, y - 24, word, ORANGE, at='start', size=14, bold=True)


def net(s, x0, y0, u, xs, ys):
    (a, b), (c, d) = xs, ys
    for i in range(a, b + 1):
        s.line(x0 + i * u, y0 - c * u, x0 + i * u, y0 - d * u, GREY if i == 0 else PALE, 1.5 if i == 0 else 1)
    for j in range(c, d + 1):
        s.line(x0 + a * u, y0 - j * u, x0 + b * u, y0 - j * u, GREY if j == 0 else PALE, 1.5 if j == 0 else 1)
    return lambda x, y: (x0 + x * u, y0 - y * u)


def house(s, p, m, colour=BLUE):
    s.poly([p(*times(m, q)) for q in HOUSE], colour, colour, 2, .22)
    s.poly([p(*times(m, q)) for q in ((.3, 0), (.8, 0), (.8, .65), (.3, .65))], colour, colour, 1.5, .75)
    s.dot(*p(0, 0), INK, 4)


def candle(s, x, y, u, m):
    """The square card with a lying candle, its flame on the right, after the matrix m. (x, y) is the middle of the result."""
    corners = [times(m, q) for q in ((0, 0), (1, 0), (1, 1), (0, 1))]
    mx, my = (sum(q[k] for q in corners) / 4 for k in (0, 1))

    def at(q):
        a, b = times(m, q)
        return x + (a - mx) * u, y - (b - my) * u

    s.poly([at(q) for q in ((0, 0), (1, 0), (1, 1), (0, 1))], '#fff', INK, 2)
    s.poly([at(q) for q in ((.12, .34), (.62, .34), (.62, .66), (.12, .66))], BLUE, INK, 1.5, .45)
    s.line(*at((.62, .5)), *at((.7, .5)), INK, 2)
    s.poly([at(q) for q in ((.68, .5), (.74, .38), (.82, .4), (.94, .5), (.82, .6), (.74, .62))], ORANGE, ORANGE, 1.5, .85)


def first(t, num):
    s = Sheet(700, 280)
    p = net(s, 40, 215, 32, (0, 3), (0, 3))
    house(s, p, I)
    wide, high = machine(s, 268, 96, BOTH, num)
    lever(s, 268 + wide, 126, t['back'])
    q = net(s, 520, 215, 32, (0, 5), (0, 6))
    house(s, q, BOTH)
    for x1, x2 in ((160, 258), (406, 508)):
        s.arrow(x1, 150, x2, 150, BLUE, 3)
        s.arrow(x2, 186, x1, 186, ORANGE, 3)
    s.line(200, 258, 230, 258, BLUE, 4)
    s.text(238, 263, t['forwards'], at='start', size=15)
    s.line(390, 258, 420, 258, ORANGE, 4)
    s.text(428, 263, t['back'], at='start', size=15)
    return s


def columns(t, num):
    s = Sheet(700, 290)
    p = net(s, 170, 170, 52, (-2, 2), (-1, 2))
    q = net(s, 560, 170, 52, (-1, 2), (-1, 2))
    for j, colour in enumerate((BLUE, ORANGE)):
        a = (BACK[0][j], BACK[1][j])
        b = times(M, a)
        s.arrow(*p(0, 0), *p(*a), colour, 4)
        s.arrow(*q(0, 0), *q(*b), colour, 4)
        x, y = p(*a)
        s.text(x + (12 if j == 0 else -10), y + (20 if j == 0 else -4), f'({num(a[0])}, {num(a[1])})', colour, at='start' if j == 0 else 'end', bold=True)
        x, y = q(*b)
        s.text(x + 10, y + (22 if j == 0 else -6), f'({num(b[0])}, {num(b[1])})', colour, at='start', bold=True)
    wide, high = machine(s, 326, 70, M, num)
    s.arrow(290, 70 + high / 2, 320, 70 + high / 2, INK, 2.5)
    s.arrow(326 + wide + 6, 70 + high / 2, 326 + wide + 36, 70 + high / 2, INK, 2.5)
    for z in (p, q):
        s.dot(*z(0, 0), INK, 4)
    s.text(p(0, 0)[0], 268, t['out'], bold=True)
    s.text(q(.5, 0)[0], 268, t['land'], bold=True)
    return s


def press(t, num):
    s, u = Sheet(700, 330), 52
    for x0, animal, colour in ((60, GIRAFFE, ORANGE), (470, HEDGEHOG, BLUE)):
        s.poly([(x0 + x * u, 240 - y * u) for x, y in animal], colour, INK, 1.5, .55)
        s.line(x0 - 20, 240, x0 + 2 * u + 20, 240, GREY, 1.5)
        s.line(x0, 296, x0 + 2 * u, 296, colour, 6)
        s.line(x0, 246, x0, 290, GREY, 1.2, '4 4')
        s.line(x0 + 2 * u, 246, x0 + 2 * u, 290, GREY, 1.2, '4 4')
        s.arrow(x0 + u, 248, x0 + u, 286, INK, 2.5)
    s.dot(60 + 1.76 * u, 240 - 3.86 * u, INK, 2.5)
    s.dot(470 + 1.72 * u, 240 - .33 * u, INK, 2.5)
    s.text(320, 272, t['press'], bold=True)
    s.text(320, 302, t['same'], size=15)
    s.arrow(250, 297, 182, 297, INK, 2)
    s.arrow(390, 297, 458, 297, INK, 2)
    return s


def areas(t, num):
    s = Sheet(700, 300)
    s.line(40, 30, 70, 30, ORANGE, 2.5, '5 4')
    s.text(78, 35, t['before'], at='start', size=15)
    s.line(150, 30, 180, 30, BLUE, 5)
    s.text(188, 35, t['after'], at='start', size=15)
    for x0, m in ((40, M), (430, SLY)):
        machine(s, x0, 90, m, num, 40, 34)
        u, y0 = 40 if m is M else 36, 250
        p = net(s, x0 + 142, y0, u, (0, 3), (0, 2 if m is M else 6))
        corners = [times(m, q) for q in ((0, 0), (1, 0), (1, 1), (0, 1))]
        s.poly([p(*q) for q in corners], BLUE, INK, 2 if m is M else 4, .3)
        square = [p(*q) for q in ((0, 0), (1, 0), (1, 1), (0, 1), (0, 0))]
        for a, b in zip(square, square[1:]):
            s.line(*a, *b, ORANGE, 2.5, '5 4')
        s.dot(*p(0, 0), INK, 4)
        s.text(p(1.5, 0)[0], 284, f"{t['area']} = {num(m[0][0] * m[1][1] - m[0][1] * m[1][0])}", bold=True)
    return s


def bills(t, num):
    s = Sheet(700, 220)
    wide, high = machine(s, 285, 60, M, num)
    lever(s, 285 + wide, 90, t['back'])
    for i in (0, 1):
        y = 74 + i * 52
        s.cell(150, y, 50, 40, num(PRICES[i]), BLUE, .2, bold=True)
        s.text(142, y + 26, t['prices'][i], at='end', size=15)
        s.cell(530, y, 50, 40, num(BILLS[i]), ORANGE, .25, bold=True)
        s.text(590, y + 26, t['bills'][i], at='start', size=15)
    for x1, x2 in ((210, 278), (430, 522)):
        s.arrow(x1, 106, x2, 106, BLUE, 3)
        s.arrow(x2, 136, x1, 136, ORANGE, 3)
    s.line(200, 200, 230, 200, BLUE, 4)
    s.text(238, 205, t['forwards'], at='start', size=15)
    s.line(390, 200, 420, 200, ORANGE, 4)
    s.text(428, 205, t['back'], at='start', size=15)
    return s


def ribbon(t, num):
    s, u = Sheet(700, 210), 70
    for x, m in ((70, I), (330, TURN), (600, CHEESE)):
        candle(s, x, 105, u, m)
    for x1, x2, a, b in ((120, 280, f"1. {t['turn']} R", t['undo_r']), (380, 516, f"2. {t['stretch']} S", t['undo_s'])):
        s.arrow(x1, 86, x2, 86, BLUE, 3)
        s.arrow(x2, 124, x1, 124, ORANGE, 3)
        s.text((x1 + x2) / 2, 72, a, BLUE, bold=True, size=15)
        s.text((x1 + x2) / 2, 150, ('4. ' if x1 == 120 else '3. ') + b, ORANGE, bold=True, size=15)
    return s


def tables(t, num):
    s = Sheet(700, 200)
    states = [((2, 1, 1, 0), (1, 1, 0, 1)), ((1, 0, 1, -1), (1, 1, 0, 1)), ((1, 0, 1, -1), (0, 1, -1, 2))]
    for n, rows in enumerate(states):
        x = 24 + n * 236
        wide, high = s.matrix(x, 50, [[num(v) for v in row] for row in rows], w=38, h=40, fill=lambda i, j: (BLUE, .22) if j > 1 else (SAND, 1))
        s.line(x + wide / 2, 44, x + wide / 2, 56 + high, INK, 2)
        s.text(x + wide / 2, 172, t['steps'][n], size=15, bold=True)
        if n < 2:
            s.arrow(x + wide + 16, 50 + high / 2, x + 222, 50 + high / 2, INK, 2.5)
    s.text(24 + 40, 32, 'A', bold=True)
    s.text(24 + 126, 32, 'I', bold=True)
    s.text(496 + 40, 32, 'I', bold=True)
    s.text(496 + 126, 32, 'A⁻¹', bold=True)
    return s


def orders(t, num):
    s = Sheet(700, 210)
    for x, words in ((20, (t['tea'], t['flour'])), (510, (t['sugar'],))):
        s.rect(x, 50, 170, 96, BLUE if x == 20 else ORANGE, INK, 1.5, r=8, opacity=.18)
        for i, word in enumerate(words):
            s.text(x + 85, (90 if len(words) == 2 else 104) + i * 28, word, size=16, bold=True)
    wide, high = machine(s, 258, 42, SCALES, num)
    s.arrow(198, 98, 250, 98, BLUE, 3)
    s.arrow(502, 98, 258 + wide + 8, 98, ORANGE, 3)
    s.arrow(258 + wide / 2, 42 + high + 4, 258 + wide / 2, 178, INK, 2.5)
    s.text(258 + wide / 2, 200, t['result'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [first, columns, press, areas, bills, ribbon, tables, orders, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
