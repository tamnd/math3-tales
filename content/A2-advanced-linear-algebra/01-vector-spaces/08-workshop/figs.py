"""The five pictures of the workshop: a lock with a box of wheels, three coins, one evening, six evenings, and two sums of tables."""
from math import cos, pi, sin

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import N, number, table

FORSOLK = ('boris', dict(coat='#5d6b52', hair='#4a4038'))
LOCK, WHEELS, BRASS, SKIN = 12, 11, '#e0c068', '#f0cba8'
SHADES = [PALE, '#f6d9b8', '#cfe3cf', '#e3d3ea', '#f3eeb4']          # one for each table, and the number says it too
TEXT = {
    'en': dict(
        box='the crank and the box of wheels', begin='the beginning', end='the end', heads='heads', tails='tails', hidden='?',
        evening='right {}, up {}', sums=['(1, 0) + (0, 4) = (1, 4)', '(2, 2) + (1, 1) = (3, 3)'], add='table 3 + table 4 = table 2',
        titles=['A lock with twelve hours whose hand stands at 0, a box with the wheels 1 to 11 and a crank, and Forsolk asleep on his stool with the cat beside him',
                'Three coins. At first heads, tails, tails. At the end tails, heads, and a hand that covers the third coin',
                'Five rows of five dots. Arrows go one to the right and two up from the corner, leave the sheet and come in again, and join five dots',
                'Six squares of five by five. In each of them every number from 0 to 4 stands five times',
                'Two squares with the numbers of the tables. In each of them a dot from table 3 and a dot from table 4 are marked, and their sum on table 2']),
    'vi': dict(
        box='tay quay và hộp bánh răng', begin='lúc đầu', end='lúc cuối', heads='ngửa', tails='sấp', hidden='?',
        evening='phải {}, lên {}', sums=['(1, 0) + (0, 4) = (1, 4)', '(2, 2) + (1, 1) = (3, 3)'], add='bàn 3 + bàn 4 = bàn 2',
        titles=['Ổ khóa mười hai giờ có kim chỉ số 0, hộp đựng bánh răng từ 1 đến 11 và cái tay quay, và ông Forsolk ngủ trên ghế đẩu, bên cạnh là con mèo',
                'Ba đồng xu. Lúc đầu ngửa, sấp, sấp. Lúc cuối sấp, ngửa, và một bàn tay che đồng thứ ba',
                'Năm hàng, mỗi hàng năm chấm. Các mũi tên đi từ góc, mỗi bước sang phải một và lên hai, ra khỏi tờ giấy rồi vào lại, nối năm chấm',
                'Sáu hình vuông năm nhân năm. Trong mỗi hình, mỗi số từ 0 đến 4 có mặt năm lần',
                'Hai hình vuông ghi số bàn. Trong mỗi hình có đánh dấu một chấm ở bàn 3, một chấm ở bàn 4, và tổng của chúng ở bàn 2']),
}


def lock(t, num):
    s, x, y, r = Sheet(700, 300), 140, 150, 112
    s.ring(x, y, r + 18, colour=INK, width=3, dash='')
    for h in range(LOCK):
        a = 2 * pi * h / LOCK
        u, v = x + r * .9 * sin(a), y - r * .9 * cos(a)
        if h == 1:
            s.dot(u, v, ORANGE, 15)
        s.text(u, v + 6, h, '#fff' if h == 1 else INK, size=17, bold=True)
    s.arrow(x, y, x, y - 72, BLUE, 4)
    s.dot(x, y, INK, 6)
    s.rect(300, 64, 210, 196, SAND, INK, 2, 8)
    s.text(405, 50, t['box'], size=16)
    for w in range(1, WHEELS + 1):
        u, v = 334 + 48 * ((w - 1) % 4), 102 + 60 * ((w - 1) // 4)
        for k in range(12):
            a = 2 * pi * k / 12
            s.line(u, v, u + 22 * cos(a), v + 22 * sin(a), INK, 4)
        s.dot(u, v, BRASS, 18)
        s.text(u, v + 6, w, size=16, bold=True)
    s.line(468, 224, 490, 224, INK, 6)                               # the crank: an arm, a shaft and a wooden grip
    s.line(490, 224, 490, 246, INK, 6)
    s.line(468, 224, 468, 204, '#8a6a45', 11)
    s.add(person(FORSOLK, 622, 268, .95, -1), cat(552, 274, .8, INK, 1))
    for u in (611.5, 618.2):                                        # his eyes are shut
        s.dot(u, 133, SKIN, 3)
        s.path(f'M{u - 2.6} 132.4Q{u} 135.6 {u + 2.6} 132.4', 'none', INK, 1.3)
    s.rect(590, 244, 64, 8, '#6b4a2c', INK, 1.5, 2)                  # the stool
    for u in (596, 648):
        s.line(u, 252, u, 276, '#6b4a2c', 5)
    for k, size in enumerate((16, 20, 24)):
        s.text(652 + 13 * k, 96 - 24 * k, 'z', GREY, size=size, bold=True)
    s.line(20, 277, 690, 277, GREY, 2)
    return s


def coin(s, x, y, up):
    """A coin: a cat on the side that is heads, and a 5 on the other side."""
    s.dot(x, y, BRASS if up else '#d5d3cc', 34)
    s.ring(x, y, 34, colour=INK, width=2, dash='')
    s.ring(x, y, 28, colour=INK, width=1, dash='')
    if up:
        s.add(cat(x, y + 18, .68, INK, 1))
    else:
        s.text(x, y + 11, 5, size=32, bold=True)


def coins(t, num):
    s = Sheet(700, 200)
    for x0, name, row in ((20, t['begin'], (1, 0, 0)), (370, t['end'], (0, 1, None))):
        s.rect(x0, 40, 310, 146, SAND, INK, 1.5, 10)
        s.text(x0 + 155, 26, name, size=17, bold=True)
        for k, up in enumerate(row):
            x = x0 + 60 + 95 * k
            if up is None:                                          # a hand with four fingers and a thumb lies on the coin
                for j, top in enumerate((66, 58, 58, 66)):
                    s.rect(x - 35 + 18 * j, top, 16, 60, SKIN, INK, 1.5, 8)
                s.path(f'M{x - 35} 100V134Q{x - 35} 152 {x - 16} 152V186H{x + 18}V152Q{x + 35} 150 {x + 35} 130L{x + 45} 112Q{x + 46} 98 {x + 35} 104V100Z', SKIN, INK, 1.5)
                s.text(x, 132, t['hidden'], size=26, bold=True)
            else:
                coin(s, x, 102, up)
                s.text(x, 166, t['heads'] if up else t['tails'], size=17)
    s.arrow(336, 112, 364, 112, INK, 3)
    return s


def evening(t, num):
    s, u = Sheet(700, 390), 56
    spot = lambda x, y: (238 + u * x, 282 - u * y)                  # noqa: E731
    left, top = spot(-.5, 4.5)
    s.rect(left, top, 5 * u, 5 * u, '#fff', INK, 2)
    for k in range(N):
        s.text(spot(k, 0)[0], 350, k, GREY, size=16)
        s.text(170, spot(0, k)[1] + 6, k, GREY, size=16)
    for a, b in (((0, 0), (1, 2)), ((1, 2), (2, 4)), ((3, 1), (4, 3))):
        (x, y), (v, w) = spot(*a), spot(*b)
        s.arrow(x + 7, y - 14, v - 7, w + 14, ORANGE, 3)
    # a step over an edge goes out at a letter and comes in at the same letter on the opposite edge
    for a, b in (((2.12, 4.24), (2.25, 4.5)), ((2.25, -.5), (2.88, .76)), ((4.12, 3.24), (4.5, 4)), ((-.5, 4), (-.25, 4.5)), ((-.25, -.5), (-.12, -.24))):
        s.arrow(*spot(*a), *spot(*b), ORANGE, 3, head=8)
    for letter, x, y in (('A', 2.25, 4.5), ('A', 2.25, -.5), ('B', 4.5, 4), ('B', -.5, 4), ('C', -.25, 4.5), ('C', -.25, -.5)):
        v, w = spot(x, y)
        dx, dy = (12 if x > 4 else -12 if x == -.5 else 0), (-8 if y == 4.5 else 18 if y == -.5 else 5)
        s.text(v + dx, w + dy, letter, INK, size=16, bold=True)
    mine = table((1, 2), (0, 0))
    for x in range(N):
        for y in range(N):
            s.dot(*spot(x, y), ORANGE if (x, y) in mine else BLUE, 11 if (x, y) in mine else 6)
    return s


def square(s, x0, y0, u, m, size=14, marks=()):
    """Five by five persons, each with the number of the table on the evening with the step (1, m)."""
    for x in range(N):
        for y in range(N):
            k = number(m, x, y)
            s.rect(x0 + u * x, y0 + u * (N - 1 - y), u, u, SHADES[k], '#fff', 1)
            s.text(x0 + u * (x + .5), y0 + u * (N - .5 - y) + size * .35, k, size=size, bold=(x, y) in marks)
    for x, y in marks:
        s.rect(x0 + u * x + 2, y0 + u * (N - 1 - y) + 2, u - 4, u - 4, 'none', marks[x, y], 3.5)


def plans(t, num):
    s = Sheet(700, 410)
    for i, m in enumerate((0, 1, 2, 3, 4, None)):
        x, y = 40 + 226 * (i % 3), 36 + 196 * (i // 3)
        s.text(x + 80, y - 12, t['evening'].format(*((0, 1) if m is None else (1, m))), size=16, bold=True)
        square(s, x, y, 32, m, 15)
    return s


def sums(t, num):
    s = Sheet(700, 330)
    for i, (a, b, c) in enumerate((((1, 0), (0, 4), (1, 4)), ((2, 2), (1, 1), (3, 3)))):
        x = 74 + 340 * i
        square(s, x, 20, 46, 2, 18, {a: BLUE, b: BLUE, c: ORANGE})
        for k in range(N):
            s.text(x + 46 * k + 23, 270, k, GREY, size=15)
            s.text(x - 16, 209 - 46 * k + 23, k, GREY, size=15)
        s.text(x + 115, 300, t['sums'][i], size=17, bold=True)
        s.text(x + 115, 322, t['add'], size=15)
    return s


def draw(lang, t, num):
    for i, (picture, title) in enumerate(zip((lock, coins, evening, plans, sums), t['titles'], strict=True), 1):
        picture(t, num).save(f'{i:02d}', lang, title)


both(draw, TEXT)
