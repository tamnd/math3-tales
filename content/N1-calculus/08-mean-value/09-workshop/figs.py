import os
import sys
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import MEAN, box, fines, height, ride

GLASS, WATER = '#dbe8ee', '#8fb7d3'

TEXT = {
    'en': dict(
        km='km', minutes='minutes', even='even ride, 18 km/h', last='last touch', ruler='the ruler', cups='cups', cm='cm', widest='widest place', bend='inflection point',
        volume='cm³', side='x (cm)', root='√x', copies=['height', 'and slope', 'and bend'], point='one point',
        titles=['A smooth line from 0 to 9 kilometres in thirty minutes, with one place where it is as steep as the dashed line from corner to corner',
                'A ruler is pushed upwards from the line between the corners until it touches the curve for the last time',
                'A round flask with nine marks, close together in the middle, and the curve of the heights over the number of cups',
                'The curve of the volume of the box, level near 4 centimetres and steep near 2',
                'The curve of the root of x and three copies made at 1: a level line, a slanted line and a bent curve']),
    'vi': dict(
        km='km', minutes='phút', even='đi đều, 18 km/h', last='lần chạm cuối', ruler='cái thước', cups='số cốc', cm='cm', widest='chỗ rộng nhất', bend='điểm uốn',
        volume='cm³', side='x (cm)', root='√x', copies=['độ cao', 'thêm độ dốc', 'thêm cách cong'], point='một điểm',
        titles=['Một đường liền, không gãy góc, từ 0 đến 9 kilômét trong ba mươi phút, có một chỗ dốc đúng bằng đường đứt nét nối hai góc',
                'Cái thước được đẩy lên khỏi đường nối hai góc cho đến khi chạm đường cong lần cuối',
                'Cái bình tròn có chín vạch, ở giữa vạch sát nhau, và đường cong của mực nước theo số cốc',
                'Đường cong thể tích của cái hộp, nằm ngang ở gần 4 xentimét và dốc ở gần 2',
                'Đường cong căn bậc hai của x và ba bản chép làm tại 1: một đường ngang, một đường nghiêng và một đường cong']),
}


def frame(s, p, xs, ys, b, d, num, names):
    x0, y0 = p(0, 0)
    s.arrow(x0, y0, p(b, 0)[0], y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, p(0, d)[1], GREY, 1.5, head=8)
    for x in xs:
        s.line(p(x, 0)[0], y0, p(x, 0)[0], y0 + 5, GREY, 1.5)
        s.text(p(x, 0)[0], y0 + 21, num(x), GREY, size=14)
    for y in ys:
        s.line(x0 - 5, p(0, y)[1], x0, p(0, y)[1], GREY, 1.5)
        s.text(x0 - 10, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
    s.text(p(b, 0)[0], y0 + 42, names[0], at='end', size=15)
    s.text(x0 + 10, p(0, d)[1] + 6, names[1], at='start', size=15)


def still(t, num):
    s = Sheet(640, 360)
    p = Plane(74, 300, 17, 27)
    frame(s, p, (0, 10, 20, 30), (0, 3, 6, 9), 32, 10.2, num, (t['minutes'], t['km']))
    place = ride(4, 8)[0]
    s.line(*p(0, 0), *p(30, 9), GREY, 2.5, '9 7')
    s.curve([p(k / 4, place(k / 4)) for k in range(121)], BLUE, 4)
    at, = fines(4, 8)
    y = place(at)
    s.line(*p(at - 3.6, y - 3.6 * MEAN), *p(at + 3.6, y + 3.6 * MEAN), ORANGE, 3.5)
    s.dot(*p(at, y), ORANGE, 7)
    for x, h in ((0, 0), (10, 4), (20, 8), (30, 9)):
        s.dot(*p(x, h), INK, 6)
    s.text(p(17, 0)[0], p(0, 3.4)[1], t['even'], GREY, at='start')
    s.text(p(at - 1, 0)[0], p(0, 9.1)[1], num(18) + ' km/h', ORANGE, at='end', bold=True)
    return s


def push(t, num):
    s = Sheet(700, 350)
    p = Plane(120, 300, 15.5, 28)
    place = ride(4, 8)[0]
    at, = fines(4, 8)
    lift = place(at) - MEAN * at
    for k, dash in ((0, ''), (.5, '4 6'), (1, '')):
        s.line(*p(-1, lift * k - MEAN), *p(30.6 - 3 * k, lift * k + (30.6 - 3 * k) * MEAN), ORANGE if k == 1 else GREY, 3 if k != .5 else 2, dash)
    s.curve([p(k / 4, place(k / 4)) for k in range(121)], BLUE, 4)
    s.arrow(*p(3.4, 3.4 * MEAN + .15), *p(3.4, 3.4 * MEAN + lift - .12), INK, 2.5)
    s.dot(*p(at, place(at)), ORANGE, 8)
    s.dot(*p(0, 0), INK, 6)
    s.dot(*p(30, 9), INK, 6)
    s.text(p(at, 0)[0] - 14, p(0, place(at))[1] - 16, t['last'], ORANGE, at='end', bold=True)
    s.text(p(19, 0)[0], p(0, 4.3)[1], t['ruler'], GREY, at='start', bold=True)
    return s


def flask(t, num):
    s = Sheet(700, 360)
    k, x0, y0 = 20, 146, 300
    r = 6 * k
    s.add(f'<circle cx="{x0}" cy="{y0 - r}" r="{r}" fill="{WATER}" opacity=".55"/>')
    s.path(f'M{x0 - 20} {y0 - 2 * r - 26}V{y0 - 2 * r + 2}M{x0 + 20} {y0 - 2 * r - 26}V{y0 - 2 * r + 2}', stroke=INK, width=2.5)
    s.add(f'<circle cx="{x0}" cy="{y0 - r}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    s.line(x0 - 18.5, y0 - 2 * r + .6, x0 + 18.5, y0 - 2 * r + .6, '#fff', 4)
    q = Plane(450, 300, 22, 20)
    levels = [height(100 * n) for n in range(10)]
    for h in levels[1:]:
        half = sqrt(max(36 - (h - 6) ** 2, 0)) * k
        s.line(x0 - half, y0 - h * k, x0 + half, y0 - h * k, BLUE, 2)
    for n, h in enumerate(levels[1:], 1):
        s.text(x0, y0 - h * k + 13, str(n), size=13)
    s.line(x0 + r + 4, y0 - r, x0 + r + 20, y0 - r, ORANGE, 2.5)
    s.text(x0 + r + 26, y0 - r + 5, t['widest'], ORANGE, at='start', bold=True, size=15)
    frame(s, q, (0, 3, 6, 9), (0, 3, 6, 9, 12), 10.2, 13.4, num, (t['cups'], t['cm']))
    s.curve([q(w / 100, height(w)) for w in range(0, 901, 10)], BLUE, 4)
    for n, h in enumerate(levels):
        s.dot(*q(n, h), INK, 5)
    middle = 904.7786842 / 200
    s.dot(*q(middle, 6), ORANGE, 8)
    s.text(q(middle, 0)[0] + 14, q(0, 4.7)[1], t['bend'], ORANGE, at='start', bold=True)
    return s


def popcorn(t, num):
    s = Sheet(700, 370)
    p = Plane(100, 310, 52, .225)
    frame(s, p, (0, 2, 4, 6, 8, 10), (0, 500, 1000), 10.5, 1250, num, (t['side'], t['volume']))
    s.curve([p(k / 20, box(k / 20)) for k in range(0, 211)], BLUE, 4)
    for a, b in ((2, 2.5), (4, 4.5)):
        s.line(*p(a, 0), *p(a, box(a)), GREY, 1.4, '3 5')
        s.line(*p(b, 0), *p(b, box(b)), GREY, 1.4, '3 5')
        s.line(*p(a, box(a)), *p(b, box(a)), INK, 1.6)
        s.line(*p(b, box(a)), *p(b, box(b)), ORANGE, 4)
        s.dot(*p(a, box(a)), ORANGE, 6)
        s.dot(*p(b, box(b)), ORANGE, 6)
    s.text(p(2.2, 0)[0] - 12, p(0, 1000)[1], num(114, sign=True), at='end', bold=True)
    s.text(p(4.25, 0)[0], p(0, 1180)[1], num(-10.6), bold=True)
    return s


def copies(t, num):
    s = Sheet(700, 350)
    p = Plane(90, 300, 132, 125)
    frame(s, p, (0, 1, 2, 3, 4), (0, 1, 2), 4.35, 2.15, num, ('x', ''))
    s.line(*p(0, 1), *p(4, 1), GREY, 2.4, '3 6')
    s.line(*p(0, .5), *p(3.1, 2.05), ORANGE, 2.6, '10 6')
    s.curve([p(k / 40, 1 + (k / 40 - 1) / 2 - (k / 40 - 1) ** 2 / 8) for k in range(0, 161)], INK, 2.6)
    s.curve([p((k / 100) ** 2, k / 100) for k in range(0, 201)], BLUE, 4.2)
    s.dot(*p(1, 1), INK, 8)
    s.text(p(1, 0)[0], p(0, 1)[1] + 32, t['point'], bold=True)
    s.text(p(4, 0)[0] + 8, p(0, 2)[1] + 5, t['root'], BLUE, at='start', bold=True)
    s.text(p(4, 0)[0], p(0, 1)[1] + 24, t['copies'][0], GREY, at='end', bold=True)
    s.text(p(2.75, 0)[0], p(0, 2.03)[1], t['copies'][1], ORANGE, at='end', bold=True)
    s.text(p(4, 0)[0] - 4, p(0, 1.22)[1], t['copies'][2], INK, at='end', bold=True)
    return s


PICTURES = [still, push, flask, popcorn, copies]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
