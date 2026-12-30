"""The seven pictures of T1 10.4, drawn from the lids, the loads and the fences in sums.py."""
from math import log, log10

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PI, PRIMES, loads, lower, pi, upper

PEN = '#2a6fbb'
TEXT = {
    'en': dict(
        sep=',', head='Order for oil, one can for each house', more='Certainly not more than', less='Certainly not less than', cans='cans',
        small='Both lines must be true.', signed='signed: Oliver', stone='stone', whole='all lids together: less than', weights='sum of the weights',
        lid='n log 4', cap='nobody carries more than 60', prime='prime', houses='houses', up='not more than', low='not less than',
        share='share of the stones with a house, in percent',
        road=[('The form', 'two lines, both true'), ('A lid', 'large houses below 4ⁿ'), ('Halves', 'a lid for the whole road'),
              ('Weights', 'small houses are few'), ('Porters', 'at most 2n for each'), ('Two fences', 'constants for x/log x')],
        titles=['A form with two lines. Oliver has written 1,000,000 and 0. He stands beside it with the cat',
                'A road of 1000 stones cut at 500, 250, 125 and 62, with a lid over each piece',
                'The stair of the sum of log p up to n = 200 and above it the line n log 4',
                'Twelve bars for the prime powers 16, 7, 11, 17, 19, 31, 37, 41, 43, 47, 53 and 59 below a line at 60',
                'The stair of the number of primes up to 1000 between two curves',
                'Points for the share of primes from 25 percent at 100 to 3.8 percent at a million million, between two curves',
                'Six steps: the form, a lid, halves, weights, porters, two fences']),
    'vi': dict(
        sep='\u2009', head='Đơn đặt dầu, mỗi nhà một can', more='Chắc chắn không nhiều hơn', less='Chắc chắn không ít hơn', cans='can',
        small='Cả hai dòng đều phải đúng.', signed='ký tên: Oliver', stone='mốc', whole='mọi cái nắp gộp lại: dưới', weights='tổng các quả cân',
        lid='n log 4', cap='không ai vác quá 60', prime='số nguyên tố', houses='số nhà', up='không nhiều hơn', low='không ít hơn',
        share='tỉ lệ mốc có nhà, tính theo phần trăm',
        road=[('Tờ đơn', 'hai dòng, đều đúng'), ('Cái nắp', 'nhà to nằm dưới 4ⁿ'), ('Cắt đôi', 'nắp cho cả con đường'),
              ('Quả cân', 'nhà nhỏ thì ít'), ('Người khuân vác', 'mỗi người không quá 2n'), ('Hai hàng rào', 'hằng số nhân x/log x')],
        titles=['Tờ đơn có hai dòng. Oliver đã viết 1 000 000 và 0. Cậu đứng bên cạnh cùng con mèo',
                'Con đường 1000 mốc cắt ở 500, 250, 125 và 62, trên mỗi khúc có một cái nắp',
                'Cầu thang của tổng các log p đến n = 200, phía trên là đường thẳng n log 4',
                'Mười hai cột cho các lũy thừa 16, 7, 11, 17, 19, 31, 37, 41, 43, 47, 53 và 59, dưới vạch 60',
                'Cầu thang số các số nguyên tố đến 1000 nằm giữa hai đường cong',
                'Các điểm chỉ tỉ lệ số nguyên tố, từ 25 phần trăm ở 100 xuống 3,8 phần trăm ở một triệu triệu, giữa hai đường cong',
                'Sáu bước: tờ đơn, cái nắp, cắt đôi, quả cân, người khuân vác, hai hàng rào']),
}


def form(t, num):
    s = Sheet(700, 292)
    s.rect(40, 16, 470, 256, '#fffdf6', INK, 2, 4)
    s.text(275, 52, t['head'], size=17, bold=True)
    s.line(64, 66, 486, 66, GREY, 1)
    for y, key, value in ((118, 'more', f'{1_000_000:,}'.replace(',', t['sep'])), (172, 'less', '0')):
        s.text(64, y, t[key], at='start', size=16)
        s.line(286, y + 6, 430, y + 6, GREY, 1.5, '3 4')
        s.text(358, y, value, PEN, size=20, bold=True, italic=True)
        s.text(442, y, t['cans'], at='start', size=16)
    s.text(64, 216, t['small'], at='start', size=14)
    s.text(486, 250, t['signed'], PEN, at='end', size=17, italic=True)
    s.add(kit.person('oliver', 582, 270, 1.0, -1, 40), kit.cat(655, 270, .75, look=-1))
    s.line(520, 272, 690, 272, INK, 2)
    return s


def halves(t, num):
    s, x0, u = Sheet(700, 214), 30, .64
    cuts = (1000, 500, 250, 125, 62, 0)
    for i, (b, a) in enumerate(zip(cuts, cuts[1:], strict=False)):
        x, w = x0 + a * u, (b - a) * u
        s.rect(x, 104, w, 44, (ORANGE, BLUE)[i % 2] if a else PALE, opacity=(.5, .4)[i % 2] if a else .7)
        if a:
            s.rect(x + 1, 88, w - 2, 10, INK, r=3)
        s.line(x0 + b * u, 100, x0 + b * u, 156, INK, 2)
        s.text(x0 + b * u, 176, b, size=15, bold=True)
    for x, w in ((750, '4⁵⁰⁰'), (375, '4²⁵⁰'), (187, '4¹²⁵'), (93, '4⁶²')):
        s.text(x0 + x * u, 78, w, size=18, bold=True)
    s.line(x0, 148, 670, 148, INK, 2)
    s.text(350, 34, t['whole'] + ' 4¹⁰⁰⁰', size=17)
    s.text(350, 204, t['stone'], size=15)
    return s


def weights(t, num):
    s = Sheet(700, 372)
    p = s.plane(56, 322, 3, (0, 200), (0, 280), unit_y=1.02, grid=False, numbers=False)
    for j in range(50, 251, 50):
        s.line(*p(0, j), *p(200, j), PALE, 1)
        s.text(46, p(0, j)[1] + 5, j, at='end', size=14)
    for i in range(20, 201, 20):
        s.text(p(i, 0)[0], 342, i, size=14)
    s.line(*p(0, 0), *p(200, 200 * log(4)), ORANGE, 3)
    points, v = [p(0, 0)], 0
    for q in PRIMES[:pi(200)]:
        points += [p(q, v), p(q, v + log(q))]
        v += log(q)
    s.curve([*points, p(200, v)], BLUE, 3)
    s.text(p(128, 0)[0], p(0, 205)[1], t['lid'], at='end', size=16, bold=True)
    s.text(p(150, 0)[0], p(0, 88)[1], t['weights'], at='start', size=16, bold=True)
    s.text(356, 364, t['stone'] + ' n', size=15)
    return s


def porters(t, num):
    s, load = Sheet(700, 326), loads(30)
    for i, (p, q) in enumerate(load.items()):
        x, h = 62 + 51 * i, 3.7 * q
        s.rect(x, 272 - h, 40, h, ORANGE if p == 2 else BLUE, r=2, opacity=.9)
        s.text(x + 20, 272 - h + (17 if h > 30 else -6), q, '#fff' if h > 30 else INK, size=15, bold=True)
        s.text(x + 20, 292, p, size=15)
    s.line(46, 272, 684, 272, INK, 2)
    s.line(46, 50, 684, 50, INK, 2, '8 5')
    s.text(36, 55, 60, at='end', size=15, bold=True)
    s.text(62, 36, t['cap'], at='start', size=16)
    s.text(360, 316, t['prime'], size=15)
    return s


def fences(t, num):
    s = Sheet(700, 392)
    p = s.plane(56, 342, .6, (0, 1000), (0, 440), unit_y=.7, grid=False, numbers=False)
    for j in range(100, 401, 100):
        s.line(*p(0, j), *p(1000, j), PALE, 1)
        s.text(46, p(0, j)[1] + 5, j, at='end', size=14)
        s.text(p(2 * j, 0)[0], 362, f'{2 * j:,}'.replace(',', t['sep']), size=14)
    s.text(p(1000, 0)[0], 362, 1000 if t['sep'] != ',' else '1,000', size=14)
    for f in (lower, upper):
        s.curve([p(x, max(f(x), 0)) for x in range(4, 1001, 6)], ORANGE, 3)
    s.curve([p(x, pi(x)) for x in range(0, 1001, 2)], BLUE, 3)
    s.text(p(560, 0)[0], p(0, 322)[1], t['up'], at='end', size=16, bold=True)
    s.text(p(620, 0)[0], p(0, 148)[1], t['houses'], at='end', size=16, bold=True)
    s.text(p(700, 0)[0], p(0, 42)[1], t['low'], at='start', size=16, bold=True)
    s.text(356, 384, t['stone'] + ' x', size=15)
    return s


def share(t, num):
    s = Sheet(700, 362)
    p = s.plane(56, 306, 60, (0, 10), (0, 70), unit_y=3.6, grid=False, numbers=False)
    for j in range(10, 71, 10):
        s.line(*p(0, j), *p(10, j), PALE, 1)
        s.text(46, p(0, j)[1] + 5, j, at='end', size=14)
    for f in (lower, upper):
        s.curve([p(k / 10, 100 * f(10 ** (2 + k / 10)) / 10 ** (2 + k / 10)) for k in range(101)], ORANGE, 3)
    for k, (x, c) in enumerate(PI.items()):
        s.dot(*p(k, 100 * c / x), BLUE, 6)
        s.text(p(k, 0)[0], 328, '10' + ''.join('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(d)] for d in str(round(log10(x)))), size=16)
    s.text(p(2, 0)[0], p(0, 45)[1], t['up'], at='start', size=16, bold=True)
    s.text(p(.4, 0)[0], p(0, 26)[1], num(25) + ' %', at='start', size=15)
    s.text(p(10, 0)[0], p(0, 14.5)[1], num(100 * PI[10 ** 12] / 10 ** 12, 1) + ' %', size=15, bold=True)
    s.text(p(2, 0)[0], p(0, 2)[1], t['low'], at='end', size=16, bold=True)
    s.text(356, 354, t['share'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((form, halves, weights, porters, fences, share, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
