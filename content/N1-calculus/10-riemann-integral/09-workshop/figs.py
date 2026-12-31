"""The pictures of the workshop of Chapter 10: the plate on two kinds of paper, the four posts, the three cards for the rice, the meadow as flowing water."""
import os
import sys
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meadow import BLUE, DARK, GREY, INK, ORANGE, RUST, WATER, Field, equal, key
from sheet import Sheet, both

RICE = '#efe3c2'
TEXT = {
    'en': dict(titles=['A circle on large squares and on small squares, with the inner squares and the squares on the edge in two colours', 'The meadow with four posts at 20, 40, 60 and 80 metres, boards and sheets', 'Three cards for the rice: a slope, a river bank and a step, each with the level after shaking',
                       'The curve of the meadow over the time, in strips of ten minutes'],
               side='squares of {} cm', full='{} inside', edge='{} on the edge', board='board', sheet='sheet', road='metres from the gate', cards=['slope', 'river bank', 'step'], cm='{} cm', nowhere='nowhere', level='level',
               minutes='minutes', rate='cubic metres a minute', least='board: at least', most='sheet: at most'),
    'vi': dict(titles=['Một đường tròn trên ô lớn và trên ô nhỏ, ô bên trong và ô ở mép tô hai màu', 'Cánh đồng với bốn cọc ở 20, 40, 60 và 80 mét, ván và vải', 'Ba miếng bìa để đổ gạo: con dốc, bờ sông và bậc thềm, có mức gạo sau khi lắc',
                       'Đường cong của cánh đồng vẽ theo thời gian, chia thành các dải mười phút'],
               side='ô {} cm', full='{} ô bên trong', edge='{} ô ở mép', board='ván', sheet='vải', road='số mét tính từ cổng', cards=['con dốc', 'bờ sông', 'bậc thềm'], cm='{} cm', nowhere='không có chỗ nào', level='mức gạo',
               minutes='phút', rate='mét khối mỗi phút', least='ván: ít nhất', most='vải: nhiều nhất'),
}


def plate(s, lang, t, num):
    for i, n in enumerate((5, 10)):
        cx, cy, r = 180 + 340 * i, 190, 140
        side = r / n
        for a in range(-n, n):
            for b in range(-n, n):
                far, near = max(-a, a + 1) ** 2 + max(-b, b + 1) ** 2, min(abs(a), abs(a + 1)) ** 2 + min(abs(b), abs(b + 1)) ** 2
                if near < n * n:
                    mine = n == 10 and a >= 0 > b
                    s.rect(cx + a * side, cy + b * side, side, side, ORANGE if far <= n * n else BLUE, GREY, 1, opacity=.42 if far <= n * n else .75 if mine else .3)
        s.path(f'M{cx - r} {cy}A{r} {r} 0 1 1 {cx + r} {cy}A{r} {r} 0 1 1 {cx - r} {cy}', stroke=INK, width=3)
        s.dot(cx, cy, INK, 4)
        for a, b in ((6, 8), (8, 6)) if n == 10 else ():
            s.dot(cx + a * side, cy - b * side, RUST, 5.5)
        s.text(cx, 32, t['side'].format((2, 1)[i]), bold=True)
        s.text(cx - 8, 358, t['full'].format((60, 276)[i]), RUST, at='end', bold=True)
        s.text(cx + 8, 358, t['edge'].format((28, 68)[i]), DARK, at='start', bold=True)


def four(s, lang, t, num):
    m = Field(s, 80, 290, 5.6, 2.1)
    m.sheets(equal(5))
    m.boards(equal(5))
    m.edge()
    m.road()
    m.marks([0, 20, 40, 60, 80, 100])
    for p in (20, 40, 60, 80):
        s.line(m.at(p, 0)[0], 274, m.at(p, 0)[0], 293, RUST, 5)
    s.text(360, 338, t['road'], size=15)
    key(s, 90, 50, t['board'], t['sheet'])


def rice(s, lang, t, num):
    river = lambda x: 3 * (x / 30) ** 2
    shapes = ([(0, 0), (30, 3)], [(x, river(x)) for x in range(31)], [(0, 1), (15, 1), (15, 2), (30, 2)])
    for i, (shape, level, stay) in enumerate(zip(shapes, (1.5, 1, 1.5), (15, 30 / sqrt(3), None), strict=True)):
        x0, y0, u, v = 30 + 225 * i, 210, 6.3, 42
        at = lambda x, y, x0=x0, y0=y0, u=u, v=v: (x0 + x * u, y0 - y * v)
        s.poly([at(0, 0), *[at(*p) for p in shape], at(30, 0)], fill=RICE)
        s.curve([at(*p) for p in shape], INK, 3)
        if stay is None:
            s.line(*at(15, 0), *at(15, 2.6), BLUE, 5)
        s.line(*at(0, level), *at(30, level), RUST, 3, '8 5')
        s.path(f'M{x0 - 3} 60V213H{x0 + 192}V60', stroke=GREY, width=4)
        s.text(x0 + 94, 36, t['cards'][i], bold=True)
        s.text(x0 + 8, at(0, level)[1] - 10, t['cm'].format(num(level, 0 if level == 1 else 1)), RUST, at='start', bold=True)
        if stay:
            s.dot(*at(stay, level), DARK, 7)
            s.line(*at(stay, level), at(stay, 0)[0], 222, DARK, 2, '4 4')
        s.text(x0 + (stay or 15) * u, 244, t['cm'].format(num(stay, 0 if stay == 15 else 1)) if stay else t['nowhere'], DARK, bold=True)


def water(s, lang, t, num):
    m = Field(s, 90, 300, 5.6, 2.1, river=False, colour=WATER)
    m.sheets(equal(10))
    m.boards(equal(10))
    m.edge()
    m.road()
    m.marks([0, 20, 40, 60, 80, 100])
    s.line(90, 300, 90, 40, INK, 2)
    for y in (20, 60, 120):
        s.line(86, m.at(0, y)[1], 94, m.at(0, y)[1], INK, 2)
        s.text(78, m.at(0, y)[1] + 5, y, at='end', size=15)
    s.text(40, 26, t['rate'], at='start', size=15)
    s.text(370, 348, t['minutes'], size=15)
    key(s, 130, 62, t['least'], t['most'])


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((plate, 376), (four, 352), (rice, 262), (water, 362))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
