"""The seven pictures of N2 13.6: a straight wind that turns a cross, along and across one square, the turned wind, and four winds, drawn from sums.py."""
import sys
from math import cos, hypot, pi, sin
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit
from fields import GRASS, bend, step, vane, walk
from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import ONE, WINDS, both_ways

STRAW = '#b8860b'
TEXT = {
    'en': dict(
        weak='south: calm', strong='north: strong', cross='straw cross', along='Alice, along', across='Oliver, across', round='round', inside='field', T='T', n='n', outside='outside', before='the wind', after='turned to the left',
        ahead='out of the field', forward='forward along the fence', curl='curl', div='div', names=['(y, 0)', '(x, y)', '(x − y, x + y)', 'beside the pole'],
        road=[('Two questions', 'turned? kept back?'), ('A straight wind', 'turns the straw cross'), ('Along and across', 'two books at one fence'),
              ('The turned wind', 'one law gives two'), ('A small square', 'round divided by area'), ('Curl and divergence', 'neither tells the other')],
        titles=['Arrows to the east, longer in the north. A cross of straw in the middle with an arrow that turns clockwise',
                'Two squares in the same wind. Along the sides 0, 0, minus 1 and 0, across the sides 0, one half, 0 and minus one half',
                'Alice walks along a bent fence with the field on her left. T points forward, n points to the right, out of the field',
                'Two squares in the wind that blows away from a corner. Along one half, one half, minus one half, minus one half, across 0, 1, 1 and 0',
                'On the left the wind goes out across the fence. On the right the same wind, turned to the left, goes forward along the fence',
                'Four squares with arrows for four winds, and below each the scalar curl and the divergence. In the last one the wind goes round a pole',
                'Six steps: two questions, a straight wind, along and across, the turned wind, a small square, curl and divergence']),
    'vi': dict(
        weak='nam: lặng gió', strong='bắc: gió mạnh', cross='chữ thập rơm', along='Alice, dọc theo', across='Oliver, băng qua', round='số của vòng', inside='ruộng', T='T', n='n', outside='bên ngoài', before='ngọn gió', after='quay sang trái',
        ahead='ra khỏi ruộng', forward='tới trước, dọc theo rào', curl='rot', div='div', names=['(y; 0)', '(x; y)', '(x − y; x + y)', 'cạnh cái cột'],
        road=[('Hai câu hỏi', 'có xoay? có giữ gió?'), ('Gió thổi thẳng', 'vẫn quay chữ thập rơm'), ('Dọc và băng qua', 'hai sổ, một hàng rào'),
              ('Gió quay đi', 'một định lý thành hai'), ('Ô vuông nhỏ', 'số của vòng chia diện tích'), ('Rot và div', 'hai số độc lập')],
        titles=['Các mũi tên chỉ về phía đông, càng lên bắc càng dài. Ở giữa là chữ thập bằng rơm và mũi tên quay theo chiều kim đồng hồ',
                'Hai hình vuông trong cùng một ngọn gió. Dọc theo các cạnh là 0, 0, trừ 1 và 0, băng qua các cạnh là 0, một nửa, 0 và trừ một nửa',
                'Alice đi dọc theo một hàng rào cong, ruộng ở bên tay trái. T chỉ tới trước, n chỉ sang phải, ra khỏi ruộng',
                'Hai hình vuông trong ngọn gió thổi ra từ một góc. Dọc theo là một nửa, một nửa, trừ một nửa, trừ một nửa, băng qua là 0, 1, 1 và 0',
                'Bên trái, gió băng qua hàng rào ra ngoài. Bên phải, cũng ngọn gió ấy quay sang trái thì thổi tới trước dọc theo hàng rào',
                'Bốn hình vuông với mũi tên của bốn ngọn gió, dưới mỗi hình ghi rot và div. Ở hình cuối, gió thổi quanh một cái cột',
                'Sáu bước: hai câu hỏi, gió thổi thẳng, dọc và băng qua, gió quay đi, ô vuông nhỏ, rot và div']),
}


def half(v):
    w = abs(v)
    words = (str(int(w)) if int(w) else '') + ('½' if w != int(w) else '')
    return ('−' if v < 0 else '+' if v > 0 else '') + (words or '0')


def cross(s, x, y, k=1.0, turn=.3, colour=STRAW):
    for a in (turn, turn + pi / 2):
        s.line(x - 30 * k * cos(a), y - 30 * k * sin(a), x + 30 * k * cos(a), y + 30 * k * sin(a), colour, 5 * k)
    s.dot(x, y, INK, 3.5 * k)


def spin(s, x, y, r, way, colour=BLUE, width=3, head=11):
    """A bent arrow round (x, y). way = 1 is counterclockwise, -1 is clockwise."""
    pts = [(x + r * cos(a), y - r * sin(a)) for a in (pi / 2 - way * .2 + way * 4.9 * k / 40 for k in range(41))]
    bend(s, pts, colour, width, (.97,), head=head)


def first(t, num):
    s = Sheet(700, 340)
    p = Plane(150, 290, 110)
    (x0, y0), (x1, y1) = p(0, 0), p(3.2, 2.2)
    s.rect(x0, y1, x1 - x0, y0 - y1, GRASS)
    for j in range(1, 11):
        y = .2 * j
        for x in ((.15, 1.15, 2.15) if j in (1, 2, 9, 10) else (.15, 2.15)):
            vane(s, p, WINDS['shear'], x, y, .4, ORANGE, 2.2)
    for x in (.15, 1.15, 2.15):
        vane(s, p, WINDS['shear'], x, .04, 0, GREY)
    c = p(1.6, 1.1)
    s.dot(*c, GRASS, 58)
    cross(s, *c, 1.1)
    spin(s, *c, 48, -1)
    s.text(140, p(0, 2)[1] + 5, t['strong'], at='end', size=15)
    s.text(140, p(0, .05)[1] + 5, t['weak'], at='end', size=15)
    s.text(514, c[1] + 5, t['cross'], at='start', size=15)
    s.line(506, c[1], c[0] + 62, c[1], GREY, 1.2, '4 4')
    return s


def pair(t, num, name, k):
    """Two squares in one wind: on the left the sums along the sides, on the right the sums across them."""
    s = Sheet(700, 372)
    a, b = both_ways(WINDS[name])
    for x0, values, title, colour in ((90, a, 'along', BLUE), (430, b, 'across', ORANGE)):
        p = Plane(x0, 290, 200)
        (x, y) = p(0, 1)
        s.rect(x, y, 200, 200, GRASS)
        for i in range(5):
            for j in range(5):
                vane(s, p, WINDS[name], i * .2 + .1, j * .2 + .1, k, GREY, 1.8, 7)
        walk(s, [p(*c) for c in ONE], BLUE, 3.5)
        for v, (u, w, at) in zip(values, ((.5, -.13, 'middle'), (1.05, .47, 'start'), (.5, 1.06, 'middle'), (-.05, .47, 'end')), strict=True):
            s.text(*p(u, w), half(v), bold=True, size=18, at=at, colour=INK if v else '#6b6b6b')
        s.text(p(.5, 0)[0], 36, t[title], bold=True)
        s.text(p(.5, 0)[0], 354, f"{t['round']}: {half(sum(values))}", bold=True)
        if title == 'across':
            for v, (u, w, dx, dy) in zip(values, ((.5, 0, 0, 1), (1, .7, 1, 0), (.7, 1, 0, -1), (0, .7, -1, 0)), strict=True):
                if v:
                    x, y = p(u, w)
                    d = 24 if v > 0 else -24
                    s.arrow(x - d * dx, y - d * dy, x + d * dx, y + d * dy, colour, 4, head=12)
    return s


def second(t, num):
    return pair(t, num, 'shear', .16)


def third(t, num):
    s = Sheet(700, 330)
    path = [(70 + 560 * k / 60, 190 + 46 * sin(2.2 * k / 60 * pi)) for k in range(61)]
    s.poly([*path, (630, 30), (70, 30)], fill=GRASS)
    s.curve(path, BLUE, 3.5)
    k = 34
    (x, y), (u, v) = path[k], path[k + 1]
    d = hypot(u - x, v - y)
    c, e = (u - x) / d, (v - y) / d
    s.arrow(x, y, x + 110 * c, y + 110 * e, BLUE, 5, head=14)
    s.arrow(x, y, x - 110 * e, y + 110 * c, ORANGE, 5, head=14)
    s.text(x + 110 * c + 8, y + 110 * e - 10, t['T'], bold=True, size=19, at='start')
    s.text(x - 110 * e + 14, y + 110 * c - 4, t['n'], bold=True, size=19, at='start')
    s.path(f'M {x + 18 * c:.1f} {y + 18 * e:.1f} l {-18 * e:.1f} {18 * c:.1f} l {-18 * c:.1f} {-18 * e:.1f}', stroke=INK, width=1.5)
    s.add(kit.person('alice', x - 36, y + 6, .95))
    s.text(560, 84, t['inside'])
    s.text(150, 300, t['outside'])
    return s


def fourth(t, num):
    return pair(t, num, 'spread', .13)


def fifth(t, num):
    s = Sheet(700, 290)
    for x0, title, sub, turned in ((40, 'before', 'ahead', False), (380, 'after', 'forward', True)):
        s.rect(x0, 44, 280, 96, GRASS)
        step(s, (x0, 140), (x0 + 280, 140), BLUE, 4, at=.93)
        for k in range(3):
            x = x0 + 34 + 84 * k
            # the same wind, with the part 40 to the east and the part 56 to the south, and the same wind turned to the left
            (u, v) = (40, 56) if not turned else (56, -40)
            s.arrow(x, 140, x + u, 140 + v, GREY, 2, head=9)
            if turned:
                s.arrow(x, 140, x + 56, 140, ORANGE, 5, head=12)
            else:
                s.arrow(x, 140, x, 196, ORANGE, 5, head=12)
        s.text(x0 + 140, 30, t[title], bold=True)
        s.text(x0 + 140, 92 if not turned else 70, t['inside'], size=15)
        s.text(x0 + 140, 234, t[sub], size=15)
    s.arrow(330, 110, 370, 110, GREY, 2.5)
    return s


def sixth(t, num):
    s = Sheet(700, 262)
    # the wind, the south-west corner of the square, the side of the square, and the length of an arrow of strength 1
    data = [(WINDS['shear'], (0, 0), 1, .2, -1, 0), (WINDS['spread'], (-.5, -.5), 1, .24, 0, 2),
            (WINDS['both'], (-.5, -.5), 1, .2, 2, 2), (WINDS['pole'], (-.75, -1.5), 3, .36, 0, 0)]
    for k, (wind, (a, b), size, z, curl, div) in enumerate(data):
        x0, unit = 20 + 172 * k, 144 / size
        p = Plane(x0 - unit * a, 184 + unit * b, unit)
        s.rect(x0, 40, 144, 144, GRASS)
        for i in range(5):
            for j in range(5):
                x, y = a + size * (.1 + .2 * i), b + size * (.1 + .2 * j)
                if (i, j) != (2, 2) and (size == 1 or hypot(x, y) > .6):
                    u, v = wind(x, y)
                    s.arrow(*p(x - z * u / 2, y - z * v / 2), *p(x + z * u / 2, y + z * v / 2), ORANGE, 1.9, head=7)
        if size > 1:
            s.dot(*p(0, 0), '#8a5a2b', 6)
        cross(s, x0 + 72, 112, .5, turn=.3)
        if curl:
            spin(s, x0 + 72, 112, 21, 1 if curl > 0 else -1, BLUE, 2.4, 8)
        s.text(x0 + 72, 28, t['names'][k], bold=True, size=15)
        s.text(x0 + 72, 212, f"{t['curl']}: {num(curl)}", size=15)
        s.text(x0 + 72, 236, f"{t['div']}: {num(div)}", size=15)
    return s


def seventh(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = (first, second, third, fourth, fifth, sixth, seventh)


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
