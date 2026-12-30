"""The pictures of N1 7.5: the book in two directions, the triangle turned over, three bad days, the grandmother."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import grandmother, sacks

MILLER = ('nell', dict(h=142, coat='#7d6247', hair='#cfc8b8'))
TEXT = {
    'en': dict(titles=['The book of the miller, read in two directions', 'The tenth sack after 13 minutes and after 19 and a half', 'The sacks by the hours and the hours by the sacks', 'Three bad days', 'The sacks of the grandmother by the hours', 'The steps of the tale'],
               minutes='minutes', said='Oliver', true='full', leave='the sledge leaves', hours='hours', sacks='sacks', f='f: how many?', g='g: how long?', days=('nine sacks twice', 'never eleven sacks', 'flat becomes upright'), slope='slope', road=[
                   ('The window', 'from sacks to hours'), ('Turned over', '3 an hour, 1/3 hour each'), ('The right place', 'first back to the hours'), ('Bad days', 'fewer, leap, standstill'),
                   ('All roots', 'powers with a fraction'), ('No formula', 'one value, one slope')]),
    'vi': dict(titles=['Cuốn sổ của bà thợ xay, đọc theo hai chiều', 'Bao thứ mười sau 13 phút và sau 19 phút rưỡi', 'Số bao theo số giờ và số giờ theo số bao', 'Ba ngày xấu', 'Số bao của cụ theo số giờ', 'Các bước của câu chuyện'],
               minutes='phút', said='Oliver', true='đầy bao', leave='xe trượt đi', hours='số giờ', sacks='số bao', f='f: mấy bao?', g='g: mấy giờ?', days=('9 bao: hai thời điểm', '11 bao: không lúc nào', 'chỗ phẳng thành đứng'), slope='độ dốc', road=[
                   ('Khung cửa sổ', 'từ số bao về số giờ'), ('Lật ngược', '3 bao/giờ, 1/3 giờ/bao'), ('Đúng chỗ', 'quay về số giờ trước'), ('Ngày xấu', 'bớt đi, nhảy, đứng yên'),
                   ('Mọi căn', 'số mũ là phân số'), ('Không công thức', 'một giá trị, một độ dốc')]),
}


def book(s, lang, t, num):
    x, y, w, h = 170, 58, 110, 40
    s.rect(x - 14, 14, 2 * w + 128, 226, SAND, INK, 2, 8)
    s.text(x + w / 2, 42, t['hours'], bold=True)
    s.text(x + w + 100 + w / 2, 42, t['sacks'], bold=True)
    for i, k in enumerate((2, 4, 6, 8)):
        top = y + 44 * i
        hot = k == 6
        s.cell(x, top, w, h, k, ORANGE if hot else BLUE, .35 if hot else .12, bold=hot)
        s.cell(x + w + 100, top, w, h, int(sacks(k)), ORANGE if hot else BLUE, .35 if hot else .12, bold=hot)
        if hot:
            s.arrow(x + w + 92, top + 20, x + w + 8, top + 20, ORANGE, 3)
        else:
            s.arrow(x + w + 8, top + 20, x + w + 92, top + 20, BLUE, 2)
    s.text(142, y + 24, t['f'], BLUE, at='end', bold=True)
    s.text(142, y + 112, t['g'], ORANGE, at='end', bold=True)
    s.add(kit.person(MILLER, 604, 240, 1.3, look=-1))


def wait(s, lang, t, num):
    X = lambda m: 60 + 21 * m
    s.arrow(60, 206, 640, 206, INK, 2)
    for m in range(0, 26, 5):
        s.line(X(m), 200, X(m), 212, INK, 1.5)
        s.text(X(m), 230, m, GREY, size=14)
    s.text(692, 230, t['minutes'], at='end', size=15)
    for m, name in ((0, ''), (13, t['said']), (19.5, t['true'])):
        full = float(min(sacks(6 + m / 60) - 9, 1))
        x, low, w, h = X(m), 176, 74, 112
        if full:
            # the flour stops at the outline of the sack
            half = [(w / 2 - 2 * (1 - v) ** 2 + 16 * v * (1 - v) - 6 * v * v, low - h * v) for v in (full * i / 24 for i in range(25))]
            s.poly([(x + a, b) for a, b in half] + [(x - a, b) for a, b in reversed(half)], ORANGE, None, 0, .4)
        s.path(f'M{x - w / 2 + 6} {low - h}Q{x - w / 2 - 8} {low - h / 2} {x - w / 2 + 2} {low}H{x + w / 2 - 2}Q{x + w / 2 + 8} {low - h / 2} {x + w / 2 - 6} {low - h}Z', 'none', INK, 2.5)
        s.line(x, low + 4, x, 206, ORANGE, 2)
        s.dot(x, 206, ORANGE, 6)
        s.text(x, low - h - 14, name, bold=True)
        s.text(x, low - 10 if full else low - h / 2, f'{num(round(100 * full))}%', bold=True)
    s.line(X(25), 120, X(25), 206, GREY, 2, '6 5')
    s.text(X(25), 108, t['leave'], size=15)
    s.add(kit.person('oliver', 205, 182, .85))


def pair(s, lang, t, num):
    u = 19
    left = s.plane(60, 262, u, (0, 8), (0, 12), step=2)
    right = s.plane(350, 262, u, (0, 12), (0, 8), step=2)
    s.text(72, 24, t['sacks'], at='start')
    s.text(left(8, 0)[0] + 24, 267, t['hours'], at='start')
    s.text(362, 100, t['hours'], at='start')
    s.text(right(12, 0)[0] + 24, 267, t['sacks'], at='start')
    ts = [i / 20 for i in range(0, 139)]
    for p, turn in ((left, False), (right, True)):
        q = (lambda a, b, p=p: p(b, a)) if turn else p
        s.poly([q(6, 9), q(7, 9), q(7, 12)], ORANGE, None, 0, .35)
        s.curve([q(v, sacks(v)) for v in ts], BLUE, 3.5)
        s.line(*p(0, 0), *p(8, 8), GREY, 2, '6 5')
        s.line(*q(4, 3), *q(7, 12), ORANGE, 2.5)
        s.dot(*q(6, 9), INK, 6)
    s.text((left(6, 0)[0] + left(7, 0)[0]) / 2, left(0, 9)[1] + 18, 1, bold=True)
    s.text(left(7, 0)[0] + 8, left(0, 10.5)[1] + 5, 3, at='start', bold=True)
    s.text(right(10.5, 0)[0], right(0, 7)[1] - 8, 3, bold=True)
    s.text(right(9, 0)[0] - 8, right(0, 6.5)[1] + 2, 1, at='end', bold=True)
    s.text(left(5.4, 0)[0], left(0, 9)[1] + 2, '(6, 9)' if lang == 'en' else '(6; 9)', at='end', size=15)
    s.text(right(9.4, 0)[0], right(0, 6)[1] + 24, '(9, 6)' if lang == 'en' else '(9; 6)', at='start', size=15)


def axes(s, x, y, w, h, across, up):
    s.arrow(x, y, x + w, y, GREY, 1.5, head=8)
    s.arrow(x, y, x, y - h, GREY, 1.5, head=8)
    s.text(x + w, y + 20, across, GREY, at='end', size=14)
    s.text(x + 8, y - h + 8, up, GREY, at='start', size=14)


def bad(s, lang, t, num):
    y = 220
    for i, x in enumerate((40, 270)):
        axes(s, x, y, 180, 190, t['hours'], t['sacks'])
        s.text(x + 90, 270, t['days'][i], bold=True)
    unit = 11
    # the first day: up to 9, down to 7, up again
    day = lambda v: 9 * (1 - (1 - v) ** 2) if v <= 1 else (9 - 2 * (3 * (v - 1) ** 2 - 2 * (v - 1) ** 3) if v <= 2 else 7 + 5 * (v - 2) ** 2)
    s.curve([(40 + 56 * v / 50, y - unit * day(v / 50)) for v in range(146)], BLUE, 3.5)
    s.line(40, y - 9 * unit, 210, y - 9 * unit, ORANGE, 2, '7 5')
    s.text(32, y - 9 * unit + 5, 9, at='end', size=15)
    for v in (1, 2 + (2 / 5) ** .5):
        s.dot(40 + 56 * v, y - 9 * unit, ORANGE, 6)
        s.line(40 + 56 * v, y - 9 * unit, 40 + 56 * v, y, ORANGE, 1.5, '4 4')
    # the second day: a leap from 9 to 12
    s.curve([(270 + v, y - unit * 9 * (v / 90) ** 2) for v in range(91)], BLUE, 3.5)
    s.curve([(360 + v, y - unit * (12 + 2.5 * v / 70)) for v in range(71)], BLUE, 3.5)
    s.ring(360, y - 9 * unit, 5, colour=BLUE, width=2.5, dash='')
    s.dot(360, y - 12 * unit, BLUE, 6)
    s.line(270, y - 11 * unit, 440, y - 11 * unit, ORANGE, 2, '7 5')
    s.text(262, y - 11 * unit + 5, 11, at='end', size=15)
    # the third: the flat start and its mirror image
    axes(s, 496, y, 86, 190, t['hours'], t['sacks'])
    s.curve([(496 + 20 * v / 20, y - 20 * float(sacks(v / 20))) for v in range(74)], BLUE, 3.5)
    axes(s, 600, y, 94, 190, t['sacks'], t['hours'])
    s.curve([(600 + 20 * v / 20 * v / 80, y - 20 * v / 20) for v in range(74)], BLUE, 3.5)
    s.line(488, y, 540, y, ORANGE, 3)
    s.line(600, y + 8, 600, y - 52, ORANGE, 3)
    s.dot(496, y, INK, 5)
    s.dot(600, y, INK, 5)
    s.text(594, 270, t['days'][2], bold=True)


def grand(s, lang, t, num):
    X, Y = (lambda v: 90 + 210 * v), (lambda v: 262 - 22 * v)
    for v in range(0, 11, 2):
        s.line(90, Y(v), 560, Y(v), PALE, 1)
        s.text(80, Y(v) + 5, v, GREY, at='end', size=14)
    for v in (1, 2):
        s.line(X(v), Y(0), X(v), Y(10.4), PALE, 1)
        s.text(X(v), 282, v, GREY, size=14)
    s.arrow(90, 262, 590, 262, GREY, 1.5, head=8)
    s.arrow(90, 262, 90, 14, GREY, 1.5, head=8)
    s.text(102, 24, t['sacks'], at='start')
    s.text(600, 267, t['hours'], at='start')
    s.curve([(X(v / 50), Y(grandmother(v / 50))) for v in range(102)], BLUE, 3.5)
    s.line(X(.5), Y(0), X(2.1), Y(6.4), ORANGE, 2.5)
    s.line(X(1.7), Y(6.1), X(2.05), Y(10.65), GREY, 2, '6 5')
    s.arrow(92, Y(2), X(1) - 8, Y(2), ORANGE, 2.5, '7 5')
    s.arrow(X(1), Y(2) + 8, X(1), 260, ORANGE, 2.5, '5 4', head=8)
    s.dot(X(1), Y(2), INK, 6)
    s.dot(X(2), Y(10), GREY, 6)
    s.text(X(1.5) + 14, Y(4) + 22, f'{t["slope"]} 4', ORANGE, at='start', bold=True)
    s.text(X(2) + 16, Y(9.6), f'{t["slope"]} 13', GREY, at='start', bold=True)


def road(s, lang, t, num):
    s.road(t['road'])


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((book, 254), (wait, 246), (pair, 295), (bad, 285), (grand, 296), (road, 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
