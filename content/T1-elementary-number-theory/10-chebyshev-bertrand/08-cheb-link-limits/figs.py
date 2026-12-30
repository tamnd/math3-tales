"""The six pictures of T1 10.8, drawn from the stair, the counts, the area and the widest steps in sums.py."""
from math import log, log2

import kit
from sheet import BLUE, INK, ORANGE, PALE, SAND, Sheet, both
from sums import COUNT, PRIMES, WIDE, stair

TEXT = {
    'en': dict(
        sep=',', dec='.', day='one day', year='one year', three='3 hours', thin='3 hours, too thin to draw',
        fences=['fence 1', 'fence 1/2'], quotient='S(x)/x', stone='stone x', houses='houses divided by x/log x', limit='1, where it goes',
        curve='1/log t', box='x/log x', t='stone t', share='share of the way so far', to='to',
        road=[('"About"', 'measured by what?'), ('Quotient goes to 1', 'the sign ∼'), ('Fences', 'the letter O, no limit'),
              ('Theorem of 1896', 'x/log x'), ('Each its own share', 'li(x)'), ('The order', '78,498 cans')],
        titles=['A bar for a day with an eighth coloured, and a bar for a year where the piece of three hours is not visible',
                'A line that jumps up to 1 at each power of 2 and then falls almost to 1/2',
                'A jagged line that starts below 1, jumps up to 1.25 and then comes down towards 1, with dots at the powers of ten',
                'The falling curve 1/log t from 2 to 100 and below it a flat box of height 1/log 100',
                'Five bars: 31, 12, 2.6, 0.3 and 0.06 percent',
                'Six steps: about, quotient, fences, the theorem of 1896, each its own share, the order']),
    'vi': dict(
        sep='\u2009', dec=',', day='một ngày', year='một năm', three='3 giờ', thin='3 giờ, mỏng quá không vẽ nổi',
        fences=['hàng rào 1', 'hàng rào 1/2'], quotient='S(x)/x', stone='mốc x', houses='số nhà chia cho x/log x', limit='1, nơi thương đi tới',
        curve='1/log t', box='x/log x', t='mốc t', share='so với quãng đã đi', to='đến',
        road=[('"Khoảng"', 'đo bằng gì?'), ('Thương dần tới 1', 'dấu ∼'), ('Hàng rào', 'chữ O, chưa có giới hạn'),
              ('Định lý năm 1896', 'x/log x'), ('Mỗi mốc một phần', 'li(x)'), ('Tờ đơn', '78\u2009498 can')],
        titles=['Thanh của một ngày có một phần tám tô màu, và thanh của một năm mà khúc ba giờ không nhìn thấy được',
                'Một đường nhảy lên 1 ở mỗi lũy thừa của 2 rồi tụt xuống gần 1/2',
                'Một đường răng cưa bắt đầu dưới 1, nhảy lên đến 1,25 rồi xuống dần về 1, có chấm ở các lũy thừa của mười',
                'Đường cong đi xuống 1/log t từ 2 đến 100, bên dưới là cái hộp thấp cao 1/log 100',
                'Năm cột: 31, 12, 2,6, 0,3 và 0,06 phần trăm',
                'Sáu bước: khoảng, thương, hàng rào, định lý năm 1896, mỗi mốc một phần, tờ đơn']),
}
UP = '⁰¹²³⁴⁵⁶⁷⁸⁹'
TULLA = dict(h=112, coat='#5d6b3f', hair='#d8d4cc')


def measure(t, num):
    s = Sheet(700, 300)
    for y, key in ((44, 'day'), (124, 'year')):
        s.rect(40, y, 620, 34, SAND, INK, 2, 3)
        s.text(40, y - 10, t[key], at='start', size=16, bold=True)
    s.rect(41, 45, 620 / 8, 32, ORANGE, r=2)
    s.text(40 + 620 / 16, 66, t['three'], size=16, bold=True)
    s.line(41, 125, 41, 157, ORANGE, .4)
    s.arrow(60, 190, 43, 164, INK, 1.5)
    s.text(68, 196, t['thin'], at='start', size=16)
    s.add(kit.person('oliver', 470, 284, .75, 1, 30))
    s.add(kit.person(('clara', TULLA), 570, 284, .75, -1, 5))
    s.add(kit.cat(330, 284, .7))
    s.line(280, 285, 660, 285, INK, 2)
    return s


def walker(t, num):
    s = Sheet(700, 290)

    def p(x, y):
        return 60 + 72 * log2(x), 330 - 280 * y
    for y, words in zip((1, .5), t['fences'], strict=True):
        s.line(50, p(1, y)[1], 640, p(1, y)[1], ORANGE, 3)
        s.text(50, p(1, y)[1] + (-10 if y == 1 else 22), words, at='start', size=16, bold=True)
    for k in range(8):
        n = 2 ** k
        xs = [n * 2 ** (i / 24) for i in range(24)] + [2 * n - 1e-9]
        s.curve([p(x, n / x if x < 2 * n else .5) for x in xs], BLUE, 3)
        s.line(*p(2 * n, .5), *p(2 * n, 1), BLUE, 1.5, '4 4')
        assert all(stair(x) == n for x in xs[:-1])
        if k:
            s.text(p(n, 1)[0], 242, n, size=15)
    s.text(p(256, 1)[0], 242, 256, size=15)
    s.text(p(16, 1)[0] + 45, p(1, .92)[1] + 4, t['quotient'], size=16, bold=True)
    s.text(350, 274, t['stone'], size=15)
    return s


def down(t, num):
    s = Sheet(700, 330)

    def p(e, y):
        return 60 + 68 * (e - 1), 270 - 600 * (y - .85)
    for y in (.9, 1, 1.1, 1.2):
        s.line(*p(1, y), *p(9, y), ORANGE if y == 1 else PALE, 2.5 if y == 1 else 1)
        s.text(50, p(1, y)[1] + 5, num(y, 1), at='end', size=14)
    pts = [p(1, 4 / (10 / log(10)))]
    for i, q in enumerate(PRIMES, 1):
        if q >= 11 and (i < 170 or i % 150 == 0):
            pts += [p(log(q) / log(10), j / (q / log(q))) for j in (i - 1, i)]
    s.curve(pts, BLUE, 2)
    known = [(k, COUNT[10 ** k] / (10 ** k / log(10 ** k))) for k in range(1, 10)]
    s.curve([p(k, y) for k, y in known[5:]], BLUE, 2)
    for k, y in known:
        s.dot(*p(k, y), BLUE, 5)
        s.text(p(k, y)[0], 294, '10' + UP[k], size=16)
    s.text(p(9, 1)[0], p(9, 1)[1] + 24, t['limit'], at='end', size=16, bold=True)
    s.text(660, p(9, 1.22)[1], t['houses'], at='end', size=16, bold=True)
    s.text(350, 320, t['stone'], size=15)
    return s


def area(t, num):
    s = Sheet(700, 330)

    def p(x, y):
        return 50 + 6 * x, 280 - 165 * y
    pts = [p(2 + i / 4, 1 / log(2 + i / 4)) for i in range(393)]
    s.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in [p(2, 0), *pts, p(100, 0)]) + 'Z', BLUE, opacity=.35)
    h = p(0, 1 / log(100))[1]
    s.rect(50, h, 600, 280 - h, ORANGE, r=0, opacity=.55)
    s.curve(pts, BLUE, 3)
    s.line(50, 280, 662, 280, INK, 2)
    s.line(50, 280, 50, 24, INK, 1.5)
    for y in (.5, 1):
        s.line(44, p(0, y)[1], 50, p(0, y)[1], INK, 1.5)
        s.text(38, p(0, y)[1] + 5, num(y, 1), at='end', size=14)
    for x in (2, 20, 40, 60, 80, 100):
        s.text(p(x, 0)[0], 300, x, size=15)
    s.text(p(12, 0)[0], p(0, .72)[1], t['curve'], at='start', size=17, bold=True)
    s.text(350, 266, t['box'], size=17, bold=True)
    s.text(350, 322, t['t'], size=15)
    return s


def steps(t, num):
    s = Sheet(700, 310)
    for i, (share, p, q) in enumerate(WIDE.values()):
        x, h, r = 60 + 122 * i, 600 * share, 100 * share
        s.rect(x, 226 - h, 80, h, ORANGE)
        s.text(x + 40, 218 - h, num(r, 0 if r > 5 else 1 if r > .2 else 2) + ('%' if t['dec'] == '.' else ' %'), size=17, bold=True)
        a, b = (str(v) if v < 10_000 and t['dec'] == ',' else f'{v:,}'.replace(',', t['sep']) for v in (p, q))
        s.text(x + 40, 248, a, size=15)
        s.text(x + 40, 267, f"{t['to']} {b}", size=15)
    s.line(40, 226, 660, 226, INK, 2)
    s.text(350, 296, t['share'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((measure, walker, down, area, steps, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
