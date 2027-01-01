"""The pictures of S1 2.3: a stair of crates with a gap, and a ship that is built from the missing stack.

STAIR is the number of crates in each stack. One crate more is one step higher.
The sun goes down from picture to picture, and the last crate of the ship is orange from the ship to the end.
"""
import kit
from landing import CRATE, CREAM, DARK, INK, WOOD, cloud, crate, stack, waves
from sheet import Sheet, both

STAIR = [1, 2, 3, 4, 5, 6, 7, 8]
GAP = 6                                                                            # this stack is missing at first
SHIP = dict(hull=5, bridge=1)                                                      # Oliver stands on the bridge
TOWERS = [1, 2, 3, 4]                                                              # the books on the table

assert all(b == a + 1 for a, b in zip(STAIR, STAIR[1:], strict=False)) and GAP in STAIR
assert SHIP['hull'] + SHIP['bridge'] == GAP and SHIP['hull'] == GAP - 1            # without the bridge the gap is filled only as high as its neighbour
assert sum(TOWERS) == 10
CAT, NEW = '#26241f', '#f0a65c'


def evening(s, ground, sky='#fdeccb', sea='#9dcbd8', floor=WOOD, glow=None):
    """The landing from the side, with the floor from ground - 24 down."""
    s.rect(0, 0, s.w, s.h, sky)
    if glow:
        s.add(f'<circle cx="{glow[0]}" cy="{glow[1]}" r="34" fill="#f2913d"/>')
    s.rect(0, ground - 104, s.w, 84, sea)
    waves(s, [(x, ground - 84 + 22 * (i % 2)) for i, x in enumerate(range(20, s.w, 130))], 2)
    s.rect(0, ground - 24, s.w, s.h - ground + 24, floor)
    s.line(0, ground - 24, s.w, ground - 24, DARK, 2.5)
    for x in range(-40, s.w + 60, 90):
        s.line(x + 24, ground - 24, x, s.h, DARK, 1.2)


def stairs(s, x0, ground, k, gap=None, top=None):
    """Draw the stair. gap: how many crates stand in the place of the missing stack. Returns where one stands on stack n."""
    a, step = CRATE * k, CRATE * k + 3
    high = {n: (gap if n == GAP and gap is not None else n) for n in STAIR}
    for n, h in high.items():
        s.add(stack(round(x0 + step * (n - 1), 1), ground, h, k, NEW if n == GAP and top else None))
    return lambda n: (round(x0 + step * (n - 1) + a / 2, 1), round(ground - a * high[n], 1))


def sun(s, x0, ground, k, r, sunk=0.0):
    """The sun over the highest stack, drawn before the stair. sunk: 0 when it sits on the stack, and 1 when it has gone down behind it by its own height."""
    x, y = x0 + (CRATE * k + 3) * 7 + CRATE * k / 2, ground - CRATE * k * 8
    s.add(f'<circle cx="{x:.1f}" cy="{y - r + 2 + 2 * r * sunk:.1f}" r="{r}" fill="#f6a945"/>')


TEXT = {
    'en': dict(stop='A cat on a stair of crates. In front of him is a gap, and behind the gap the crates go on', ship='The stair with its gap, and at the left Oliver stands on a ship that is built from crates',
               flat='There are crates in the gap now, and Oliver stands on the last crate of his ship', step='The whole stair: Oliver stands on his toes and pushes one more crate up to the stack in the gap', whole='The whole stair, and each stack has its number',
               down='It is nearly dark. The cat sits on the highest stack and looks down', books='Towers of books on a table, with an empty place between them'),
    'vi': dict(stop='Mèo Euclid đứng trên bậc thang xếp bằng thùng gỗ, trước mặt là một khoảng trống', ship='Cầu thang thùng gỗ có một khoảng trống, bên trái Oliver đứng trên con tàu xếp bằng thùng',
               flat='Khoảng trống đã có thùng, còn Oliver đứng trên chiếc thùng cuối cùng của con tàu', step='Cả cầu thang: Oliver kiễng chân đẩy thêm một thùng lên chồng thùng ở khoảng trống', whole='Cả cầu thang, dưới mỗi chồng thùng có ghi số',
               down='Trời sắp tối, mèo Euclid ngồi trên chồng cao nhất nhìn xuống', books='Mấy chồng sách trên bàn, ở giữa có một chỗ trống'),
}


def draw(lang, t, num):
    # 1: the cat cannot go on
    s = Sheet(700, 450)
    evening(s, 430)
    s.add(cloud(170, 70), cloud(330, 130, .6))
    sun(s, 150, 430, 1.0, 32)
    at = stairs(s, 150, 430, 1.0, gap=0)
    s.add(kit.cat(at(5)[0] - 2, at(5)[1], .95, CAT))
    s.save('01', lang, t['stop'])

    # 2: and there is a ship
    K, G, X = .68, 370, 410
    a = CRATE * K
    s = Sheet(700, 400)
    evening(s, G)
    s.add(cloud(250, 50))
    sun(s, X, G, K, 28, .3)
    at = stairs(s, X, G, K, gap=0)
    s.add(kit.cat(at(5)[0] - 2, at(5)[1], .68, CAT))
    for i in range(SHIP['hull']):
        s.add(crate(50 + i * (a + 3), G, K))
    bx = 50 + 2 * (a + 3)
    s.line(74, G - a, 74, G - a - 138, DARK, 5)
    s.poly([(77, G - a - 136), (77, G - a - 92), (128, G - a - 114)], '#cf4a3c', INK, 1.5)
    s.add(crate(bx, G - a, K, NEW), kit.person('oliver', bx + a / 2, G - 2 * a, 1.3, 1, 30), kit.person('alice', 330, G + 8, 1.38, 1, 46))
    s.save('02', lang, t['ship'])

    # 3: as high as its neighbour
    s = Sheet(700, 400)
    evening(s, G)
    s.add(cloud(180, 60))
    sun(s, X, G, K, 28, .5)
    at = stairs(s, X, G, K, gap=SHIP['hull'])
    s.add(kit.cat(at(5)[0] - 2, at(5)[1], .68, CAT), crate(150, G, K, NEW), kit.person('oliver', 150 + a / 2, G - a, 1.35, 1, 8), kit.person('alice', 320, G + 8, 1.38, 1, 46))
    s.save('03', lang, t['flat'])

    # 4: one more
    s = Sheet(700, 450)
    evening(s, 430)
    s.add(cloud(590, 70), cloud(110, 130, .7))
    X4, K4 = 120, .92
    sun(s, X4, 414, K4, 32, .62)
    at = stairs(s, X4, 414, K4, gap=SHIP['hull'])
    x, y = at(GAP)
    s.add(kit.cat(at(5)[0] - 2, at(5)[1], .88, CAT))
    s.add(f'<g transform="rotate(8 {x + 20} {y - 20})">{crate(x - CRATE * K4 / 2 + 10, y - 4, K4, NEW)}</g>', kit.person('oliver', x + 78, 442, 2.15, -1, 70), kit.person('alice', 612, 436, 1.6, -1, 30))
    s.save('04', lang, t['step'])

    # 5: the whole stair
    s = Sheet(700, 450)
    G5, K5 = 380, .9
    evening(s, G5, '#f9d9b0', '#8fbccb', glow=(600, 240))
    at = stairs(s, 90, G5, K5, top=True)
    s.add(kit.cat(at(7)[0] - 2, at(7)[1], .88, CAT))
    for n in STAIR:
        x = at(n)[0]
        s.rect(x - 17, G5 + 14, 34, 40, CREAM, DARK, 1.6, r=5)
        s.text(x, G5 + 44, str(n), size=28, bold=True)
    s.save('05', lang, t['whole'])

    # 6: down again
    s = Sheet(700, 450)
    evening(s, 430, '#5d6c8c', '#3f5874', '#86694a')
    for x, y in ((90, 60), (210, 110), (330, 44), (290, 150), (640, 50)):
        s.dot(x, y, '#f6ecc4', 2.6)
    at = stairs(s, 150, 430, 1.0, top=True)
    s.add(kit.cat(at(8)[0] + 2, at(8)[1], .95, CAT, -1))
    s.save('06', lang, t['down'])

    # 7: now you
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    s.rect(0, 262, 700, 68, '#dcb98a')
    s.line(0, 262, 700, 262, DARK, 2.5)
    for i, n in enumerate(TOWERS):
        x = 44 + 164 * i
        if n == 3:
            s.line(x, 276, x + 120, 276, INK, 2.5, dash='7 7')                     # how high it must be is the question
            continue
        for j in range(n):
            y, c = 262 - 42 * (j + 1), ('#3f78b5', '#cf4a3c', '#5f8f5b', '#edc03e')[(i + j) % 4]
            s.rect(x, y, 120, 40, c, INK, 2, r=5)
            s.rect(x + 104, y + 5, 15, 30, CREAM, INK, 1.2)
            s.line(x + 14, y + 2, x + 14, y + 38, INK, 1.2)
    s.save('07', lang, t['books'])


both(draw, TEXT)
