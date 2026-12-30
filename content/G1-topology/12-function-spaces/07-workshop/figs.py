"""The four pictures of the workshop of G1 Chapter 12: the glass strip, the towel, the telephone and the kitchen door."""
from fractions import Fraction as F

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import SECRET, SPOON, STRIP, corners, mountain, power, shrink, towel

GLASS, EDGE, CLOTH, WOOD = '#cfe6f2', '#6fa5c2', '#c2410c', '#c98f62'
TEXT = {
    'en': dict(rows=['x/n', 'xⁿ', 'xⁿ up to 0.9', 'mountain'], pushes=['after 1 push', 'after 3 pushes', 'after 5 pushes'], place='30 cm', spoon='spoon',
               line='your line', zigzag='zigzag', words=['up', 'up', 'level', 'down'], flat=['level'] * 4, spring='spring', now='now', two='2 cm',
               titles=['Four squares with the third machine of each row and a strip of glass round the limit. All four machines still look out',
                       'Three side views of a towel. The wrinkle stands at 10, 30 and 50 centimetres, and the spoons lie at 0 and 45',
                       'On the left a soft line and a zigzag that stay together. On the right a line with a steep peak between two upright lines, and a level zigzag',
                       'Oliver stands at the door frame below two pencil marks. Alice holds the ruler, and the cat sits beside the ball of string']),
    'vi': dict(rows=['x/n', 'xⁿ', 'xⁿ đến 0,9', 'ngọn núi'], pushes=['sau 1 lần đẩy', 'sau 3 lần đẩy', 'sau 5 lần đẩy'], place='30 cm', spoon='thìa',
               line='đường của bạn', zigzag='đường gấp khúc', words=['lên', 'lên', 'ngang', 'xuống'], flat=['ngang'] * 4, spring='mùa xuân', now='hôm nay', two='2 cm',
               titles=['Bốn hình vuông, mỗi hình có cỗ máy thứ ba của một hàng và dải kính quanh giới hạn. Cả bốn máy còn thò ra ngoài',
                       'Ba hình chiếc khăn nhìn từ bên cạnh. Nếp nhăn ở 10, 30 và 50 xăng-ti-mét, hai chiếc thìa ở 0 và 45',
                       'Bên trái là một đường mềm và một đường gấp khúc đi sát nhau. Bên phải là một đường có đỉnh dốc giữa hai đường kẻ dọc, và một đường gấp khúc nằm ngang',
                       'Oliver đứng cạnh khung cửa, dưới hai vạch bút chì. Alice cầm thước, con mèo ngồi cạnh cuộn dây']),
}


def one(t, num):
    s = Sheet(700, 214)
    a = 130
    for i, (name, f) in enumerate(zip(t['rows'], (shrink, power, power, mountain), strict=True)):
        x0, y0, end = 34 + 170 * i, 158, .9 if i == 2 else 1
        for k in range(11):
            s.line(x0 + a * k / 10, y0 - a, x0 + a * k / 10, y0, PALE, 1)
            s.line(x0, y0 - a * k / 10, x0 + a, y0 - a * k / 10, PALE, 1)
        h = float(STRIP) * a
        s.rect(x0, y0 - h, a * end, 2 * h, GLASS, EDGE, 1, opacity=.85)
        if i == 1:
            s.rect(x0 + a - 4, y0 - a - h, 8, 2 * h, GLASS, EDGE, 1)
        s.line(x0, y0, x0 + a * end, y0, INK, 2.4)
        s.curve([(x0 + a * end * k / 90, y0 - a * float(f(3, end * k / 90))) for k in range(91)], BLUE, 3)
        if i == 1:
            s.ring(x0 + a, y0, 4.5, 4.5, INK, 2, '')
            s.dot(x0 + a, y0 - a, INK, 4)
        s.text(x0 + a / 2, 200, name)
        s.text(x0 + 8, 20, 'n = 3', at='start', size=14, colour=BLUE)
    return s


def two(t, num):
    s = Sheet(700, 330)
    x = lambda c: 60 + 9.6 * c
    for i, k in enumerate((1, 3, 5)):
        y = 78 + 96 * i
        s.rect(20, y + 4, 660, 12, WOOD)
        s.curve([(x(c / 4 - 2), y - 9.6 * 1.6 * float(towel(k, F(c, 4) - 2))) for c in range(253)], CLOTH, 5)
        for c in (0, SPOON):
            s.add(f'<ellipse cx="{x(c)}" cy="{y - 1}" rx="13" ry="6" fill="#dfe3e8" stroke="{GREY}" stroke-width="1.5"/>')
        s.line(x(30), y - 40, x(30), y - 8, INK, 1.6, '4 4')
        s.text(x(30), y - 46, t['place'], size=14)
        s.text(684, y - 46, t['pushes'][i], at='end', size=15)
    s.text(x(0), 304, t['spoon'], size=15)
    s.text(x(SPOON), 304, t['spoon'], size=15)
    return s


def three(t, num):
    s = Sheet(700, 330)
    a = 66
    soft = []
    for k in range(4):  # Between two heights a soft step; its steepest place has 1.5 times the mean slope, so the large steps go straight.
        h0, h1 = SECRET[k], SECRET[k + 1]
        for j in range(20):
            u = j / 20
            v = u if abs(h1 - h0) > .6 else 3 * u * u - 2 * u ** 3
            soft.append((k + u, h0 + (h1 - h0) * v))
    soft.append((4, SECRET[4]))
    spike = [(0, 0), (1, .1), (2, -.1), (2.3, .1), (2.5, 1.7), (2.7, .1), (3, 0), (4, .2)]
    for x0, y0, line, words in ((40, 214, soft, t['words']), (396, 214, spike, t['flat'])):
        for k in range(5):
            s.line(x0 + a * k, y0 - 2.6 * a, x0 + a * k, y0 + .6 * a, GREY, 1.2)
        for k in range(3):
            s.line(x0, y0 - a * k, x0 + 4 * a, y0 - a * k, PALE, 1.4)
        z = corners([next(h for c, h in line if abs(c - k) < 1e-9) for k in range(5)])
        s.curve([(x0 + a * k, y0 - a * h) for k, h in enumerate(z)], ORANGE, 3.5)
        s.curve([(x0 + a * c, y0 - a * h) for c, h in line], BLUE, 3.5)
        for k, h in enumerate(z):
            s.dot(x0 + a * k, y0 - a * h, ORANGE, 5)
        for k, w in enumerate(words):
            s.text(x0 + a * (k + .5), y0 + .6 * a + 22, w, size=15)
    s.line(200, 306, 236, 306, BLUE, 4)
    s.text(244, 311, t['line'], at='start', size=15)
    s.line(386, 306, 422, 306, ORANGE, 4)
    s.text(430, 311, t['zigzag'], at='start', size=15)
    return s


def four(t, num):
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#f7f1e6')
    s.rect(0, 300, 700, 40, '#d9b27a')
    s.rect(258, 24, 190, 278, '#fff8e2', WOOD, 3)
    s.poly([(262, 28), (360, 46), (360, 300), (262, 300)], '#7a9e8c', '#4d7c5a', 2)
    s.dot(346, 176, '#f2c94c', 6)
    s.rect(448, 14, 34, 288, WOOD, '#8a5a3a', 2)
    s.rect(224, 14, 34, 288, WOOD, '#8a5a3a', 2)
    s.rect(224, 8, 258, 24, WOOD, '#8a5a3a', 2)
    s.dot(404, 62, '#f2c94c', 14)
    s.path('M364 300V226Q400 206 445 220V300z', '#bcd0a4')
    k = 1.55
    top = 304 - 122 * k
    s.add(kit.person('oliver', 508, 304, k, 1, -75))
    s.line(452, top, 479, top, INK, 2.6)
    s.line(452, top + 15, 479, top + 15, INK, 2.6)
    s.rect(450, top - 9, 100, 9, '#e8c98a', '#8a6a24', 1)
    for i in range(1, 14):
        s.line(450 + 7 * i, top - 9, 450 + 7 * i, top - (3 if i % 5 == 0 else 5), '#8a6a24', 1)
    s.text(440, top - 2, t['now'], at='end', size=15, bold=True)
    s.text(440, top + 21, t['spring'], at='end', size=15)
    s.add(kit.person('alice', 610, 304, 1.5, -1, 62))
    s.add(kit.cat(90, 304, 1.1, look=1))
    s.dot(158, 286, ORANGE, 17)
    for d in (-9, 0, 9):
        s.curve([(158 - 15 + j * 3, 286 + d * .7 + 5 * (1 - ((j - 5) / 5) ** 2) - 2) for j in range(11)], '#8a4a10', 1.5)
    s.curve([(174, 292), (190, 300), (206, 298), (218, 303)], ORANGE, 3)
    return s


def draw(lang, t, num):
    for i, (pic, title) in enumerate(zip((one, two, three, four), t['titles'], strict=True), 1):
        pic(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
