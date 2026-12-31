"""The six pictures of tale 9.6. The numbers come from sums.py."""
import os
import sys
from math import e, exp

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import floor, horn_copy, island, seam

TEXT = {
    'en': dict(copy='the copy', floor='the floor', middle='middle', title1='The floor of the hall over 40 metres. It rises to 78 centimetres at both walls and looks level around the middle',
               title2='The curves x squared, x to the fourth and the floor for x from 0 to 1', copies='number n of the copy', mistake='mistake of the copy', horn='horn', title3='The mistakes of the copies T0 to T9. For the horn they fall to zero, for the floor they stay at 0.37',
               both='horn and floor', copy4='T₃ of both', title4='The curves e to the x and e to the x plus the floor from minus 1.5 to 1.2, and their common copy T3', ramp='level, then a ramp', hill='level, a hill, level', title5='A level line that turns into a ramp, and a hill with a level plain on both sides',
               road=[('One point', ('height, slope, bend,', 'and so on')), ('Copies', ('one more number,', 'one more piece')), ('The remainder', ('what is left between', 'copy and curve')),
                     ('Polynomial', ('it ends at zero:', 'all is known')), ('Horn and wave', ('it goes to zero:', 'all is known too')), ('Floor', ('it stays: the scrap', 'does not know it'))],
               title6='From one point come the copies, then the remainder, and there the way has three ends'),
    'vi': dict(copy='bản chép', floor='mặt sàn', middle='giữa phòng', title1='Mặt sàn dài 40 mét. Ở hai bức tường nó cao 78 xentimét, quanh điểm giữa trông như nằm ngang',
               title2='Các đường x bình phương, x mũ bốn và mặt sàn với x từ 0 đến 1', copies='số thứ tự n của bản chép', mistake='phần sai của bản chép', horn='chiếc loa', title3='Phần sai của các bản chép T0 đến T9. Với chiếc loa nó dần về 0, với mặt sàn nó đứng ở 0,37',
               both='loa và sàn', copy4='T₃ của cả hai', title4='Đường e mũ x và đường e mũ x cộng mặt sàn từ âm 1,5 đến 1,2, cùng bản chép chung T3', ramp='phẳng, rồi lên dốc', hill='phẳng, một ngọn đồi, phẳng', title5='Một đường nằm ngang chuyển thành lối dốc, và một ngọn đồi có đồng bằng ở hai bên',
               road=[('Một điểm', ('độ cao, độ dốc, độ uốn,', 'và cứ thế tiếp')), ('Bản chép', ('thêm một số,', 'thêm một mảnh')), ('Phần dư', ('khoảng còn lại giữa', 'bản chép và đường cong')),
                     ('Đa thức', ('phần dư hết hẳn:', 'biết tất cả')), ('Loa và sóng', ('phần dư dần về 0:', 'cũng biết tất cả')), ('Mặt sàn', ('phần dư đứng yên:', 'mẩu giấy không cho biết'))],
               title6='Từ một điểm có các bản chép, rồi tới phần dư, và từ đó có ba ngả'),
}
WOOD = '#e4c79a'


def graph(p, f, a, b, low, high, steps=400):
    """The points of the graph of f from a to b that lie between low and high."""
    xs = [a + (b - a) * i / steps for i in range(steps + 1)]
    return [p(x, f(x)) for x in xs if low <= f(x) <= high]


def boxes(s, items, joins, w=196, h=88):
    """Boxes with a title and two lines at the places of items, and an arrow for each pair in joins."""
    for x, y, title, lines in items:
        s.rect(x, y, w, h, SAND, INK, r=9)
        s.text(x + w / 2, y + 27, title, bold=True)
        for i, line in enumerate(lines):
            s.text(x + w / 2, y + 49 + 20 * i, line, size=14)
    for i, j in joins:
        (x, y), (u, v) = items[i][:2], items[j][:2]
        if y == v:
            s.arrow(x + w + 4, y + h / 2, u - 4, v + h / 2, INK, 2)
        else:
            s.arrow(x + w / 2, y + h + 4, u + w / 2, v - 4, INK, 2)


def couple(s, x, y):
    """Two dancers, feet at (x, y)."""
    for dx, colour in ((-7, INK), (7, ORANGE)):
        s.dot(x + dx, y - 40, colour, 5)
        s.poly([(x + dx, y - 34), (x + dx - 7, y - 3), (x + dx + 7, y - 3)], colour)
    s.line(x - 5, y - 28, x + 5, y - 28, INK, 2)


def draw(lang, t, num):
    # 1. the hall
    s = Sheet(700, 300)
    p = lambda x, y: (350 + 150 * x, 215 - 150 * y)
    line = graph(p, floor, -2, 2, -1, 1)
    s.poly([*line, (650, 245), (50, 245)], WOOD)
    s.curve(line, '#8a6536', 4)
    s.line(50, 215, 650, 215, BLUE, 2, '7 5')
    s.line(50, 40, 50, 245, INK, 4)
    s.line(650, 40, 650, 245, INK, 4)
    for x in (-.32, -.11, .11, .32):
        couple(s, p(x, 0)[0], p(x, floor(x))[1])
    for x in (-1.35, 1.35):
        couple(s, *p(x, floor(x)))
        u, v = p(x, floor(x))
        s.arrow(u - 22 * (x > 0) + 22 * (x < 0), v - 24, u - 72 * (x > 0) + 72 * (x < 0), v + 4, ORANGE, 2.5)
    s.text(350, 236, t['copy'], BLUE, size=14)
    for x in (-2, -1, 0, 1, 2):
        u = p(x, 0)[0]
        s.line(u, 250, u, 257, GREY, 1.5)
        s.text(u, 275, f'{num(abs(10 * x))} m' if x else t['middle'], GREY, size=14)
    for x, u in ((1, 500), (2, 634)):
        s.size(u, p(0, floor((u - 350) / 150))[1] + 3, u, 215, '')
        s.text(u + 9 if x == 1 else u - 9, 190 if x == 1 else 170, '37 cm' if x == 1 else '78 cm', at='start' if x == 1 else 'end', size=15)
    s.dot(350, 215, ORANGE, 5)
    s.save('01', lang, t['title1'])

    # 2. beside the powers
    s = Sheet(700, 350)
    p = lambda x, y: (110 + 480 * x, 295 - 250 * y)
    s.arrow(110, 295, 625, 295, GREY, 1.5, head=8)
    s.arrow(110, 295, 110, 25, GREY, 1.5, head=8)
    for y in (.5, 1):
        s.line(110, p(0, y)[1], 590, p(0, y)[1], PALE, 1.5)
        s.text(100, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
    for i in (0, 2, 4, 6, 8, 10):
        s.text(p(i / 10, 0)[0], 317, f'{num(i)} m', GREY, size=14)
    s.curve(graph(p, lambda x: x * x, 0, 1, -1, 2), INK, 2.5)
    s.curve(graph(p, lambda x: x**4, 0, 1, -1, 2), BLUE, 2.5)
    s.curve(graph(p, floor, 0, 1, -1, 2), ORANGE, 4)
    s.text(p(.5, .25)[0] - 8, p(0, .36)[1], 'x²', at='end', bold=True)
    s.text(p(.8, .41)[0] + 8, p(0, .33)[1], 'x⁴', BLUE, at='start', bold=True)
    s.text(p(1, .37)[0] + 10, p(0, .37)[1] + 5, t['floor'], ORANGE, at='start', bold=True)
    s.save('02', lang, t['title2'])

    # 3. the mistakes
    s = Sheet(700, 340)
    p = lambda n, y: (100 + 52 * n, 275 - 135 * y)
    s.arrow(80, 275, 610, 275, GREY, 1.5, head=8)
    s.arrow(80, 275, 80, 28, GREY, 1.5, head=8)
    s.text(40, 18, t['mistake'], at='start', size=15)
    for y in (.5, 1, 1.5):
        s.line(80, p(0, y)[1], 590, p(0, y)[1], PALE, 1.5)
        s.text(70, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
    s.text(70, 280, num(0), GREY, at='end', size=14)
    for f, colour in ((lambda n: e - horn_copy(n, 1), BLUE), (lambda n: floor(1), ORANGE)):
        s.curve([p(n, f(n)) for n in range(10)], colour, 2)
        for n in range(10):
            s.dot(*p(n, f(n)), colour, 5.5)
    for n in range(10):
        s.text(p(n, 0)[0], 299, num(n), GREY, size=14)
    s.text(340, 326, t['copies'], size=15)
    s.text(p(0, 0)[0] + 18, p(0, 1.7)[1] + 5, t['horn'], BLUE, at='start', bold=True)
    s.text(p(9, 0)[0], p(0, floor(1))[1] - 14, t['floor'], ORANGE, at='end', bold=True)
    s.save('03', lang, t['title3'])

    # 4. two curves
    s = Sheet(700, 370)
    p = s.plane(330, 310, 165, xs=(-1, 1), ys=(0, 3), unit_y=80, num=num, names=('x', ''), numbers=False)
    for k in (-1, 0, 1):
        s.text(p(k, 0)[0], 332, num(k), GREY, size=14)
    for k in (1, 2, 3):
        s.text(p(-1, k)[0] - 10, p(0, k)[1] + 5, num(k), GREY, at='end', size=14)
    s.curve(graph(p, exp, -1.2, 1.2, 0, 4), '#c4c4c4', 9)
    s.curve(graph(p, lambda x: horn_copy(3, x), -1.2, 1.2, 0, 4), BLUE, 2.5)
    s.curve(graph(p, lambda x: exp(x) + floor(x), -1.2, 1.12, 0, 4), ORANGE, 3)
    s.dot(*p(0, 1), INK, 6)
    s.text(p(1.12, 3.5)[0] - 12, p(0, 3.5)[1] + 4, t['both'], ORANGE, at='end', bold=True)
    s.text(p(1.2, 3.32)[0] + 12, p(0, 3.3)[1], t['horn'], GREY, at='start', bold=True)
    s.text(p(1.2, 3.1)[0] + 12, p(0, 3.02)[1], t['copy4'], BLUE, at='start', bold=True)
    s.save('04', lang, t['title4'])

    # 5. seam and island
    s = Sheet(700, 260)
    p = lambda x, y: (165 + 110 * x, 195 - 160 * y)
    s.poly([*graph(p, seam, -1.2, 1.35, -1, 1), (p(1.35, 0)[0], 215), (p(-1.2, 0)[0], 215)], '#dfe6d3')
    s.curve(graph(p, seam, -1.2, 1.35, -1, 1), INK, 3)
    s.dot(*p(0, 0), ORANGE, 6)
    s.text(172, 246, t['ramp'], size=15)
    p = lambda x, y: (525 + 100 * x, 195 - 130 * y)
    s.poly([*graph(p, island, -1.5, 1.5, -1, 1), (675, 215), (375, 215)], '#dfe6d3')
    s.curve(graph(p, island, -1.5, 1.5, -1, 1), INK, 3)
    for x in (-1, 1):
        s.dot(*p(x, 0), ORANGE, 6)
    s.text(525, 246, t['hill'], size=15)
    s.save('05', lang, t['title5'])

    # 6. the road
    s = Sheet(700, 260)
    r = t['road']
    boxes(s, [(12 + 240 * (i % 3), 12 + 146 * (i // 3), *r[i]) for i in range(6)], [(0, 1), (1, 2), (2, 3), (2, 4), (2, 5)])
    s.save('06', lang, t['title6'])


both(draw, TEXT)
