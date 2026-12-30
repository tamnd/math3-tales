"""The seven pictures of T1 6.3: a cart with a bent wheel, large tiles, two tables, chips, and circles."""
from math import isqrt, sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import cart, factors

GREEN = '#398d76'
TEXT = {
    'en': dict(
        left='to the left', right='to the right', forward='forward', side='left', ends=['(4, 7): 16 + 49', '(8, −1): 64 + 1'],
        big='one large tile', packs=['14 · 14 = 196', '7 · 7 = 49'], mod='remainders by', no='bad load', yes='good load', count='16 points: x² + y² = 65', plate='80 points without the middle, area 25π ≈ 78.5',
        road=[('Two good parts', 'turn left or right'), ('Good × good', 'good again'), ('One bad prime', 'must be in both sides'),
              ('Bad primes', 'only in pairs'), ('Count the points', 'divisors: 1 minus 3'), ('Average', 'the circle gives π')],
        titles=['Two roads of a cart on squared ground, both from the corner by three long slanted steps, then one to the left to (4, 7) and one to the right to (8, −1)',
                'Four large tiles and one large tile, each of seven by seven small tiles',
                'Two tables of remainders. For 7 only the corner cell is orange, for 5 nine cells are orange',
                'The prime factors of 45, 245, 63 and 1001 as round chips. Equal orange chips are joined in 45, 245 and 63',
                'Sixteen points with whole coordinates on a circle round the origin',
                'A circle with radius 5 on squared paper, with a small square round each point in it',
                'Six steps: two good parts, good times good, one bad prime, bad primes in pairs, count the points, average']),
    'vi': dict(
        left='quay sang trái', right='quay sang phải', forward='phía trước', side='bên trái', ends=['(4, 7): 16 + 49', '(8, −1): 64 + 1'],
        big='một viên gạch lớn', packs=['14 · 14 = 196', '7 · 7 = 49'], mod='số dư khi chia cho', no='xe xấu', yes='xe tốt', count='16 điểm: x² + y² = 65', plate='80 điểm, không kể tâm; diện tích 25π ≈ 78,5',
        road=[('Hai thừa số tốt', 'quay trái hoặc phải'), ('Tốt × tốt', 'vẫn là tốt'), ('Một số xấu', 'phải ở cả hai cạnh'),
              ('Các số xấu', 'chỉ đi theo đôi'), ('Đếm số điểm', 'ước dư 1 trừ ước dư 3'), ('Trung bình', 'hình tròn cho số π')],
        titles=['Hai đường đi của chiếc xe trên nền kẻ ô, cùng xuất phát từ góc với ba bước xiên, rồi một đường quay trái đến (4, 7), một đường quay phải đến (8, −1)',
                'Bốn viên gạch lớn và một viên gạch lớn, mỗi viên gồm bảy nhân bảy viên nhỏ',
                'Hai bảng số dư. Với 7 chỉ ô ở góc có màu cam, với 5 có chín ô màu cam',
                'Các thừa số nguyên tố của 45, 245, 63 và 1001 vẽ thành những quân tròn. Các quân màu cam giống nhau được nối trong 45, 245 và 63',
                'Mười sáu điểm có tọa độ nguyên trên một đường tròn quanh gốc tọa độ',
                'Hình tròn bán kính 5 trên giấy kẻ ô, mỗi điểm trong hình có một ô vuông nhỏ',
                'Sáu bước: hai thừa số tốt, tốt nhân tốt, một số xấu, các số xấu đi theo đôi, đếm số điểm, trung bình']),
}


def roads(t, num):
    s, k = Sheet(700, 370), 34
    x0, y0 = 130, 300
    def at(x, y): return x0 + x * k, y0 - y * k
    for i in range(0, 10):
        s.line(*at(i, -1), *at(i, 8), PALE, 1)
    for j in range(-1, 9):
        s.line(*at(0, j), *at(9, j), PALE, 1)
    s.arrow(*at(0, 0), *at(9.6, 0), GREY, 1.5, head=8)
    s.arrow(*at(0, -1), *at(0, 8.5), GREY, 1.5, head=8)
    s.text(at(9.7, 0)[0], y0 + 5, t['forward'], at='start')
    s.text(x0 - 12, at(0, 8.2)[1] + 5, t['side'], at='end')
    corner = cart((2, 1), 3, 0)
    for left, colour in ((True, ORANGE), (False, GREEN)):
        end = cart((2, 1), 3, 2, left)
        s.line(*at(0, 0), *at(*end), colour, 2, '6 6')
        last = corner
        for i in (1, 2):
            p = cart((2, 1), 3, i, left)
            s.arrow(*at(*last), *at(*p), colour, 3)
            last = p
        s.dot(*at(*end), colour, 7)
    last = (0, 0)
    for i in (1, 2, 3):
        p = cart((2, 1), i, 0)
        s.arrow(*at(*last), *at(*p), BLUE, 3)
        last = p
    s.dot(*at(0, 0), INK, 6)
    for path in (((0, 0), (2, 0), (2, 1)), ((6, 3), (5, 3), (5, 5))):  # the first step before and after the turn
        for p, q in zip(path, path[1:], strict=False):
            s.line(*at(*p), *at(*q), INK, 2, '3 3')
    for x, y, words in ((1, -.55, '2'), (2.3, .3, '1'), (5.36, 3.2, '−1'), (4.65, 3.9, '2')):
        s.text(*at(x, y), words, bold=True)
    s.text(500, at(0, 7)[1] + 5, t['left'], at='start', bold=True)
    s.text(500, at(0, 7)[1] + 29, t['ends'][0], at='start')
    s.text(500, at(0, 2)[1] + 5, t['right'], at='start', bold=True)
    s.text(500, at(0, 2)[1] + 29, t['ends'][1], at='start')
    return s


def large_tiles(t, num):
    s, k = Sheet(700, 270), 14
    def large(x, y, colour):
        for i in range(7):
            for j in range(7):
                s.rect(x + i * k + .6, y + j * k + .6, k - 1.2, k - 1.2, colour, colour, .6, 1, .3)
        s.rect(x, y, 7 * k, 7 * k, 'none', INK, 2.5)
    for i in range(2):
        for j in range(2):
            large(60 + i * 7 * k, 24 + j * 7 * k, BLUE)
    large(400, 24 + 7 * k, ORANGE)
    s.text(60 + 7 * k, 250, t['packs'][0], bold=True)
    s.text(400 + 3.5 * k, 250, t['packs'][1], bold=True)
    s.text(516, 24 + 10.5 * k, t['big'], at='start')
    return s


def two_tables(t, num):
    s = Sheet(700, 330)
    for x0, q in ((60, 7), (420, 5)):
        w = 38
        y0 = 62
        s.text(x0 + q * w / 2, 22, f"{t['mod']} {q}", bold=True)
        for i in range(q):
            s.text(x0 + i * w + w / 2, y0 - 8, i, size=15)
            s.text(x0 - 12, y0 + i * w + 24, i, size=15)
            for j in range(q):
                c = (i * i + j * j) % q
                s.rect(x0 + i * w, y0 + j * w, w - 3, w - 3, ORANGE if c == 0 else BLUE, None, r=4, opacity=.6 if c == 0 else .13)
                s.text(x0 + i * w + w / 2 - 1.5, y0 + j * w + 23, c, size=15, bold=c == 0)
        s.text(x0 + q * w + 8, y0 - 8, 'x', at='start', italic=True)
        s.text(x0 - 34, y0 + q * w / 2 + 5, 'y', italic=True)
    return s


def chips(t, num):
    s = Sheet(700, 250)
    for i, n in enumerate((45, 245, 63, 1001)):
        x0, y = 15 + i % 2 * 350, 62 + i // 2 * 118
        f = factors(n)
        good = all(f.count(q) % 2 == 0 for q in f if q % 4 == 3)
        s.text(x0, y + 6, f'{n} =', at='start', size=18, bold=True)
        for j, q in enumerate(f):
            x = x0 + 92 + j * 52
            if q % 4 == 3 and j and f[j - 1] == q:
                s.path(f'M{x - 47} {y - 22}q21 -20 42 0', stroke=INK, width=2.5)
            s.add(f'<circle cx="{x}" cy="{y}" r="22" fill="{ORANGE if q % 4 == 3 else BLUE}" fill-opacity="{.5 if q % 4 == 3 else .22}" stroke="{INK}" stroke-width="1.5"/>')
            s.text(x, y + 6, q, bold=True)
        s.text(x0 + 92 + 3 * 52 - 14, y + 6, t['yes'] if good else t['no'], at='start')
    return s


def circle65(t, num):
    s, k = Sheet(700, 380), 19
    x0, y0 = 230, 190
    for i in range(-9, 10):
        s.line(x0 + i * k, y0 - 9 * k, x0 + i * k, y0 + 9 * k, PALE, 1)
        s.line(x0 - 9 * k, y0 + i * k, x0 + 9 * k, y0 + i * k, PALE, 1)
    s.line(x0 - 9 * k, y0, x0 + 9 * k, y0, GREY, 1.5)
    s.line(x0, y0 - 9 * k, x0, y0 + 9 * k, GREY, 1.5)
    s.ring(x0, y0, sqrt(65) * k, colour=INK, width=2, dash='')
    for x in range(-8, 9):
        for y in range(-8, 9):
            if x * x + y * y == 65:
                s.dot(x0 + x * k, y0 - y * k, ORANGE if abs(x) in (4, 7) else GREEN, 7)
    s.text(446, 160, t['count'], at='start', bold=True)
    for y, colour, words in ((194, ORANGE, '16 + 49, 49 + 16'), (224, GREEN, '64 + 1, 1 + 64')):
        s.dot(455, y - 5, colour, 7)
        s.text(472, y, words, at='start')
    return s


def plate(t, num):
    s, k = Sheet(700, 370), 28
    x0, y0, m = 350, 170, isqrt(25)
    for x in range(-m, m + 1):
        for y in range(-m, m + 1):
            if x * x + y * y <= 25:
                s.rect(x0 + (x - .5) * k, y0 + (y - .5) * k, k, k, BLUE, '#fff', 1.5, opacity=.25)
                s.dot(x0 + x * k, y0 + y * k, INK if x or y else GREY, 3)
    s.ring(x0, y0, 5 * k, colour=ORANGE, width=3, dash='')
    s.text(x0, 354, t['plate'])
    return s


def map_of_steps(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (roads, large_tiles, two_tables, chips, circle65, plate, map_of_steps)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
