"""The seven pictures of T1 8.3. The numbers come from sums.py. Orange is the place of a miss of 1, blue is everything else."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import GAPS7, MISS13, MISS61, tower

TEXT = {
    'en': dict(sep=', ', floor='floor', whole='whole part', so='fraction', again='and so on', fits='the next gap fits {} times', gap='gap of', start='the tower begins again here',
               round1='first round', round2='second round', miss='miss', sun='the sun', km='1,391,000 km', field='1,766,319 km', small='a small field: 226,154 km',
               titles=['A tower of five floors with the whole numbers 2, 1, 1, 1, 4 from below, and the fractions 2/1, 3/1, 5/2, 8/3, 37/14 beside them.',
                       'Four bars, each shorter than the one above: 0.646, 0.354, 0.292 and 0.063. Marks show how often a bar fits into the one before it.',
                       'A ring with the denominators 3, 2, 3 and 1. An arrow leads from 1 back to 3.',
                       'Ten stems with the misses −4, 3, −3, 4, −1, 4, −3, 3, −4 and 1. The fifth is −1 and the tenth is 1.',
                       'Twenty-two stems with the misses of 61. The eleventh is −1 and the last one is 1.',
                       'A large square with the sun in it as a circle. The circle is narrower than the square. Beside it a small square.',
                       'Six boxes: a tower, gaps, denominators, the period, twice round, a giant.'],
               road=[('A tower', 'fractions near the root'), ('The gap', 'fits into the one before'), ('The denominator', 'is the miss'),
                     ('End of the period', 'there stands the 1'), ('An odd period', 'climb two rounds'), ('A giant for 61', 'on floor 22')]),
    'vi': dict(sep='; ', floor='tầng', whole='phần nguyên', so='phân số', again='cứ thế tiếp', fits='khoảng sau xếp được {} lần', gap='khoảng hở của', start='ngọn tháp bắt đầu lại từ đây',
               round1='vòng thứ nhất', round2='vòng thứ hai', miss='độ lệch', sun='mặt trời', km='1\u2009391\u2009000 km', field='1\u2009766\u2009319 km', small='một thửa nhỏ: 226\u2009154 km',
               titles=['Ngọn tháp năm tầng với các số nguyên 2, 1, 1, 1, 4 từ dưới lên, bên cạnh là các phân số 2/1, 3/1, 5/2, 8/3, 37/14.',
                       'Bốn thanh, thanh sau ngắn hơn thanh trước: 0,646; 0,354; 0,292 và 0,063. Các vạch cho thấy mỗi thanh xếp được bao nhiêu lần vào thanh đứng trước.',
                       'Một vòng tròn với các mẫu số 3, 2, 3 và 1. Có mũi tên từ số 1 trở về số 3.',
                       'Mười đoạn thẳng đứng với các độ lệch −4, 3, −3, 4, −1, 4, −3, 3, −4 và 1. Đoạn thứ năm là −1, đoạn thứ mười là 1.',
                       'Hai mươi hai đoạn thẳng đứng với các độ lệch của số 61. Đoạn thứ mười một là −1, đoạn cuối là 1.',
                       'Một hình vuông lớn, bên trong là mặt trời hình tròn. Hình tròn hẹp hơn hình vuông. Bên cạnh là một hình vuông nhỏ.',
                       'Sáu ô: ngọn tháp, khoảng hở, mẫu số, chu kỳ, đi hai vòng, con số khổng lồ.'],
               road=[('Ngọn tháp', 'những phân số sát căn'), ('Khoảng hở', 'xếp vào khoảng trước'), ('Mẫu số', 'chính là độ lệch'),
                     ('Cuối chu kỳ', 'số 1 đứng ở đó'), ('Chu kỳ lẻ', 'phải leo hai vòng'), ('Số khổng lồ của 61', 'ở tầng 22')]),
}


def house(t, num):
    s = Sheet(700, 400)
    for i, ((_, _, a), (x, y)) in enumerate(tower(7, 5)):
        top = 330 - i * 62
        s.rect(190, top, 170, 56, ORANGE if i == 3 else BLUE, INK, 1.5, opacity=.35 if i == 3 else .15)
        s.text(275, top + 38, a, size=26, bold=True)
        s.text(172, top + 35, f'{t["floor"]} {i + 1}', at='end')
        s.arrow(372, top + 29, 430, top + 29, GREY, 1.5, head=8)
        s.text(446, top + 35, f'{x}/{y}', at='start', size=20, bold=i == 3)
    s.text(275, 66, '⋮', GREY, size=26)
    s.text(275, 32, t['whole'])
    s.text(446, 32, t['so'], at='start')
    return s


def gaps(t, num):
    s = Sheet(700, 330)
    u, x0 = 560, 24
    rows = [p for _, p in tower(7, 4)]
    for i in range(4):
        y, g = 40 + i * 76, GAPS7[i + 1]
        s.text(x0, y - 8, f'{t["gap"]} ({rows[i][0]}{t["sep"]}{rows[i][1]}): {num(g, 3)}', at='start', size=15)
        s.rect(x0, y, g * u, 24, ORANGE if i == 3 else BLUE, opacity=.8 if i == 3 else .45 if i % 2 else .7)
        if i:
            last = GAPS7[i]
            n = int(last / g)
            top = y - 76 + 24
            for k in range(1, n + 1):
                s.line(x0 + k * g * u, top - 24, x0 + k * g * u, top + 6, INK, 2)
            s.text(x0 + last * u + 14, top - 7, t['fits'].format(num(last / g, 2)), at='start', size=15)
    return s


def ring(t, num):
    s = Sheet(700, 300)
    cx, cy, r = 210, 150, 100
    for i, q in enumerate((3, 2, 3, 1)):
        a, b = pi / 2 - i * pi / 2 - .3, pi / 2 - (i + 1) * pi / 2 + .36
        s.path(f'M{cx + r * cos(a):.1f} {cy - r * sin(a):.1f}A{r} {r} 0 0 1 {cx + r * cos(b):.1f} {cy - r * sin(b):.1f}', stroke=INK, width=2.5)
        c = b - .1
        s.arrow(cx + r * cos(b), cy - r * sin(b), cx + r * cos(c), cy - r * sin(c), INK)
        x, y = cx + r * cos(pi / 2 - i * pi / 2), cy - r * sin(pi / 2 - i * pi / 2)
        s.dot(x, y, ORANGE if q == 1 else BLUE, 21)
        s.text(x, y + 8, q, '#fff', size=22, bold=True)
    s.text(400, 118, t['sep'].join('32313231'), at='start', size=20, bold=True)
    s.text(400, 160, '1:', at='start', bold=True)
    s.text(424, 160, t['start'], at='start')
    return s


def stems(values, u, v, half, t, num, small):
    s = Sheet(700, 2 * half + 56)
    x0, y0 = 60, half + 16
    k = len(values) // 2
    s.line(x0 - 10, y0, x0 + (len(values) - 1) * u + 40, y0, GREY, 1.5)
    s.line(x0 + (k - .5) * u + 14, 20, x0 + (k - .5) * u + 14, 2 * half + 20, GREY, 1.5, '6 5')
    for i, m in enumerate(values):
        x, end = x0 + i * u + 14, y0 - m * v
        colour = ORANGE if abs(m) == 1 else BLUE
        s.line(x, y0, x, end, colour, 3)
        s.dot(x, end, colour, 6 if abs(m) == 1 else 5)
        s.text(x, end + (-12 if m > 0 else 24), num(m), size=small, bold=abs(m) == 1)
    s.text(x0 + (k - 1) * u / 2 + 14, 2 * half + 46, t['round1'])
    s.text(x0 + (3 * k - 1) * u / 2 + 14, 2 * half + 46, t['round2'])
    return s


def sun(t, num):
    s = Sheet(700, 380)
    u = 300 / 1766319
    s.rect(60, 30, 300, 300, BLUE, INK, 2, opacity=.18)
    s.ring(210, 180, 1391000 * u / 2, colour=ORANGE, width=3, dash='')
    s.text(210, 176, t['sun'], bold=True)
    s.text(210, 200, t['km'])
    s.size(60, 346, 360, 346, '')
    s.text(210, 370, t['field'])
    w = 226154 * u
    s.rect(440, 330 - w, w, w, BLUE, INK, 2, opacity=.4)
    s.text(440, 330 - w - 14, t['small'], at='start')
    return s


def road(t, num):
    s = Sheet(700, 208)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    makes = (house, gaps, ring, lambda t, num: stems(MISS13, 62, 20, 120, t, num, 16), lambda t, num: stems(MISS61, 27.5, 7.6, 126, t, num, 14), sun, road)
    for n, (make, title) in enumerate(zip(makes, t['titles'], strict=True), 1):
        make(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
