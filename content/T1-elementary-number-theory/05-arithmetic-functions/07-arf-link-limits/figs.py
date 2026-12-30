"""The six pictures of T1 5.7: eight days of tea, how often which number of visitors came, Euler's constant in one square, the fence, the orchard, the road."""
from math import gcd, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import DAYS, UP_TO, VISITORS, fence

GREEN = '#2f8462'
PURPLE = '#7b3fa0'
TEXT = {
    'en': dict(
        day='day', mean='average so far: 8.7', guests='visitors on one day', days='days', left='3518 days: fewer than the average', error='error', x='day x', plus='+√x', minus='−√x',
        steps='steps and curve', square='all in one square', gamma='together 0.577…', col='column a', row='row b', seen='can be seen', hidden='hidden',
        road=[('Nine cups', 'two visitors, then sixty'), ('Average order', 'a sentence about many'), ('The limit', 'any tolerance, some day'), ("Euler's constant", 'fins in one square'), ('The fence', 'an error like √x'), ('The orchard', '6/π², about 61 per cent')],
        titles=['Bars for the visitors on the days 5035 to 5042, with the average', 'Bars that show on how many of the first 5040 days there were 1, 2, 3 and more visitors', 'The pieces between the steps and the curve, and the same pieces in one square',
                'The error of the formula up to day 1000 between two curves', 'An orchard of ten by ten trees seen from the corner', 'The steps of the tale']),
    'vi': dict(
        day='ngày', mean='trung bình đến lúc ấy: 8,7', guests='số khách trong một ngày', days='số ngày', left='3518 ngày: dưới trung bình', error='sai số', x='ngày x', plus='+√x', minus='−√x',
        steps='bậc thang và đường cong', square='tất cả trong một hình vuông', gamma='cộng lại 0,577…', col='cột a', row='hàng b', seen='nhìn thấy', hidden='bị che',
        road=[('Chín cái chén', 'hai khách, rồi sáu mươi'), ('Cấp trung bình', 'câu nói về nhiều ngày'), ('Giới hạn', 'mức nào cũng có ngày đáp'), ('Hằng số Euler', 'vây cá trong hình vuông'), ('Hàng rào', 'sai số cỡ √x'), ('Vườn cây', '6/π², khoảng 61 phần trăm')],
        titles=['Các cột ghi số khách từ ngày 5035 đến ngày 5042, cùng số trung bình', 'Các cột cho biết trong 5040 ngày đầu có bao nhiêu ngày với 1, 2, 3 và nhiều khách hơn', 'Các mẩu giữa bậc thang và đường cong, rồi vẫn các mẩu ấy trong một hình vuông',
                'Sai số của công thức đến ngày 1000 nằm giữa hai đường cong', 'Vườn cây mười nhân mười nhìn từ góc vườn', 'Các chặng của câu chuyện']),
}


def cup(s, x, y, full):
    s.path(f'M{x - 11} {y}h22c0 12 -5 16 -11 16s-11 -4 -11 -16z', PURPLE if full else '#fff', INK, 1.4)
    s.path(f'M{x + 10} {y + 3}q8 0 5 6t-8 3', stroke=INK, width=1.4)


def tea(t, num):
    s = Sheet(700, 346)
    y0, h, w = 300, 4.3, 68
    s.line(60, y0, 660, y0, INK, 1.5)
    for i, d in enumerate(DAYS):
        x = 100 + w * i
        colour = ORANGE if d in (5039, 5040) else '#cbb8dc'
        s.rect(x - 20, y0 - VISITORS[d] * h, 40, VISITORS[d] * h, colour, INK, 1)
        s.text(x, y0 - max(VISITORS[d], 8.7) * h - 8, VISITORS[d], bold=True)
        s.text(x, y0 + 20, d, GREY, size=14)
    s.text(360, y0 + 42, t['day'], size=15, bold=True)
    y = y0 - 8.7 * h
    s.line(60, y, 660, y, INK, 2, '7 5')
    s.text(64, y - 34, t['mean'], at='start', size=15, bold=True)
    for i in range(9):
        cup(s, 84 + 32 * i, 60, i < 2)
    return s


def often(t, num):
    s = Sheet(700, 316)
    x0, y0, w, h = 70, 252, 22, .145
    for k in range(0, 1401, 200):
        s.line(x0, y0 - k * h, x0 + 27 * w, y0 - k * h, '#e6e1d5', 1)
        s.text(x0 - 8, y0 - k * h + 5, k, GREY, 'end', 14)
    for v in range(1, 27):
        n = UP_TO.count(v) if v < 26 else sum(u > 25 for u in UP_TO)
        if n:
            s.rect(x0 + (v - .85) * w, y0 - n * h, .7 * w + 4, n * h, BLUE if v < 8.7 else ORANGE)
        s.text(x0 + (v - .5) * w + (5 if v == 26 else 0), y0 + 18, v if v < 26 else '26+', GREY, size=14)
    x = x0 + 8.2 * w
    s.line(x, y0, x, 20, INK, 2, '7 5')
    s.text(x + 10, 34, num(8.7), at='start', bold=True)
    s.text(x + 60, 34, t['left'], '#1f4f8f', 'start', 15, True)
    s.text(x0 + 13 * w, y0 + 44, t['guests'], size=15, bold=True)
    s.text(16, 24, t['days'], size=15, bold=True, at='start')
    return s


def fin(s, x, y0, w, h, n, colour):
    """The piece between the step of height 1/n and the curve, from n to n + 1, with its left end at x."""
    points = [(x + w * i / 16, y0 - h / (n + i / 16)) for i in range(17)]
    s.poly([(x, y0 - h / n), (x + w, y0 - h / n), *reversed(points)], colour, INK, .9, opacity=.75)


def fins(t, num):
    s = Sheet(700, 290)
    colours = (BLUE, ORANGE, GREEN, PURPLE, '#6b6b6b', BLUE, ORANGE, GREEN, PURPLE, '#6b6b6b')
    x0, y0, w, h = 24, 236, 52, 196
    s.line(x0, y0, x0 + 7.3 * w, y0, INK, 1.5)
    for n in range(1, 7):
        x = x0 + n * w
        s.rect(x, y0 - h / n, w, h / n, PALE, GREY, .8)
        fin(s, x, y0, w, h, n, colours[n - 1])
        s.text(x, y0 + 19, n, GREY, size=14)
    s.curve([(x0 + k / 20 * w, y0 - h * 20 / k) for k in range(19, 147)], INK, 2.6)
    s.text(x0 + 4 * w, y0 + 46, t['steps'], bold=True, size=15)
    s.rect(474, y0 - h, h, h, '#fff', INK, 2)
    for n in range(1, 11):
        fin(s, 474, y0, h, h, n, colours[n - 1])
    s.arrow(400, 120, 452, 120, GREY, 3)
    s.text(474 + h / 2, y0 + 24, t['square'], bold=True, size=15)
    s.text(474 + h / 2, y0 + 46, t['gamma'], size=15)
    return s


def rails(t, num):
    s = Sheet(700, 310)
    x0, y0, w, h = 60, 150, .6, 3.6
    for v in (-30, -20, -10, 0, 10, 20, 30):
        s.line(x0, y0 - v * h, x0 + 600, y0 - v * h, '#e6e1d5' if v else GREY, 1)
        s.text(x0 - 8, y0 - v * h + 5, str(v).replace('-', '−'), GREY, 'end', 14)
    s.curve([(round(x0 + x * w, 1), round(y0 - f * h, 1)) for x, f in enumerate(ERROR) if x], BLUE, 1)
    for sign in (1, -1):
        s.curve([(x0 + x * w, y0 - sign * sqrt(x) * h) for x in (*range(0, 20), *range(20, 1001, 20))], ORANGE, 3)
    for x in range(0, 1001, 200):
        s.text(x0 + x * w, y0 + 32 * h + 20, x or 1, GREY, size=14)
    s.text(x0 + 300, 304, t['x'], size=15, bold=True)
    s.text(x0 + 240, y0 - 23.6 * h, t['plus'], '#a85a00', size=16, bold=True)
    s.text(x0 + 240, y0 + 26.6 * h, t['minus'], '#a85a00', size=16, bold=True)
    s.text(16, 22, t['error'], size=15, bold=True, at='start')
    return s


def tree(s, x, y, seen):
    s.line(x, y, x, y + 9, '#7a4a2b' if seen else '#bdbdbd', 3)
    s.dot(x, y - 3, GREEN if seen else '#cfcfcf', 9 if seen else 6.5)


def orchard(t, num):
    s = Sheet(700, 388)
    x0, y0, a = 150, 340, 32
    s.line(x0, y0, x0 + 10.2 * a, y0 - 6.8 * a, ORANGE, 2.5)
    s.line(x0, y0, x0 + 10.4 * a, y0, GREY, 1.2)
    s.line(x0, y0, x0, y0 - 10.4 * a, GREY, 1.2)
    for a1 in range(1, 11):
        s.text(x0 + a1 * a, y0 + 20, a1, GREY, size=14)
        s.text(x0 - 12, y0 - a1 * a + 5, a1, GREY, 'end', 14)
        for b in range(1, 11):
            tree(s, x0 + a1 * a, y0 - b * a, gcd(a1, b) == 1)
    s.add(kit.person('alice', x0 - 62, y0 + 34, .62, 1, 40))
    s.text(x0 + 5.5 * a, y0 + 38, t['col'], bold=True, size=15)
    s.text(x0 - 36, y0 - 5.5 * a, t['row'], bold=True, size=15, at='end')
    tree(s, 540, 130, True)
    s.text(560, 133, f"{t['seen']}: 63", at='start', size=15)
    tree(s, 540, 172, False)
    s.text(560, 175, f"{t['hidden']}: 37", at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((tea, often, fins, rails, orchard, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


ERROR = fence(1000)
both(draw, TEXT)
