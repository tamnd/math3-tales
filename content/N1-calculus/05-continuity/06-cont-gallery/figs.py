"""The six pictures of N1 5.6: what the perfect pen draws, and what it cannot draw."""
from fractions import Fraction as F
from math import pi, sin, sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import HALF_ROOT, fractions

GREEN = '#398d76'
TEXT = {
    'en': dict(
        card='rule', ink='ink', time='time t', height='height', glass='through the glass', window='window', far='1/5', calm='tired waves', two='1/t', noon='hours before noon', level='height (cm)',
        road=[('Read the rule', 'one height for each time'), ('Two heights stay apart?', 'then there is no limit'), ('Do two banks meet?', 'then use the squeeze'), ('Are few drops too high?', 'then stop before them')],
        titles=['A machine with a pen and a card in its slot, two empty ink bottles, and a sheet with a dotted line at the top and one at the bottom. Alice and Oliver look at it',
                'Points on a line that rises from 0 and points on the line at height 0. They meet at 0',
                'Points above the fractions between 0 and 1. One half is at one half, the thirds are at one third, below them are more and more points',
                'The same points around 0.7071 with a window of 0.04 and a line at one fifth. No point in the window reaches the line',
                'Left: waves that become lower and faster towards noon. Right: the two branches of one over t',
                'One box above, read the rule. Below it three questions: do two heights stay apart in every window, do two banks meet, are few drops too high']),
    'vi': dict(
        card='quy tắc', ink='mực', time='thời điểm t', height='độ cao', glass='nhìn qua kính', window='khoảng', far='1/5', calm='sóng mệt', two='1/t', noon='số giờ trước trưa', level='mực nước (cm)',
        road=[('Đọc quy tắc', 'mỗi lúc một độ cao'), ('Hai độ cao mãi xa nhau?', 'thì không có giới hạn'), ('Có hai bờ gặp nhau?', 'thì dùng quy tắc kẹp'), ('Ít giọt quá cao?', 'thì dừng trước chúng')],
        titles=['Cỗ máy có cây bút và một tấm thẻ trong khe, hai chai mực cạn, và tờ giấy có một hàng chấm ở trên, một hàng chấm ở dưới. Alice và Oliver đang nhìn',
                'Các điểm trên một đường đi lên từ 0 và các điểm trên đường ở độ cao 0. Chúng gặp nhau tại 0',
                'Các điểm phía trên những phân số từ 0 đến 1. Một phần hai ở độ cao một phần hai, các phần ba ở một phần ba, phía dưới càng lúc càng nhiều điểm',
                'Cũng các điểm ấy quanh 0,7071, có khoảng 0,04 và một vạch ở một phần năm. Trong khoảng không điểm nào chạm tới vạch',
                'Bên trái: những con sóng thấp dần và nhanh dần về phía giữa trưa. Bên phải: hai nhánh của một phần t',
                'Một ô ở trên: đọc quy tắc. Bên dưới là ba câu hỏi: hai độ cao có mãi xa nhau trong mọi khoảng, có hai bờ gặp nhau, có ít giọt quá cao']),
}


def graph(s, x0, y0, w, h, xs, ys, xticks, yticks, num, names=('', '')):
    """A frame with its lower left corner at (x0, y0). It returns the map from a point (x, y) to its place on the sheet. A tick is a number or a pair (number, words)."""
    def p(x, y):
        return x0 + w * float(x - xs[0]) / (xs[1] - xs[0]), y0 - h * float(y - ys[0]) / (ys[1] - ys[0])
    for x in xticks:
        x, word = x if isinstance(x, tuple) else (x, num(x))
        s.line(p(x, ys[0])[0], y0, p(x, ys[0])[0], y0 - h, PALE, 1)
        s.text(p(x, ys[0])[0], y0 + 20, word, size=14)
    for y in yticks:
        y, word = y if isinstance(y, tuple) else (y, num(y))
        s.line(x0, p(xs[0], y)[1], x0 + w, p(xs[0], y)[1], PALE, 1)
        s.text(x0 - 8, p(xs[0], y)[1] + 5, word, at='end', size=14)
    s.line(x0, y0, x0 + w, y0, INK, 1.6)
    s.line(x0, y0, x0, y0 - h, INK, 1.6)
    s.text(x0 + w / 2, y0 + 42, names[0], size=15)
    s.text(x0 - 8, y0 - h - 12, names[1], at='start', size=15)
    return p


def others(n):
    """n times between 0 and 1 that are no fractions: multiples of the root of 2 without their whole part."""
    return sorted(k * sqrt(2) % 1 for k in range(1, n + 1))


def machine(t, num):
    s = Sheet(700, 340)
    s.line(0, 312, 700, 312, INK, 2.5)
    s.rect(170, 60, 300, 170, SAND, INK, 2, r=4)
    s.rect(150, 230, 340, 60, '#8b9bb0', INK, 2, r=8)
    s.line(172, 290, 172, 312, INK, 6)
    s.line(468, 290, 468, 312, INK, 6)
    s.rect(282, 246, 76, 7, INK)
    s.rect(290, 246, 60, 34, '#fff', INK, 1.4)
    s.text(320, 269, t['card'], size=14)
    for x in fractions(20):
        s.dot(186 + 268 * float(x), 90, BLUE, 2.4)
    for x in others(120):
        s.dot(186 + 268 * x, 200, BLUE, 2.4)
    s.text(160, 95, '1', at='end', size=16)
    s.text(160, 205, '0', at='end', size=16)
    s.line(150, 40, 490, 40, GREY, 6)
    s.line(436, 40, 436, 66, GREY, 6)
    s.poly([(428, 66), (444, 66), (436, 90)], INK, None)
    s.add(kit.person('alice', 74, 310, 1.0), kit.person('oliver', 624, 310, 1.05, -1))
    for x, lean in ((536, 0), (566, 1)):
        if lean:
            s.rect(x - 10, 290, 38, 21, '#fff', INK, 1.8, r=5)
            s.rect(x + 28, 295, 9, 11, '#fff', INK, 1.8)
        else:
            s.rect(x - 30, 273, 36, 38, '#fff', INK, 1.8, r=5)
            s.rect(x - 17, 263, 10, 11, '#fff', INK, 1.8)
            s.text(x - 12, 298, t['ink'], size=11)
    return s


def leaning(t, num):
    s = Sheet(700, 310)
    p = graph(s, 90, 250, 560, 200, (-.02, 1.02), (-.06, 1.06), (0, .5, 1), (0, .5, 1), num, (t['time'], t['height']))
    for x in fractions(24):
        s.dot(*p(x, x), BLUE, 2.8)
    for x in others(170):
        s.dot(*p(x, 0), BLUE, 2.8)
    s.dot(*p(0, 0), ORANGE, 7)
    return s


def shower(t, num):
    s = Sheet(700, 380)
    names = [(F(1, q), f'1/{q}') for q in (2, 3, 4, 5)]
    p = graph(s, 80, 320, 580, 270, (-.02, 1.02), (-.02, 1.04), [0, (F(1, 3), '1/3'), (F(1, 2), '1/2'), (F(2, 3), '2/3'), 1], [0, *names, 1], num, (t['time'], t['height']))
    for x in fractions(60):
        q = x.denominator
        s.dot(*p(x, F(1, q)), BLUE, 5.5 if q < 6 else 3.4 if q < 12 else 2.2)
    return s


def bet(t, num):
    s = Sheet(700, 360)
    p = graph(s, 80, 300, 580, 240, (.55, .86), (-.01, .36), [(F(3, 5), '3/5'), (F(2, 3), '2/3'), (HALF_ROOT, num(.7071, 4)), (F(3, 4), '3/4'), (F(4, 5), '4/5')], [0, (F(1, 5), '1/5'), (F(1, 4), '1/4'), (F(1, 3), '1/3')], num, (t['time'], t['height']))
    a, b = p(HALF_ROOT - .04, 0)[0], p(HALF_ROOT + .04, 0)[0]
    s.rect(a, 60, b - a, 240, BLUE, opacity=.16)
    s.rect(80, p(0, F(1, 5))[1], 580, 300 - p(0, F(1, 5))[1], ORANGE, opacity=.16)
    s.text((a + b) / 2, 50, t['window'], size=15)
    for x in fractions(60):
        q = x.denominator
        if .55 < x < .86 and q > 2:
            s.dot(*p(x, F(1, q)), INK if q <= 5 else BLUE, 6 if q < 6 else 3.6 if q < 12 else 2.4)
    s.dot(*p(HALF_ROOT, 0), ORANGE, 6.5)
    return s


def two(t, num):
    s = Sheet(700, 320)
    p = graph(s, 66, 250, 290, 190, (-1, .06), (229, 251), [(-1, '1'), (-.5, num(.5)), (0, '0')], (230, 240, 250), num, (t['noon'], t['level']))
    s.line(*p(-1, 250), *p(0, 240), ORANGE, 1.6)
    s.line(*p(-1, 230), *p(0, 240), ORANGE, 1.6)
    s.curve([p(-1 / u, 240 + 10 / u * sin(pi * u)) for u in (1 + k / 20 for k in range(20 * 40))], BLUE, 2)
    s.dot(*p(0, 240), INK, 6)
    s.text(211, 32, t['calm'], bold=True)
    q = graph(s, 420, 250, 250, 190, (-3, 3), (-4, 4), (-2, 0, 2), (-3, 0, 3), num, ('t', ''))
    s.line(*q(0, -4), *q(0, 4), GREY, 1.4, '5 4')
    s.line(*q(-3, 0), *q(3, 0), GREY, 1.2)
    for sign in (-1, 1):
        s.curve([q(sign * (.25 * 12 ** (k / 50)), sign / (.25 * 12 ** (k / 50))) for k in range(51)], BLUE, 3)
    s.text(545, 32, t['two'], bold=True)
    return s


def road(t, num):
    """One box above, and an arrow from it to each of the three questions."""
    s = Sheet(700, 215)
    for i, (title, line) in enumerate(t['road']):
        x, y, w = (238, 12, 224) if i == 0 else (6 + (i - 1) * 232, 134, 224)
        s.rect(x, y, w, 68, SAND, INK, r=9)
        s.text(x + w / 2, y + 29, title, bold=True)
        s.text(x + w / 2, y + 51, line, size=14)
        if i:
            s.arrow(350 + (i - 2) * 50, 84, x + w / 2, 130, INK, 2)
    return s


def draw(lang, t, num):
    pictures = (machine, leaning, shower, bet, two, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
