"""The seven pictures of T1 9.5."""
from math import sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import POWERS, SEVENTEEN, second

TEXT = {
    'en': dict(
        square='a square, 5 · 5 = 25', two='and 2 more', cube='a cube, 3 · 3 · 3 = 27', near='from −5 to 55, enlarged', whole='all answers, to scale', gap='no answer here',
        good='nothing in common', bad='a prime in common', is_cube='{} is a cube', no_cube='{} is no cube', times='{} · {} = {}', head='b(3a² − 2b²)',
        rows='rows 1.41 apart', far='rows 5.10 apart', middle='middle: {} away', yes='always less than 1', no='far more than 1',
        road=[('A sum', 'y² + 2 = x³'), ('A new number', 'the root of −2'), ('A product', 'two factors'), ('Nothing shared', 'so each is a cube'),
              ('b(3a² − 2b²) = 1', 'only two choices'), ('Two cubes', 'can they make one?')],
        titles=['A flat square of 25 blocks, two single blocks, and a cube of 27 blocks in which these two are coloured',
                'Two number lines with the eight sides x for which x³ + 17 is a square; seven are below 60, the last is 5234',
                'Four baskets with primes: 2, 2, 2 and 3, 3, 3 on the left; 2, 2 and 2 on the right',
                'A table of the values of b(3a² − 2b²) for a and b from −3 to 3; the value 1 appears twice',
                'Two grids with circles of radius 1 around the grid points, for the root of −2 and the root of −26',
                'The numbers from 1 to 150 in rows of fifteen; the powers are coloured, and 8 and 9 stand side by side',
                'The road: a sum, a new number, a product, nothing shared, a small equation, two cubes']),
    'vi': dict(
        square='hình vuông, 5 · 5 = 25', two='và thêm 2', cube='khối lập phương, 3 · 3 · 3 = 27', near='từ −5 đến 55, phóng to', whole='mọi nghiệm, đúng tỉ lệ', gap='chỗ này không có nghiệm nào',
        good='không có gì chung', bad='có số nguyên tố chung', is_cube='{} là lập phương', no_cube='{} thì không', times='{} · {} = {}', head='b(3a² − 2b²)',
        rows='hàng cách nhau 1,41', far='hàng cách nhau 5,10', middle='chính giữa: cách {}', yes='luôn nhỏ hơn 1', no='lớn hơn 1 nhiều',
        road=[('Một tổng', 'y² + 2 = x³'), ('Một số mới', 'căn của −2'), ('Một tích', 'hai thừa số'), ('Không có gì chung', 'mỗi số là lập phương'),
              ('b(3a² − 2b²) = 1', 'chỉ hai lựa chọn'), ('Hai khối lập phương', 'có thành một không?')],
        titles=['Hình vuông phẳng gồm 25 khối gỗ, hai khối rời, và khối lập phương 27 khối trong đó hai khối ấy được tô màu',
                'Hai trục số với tám cạnh x mà x³ + 17 là bình phương; bảy số nhỏ hơn 60, số cuối là 5234',
                'Bốn cái giỏ đựng số nguyên tố: 2, 2, 2 và 3, 3, 3 ở bên trái; 2, 2 và 2 ở bên phải',
                'Bảng giá trị của b(3a² − 2b²) với a và b từ −3 đến 3; giá trị 1 xuất hiện hai lần',
                'Hai cái lưới với hình tròn bán kính 1 quanh các mắt lưới, cho căn của −2 và căn của −26',
                'Các số từ 1 đến 150 xếp thành hàng mười lăm số; lũy thừa được tô màu, 8 và 9 đứng sát nhau',
                'Con đường: một tổng, một số mới, một tích, không có gì chung, một phương trình nhỏ, hai khối lập phương']),
}
WOOD, SIDE, DARK = '#ecdcb8', '#d9c08c', '#c4a66c'
GLOW = ('#f6b48a', '#ea8a52', '#d06a30')


def minus(v):
    return str(v).replace('-', '−')


def block(s, ox, oy, u, place, colours=(WOOD, SIDE, DARK)):
    """One cube of edge u; place counts steps to the right, to the left and up."""
    i, j, k = place

    def at(a, b, c):
        return ox + (a - b) * u * .866, oy + (a + b) * u * .5 - c * u
    top, right, left = colours
    s.poly([at(i, j, k + 1), at(i + 1, j, k + 1), at(i + 1, j + 1, k + 1), at(i, j + 1, k + 1)], top, INK, 1.2)
    s.poly([at(i + 1, j, k + 1), at(i + 1, j + 1, k + 1), at(i + 1, j + 1, k), at(i + 1, j, k)], right, INK, 1.2)
    s.poly([at(i, j + 1, k + 1), at(i + 1, j + 1, k + 1), at(i + 1, j + 1, k), at(i, j + 1, k)], left, INK, 1.2)


def blocks(t, num):
    s = Sheet(700, 262)
    for i in range(5):
        for j in range(5):
            block(s, 150, 70, 30, (i, j, 0))
    for i in (0, 1.5):
        block(s, 322 + i * 20, 150 - i * 10, 30, (i, 0, 0), GLOW)
    s.arrow(430, 130, 476, 130, INK, 3)
    for k in range(3):
        for i in range(3):
            for j in range(3):
                block(s, 572, 116, 32, (i, j, k), GLOW if (i, j, k) in ((2, 1, 2), (2, 2, 2)) else (WOOD, SIDE, DARK))
    s.text(150, 246, t['square'], bold=True)
    s.text(350, 206, t['two'], bold=True)
    s.text(572, 246, t['cube'], bold=True)
    return s


def seventeen(t, num):
    s = Sheet(700, 236)
    xs = [x for x, y in SEVENTEEN]
    x0, w = 40, 620

    def near(x):
        return x0 + (x + 5) * w / 60

    def far(x):
        return x0 + 8 + x * (w - 8) / 5400
    s.text(x0, 24, t['near'], at='start', size=15)
    s.line(x0, 78, x0 + w, 78, INK, 2)
    for x in range(-5, 56, 10):
        s.line(near(x), 78, near(x), 85, GREY, 1.5)
    for x in range(-5, 56, 5):
        s.line(near(x), 78, near(x), 82, GREY, 1.5)
    for x in xs[:-1]:
        s.dot(near(x), 78, ORANGE, 6.5)
        s.text(near(x) + {-2: -9, -1: 7}.get(x, 0), 62, minus(x), bold=True)
    s.line(near(-5), 96, far(0) - 6, 168, GREY, 1, '4 4')
    s.line(near(55), 96, far(55) + 5, 168, GREY, 1, '4 4')
    s.text(x0 + w, 138, t['whole'], at='end', size=15)
    s.line(x0, 182, x0 + w, 182, INK, 2)
    for x in range(0, 5001, 1000):
        s.line(far(x), 182, far(x), 190, GREY, 1.5)
        s.text(far(x), 208, num(x) if x < 1000 else str(x), size=14)
    for x in xs:
        s.dot(far(x), 182, ORANGE, 6.5)
    s.text(far(xs[-1]), 166, str(xs[-1]), bold=True)
    s.text(far(2500), 172, t['gap'], size=15, italic=True)
    return s


def baskets(t, num):
    s = Sheet(700, 236)

    def basket(cx, primes, colour, words, good):
        w = 128
        s.path(f'M{cx - w / 2} 96L{cx - w / 2 + 14} 168H{cx + w / 2 - 14}L{cx + w / 2} 96Z', SAND, INK, 2)
        s.path(f'M{cx - w / 2 + 6} 96C{cx - 50} 36 {cx + 50} 36 {cx + w / 2 - 6} 96', stroke=INK, width=2)
        for n, p in enumerate(primes):
            x = cx + (n - (len(primes) - 1) / 2) * 34
            s.add(f'<circle cx="{x:.1f}" cy="128" r="15" fill="{colour}" stroke="{INK}" stroke-width="1.5"/>')
            s.text(x, 134, p, colour='#fff', size=18, bold=True)
        s.text(cx, 192, words, size=15, bold=good)
    basket(94, (2, 2, 2), BLUE, t['is_cube'].format(8), True)
    basket(250, (3, 3, 3), '#a8481a', t['is_cube'].format(27), True)
    basket(450, (2, 2), BLUE, t['no_cube'].format(4), False)
    basket(610, (2,), BLUE, t['no_cube'].format(2), False)
    s.line(351, 14, 351, 224, PALE, 2)
    s.text(172, 28, t['good'], bold=True)
    s.text(530, 28, t['bad'], bold=True)
    s.text(172, 222, t['times'].format(8, 27, '216 = 6³'))
    s.text(530, 222, t['times'].format(4, 2, '8 = 2³'))
    return s


def table(t, num):
    s = Sheet(700, 320)
    w, h, x0, y0 = 66, 34, 140, 44
    s.text(x0 + 3.5 * w, 20, t['head'], bold=True)
    for r, b in enumerate(range(3, -4, -1)):
        s.text(x0 - 14, y0 + r * h + 23, f'b = {minus(b)}', at='end', size=15)
        for c, a in enumerate(range(-3, 4)):
            v = second(a, b)
            s.cell(x0 + c * w, y0 + r * h, w - 4, h - 4, minus(v), ORANGE if v == 1 else SAND, .45 if v == 1 else .7, bold=v == 1)
            if v == 1:
                s.rect(x0 + c * w, y0 + r * h, w - 4, h - 4, stroke=INK, width=2.5)
    for c, a in enumerate(range(-3, 4)):
        s.text(x0 + c * w + w / 2 - 2, y0 + 7 * h + 18, f'a = {minus(a)}', size=15)
    return s


def boxes(t, num):
    s = Sheet(700, 416)
    u = 46
    for x0, d, rows, words, fit, up in ((106, 2, 4, 'rows', 'yes', 1), (456, 26, 2, 'far', 'no', 0)):
        step, y0 = sqrt(d) * u, 290
        nodes = [(x0 + a * u, y0 - b * step) for a in range(4) for b in range(rows)]
        for x, y in nodes:
            s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{u}" fill="{BLUE}" fill-opacity=".1" stroke="{BLUE}" stroke-opacity=".55"/>')
        for a in range(4):
            s.line(x0 + a * u, y0, x0 + a * u, y0 - (rows - 1) * step, GREY, 1)
        for b in range(rows):
            s.line(x0, y0 - b * step, x0 + 3 * u, y0 - b * step, GREY, 1)
        s.rect(x0 + u, y0 - (up + 1) * step, u, step, stroke=INK, width=2.5)
        for x, y in nodes:
            s.dot(x, y, INK, 3.5)
        mx, my = x0 + 1.5 * u, y0 - (up + .5) * step
        s.line(mx, my, x0 + u, y0 - up * step, ORANGE, 3)
        s.dot(mx, my, ORANGE, 6)
        away = sqrt(.25 + d * .25)
        s.text(x0 + 1.5 * u, 362, f'√−{d},  {t[words]}', bold=True)
        s.text(x0 + 1.5 * u, 383, t['middle'].format(num(away, 2)), size=15)
        s.text(x0 + 1.5 * u, 403, t[fit], size=15)
    return s


def powers(t, num):
    s = Sheet(700, 300)
    w, h = 44, 28
    for n in range(1, 151):
        x, y = 20 + (n - 1) % 15 * w, 10 + (n - 1) // 15 * h
        pair, power = n in (8, 9), n in POWERS
        s.cell(x, y, w - 3, h - 3, '', ORANGE if pair else BLUE if power else SAND, .55 if pair else .28 if power else .45)
        s.text(x + w / 2 - 1.5, y + 18, n, INK if power else GREY, size=16 if power else 14, bold=power)
    s.rect(20 + 7 * w - 2, 8, 2 * w + 1, h + 1, stroke=INK, width=3)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    s.add(kit.paw(690, 206, .8))
    return s


def draw(lang, t, num):
    for n, (make, title) in enumerate(zip((blocks, seventeen, baskets, table, boxes, powers, road), t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
