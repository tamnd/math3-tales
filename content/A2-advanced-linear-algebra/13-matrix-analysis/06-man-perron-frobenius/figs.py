"""The seven pictures of A2 13.6: two starts, the wedges, the quotients and three maps, all from sums.py."""
from math import hypot

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ALICE, LOOP, OLIVER, ONEWAY, SWAP, A, quotients, share, walk

TEXT = {
    'en': dict(
        share='share of the first dial', beats='beats', starts=('Oliver starts with (1, 0)', 'Alice starts with (0, 1)'), third='one third', dial=('first dial', 'second dial'),
        keeps='the direction (1, 2)', first='after one beat', second='after two beats', q='quotient', mark='the mark', both='the quotient of both is 5',
        maps=('the swap', 'the street with one direction', 'the loop'),
        road=[('No minus signs', 'two starts'), ('One direction', 'both come to (1, 2)'), ('Two quotients', 'they close in on 5'),
              ('The best mark', 'the surplus spreads'), ('Zeros', 'a map of arrows'), ('Young and grown', 'the share in the long run')],
        titles=['Two zigzag lines over the beats 0 to 4, one from 1 and one from 0, that close in on one third',
                'The corner between two axes with a wide wedge and a narrow wedge in it, and the direction (1, 2) inside both',
                'Three bars that close in on the number 5: from 4 to 9, from 4.56 to 5.25, from 4.95 to 5.10. Below them, apart, a bar from 3 to 7',
                'Two curves over the share of the first dial, one falling and one rising. They cross at one third and height 5',
                'Three maps with two dots each. Swap: arrows both ways. Street: one arrow from 2 to 1 and a loop at each dot. Loop: arrows both ways and a loop at 2',
                'Three small charts. The lines swing for ever, or go to 1, or come together near 0.38',
                'Six steps: no minus signs, one direction, two quotients, the best mark, zeros, young and grown moles']),
    'vi': dict(
        share='tỉ lệ mặt số thứ nhất', beats='nhịp', starts=('Oliver bắt đầu từ (1; 0)', 'Alice bắt đầu từ (0; 1)'), third='một phần ba', dial=('mặt số thứ nhất', 'mặt số thứ hai'),
        keeps='hướng (1; 2)', first='sau một nhịp', second='sau hai nhịp', q='thương', mark='điểm của cú đẩy', both='cả hai thương bằng 5',
        maps=('đổi chỗ', 'phố một chiều', 'có vòng'),
        road=[('Không có dấu trừ', 'hai chỗ xuất phát'), ('Một hướng', 'cả hai về (1; 2)'), ('Hai thương số', 'khép dần quanh số 5'),
              ('Điểm cao nhất', 'phần dôi lan ra'), ('Số 0', 'sơ đồ mũi tên'), ('Con non, con lớn', 'tỉ lệ về lâu dài')],
        titles=['Hai đường gấp khúc theo các nhịp từ 0 đến 4, một đường từ 1, một đường từ 0, khép dần quanh một phần ba',
                'Góc giữa hai trục, trong đó có một hình quạt rộng và một hình quạt hẹp, hướng (1; 2) nằm trong cả hai',
                'Ba thanh khép dần quanh số 5: từ 4 đến 9, từ 4,56 đến 5,25, từ 4,95 đến 5,10. Bên dưới, tách riêng, là một thanh từ 3 đến 7',
                'Hai đường cong theo tỉ lệ mặt số thứ nhất, một đường đi xuống, một đường đi lên. Chúng cắt nhau ở tỉ lệ một phần ba, độ cao 5',
                'Ba sơ đồ, mỗi sơ đồ hai chấm. Đổi chỗ: mũi tên cả hai chiều. Phố một chiều: một mũi tên từ 2 đến 1, mỗi chấm một vòng. Có vòng: mũi tên cả hai chiều và một vòng ở chấm 2',
                'Ba biểu đồ nhỏ. Hai đường dao động mãi, hoặc đi về 1, hoặc gặp nhau gần 0,38',
                'Sáu bước: không có dấu trừ, một hướng, hai thương số, điểm cao nhất, số 0, chuột chũi non và trưởng thành']),
}


def pair(num, v):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x)) for x in v) + ')'


def starts(t, num):
    s, x0, y0, u, v = Sheet(700, 350), 80, 280, 125, 220
    for y in (0, .2, .4, .6, .8, 1):
        s.line(x0, y0 - y * v, x0 + 4 * u + 20, y0 - y * v, PALE if y else GREY, 1)
        s.text(x0 - 12, y0 - y * v + 5, num(y), GREY, 'end', 14)
    s.line(x0, y0 - v / 3, x0 + 4 * u + 20, y0 - v / 3, INK, 1.5, '6 5')
    s.text(x0 + 4 * u + 20, y0 - v / 3 - 20, t['third'], at='end', size=15, bold=True)
    for path, colour, name, high in ((OLIVER, ORANGE, t['starts'][0], 1), (ALICE, BLUE, t['starts'][1], 0)):
        points = [(x0 + k * u, y0 - float(share(w)) * v) for k, w in enumerate(path[:5])]
        s.curve(points, colour, 3)
        for p in points:
            s.dot(*p, colour, 6)
        s.text(x0 + 46, y0 - (.92 if high else .06) * v, name, colour, 'start', 16, True)
    for k in range(5):
        s.text(x0 + k * u, y0 + 22, num(k), GREY, size=14)
    s.text(24, 26, t['share'], at='start', size=15)
    s.text(x0 + 2 * u, y0 + 50, t['beats'], size=15)
    return s


def wedges(t, num):
    s, x0, y0, r = Sheet(700, 400), 170, 350, 310

    def end(w, k=1.0):
        d = hypot(*w)
        return x0 + w[0] / d * r * k, y0 - w[1] / d * r * k

    s.poly([(x0, y0), (x0 + r, y0), (x0 + r, y0 - r), (x0, y0 - r)], SAND)
    for k, opacity in ((1, .22), (2, .5)):
        s.poly([(x0, y0), end(OLIVER[k]), end(ALICE[k])], BLUE, opacity=opacity)
    s.line(x0, y0, *end((1, 2), 1.06), INK, 2, '7 5')
    s.text(end((1, 2), 1.06)[0] + 10, end((1, 2), 1.06)[1] + 2, t['keeps'], at='start', size=16, bold=True)
    s.arrow(x0, y0, x0 + r + 20, y0, INK, 2)
    s.arrow(x0, y0, x0, y0 - r - 20, INK, 2)
    s.text(x0 + r + 16, y0 + 24, t['dial'][0], at='end', size=15)
    s.text(x0 - 10, y0 - r - 8, t['dial'][1], at='end', size=15)
    for w, k, dx, dy, at in ((OLIVER[1], 1, -4, -10, 'middle'), (ALICE[1], 1, 10, 8, 'start')):
        s.dot(*end(w, k), BLUE, 5)
        s.text(end(w, k)[0] + dx, end(w, k)[1] + dy, pair(num, w), BLUE, at, 15, True)
    a, b = end((11, 16), .8), end((1, 1.94), .62)
    for (x, y), word, ty in ((a, t['first'], 200), (b, t['second'], 250)):
        s.dot(x, y, INK, 3)
        s.line(x, y, 500, ty - 5, GREY, 1)
        s.text(508, ty, word, at='start', size=15)
    return s


def bars(t, num):
    s, x0, u, y0 = Sheet(700, 310), 130, 58, 256
    for x in range(10):
        s.line(x0 + x * u, 34, x0 + x * u, y0, PALE, 1)
        s.text(x0 + x * u, y0 + 22, num(x), GREY, size=14)
    s.line(x0, y0, x0 + 9 * u, y0, GREY, 1.5)
    s.line(x0 + 5 * u, 26, x0 + 5 * u, y0, ORANGE, 2.5, '7 5')
    s.line(24, 184, x0 + 9 * u, 184, GREY, 1, '3 5')
    for k, w in enumerate([*OLIVER[1:4], (1, 1)]):
        y, q = 52 + 46 * k + (30 if k == 3 else 0), [float(x) for x in quotients(A, w)]
        lo, hi = min(q), max(q)
        s.text(x0 - 14, y + 5, pair(num, w), at='end', size=15)
        s.line(x0 + lo * u, y, x0 + hi * u, y, BLUE, 10)
        digits = 2 if k in (1, 2) else None
        s.text(x0 + lo * u - 12, y + 5, num(lo, digits), at='end', size=15, bold=True)
        s.text(x0 + hi * u + 12, y + 5, num(hi, digits), at='start', size=15, bold=True)
    s.text(x0 + 4.5 * u, y0 + 46, t['q'], size=15)
    return s


def tent(t, num):
    s, x0, y0, u, v = Sheet(700, 380), 90, 310, 540, 28
    for y in range(0, 10, 1):
        s.line(x0, y0 - y * v, x0 + u, y0 - y * v, PALE if y else GREY, 1)
        if y % 2 == 1 or not y:
            s.text(x0 - 12, y0 - y * v + 5, num(y), GREY, 'end', 14)
    for x in (0, .2, .4, .6, .8, 1):
        s.text(x0 + x * u, y0 + 22, num(x), GREY, size=14)

    def q1(x):
        return (2 - x) / x

    def q2(x):
        return (3 + x) / (1 - x)

    def at(x, h):
        return x0 + x * u, y0 - h * v

    grid = [k / 300 for k in range(301)]
    s.curve([at(x, q1(x)) for x in grid if x >= .2], ORANGE, 2)
    s.curve([at(x, q2(x)) for x in grid if x <= .6], BLUE, 2)
    s.curve([at(x, q2(x)) for x in grid if x <= 1 / 3] + [at(x, q1(x)) for x in grid if x > 1 / 3], INK, 5)
    s.line(*at(1 / 3, 0), *at(1 / 3, 5), GREY, 1.5, '5 5')
    s.dot(*at(1 / 3, 5), ORANGE, 8)
    s.text(at(1 / 3, 0)[0] - 9, y0 - 9, '⅓', at='end', size=16, bold=True)
    s.text(at(.215, 8.4)[0] + 14, at(0, 8.55)[1], t['dial'][0], ORANGE, 'start', 16, True)
    s.text(at(.6, 8.55)[0] + 12, at(0, 8.55)[1], t['dial'][1], BLUE, 'start', 16, True)
    s.text(*at(.56, 3.3), t['mark'], at='start', size=16, bold=True)
    s.line(at(1 / 3, 5)[0] + 10, at(1 / 3, 5)[1], at(.47, 0)[0], at(0, 5.5)[1], GREY, 1)
    s.text(at(.48, 0)[0], at(0, 5.5)[1] + 5, t['both'], at='start', size=15)
    s.text(24, 26, t['q'], at='start', size=15)
    s.text(x0 + u / 2, y0 + 52, t['share'], size=15)
    return s


def maps(t, num):
    s = Sheet(700, 220)
    for k, m in enumerate((SWAP, ONEWAY, LOOP)):
        x, y, gap = 60 + 230 * k, 104, 120
        both_ways = m[0][1] and m[1][0]
        for i, j, x1, x2, bend in ((1, 0, x + 18, x + gap - 18, -16), (0, 1, x + gap - 18, x + 18, 16)):
            if m[i][j]:
                d = bend if both_ways else 0
                if d:
                    s.path(f'M{x1} {y + d / 2} Q{x + gap / 2} {y + 2 * d} {x2 - (10 if x2 > x1 else -10)} {y + d * .75}', stroke=BLUE, width=3)
                    way = 1 if x2 > x1 else -1
                    s.arrow(x2 - 12 * way, y + d * .82, x2, y + d / 2, BLUE, 3)
                else:
                    s.arrow(x1, y, x2, y, BLUE, 3)
        for i, cx in ((0, x), (1, x + gap)):
            if m[i][i]:
                s.path(f'M{cx - 10} {y - 16} C{cx - 34} {y - 66} {cx + 34} {y - 66} {cx + 13} {y - 24}', stroke=BLUE, width=3)
                s.arrow(cx + 15, y - 29, cx + 9, y - 16, BLUE, 3)
            s.dot(cx, y, INK, 17, str(i + 1))
        s.text(x + gap / 2, 180, t['maps'][k], size=16, bold=True)
    return s


def three(t, num):
    s, y0, u, v = Sheet(700, 290), 215, 32, 150
    for k, m in enumerate((SWAP, ONEWAY, LOOP)):
        x0 = 56 + 222 * k
        for y in (0, .5, 1):
            s.line(x0, y0 - y * v, x0 + 5 * u, y0 - y * v, PALE if y else GREY, 1)
            s.text(x0 - 8, y0 - y * v + 5, num(y), GREY, 'end', 14)
        for start, colour in (((1, 0), ORANGE), ((0, 1), BLUE)):
            points = [(x0 + n * u, y0 - float(share(w)) * v) for n, w in enumerate(walk(m, start, 5))]
            s.curve(points, colour, 2.5)
            for p in points:
                s.dot(*p, colour, 4.5)
        for n in range(6):
            s.text(x0 + n * u, y0 + 20, num(n), GREY, size=14)
        s.text(x0 + 2.5 * u, y0 + 62, t['maps'][k], size=15, bold=True)
        s.text(x0 + 2.5 * u, y0 + 41, t['beats'], GREY, size=14)
    s.text(24, 26, t['share'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (starts, wedges, bars, tent, maps, three, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
