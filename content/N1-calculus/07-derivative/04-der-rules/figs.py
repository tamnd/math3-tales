"""The pictures of N1 7.4: the dough with two strips, its thickness, the cube, the gears, the snail wheels."""
import os
import sys
from math import cos, pi, sin

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import VOLUME, second, snail

TEXT = {
    'en': dict(titles=['A rectangle of dough with two strips and a corner', 'The thickness of the dough and its tangent', 'A cube that grows on three faces', 'Two pairs of gears between the water wheel and the stone', 'A short piece, stretched twice', 'The steps of the tale'],
               first='first strip', second='second strip', corner='corner', thick='thickness (cm)', area='area (cm²)', tangent='tangent', faces='three slabs, each x · x · h',
               teeth='teeth', stone='millstone', turns=('1 turn', '4 turns', '12 turns'), names=('on the water wheel', 'in the middle', 'under the cat'),
               shafts=('first shaft', 'second shaft', 'third shaft'), about=('about twice as long', 'about three times as long'), road=[
                   ('The dough', 'two strips, no corner'), ('Thinner', 'minus, and a square below'), ('One more factor', 'powers and polynomials'), ('The gears', '4 times 3 is 12'),
                   ('Snail wheels', 'each at its own place'), ('The still wheel', 'the thread, no cancelling')]),
    'vi': dict(titles=['Tấm bột chữ nhật với hai dải và một góc', 'Bề dày của tấm bột và tiếp tuyến', 'Khối lập phương lớn lên ở ba mặt', 'Hai cặp bánh răng giữa bánh xe nước và cối đá', 'Một mẩu ngắn, bị kéo giãn hai lần', 'Các bước của câu chuyện'],
               first='dải thứ nhất', second='dải thứ hai', corner='góc', thick='bề dày (cm)', area='diện tích (cm²)', tangent='tiếp tuyến', faces='ba tấm, mỗi tấm x · x · h',
               teeth='răng', stone='cối đá', turns=('1 vòng', '4 vòng', '12 vòng'), names=('trục bánh xe nước', 'trục giữa', 'trục dưới bụng mèo'),
               shafts=('trục thứ nhất', 'trục thứ hai', 'trục thứ ba'), about=('dài khoảng gấp đôi', 'dài khoảng gấp ba'), road=[
                   ('Tấm bột', 'hai dải, bỏ góc'), ('Mỏng đi', 'dấu trừ, mẫu bình phương'), ('Thêm thừa số', 'lũy thừa và đa thức'), ('Bánh răng', '4 nhân 3 là 12'),
                   ('Bánh ốc sên', 'mỗi bánh một chỗ'), ('Bánh đứng yên', 'sợi chỉ, không giản ước')]),
}


def dough(s, lang, t, num):
    x, y, w, h, a, b = 60, 36, 240, 156, 34, 56
    s.rect(x, y, w, h, SAND, INK, 2)
    s.rect(x + w, y, a, h, BLUE, INK, 2, opacity=.3)
    s.rect(x, y + h, w, b, BLUE, INK, 2, opacity=.3)
    s.rect(x + w, y + h, a, b, ORANGE, INK, 2, opacity=.6)
    s.text(x + w / 2, y + h / 2 + 6, '40 · 30 = 1200', bold=True)
    s.text(x + w / 2, y - 10, '40')
    s.text(x + w + a / 2, y - 10, 'h', bold=True)
    s.text(x - 12, y + h / 2 + 6, '30', at='end')
    s.text(x - 12, y + h + b / 2 + 6, '2h', at='end', bold=True)
    for (px, py), ty, words in (((x + w + a, 90), 90, f'{t["first"]}: 30 · h'), ((x + w + a, y + h + 28), y + h + 28, f'{t["corner"]}: h · 2h')):
        s.line(px + 4, py, 372, ty, GREY, 1.5)
        s.text(380, ty + 5, words, at='start')
    s.text(x + w / 2, y + h + b / 2 + 6, f'{t["second"]}: 40 · 2h')
    s.add(kit.person('oliver', 612, 250, 1.15, look=-1))


def thickness(s, lang, t, num):
    X, Y = (lambda v: 80 + v * .165), (lambda v: 240 - v * 34)
    for v in range(7):
        s.line(80, Y(v), 660, Y(v), PALE, 1)
        s.text(70, Y(v) + 5, v, GREY, at='end', size=14)
    for v in range(600, 3601, 600):
        s.line(X(v), 24, X(v), 240, PALE, 1)
        s.text(X(v), 260, v, GREY, size=14)
    s.arrow(80, 240, 676, 240, GREY, 1.5, head=8)
    s.arrow(80, 240, 80, 14, GREY, 1.5, head=8)
    slope = -VOLUME / 1200 ** 2
    s.line(X(300), Y(2 - 900 * slope), X(2300), Y(2 + 1100 * slope), ORANGE, 2.5)
    s.curve([(X(v), Y(VOLUME / v)) for v in range(400, 3521, 20)], BLUE, 3.5)
    s.dot(X(1200), Y(2), INK, 6)
    s.text(X(1200) + 12, Y(2) - 12, '1200 · 2 = 2400', at='start', bold=True)
    s.text(94, 26, t['thick'], at='start')
    s.text(660, 284, t['area'], at='end')
    s.text(X(1400), Y(.6), t['tangent'], ORANGE, bold=True)


def cube(s, lang, t, num):
    # an oblique cube with a slab on the front, on the right and on the top
    a, d, g = 130, 62, 24
    x, y = 120, 236
    def face(points, colour, opacity):
        s.poly(points, colour, INK, 1.8, opacity)
    # the cube
    face([(x, y), (x + a, y), (x + a, y - a), (x, y - a)], SAND, 1)
    # slab on the top
    top = y - a - 14
    face([(x, top), (x + a, top), (x + a + d, top - d * .6), (x + d, top - d * .6)], BLUE, .3)
    face([(x, top - g), (x + a, top - g), (x + a + d, top - g - d * .6), (x + d, top - g - d * .6)], BLUE, .3)
    face([(x, top), (x + a, top), (x + a, top - g), (x, top - g)], BLUE, .45)
    # slab on the right
    r = x + a + 14
    face([(r, y), (r + d, y - d * .6), (r + d, y - d * .6 - a), (r, y - a)], BLUE, .3)
    face([(r, y), (r + g, y), (r + g, y - a), (r, y - a)], BLUE, .45)
    face([(r + g, y), (r + g + d, y - d * .6), (r + g + d, y - d * .6 - a), (r + g, y - a)], BLUE, .3)
    # slab in front, moved to the left
    q = 46
    face([(x - q - g / 2, y + 16), (x - q + a - g / 2, y + 16), (x - q + a - g / 2, y + 16 - a), (x - q - g / 2, y + 16 - a)], BLUE, .4)
    s.text(x - q + 13, y + 22 - a / 2, 'x · x', bold=True, size=15)
    s.text(430, 90, t['faces'], at='start', bold=True)
    s.text(430, 128, '(x³)′ = x² + x² + x²', at='start', size=18)
    s.text(430, 162, '= 3x²', at='start', size=18)


def gear(s, cx, cy, r, teeth, colour, turn=0.0):
    points = []
    for k in range(teeth):
        for part, rad in ((0, r - 4), (.22, r + 4), (.5, r + 4), (.72, r - 4)):
            w = 2 * pi * (k + part + turn) / teeth
            points.append((cx + rad * cos(w), cy + rad * sin(w)))
    s.poly(points, colour, INK, 1.5)
    s.dot(cx, cy, INK, 4)


def gears(s, lang, t, num):
    y = 130
    gear(s, 124, y, 96, 48, SAND)
    gear(s, 124 + 96 + 24, y, 24, 12, '#b9c9ee', .5)
    s.add('<g opacity=".82">')
    gear(s, 244, y, 72, 36, '#e7d3b0', .3)
    s.add('</g>')
    gear(s, 244, y, 24, 12, '#b9c9ee', .5)
    gear(s, 244 + 72 + 24, y, 24, 12, '#b9c9ee', .14)
    s.text(78, y + 6, f'48 {t["teeth"]}')
    s.text(262, y - 40, f'36 {t["teeth"]}', size=15)
    s.text(196, y - 100, f'12 {t["teeth"]}', at='start', size=15)
    s.line(214, y - 94, 240, y - 22, GREY, 1.5)
    s.text(344, y - 38, f'12 {t["teeth"]}', at='start', size=15)
    # the axle of the stone, and the cat on its box
    s.line(344, y, 470, y + 30, '#7a5a3c', 6)
    s.rect(470, y - 14, 180, 78, SAND, INK, 2, 6)
    s.rect(490, y + 14, 140, 36, PALE, INK, 1.5, 4)
    s.text(560, y + 38, t['stone'])
    s.add(kit.cat(560, y - 14, 1.3))
    for x, turns, name in zip((110, 244, 560), t['turns'], t['names'], strict=True):
        s.text(x, 256, turns, bold=True)
        s.text(x, 276, name, size=15)
    s.arrow(166, 251, 200, 251, ORANGE, 2.5, head=9)
    s.text(183, 243, '· 4', ORANGE, bold=True, size=15)
    s.arrow(300, 251, 500, 251, ORANGE, 2.5, head=9)
    s.text(400, 243, '· 3', ORANGE, bold=True, size=15)


def stretch(s, lang, t, num):
    k, x0 = 560, 170
    ends = (1.1, float(snail(1.1)), float(second(snail(1.1))))
    for i, (end, name) in enumerate(zip(ends, t['shafts'], strict=True)):
        y = 34 + 82 * i
        s.rect(x0, y, k * (end - 1), 24, (SAND, BLUE, ORANGE)[i], INK, 1.5, opacity=(1, .35, .5)[i])
        s.text(24, y + 18, name, at='start')
        s.text(x0 - 8, y + 18, 1, at='end')
        s.text(x0 + k * (end - 1) + 8, y + 18, num(round(end, 4)), at='start')
        if i:
            old = ends[i - 1]
            s.line(x0, y - 58, x0, y, GREY, 1.3, '5 4')
            s.line(x0 + k * (old - 1), y - 58, x0 + k * (end - 1), y, GREY, 1.3, '5 4')
            s.text((319, 440)[i - 1], y - 32 - 6 * (i - 1), t['about'][i - 1], at='start', bold=True)


def road(s, lang, t, num):
    s.road(t['road'], each=3)


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((dough, 262), (thickness, 296), (cube, 268), (gears, 288), (stretch, 236), (road, 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
