"""The six pictures of the workshop of P1 4, drawn from the rods, the cards and the slips in sums.py."""
from math import cos, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import MARKS, RODS, ROW, balance, loads

BRASS, IRON, SKIN, WOOD, CLOTH = '#e6cf94', '#c9a24a', '#f0cba8', '#d9b382', '#dfe8ee'
CROWN = '#e3b23c'
CALM = (10, 10, 10, 20, 20, 30, 30, 30)
CHAIRS = (0, 1, 1, 2, 3, 0, 2, 4, 4, 3)                 # who sits where: five couples on ten chairs
TEXT = {
    'en': dict(
        ask='Where does it balance?', left='left finger {}%', right='right finger {}%',
        coins='3 coins', ruler='the ruler: 6 coins', dist=['10 marks', '5 marks'], sums='3 · 10 = 6 · 5',
        place='place', match='match', record='record', far='far', urn='500 names', house='The Lot House', king='king for a day',
        titles=['A ruler under a napkin on two fingers at the marks 2 and 28, which carry 38 and 62 per cent',
                'Above, the ruler alone rests on a finger at 15. Below, with 3 coins at 0, on a finger at 10',
                'The cards 3, 2, 7, 1, 5, 9, 4, 8, 10, 6 in a row. Matches: 2, 5, 8. Records: 3, 7, 9, 10',
                'Slips of paper in piles: three on 10, two on 20, three on 30, none on 0, 40 and 50',
                'A round table with ten chairs in five colours. Two pairs of the same colour are side by side',
                'A crown on a hook at the door of a house, and a clerk beside a large urn']),
    'vi': dict(
        ask='Thước thăng bằng ở vạch nào?', left='ngón trái {}%', right='ngón phải {}%',
        coins='3 đồng xu', ruler='cây thước: 6 đồng xu', dist=['10 vạch', '5 vạch'], sums='3 · 10 = 6 · 5',
        place='chỗ', match='đúng chỗ', record='kỷ lục', far='xa', urn='500 cái tên', house='Nhà rút thăm', king='làm vua một ngày',
        titles=['Cây thước phủ khăn nằm trên hai ngón tay ở vạch 2 và vạch 28, mang 38 và 62 phần trăm trọng lượng',
                'Bên trên, cây thước chưa dán gì nằm trên một ngón tay ở vạch 15. Bên dưới, có 3 đồng xu ở vạch 0, ngón tay ở vạch 10',
                'Các lá bài 3, 2, 7, 1, 5, 9, 4, 8, 10, 6 xếp một hàng. Đúng chỗ: 2, 5, 8. Kỷ lục: 3, 7, 9, 10',
                'Các mảnh giấy xếp chồng: ba mảnh ở 10, hai mảnh ở 20, ba mảnh ở 30, không có mảnh nào ở 0, 40 và 50',
                'Bàn tròn mười ghế với năm màu. Có hai cặp cùng màu ngồi cạnh nhau',
                'Chiếc vương miện trên cái móc ở cửa một ngôi nhà, và người thư ký đứng cạnh chiếc bình lớn']),
}
TINT = ['#2f6f8f', '#c2410c', '#4d7c5a', '#8a6bb0', '#b8860b']


def finger(s, x, y, low, colour=INK):
    s.path(f'M{x - 8} {low}V{y + 9}q0 -9 8 -9t8 9V{low}z', fill=SKIN, stroke=colour, width=1.8)


def ruler(s, x0, u, y, numbers=True):
    s.rect(x0 - 10, y, 30 * u + 20, 18, BRASS, INK, 1.5, r=3)
    for i in range(31):
        s.line(x0 + i * u, y, x0 + i * u, y + (10 if i % 5 == 0 else 5), INK, 1)
        if numbers and i % 5 == 0:
            s.text(x0 + i * u, y + 34, i, size=14)


def coins(s, x, y, n):
    for i in range(n):
        s.rect(x - 15, y - 8 - 8 * i, 30, 8, IRON, INK, 1.2, r=2)


def covered(t, num):
    s = Sheet(700, 290)
    x0, u, y = 65, 19, 120
    a, b = 2, 28
    p, q = loads(balance(RODS['C']), a, b)
    s.text(350, 32, t['ask'], bold=True, size=18)
    ruler(s, x0, u, y)
    for x, colour in ((a, BLUE), (b, ORANGE)):
        s.line(x0 + x * u, y + 18, x0 + x * u, y + 42, colour, 1.3, '3 3')
        finger(s, x0 + x * u, y + 42, 262, colour)
    top, w = y - 44, 30 * u + 44
    s.path(f'M{x0 - 22} {y + 10}V{top + 8}q{w / 4} -18 {w / 2} 0t{w / 2} 0V{y + 10}' + f'q{-w / 16:.2f} 12 {-w / 8:.2f} 0' + f't{-w / 8:.2f} 0' * 7 + 'z', fill=CLOTH, stroke=INK, width=1.5)
    s.text(350, y - 6, '?', size=28, bold=True)
    s.text(x0 + a * u + 18, 240, t['left'].format(num(round(float(p) * 100))), BLUE, at='start', bold=True)
    s.text(x0 + b * u - 18, 240, t['right'].format(num(round(float(q) * 100))), ORANGE, at='end', bold=True)
    return s


def weigh(t, num):
    s = Sheet(700, 380)
    x0, u = 80, 18
    ruler(s, x0, u, 34)
    finger(s, x0 + 15 * u, 74, 126)
    y = 214
    ruler(s, x0, u, y)
    coins(s, x0, y, 3)
    m = float(balance(RODS['B']))
    finger(s, x0 + m * u, y + 40, y + 92, ORANGE)
    s.text(x0 + 24, y - 12, t['coins'], BLUE, at='start', bold=True)
    s.line(x0 + 15 * u, y - 24, x0 + 15 * u, y, ORANGE, 2)
    s.text(x0 + 15 * u, y - 32, t['ruler'], ORANGE, bold=True)
    low = y + 62
    s.arrow(x0 + m * u - 14, low, x0 + 2, low, BLUE, 2)
    s.arrow(x0 + m * u + 14, low, x0 + 15 * u, low, ORANGE, 2)
    s.text(x0 + m * u / 2, low + 22, t['dist'][0], BLUE, size=15)
    s.text(x0 + 12.9 * u, low + 22, t['dist'][1], ORANGE, size=15)
    s.text(x0 + m * u, 348, t['sums'], bold=True, size=18)
    return s


def cards(t, num):
    s = Sheet(700, 220)
    w = 62
    x0 = 48
    best = 0
    for i, c in enumerate(ROW, 1):
        x = x0 + (i - 1) * w
        hit, high = c == i, c > best
        best = max(best, c)
        s.rect(x, 74, w - 10, 78, '#ffffff', ORANGE if hit else INK, 3 if hit else 1.5, r=6)
        s.text(x + w / 2 - 5, 122, c, ORANGE if hit else INK, size=26, bold=True)
        s.text(x + w / 2 - 5, 178, i, GREY, size=15)
        if hit:
            s.text(x + w / 2 - 5, 204, t['match'], ORANGE, size=14)
        if high:
            s.poly([(x + 14, 66), (x + 11, 48), (x + 19, 56), (x + w / 2 - 5, 44), (x + w - 29, 56), (x + w - 21, 48), (x + w - 24, 66)], CROWN, INK, 1.2)
            s.text(x + w / 2 - 5, 36, t['record'], BLUE, size=14)
    s.text(38, 178, t['place'], GREY, at='end', size=14)
    return s


def piles(t, num):
    s = Sheet(700, 210)
    base = 146
    s.line(50, base, 650, base, INK, 2)
    for i, m in enumerate(MARKS):
        x = 100 + 100 * i
        far = abs(m - 20) >= 20
        s.text(x, base + 26, m, ORANGE if far else INK, size=20, bold=True)
        if far:
            s.text(x, base + 48, t['far'], ORANGE, size=15)
        for j in range(CALM.count(m)):
            s.rect(x - 34, base - 32 - 32 * j, 68, 27, BLUE, None, r=3, opacity=.85)
            s.text(x, base - 13 - 32 * j, m, '#ffffff', size=16, bold=True)
    return s


def feast(t, num):
    s = Sheet(700, 330)
    cx, cy = 350, 165
    s.ring(cx, cy, 88, 88, INK, 2)
    s.dot(cx, cy, WOOD, 86)
    s.dot(cx, cy, PALE, 20)
    at = [(cx + 124 * cos(2 * pi * i / 10 - pi / 2), cy + 124 * sin(2 * pi * i / 10 - pi / 2)) for i in range(10)]
    for i in range(10):
        if CHAIRS[i] == CHAIRS[(i + 1) % 10]:
            (x1, y1), (x2, y2) = at[i], at[(i + 1) % 10]
            s.line(x1, y1, x2, y2, TINT[CHAIRS[i]], 9)
    for i, (x, y) in enumerate(at):
        s.dot(x, y, TINT[CHAIRS[i]], 22)
        s.text(x, y + 6, 'ABCDE'[CHAIRS[i]], '#ffffff', size=17, bold=True)
    return s


def door(t, num):
    s = Sheet(700, 340)
    s.line(20, 312, 680, 312, GREY, 2)
    s.poly([(110, 112), (250, 34), (390, 112)], '#b5654a', INK, 1.8)
    s.rect(130, 112, 240, 200, '#efe3c8', INK, 1.8)
    s.rect(216, 182, 68, 130, WOOD, INK, 1.8)
    s.dot(273, 250, INK, 3)
    s.rect(180, 130, 140, 30, '#ffffff', INK, 1.4)
    s.text(250, 151, t['house'], size=15, bold=True)
    s.path('M370 176h40q14 0 14 14t-12 14', fill='none', stroke=INK, width=3)
    s.poly([(388, 250), (380, 212), (398, 230), (414, 204), (430, 230), (448, 212), (440, 250)], CROWN, INK, 1.8)
    s.dot(414, 204, ORANGE, 4)
    s.text(446, 276, t['king'], ORANGE, size=15)
    s.add(kit.person(('clara', dict(coat='#4d6b8a', hair='#6b4a2f')), 545, 300, 1.2, 1, -25))
    s.path('M604 226q-24 34 0 72q6 14 24 14t24 -14q24 -38 0 -72z', fill=BLUE, stroke=INK, width=1.8, opacity=.85)
    s.rect(596, 214, 64, 14, BRASS, INK, 1.6, r=4)
    s.rect(618, 194, 22, 14, '#ffffff', INK, 1.2)
    s.text(636, 178, t['urn'], BLUE, bold=True)
    return s


def draw(lang, t, num):
    for i, make in enumerate((covered, weigh, cards, piles, feast, door)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
