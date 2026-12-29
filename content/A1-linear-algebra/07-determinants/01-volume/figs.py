"""The nine pictures of A1 7.1, drawn from the numbers of the garden, the frame, the field and the shed."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FIELD, FLAT, FRAME, SHED, TURNS, U, V, area, det

GRASS = '#7fa65a'
TEXT = {
    'en': dict(before='Before the gate', after='After the gate', one='1 sack', many='? sacks', east='east', north='north', first='first side', second='second side',
               area='area', garden='garden', box='box 4 × 3 = 12', left='turn to the left', right='turn to the right', front='The front of the map', back='The back of the map',
               turns='the second side turns', flat='flat', det='det', land='The square and two points', line='After the gate', lower='lower', upper='upper', floor='floor 4', height='height 1.5', same='same height', comma=',',
               road=[('Two sides', 'the columns of A'), ('ad − bc', 'the box less the rest'), ('Size', 'how many times'),
                     ('Sign', 'which way it turns'), ('Zero', 'flat, no way back')],
               titles=['A square with the side 1 becomes a leaning field with the sides (3, 1) and (1, 2)',
                       'Three frames with boards of 2 and 5: upright with area 10, leaning with area 6 and flat with area 0. A cat sits in the first two',
                       'A box, 4 wide and 3 high, round the leaning garden. The six pieces outside have the areas 1.5, 1.5, 1, 1, 1 and 1',
                       'Six squares in a rectangle become six equal leaning pieces', 'Above, a garden and its mirror image with opposite turns. Below, five frames with the determinants 6, 10, 0, -6 and -10',
                       'A square becomes a line segment, and the points (2, 0) and (0, 1) land together on (2, 4)',
                       'A field with four corners is cut into triangles with the areas 5.5 and 10.5',
                       'An upright shed and a leaning shed with the same floor and the same height',
                       'Five steps: two sides, ad minus bc, size, sign, zero']),
    'vi': dict(before='Trước khi qua cổng', after='Sau khi qua cổng', one='1 bao', many='? bao', east='đông', north='bắc', first='cạnh thứ nhất', second='cạnh thứ hai',
               area='diện tích', garden='mảnh vườn', box='khung 4 × 3 = 12', left='quay sang trái', right='quay sang phải', front='Mặt trước bản đồ', back='Mặt sau bản đồ',
               turns='cạnh thứ hai quay dần', flat='bẹp', det='det', land='Hình vuông và hai điểm', line='Sau khi qua cổng', lower='dưới', upper='trên', floor='nền 4', height='cao 1,5', same='cao bằng nhau', comma=',',
               road=[('Hai cạnh', 'hai cột của A'), ('ad − bc', 'khung trừ phần ngoài'), ('Độ lớn', 'gấp bao nhiêu lần'),
                     ('Dấu', 'quay trái hay phải'), ('Số không', 'bẹp, không đường về')],
               titles=['Hình vuông cạnh 1 thành mảnh vườn nghiêng có hai cạnh (3, 1) và (1, 2)',
                       'Ba cái khung ghép từ thanh gỗ dài 2 và 5: đứng thẳng có diện tích 10, nghiêng có diện tích 6, bẹp có diện tích 0. Con mèo ngồi trong hai khung đầu',
                       'Khung rộng 4, cao 3 vây quanh mảnh vườn nghiêng. Sáu mảnh bên ngoài có diện tích 1,5; 1,5; 1; 1; 1 và 1',
                       'Sáu ô vuông trong một hình chữ nhật thành sáu mảnh nghiêng như nhau', 'Bên trên là mảnh vườn và ảnh trong gương, quay ngược chiều nhau. Bên dưới là năm khung có định thức 6, 10, 0, -6 và -10',
                       'Hình vuông thành một đoạn thẳng, hai điểm (2, 0) và (0, 1) cùng rơi vào (2, 4)',
                       'Thửa ruộng bốn góc được cắt thành hai tam giác có diện tích 5,5 và 10,5',
                       'Nhà kho thẳng và nhà kho xiêu có cùng nền và cùng chiều cao',
                       'Năm bước: hai cạnh, ad trừ bc, độ lớn, dấu, số không']),
}


def plus(p, q):
    return p[0] + q[0], p[1] + q[1]


def patch(s, at, u, v, o=(0, 0), opacity=.35, sides=True):
    """The parallelogram with the sides u and v, whose first corner is o."""
    s.poly([at(*p) for p in (o, plus(o, u), plus(plus(o, u), v), plus(o, v))], GRASS, GRASS, 1.5, opacity)
    if sides:
        s.arrow(*at(*o), *at(*plus(o, u)), BLUE, 4, head=14)
        s.arrow(*at(*o), *at(*plus(o, v)), ORANGE, 4, head=14)


def two_maps(t, num):
    s, k = Sheet(700, 345), 62
    for x0, u, v, title, word, xs, ys in ((50, (1, 0), (0, 1), t['before'], t['one'], (0, 2), (0, 3)), (330, U, V, t['after'], t['many'], (0, 4), (0, 3))):
        at = s.plane(x0, 282, k, xs, ys, names=(t['east'], t['north']))
        patch(s, at, u, v)
        s.text(x0 + xs[1] * k / 2 + 20, 20, title, bold=True)
        x, y = at((u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
        s.text(x, y + 6, word, size=17)
    for x, y, p in ((330 + 3 * k + 10, 282 - k + 20, U), (330 + k - 10, 282 - 2 * k - 8, V)):
        s.text(x, y, f'({p[0]}, {p[1]})', at='start' if p == U else 'end', bold=True)
    s.arrow(226, 190, 292, 190, INK, 4, head=15)
    s.rect(140, 332, 16, 5, BLUE)
    s.text(162, 340, t['first'], at='start', size=15)
    s.rect(380, 332, 16, 5, ORANGE)
    s.text(402, 340, t['second'], at='start', size=15)
    return s


def frames(t, num):
    s, k = Sheet(700, 300), 38
    for x0, (u, v), cat in zip((60, 230, 415), FRAME, (1, .62, 0), strict=True):
        def at(x, y, x0=x0):
            return x0 + x * k, 235 - y * k
        for i in range(2):
            for j in range(int(v[1])):
                o, step = (i + v[0] / 5 * j * 5 / max(v[1], 1), j), (v[0] / max(v[1], 1), 1)
                s.poly([at(*p) for p in (o, plus(o, (1, 0)), plus(plus(o, (1, 0)), step), plus(o, step))], GRASS, '#fff', 1.5, .4)
        if cat:
            s.add(kit.cat(at(1 + v[0] * .13, 0)[0], 233, cat))
        s.poly([at(*p) for p in ((0, 0), u, plus(u, v), v)], stroke=kit.WOOD, width=8)
        for p in ((0, 0), u, plus(u, v), v):
            s.dot(*at(*p), INK, 4)
        s.text(at(1 + v[0] / 2 if v[0] < 5 else 3.5, 0)[0], 285, f"{t['area']} {num(det(u, v))}", bold=True)
        if v[1]:
            s.text(at(1, 0)[0], 262, '2', size=15)
            x, y = at(v[0] / 2, v[1] / 2)
            s.text(x - 14, y, '5', size=15, at='end')
    s.text(at(1, 0)[0], 262, '2', size=15)
    s.text(at(4.5, 0)[0], 262, '5', size=15)
    s.text(at(3.5, 0)[0], 218, t['flat'], size=15)
    return s


def box(t, num):
    s, k = Sheet(700, 370), 92

    def at(x, y):
        return 160 + x * k, 316 - y * k

    outside = [([(0, 0), (3, 0), (3, 1)], 1.5, (2.05, .32)), ([(3, 0), (4, 0), (4, 1), (3, 1)], 1, (3.5, .5)), ([(3, 1), (4, 1), (4, 3)], 1, (3.68, 1.6)),
               ([(1, 3), (4, 3), (1, 2)], 1.5, (1.95, 2.65)), ([(0, 2), (1, 2), (1, 3), (0, 3)], 1, (.5, 2.5)), ([(0, 0), (0, 2), (1, 2)], 1, (.32, 1.4))]
    for points, size, where in outside:
        s.poly([at(*p) for p in points], '#d9d3c4', GREY, 1.5, .55)
        x, y = at(*where)
        s.text(x, y + 6, num(size))
    patch(s, at, U, V)
    s.rect(*at(0, 3), 4 * k, 3 * k, stroke=INK, width=2.5)
    x, y = at(2, 1.5)
    s.text(x, y - 4, t['garden'], bold=True)
    s.text(x, y + 18, '12 − 7 = 5', bold=True)
    s.text(at(2, 3)[0], 22, t['box'], bold=True)
    s.text(at(1.5, 0)[0], 342, '3')
    s.text(at(3.5, 0)[0], 342, '1')
    s.text(at(4, .5)[0] + 14, at(4, .5)[1] + 5, '1', at='start')
    s.text(at(4, 2)[0] + 14, at(4, 2)[1] + 5, '2', at='start')
    x, y = at(*U)
    s.text(x + 8, y + 20, '(3, 1)', at='start', size=14)
    x, y = at(*V)
    s.text(x - 6, y - 8, '(1, 2)', at='end', size=14)
    return s


def meadow(t, num):
    s, k = Sheet(700, 340), 34
    for x0, y0, u, v, title in ((40, 230, (1, 0), (0, 1), t['before']), (260, 300, U, V, t['after'])):
        def at(x, y, x0=x0, y0=y0):
            return x0 + x * k, y0 - y * k
        for i in range(3):
            for j in range(2):
                patch(s, at, u, v, (i * u[0] + j * v[0], i * u[1] + j * v[1]), .42 if (i + j) % 2 else .2, False)
        s.arrow(*at(0, 0), *at(*u), BLUE, 3.5)
        s.arrow(*at(0, 0), *at(*v), ORANGE, 3.5)
        if x0 > 100:
            for i in range(3):
                for j in range(2):
                    x, y = at((i + .5) * 3 + j + .5, i + .5 + (j + .5) * 2)
                    s.text(x, y + 5, '5', size=15, bold=True)
        s.text(x0 + (51 if x0 < 100 else 190), 24, title, bold=True)
    s.text(91, 262, f"{t['area']} 6", bold=True)
    s.text(530, 300, f"{t['area']} 6 × 5 = 30", bold=True)
    s.arrow(170, 196, 240, 196, INK, 4, head=15)
    return s


def turn(s, x, y, r, a, b):
    """An arc with a head, from the angle a to the angle b in degrees."""
    from math import cos, radians, sin
    s.arc(x, y, r, a, b, INK, 2)
    e, way = radians(b), 1 if b > a else -1
    px, py = x + r * cos(e), y - r * sin(e)
    dx, dy = -sin(e) * way, -cos(e) * way
    s.poly([(px + 9 * dx, py + 9 * dy), (px + 5 * dy, py - 5 * dx), (px - 5 * dy, py + 5 * dx)], INK)


def mirror(t, num):
    from math import atan2, degrees
    s, k = Sheet(700, 492), 42
    a, b = degrees(atan2(U[1], U[0])), degrees(atan2(V[1], V[0]))
    for x0, side, title, word in ((90, 1, t['front'], t['left']), (610, -1, t['back'], t['right'])):
        def at(x, y, x0=x0, side=side):
            return x0 + side * x * k, 190 - y * k
        patch(s, at, U, V)
        turn(s, x0, 190, 52, *((a, b - 9) if side > 0 else (180 - a, 180 - b + 9)))
        s.text(x0 + side * 84, 28, title, bold=True)
        s.text(x0 + side * 84, 218, word, size=15)
        s.text(x0 + side * 2.6 * k, 190 - 1.55 * k, f"{t['det']} = {num(5 * side)}", size=15, bold=True)
    s.line(350, 40, 350, 215, GREY, 2, '7 6')
    k = 19
    for i, v in enumerate(TURNS):
        x0, y0 = (36, 200, 385, 530, 632)[i], 350
        def at(x, y, x0=x0, y0=y0):
            return x0 + x * k, y0 - y * k
        if v == (-5, 0):
            s.line(*at(-5, 0), *at(2, 0), GRASS, 9)
        patch(s, at, (2, 0), v)
        s.text(x0 + (19 if i != 2 else -19), 242, f"{t['det']} = {num(det((2, 0), v))}", bold=True, size=15)
    s.arrow(40, 476, 660, 476, GREY, 2)
    s.text(240, 466, t['turns'], size=15)
    return s


def squashed(t, num):
    s = Sheet(700, 340)
    at = s.plane(60, 285, 62, (0, 2), (0, 2))
    patch(s, at, (1, 0), (0, 1))
    s.text(122, 28, t['land'], bold=True)
    q = s.plane(400, 285, 41, (0, 5), (0, 6))
    s.line(*q(0, 0), *q(3, 6), GRASS, 13)
    s.arrow(*q(0, 0), *q(*FLAT[1]), ORANGE, 7, head=18)
    s.arrow(*q(0, 0), *q(*FLAT[0]), BLUE, 3, head=11)
    s.text(500, 14, t['line'], bold=True)
    for p, dx, dy in (((2, 0), -48, -13), ((0, 1), 10, -20)):
        x, y = at(*p)
        s.add(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" stroke="{INK}" stroke-width="3"/>')
        s.text(x + dx, y + dy, f'({p[0]}, {p[1]})', at='start', size=15)
    x, y = q(2, 4)
    s.add(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/>')
    s.text(x + 18, y + 14, '(2, 4)', at='start', bold=True)
    s.arrow(200, 272, x - 14, y + 4, GREY, 2, '6 5')
    s.arrow(76, 218, x - 14, y - 4, GREY, 2, '6 5')
    return s


def halves(t, num):
    s, k = Sheet(700, 380), 58
    at = s.plane(200, 335, k, (0, 5), (0, 5))
    small, large = area(FIELD)
    s.poly([at(*p) for p in (FIELD[0], FIELD[1], FIELD[2])], BLUE, None, opacity=.22)
    s.poly([at(*p) for p in (FIELD[0], FIELD[2], FIELD[3])], ORANGE, None, opacity=.22)
    s.poly([at(*p) for p in FIELD], stroke=INK, width=2.5)
    s.line(*at(0, 0), *at(*FIELD[2]), INK, 2.5, '8 6')
    for p, dx, dy, side in ((FIELD[1], 10, 18, 'start'), (FIELD[2], 10, 0, 'start'), (FIELD[3], -8, -10, 'end')):
        x, y = at(*p)
        s.dot(x, y, INK, 5)
        s.text(x + dx, y + dy, f'({p[0]}, {p[1]})', at=side, size=15, bold=True)
    s.dot(*at(0, 0), INK, 5)
    for p, word, size in (((3.35, 1.72), t['lower'], small), ((1.9, 3.35), t['upper'], large)):
        x, y = at(*p)
        s.text(x, y, word, size=15)
        s.text(x, y + 21, num(size), size=17, bold=True)
    return s


def sheds(t, num):
    s, k = Sheet(700, 290), 60
    top = 1.5
    for x0, lean in ((120, (0, 0)), (400, SHED[2])):
        def at(x, y, z, x0=x0):
            return x0 + (x + .5 * y) * k, 230 - (z + .42 * y) * k
        floor = [(0, 0), SHED[0][:2], plus(SHED[0][:2], SHED[1][:2]), SHED[1][:2]]
        up = [(p[0] + lean[0], p[1] + lean[1]) for p in floor]
        low, high = [at(*p, 0) for p in floor], [at(*p, top) for p in up]
        s.poly(low, GRASS, GREY, 1.5, .45)
        s.line(*low[3], *high[3], GREY, 1.5, '5 5')
        s.poly([low[0], low[1], high[1], high[0]], BLUE, INK, 2, .16)
        s.poly([low[1], low[2], high[2], high[1]], BLUE, INK, 2, .3)
        s.poly(high, ORANGE, INK, 2, .3)
        s.text((low[0][0] + low[1][0]) / 2, 256, t['floor'], size=15)
    s.size(104, 230, 104, 230 - top * k)
    s.text(92, 190, t['height'], at='end', size=15)
    s.text(240, 282, f"4 × {num(1.5)} = 6", bold=True)
    s.text(540, 282, f"4 × {num(1.5)} = 6", bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (two_maps, frames, box, meadow, mirror, squashed, halves, sheds, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
