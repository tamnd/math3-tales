"""The six pictures of T1 10.7, drawn from the two sides, the orders, the doors and the race in sums.py."""
from math import cos, gcd, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import DOORS, PRIMES, leads

LIGHT, WAY = '#f6c945', '#e9e4d8'
TEXT = {
    'en': dict(
        sep=',', left='left: leaves 1', right='right: leaves 3', home='start and home', steps='steps', new='new part of 12', ahead='houses ahead',
        stone='stone', first='26,861', open='open', digit='last digit',
        road=[('Stone 21', 'right times right is left'), ('4N − 1', 'the right side goes on'), ('a² + 1', 'four steps: the left side'),
              ('The new part', 'n steps for each n'), ('Dirichlet', 'all open doors'), ('The race', 'equal shares, small lead')],
        titles=['A road with the stones 5, 9, 13, 17, 21 on the left side and 3, 7, 11, 15, 19 on the right. Lines join 21 with 3 and 7',
                'A dial with 13 marks. Arrows go from 1 to 5, to 12, to 8 and back to 1',
                'A clock. The hours 1, 5, 7 and 11 are orange and have the number 12',
                'Bars for the last digits. 1: 40, 3: 42, 7: 46, 9: 38, the digits 2 and 5 have 1 each',
                'A jagged line above zero up to stone 30,000, which falls just below zero at 26,861',
                'Six steps: stone 21, 4N − 1, a² + 1, the new part, Dirichlet, the race']),
    'vi': dict(
        sep='\u2009', left='bên trái: dư 1', right='bên phải: dư 3', home='xuất phát và về nhà', steps='bước', new='phần mới của 12', ahead='số nhà hơn',
        stone='mốc', first='26\u2009861', open='mở', digit='chữ số cuối',
        road=[('Mốc 21', 'phải nhân phải ra trái'), ('4N − 1', 'bên phải không hết'), ('a² + 1', 'bốn bước: bên trái'),
              ('Phần mới', 'n bước, với mọi n'), ('Dirichlet', 'mọi cửa mở'), ('Cuộc đua', 'phần bằng, hơn vài nhà')],
        titles=['Con đường có các mốc 5, 9, 13, 17, 21 bên trái và 3, 7, 11, 15, 19 bên phải. Hai đường nối 21 với 3 và 7',
                'Mặt số có 13 vạch. Các mũi tên đi từ 1 đến 5, đến 12, đến 8 rồi về 1',
                'Mặt đồng hồ. Các giờ 1, 5, 7 và 11 màu cam và mang số 12',
                'Các cột cho chữ số cuối. 1: 40, 3: 42, 7: 46, 9: 38, chữ số 2 và 5 mỗi số có 1',
                'Một đường răng cưa trên số 0 đến mốc 30 000, tụt xuống dưới 0 một chút ở 26 861',
                'Sáu bước: mốc 21, 4N − 1, a² + 1, phần mới, Dirichlet, cuộc đua']),
}


def house(s, x, y, w=26, wall=BLUE):
    h = w * .8
    s.poly([(x - w * .62, y - h), (x, y - h - w * .55), (x + w * .62, y - h)], fill=INK)
    s.rect(x - w / 2, y - h, w, h, wall)
    s.rect(x - w * .2, y - h * .72, w * .4, w * .4, LIGHT, INK, 1)


def sides(t, num):
    s = Sheet(700, 318)
    s.rect(20, 126, 660, 74, WAY, r=0)
    for y in (126, 200):
        s.line(20, y, 680, y, INK, 2)

    def x(m):
        return 40 + 27.5 * m
    for p in (3, 7):
        s.line(x(p), 206, x(21) - 6, 120, ORANGE, 2.5, '7 5')
    for m in range(3, 22, 2):
        up = m % 4 == 1
        if m in PRIMES:
            house(s, x(m), 100 if up else 258, 30, BLUE if up else ORANGE)
        s.dot(x(m), 112 if up else 214, INK, 5)
        s.text(x(m), 58 if up else 279, m, size=17, bold=m == 21) if m in PRIMES else s.text(x(m), 98 if up else 238, m, size=17, bold=m == 21)
    s.text(30, 26, t['left'], at='start', size=16, bold=True)
    s.text(30, 309, t['right'], at='start', size=16, bold=True)
    s.add(kit.person('oliver', 655, 112, .62, -1, 10))
    return s


def dancer(t, num):
    s, cx, cy, r = Sheet(700, 330), 350, 168, 118

    def at(m, k=1.):
        a = 2 * pi * m / 13
        return cx + k * r * sin(a), cy - k * r * cos(a)
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GREY}" stroke-width="2"/>')
    walk = [pow(5, k, 13) for k in range(5)]
    for k, (a, b) in enumerate(zip(walk, walk[1:])):
        (x1, y1), (x2, y2) = at(a, .96), at(b, .96)
        d = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
        s.arrow(x1, y1, x2 - (x2 - x1) * 10 / d, y2 - (y2 - y1) * 10 / d, BLUE, 3)
    for m in range(13):
        on = m in walk
        s.dot(*at(m), ORANGE if on else GREY, 8 if on else 5)
        x, y = at(m, 1.19)
        s.text(x, y + 6, m, size=18 if on else 15, bold=on)
    x, y = at(1, 1.19)
    s.text(x + 18, y + 6, t['home'], at='start', size=16)
    x, y = at(12, 1.19)
    s.text(x - 18, y + 6, '= −1', at='end', size=16)
    s.add(kit.cat(600, 312, .8, look=-1))
    s.line(520, 313, 680, 313, INK, 2)
    return s


def clock(t, num):
    s, cx, cy, r = Sheet(700, 316), 230, 158, 104
    s.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    for m in range(1, 13):
        k, a = 12 // gcd(m, 12), 2 * pi * m / 12
        new = k == 12
        s.dot(cx + r * sin(a), cy - r * cos(a), ORANGE if new else BLUE, 15)
        s.text(cx + r * sin(a), cy - r * cos(a) + 6, m, '#fff' if not new else INK, size=16, bold=True)
        s.text(cx + 1.33 * r * sin(a), cy - 1.33 * r * cos(a) + 6, k, size=16, bold=new)
    for i, k in enumerate((1, 2, 3, 4, 6, 12)):
        y = 56 + 40 * i
        s.text(480, y, f"{k} {t['steps']}" if k > 1 or t['steps'] != 'steps' else '1 step', at='end', size=16, bold=k == 12)
        for j, m in enumerate(m for m in range(1, 13) if 12 // gcd(m, 12) == k):
            s.dot(512 + 36 * j, y - 5, ORANGE if k == 12 else BLUE, 14)
            s.text(512 + 36 * j, y, m, INK if k == 12 else '#fff', size=15, bold=True)
    s.text(500, 288, t['new'], at='start', size=16, bold=True)
    return s


def doors(t, num):
    s = Sheet(700, 296)
    for c in range(10):
        x, h, ok = 30 + 65 * c, 3.6 * DOORS[c], gcd(c, 10) == 1
        s.rect(x, 40, 54, 196, SAND if ok else '#fff', INK, 1.5, 3, 1 if ok else .6)
        if h:
            s.rect(x + 9, 236 - h, 36, h, ORANGE if ok else GREY)
        if DOORS[c]:
            s.text(x + 27, 228 - h, DOORS[c], size=16, bold=True)
        s.text(x + 27, 259, c, size=18, bold=ok)
        if ok:
            s.text(x + 27, 30, t['open'], size=15)
    s.line(18, 236, 684, 236, INK, 2)
    s.text(350, 286, t['digit'], size=15)
    return s


def lead(t, num):
    s = Sheet(700, 300)

    def p(x, y):
        return 60 + x * .02, 232 - 6 * y
    for y in range(10, 31, 10):
        s.line(*p(0, y), *p(30000, y), PALE, 1)
    for y in range(0, 31, 10):
        s.text(50, p(0, y)[1] + 5, y, at='end', size=14)
    pts = leads(30_000)
    s.curve([p(q, d) for i, (q, d) in enumerate(pts) if i % 5 == 0 or q == 26_861], BLUE, 1.8)
    s.line(*p(0, 0), *p(30000, 0), INK, 2)
    for x in range(5000, 30_001, 5000):
        s.line(p(x, 0)[0], 232, p(x, 0)[0], 238, INK, 1.5)
        if x != 25_000:
            s.text(p(x, 0)[0], 256, f'{x:,}'.replace(',', t['sep']), size=14)
    x, y = p(26_861, -1)
    s.dot(x, y, ORANGE, 6)
    s.text(x, 262, t['first'], size=16, bold=True)
    s.text(60, 26, t['ahead'], at='start', size=15)
    s.text(350, 288, t['stone'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'], w=206)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((sides, dancer, clock, doors, lead, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
