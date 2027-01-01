"""The six pictures of N2 1.5, drawn from the numbers in sums.py."""
import math

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CORNERS, CROW, HUT, MORE, PLACE, WALL, WALL_NUMBER, foot

TEXT = {
    'en': dict(
        east='east', north='north', up='up', pole='pole', high='height {}', before='as it was', after='as Oliver left it', read='read from the pole', snow='snow', string='string', hut='hut', wall='wall', shadow='shadow',
        plan='the plan', near='allowed', total='together {}',
        road=[('Start and arrows', 'many lines for one slope'), ('One pole', 'square to all arrows'), ('One number', 'x + 2y + 2z = 6'),
              ('Sky or rock', 'the sign of the difference'), ('The distance', 'the same shadow each time'), ('Any number', 'one direction is taken')],
        titles=['The slope as a triangle between (6, 0, 0), (0, 3, 0) and (0, 0, 3) with the pole from (2, 1, 1) to (3, 3, 3) and marks for the right angles between it and two arrows in the slope, and the same places seen from above with the lines of height 0, 1 and 2',
                'Two cuts through the slope: a pole square to the snow, and an upright pole with a level dashed line and a bench on it',
                'A cut through the slope with the crow on the tip of the pole, the pole of length 3 and the hanging string of length 4.5',
                'The line 3x + 4y = 12, the hut at (4, 3), the foot (2.56, 1.08) and two other ways to the hut from (4, 0) and (0, 3)',
                'Bars for the four mules: the plan 1, 2, 3, 4 and the allowed plan −1, 0, 1, 2',
                'Six boxes: start and arrows, one pole, one number, sky or rock, the distance, any number of directions']),
    'vi': dict(
        east='đông', north='bắc', up='lên cao', pole='sào', high='cao {}', before='lúc đầu', after='sau khi Oliver sửa', read='đọc từ cây sào', snow='tuyết', string='sợi dây', hut='nhà gỗ', wall='tường', shadow='bóng',
        plan='kế hoạch', near='được phép', total='tổng {}',
        road=[('Điểm đầu, mũi tên', 'nhiều dòng cho một sườn'), ('Một cây sào', 'vuông góc mọi mũi tên'), ('Một con số', 'x + 2y + 2z = 6'),
              ('Trời hay đá', 'dấu của phần chênh'), ('Khoảng cách', 'bóng lần nào cũng thế'), ('Số hướng bất kỳ', 'một hướng bị lấy đi')],
        titles=['Sườn dốc là tam giác giữa (6; 0; 0), (0; 3; 0) và (0; 0; 3) với cây sào từ (2; 1; 1) tới (3; 3; 3) và dấu góc vuông giữa nó với hai mũi tên trong sườn dốc, và cũng các điểm ấy nhìn từ trên xuống với các đường cao 0, 1 và 2',
                'Hai lát cắt của sườn dốc: cây sào vuông góc với tuyết, và cây sào đứng thẳng với đường nét đứt nằm ngang có chiếc ghế băng',
                'Lát cắt của sườn dốc với con quạ trên ngọn sào, cây sào dài 3 và sợi dây buông dài 4,5',
                'Đường thẳng 3x + 4y = 12, nhà gỗ ở (4; 3), chân đường vuông góc (2,56; 1,08) và hai đường khác tới nhà từ (4; 0) và (0; 3)',
                'Các cột cho bốn con la: kế hoạch 1, 2, 3, 4 và kế hoạch được phép −1, 0, 1, 2',
                'Sáu ô: điểm đầu và mũi tên, một cây sào, một con số, trời hay đá, khoảng cách, số hướng bất kỳ']),
}
ROOT = math.sqrt(5)


def pair(v, num):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x)) for x in v) + ')'


def corner(s, p, u, v, size=12):
    def unit(q):
        n = math.dist(p, q)
        return (q[0] - p[0]) / n * size, (q[1] - p[1]) / n * size
    a, b = unit(u), unit(v)
    s.poly([(p[0] + a[0], p[1] + a[1]), (p[0] + a[0] + b[0], p[1] + a[1] + b[1]), (p[0] + b[0], p[1] + b[1])], stroke=INK, width=1.5, closed=False)


def crow(s, x, y):
    """The crow, with its feet at (x, y)."""
    s.path(f'M{x - 20} {y - 8}q10 -14 22 -14q6 -8 13 -3l7 4l-7 2q-2 15 -18 16z', INK)
    s.line(x, y - 4, x, y, INK, 2), s.line(x + 4, y - 4, x + 3, y, INK, 2)


def bench(s, x, y):
    s.line(x - 22, y - 13, x + 22, y - 13, INK, 4), s.line(x - 16, y - 12, x - 16, y - 1, INK, 3), s.line(x + 16, y - 12, x + 16, y - 1, INK, 3)


def slope(t, num):
    s = Sheet(700, 400)
    az, el = math.radians(-32), math.radians(35)

    def at(x, y, z):
        right, near = y * math.cos(az) - x * math.sin(az), x * math.cos(az) + y * math.sin(az)
        return 84 + 52 * right, 204 - 52 * (z * math.cos(el) - near * math.sin(el))

    def square(u):
        """The mark of the right angle at the foot of the pole, drawn in space."""
        a, b = (tuple(.45 * c / math.hypot(*v) for c in v) for v in ((1, 2, 2), u))
        s.poly([at(*(PLACE[i] + w[i] for i in range(3))) for w in (a, tuple(a[i] + b[i] for i in range(3)), b)], stroke=INK, width=1.5, closed=False)
    for q, name, dx, dy, side in (((6.9, 0, 0), 'east', 12, 4, 'start'), ((0, 4, 0), 'north', 8, 4, 'start'), ((0, 0, 3.9), 'up', 0, -8, 'middle')):
        s.arrow(*at(0, 0, 0), *at(*q), GREY, 2, head=10)
        s.text(at(*q)[0] + dx, at(*q)[1] + dy, t[name], at=side, size=15)
    s.poly([at(*q) for q in CORNERS], BLUE, BLUE, 2, opacity=.22)
    for z in (1, 2):
        s.line(*at(6 - 2 * z, 0, z), *at(0, 3 - z, z), BLUE, 1.3)
    s.arrow(*at(*PLACE), *at(0, 2, 1), INK, 2.5), s.arrow(*at(*PLACE), *at(2, 2, 0), INK, 2.5)
    s.arrow(*at(*PLACE), *at(*CROW), ORANGE, 5, head=15)
    square((-2, 1, 0)), square((0, 1, -1))
    s.dot(*at(*PLACE), INK, 5)
    for q, dx, dy, side in (((6, 0, 0), -12, 8, 'end'), ((0, 3, 0), -2, -24, 'middle'), ((0, 0, 3), -8, 4, 'end')):
        s.dot(*at(*q), BLUE, 4)
        s.text(at(*q)[0] + dx, at(*q)[1] + dy, pair(q, num), at=side, size=14)
    s.text(at(*PLACE)[0] - 8, at(*PLACE)[1] + 14, 'p', bold=True, at='end')
    s.text(at(0, 2, 1)[0] - 12, at(0, 2, 1)[1] + 12, 'u', bold=True), s.text(at(2, 2, 0)[0] + 12, at(2, 2, 0)[1] + 12, 'v', bold=True)
    s.text(at(*CROW)[0] + 6, at(*CROW)[1] - 8, pair(CROW, num), size=14)
    s.text(at(2.6, 2.2, 2.2)[0] + 4, at(2.6, 2.2, 2.2)[1] + 20, t['pole'], at='start', bold=True)
    p = s.plane(445, 320, 32, (0, 6), (0, 4), names=(t['east'], t['north']), num=num)
    for z in range(3):
        s.line(*p(6 - 2 * z, 0), *p(0, 3 - z), BLUE, 2)
    for z, (x, y) in enumerate(((5, .5), (3, .5), (1, .5))):
        s.text(p(x, y)[0] + 7, p(x, y)[1] - 3, num(z), BLUE, at='start', size=14, bold=True)
    s.arrow(*p(2, 1), *p(0, 2), INK, 2.5), s.arrow(*p(2, 1), *p(2, 2), INK, 2.5)
    s.arrow(*p(2, 1), *p(3, 3), ORANGE, 5, head=14)
    s.dot(*p(2, 1), INK, 5)
    s.text(p(2, 1)[0] - 2, p(2, 1)[1] + 20, 'p', bold=True), s.text(p(0, 2)[0] + 16, p(0, 2)[1] - 2, 'u', bold=True), s.text(p(2, 2)[0] - 11, p(2, 2)[1] + 20, 'v', bold=True)
    s.text(p(3, 3)[0] + 8, p(3, 3)[1] - 4, pair((3, 3), num), at='start', size=15)
    return s


def side(s, x0, y0, u, w0, w1):
    """The cut along the direction in which the slope falls: w squares forward, height 3 - w * root 5 / 2."""
    def at(w, z):
        return x0 + u * w, y0 - u * z
    ground = [at(w0, 3 - w0 * ROOT / 2), at(w1, 3 - w1 * ROOT / 2)]
    s.poly([*ground, (ground[0][0], ground[1][1])], GREY, None, 0, opacity=.18)
    s.line(*ground[0], *ground[1], BLUE, 4)
    return at


def repair(t, num):
    s = Sheet(700, 330)
    for x0, name in ((20, 'before'), (380, 'after')):
        at = side(s, x0, 222, 48, 0, 4.6)
        s.text(x0 + 130, 24, t[name], bold=True)
        w, z = 4 / ROOT, 1
        if name == 'before':
            tip = at(w + ROOT, 3)
            corner(s, at(w, z), tip, at(w + 1, z - ROOT / 2), 14)
            s.text(tip[0] + 8, tip[1] + 16, pair((1, 2, 2), num), at='start')
        else:
            tip = at(w, 4)
            s.line(*at(-.2, z), *at(5.6, z), INK, 2.5, '8 6')
            corner(s, at(w, z), tip, at(w + 1, z), 14)
            bench(s, *at(4.3, z))
            s.text(at(5.6, z)[0], at(5.6, z)[1] + 22, t['read'], at='end', size=15)
            s.text(tip[0] + 14, tip[1] + 16, pair((0, 0, 3), num), at='start')
        s.arrow(*at(w, z), *tip, ORANGE, 5, head=15)
        s.dot(*at(w, z), INK, 5)
        s.text(at(1, -1.3)[0], at(1, -1.3)[1], t['snow'], BLUE, bold=True)
    return s


def string(t, num):
    s = Sheet(700, 340)
    at = side(s, 170, 200, 54, -.4, 4.9)
    w, z = 4 / ROOT, 1
    tip, below = at(w + ROOT, 3), at(w + ROOT, -1.5)
    s.line(*at(w, z), *tip, ORANGE, 7)
    s.line(*tip, *below, INK, 2, '7 5')
    s.dot(*below, INK, 7), s.dot(*at(w, z), INK, 5)
    corner(s, at(w, z), tip, at(w + 1, z - ROOT / 2), 14)
    crow(s, *tip)
    s.text((at(w, z)[0] + tip[0]) / 2 - 10, (at(w, z)[1] + tip[1]) / 2 - 10, f"{t['pole']} 3", bold=True, at='end')
    s.text(tip[0] + 14, (tip[1] + below[1]) / 2 + 20, f"{t['string']} {num(4.5)}", at='start', bold=True)
    s.text(at(1, -1.4)[0], at(1, -1.4)[1], t['snow'], BLUE, bold=True)
    s.text(at(w, z)[0] - 10, at(w, z)[1] + 20, pair(PLACE, num), at='end', size=15), s.text(tip[0] + 26, tip[1] + 2, pair(CROW, num), at='start', size=15)
    return s


def wall(t, num):
    s = Sheet(700, 370)
    p = s.plane(170, 320, 62, (0, 6), (0, 4), names=(t['east'], t['north']), num=num)
    f = tuple(map(float, foot(WALL, WALL_NUMBER, HUT)))
    s.line(*p(-.4, 3.3), *p(4.4, -.3), BLUE, 5)
    for q in ((4, 0), (0, 3)):
        s.line(*p(*q), *p(*HUT), GREY, 2.5), s.dot(*p(*q), INK, 5)
    s.arrow(*p(*f), *p(*HUT), ORANGE, 5, head=14)
    corner(s, p(*f), p(*HUT), p(4, 0))
    x, y = p(*HUT)
    s.rect(x - 2, y - 24, 30, 22, SAND, INK, 1.5), s.poly([(x - 8, y - 23), (x + 13, y - 40), (x + 34, y - 23)], ORANGE, INK, 1.5)
    s.text(x + 40, y - 6, f"{t['hut']} {pair(HUT, num)}", at='start')
    s.dot(*p(*f), INK, 5)
    s.text(p(*f)[0] - 10, p(*f)[1] + 22, pair(f, num), at='end', size=15)
    s.text(*p(3.05, 2.15), num(2.4), bold=True, at='end'), s.text(p(4, 1.5)[0] + 10, p(4, 1.5)[1], '3', at='start'), s.text(p(1.6, 3)[0], p(1.6, 3)[1] - 8, '4')
    s.text(p(.9, 2.1)[0] - 24, p(.9, 2.1)[1] + 24, t['wall'], BLUE, bold=True)
    return s


def plans(t, num):
    s = Sheet(700, 290)
    new = tuple(map(int, foot((1, 1, 1, 1), 2, MORE)))
    for x0, values, name in ((60, MORE, 'plan'), (410, new, 'near')):
        base = 200
        s.text(x0 + 110, 26, t[name], bold=True)
        s.line(x0 - 8, base, x0 + 228, base, INK, 2)
        for i, v in enumerate(values):
            x = x0 + 56 * i
            if name == 'near':
                s.rect(x + 8, base - 30 * (v + 2), 36, 60, 'none', GREY, 1.5), s.line(x + 26, base - 30 * (v + 2) + 6, x + 26, base - 30 * v - (4 if v else 6), GREY, 2, '4 5')
            if v:
                s.rect(x + 8, min(base, base - 30 * v), 36, 30 * abs(v), ORANGE if v > 0 else BLUE, INK, 1.3, opacity=.7)
            s.text(x + 26, base + (20 if v >= 0 else 50), num(v, sign=True), size=15)
        s.text(x0 + 110, 276, t['total'].format(num(sum(values), sign=True)), bold=True)
    s.arrow(308, 130, 388, 130, INK, 3)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((slope, repair, string, wall, plans, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
