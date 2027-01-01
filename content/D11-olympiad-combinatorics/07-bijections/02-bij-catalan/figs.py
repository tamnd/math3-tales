"""The eight pictures of D11 7.2: climbs and wheels, drawn from the rows in sums.py."""
from math import cos, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import TWO_MORE, WHEEL, good, good_starts, heights, last_lowest, rows, turn

WET, UP, DOWN, TIN = '#7fb2d9', '#2f7d5b', '#b4442e', '#eceff1'
CLEANER = ('clara', dict(coat='#446', hair='#222'))
TEXT = {
    'en': dict(
        floor='floor, height 0', rung='rung', cards='three arrows up, two arrows down', order='in which order?', dry='dry', wet='wet', place='place', row='the row', wheel='the wheel', start='start',
        height='height', arrows='arrow', first='first round', second='second round', last='last moment at the lowest height', lifted='one rung higher', good='good', back='back at height 0', four='4 different rows', two='only 2 different rows',
        road=[('10 rows', 'two places of five'), ('Bend to wheels', '5 starts on each'), ('Climb twice', 'one rung up per round'), ('One good start', 'the last lowest step'), ('Divide', '10 ÷ 5 = 2')],
        titles=['A little man on the floor beside a ladder with rungs 1 to 4, and three arrows up and two arrows down',
                'Ten small climbs. Two of them stay above the floor', 'The row down, up, down, up, up, and the same arrows on a wheel with five places',
                'A climb of ten arrows, from height 0 over the lowest height -1 up to height 2. The last lowest moment of the first round has a ring',
                'Two wheels with five places and the five rows of each. One row of each wheel is good', 'Two wheels with two arrows up and two down, and the climb of each, which ends at height 0',
                'Five steps: ten rows, two wheels, two rounds, one good start, divide by five',
                'A wheel with four arrows up and two down, and its climb over two rounds. The places 3 and 4 have rings, and so have the last moments at the heights 0 and 1']),
    'vi': dict(
        floor='mặt sàn, độ cao 0', rung='bậc', cards='ba mũi tên lên, hai mũi tên xuống', order='theo thứ tự nào?', dry='khô', wet='ướt', place='vị trí', row='hàng', wheel='bánh xe', start='bắt đầu ở',
        height='độ cao', arrows='mũi tên', first='vòng thứ nhất', second='vòng thứ hai', last='lần cuối ở độ cao thấp nhất', lifted='cao hơn một bậc', good='tốt', back='lại về độ cao 0', four='4 hàng khác nhau', two='chỉ có 2 hàng khác nhau',
        road=[('10 hàng', 'hai trong năm vị trí'), ('Uốn thành bánh xe', 'mỗi bánh 5 chỗ bắt đầu'), ('Leo hai vòng', 'mỗi vòng cao thêm một bậc'), ('Một chỗ tốt', 'lần thấp nhất cuối cùng'), ('Chia', '10 ÷ 5 = 2')],
        titles=['Người tí hon đứng trên sàn, cạnh chiếc thang có các bậc 1 đến 4, và ba mũi tên lên, hai mũi tên xuống',
                'Mười lần leo nhỏ. Hai lần trong số đó luôn ở phía trên mặt sàn', 'Hàng xuống, lên, xuống, lên, lên, và các mũi tên ấy trên bánh xe có năm vị trí',
                'Một lần leo mười mũi tên, từ độ cao 0 qua độ cao thấp nhất -1 lên đến độ cao 2. Lần thấp nhất cuối cùng của vòng thứ nhất được khoanh tròn',
                'Hai bánh xe năm vị trí và năm hàng của mỗi bánh. Mỗi bánh xe có một hàng tốt', 'Hai bánh xe có hai mũi tên lên và hai mũi tên xuống, cùng lần leo của mỗi bánh, đều kết thúc ở độ cao 0',
                'Năm bước: mười hàng, hai bánh xe, leo hai vòng, một chỗ bắt đầu tốt, chia cho năm',
                'Bánh xe có bốn mũi tên lên và hai mũi tên xuống, và đường leo hai vòng. Vị trí 3 và 4 được khoanh tròn, lần cuối cùng ở độ cao 0 và 1 cũng vậy']),
}


def step(s, x, y, a, length=24, width=3):
    """One arrow up or down with its middle at (x, y)."""
    s.arrow(x, y + a * length / 2, x, y - a * length / 2, UP if a > 0 else DOWN, width)


def row(s, x, y, arrows, gap=24, length=20, width=2.6):
    for i, a in enumerate(arrows):
        step(s, x + i * gap, y, a, length, width)


def wheel(s, cx, cy, r, arrows, rings=(), numbers=True, length=32):
    n = len(arrows)
    s.ring(cx, cy, r, r, INK, 7, None)
    s.ring(cx, cy, r - 7, r - 7, GREY, 1.5, None)
    for k in range(n):
        spoke, mid = radians(-90 + 360 * (k + .5) / n), radians(-90 + 360 * k / n)
        s.line(cx + 12 * cos(spoke), cy + 12 * sin(spoke), cx + (r - 8) * cos(spoke), cy + (r - 8) * sin(spoke), GREY, 4)
        x, y = cx + .62 * r * cos(mid), cy + .62 * r * sin(mid)
        if k in rings:
            s.ring(x, y, length * .78, length * .78, ORANGE, 3, None)
        step(s, x, y, arrows[k], length, 3.5)
        if numbers:
            s.text(cx + (r + 18) * cos(mid), cy + (r + 18) * sin(mid) + 5, k + 1, size=16, bold=True)
    s.dot(cx, cy, INK, 11)


def climb(s, x0, y0, u, v, arrows, colour=INK, width=2.5, floor=True):
    h = heights(arrows)
    if floor:
        s.line(x0 - 6, y0, x0 + u * len(arrows) + 6, y0, WET, 5)
    for i in range(len(arrows)):
        s.line(x0 + i * u, y0 - h[i] * v, x0 + (i + 1) * u, y0 - h[i + 1] * v, colour, width)
    return h


def man(s, x, y):
    s.dot(x, y - 50, INK, 8)
    for x1, y1, x2, y2 in ((0, -42, 0, -18), (0, -18, -8, -2), (0, -18, 8, -2), (0, -36, -14, -28), (0, -36, 16, -46)):
        s.line(x + x1, y + y1, x + x2, y + y2, INK, 3)
    for d in (-9, 9):
        s.line(x + d - 4, y - 2, x + d + 5, y - 2, ORANGE, 5)


def challenge(t, num):
    s = Sheet(700, 330)
    s.rect(150, 14, 300, 296, TIN, GREY, 5, r=8)
    s.line(154, 268, 446, 268, WET, 7)
    for x in (270, 326):
        s.line(x, 266, x, 44, INK, 4)
    for k in range(1, 5):
        s.line(270, 268 - k * 50, 326, 268 - k * 50, INK, 4)
        s.text(340, 273 - k * 50, f"{t['rung']} {k}", at='start', size=15)
    man(s, 222, 265)
    s.text(300, 294, t['floor'], size=15, bold=True)
    s.add(kit.person(CLEANER, 74, 310, 1.15))
    for i, a in enumerate((1, 1, 1, -1, -1)):
        s.rect(470 + i * 43, 120, 38, 56, SAND, INK, 1.3, r=5)
        step(s, 489 + i * 43, 148, a, 34, 3.5)
    s.text(576, 98, t['cards'], size=14)
    s.text(576, 204, t['order'], size=15, bold=True)
    return s


def ten(t, num):
    s = Sheet(700, 400)
    for i, r in enumerate(rows(3, 2)):
        x, y = 26 + (i % 5) * 136, 108 + (i // 5) * 196
        ok = good(r)
        s.rect(x - 14, y - 96, 128, 178, '#fff6e6' if ok else 'none', ORANGE if ok else PALE, 3 if ok else 1.3, r=7)
        h = climb(s, x, y, 20, 22, r, ORANGE if ok else INK, 4 if ok else 2.3)
        for k, v in enumerate(h):
            if k and v <= 0:
                s.dot(x + k * 20, y - v * 22, DOWN, 4)
        row(s, x + 10, y + 64, r, 20)
    return s


def bent(t, num):
    s = Sheet(700, 300)
    s.text(150, 62, t['row'], size=17, bold=True)
    for i, a in enumerate(WHEEL):
        s.rect(40 + i * 46, 92, 42, 62, SAND, INK, 1.4, r=5)
        step(s, 61 + i * 46, 123, a, 36, 3.5)
        s.text(61 + i * 46, 178, i + 1, size=16, bold=True)
    s.arrow(292, 123, 366, 123, INK, 3)
    wheel(s, 508, 152, 108, WHEEL, length=38)
    s.text(326, 104, t['wheel'], size=17, bold=True)
    s.path('M634 78A146 146 0 0 1 652 176', 'none', BLUE, 3)
    s.arrow(653, 170, 650, 186, BLUE, 3)
    return s


def twice(t, num):
    s, x0, y0, u, v = Sheet(700, 372), 84, 220, 56, 46
    s.rect(x0, 44, 5 * u, 250, '#eef4fa')
    s.rect(x0 + 5 * u, 44, 5 * u, 250, '#fdf3e4')
    for h in range(-1, 4):
        s.line(x0, y0 - h * v, x0 + 10 * u, y0 - h * v, WET if h == 0 else '#cfcfca', 4 if h == 0 else 1)
        s.text(x0 - 14, y0 - h * v + 5, num(h), at='end', size=15)
    s.text(18, 30, t['height'], at='start', size=15)
    s.text(x0 + 2.5 * u, 66, t['first'], size=16, bold=True)
    s.text(x0 + 7.5 * u, 66, t['second'], size=16, bold=True)
    climb(s, x0, y0, u, v, WHEEL + WHEEL, INK, 4, False)
    k, low = last_lowest(WHEEL), min(heights(WHEEL))
    for m, h in enumerate(heights(WHEEL + WHEEL)):
        s.dot(x0 + m * u, y0 - h * v, INK, 5)
    s.ring(x0 + k * u, y0 - low * v, 15, 15, ORANGE, 4, None)
    s.ring(x0 + (k + 5) * u, y0 - (low + 1) * v, 15, 15, ORANGE, 2.5, '5 4')
    s.text(x0 + k * u + 24, y0 - low * v + 20, t['last'], at='start', size=15, bold=True)
    for m in range(10):
        s.text(x0 + (m + .5) * u, 318, m % 5 + 1, size=16, bold=True)
    s.text(x0 + 5 * u, 346, t['place'], size=15)
    return s


def both_wheels(t, num):
    s = Sheet(700, 440)
    for i, w in enumerate(((1, 1, 1, -1, -1), WHEEL)):
        cx, g = 175 + i * 350, good_starts(w)[0]
        wheel(s, cx, 126, 88, w, (g,), length=30)
        for k in range(5):
            y = 256 + k * 36
            if k == g:
                s.rect(cx - 126, y - 17, 252, 34, '#fff6e6', ORANGE, 3, r=6)
            s.text(cx - 114, y + 5, f"{t['start']} {k + 1}", at='start', size=15, bold=k == g)
            row(s, cx - 10, y, turn(w, k), 27, 21)
    return s


def equal(t, num):
    s = Sheet(700, 250)
    for i, w in enumerate(((1, 1, -1, -1), (1, -1, 1, -1))):
        cx = 90 + i * 350
        wheel(s, cx, 108, 66, w, numbers=False, length=25)
        x0, y0 = cx + 100, 150
        h = climb(s, x0, y0, 30, 36, w, INK, 3.5)
        s.dot(x0 + 4 * 30, y0 - h[-1] * 36, DOWN, 6)
        s.text(x0 + 60, y0 + 30, t['back'], size=15)
        s.text(cx + 80, 228, t['two' if i else 'four'], size=16, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def two_more(t, num):
    s, x0, y0, u, v, n = Sheet(700, 300), 268, 226, 33, 32, len(TWO_MORE)
    wheel(s, 112, 142, 84, TWO_MORE, good_starts(TWO_MORE), length=28)
    s.rect(x0, 34, n * u, 222, '#eef4fa')
    s.rect(x0 + n * u, 34, n * u, 222, '#fdf3e4')
    for h in range(6):
        s.line(x0, y0 - h * v, x0 + 2 * n * u, y0 - h * v, WET if h == 0 else '#cfcfca', 4 if h == 0 else 1)
        s.text(x0 - 12, y0 - h * v + 5, h, at='end', size=15)
    s.text(x0 - 12, 24, t['height'], at='end', size=15)
    s.text(x0 + n * u / 2, 24, t['first'], size=15, bold=True)
    s.text(x0 + 1.5 * n * u, 24, t['second'], size=15, bold=True)
    climb(s, x0, y0, u, v, TWO_MORE * 2, INK, 3.5, False)
    for m, h in enumerate(heights(TWO_MORE * 2)):
        s.dot(x0 + m * u, y0 - h * v, INK, 4.5)
        if m < 2 * n and m % n in good_starts(TWO_MORE):
            s.ring(x0 + m * u, y0 - h * v, 12, 12, ORANGE, 3, '5 4' if m > n else None)
    for m in range(2 * n):
        s.text(x0 + (m + .5) * u, 278, m % n + 1, size=15, bold=True)
    s.text(x0 - 12, 278, t['place'], at='end', size=15)
    return s


PICTURES = [challenge, ten, bent, twice, both_wheels, equal, road, two_more]


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip(PICTURES, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
