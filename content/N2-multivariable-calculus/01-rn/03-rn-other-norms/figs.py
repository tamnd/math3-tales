"""The seven pictures of N2 1.3, drawn from the numbers in sums.py."""
import math

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DRIFTS, POINTS, ROAD, crow, mule, no_root, shovels, snow, times

TEXT = {
    'en': dict(
        east='east', north='north', crow='the crow', mule='the mule', men='two men', hours='{} hours', root='whole road', half='with a stop', sum='Sum', euclid='Euclidean', most='Largest number',
        one='for 1', two='for 2', snow='snow', high='height 1', up='up',
        road=[('Three bills', '7, 5 and 4 for one road'), ('Three rules', 'what an honest ruler does'), ('Two that lie', 'the landlord buys one'),
              ('One from here', 'disc and two squares'), ('Near is near', 'each lies in the next'), ('Endless directions', 'a thin drift stays high')],
        titles=['The walk (3, 4) as a straight string of length 5, as a way between walls of length 7, and as two bars of 3 and 4 hours',
                'A square of side 5 with area 25, and two squares of side 2.5 with area 6.25 each',
                'Three unit balls on squared paper: a square on its corner, a disc and a level square, each with the points (1, 0), (0.6, 0.8), (0.5, 0.5) and (1, 1)',
                'An octahedron, a ball and a cube',
                'A square on its corner inside a disc inside a level square inside a square on its corner of twice the size',
                'The curves of x, x to the 4th and x to the 20th from 0 to 1, with the areas 0.5, 0.2 and 0.048 under them',
                'Six boxes: three bills, three rules, two rulers that lie, one from here, near is near, endless directions']),
    'vi': dict(
        east='đông', north='bắc', crow='con quạ', mule='con la', men='hai anh xúc tuyết', hours='{} giờ', root='cả con đường', half='nghỉ chân ở giữa', sum='Tổng', euclid='Euclid', most='Số lớn nhất',
        one='cho 1', two='cho 2', snow='tuyết', high='cao 1', up='lên cao',
        road=[('Ba tờ tính tiền', '7, 5 và 4 cho một đường'), ('Ba quy tắc', 'của cái thước thật thà'), ('Hai cái nói dối', 'chủ quán mua một cái'),
              ('Cách đây một', 'hình tròn, hai hình vuông'), ('Gần vẫn là gần', 'hình này trong hình kia'), ('Vô tận hướng', 'tuyết mỏng mà vẫn cao')],
        titles=['Chuyến đi (3; 4) là sợi dây thẳng dài 5, là lối đi giữa các bức tường dài 7, và là hai thanh 3 giờ và 4 giờ',
                'Hình vuông cạnh 5 có diện tích 25, và hai hình vuông cạnh 2,5 có diện tích 6,25 mỗi hình',
                'Ba hình cầu đơn vị trên giấy kẻ ô: hình vuông đứng trên đỉnh, hình tròn và hình vuông ngay ngắn, mỗi hình có các điểm (1; 0), (0,6; 0,8), (0,5; 0,5) và (1; 1)',
                'Khối tám mặt, khối cầu và khối lập phương',
                'Hình vuông đứng trên đỉnh nằm trong hình tròn, hình tròn nằm trong hình vuông ngay ngắn, tất cả nằm trong hình vuông đứng trên đỉnh to gấp đôi',
                'Các đường cong x, x mũ 4 và x mũ 20 từ 0 đến 1, với các diện tích 0,5; 0,2 và 0,048 ở dưới',
                'Sáu ô: ba tờ tính tiền, ba quy tắc, hai cái thước nói dối, cách đây một, gần vẫn là gần, vô tận hướng']),
}


def pair(v, num):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x)) for x in v) + ')'


def bills(t, num):
    s = Sheet(700, 310)
    u = 46
    for k, name in enumerate(('crow', 'mule', 'men')):
        x0, y0 = 50 + 236 * k, 250

        def at(x, y, x0=x0):
            return x0 + u * x, y0 - u * y
        s.text(x0 + 1.5 * u, 28, t[name], bold=True)
        for i in range(4):
            s.line(*at(i, 0), *at(i, 4), PALE, 1)
        for j in range(5):
            s.line(*at(0, j), *at(3, j), PALE, 1)
        if name == 'crow':
            s.line(*at(0, 0), *at(3, 4), ORANGE, 4)
            x, y = at(1.9, 2.55)
            s.path(f'M{x - 26} {y - 32}q13 -16 26 0q13 -16 26 0q-13 -7 -26 6q-13 -13 -26 -6z', INK)
            s.text(*at(1.95, 1.75), '5', bold=True, size=20)
        elif name == 'mule':
            for a, b, c, d in ((.25, .3, 2.7, .3), (.25, .3, .25, 3.9), (3.25, .0, 3.25, 4), (2.7, .3, 2.7, 3.9)):
                if a == .25 and c == .25:
                    continue
                s.line(*at(a, b), *at(c, d), GREY, 6, '11 3')
            s.line(*at(0, -.3), *at(3.25, -.3), GREY, 6, '11 3'), s.line(*at(3.25, -.3), *at(3.25, 0), GREY, 6)
            s.line(*at(0, 0), *at(3, 0), ORANGE, 4), s.arrow(*at(3, 0), *at(3, 3.9), ORANGE, 4, head=13)
            s.text(*at(1.5, 1.75), '3 + 4 = 7', bold=True, size=18)
        else:
            s.line(*at(0, 0), *at(3, 0), BLUE, 9), s.line(*at(3, 0), *at(3, 4), ORANGE, 9)
            s.text(*at(1.4, .35), t['hours'].format(3)), s.text(*at(2.75, 2.2), t['hours'].format(4), at='end', bold=True, size=18)
        s.dot(*at(0, 0), INK, 5), s.dot(*at(3, 4), INK, 5)
        s.text(at(0, 0)[0] - 8, y0 + 34, pair((1, 2), num), size=14), s.text(at(3, 4)[0], at(3, 4)[1] - 10, pair((4, 6), num), size=14)
    return s


def square(t, num):
    s = Sheet(700, 300)
    u = 42
    for x0, parts, label in ((60, 1, t['root']), (400, 2, t['half'])):
        side = 5 / parts
        for k in range(parts):
            x = x0 + k * side * u
            s.rect(x, 250 - side * u, side * u, side * u, SAND if parts == 1 else '#f2d3b8', GREY, 1.5)
            value = float(no_root(times(1 / parts, ROAD)))
            s.text(x + side * u / 2, 250 - side * u / 2 + 7, num(value), bold=True, size=20)
            s.text(x + side * u / 2, 244, num(side), size=14)
        s.line(x0, 250, x0 + 5 * u, 250, ORANGE, 6)
        for k in range(parts + 1):
            s.dot(x0 + k * side * u, 250, INK, 5)
        s.text(x0 + 2.5 * u, 282, label)
    s.text(505, 120, f'{num(6.25)} + {num(6.25)} = {num(12.5)}', bold=True, size=18)
    return s


SHAPES = (('mule', mule, ORANGE), ('crow', crow, BLUE), ('men', shovels, GREY))


def outline(name, r=1):
    if name == 'mule':
        return [(r, 0), (0, r), (-r, 0), (0, -r)]
    if name == 'men':
        return [(r, r), (-r, r), (-r, -r), (r, -r)]
    return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(0, 360, 4)]


def balls(t, num):
    s = Sheet(700, 290)
    u = 72
    for k, (name, ruler, colour) in enumerate(SHAPES):
        cx, cy = 120 + 230 * k, 160

        def at(q, cx=cx):
            return cx + u * float(q[0]), cy - u * float(q[1])
        s.text(cx, 26, t[name], bold=True)
        s.poly([at(q) for q in outline(name)], colour, colour, 2.5, opacity=.28)
        s.poly([at(q) for q in outline(name)], 'none', colour, 3)
        s.line(cx - 92, cy, cx + 92, cy, INK, 1.2), s.line(cx, cy + 92, cx, cy - 92, INK, 1.2)
        s.text(cx + u + 9, cy + 20, '1', size=14), s.text(cx - 9, cy - u - 6, '1', size=14)
        for q in POINTS:
            inside = ruler(q) <= 1 + 1e-9
            if inside:
                s.dot(*at(q), INK, 5)
            else:
                s.dot(*at(q), 'white', 5), s.ring(*at(q), 5, 5, INK, 2, dash='')
    return s


def solids(t, num):
    s = Sheet(700, 280)
    u = 72

    def view(q):
        x, y, z = q
        c, d = math.cos(math.radians(20)), math.sin(math.radians(20))
        return c * y - d * x, c * z - d * (c * x + d * y)
    for k, name in enumerate(('mule', 'crow', 'men')):
        cx, cy = 120 + 230 * k, 150

        def at(q, cx=cx):
            a, b = view(q)
            return cx + u * a, cy - u * b
        s.text(cx, 22, t[{'mule': 'sum', 'crow': 'euclid', 'men': 'most'}[name]], bold=True)
        if name == 'mule':
            for y, z, op in ((1, 1, .25), (-1, 1, .15), (1, -1, .6), (-1, -1, .45)):
                s.poly([at((1, 0, 0)), at((0, y, 0)), at((0, 0, z))], ORANGE, INK, 2, opacity=op)
            for q in ((0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                s.line(*at((-1, 0, 0)), *at(q), INK, 1.2, '4 5')
        elif name == 'crow':
            s.ring(cx, cy, u, u, BLUE, 3, dash='')
            s.poly([(cx + u * math.cos(math.radians(a)), cy + u * math.sin(math.radians(a))) for a in range(0, 360, 4)], BLUE, None, 0, opacity=.25)
            s.ring(cx, cy, u, .34 * u, BLUE, 1.5)
        else:
            s.poly([at(q) for q in ((1, -1, 1), (1, 1, 1), (-1, 1, 1), (-1, -1, 1))], GREY, INK, 2, opacity=.2)
            s.poly([at(q) for q in ((1, 1, 1), (-1, 1, 1), (-1, 1, -1), (1, 1, -1))], GREY, INK, 2, opacity=.4)
            s.poly([at(q) for q in ((1, -1, 1), (1, 1, 1), (1, 1, -1), (1, -1, -1))], GREY, INK, 2, opacity=.6)
            for face in (((1, -1, 1), (1, 1, 1), (-1, 1, 1), (-1, -1, 1)), ((1, 1, 1), (-1, 1, 1), (-1, 1, -1), (1, 1, -1)), ((1, -1, 1), (1, 1, 1), (1, 1, -1), (1, -1, -1))):
                s.poly([at(q) for q in face], 'none', INK, 2)
    return s


def nested(t, num):
    s = Sheet(700, 360)
    u, cx, cy = 80, 350, 180

    def at(q):
        return cx + u * q[0], cy - u * q[1]
    for name, r, colour, op in (('mule', 2, ORANGE, .12), ('men', 1, GREY, .3), ('crow', 1, BLUE, .3), ('mule', 1, ORANGE, .5)):
        s.poly([at(q) for q in outline(name, r)], colour, colour, 3, opacity=op)
        s.poly([at(q) for q in outline(name, r)], 'none', colour, 3, )
    s.line(cx - 190, cy, cx + 190, cy, INK, 1.2), s.line(cx, 8, cx, 352, INK, 1.2)
    for v in (1, 2):
        s.text(cx + u * v + 10, cy + 20, str(v), size=14)
    for y, words, q in ((84, f"{t['mule']}, {t['one']}", (.55, .45)), (124, f"{t['crow']}, {t['one']}", (.87, .5)), (34, f"{t['men']}, {t['one']}", (-1, .8)),
                                (290, f"{t['mule']}, {t['two']}", (1, -1))):
        left = q[0] < 0
        x = 150 if left else 560
        if left:
            s.text(20, y, words, at='start'), s.line(110, y + 8, *at(q), INK, 1.2)
        else:
            s.text(x, y, words, at='start'), s.line(x - 6, y - 5, *at(q), INK, 1.2)
    return s


def drifts(t, num):
    s = Sheet(700, 260)
    u = 170
    for k, p in enumerate(DRIFTS):
        x0, y0 = 40 + 226 * k, 215
        pts = [(x0 + u * i / 60, y0 - u * (i / 60) ** p) for i in range(61)]
        s.poly([*pts, (x0 + u, y0)], BLUE, None, 0, opacity=.3)
        s.line(x0 + u, y0, x0 + u, y0 - u - 6, GREY, 6)
        s.curve(pts, BLUE, 3)
        s.line(x0, y0, x0 + u + 8, y0, INK, 2)
        s.line(x0, y0 - u, x0 + u - 5, y0 - u, INK, 1.2, '4 5')
        s.text(x0, y0 + 20, '0', size=14), s.text(x0 + u, y0 + 20, '1', size=14)
        s.text(x0 + 6, y0 - u - 8, t['high'], at='start', size=14)
        s.add(f'<text x="{x0 + 62}" y="{y0 - 96}" font-size="18" fill="{INK}" text-anchor="middle" font-weight="bold">x<tspan dy="-7" font-size="14">{p if p > 1 else ""}</tspan></text>')
        s.text(x0 + 76, y0 + 38, f"{t['snow']} {num(snow(p), 3 if p == 20 else None)}")
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((bills, square, balls, solids, nested, drifts, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
