"""The six pictures of N2 13.3: two walkers at one hedge, a net of fields, the horseshoe and the pond, drawn from sums.py."""
import sys
from math import cos, pi, sin
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit
from fields import GRASS, GREEN, WATER, bend, step, vane, walk, wheel
from sheet import BLUE, GREY, INK, ORANGE, Plane, Sheet, both
from sums import ALICE, BOTH, HORSESHOE, OLIVER, PIECES, SIDES, turn

TEXT = {
    'en': dict(
        hedge='the common hedge', wind='the wind', alice='Alice’s field', oliver='Oliver’s field', two='Two books', one='One long field', r='round', legend='walked twice, falls out', left='left over',
        arms=['left arm', 'base', 'right arm'], pond='pond', outer='outer hedge', string='string',
        road=[('Two books', 'plus 1 and minus 1'), ('One hedge', 'it falls out of the sum'), ('A net of fields', 'only the outer edge stays'),
              ('The horseshoe', 'cut it into pieces'), ('The pond', 'the other way round'), ('Two fences', 'equal if the curl is 0')],
        titles=['Alice and Oliver with their wheels on the two sides of one hedge. Alice walks up, Oliver walks down',
                'Above two fields with the rounds 2 and 4 and plus 1 and minus 1 at the hedge, below one long field with the round 6',
                'Sixteen small square fields, each with four arrows round it, and a thick blue edge round all of them',
                'A horseshoe made of a left arm, a base and a right arm, with two dashed hedges between them',
                'A ring of grass round a pond, in four quarters that are a little apart, each with its walk',
                'Six steps: two books, one hedge, a net of fields, the horseshoe, the pond, two fences']),
    'vi': dict(
        hedge='hàng giậu chung', wind='gió', alice='ruộng của Alice', oliver='ruộng của Oliver', two='Hai quyển sổ', one='Một thửa ruộng dài', r='số của vòng', legend='đi hai lượt, triệt tiêu', left='còn lại',
        arms=['nhánh trái', 'phần đáy', 'nhánh phải'], pond='ao', outer='hàng giậu ngoài', string='dây',
        road=[('Hai quyển sổ', 'cộng 1 và trừ 1'), ('Một hàng giậu', 'triệt tiêu trong tổng'), ('Lưới các thửa', 'chỉ còn bờ ngoài'),
              ('Móng ngựa', 'cắt ra từng mảnh'), ('Cái ao', 'theo chiều kim đồng hồ'), ('Hai vòng', 'cùng số nếu rot bằng 0')],
        titles=['Alice và Oliver đẩy bánh xe ở hai phía của một hàng giậu. Alice đi lên, Oliver đi xuống',
                'Phía trên là hai thửa ruộng, số của vòng là 2 và 4, ở hàng giậu có cộng 1 và trừ 1. Phía dưới là một thửa dài, số của vòng là 6',
                'Mười sáu thửa vuông nhỏ, quanh mỗi thửa có bốn mũi tên, và một đường viền xanh đậm bao tất cả',
                'Thửa ruộng móng ngựa gồm nhánh trái, phần đáy và nhánh phải, ở giữa có hai hàng giậu nét đứt',
                'Một vành cỏ quanh ao, chia thành bốn phần tư hơi tách nhau, mỗi phần có đường đi riêng',
                'Sáu bước: hai quyển sổ, một hàng giậu, lưới các thửa, móng ngựa, cái ao, hai vòng']),
}


def inner(p, corners, gap):
    """The corners of a rectangle on the sheet, moved in by gap."""
    (x0, y0), _, (x1, y1), _ = [p(*c) for c in corners]
    return [(x0 + gap, y0 - gap), (x1 - gap, y0 - gap), (x1 - gap, y1 + gap), (x0 + gap, y1 + gap)]


def first(t, num):
    s = Sheet(700, 360)
    p = Plane(50, 320, 200)
    for f in (ALICE, OLIVER):
        (x0, y0), _, (x1, y1), _ = [p(*c) for c in f]
        s.rect(x0, y1, x1 - x0, y0 - y1, GRASS, INK, 1.5)
    x = p(1, 0)[0]
    s.line(x, 320, x, 120, GREEN, 9)
    for k in range(9):
        s.dot(x + (4 if k % 2 else -4), 312 - 23 * k, GREEN, 7)
    walk(s, inner(p, ALICE, 20), BLUE, 3)
    walk(s, inner(p, OLIVER, 20), ORANGE, 3)
    s.text(p(.45, 0)[0], 176, t['alice'], size=15)
    s.text(p(2, 0)[0], 176, t['oliver'], size=15)
    s.add(kit.person('alice', 190, 286, .9), kit.person('oliver', 322, 286, .9, look=-1))
    wheel(s, 228, 284, .8)
    wheel(s, 288, 284, .8, BLUE)
    s.text(x, 352, t['hedge'], size=15)
    for px, y in ((1, .95), (1, .55), (3, .95), (3, .5)):
        vane(s, p, turn, px, y, .17, INK, 2.6)
    s.text(x - 12, 78, t['wind'], at='start', size=15)
    s.text(p(3, 0)[0] - 40, 30, t['wind'], at='end', size=15)
    return s


def numbered(s, p, corners, values, num, hedge, inside):
    (x0, y0), _, (x1, y1), _ = [p(*c) for c in corners]
    s.rect(x0, y1, x1 - x0, y0 - y1, GRASS)
    walk(s, inner(p, corners, 7), BLUE, 3, head=12)
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    places = ((mx, y0 + 22, 'middle'), (x1 - 20, my + 6, 'end') if inside else (x1 + 10, my + 6, 'start'), (mx, y1 - 10, 'middle'), (x0 - 10, my + 6, 'end'))
    for k, (v, (x, y, at)) in enumerate(zip(values, places, strict=True)):
        if k == hedge and not inside:
            x, at = x0 + 20, 'start'
        s.text(x, y, num(v, sign=True), ORANGE_INK if k == hedge else INK, at=at, bold=True, size=18)


ORANGE_INK = '#a8550a'


def second(t, num):
    s = Sheet(700, 400)
    p = Plane(110, 150, 110)
    s.text(12, 26, t['two'], at='start', bold=True, size=17)
    numbered(s, p, ALICE, SIDES[0], num, 1, True)
    q = Plane(150, 150, 110)
    numbered(s, q, OLIVER, SIDES[1], num, 3, False)
    s.text(526, 90, f"{t['r']}: {num(2)} + {num(4)} = {num(6)}", at='start', bold=True, size=14)
    s.text(526, 114, f'(+1) + ({num(-1)}) = 0', ORANGE_INK, at='start', bold=True, size=14)
    s.arrow(300, 196, 300, 226, GREY, 2)
    s.text(20, 240, t['one'], at='start', bold=True, size=17)
    w = Plane(130, 366, 110)
    numbered(s, w, BOTH, SIDES[2], num, 9, False)
    s.text(510, 316, f"{t['r']}: {num(6)}", at='start', bold=True)
    return s


def third(t, num):
    s = Sheet(700, 400)
    p = Plane(50, 364, 82)
    for i in range(4):
        for j in range(4):
            f = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            (x0, y0), (x1, y1) = p(i, j), p(i + 1, j + 1)
            s.rect(x0, y1, 82, 82, GRASS, '#9db98a', 1)
            quad = inner(p, f, 9)
            for k in range(4):
                a, b = quad[k], quad[(k + 1) % 4]
                edge = (k == 0 and j == 0) or (k == 1 and i == 3) or (k == 2 and j == 3) or (k == 3 and i == 0)
                c = [(a[m] * .82 + b[m] * .18) for m in (0, 1)], [(a[m] * .18 + b[m] * .82) for m in (0, 1)]
                s.arrow(*c[0], *c[1], BLUE if edge else GREY, 2.6 if edge else 1.8, head=9)
    (x0, y0), (x1, y1) = p(0, 0), p(4, 4)
    s.rect(x0, y1, x1 - x0, y0 - y1, 'none', BLUE, 4)
    s.arrow(430, 160, 490, 160, GREY, 2, head=9)
    s.arrow(490, 172, 430, 172, GREY, 2, head=9)
    s.text(504, 171, t['legend'], at='start')
    s.line(430, 220, 490, 220, BLUE, 4)
    s.text(504, 225, f"{t['left']}: {num(16)}", at='start')
    return s


def fourth(t, num):
    s = Sheet(700, 350)
    p = Plane(150, 316, 134)
    s.poly([p(*c) for c in HORSESHOE], fill=GRASS)
    for piece, colour in zip(PIECES, (GREY, GREY, GREY), strict=True):
        walk(s, inner(p, piece, 14), colour, 2.2, head=11)
    for a, b in (((0, 1), (1, 1)), ((2, 1), (3, 1))):
        s.line(*p(*a), *p(*b), ORANGE, 3, '8 7')
    walk(s, [p(*c) for c in HORSESHOE], BLUE, 3.5, at=.5)
    for k, (x, y) in enumerate(((.5, 1.5), (1.5, .5), (2.5, 1.5))):
        s.text(*p(x, y - .02), t['arms'][k], size=15)
    for k, (x, y) in enumerate(((.5, 1.5), (1.5, .5), (2.5, 1.5))):
        s.text(p(x, y)[0], p(x, y)[1] + 26, f"{t['r']}: {num((2, 6, 2)[k])}", size=13, bold=True)
    return s


def fifth(t, num):
    s = Sheet(700, 420)
    cx, cy, u, gap = 260, 210, 88, 12
    s.dot(cx, cy, WATER, u)
    s.text(cx, cy + 6, t['pond'])
    for k in range(4):
        m = pi / 4 + k * pi / 2
        ox, oy = cx + gap * 1.414 * cos(m), cy - gap * 1.414 * sin(m)

        def at(r, a, ox=ox, oy=oy):
            return ox + r * u * cos(a), oy - r * u * sin(a)
        a0, a1 = k * pi / 2, (k + 1) * pi / 2
        out = [at(2, a0 + (a1 - a0) * i / 40) for i in range(41)]
        back = [at(1, a1 - (a1 - a0) * i / 40) for i in range(41)]
        s.poly(out + back, fill=GRASS)
        bend(s, out, BLUE, 3.5, (.5,))
        bend(s, back, BLUE, 3.5, (.55,))
        step(s, at(1, a0), at(2, a0), ORANGE, 2.6, head=11)
        step(s, at(2, a1), at(1, a1), ORANGE, 2.6, head=11)
    s.line(500, 150, 540, 150, BLUE, 3.5)
    s.text(552, 155, t['outer'], at='start')
    s.line(500, 184, 540, 184, ORANGE, 2.6)
    s.text(552, 189, t['string'], at='start')
    s.rect(500, 206, 40, 20, WATER)
    s.text(552, 222, t['pond'], at='start')
    return s


def sixth(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = (first, second, third, fourth, fifth, sixth)


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
