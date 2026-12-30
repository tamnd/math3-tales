"""The four pictures of the workshop of G1 Chapter 11: the first thread of the game, the dial, the paper, and the row of machines."""
from math import atan, cos, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import squares

BAIRE = ('dealer', dict(coat='#4b6b62', hair='#4a3a2c'))

TEXT = {
    'en': dict(
        old='the disc of the last turn', half='half the radius?', quarter='a quarter?', thread='thread', needle='needle', road='road', dial='dial',
        last='the last machine', high='height 1', floor='height 0', large='the last 10 mm of the dial', more='and so on',
        titles=['A disc with a dashed edge and an upright thread through its centre, and beside it a new disc in two sizes with question marks',
                'A road with ten posts, a needle below post 0, threads from the needle to the posts and a quarter circle on which the threads make marks',
                'A sheet of A4 paper cut into one large square and two squares of each smaller size',
                'The graphs of x, x to the power 2, 5, 20 and 100 from 0 to 1. They all end at the height 1, and the later ones lie longer near 0']),
    'vi': dict(
        old='hình tròn của lượt trước', half='cỡ 1/2?', quarter='cỡ 1/4?', thread='sợi chỉ', needle='cây kim', road='con đường', dial='mặt số',
        last='máy cuối cùng', high='độ cao 1', floor='độ cao 0', large='10 mm cuối của mặt số', more='và cứ thế',
        titles=['Một hình tròn mép nét đứt có sợi chỉ dọc đi qua tâm, bên cạnh là hình tròn mới với hai cỡ và dấu hỏi',
                'Con đường có mười cột, cây kim ở dưới cột 0, các sợi chỉ căng từ kim tới các cột và một phần tư đường tròn có các vạch',
                'Tờ giấy A4 được cắt thành một hình vuông lớn và mỗi cỡ nhỏ hơn hai hình vuông',
                'Đồ thị của x, x mũ 2, mũ 5, mũ 20 và mũ 100 từ 0 tới 1. Tất cả đều kết thúc ở độ cao 1, và máy càng về sau càng nằm lâu ở gần 0']),
}


def circle(s, x, y, r, colour, opacity=.13, dash='', width=2.5):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{colour}" fill-opacity="{opacity}" stroke="{colour}" stroke-width="{width}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')


def game(t, num):
    s = Sheet(700, 320)
    circle(s, 190, 158, 140, BLUE, dash='8 6')
    s.line(190, 8, 190, 308, INK, 3.5)
    s.dot(190, 158, BLUE, 4.5)
    for k, (r, words) in enumerate(((70, t['half']), (35, t['quarter']))):
        y = 90 + 90 * k
        circle(s, 440, y, r / 2.2, ORANGE, .2)
        s.text(440, y + 6, '?', bold=True, size=18)
        s.text(486, y + 5, words, at='start', size=15)
    circle(s, 440, 28, 16, BLUE, dash='5 4', width=2)
    s.text(486, 33, t['old'], at='start', size=15)
    s.text(200, 316, t['thread'], at='start', size=15)
    s.add(kit.person(BAIRE, 630, 306, .7, -1))
    return s


def dial(t, num):
    s, x0, top, u = Sheet(700, 270), 40, 50, 66
    pin = top + u
    s.line(x0 - 14, top, x0 + 9.4 * u, top, INK, 3)
    for n in range(10):
        x, a = x0 + n * u, atan(n)
        s.line(x0, pin, x, top, GREY, 1.3)
        s.line(x, top - 7, x, top + 5, INK, 2)
        s.text(x, top - 15, str(n), bold=True, size=15)
        s.dot(x0 + u * sin(a), pin - u * cos(a), ORANGE, 3)
    s.arc(x0, pin, u, 0, 90, BLUE, 3)
    s.dot(x0, pin, INK, 5)
    s.line(x0, pin, x0 + 1.5 * u, pin, GREY, 1.3, '5 4')
    s.text(x0 + 1.5 * u + 8, pin + 5, '90°', at='start', size=15)
    s.text(x0, pin + 26, t['needle'], size=15, at='middle')
    s.line(x0 + u * .98, pin + 2, x0 + 1.4 * u, pin + 40, BLUE, 1.2)
    s.text(x0 + 1.4 * u + 6, pin + 48, t['dial'], BLUE, at='start', size=15)
    s.text(x0 + 8.8 * u, top + 26, t['road'], size=15, at='end')
    # the last ten millimetres of the dial in large: 60 for each millimetre
    y, X = 222, lambda n: 660 - 60 * 30 * atan(1 / n)
    s.text(60, y - 28, t['large'], BLUE, at='start', size=15)
    s.line(60, y, 660, y, BLUE, 3)
    for n in range(3, 61):
        s.line(X(n), y - (10 if n < 10 else 6), X(n), y + (10 if n < 10 else 6), ORANGE if n < 10 else GREY, 3 if n < 10 else 1)
        if n < 10:
            s.text(X(n), y + 30, str(n), bold=True, size=15)
    s.line(660, y - 14, 660, y + 14, INK, 3)
    s.text(660, y + 30, '90°', size=15)
    s.text(560, y - 18, t['more'], GREY, size=14)
    return s


def paper(t, num):
    s, u = Sheet(700, 350), 1.55
    x, y, a, b, flat = 60, 12, 297, 210, True
    s.rect(x, y, a * u, b * u, SAND, INK, 2, r=0)
    for k, (side, many) in enumerate(squares(297, 210)):
        for _ in range(many):
            s.rect(x, y, side * u, side * u, (BLUE, ORANGE)[k % 2], INK, 1.4, r=0, opacity=.22)
            if side > 10:
                s.text(x + side * u / 2, y + side * u / 2 + 6, str(side), bold=side > 80, size=18 if side > 80 else 14)
            if flat:
                x += side * u
            else:
                y += side * u
        flat = not flat
    s.add(kit.person('alice', 620, 336, .95, -1))
    return s


def row(t, num):
    s = Sheet(700, 350)
    p = s.plane(70, 300, 260, (0, 1), (0, 1), names=('x', ''), num=num)
    for n, colour, w in ((1, GREY, 2), (2, BLUE, 2), (5, BLUE, 2.5), (20, ORANGE, 2.5), (100, ORANGE, 3)):
        s.curve([p(k / 300, (k / 300)**n) for k in range(301)], colour, w)
        if n < 100:
            h = {1: .5, 2: .42, 5: .33, 20: .22}[n]
            q = p(h**(1 / n), h)
            s.add(f'<rect x="{q[0] - 13:.1f}" y="{q[1] - 10:.1f}" width="26" height="20" rx="4" fill="#fff"/>')
            s.text(q[0], q[1] + 5, str(n), colour if n > 1 else INK, bold=True, size=14)
    s.text(p(1, .12)[0] + 8, p(1, .12)[1], '100', ORANGE, bold=True, size=14, at='start')
    x0 = 450
    s.text(x0 + 100, 64, t['last'], bold=True, size=15)
    s.line(x0, 300, x0 + 200, 300, INK, 4)
    s.add(f'<circle cx="{x0 + 200}" cy="300" r="6" fill="#fff" stroke="{INK}" stroke-width="2.5"/>')
    s.dot(x0 + 200, 100, INK, 6.5)
    s.text(x0 + 186, 105, t['high'], at='end', size=15)
    s.text(x0 + 100, 290, t['floor'], size=15)
    s.text(x0, 322, '0', GREY, size=14)
    s.text(x0 + 200, 322, '1', GREY, size=14)
    return s


def draw(lang, t, num):
    for i, make in enumerate((game, dial, paper, row)):
        make(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
