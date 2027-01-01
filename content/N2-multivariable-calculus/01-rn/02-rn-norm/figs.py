"""The seven pictures of N2 1.2, drawn from the numbers in sums.py."""
import math

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CHANGE, CORNER, CUSTOMS, LOADS, MIDDLE, NORTH, ROAD, WELL, legs, norm, part, shadow

TEXT = {
    'en': dict(
        east='east', north='north', two='two numbers', three='three numbers', four='four numbers', flat='on the map', well='well', customs='customs hut',
        light='low light', shadow='shadow', pole='pole', rest='piece', square='pole² = shadow² + piece²', angle='shadow', total='total', kinds=['one mule', 'from Monday', 'all alike'],
        length='length 3', bound='at most', mule='mule',
        road=[('Squares, add, root', 'the norm of a list'), ('A detour', 'two poles on the snow'), ('Light square to it', 'two shadows fill the road'),
              ('Dot product', 'the shadow by a sum'), ('Cauchy-Schwarz', 'shadow at most pole'), ('n numbers', 'angle, distance, promise')],
        titles=['A triangle with the sides 3, 4 and 5; a box with the sides 1, 2 and 1 and the diagonals root 5 and root 6; and four squares 1, 4, 0, 4 with the sum 9',
                'The map with the straight road from the well to the customs hut and the ways through the inn at three places',
                'The inn at (2, 5) with two poles and their shadows 3 and 2 on the road',
                'The pole (1, 3) as its shadow (1.8, 2.4) plus the piece (−0.8, 0.6) at a right angle',
                'A pole of length 1 at 0, 45, 90 and 135 degrees with the shadows 1, 0.71, 0 and −0.71',
                'Three changes of the four loads, each with the length 3, and the totals 3, 1 and 6',
                'Six boxes: squares, a detour, light, dot product, Cauchy-Schwarz, any number of directions']),
    'vi': dict(
        east='đông', north='bắc', two='hai con số', three='ba con số', four='bốn con số', flat='trên bản đồ', well='giếng', customs='trạm hải quan',
        light='nắng thấp', shadow='bóng', pole='sào', rest='đoạn nối', square='sào² = bóng² + đoạn nối²', angle='bóng', total='tổng', kinds=['một con', 'từ thứ Hai', 'bốn con như nhau'],
        length='độ dài 3', bound='nhiều nhất', mule='con la',
        road=[('Bình phương rồi cộng', 'căn của tổng là chuẩn'), ('Đi đường vòng', 'hai cây sào trên tuyết'), ('Chiếu vuông góc', 'hai bóng phủ kín đường'),
              ('Tích vô hướng', 'tính bóng bằng phép cộng'), ('Cauchy-Schwarz', 'bóng không dài hơn sào'), ('n con số', 'góc, khoảng cách, lời hứa')],
        titles=['Tam giác có các cạnh 3, 4 và 5; chiếc hộp có các cạnh 1, 2, 1 với hai đường chéo căn 5 và căn 6; bốn bình phương 1, 4, 0, 4 có tổng 9',
                'Bản đồ với con đường thẳng từ giếng tới trạm hải quan và lối đi qua quán ở ba chỗ',
                'Quán ở (2; 5) với hai cây sào và hai cái bóng dài 3 và 2 trên con đường',
                'Cây sào (1; 3) bằng cái bóng (1,8; 2,4) cộng đoạn nối (−0,8; 0,6) vuông góc với nó',
                'Cây sào dài 1 ở các góc 0, 45, 90 và 135 độ với các bóng 1; 0,71; 0 và −0,71',
                'Ba lần thay đổi số bao của bốn con la, lần nào cũng dài 3, với các tổng 3, 1 và 6',
                'Sáu ô: bình phương, đường vòng, ánh sáng, tích vô hướng, Cauchy-Schwarz, mọi số hướng']),
}


def pair(v, num):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x)) for x in v) + ')'


def corner(s, p, u, v, size=12):
    """The sign of a right angle at p between the directions to u and v, all on the sheet."""
    def unit(q):
        n = math.dist(p, q)
        return (q[0] - p[0]) / n * size, (q[1] - p[1]) / n * size
    a, b = unit(u), unit(v)
    s.poly([(p[0] + a[0], p[1] + a[1]), (p[0] + a[0] + b[0], p[1] + a[1] + b[1]), (p[0] + b[0], p[1] + b[1])], stroke=INK, width=1.5, closed=False)


def inn(s, x, y):
    s.rect(x - 14, y - 15, 28, 18, SAND, INK, 1.5)
    s.poly([(x - 19, y - 14), (x, y - 29), (x + 19, y - 14)], ORANGE, INK, 1.5)
    s.path(f'M{x - 22} {y + 1}q2 7 9 7h34', stroke=INK, width=3)


def well(s, x, y):
    s.ring(x, y, 12, 12, INK, 2.5, dash='')
    s.dot(x, y, BLUE, 6)


def customs(s, x, y):
    s.rect(x - 13, y - 12, 26, 22, SAND, INK, 1.5)
    s.rect(x - 17, y - 18, 34, 7, INK)
    for k in range(3):
        s.rect(x - 12 + 9 * k, y + 3, 5, 5, ORANGE if k % 2 == 0 else INK)


def lengths(t, num):
    s = Sheet(700, 330)
    for x, name in ((115, 'two'), (350, 'three'), (590, 'four')):
        s.text(x, 26, t[name], bold=True)
    u = 46
    a, b, c = (45, 270), (45 + 3 * u, 270), (45 + 3 * u, 270 - 4 * u)
    s.line(*a, *b, GREY, 3), s.line(*b, *c, GREY, 3), s.line(*a, *c, ORANGE, 4)
    corner(s, b, a, c)
    s.text((a[0] + b[0]) / 2, 292, '3'), s.text(b[0] + 14, 184, '4'), s.text(100, 170, '5', bold=True, at='end')
    s.text(115, 318, '9 + 16 = 25', size=15)

    def at(x, y, z):
        return 276 + 92 * x + 42 * y, 270 - 30 * y - 84 * z
    o, e, f, g = (0, 0, 0), (1, 0, 0), (1, 2, 0), (1, 2, 1)
    for p, q in (((0, 0, 0), (0, 2, 0)), ((0, 2, 0), f), (o, (0, 0, 1)), ((0, 2, 0), (0, 2, 1)), (e, (1, 0, 1)), ((0, 0, 1), (1, 0, 1)), ((0, 0, 1), (0, 2, 1)),
                 ((1, 0, 1), g), ((0, 2, 1), g)):
        s.line(*at(*p), *at(*q), PALE, 1.5)
    s.line(*at(*o), *at(*e), GREY, 3), s.line(*at(*e), *at(*f), GREY, 3), s.line(*at(*f), *at(*g), GREY, 3)
    s.line(*at(*o), *at(*f), BLUE, 3, '8 5'), s.line(*at(*o), *at(*g), ORANGE, 4)
    s.text(at(.5, 0, 0)[0], 292, '1'), s.text(at(1, 1, 0)[0] + 16, at(1, 1, 0)[1] + 12, '2'), s.text(at(1, 2, .5)[0] + 12, at(1, 2, .5)[1] + 5, '1')
    s.text(at(.76, 1.52, 0)[0], at(.76, 1.52, 0)[1] - 10, '√5', bold=True)
    s.text(at(.5, 1, .5)[0] - 12, at(.5, 1, .5)[1] - 8, '√6', bold=True)
    s.text(365, 318, '(1 + 4) + 1 = 6', size=15)
    x = 520
    for k, v in enumerate(CHANGE):
        side = 22 * abs(v)
        y = 64 + 52 * k
        if side:
            s.rect(x + 50, y - side / 2 + 6, side, side, ORANGE, INK, 1.5, opacity=.7)
        else:
            s.dot(x + 53, y + 6, INK, 3)
        s.text(x + 30, y + 11, num(v, sign=True), at='end')
        s.text(x + 112, y + 11, num(v * v), bold=True)
    s.line(x + 96, 256, x + 128, 256, INK, 1.5)
    s.text(x + 112, 276, '9', bold=True)
    s.text(590, 318, '√9 = 3', size=15)
    return s


def three(t, num):
    s = Sheet(700, 470)
    p = s.plane(170, 430, 62, (0, 6), (0, 6), names=(t['east'], t['north']), num=num)
    s.line(*p(*WELL), *p(*CUSTOMS), INK, 5)
    for place, colour, dash in ((CORNER, BLUE, '9 6'), (NORTH, ORANGE, '')):
        for q in (WELL, CUSTOMS):
            s.line(*p(*place), *p(*q), colour, 3, dash)
    for place in (CORNER, NORTH, MIDDLE):
        inn(s, *p(*map(float, place)))
    well(s, *p(*WELL)), customs(s, *p(*CUSTOMS))
    s.text(p(1, 2)[0], p(1, 2)[1] + 32, t['well'])
    s.text(p(4, 6)[0] + 26, p(4, 6)[1] + 4, t['customs'], at='start')
    s.text(p(2, 5)[0], p(2, 5)[1] - 58, pair(NORTH, num), size=15)
    s.text(p(2, 5)[0], p(2, 5)[1] - 38, f'{num(norm(legs(NORTH)[0]), 3)} + {num(norm(legs(NORTH)[1]), 3)}', bold=True)
    s.text(p(4, 2)[0] + 30, p(4, 2)[1] - 4, pair(CORNER, num), at='start', size=15)
    s.text(p(4, 2)[0] + 30, p(4, 2)[1] + 16, '3 + 4 = 7', at='start', bold=True)
    s.text(*p(3.1, 3.62), pair(MIDDLE, num), size=15)
    s.text(*p(3.1, 3.3), f'{num(2.5)} + {num(2.5)} = 5', bold=True)
    return s


def shadows(t, num):
    s = Sheet(700, 362)
    u = 92
    # the map, turned so that the road is level
    c, d = ROAD[0] / 5, ROAD[1] / 5

    def at(x, y):
        x, y = x - WELL[0], y - WELL[1]
        return 120 + u * (c * x + d * y), 230 - u * (-d * x + c * y)
    a, b, top = at(*WELL), at(*CUSTOMS), at(*NORTH)
    foot = (top[0], a[1])
    for k in range(9):
        x = a[0] + 20 + 52.5 * k
        if abs(x - foot[0]) > 16:
            s.arrow(x, 24, x, 70, '#e0b84c', 2.5, head=9)
    s.text(40, 52, t['light'], at='start')
    s.line(*a, *b, GREY, 2)
    s.rect(a[0], a[1] + 5, foot[0] - a[0], 13, ORANGE, opacity=.55), s.rect(foot[0], a[1] + 5, b[0] - foot[0], 13, BLUE, opacity=.55)
    s.line(*a, *top, ORANGE, 6), s.line(*top, *b, BLUE, 6)
    s.line(*top, *foot, INK, 2, '4 6')
    corner(s, foot, a, top)
    one, two = legs(NORTH)
    # the turn of the guest at the inn, 45 degrees, and the corner of the two poles, 135 degrees
    up, down = (math.degrees(math.atan2(p[1] - top[1], top[0] - p[0])) for p in (a, b))
    s.line(*top, top[0] + 84 * math.cos(math.radians(up)), top[1] - 84 * math.sin(math.radians(up)), GREY, 2, '5 5')
    s.arc(*top, 46, down - 180, up), s.text(top[0] + 54, top[1] + 9, '45°', at='start', bold=True)
    s.arc(*top, 26, up + 180, down + 180), s.text(top[0] - 14, top[1] + 46, '135°', at='end', size=15)
    inn(s, top[0] - 16, top[1] - 12)
    well(s, *a), customs(s, *b)
    s.text((a[0] + top[0]) / 2 - 14, (a[1] + top[1]) / 2 - 14, f'√10 ≈ {num(norm(one), 3)}', bold=True, at='end')
    s.text((b[0] + top[0]) / 2 + 24, (b[1] + top[1]) / 2 - 6, f'√5 ≈ {num(norm(two), 3)}', bold=True, at='start')
    s.text(foot[0] + 10, (foot[1] + top[1]) / 2 + 12, '1', at='start')
    s.text((a[0] + foot[0]) / 2, a[1] + 40, f"{t['shadow']} {num(shadow(one, ROAD))}"), s.text((b[0] + foot[0]) / 2, a[1] + 40, f"{t['shadow']} {num(shadow(two, ROAD))}")
    s.size(a[0], a[1] + 72, b[0], a[1] + 72)
    s.text((a[0] + b[0]) / 2, a[1] + 96, '5', bold=True)
    s.text(a[0] - 20, a[1] + 6, t['well'], at='end'), s.text(b[0] + 30, b[1] - 32, t['customs'])
    return s


def piece(t, num):
    s = Sheet(700, 420)
    p = s.plane(130, 380, 82, (0, 3), (0, 4), names=(t['east'], t['north']), num=num)
    one = legs(NORTH)[0]
    end = tuple(map(float, part(one, ROAD)))
    s.line(*p(0, 0), *p(3, 4), INK, 2.5)
    s.arrow(*p(0, 0), *p(*end), INK, 6, head=16)
    s.arrow(*p(0, 0), *p(*one), ORANGE, 4.5, head=14)
    s.arrow(*p(*end), *p(*one), BLUE, 4, head=12)
    corner(s, p(*end), p(0, 0), p(*one))
    s.text(p(3, 4)[0] + 12, p(3, 4)[1] + 8, '(3' + ('; ' if num(.5) == '0,5' else ', ') + '4)', at='start', size=15)
    s.text(*p(1.2, 2.28), t['pole'], bold=True)
    s.text(*p(1.12, 2.02), pair(one, num), size=15)
    s.text(*p(.5, 3.35), f"{t['rest']} {pair((-.8, .6), num)}", at='start', bold=True)
    s.text(p(1.1, 1.3)[0] + 18, p(1.1, 1.3)[1] + 14, f"{t['shadow']} {pair(end, num)}", at='start', bold=True)
    s.text(555, 170, t['square'], size=17)
    s.text(555, 198, '10 = 9 + 1', bold=True, size=17)
    return s


def angles(t, num):
    s = Sheet(700, 250)
    r = 82
    for k, deg in enumerate((0, 45, 90, 135)):
        x, y = (56, 236, 408, 662)[k], 156
        a = math.radians(deg)
        s.line(x - (r if deg > 90 else 14), y, x + (r if deg <= 90 else 14), y, GREY, 1.5)
        tip = (x + r * math.cos(a), y - r * math.sin(a))
        if deg not in (0, 90):
            s.rect(min(x, tip[0]), y + 4, abs(tip[0] - x), 12, BLUE, opacity=.55)
            s.line(*tip, tip[0], y, INK, 1.5, '4 5')
        elif deg == 0:
            s.rect(x, y + 4, r, 12, BLUE, opacity=.55)
        s.arrow(x, y, *tip, ORANGE, 4.5, head=13)
        if deg:
            s.arc(x, y, 24, 0, deg)
        s.dot(x, y, INK, 4)
        mid = x + r / 2 if deg <= 90 else x - r / 2
        s.text(mid, 40, f'{deg}°', bold=True)
        s.text(mid, 208, f"{t['angle']} {num(round(math.cos(a), 2) + 0)}")
    return s


def promise(t, num):
    s = Sheet(700, 300)
    for col, v in enumerate(LOADS.values()):
        x0, base = 40 + 226 * col, 156
        s.text(x0 + 84, 26, t['kinds'][col], bold=True)
        s.line(x0 - 4, base, x0 + 172, base, INK, 2)
        for i, w in enumerate(map(float, v)):
            x = x0 + 44 * i
            if w:
                s.rect(x + 4, min(base, base - 30 * w), 30, abs(30 * w), ORANGE if w > 0 else BLUE, INK, 1.2, opacity=.75)
            s.text(x + 19, base + 20 if w >= 0 else base - 10, num(w, sign=True), size=15)
        s.text(x0 + 84, 250, t['length'])
        s.text(x0 + 84, 278, f"{t['total']} {num(float(sum(v)), sign=True)}", bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((lengths, three, shadows, piece, angles, promise, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
