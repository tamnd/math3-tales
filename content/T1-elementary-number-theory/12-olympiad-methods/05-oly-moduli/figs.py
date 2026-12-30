"""The eight pictures of T1 12.5: the bench, the cubes on the wheel of 7, the disc, six wheels, the cut cube, the rows of nine, the powers of 2 and the road."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import CUBES7, DARK9, TWOS, WHEELS, reach

TEXT = {
    'en': dict(
        dice='1,732 dice', far='1,003 = 9 · 111 + 4', edge='edge x', stop='place of x³', gap='gap', bolt='bolt', two='two cubes reach', wheel='wheel of', slabs='3 slabs: 27', rods='3 rods: 9', one='1 left', cube='cube: 27', sum='64 = 9 · 7 + 1',
        never='never three cubes', last='found in 2019', road=[('Three dice over', 'the tray stops at 3'), ('Cubes stop at 0, 1, 6', 'seven edges speak for all'), ('A gap', 'two cubes: not 3, not 4'),
              ('Choose the wheel', '7 and 9, but not 10'), ('Never a yes', '1,730 passes and fails'), ('A handle', 'x is even, so split')],
        titles=['A gear cutter with red hair and a wheel of seven teeth, a tray of dice, a large cube and a small wall of four dice with a cat behind it',
                'Two rows with the numbers 0 to 6. Arrows lead from 0 to 0, from 1, 2 and 4 to 1, and from 3, 5 and 6 to 6',
                'A disc with seven places. The places 0, 1, 2, 5 and 6 have a pin, 3 and 4 have none, and a bolt stands at 3',
                'Six rows of places for the wheels of 5, 7, 9, 10, 11 and 13 with the places of the cubes marked',
                'A cube of 64 dice in four kinds of pieces: 27, three slabs of 9, three rods of 3 and one die',
                'The numbers 1 to 99 in rows of nine. The columns of the remainders 4 and 5 are dark, 33 and 42 are marked',
                'A line with 2, 4, 8, 16, 32 and the distances 2, 4, 8, 16',
                'Six steps from three dice left over to the splitting of an equation']),
    'vi': dict(
        dice='1732 viên', far='1003 = 9 · 111 + 4', edge='cạnh x', stop='chỗ dừng của x³', gap='khe hở', bolt='then cửa', two='hai khối đến được', wheel='bánh xe', slabs='3 tấm: 27', rods='3 thanh: 9', one='lẻ 1', cube='khối: 27', sum='64 = 9 · 7 + 1',
        never='không là tổng ba lập phương', last='tìm ra năm 2019', road=[('Thừa ba viên', 'cái khay dừng ở 3'), ('Khối dừng ở 0, 1, 6', 'bảy cạnh nói thay tất cả'), ('Khe hở', 'hai khối: không 3, không 4'),
              ('Chọn bánh xe', '7 và 9, đừng lấy 10'), ('Chẳng nói được có', '1730 lọt qua, vô nghiệm'), ('Tay nắm', 'x chẵn thì tách được')],
        titles=['Bà thợ tóc đỏ cầm bánh xe bảy răng, khay xúc xắc, một khối to và bức vách bốn viên có con mèo phía sau',
                'Hai hàng số từ 0 đến 6. Mũi tên đi từ 0 về 0, từ 1, 2, 4 về 1, từ 3, 5, 6 về 6',
                'Chiếc đĩa bảy chỗ. Các chỗ 0, 1, 2, 5, 6 có chốt, 3 và 4 thì không, then cửa đứng ở chỗ số 3',
                'Sáu hàng chỗ của các bánh xe 5, 7, 9, 10, 11 và 13, có đánh dấu chỗ dừng của các lập phương',
                'Khối 64 viên chia thành bốn loại mảnh: 27 viên, ba tấm 9 viên, ba thanh 3 viên và một viên',
                'Các số từ 1 đến 99 xếp hàng chín. Hai cột có số dư 4 và 5 màu tối, 33 và 42 được đánh dấu',
                'Đường thẳng có 2, 4, 8, 16, 32 với các khoảng cách 2, 4, 8, 16',
                'Sáu bước từ ba viên thừa đến việc tách một phương trình']),
}
BRASS = ('#e9c46a', '#d9a93f', '#b98528')
TINT = {'blue': ('#a9c8ea', '#7fabdc', '#5687c0'), 'sand': ('#f3e6c4', '#e3cf9c', '#c8ae72'), 'red': ('#f2b27a', '#e58a3a', '#c06a1c')}


def block(s, x, y, a, b, c, u, tone=BRASS, lines=True):
    """A block of a by b by c dice; (x, y) is its lower front corner, the depth goes up to the right."""
    dx, dy = u * .5, u * .34
    top, front, side = tone
    s.path(f'M{x} {y}H{x + a * u}V{y - c * u}H{x}Z', fill=front, stroke=INK, width=1)
    s.path(f'M{x} {y - c * u}l{b * dx} {-b * dy}h{a * u}l{-b * dx} {b * dy}Z', fill=top, stroke=INK, width=1)
    s.path(f'M{x + a * u} {y}l{b * dx} {-b * dy}v{-c * u}l{-b * dx} {b * dy}Z', fill=side, stroke=INK, width=1)
    if lines:
        d = ''.join(f'M{x + i * u} {y}V{y - c * u}l{b * dx} {-b * dy}' for i in range(1, a))
        d += ''.join(f'M{x} {y - k * u}H{x + a * u}l{b * dx} {-b * dy}' for k in range(1, c))
        d += ''.join(f'M{x + j * dx} {y - c * u - j * dy}h{a * u}v{c * u}' for j in range(1, b))
        s.path(d, 'none', INK, .6, .6)


def gear(s, x, y, r, n=7):
    pts = []
    for k in range(n):
        for a, q in ((-.22, r), (-.12, r * 1.24), (.12, r * 1.24), (.22, r)):
            w = 2 * pi * (k + a) / n
            pts.append((x + q * sin(w), y - q * cos(w)))
    s.poly(pts, fill=BRASS[1], stroke=INK, width=1.5)
    s.dot(x, y, INK, 4)


def bench(t, num):
    s = Sheet(700, 292)
    s.rect(0, 268, 700, 18, '#c9a36f')
    s.rect(150, 170, 190, 12, '#a97b4b', INK, 1.2)
    for x in (164, 316):
        s.rect(x, 182, 10, 86, '#a97b4b', INK, 1.2)
    s.add(kit.person(('nell', dict(h=148, coat='#4d6a78', hair='#b5432c')), 80, 268, 1.35, 1, 20))
    gear(s, 164, 98, 22)
    block(s, 212, 170, 5, 3, 2, 17)
    s.text(276, 196 + 8, t['dice'], size=15)
    block(s, 384, 268, 12, 12, 12, 11.5)
    s.add(kit.cat(636, 262, .9, look=-1))
    block(s, 606, 268, 2, 0, 2, 20)
    s.text(452, 78, '12 · 12 · 12', size=15)
    s.text(640, 196, '2 · 2 · 1', size=15)
    return s


def arrows(t, num):
    s, x0, u = Sheet(700, 232), 186, 76
    for y, words in ((40, t['edge']), (188, t['stop'])):
        s.text(142, y + 6, words, at='end', size=16)
    for x, y in enumerate(CUBES7):
        s.arrow(x0 + x * u, 60, x0 + y * u, 166, ORANGE, 2.5)
    for v in range(7):
        s.cell(x0 + v * u - 22, 22, 44, 36, v, BLUE, .15)
        good = v in CUBES7
        s.cell(x0 + v * u - 22, 170, 44, 36, v, ORANGE if good else GREY, .45 if good else .08, INK if good else GREY, bold=good)
    return s


def disc(t, num):
    s, cx, cy, r, ok = Sheet(700, 312), 250, 172, 104, reach(3, 2, 7)
    s.ring(cx, cy, r + 22, r + 22, INK, 2, dash='')
    s.dot(cx, cy, BRASS[0], r + 21)
    s.dot(cx, cy, '#fff', 30)
    for v in range(7):
        a = 2 * pi * (v - 3) / 7
        x, y = cx + r * sin(a), cy - r * cos(a)
        good = v in ok
        s.dot(x, y, INK if good else GREY, 19)
        s.dot(x, y, ORANGE if good else '#fff', 17.5)
        s.text(cx + (r - 34) * sin(a), cy - (r - 34) * cos(a) + 6, v, bold=True, size=18)
    s.rect(cx - 9, 6, 18, 66, '#7b8794', INK, 1.5, r=3)
    s.text(cx + 24, 24, t['bolt'], at='start')
    s.dot(440, 130, INK, 13)
    s.dot(440, 130, ORANGE, 11.5)
    s.text(464, 136, f"{t['two']}: 0, 1, 2, 5, 6", at='start')
    s.dot(440, 176, GREY, 13)
    s.dot(440, 176, '#fff', 11.5)
    s.text(464, 182, f"{t['gap']}: 3, 4", at='start')
    return s


def wheels(t, num):
    s, x0, u = Sheet(700, 272), 142, 36
    for i, (m, good) in enumerate(WHEELS.items()):
        y = 12 + i * 42
        few = len(good) < m
        s.text(124, y + 22, f"{t['wheel']} {m}", at='end', bold=few)
        for v in range(m):
            s.cell(x0 + v * u, y, 31, 32, v, ORANGE if v in good else GREY, (.5 if few else .22) if v in good else .08, INK if v in good else GREY)
        s.text(690, y + 22, f'{len(good)}/{m}', at='end', bold=few)
    return s


def cut(t, num):
    s, u = Sheet(700, 292), 24
    block(s, 30, 226, 4, 4, 4, u, TINT['blue'])
    s.text(94, 262, '4 · 4 · 4', size=16)
    s.arrow(196, 150, 240, 150, INK, 2.5)
    x, y = 270, 226
    block(s, x, y, 3, 3, 3, u, TINT['blue'])
    s.text(x + 44, 262, t['cube'], size=15)
    x = 398
    block(s, x, y, 3, 3, 1, u, TINT['sand'])
    block(s, x, y - 62, 3, 3, 1, u, TINT['sand'])
    block(s, x, y - 124, 3, 3, 1, u, TINT['sand'])
    s.text(x + 50, 262, t['slabs'], size=15)
    x = 526
    for k in range(3):
        block(s, x, y - 44 * k, 3, 1, 1, u, TINT['sand'])
    s.text(x + 42, 262, t['rods'], size=15)
    block(s, 642, y, 1, 1, 1, u, TINT['red'])
    s.text(656, 262, t['one'], size=15, bold=True)
    s.text(690, 30, t['sum'], at='end', bold=True)
    return s


def nines(t, num):
    s, x0, w, h = Sheet(700, 402), 24, 48, 32
    for n in range(1, 100):
        i, j = divmod(n - 1, 9)
        dark, late = n % 9 in DARK9, n in (33, 42)
        x, y = x0 + j * w, 34 + i * h
        s.cell(x, y, 43, 27, n, INK if dark else ORANGE if late else BLUE, .75 if dark else .8 if late else .12, '#fff' if dark else INK, bold=late)
    for j in range(9):
        s.text(x0 + j * w + 21, 24, (j + 1) % 9, ORANGE if (j + 1) % 9 in DARK9 else GREY, size=15, bold=(j + 1) % 9 in DARK9)
    s.rect(464, 100, 28, 22, INK, r=4, opacity=.75)
    s.text(499, 116, t['never'], at='start', size=15)
    s.rect(464, 140, 28, 22, ORANGE, r=4, opacity=.8)
    s.text(499, 156, t['last'], at='start', size=15)
    s.text(464, 24, t['far'], at='start', size=16)
    return s


def ladder(t, num):
    s, x0, u, y = Sheet(700, 172), 24, 20, 96
    s.line(x0, y, x0 + 33 * u, y, INK, 2)
    for a, b in zip(TWOS[:4], TWOS[1:5], strict=True):
        near = b - a == 2
        xa, xb = x0 + a * u, x0 + b * u
        s.path(f'M{xa} {y - 12}Q{(xa + xb) / 2} {y - 34 - (b - a) * 2.4} {xb} {y - 12}', 'none', ORANGE if near else GREY, 3 if near else 2)
        s.text((xa + xb) / 2, y - 30 - (b - a) * 1.2, b - a, ORANGE if near else GREY, bold=near, size=17)
    for v in TWOS[:5]:
        s.dot(x0 + v * u, y, ORANGE if v < 5 else BLUE, 8)
        s.text(x0 + v * u, y + 32, v, bold=True, size=18)
    s.text(676, 160, '4 − 2 = 2', at='end', size=16)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (bench, arrows, disc, wheels, cut, nines, ladder, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
