"""The nine pictures of A1 3.2: the belt that runs from right to left, the two signs, and the product entry by entry."""
from kit import cat
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BAD, BOXES, GOOD, GOODS, LOSE, ONE, STRETCH, TURN, product, times

HOUSE = ((0, 0), (1.5, 0), (1.5, 2), (.75, 3), (0, 2))  # twice as high as it is wide
TEXT = {
    'en': dict(
        card='the card', stretch='S stretches', turn='R turns', sign='the sign', now=['start', 'after S', 'after R'], shop='TEA  SUGAR  FLOUR',
        front='S first, then R', back='R first, then S', doors=['front door', 'back door'], row='row 1 of A', col='column 2 of B', entry='row 1, column 2',
        flow=['boxes', 'goods', 'weight, price'], count=['2 numbers', '3 numbers', '2 numbers'], out='out', enter='in',
        half='half turn', full='full turn', before='the house', once='after N', twice='after N again',
        road=[('Two machines', 'on one belt'), ('Two arrows', 'columns of AB'), ('Order', 'read from the right'),
              ('Row times column', 'one entry'), ('Sizes', 'the middle must fit'), ('Rules', 'brackets, I, no cancel')],
        titles=['A square card with a lying candle goes from right to left through a stretching machine and a turning machine and becomes a tall sign',
                'The two short arrows at the start, after the stretch and after the turn, drawn from right to left',
                'The front door with a tall narrow candle on the pillar, and the back door with a low wide candle that is as fat as a cheese',
                'Row 1 of A and column 2 of B are coloured, and they give the entry 20 of the product',
                'Boxes go into B, goods go from B to A, and weight and price come out of A',
                'Three machines A, B and C. Above, A and B share a box. Below, B and C share a box',
                'From right to left: the card with the candle after one, two, three and four quarter turns',
                'From right to left: a house 3 squares high, then a line of 3 squares on the ground, then a single point',
                'Six steps: two machines, two arrows, order, row times column, sizes, rules']),
    'vi': dict(
        card='tấm bìa', stretch='S kéo giãn', turn='R quay', sign='tấm biển', now=['ban đầu', 'sau S', 'sau R'], shop='TRÀ  ĐƯỜNG  BỘT',
        front='S trước, R sau', back='R trước, S sau', doors=['cửa trước', 'cửa sau'], row='hàng 1 của A', col='cột 2 của B', entry='hàng 1, cột 2',
        flow=['số giỏ', 'trà, đường, bột', 'khối lượng, giá'], count=['2 số', '3 số', '2 số'], out='ra', enter='vào',
        half='nửa vòng', full='trọn vòng', before='ngôi nhà', once='qua N lần đầu', twice='qua N lần thứ hai',
        road=[('Hai cỗ máy', 'một băng chuyền'), ('Hai mũi tên', 'các cột của AB'), ('Thứ tự', 'đọc từ bên phải'),
              ('Hàng nhân cột', 'một phần tử'), ('Cỡ', 'số ở giữa phải khớp'), ('Quy tắc', 'ngoặc, I, không giản ước')],
        titles=['Tấm bìa vuông có cây nến nằm đi từ phải sang trái qua cỗ kéo giãn và cỗ quay rồi thành tấm biển cao',
                'Hai mũi tên ngắn lúc ban đầu, sau khi kéo giãn và sau khi quay, vẽ từ phải sang trái',
                'Cửa trước có cây nến cao và hẹp trên trụ, cửa sau có cây nến thấp và rộng, béo như miếng phô mai',
                'Hàng 1 của A và cột 2 của B được tô màu, cho ra phần tử 20 của tích',
                'Số giỏ đi vào B, số trà, đường, bột đi từ B sang A, khối lượng và giá đi ra từ A',
                'Ba cỗ máy A, B và C. Phía trên A và B chung một hộp. Phía dưới B và C chung một hộp',
                'Từ phải sang trái: tấm bìa có cây nến sau một, hai, ba và bốn lần quay một phần tư vòng',
                'Từ phải sang trái: một ngôi nhà cao 3 ô, rồi một vạch dài 3 ô trên mặt đất, rồi một điểm',
                'Sáu bước: hai cỗ máy, hai mũi tên, thứ tự, hàng nhân cột, cỡ, quy tắc']),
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
    (a, b), (c, d) = xs, ys
    for i in range(a, b + 1):
        s.line(x0 + i * u, y0 - c * u, x0 + i * u, y0 - d * u, GREY if i == 0 else PALE, 1.5 if i == 0 else 1)
    for j in range(c, d + 1):
        s.line(x0 + a * u, y0 - j * u, x0 + b * u, y0 - j * u, GREY if j == 0 else PALE, 1.5 if j == 0 else 1)
    return lambda x, y: (x0 + x * u, y0 - y * u)


def candle(s, x, y, u, m):
    """The square card with a lying candle, its flame on the right, after the matrix m. (x, y) is the left lower corner of the result."""
    corners = [times(m, q) for q in ((0, 0), (1, 0), (1, 1), (0, 1))]
    left, low = min(q[0] for q in corners), min(q[1] for q in corners)

    def at(q):
        a, b = times(m, q)
        return x + (a - left) * u, y - (b - low) * u

    s.poly([at(q) for q in ((0, 0), (1, 0), (1, 1), (0, 1))], '#fff', INK, 2)
    s.poly([at(q) for q in ((.12, .34), (.62, .34), (.62, .66), (.12, .66))], BLUE, INK, 1.5, .45)
    s.line(*at((.62, .5)), *at((.7, .5)), INK, 2)
    s.poly([at(q) for q in ((.68, .5), (.74, .38), (.82, .4), (.94, .5), (.82, .6), (.74, .62))], ORANGE, ORANGE, 1.5, .85)


def belt(t, num):
    s = Sheet(700, 270)
    s.line(20, 222, 680, 222, INK, 3)
    for x in range(40, 690, 62):
        s.add(f'<circle cx="{x}" cy="230" r="7" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    candle(s, 600, 220, 64, ONE)
    wide, high = machine(s, 420, 100, STRETCH, num)
    candle(s, 270, 220, 52, STRETCH)
    machine(s, 112, 100, TURN, num)
    candle(s, 30, 220, 52, GOOD)
    for x, w in ((420, wide), (112, wide)):
        for dx in (18, w - 18):
            s.line(x + dx, 100 + high, x + dx, 220, INK, 4)
    s.arrow(594, 192, 562, 192, INK, 2.5)
    s.arrow(414, 192, 382, 192, INK, 2.5)
    s.arrow(264, 192, 250, 192, INK, 2.5)
    s.arrow(107, 192, 88, 192, INK, 2.5)
    s.text(420 + wide / 2, 86, '1. ' + t['stretch'], bold=True)
    s.text(112 + wide / 2, 86, '2. ' + t['turn'], bold=True)
    s.text(632, 262, t['card'], size=15)
    s.text(56, 262, t['sign'], size=15)
    return s


def ride(t, num):
    s = Sheet(700, 250)
    boards = [(615, ONE, t['now'][0]), (355, STRETCH, t['now'][1]), (125, GOOD, t['now'][2])]
    for x0, m, word in boards:
        p = net(s, x0, 180, 48, (-1, 1) if m is ONE else (-1, 2) if m is STRETCH else (-2, 1), (0, 3))
        a, b = times(m, (1, 0)), times(m, (0, 1))
        s.arrow(*p(0, 0), *p(*a), BLUE, 4)
        s.arrow(*p(0, 0), *p(*b), ORANGE, 4)
        s.dot(*p(0, 0), INK, 4)
        for q, colour in ((a, BLUE), (b, ORANGE)):
            x, y = p(*q)
            flat = q[1] == 0
            s.text(x, y + 22 if flat else y - 10, f'({num(q[0])}, {num(q[1])})', colour, bold=True, size=15)
        s.text(p(.5 if m is STRETCH else -.5 if m is GOOD else 0, 0)[0], 236, word, bold=True)
    s.arrow(536, 110, 486, 110, INK, 2.5)
    s.text(511, 96, 'S', bold=True, size=18)
    s.arrow(276, 110, 206, 110, INK, 2.5)
    s.text(241, 96, 'R', bold=True, size=18)
    return s


def shop(t, num):
    s = Sheet(700, 350)
    s.rect(50, 60, 270, 230, SAND, INK, 2)
    s.rect(50, 30, 270, 34, BLUE, INK, 2, opacity=.35)
    s.text(185, 53, t['shop'], size=16, bold=True)
    s.rect(390, 60, 270, 230, SAND, INK, 2)
    for x, door, card, y, word in ((104, 200, GOOD, 206, t['front']), (464, 570, BAD, 179, t['back'])):
        s.rect(door, 120, 80, 170, '#fff', INK, 2)
        s.dot(door + 68, 210, INK, 4)
        s.rect(x, 90, 62, 200, '#fff', INK, 2)
        candle(s, x + 31 - 27 * (1 if card is GOOD else 2), y, 54, card)
        s.text(185 if card is GOOD else 525, 336, word, size=15, bold=True)
        s.text(185 if card is GOOD else 525, 314, t['doors'][card is BAD], size=15)
    s.line(30, 290, 680, 290, INK, 2)
    s.add(cat(240, 290, .5))
    return s


def entry(t, num):
    s, x1 = Sheet(700, 260), 82
    c, y = product(GOODS, BOXES), 70

    def words(m):
        return [[num(v) for v in row] for row in m]

    w1, h1 = s.matrix(x1, y + 22, words(GOODS), fill=lambda i, j: (BLUE, .3) if i == 0 else (SAND, 1))
    s.text(x1 + w1 + 28, y + 22 + h1 / 2 + 6, '×', size=22)
    x2 = x1 + w1 + 56
    w2, h2 = s.matrix(x2, y, words(BOXES), fill=lambda i, j: (ORANGE, .35) if j == 1 else (SAND, 1))
    s.text(x2 + w2 + 28, y + 22 + h1 / 2 + 6, '=', size=22)
    x3 = x2 + w2 + 56
    w3, h3 = s.matrix(x3, y + 22, words(c), fill=lambda i, j: (INK, .2) if (i, j) == (0, 1) else (SAND, 1))
    s.text(x1 + w1 / 2, y + 6, t['row'], BLUE, size=15, bold=True)
    s.text(x2 + w2 * .72, y - 16, t['col'], ORANGE, size=15, bold=True)
    s.text(x3 + w3 / 2, y + 6, t['entry'], size=15, bold=True)
    s.text(350, 242, ' + '.join(f'{num(a)} × {num(b)}' for a, b in zip(GOODS[0], (r[1] for r in BOXES), strict=True)) + f' = {num(c[0][1])}', size=18, bold=True)
    return s


def sizes(t, num):
    s = Sheet(700, 190)
    for x, word, shape in ((480, 'B', '3 × 2'), (180, 'A', '2 × 3')):
        s.rect(x, 46, 100, 86, SAND, INK, 2, r=8)
        s.text(x + 50, 84, word, bold=True, size=24)
        s.text(x + 50, 114, shape, size=17)
    for x, i in ((630, 0), (380, 1), (90, 2)):
        s.text(x, 62, t['flow'][i], size=15, bold=True)
        s.text(x, 126, t['count'][i], ORANGE if i == 1 else INK, size=15, bold=i == 1)
    s.arrow(674, 90, 588, 90, INK, 3)
    s.arrow(472, 90, 288, 90, ORANGE, 4)
    s.arrow(172, 90, 28, 90, INK, 3)
    s.text(350, 172, '(2 × 3) · (3 × 2)  →  2 × 2', size=17)
    return s


def brackets(t, num):
    s = Sheet(700, 270)
    for y, pair in ((22, ('A', 'B')), (150, ('B', 'C'))):
        xs = {'C': 500, 'B': 320, 'A': 140}
        a, b = xs[pair[0]], xs[pair[1]]
        s.rect(a - 20, y, b - a + 120, 100, BLUE, BLUE, 2.5, r=10, opacity=.14)
        for word, x in xs.items():
            s.rect(x, y + 22, 80, 56, SAND, INK, 2, r=8)
            s.text(x + 40, y + 58, word, bold=True, size=22)
        for x in (660, 492, 312, 132):
            s.arrow(x, y + 50, x - (72 if x == 660 else 86), y + 50, INK, 2.5)
        s.text(54, y + 92, '(AB)C' if pair[0] == 'A' else 'A(BC)', bold=True, size=18)
    return s


def powers(t, num):
    s = Sheet(700, 190)
    m = ONE
    for n, word in enumerate(('I', 'R', 'R²', 'R³', 'R⁴ = I')):
        x = 580 - n * 136  # from right to left, as the belt runs
        candle(s, x, 124, 84, m)
        s.text(x + 42, 152, word, bold=True, size=18)
        if n == 2 or n == 4:
            s.text(x + 42, 176, t['half'] if n == 2 else t['full'], size=15)
        if n < 4:
            s.arrow(x - 8, 82, x - 44, 82, INK, 2.5)
        m = product(TURN, m)
    return s


def vanish(t, num):
    s = Sheet(700, 210)
    m = ONE
    for n, word in enumerate((t['before'], t['once'], t['twice'])):
        p = net(s, 520 - n * 230, 150, 40, (0, 3), (0, 3))  # from right to left
        points = [times(m, q) for q in HOUSE]
        if n == 0:
            s.poly([p(*q) for q in points], BLUE, BLUE, 2, .3)
        elif n == 1:
            s.line(*p(0, 0), *p(max(q[0] for q in points), 0), BLUE, 7)
        s.dot(*p(0, 0), BLUE if n == 2 else INK, 6)
        s.text(p(1.5, 0)[0], 190, word, bold=True)
        if n < 2:
            s.arrow(p(0, 0)[0] - 25, 90, p(0, 0)[0] - 85, 90, INK, 2.5)
            s.text(p(0, 0)[0] - 55, 76, 'N', bold=True, size=18)
        m = product(LOSE, m)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = [belt, ride, shop, entry, sizes, brackets, powers, vanish, road]
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
