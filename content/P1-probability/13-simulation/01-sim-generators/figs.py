"""The pictures of P1 13.1: the breakfast table, one turn of the crank, four rings, stripes, two starts, and the road."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CHAIRS, GONG, RULES, SMALL, fair, row

TEXT = {
    'en': dict(
        table=('breakfast', 'table'), wobbly='wobbles', start='start of the day',
        dial='on the dial', times='times 5', plus='plus 1', drop='drop full eights', out='three eights', left='left over',
        rule='times {}, plus {}', now='this number', then='the next number', ten='times 10', other='times 65',
        starts=['start 2100', 'again 2100', 'start 2101'],
        titles=['Eight chairs round a table. Arrows lead from chair 0 to 1, 6, 7, 4, 5, 2, 3 and back to 0. Chair 5 is orange',
                'The number 6 goes through three boxes: times 5 is 30, plus 1 is 31, drop three full eights, and 7 is left',
                'Four rules on the numbers 0 to 7 as arrows: rings of eight, four and four numbers, and a tail of two numbers that ends on 5',
                'Two squares of dots. On the left all dots lie on ten slanted stripes, on the right they fill the square in a fine pattern',
                'Three lines from 0 to 1, each with eight numbered dots. The first two are the same, the third is different after a few turns',
                'The road of the tale in six steps'],
        road=[('Wobbly chair', 'always the fifth'), ('The lid', 'times, plus, rest'), ('The ring', 'at most all states'),
              ('Fair number', 'state by teeth'), ('Pairs', 'stripes show faults'), ('The start', 'written down first')]),
    'vi': dict(
        table=('bàn', 'ăn sáng'), wobbly='cập kênh', start='đầu ngày',
        dial='trên mặt số', times='nhân 5', plus='cộng 1', drop='bỏ từng tám', out='ba lần tám', left='còn lại',
        rule='nhân {}, cộng {}', now='số này', then='số ngay sau', ten='nhân 10', other='nhân 65',
        starts=['từ 2100', 'lại từ 2100', 'từ 2101'],
        titles=['Tám chiếc ghế quanh bàn. Mũi tên đi từ ghế 0 sang 1, 6, 7, 4, 5, 2, 3 rồi về 0. Ghế 5 màu cam',
                'Số 6 đi qua ba ô: nhân 5 được 30, cộng 1 được 31, bỏ ba lần tám, còn lại 7',
                'Bốn quy tắc trên các số từ 0 đến 7 vẽ bằng mũi tên: ba vòng gồm tám, bốn, bốn số, và một đoạn đuôi hai số kết thúc ở số 5',
                'Hai hình vuông đầy chấm. Bên trái mọi chấm nằm trên mười vệt sọc xiên, bên phải các chấm phủ hình vuông thành hoa văn mịn',
                'Ba đoạn từ 0 đến 1, mỗi đoạn có tám chấm đánh số. Hai đoạn đầu giống nhau, đoạn thứ ba khác đi sau vài vòng quay',
                'Con đường của truyện qua sáu bước'],
        road=[('Ghế cập kênh', 'luôn là người thứ năm'), ('Dưới nắp', 'nhân, cộng, lấy dư'), ('Cái vòng', 'không quá số trạng thái'),
              ('Số công bằng', 'trạng thái chia số răng'), ('Từng cặp', 'vệt sọc lộ chỗ sai'), ('Khởi đầu', 'phải viết ra trước')]),
}


def ring(s, x, y, r, small, arrows, marks=(), size=16):
    """Eight numbers on a circle, 0 at the top, and an arrow for each turn of the crank."""
    at = [(x + r * sin(2 * pi * k / 8), y - r * cos(2 * pi * k / 8)) for k in range(8)]
    for a, b in arrows:
        (p, q), (u, v) = at[a], at[b]
        if a == b:
            s.path(f'M{p - 9:.1f} {q + small - 2:.1f}c-14 26 32 26 19 1', stroke=INK, width=2)
            s.poly([(p + 7, q + small - 2), (p + 15.5, q + small + 7), (p + 4.5, q + small + 8)], fill=INK)
            continue
        length = ((u - p) ** 2 + (v - q) ** 2) ** .5
        c, d = (u - p) / length, (v - q) / length
        s.arrow(p + c * (small + 2), q + d * (small + 2), u - c * (small + 4), v - d * (small + 4), INK, 2, head=9)
    used = {a for pair in arrows for a in pair}
    for k, (p, q) in enumerate(at):
        s.dot(p, q, ORANGE if k in marks else BLUE if k in used else GREY, small)
        s.text(p, q + size * .36, k, '#fff', bold=True, size=size)
    return at


def table(t, num):
    s = Sheet(700, 400)
    s.dot(350, 200, SAND, 96)
    s.ring(350, 200, 96, colour=INK, dash='')
    at = ring(s, 350, 200, 150, 22, list(zip(CHAIRS, CHAIRS[1:], strict=False)), marks=[5], size=18)
    s.text(at[0][0] + 36, at[0][1] - 4, t['start'], at='start', size=15)
    s.text(at[5][0] - 32, at[5][1] + 24, t['wobbly'], at='end', size=15, bold=True)
    s.rect(296, 176, 108, 50, SAND, r=8)
    s.text(350, 197, t['table'][0], size=15)
    s.text(350, 216, t['table'][1], size=15)
    return s


def turn(t, num):
    s = Sheet(700, 210)
    s.dot(60, 92, BLUE, 30)
    s.text(60, 101, 6, '#fff', bold=True, size=26)
    s.text(60, 150, t['dial'], size=15)
    for k, (word, line) in enumerate(((t['times'], '30'), (t['plus'], '31'), (t['drop'], '31 \u2212 24'))):
        x = 130 + 160 * k
        s.arrow(x - 34, 92, x - 4, 92)
        s.rect(x, 56, 122, 72, SAND, INK, r=9)
        s.text(x + 61, 84, word, size=15)
        s.text(x + 61, 112, line, bold=True, size=18)
    s.text(130 + 320 + 61, 154, t['out'], size=15)
    s.arrow(576, 92, 604, 92)
    s.dot(640, 92, ORANGE, 30)
    s.text(640, 101, 7, '#fff', bold=True, size=26)
    s.text(640, 150, t['left'], size=15)
    return s


def rings(t, num):
    s = Sheet(700, 560)
    for n, (a, c) in enumerate(RULES):
        x, y = 185 + 330 * (n % 2), 165 + 275 * (n // 2)
        s.text(x, y - 122, t['rule'].format(a, c), bold=True)
        states = row(a, c, 8, 0, 8)
        ring(s, x, y, 88, 15, sorted(set(zip(states, states[1:], strict=False))), marks=[5] if a == 4 else ())
    return s


def stripes(t, num):
    s = Sheet(700, 390)
    for x0, a, word in ((52, 10, t['ten']), (392, 65, t['other'])):
        side, y0, x = 270, 325, 37
        s.rect(x0, y0 - side, side, side, 'none', GREY, 1.3)
        for _ in range(SMALL - 1):
            y = a * x % SMALL
            s.add(f'<circle cx="{x0 + side * x / SMALL:.1f}" cy="{y0 - side * y / SMALL:.1f}" r="1.7" fill="{BLUE}"/>')
            x = y
        s.text(x0 + side / 2, 38, word, bold=True)
        s.text(x0 + side / 2, y0 + 40, t['now'], size=15)
        s.text(x0, y0 + 20, 0, size=14)
        s.text(x0 + side, y0 + 20, 1, size=14)
        s.text(x0 - 12, y0 - side + 6, 1, size=14, at='end')
        s.add(f'<text x="{x0 - 16}" y="{y0 - side / 2}" transform="rotate(-90 {x0 - 16} {y0 - side / 2})" text-anchor="middle" font-size="15">{t["then"]}</text>')
    return s


def starts(t, num):
    s = Sheet(700, 345)
    for k, (word, seed) in enumerate(zip(t['starts'], (GONG, GONG, GONG + 1), strict=True)):
        y, x0, w = 92 + 105 * k, 150, 520
        s.text(16, y + 5, word, at='start', size=15, bold=True)
        s.line(x0, y, x0 + w, y, GREY, 2)
        for v in (0, 1):
            s.line(x0 + w * v, y - 8, x0 + w * v, y + 8, GREY, 2)
            s.text(x0 + w * v, y + 28, v, size=14)
        places = []
        for n, u in enumerate(fair(seed, 8), 1):
            x = x0 + w * u
            up = next(h for h in range(9) if all(h != level or abs(x - p) >= 25 for p, level in places))
            places.append((x, up))
            if up:
                s.line(x, y, x, y - 24 * up, GREY, 1.2)
            s.dot(x, y - 24 * up, ORANGE if k == 2 else BLUE, 11)
            s.text(x, y - 24 * up + 5, n, '#fff', bold=True, size=14)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((table, turn, rings, stripes, starts, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
