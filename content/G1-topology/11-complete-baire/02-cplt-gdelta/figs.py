"""The six pictures of G1 11.2: doors, belts, tolls, bills and a castle for fractions."""
from itertools import pairwise
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import HALF, LIST, PIECE, TO_HALF, TO_ROOT, bill, radius, share

BAIRE = ('dealer', dict(coat='#4b6b62', hair='#4a3a2c'))
TEXT = {
    'en': dict(
        door='door', out='sent away at door 9', open='dashed edge: open', solid='solid edge: closed', shore='closed set F', belt=['door 1', 'door 2', 'door 4'],
        ditch='ditch', toll='toll', left='walk to 1/2', right='walk to √(1/2)', part='part of the door against 1/2', rest='way and all other doors', step='step',
        guest='π − 3', away='sent away at door 8',
        boxes=[('List of doors', 'each one is open'), ('Castle', 'who comes through all'), ('Bill', 'a toll at each door'),
               ('Complete ruler', 'no false promise'), ('Small regions', 'doors from the ruler'), ('Fractions only?', 'no answer yet')],
        titles=['Four open intervals round 1/2, each narrower than the one above. The guest 1/2 goes through all, another guest is stopped at door 9',
                'A pond with a solid edge and three wider belts round it with dashed edges',
                'A meadow with a dashed edge and a ditch round it. Four stops go to the ditch, and their tolls are 1, 2, 4 and 8',
                'Bars for the bills of five steps of two walks. On the left the part of the door against 1/2 is 0.125 each time, on the right it shrinks',
                'Doors 2, 8 and 32 of a castle for fractions, as strips with fewer and thinner intervals. The guest pi minus 3 is stopped at door 8',
                'Six steps: list of doors, castle, bill, complete ruler, small regions, fractions only']),
    'vi': dict(
        door='cửa số', out='bị mời về ở cửa số 9', open='nét đứt: tập mở', solid='nét liền: tập đóng', shore='tập đóng F', belt=['cửa số 1', 'cửa số 2', 'cửa số 4'],
        ditch='mương', toll='tiền qua cửa', left='đi tới 1/2', right='đi tới √(1/2)', part='phần của cửa chặn 1/2', rest='quãng đường và các cửa khác', step='bước',
        guest='π − 3', away='bị mời về ở cửa số 8',
        boxes=[('Danh sách cửa', 'cửa nào cũng mở'), ('Lâu đài', 'ai qua được tất cả'), ('Hóa đơn', 'mỗi cửa thu một ít'),
               ('Thước đầy đủ', 'không hẹn hão'), ('Các vùng nhỏ', 'từ thước dựng ra cửa'), ('Chỉ phân số?', 'chưa có câu trả lời')],
        titles=['Bốn khoảng mở quanh 1/2, khoảng dưới hẹp hơn khoảng trên. Vị khách 1/2 qua được tất cả, một vị khác bị chặn ở cửa số 9',
                'Cái ao có mép nét liền và ba vành đai rộng hơn bao quanh, mép nét đứt',
                'Bãi cỏ có mép nét đứt và con mương bao quanh. Bốn chặng đi về phía mương, tiền qua cửa là 1, 2, 4 và 8',
                'Các cột cho hóa đơn của năm bước trong hai chuyến đi. Bên trái, phần của cửa chặn 1/2 luôn là 0,125, bên phải thì nhỏ dần',
                'Cửa số 2, 8 và 32 của lâu đài cho phân số, vẽ thành các dải có khoảng ngày càng ít và hẹp. Vị khách pi trừ 3 bị chặn ở cửa số 8',
                'Sáu bước: danh sách cửa, lâu đài, hóa đơn, thước đầy đủ, các vùng nhỏ, chỉ phân số']),
}


def doors(t, num):
    s, x0, wide = Sheet(700, 350), 110, 540
    X = lambda x: x0 + x * wide
    rows = (3, 5, 9, 30)  # the guest at .62 is .12 away, so 1/8 lets him in and 1/9 does not
    guest = .62
    for i, n in enumerate(rows):
        y = 30 + i * 62
        s.rect(X(0), y, wide, 34, PALE, opacity=.55)
        a, b = X(.5 - 1 / n), X(.5 + 1 / n)
        s.rect(a, y, b - a, 34, BLUE, opacity=.22)
        for x in (a, b):
            s.line(x, y - 3, x, y + 37, BLUE, 2.5, '5 5')
        s.text(x0 - 14, y + 23, f"{t['door']} {n}", at='end', size=15)
    s.line(X(.5), 18, X(.5), 280, ORANGE, 3)
    s.line(X(guest), 18, X(guest), 150, GREY, 2.5)
    s.dot(X(.5), 18, ORANGE, 7)
    s.dot(X(guest), 18, GREY, 7)
    s.line(X(guest) - 8, 150, X(guest) + 8, 150, INK, 3.5)
    s.text(X(guest) + 16, 176, t['out'], at='start', size=15)
    s.line(X(0), 290, X(1), 290, INK, 2.5)
    for x, w in ((0, '0'), (.5, '1/2'), (1, '1')):
        s.line(X(x), 284, X(x), 296, INK, 2)
        s.text(X(x), 316, w, size=15, bold=x == .5)
    s.line(x0, 338, x0 + 44, 338, BLUE, 2.5, '5 5')
    s.text(x0 + 54, 343, t['open'], at='start', size=15)
    return s


POND = [(-95, 18), (-40, -45), (60, -38), (110, 10), (40, 52)]  # a convex pond, against the clock on the sheet


def belt(points, r):
    """The path of all places at the distance r from a convex polygon: straight sides and round corners."""
    n, d = len(points), ''
    for i in range(n):
        (x, y), (u, v) = points[i], points[(i + 1) % n]
        length = hypot(u - x, v - y)
        nx, ny = (v - y) / length * r, -(u - x) / length * r
        d += f"{f'A{r} {r} 0 0 1 ' if i else 'M'}{x + nx:.1f} {y + ny:.1f}L{u + nx:.1f} {v + ny:.1f}"
    (x, y), (u, v) = points[0], points[1]
    length = hypot(u - x, v - y)
    return d + f'A{r} {r} 0 0 1 {x + (v - y) / length * r:.1f} {y - (u - x) / length * r:.1f}Z'


def belts(t, num):
    s = Sheet(700, 360)
    pts = [(310 + x, 178 + y) for x, y in POND]
    for k in (1, 2, 4):
        r = 112 / k
        s.path(belt(pts, r + 14), fill=BLUE, stroke=BLUE, width=2, opacity=.06, extra='stroke-dasharray="7 6"')
    s.path(belt(pts, 14), fill=BLUE, stroke=BLUE, width=3.5, opacity=.35)
    s.text(312, 184, t['shore'], bold=True)
    for i, k in enumerate((1, 2, 4)):
        s.text(322, 136 - 14 - 112 / k + 19, t['belt'][i], size=14)
    s.line(508, 312, 552, 312, BLUE, 3.5)
    s.text(560, 317, t['solid'], at='start', size=14)
    s.line(508, 338, 552, 338, BLUE, 2, '7 6')
    s.text(560, 343, t['open'], at='start', size=14)
    return s


def shore(a):
    """The crooked edge of the meadow, in the direction a (radians)."""
    r = 150 + 16 * sin(3 * a + .6) + 9 * cos(5 * a)
    return 300 + 1.55 * r * cos(a), 185 - .93 * r * sin(a)


EDGE = [shore(radians(a / 2)) for a in range(720)]


def far(x, y):
    return min(hypot(x - u, y - v) for u, v in EDGE)


def meadow(t, num):
    s, unit = Sheet(700, 370), 104
    s.poly(EDGE, '#cfe0f1', '#cfe0f1', 34)
    s.poly(EDGE, '#eef3e6')
    s.add(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in EDGE)}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="7 6"/>')
    stops, x = [], 330.0
    for toll in (1, 2, 4, 8):
        while far(x, 190 - (x - 330) * .12) > unit / toll:
            x += .1
        stops.append((x, 190 - (x - 330) * .12, toll))
    s.line(*stops[0][:2], *stops[-1][:2], ORANGE, 2)
    for x, y, toll in stops:
        s.dot(x, y, ORANGE, 6 if toll < 8 else 5)
        s.text(x + {8: -4, 4: -7}.get(toll, 0), y - 13, str(toll), bold=True, size=15)
    s.text(stops[1][0] - 60, stops[0][1] + 34, t['toll'] + ': 1, 2, 4, 8', size=15)
    s.add(kit.person(BAIRE, stops[0][0] - 24, stops[0][1] + 4, .62, 1))
    s.text(640, 300, t['ditch'], size=15)
    s.line(604, 292, 486, 262, GREY, 1.5)
    s.line(20, 352, 64, 352, BLUE, 2.5, '7 6')
    s.text(74, 357, t['open'], at='start', size=14)
    return s


def bills(t, num):
    s, y0, v = Sheet(700, 372), 290, 260
    s.rect(80, 14, 16, 16, ORANGE)
    s.text(104, 27, t['part'], at='start', size=14)
    s.rect(370, 14, 16, 16, BLUE, opacity=.35)
    s.text(394, 27, t['rest'], at='start', size=14)
    for h in (0, .25, .5, .75):
        s.line(56, y0 - h * v, 690, y0 - h * v, PALE if h else INK, 1.2 if h else 2)
        s.text(48, y0 - h * v + 5, num(h), GREY, at='end', size=14)
    for side, stops in enumerate((TO_HALF, TO_ROOT)):
        left = 74 + side * 320
        for k, (a, b) in enumerate(pairwise(stops)):
            x, whole, door = left + k * 57, bill(a, b), share(HALF, a, b)
            s.rect(x, y0 - whole * v, 40, whole * v, BLUE, opacity=.35)
            s.rect(x, y0 - door * v, 40, door * v, ORANGE)
            s.text(x + 20, y0 - whole * v - 7, num(whole, 3), size=14)
            s.text(x + 20, y0 + 20, str(k + 1), size=15)
        s.text(left + 134, y0 + 44, t['step'], size=14)
        s.text(left + 134, y0 + 70, t['left' if side == 0 else 'right'], bold=True)
    return s


def castle(t, num):
    s, x0, wide = Sheet(700, 300), 100, 560
    X = lambda x: x0 + float(x) * wide
    for i, n in enumerate((2, 8, 32)):
        y = 50 + i * 66
        s.rect(X(0), y, wide, 34, PALE, opacity=.55)
        for k, q in enumerate(LIST[:40]):
            r = float(radius(n, k + 1))
            a, b = max(0, float(q) - r), min(1, float(q) + r)
            if (b - a) * wide > .4:
                s.rect(X(a), y, max(1.6, (b - a) * wide), 34, '#e09a5a')
        s.text(x0 - 12, y + 23, f"{t['door']} {n}", at='end', size=15)
    s.line(X(PIECE), 34, X(PIECE), 116, INK, 2.5)
    s.line(X(PIECE) - 8, 116, X(PIECE) + 8, 116, INK, 3.5)
    s.text(X(PIECE), 26, t['guest'], bold=True, size=15)
    s.text(X(PIECE) + 14, 107, t['away'], at='start', size=14)
    s.line(X(0), 238, X(1), 238, INK, 2.5)
    for q in LIST[:7]:
        s.line(X(q), 232, X(q), 244, INK, 2)
        s.text(X(q), 264, str(q), size=15)
    return s


def way(t, num):
    s = Sheet(700, 204)
    s.road(t['boxes'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((doors, belts, meadow, bills, castle, way)):
        make(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
