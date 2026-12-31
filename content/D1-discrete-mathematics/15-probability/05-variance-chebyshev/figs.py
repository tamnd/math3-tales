"""The six pictures of D1 15.5, drawn from the numbers of sums.py."""
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import COPY, DAYS, DRAY, PELL, SPREAD, TWO, far

TEXT = {
    'en': dict(held='held at 2', mm='mm of rain on one day', side='side', dev=['deviations −1, +1', 'deviations −2 (nine days), +18 (one day)'], mean='mean square',
               weight='weight', share=['the weight of the rainy days', 'mm'], area='area 2', often=['1/10 wide: fits', '1/5 wide: area 4, too much'],
               bound='bound', k='distance from the mean in standard deviations', first='strangers', second='copy', sum='sum of two days in mm', var=['variance 2', 'variance 4'],
               days=['1 day', '4 days', '16 days', '64 days'], sd='standard deviation of the average, in mm', two='mean 2',
               road=[('Two averages', 'both are 2'), ('Variance', 'the mean of the squares'), ('Standard deviation', '1 mm and 6 mm'),
                     ('Two bounds', 'from one or two numbers'), ('Independent sums', 'the variances add'), ('n days', 'divide by the root of n')],
               titles=['Two level beams held at 2: Pell with half the weight at 1 and half at 3, Dray with nine tenths at 0 and one tenth at 20',
                       'Squares with the sides 1 and 1 for Pell; nine squares with side 2 and one with side 18 for Dray; mean squares with the sides 1 and 6',
                       'A block of height 20 and width one tenth has the area 2; a block of width one fifth has the area 4',
                       'The curve 1 divided by k squared, with the true weights of Pell and Dray on or below it',
                       'Bars from 2 minus sd to 2 plus sd for 1, 4, 16 and 64 days: 6, 3, 1.5 and 0.75', 'Six boxes with arrows: two averages, variance, standard deviation, two bounds, independent sums, n days']),
    'vi': dict(held='đỡ ở 2', mm='mi-li-mét mưa trong một ngày', side='cạnh', dev=['độ lệch −1; +1', 'độ lệch −2 (chín ngày); +18 (một ngày)'], mean='bình phương trung bình',
               weight='trọng lượng', share=['trọng lượng của những ngày mưa', 'mm'], area='diện tích 2', often=['rộng 1/10: vừa', 'rộng 1/5: diện tích 4, quá nhiều'],
               bound='mức chặn', k='khoảng cách đến trung bình, tính bằng độ lệch chuẩn', first='người dưng', second='chép lại', sum='tổng hai ngày, mm', var=['phương sai 2', 'phương sai 4'],
               days=['1 ngày', '4 ngày', '16 ngày', '64 ngày'], sd='độ lệch chuẩn của trung bình, tính bằng mm', two='trung bình 2',
               road=[('Hai số trung bình', 'cả hai đều là 2'), ('Phương sai', 'trung bình các bình phương'), ('Độ lệch chuẩn', '1 mm và 6 mm'),
                     ('Hai mức chặn', 'chỉ từ một, hai con số'), ('Tổng độc lập', 'phương sai cộng được'), ('n ngày', 'chia cho căn của n')],
               titles=['Hai thanh đòn nằm ngang, đỡ ở 2: Pell có nửa trọng lượng ở 1 và nửa ở 3, Dray có chín phần mười ở 0 và một phần mười ở 20',
                       'Hình vuông cạnh 1 và 1 cho Pell; chín hình cạnh 2 và một hình cạnh 18 cho Dray; hình vuông trung bình có cạnh 1 và 6',
                       'Khối cao 20 rộng một phần mười có diện tích 2; khối rộng một phần năm có diện tích 4',
                       'Đường cong 1 chia cho k bình phương, trọng lượng thật của Pell và Dray nằm trên đường hoặc phía dưới',
                       'Các thanh từ 2 trừ độ lệch chuẩn đến 2 cộng độ lệch chuẩn cho 1, 4, 16 và 64 ngày: 6; 3; 1,5 và 0,75', 'Sáu ô nối bằng mũi tên: hai số trung bình, phương sai, độ lệch chuẩn, hai mức chặn, tổng độc lập, n ngày']),
}


def beams(t, num):
    s = Sheet(700, 330)
    x0, unit = 110, 26
    for y, name, d in ((110, 'Pell', PELL), (250, 'Dray', DRAY)):
        s.text(20, y + 5, name, at='start', bold=True)
        for v, p in d.items():
            for k in range(int(p * 10)):
                col, row = (0, k) if name == 'Pell' else (k % 3 - (1 if p > .5 else 0), k // 3)
                s.rect(x0 + v * unit - 11 + col * 23, y - 19 - row * 17, 22, 16, BLUE, INK, 1, r=2, opacity=.4)
        s.line(x0 - 40, y, x0 + 20 * unit + 30, y, INK, 4)
        x = x0 + 2 * unit
        s.poly([(x, y + 3), (x - 15, y + 34), (x + 15, y + 34)], ORANGE, INK, 1.3, .5)
        s.text(x + 62, y + 32, t['held'], at='start', bold=True)
        for v in ({'Pell': (1, 3), 'Dray': (0, 20)}[name]):
            s.text(x0 + v * unit, y + 22, num(v))
    s.text(x0 + 11 * unit, 318, t['mm'], size=15)
    return s


def squares(t, num):
    s = Sheet(700, 300)
    u, base = 11, 230
    s.text(20, 26, 'Pell: ' + t['dev'][0], at='start')
    s.text(210, 26, 'Dray: ' + t['dev'][1], at='start')
    for k in range(2):
        s.rect(40 + k * 20, base - u, u, u, BLUE, INK, 1, opacity=.4)
    s.rect(130, base - u, u, u, ORANGE, INK, 1, opacity=.6)
    for k in range(9):
        s.rect(215 + (k % 3) * 28, base - 2 * u - (k // 3) * 28, 2 * u, 2 * u, BLUE, INK, 1, opacity=.4)
    s.rect(315, base - 18 * u, 18 * u, 18 * u, BLUE, INK, 1, opacity=.4)
    s.text(315 + 9 * u, base - 9 * u + 5, '18 · 18 = 324')
    s.rect(575, base - 6 * u, 6 * u, 6 * u, ORANGE, INK, 1, opacity=.6)
    s.text(575 + 3 * u, base - 3 * u + 5, '36', bold=True)
    s.text(135, base - 22, '1', bold=True)
    s.line(20, base, 680, base, GREY, 1)
    s.text(50, base + 24, '1 · 1', size=15)
    s.text(250, base + 24, '2 · 2 = 4', size=15)
    s.text(607, base + 24, f"{t['side']} 6", size=15)
    s.text(135, base + 24, f"{t['side']} 1", size=15)
    s.rect(20, 270, 14, 14, ORANGE, INK, 1, opacity=.6)
    s.text(42, 283, t['mean'], at='start', size=15)
    return s


def block(t, num):
    s = Sheet(700, 330)
    base, h, w = 260, 10, 260
    for x0, p, good in ((70, .1, True), (400, .2, False)):
        s.line(x0, base, x0 + w, base, INK, 1.5)
        s.line(x0, base, x0, base - 21 * h, INK, 1.5)
        for v in (2, 10, 20):
            s.line(x0 - 5, base - v * h, x0, base - v * h, INK, 1.2)
            s.text(x0 - 10, base - v * h + 5, num(v), at='end', size=15)
        s.rect(x0, base - 2 * h, w, 2 * h, SAND, GREY, 1.2)
        s.rect(x0, base - 20 * h, w * p, 20 * h, BLUE if good else ORANGE, INK, 1.3, opacity=.45)
        s.text(x0 + w * p + 12, base - 14 * h, t['often'][0 if good else 1], at='start', bold=True, size=15)
        s.text(x0 + w * .62, base - 5, t['area'], size=15)
        s.text(x0, base + 22, '0', size=15)
        s.text(x0 + w, base + 22, '1', size=15)
        s.text(x0 + w / 2, base + 22, t['weight'], size=15)
        s.text(x0 - 10, 28, t['share'][1], at='end', size=15)
        s.text(x0 + w / 2, 312, '20 · 1/10 = 2' if good else '20 · 1/5 = 4', bold=True)
    return s


def bound(t, num):
    s = Sheet(700, 340)
    X, Y = (lambda k: 70 + 115 * k), (lambda p: 270 - 220 * p)
    s.arrow(70, 270, 670, 270, INK, 1.5)
    s.line(70, 270, 70, 30, INK, 1.5)
    for k in range(1, 6):
        s.line(X(k), 270, X(k), 275, INK, 1.2)
        s.text(X(k), 293, num(k), size=15)
    for p, w in ((1, '1'), (.5, '1/2'), (.25, '1/4')):
        s.line(65, Y(p), 70, Y(p), INK, 1.2)
        s.text(60, Y(p) + 5, w, at='end', size=15)
    s.curve([(X(1 + i / 25), Y(1 / (1 + i / 25) ** 2)) for i in range(102)], ORANGE, 3)
    s.text(X(1.62), Y(.5), t['bound'] + ' 1/k²', at='start', bold=True)
    for k in (1.5, 2, 2.5, 3, 4, 5):
        s.dot(X(k), Y(float(far(DRAY, k))), BLUE, 6)
        s.ring(X(k), Y(float(far(PELL, k))), 6, 6, INK, 2)
    s.ring(X(1), Y(1), 6, 6, INK, 2)
    s.dot(490, 62, BLUE, 6)
    s.text(505, 67, 'Dray', at='start')
    s.ring(570, 62, 6, 6, INK, 2)
    s.text(585, 67, 'Pell', at='start')
    s.text(360, 324, t['k'], size=15)
    return s


def many(t, num):
    s = Sheet(700, 320)
    x = lambda v: 330 + (v - 2) * 34
    s.line(x(2), 24, x(2), 250, GREY, 1.5, dash='5 5')
    for i, (n, w) in enumerate(zip(t['days'], SPREAD, strict=True)):
        y = 38 + i * 54
        s.text(20, y + 20, n, at='start', bold=True)
        s.rect(x(2 - w), y, 2 * w * 34, 28, BLUE, INK, 1.2, r=3, opacity=.4)
        s.text(680, y + 20, num(w), at='end', bold=True)
    s.line(x(-4), 256, x(8), 256, INK, 1.5)
    for v in range(-4, 9, 2):
        s.line(x(v), 256, x(v), 261, INK, 1.2)
        s.text(x(v), 279, num(v, 0) if v >= 0 else '−' + num(-v, 0), size=15)
    s.text(20, 308, t['two'] + ' mm', at='start', size=15)
    s.text(680, 308, t['sd'], at='end', size=15)
    return s


def road(t, num):
    s = Sheet(700, 218)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    assert SPREAD == [6 / sqrt(n) for n in DAYS] and len(TWO) == 3 and len(COPY) == 2
    for n, (picture, title) in enumerate(zip((beams, squares, block, bound, many, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
