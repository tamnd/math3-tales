"""The seven pictures of D1 4.2: the empty line, ten in three holes, the ceiling, dealt peas, Saturday night, ten bags in a ring, and the road."""
from math import ceil, cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import EVEN, NIGHT, RING, M, N, threes

WOOD, STRAW, FEATHER = '#ead9b5', '#d9b65a', '#8fa3b5'
GURRISK = ('edmund', dict(h=108, coat='#8a6a4a', hair='#b9b4aa'))
TEXT = {
    'en': dict(
        form=('9 bowls', 'How many places?', 'at least two'), guests='100 guests', full='full at 9', tenth='the tenth', average='average', hole='hole', kg='{} kg',
        road=[('Suppose less', 'at most 11 in each hole'), ('Add up', '9 times 11 is only 99'), ('The promise', 'some hole has 12 or more'),
              ('An arrangement', 'dealt out: 12 and 11'), ('Best promise', '13 cannot be promised'), ('Averages', 'one is at least average')],
        titles=['Gurrisk holds an order form for nine bowls. Beside him are a hundred pigeons in ten rows of ten and a wall with nine holes',
                'Three holes with three pigeons each hold nine. The tenth pigeon goes to the third hole, which then has four',
                'A line of numbers. From 3.33 an arrow goes up to 4, from 11.11 an arrow goes up to 12, and 11 is its own ceiling',
                'Nine columns of peas: hole 1 has twelve and the holes 2 to 9 have eleven. The dashed line of the average is a little above eleven',
                'Nine columns with 14, 12, 9, 13, 12, 12, 13, 8 and 7 pigeons. Six of them are higher than the dashed line of the average',
                'Ten bags in a ring in the order 10, 1, 4, 9, 5, 3, 7, 8, 2, 6. The bags 4, 9 and 5 are joined and weigh 18 kilos together',
                'Six boxes: suppose less, add up, the promise, an arrangement, best promise, averages']),
    'vi': dict(
        form=('9 cái bát', 'Bát mấy chỗ?', 'ít nhất hai'), guests='100 khách', full='chín con là đầy', tenth='con thứ mười', average='trung bình', hole='ô', kg='{} kg',
        road=[('Giả sử ít hơn', 'mỗi ô nhiều nhất 11 con'), ('Cộng lại', '9 lần 11 mới được 99'), ('Lời hứa', 'có ô từ 12 con trở lên'),
              ('Một cách xếp', 'chia lần lượt: 12 và 11'), ('Lời hứa tốt nhất', 'không thể hứa 13'), ('Số trung bình', 'có ô ít nhất bằng mức ấy')],
        titles=['Ông Gurrisk cầm phiếu đặt mua chín cái bát. Bên cạnh là một trăm con bồ câu xếp thành mười hàng, mỗi hàng mười con, và bức tường có chín ô',
                'Ba ô, mỗi ô ba con, chứa chín con. Con thứ mười vào ô thứ ba, và ô ấy có bốn con',
                'Một trục số. Từ 3,33 mũi tên đi lên 4, từ 11,11 mũi tên đi lên 12, còn 11 là trần của chính mình',
                'Chín cột hạt đậu: ô 1 có mười hai hạt, các ô từ 2 đến 9 có mười một hạt. Đường nét đứt của số trung bình cao hơn mười một một chút',
                'Chín cột với 14, 12, 9, 13, 12, 12, 13, 8 và 7 con bồ câu. Sáu cột cao hơn đường nét đứt của số trung bình',
                'Mười bao xếp thành vòng theo thứ tự 10, 1, 4, 9, 5, 3, 7, 8, 2, 6. Ba bao 4, 9 và 5 được nối với nhau, cả ba nặng 18 kg',
                'Sáu khung: giả sử ít hơn, cộng lại, lời hứa, một cách xếp, lời hứa tốt nhất, số trung bình']),
}


def pigeon(s, x, y, k=1.0, colour=FEATHER, look=1):
    """A pigeon that stands at (x, y)."""
    s.add(f'<g transform="translate({x} {y}) scale({k * look} {k})"><path d="M-3 -6V0M4 -6V0" stroke="{ORANGE}" stroke-width="2"/>'
          f'<path d="M-15 -14 L-31 -9 L-28 -18 Z" fill="{colour}" stroke="{INK}"/><ellipse cx="0" cy="-15" rx="17" ry="11" fill="{colour}" stroke="{INK}"/>'
          f'<path d="M-13 -16 Q0 -26 7 -13 Q-3 -7 -13 -16Z" fill="#fff" fill-opacity=".45" stroke="{INK}" stroke-width=".8"/>'
          f'<path d="M21 -31 l9 3 l-9 3 Z" fill="{STRAW}" stroke="{INK}" stroke-width=".8"/><circle cx="15" cy="-28" r="8" fill="{colour}" stroke="{INK}"/><circle cx="17" cy="-29.5" r="1.5" fill="{INK}"/></g>')


def form(t, num):
    s = Sheet(700, 330)
    s.add(kit.person(GURRISK, 70, 300, 1.35, 1, 25))
    s.rect(132, 40, 158, 118, '#fff', INK, 1.4, r=4)
    s.text(211, 68, t['form'][0], bold=True)
    s.text(211, 96, t['form'][1])
    s.text(211, 132, t['form'][2], '#8a6a4a', italic=True)
    s.line(150, 140, 272, 140, GREY, 1.2)
    s.line(166, 126, 258, 126, ORANGE, 2)
    for k in range(M):
        pigeon(s, 318 + k % 10 * 20.5, 62 + k // 10 * 24, .42)
    s.text(410, 312, t['guests'], bold=True)
    s.rect(536, 72, 150, 150, WOOD, INK, 1.6, r=6)
    for k in range(9):
        s.dot(561 + k % 3 * 50, 97 + k // 3 * 50, '#5a4632', 19)
    s.text(611, 262, '?', ORANGE, size=30, bold=True)
    return s


def three(t, num):
    s = Sheet(700, 190)
    for k in range(3):
        x = 22 + k * 170
        s.rect(x, 40, 158, 92, WOOD, INK, 1.5, r=24)
        s.text(x + 79, 28, '3 + 1 = 4' if k == 2 else 3, bold=True)
        for j in range(3):
            pigeon(s, x + 32 + j * 48, 122, .85)
    pigeon(s, 610, 122, 1, '#e9a15f', -1)
    s.arrow(574, 100, 532, 88, ORANGE, 2.5)
    s.text(610, 152, t['tenth'])
    s.size(22, 154, 520, 154, t['full'])
    return s


def ceiling(t, num):
    s = Sheet(700, 190)
    for x0, first, unit, values in ((30, 2, 120, (10 / 3,)), (380, 11, 240, (100 / 9, 11.0))):
        s.line(x0, 130, x0 + 290, 130)
        for k in range(240 // unit + 1):
            x = x0 + 25 + k * unit
            s.line(x, 122, x, 138)
            s.text(x, 162, first + k)
        for v in values:
            x = x0 + 25 + (v - first) * unit
            s.dot(x, 130, BLUE, 6)
            if v == int(v):
                s.text(x, 60, f'⌈{int(v)}⌉ = {int(v)}', bold=True)
                s.line(x, 72, x, 116, ORANGE, 2.5)
                s.poly([(x, 122), (x - 6, 109), (x + 6, 109)], ORANGE)
                continue
            s.text(x + (10 if first == 11 else 0), 112, num(v), BLUE, bold=True)
            top = x0 + 25 + (ceil(v) - first) * unit
            s.path(f'M{x} 92 Q{(x + top) / 2:.0f} 40 {top - 3} 112', stroke=ORANGE, width=2.5)
            s.poly([(top, 121), (top - 9, 108), (top + 4, 107)], ORANGE)
            s.text(top, 60, f'⌈{num(v)}⌉ = {ceil(v)}', bold=True, at='middle')
    return s


def columns(s, row, t, num, colour):
    x0, base, u = 62, 262, 16
    for k, n in enumerate(row):
        x = x0 + k * 58
        s.rect(x, base - n * u, 42, n * u, colour(n), INK, 1.2, r=2, opacity=.85)
        for j in range(1, n):
            s.line(x, base - j * u, x + 42, base - j * u, '#fff', 1)
        s.text(x + 21, base - n * u - (12 if n == M // N else 7), n, bold=True)
        s.text(x + 21, base + 21, k + 1)
    s.text(x0 - 14, base + 21, t['hole'], at='end')
    s.line(x0 - 12, base, x0 + 9 * 58 - 4, base)
    y = base - M / N * u
    s.line(x0 - 12, y, x0 + 9 * 58 - 4, y, INK, 2, '7 5')
    s.text(x0 + 9 * 58 + 4, y - 3, t['average'], at='start', size=15)
    s.text(x0 + 9 * 58 + 4, y + 16, num(M / N), at='start', size=15, bold=True)


def peas(t, num):
    s = Sheet(700, 295)
    columns(s, EVEN, t, num, lambda n: ORANGE if n > 11 else STRAW)
    return s


def night(t, num):
    s = Sheet(700, 295)
    columns(s, NIGHT, t, num, lambda n: ORANGE if n > M / N else FEATHER)
    return s


def ring(t, num):
    s = Sheet(700, 330)
    at = [(350 + 200 * sin(2 * pi * k / 10), 172 - 118 * cos(2 * pi * k / 10)) for k in range(10)]
    s.ring(350, 172, 200, 118)
    first = 2
    s.poly([at[first + j] for j in range(3)], stroke=ORANGE, width=9, closed=False)
    for k, (x, y) in enumerate(at):
        on, r = first <= k < first + 3, 15 + RING[k] * 1.3
        s.path(f'M{x - r:.1f} {y + r * .8:.1f}Q{x - r * 1.15:.1f} {y - r * .5:.1f} {x - r * .3:.1f} {y - r * .75:.1f}L{x - r * .45:.1f} {y - r * 1.1:.1f}H{x + r * .45:.1f}L{x + r * .3:.1f} {y - r * .75:.1f}Q{x + r * 1.15:.1f} {y - r * .5:.1f} {x + r:.1f} {y + r * .8:.1f}Z',
               '#f3d9b0' if on else WOOD, INK, 1.4)
        s.text(x, y + 9, RING[k], bold=True, size=18)
    a, b, c = RING[first:first + 3]
    assert a + b + c == threes(RING)[first] == 18
    s.text(350, 170, f'{a} + {b} + {c} = {a + b + c}', bold=True, size=20)
    s.text(350, 196, t['kg'].format(18), size=16)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((form, three, ceiling, peas, night, ring, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
