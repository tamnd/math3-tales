"""The pictures of tale 10.4: the Stair Meadow with its crate, narrower crates, a staircase without a first step, the garden, ripples, low boxes, steep and flat, the road."""
import os
import sys
from math import pi, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meadow import BLUE, DARK, GRASS, INK, ORANGE, RUST, Field, equal, flow, garden
from sheet import Sheet, both
from sums import boxes, stairs

TEXT = {
    'en': dict(titles=['The Stair Meadow with six strips, and beside it a crate with two pieces of 15 metres', 'Three crates of the same height for 6, 12 and 24 strips',
                       'A staircase from 0 to 1 whose steps get lower and narrower towards 0', 'The garden with six strips and two crates beside it', 'An edge with ripples that get shorter and lower towards the gate',
                       'The garden with twelve strips and a bar that is higher than each leftover piece', 'A steep place with a wide and a narrow strip, and a flat place with the same narrow strip',
                       'The road of the tale: two reasons that lead to the same end'],
               crate='the crate', road='metres from the gate', left='metres from the left end', strips='{} strips', area='{} m²', more='more and more steps', up='up', down='down', gate='gate', ripples='infinitely many ripples', bar='named height',
               steep='steep: too wide', steep2='steep: narrow', flat='flat: narrow serves too',
               flow=[('Never falls', 'or never rises'), ('No jump', 'with both ends'), ('One crate', 'as wide as a strip'), ('One width', 'serves everywhere'), ('All pieces low', 'height times length'),
                     ('The bet is won', 'the land is integrable')], trust='on trust'),
    'vi': dict(titles=['Đồng Bậc Thang chia sáu dải, bên cạnh là cái thùng có hai mẩu cao 15 mét', 'Ba cái thùng cao như nhau khi có 6, 12 và 24 dải',
                       'Cầu thang từ 0 đến 1, càng gần 0 bậc càng thấp và càng hẹp', 'Khu vườn chia sáu dải và hai cái thùng bên cạnh', 'Mép đất có những gợn sóng càng gần cổng càng ngắn và thấp',
                       'Khu vườn chia mười hai dải và một thanh cao hơn mọi mẩu thừa', 'Chỗ dốc với dải rộng và dải hẹp, chỗ thoai thoải với cùng dải hẹp ấy',
                       'Đường đi của câu chuyện: hai lý do dẫn đến cùng một chỗ'],
               crate='cái thùng', road='số mét tính từ cổng', left='số mét tính từ đầu bên trái', strips='{} dải', area='{} m²', more='còn nhiều bậc nữa', up='đi lên', down='đi xuống', gate='cổng', ripples='vô số gợn sóng', bar='chiều cao cho trước',
               steep='chỗ dốc: quá rộng', steep2='chỗ dốc: dải hẹp', flat='chỗ thoai thoải: cũng được',
               flow=[('Không lúc nào giảm', 'hoặc không lúc nào tăng'), ('Không có chỗ nhảy', 'kể cả hai đầu'), ('Một cái thùng', 'rộng bằng một dải'), ('Một bề rộng', 'dùng được khắp nơi'), ('Mẩu nào cũng thấp', 'cao nhân với dài'),
                     ('Thắng cược', 'mảnh đất khả tích')], trust='tin định lý'),
}
JUMPS = [(0, 20, 10), (20, 45, 25), (45, 60, 40)]


def steps(s, x0, y0, sx, sy, edge=True):
    pts = [(x0, y0)]
    for a, b, d in JUMPS:
        pts += [(x0 + a * sx, y0 - d * sy), (x0 + b * sx, y0 - d * sy)]
    s.poly([*pts, (x0 + 60 * sx, y0)], fill=GRASS)
    if edge:
        for a, b, d in JUMPS:
            s.line(x0 + a * sx, y0 - d * sy, x0 + b * sx, y0 - d * sy, DARK, 3)
    s.line(x0, y0, x0 + 60 * sx, y0, INK, 4)


def piece(s, x, y, w, h, words=''):
    s.rect(x, y, w, h, BLUE, DARK, 1.5, opacity=.42)
    if words:
        s.text(x + w / 2, y + h / 2 + 6, words, bold=True)


def crate(s, x, y, w, h):
    s.path(f'M{x - 3} {y - 8}V{y + h + 3}H{x + w + 3}V{y - 8}', stroke=RUST, width=4)


def stair(s, lang, t, num):
    x0, y0, sx, sy = 50, 250, 6.4, 5
    steps(s, x0, y0, sx, sy)
    for k in range(6):
        d = stairs(10 * k)
        s.rect(x0 + 10 * k * sx, y0 - d * sy, 10 * sx, d * sy, ORANGE, RUST, 1.5, opacity=.42)
        s.text(x0 + (10 * k + 5) * sx, y0 - 12, d, RUST, bold=True)
    cx = 560
    for k, lo in ((1, 10), (4, 25)):
        y = y0 - (lo + 15) * sy
        piece(s, x0 + 10 * k * sx, y, 10 * sx, 15 * sy, '15')
        s.line(x0 + 10 * (k + 1) * sx + 4, y + 37, cx - 10, y + 37, INK, 1.5, '3 6')
        s.arrow(cx - 40, y + 37, cx - 8, y + 37, INK, 2)
        piece(s, cx, y, 10 * sx, 15 * sy, '15')
    crate(s, cx, y0 - 40 * sy, 10 * sx, 30 * sy)
    for x in range(0, 61, 10):
        s.text(x0 + x * sx, y0 + 22, x, size=15)
    s.text(x0 + 192, y0 + 46, t['road'], size=15)
    s.text(cx + 32, y0 - 40 * sy - 16, t['crate'], bold=True)
    s.size(cx + 76, y0 - 40 * sy, cx + 76, y0 - 10 * sy, '30')
    s.text(cx + 32, y0 - 10 * sy + 26, '10')


def narrow(s, lang, t, num):
    for i, n in enumerate((6, 12, 24)):
        x0, y0, sx, sy = 30 + 226 * i, 190, 2.1, 3.6
        steps(s, x0, y0, sx, sy, False)
        w, p = 60 / n, equal(n, 0, 60)
        for a, b in zip(p, p[1:], strict=False):
            lo, hi = stairs(a), stairs(b)
            if hi > lo:
                piece(s, x0 + float(a) * sx, y0 - hi * sy, w * sx, (hi - lo) * sy)
                piece(s, x0 + 146, y0 - hi * sy, w * sx, (hi - lo) * sy)
        crate(s, x0 + 146, y0 - 40 * sy, w * sx, 30 * sy)
        for a, b, d in JUMPS:
            s.line(x0 + a * sx, y0 - d * sy, x0 + b * sx, y0 - d * sy, DARK, 2.5)
        s.text(x0 + 63, y0 + 26, t['strips'].format(n), bold=True)
        s.text(x0 + 146 + w * sx / 2, y0 - 6, t['area'].format(num(1800 / n)), size=15)


def many(s, lang, t, num):
    x0, y0, u, v = 90, 250, 500, 190
    for k in range(1, 60):
        s.rect(x0 + u / (k + 1), y0 - v / k, u / k - u / (k + 1), v / k, GRASS)
        s.line(x0 + u / (k + 1), y0 - v / k, x0 + u / k, y0 - v / k, DARK, 3)
    s.line(x0, y0, x0 + u, y0, INK, 4)
    for k in range(1, 6):
        s.text(x0 + u / k, y0 + 24, '1' if k == 1 else f'1/{k}', size=15)
    s.text(x0, y0 + 24, '0', size=15)
    for k in range(1, 4):
        s.text(x0 + u * (1 / k + 1 / (k + 1)) / 2, y0 - v / k - 10, '1 m' if k == 1 else f'1/{k} m', bold=True)
    s.text(x0 + 60, y0 - 100, t['more'], size=15)
    s.arrow(x0 + 40, y0 - 90, x0 + 14, y0 - 24, INK, 1.5)


def hill(s, lang, t, num):
    m = Field(s, 40, 250, 6, 20, f=garden, b=60, river=False)
    p = equal(6, 0, 60)
    w = 60
    for i, (a, b) in enumerate(zip(p, p[1:], strict=False)):
        lo, hi = sorted((garden(a), garden(b)))
        y, h = m.at(0, hi)[1], float(hi - lo) * 20
        s.rect(m.at(a, 0)[0], m.at(0, lo)[1], w, float(lo) * 20, ORANGE, RUST, 1.2, opacity=.35)
        piece(s, m.at(a, 0)[0], y, w, h)
        s.text(m.at(a, 0)[0] + (12 if i < 3 else w - 12), y + (16 if hi - lo > 1 else -6), num(float(hi - lo)), bold=True, size=15)
        piece(s, 450 if i < 3 else 560, y, w, h, num(float(hi - lo)))
    m.edge()
    m.road()
    m.marks([int(x) for x in p])
    for x, name in ((450, t['up']), (560, t['down'])):
        crate(s, x, 70, w, 180)
        s.text(x + 30, 48, name, bold=True)
        s.text(x + 30, 276, '10', size=15)
    s.size(634, 70, 634, 250, '9 m')
    s.text(220, 298, t['left'], size=15)


def ripple(x):
    return 1.1 + 1.0 * x * sin(pi / x) if x else 1.1


def ripples(s, lang, t, num):
    x0, y0, u, v = 60, 230, 580, 88
    xs = sorted({k / 1500 for k in range(1, 1501)} | {1 / (k + j / 12) for k in range(1, 60) for j in range(12)})
    pts = [(x0, y0 - 1.1 * v), *[(x0 + u * x, y0 - ripple(x) * v) for x in xs if x > 1 / 60]]
    s.poly([(x0, y0), *pts, (x0 + u, y0)], fill=GRASS)
    s.curve(pts, DARK, 2.5)
    s.line(x0, y0, x0 + u, y0, INK, 4)
    s.text(x0, y0 + 24, t['gate'], size=15)
    s.text(x0 + u, y0 + 24, '1 m', size=15)
    s.text(x0 + 10, 60, t['ripples'], at='start', bold=True)
    s.arrow(x0 + 50, 70, x0 + 30, 118, INK, 1.5)


def low(s, lang, t, num):
    m = Field(s, 40, 250, 9, 20, f=garden, b=60, river=False)
    p = equal(12, 0, 60)
    for a, b, h in zip(p, p[1:], boxes(12), strict=False):
        hi = max(garden(a), garden(b))
        piece(s, m.at(a, 0)[0], m.at(0, hi)[1], 45, float(h) * 20)
    m.edge()
    m.road()
    m.marks([0, 10, 20, 30, 40, 50, 60])
    s.rect(600, 250 - 3 * 20, 16, 3 * 20, ORANGE, RUST, 1.5, opacity=.8)
    s.text(608, 178, t['bar'], bold=True, size=15)
    s.text(310, 298, t['left'], size=15)


def width(s, lang, t, num):
    f = lambda x: 9 * (1 - (1 - x / 10) ** 3)
    for x0, a, b, name in ((30, .4, 2.6, t['steep']), (255, 1.1, 1.8, t['steep2']), (480, 7.2, 7.9, t['flat'])):
        ux, uy, y0 = 19, 17, 210
        pts = [(x0 + k / 6 * ux, y0 - f(k / 6) * uy) for k in range(61)]
        s.poly([(x0, y0), *pts, (x0 + 10 * ux, y0)], fill=GRASS)
        lo, hi = f(a), f(b)
        piece(s, x0 + a * ux, y0 - hi * uy, (b - a) * ux, (hi - lo) * uy)
        s.curve(pts, DARK, 2.5)
        mid = (lo + hi) / 2
        for v in (a, b):
            s.line(x0 + v * ux, y0, x0 + v * ux, y0 - (mid + .8) * uy, INK, 1.2, '4 4')
        s.line(x0, y0, x0 + 10 * ux, y0, INK, 4)
        bx = x0 + b * ux + 4 if a < 5 else x0 + a * ux - 14
        s.rect(bx, y0 - (mid + .8) * uy, 10, 1.6 * uy, ORANGE, RUST, 1.5, opacity=.8)
        s.text(x0 + 95, 240, name, bold=True, size=15)
    s.rect(262, 262, 10, 1.6 * 17, ORANGE, RUST, 1.5, opacity=.8)
    s.text(282, 281, t['bar'], at='start', size=15)


def road(s, lang, t, num):
    b = t['flow']
    flow(s, {'mono': (180, 14, *b[0]), 'cont': (520, 14, *b[1]), 'crate': (180, 166, *b[2]), 'width': (520, 116, *b[3]), 'low': (520, 218, *b[4]), 'won': (350, 320, *b[5])},
         [('mono', 'crate'), ('cont', 'width'), ('width', 'low'), ('crate', 'won'), ('low', 'won')], w=212)
    s.text(534, 104, t['trust'], at='start', size=15, italic=True)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((stair, 310), (narrow, 230), (many, 290), (hill, 312), (ripples, 268), (low, 312), (width, 300), (road, 400))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
