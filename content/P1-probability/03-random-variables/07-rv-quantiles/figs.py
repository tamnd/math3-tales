"""The eight pictures of P1 3.7, drawn from the curve of the lamp ship, read backwards."""
from math import cos, pi, sin
from random import Random

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import SHIPS, STAIR, F, back, clock, mail

GREEN, GOLD = '#7f9a4a', '#f5cf5b'
TEXT = {
    'en': dict(
        wheel='wheel', time='arrival', true='the true curve', made='200 ships from the wheel', upto='the ship is in by {}?', yes='yes', no='no', people='passengers', kettle='kettle', soup='soup', supper='supper', h='.',
        mail='60 mail boats', lamp='60 lamp ships', height='height of the curve at the arrival',
        road=[('Wheel', 'a fair number u'), ('To the right', 'at the height u'), ('First meeting', 'also at a jump'), ('Down', 'the arrival'), ('Same curve', 'two questions agree'), ('Quantiles', 'median: height 1/2')],
        titles=["The curve of the lamp ship. From the height 0.7 a line goes right to the curve and down to 5.58, from 0.1 one goes to the jump at 4.10", 'The way back: level at 4.10 from 0 to 1/4, then a straight climb to 7.10',
                'The true curve and a staircase of 200 steps that stays close to it', 'Two wheels with the needle at 0.7. For 5.10 the orange piece ends at 0.5, for 6.10 at 0.75',
                'The staircase of the noon ferry and a wheel with pieces of 1/8, 3/8, 3/8 and 1/8', 'The curve of the lamp ship with three heights: 1/2 gives 5.10, 3/4 gives 6.10, 0.9 gives 6.46',
                'Two rows of dots from 0 to 1. The upper one is spread, the lower one has a pile at 1/4 and nothing to the left of it', 'Six steps: wheel, to the right, first meeting, down, same curve, quantiles']),
    'vi': dict(
        wheel='bánh lái', time='giờ vào bến', true='đường cong thật', made='200 tàu từ bánh lái', upto='tàu vào không muộn hơn {}?', yes='có', no='không', people='số khách', kettle='ấm nước', soup='nồi súp', supper='bữa tối', h='h',
        mail='60 chuyến tàu thư', lamp='60 chuyến tàu dầu đèn', height='độ cao của đường cong tại giờ vào bến',
        road=[('Bánh lái', 'số ngẫu nhiên đều u'), ('Sang phải', 'ở độ cao u'), ('Lần đầu gặp', 'kể cả ở bước nhảy'), ('Đi xuống', 'giờ vào bến'), ('Cùng đường cong', 'hai câu hỏi khớp nhau'), ('Phân vị', 'trung vị: độ cao 1/2')],
        titles=['Đường cong của tàu dầu đèn. Từ độ cao 0,7 một đường đi sang phải đến đường cong rồi xuống 5 giờ 58, từ 0,1 một đường đi đến bước nhảy tại 4 giờ 10', 'Đường về: nằm ngang ở 4 giờ 10 từ 0 đến 1/4, rồi đi thẳng lên 7 giờ 10',
                'Đường cong thật và một cầu thang 200 bậc luôn ở sát bên', 'Hai bánh lái có kim ở 0,7. Với 5 giờ 10, cung cam hết ở 0,5; với 6 giờ 10, hết ở 0,75',
                'Cầu thang của chuyến đò trưa và một bánh lái có bốn cung 1/8, 3/8, 3/8 và 1/8', 'Đường cong của tàu dầu đèn với ba độ cao: 1/2 cho 5 giờ 10, 3/4 cho 6 giờ 10, 0,9 cho 6 giờ 46',
                'Hai hàng chấm từ 0 đến 1. Hàng trên rải khắp nơi, hàng dưới có một đống ở 1/4 và không có gì bên trái', 'Sáu bước: bánh lái, sang phải, lần đầu gặp, đi xuống, cùng đường cong, phân vị']),
}


def when(t, hours):
    """The time on the clock, 4.10 in English and 4h10 in Vietnamese."""
    return clock(hours).replace('.', t['h'])


def axes(s, t, x0, y0, u, v, last=3.75, skip=()):
    p = Plane(x0, y0, u, v)
    for h, words in ((.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1')):
        s.line(*p(-.7, h), *p(3.4, h), PALE, 1)
        if h not in skip:
            s.text(p(-.7, h)[0] - 10, p(0, h)[1] + 5, words, at='end', size=15)
    s.arrow(*p(-.7, 0), *p(last, 0), GREY, 1.5, head=8)
    s.arrow(*p(-.7, 0), *p(-.7, 1.14), GREY, 1.5, head=8)
    s.text(p(-.7, 0)[0] - 10, y0 + 5, '0', at='end', size=15)
    for k in range(4):
        s.line(*p(k, 0), p(k, 0)[0], y0 + 6, GREY, 1.5)
        s.text(p(k, 0)[0], y0 + 26, when(t, k), size=16)
    return p


def lamp_ship(s, p, end=3.5):
    s.curve([p(-.7, 0), p(0, 0)], BLUE, 3.5)
    s.curve([p(0, .25), p(3, 1), p(end, 1)], BLUE, 3.5)
    x, y = p(0, 0)
    s.add(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="{BLUE}" stroke-width="2.5"/>')
    s.dot(*p(0, .25), BLUE, 7)


def rim(x, y, r, a, b):
    """The points of the rim from a to b. 0 is on top, and the numbers run with the clock."""
    n = max(2, int(60 * (b - a)))
    return [(x + r * sin(2 * pi * (a + (b - a) * i / n)), y - r * cos(2 * pi * (a + (b - a) * i / n))) for i in range(n + 1)]


def ship_wheel(s, x, y, r, pieces, needle=None):
    """An old ship's wheel. pieces are (from, to, colour) on the rim."""
    for k in range(8):
        (a, b), = rim(x, y, 1, k / 8 + 1 / 16, k / 8 + 1 / 16)[:1]
        dx, dy = a - x, b - y
        s.line(x + dx * 12, y + dy * 12, x + dx * (r - 12), y + dy * (r - 12), '#8a6236', 6)
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="25"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{SAND}" stroke-width="22"/>')
    for a, b, colour in pieces:
        s.curve(rim(x, y, r, a, b), colour, 21)
    s.dot(x, y, '#8a6236', 14)
    if needle is not None:
        (a, b) = rim(x, y, r + 14, needle, needle)[0]
        (c, d) = rim(x, y, r + 46, needle, needle)[0]
        s.arrow(c, d, a, b, INK, 3, head=11)


def right_down(t, num):
    s = Sheet(700, 372)
    p = axes(s, t, 210, 320, 125, 240)
    lamp_ship(s, p)
    for u, colour, w in ((.7, ORANGE, 3), (.1, GREEN, 3)):
        x = back(u)
        s.line(*p(-.7, u), *p(x, u), colour, w)
        s.arrow(*p(x, u), p(x, 0)[0], 316, colour, w, head=10)
        s.rect(p(-.7, u)[0] - 80, p(0, u)[1] - 14, 36, 26, colour, opacity=.35, r=5)
        s.text(p(-.7, u)[0] - 62, p(0, u)[1] + 5, num(u, 1), bold=True, size=16)
    s.text(p(1.8, 0)[0] + 8, 304, when(t, 1.8), at='start', bold=True)
    s.text(60, 26, t['wheel'], at='start', size=15)
    s.text(676, 366, t['time'], at='end', size=15)
    return s


def way_back(t, num):
    s = Sheet(700, 360)
    p = Plane(130, 300, 480, 78)
    for k in range(4):
        s.line(*p(0, k), *p(1, k), PALE, 1)
        s.text(118, p(0, k)[1] + 5, when(t, k), at='end', size=16)
    s.arrow(130, 316, 660, 316, GREY, 1.5, head=8)
    s.arrow(130, 316, 130, 24, GREY, 1.5, head=8)
    for h, w in ((0, '0'), (.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1')):
        s.line(p(h, 0)[0], 316, p(h, 0)[0], 322, GREY, 1.5)
        if h != .75:
            s.text(p(h, 0)[0], 341, w, size=16)
    s.curve([p(0, 0), p(.25, 0), p(1, 3)], BLUE, 3.5)
    s.line(p(.7, 0)[0], 316, *p(.7, 1.8), ORANGE, 2.5)
    s.arrow(*p(.7, 1.8), 134, p(0, 1.8)[1], ORANGE, 2.5, head=10)
    s.dot(*p(.7, 1.8), ORANGE, 6)
    s.text(p(.7, 0)[0], 341, num(.7, 1), size=16, bold=True)
    s.text(144, p(0, 1.8)[1] - 9, when(t, 1.8), at='start', size=16, bold=True)
    s.text(144, 34, t['time'], at='start', size=15)
    s.text(676, 306, t['wheel'], at='end', size=15)
    return s


def rehearsal(t, num):
    s = Sheet(700, 372)
    p = axes(s, t, 150, 320, 145, 250, 3.7)
    xs, pts = sorted(SHIPS), [p(-.7, 0), p(0, 0)]
    dots = sum(x == 0 for x in xs)
    pts.append(p(0, dots / 200))
    for i, x in enumerate(xs[dots:], dots):
        pts += [p(x, i / 200), p(x, (i + 1) / 200)]
    lamp_ship(s, p)
    s.curve(pts + [p(3.5, 1)], ORANGE, 2)
    s.line(380, 277, 404, 277, BLUE, 3.5)
    s.text(412, 282, t['true'], at='start', size=16)
    s.line(380, 301, 404, 301, ORANGE, 2.5)
    s.text(412, 306, t['made'], at='start', size=16)
    s.text(676, 366, t['time'], at='end', size=15)
    return s


def two_wheels(t, num):
    s = Sheet(700, 370)
    for x, hour, answer in ((190, 1, t['no']), (510, 2, t['yes'])):
        h = float(F(hour))
        ship_wheel(s, x, 172, 96, [(0, h, ORANGE)], .7)
        for u, w in ((0, '0'), (h, num(h, 2 if h > .6 else 1))):
            a, b = rim(x, 172, 72, u, u)[0]
            s.text(a - (0 if u != .75 else -8), b + (12 if u == 0 else 5 if u == .75 else 0), w, size=16, bold=True)
        a, b = rim(x, 172, 158, .7, .7)[0]
        s.text(a, b + 14, num(.7, 1), size=17, bold=True)
        s.text(x, 322, t['upto'].format(when(t, hour)), size=17)
        s.text(x, 350, answer, size=18, bold=True)
    return s


def queue(t, num):
    s = Sheet(700, 340)
    p, colours, edges = Plane(80, 280, 66, 230), (GOLD, BLUE, ORANGE, GREEN), [0] + [float(h) for h in STAIR]
    s.arrow(50, 280, 356, 280, GREY, 1.5, head=8)
    s.line(80, 280, 80, 36, GREY, 1.5)
    for k in range(4):
        s.line(*p(k, edges[k]), *p(k, edges[k + 1]), colours[k], 9)
        s.line(*p(k, edges[k + 1]), *p(k + 1 if k < 3 else 3.9, edges[k + 1]), INK, 3)
        s.dot(*p(k, edges[k + 1]), INK, 5)
        s.text(p(k, 0)[0], 304, k, size=16)
        s.text(66, p(0, edges[k + 1])[1] + 5, ('1/8', '4/8', '7/8', '1')[k], at='end', size=15)
    s.text(p(3.9, 0)[0], 330, t['people'], at='end', size=15)
    x, y = 520, 164
    ship_wheel(s, x, y, 104, [(edges[k], edges[k + 1], colours[k]) for k in range(4)])
    for k in range(4):
        a, b = rim(x, y, 104, edges[k], edges[k])[0]
        c, d = rim(x, y, 104, (edges[k] + edges[k + 1]) / 2, (edges[k] + edges[k + 1]) / 2)[0]
        e, g = rim(x, y, 1, edges[k], edges[k])[0]
        s.line(x + (e - x) * 92, y + (g - y) * 92, x + (e - x) * 116, y + (g - y) * 116, INK, 2.5)
        s.dot(c, d, '#fff', 10)
        s.text(c, d + 5.5, k, size=16, bold=True)
        m, n = rim(x, y, 134, edges[k], edges[k])[0]
        s.text(m, n + 6, ('0', '1/8', '4/8', '7/8')[k], size=16)
    return s


def quantiles(t, num):
    s = Sheet(700, 372)
    p = axes(s, t, 210, 320, 125, 240, skip=(.5, .75))
    lamp_ship(s, p)
    for u, w, name in ((.5, '1/2', t['kettle']), (.75, '3/4', t['supper']), (.9, num(.9, 1), t['soup'])):
        x = back(u)
        s.line(*p(-.7, u), *p(x, u), ORANGE, 2.5)
        s.arrow(*p(x, u), p(x, 0)[0], 316, ORANGE, 2.5, head=10)
        s.dot(*p(x, u), ORANGE, 5)
        s.text(p(-.7, u)[0] - 10, p(0, u)[1] + 5, w, at='end', size=16, bold=True)
        s.text(p(x, 0)[0] + 9, 250, name, at='start', size=16, bold=True)
    s.text(p(2.6, 0)[0] + 9, 306, when(t, 2.6), at='start', size=16, bold=True)
    s.text(676, 366, t['time'], at='end', size=15)
    return s


def heights(t, num):
    s, r = Sheet(700, 384), Random(77)
    low, high = [], []
    while len(high) < 60:
        x, y = r.uniform(-.5, .5), r.uniform(0, 1.5)
        if y <= mail['f'](x):
            high.append(float(mail['F'](x)))
    low = [float(F(back(r.random()))) for _ in range(60)]
    for y0, hs, colour, words in ((110, high, BLUE, t['mail']), (324, low, ORANGE, t['lamp'])):
        s.line(60, y0, 640, y0, GREY, 1.5)
        piles = {}
        for h in hs:
            if h == .25:
                k = piles[h] = piles.get(h, 0) + 1
                s.dot(60 + 580 * h, y0 - 7 - (k - 1) * 9, colour, 4.5)
                continue
            b = int(h * 58)
            k = piles[b] = piles.get(b, 0) + 1
            s.dot(60 + (b + .5) * 10, y0 - 7 - (k - 1) * 10, colour, 4.5)
        for h, w in ((0, '0'), (.25, '1/4'), (.5, '1/2'), (.75, '3/4'), (1, '1')):
            s.line(60 + 580 * h, y0, 60 + 580 * h, y0 + 6, GREY, 1.5)
            s.text(60 + 580 * h, y0 + 24, w, size=15)
        s.text(640, y0 - (78 if y0 < 200 else 88), words, at='end', size=16, bold=True)
    s.text(640, 376, t['height'], at='end', size=15)
    return s


def draw(lang, t, num):
    for i, picture in enumerate((right_down, way_back, rehearsal, two_wheels, queue, quantiles, heights)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('08', lang, t['titles'][-1])


both(draw, TEXT)
