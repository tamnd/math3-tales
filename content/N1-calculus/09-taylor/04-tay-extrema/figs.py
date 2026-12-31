"""The six pictures of tale 9.4. The numbers come from sums.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LONG, R, path, slope_a, spot

TEXT = {
    'en': dict(hill='hill', hollow='hollow', shelf='shelf', title1='A path with a hill, a hollow and a shelf. A cheese rolls away from the hill and from the shelf, and stays in the hollow',
               a='A, bend 2', b='B, bend −2', falls='falls', rises='rises', level='level', title2='The curves x squared and minus x squared with five short tangents each',
               deep='18 m deep here', same='as deep as the hollow', title3='The curve x cubed minus 3x from minus 3 to 2.5, with a hill at minus 1 and a hollow at 1',
               title4='Three small drawings of x cubed, x to the fourth and minus x to the fourth', left='5 m', bend='bend', straight='straight', circle='circle', easy='bend grows evenly', jump='shove', title5='Two step diagrams of the bend along the rails. The first jumps, the second climbs over 100 metres',
               road=[('Slope 0', ('the spot is level,', 'more is not known')), ('Read on', ('bend, third number,', 'fourth, and so on')), ('First not zero', ('its place and its', 'sign decide')),
                     ('Even, plus', ('a hollow: the cheese', 'comes back')), ('Even, minus', ('a hill: it rolls', 'away')), ('Odd', ('a shelf: the curve', 'crosses its tangent'))],
               title6='From slope zero one reads on to the first number that is not zero, and there the way has three ends'),
    'vi': dict(hill='ngọn đồi', hollow='chỗ trũng', shelf='bậc thềm', title1='Con đường có một ngọn đồi, một chỗ trũng và một bậc thềm. Pho mát lăn khỏi đồi và khỏi bậc thềm, và nằm yên trong chỗ trũng',
               a='A, độ uốn 2', b='B, độ uốn −2', falls='xuống', rises='lên', level='bằng', title2='Hai đường x bình phương và âm x bình phương, mỗi đường có năm đoạn tiếp tuyến ngắn',
               deep='ở đây sâu 18 m', same='sâu bằng chỗ trũng', title3='Đường x mũ ba trừ 3x từ âm 3 đến 2,5, có đồi tại âm 1 và chỗ trũng tại 1',
               title4='Ba hình nhỏ vẽ x mũ ba, x mũ bốn và âm x mũ bốn', left='5 m', bend='độ uốn', straight='ray thẳng', circle='cung tròn', easy='độ uốn tăng đều', jump='bị xô', title5='Hai biểu đồ độ uốn dọc đường ray. Biểu đồ đầu nhảy vọt, biểu đồ sau tăng dần trong 100 mét',
               road=[('Độ dốc 0', ('chỗ ấy nằm ngang,', 'chưa biết gì hơn')), ('Đọc tiếp', ('độ uốn, số thứ ba,', 'số thứ tư, và tiếp nữa')), ('Số đầu tiên khác 0', ('thứ tự và dấu của nó', 'sẽ quyết định')),
                     ('Chẵn, dấu cộng', ('chỗ trũng: pho mát', 'quay về')), ('Chẵn, dấu trừ', ('ngọn đồi: pho mát', 'lăn đi')), ('Lẻ', ('bậc thềm: đường cong', 'xuyên qua tiếp tuyến'))],
               title6='Từ độ dốc 0, đọc tiếp tới số đầu tiên khác 0, và từ đó có ba ngả'),
}
GROUND = '#dfe6d3'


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


def hills():
    """Points of a path with slope 0 at 1 (hill), 3 (hollow) and 5 (shelf), added up from its slope."""
    slope = lambda x: (x - 1) * (x - 3) * (x - 5) ** 2 / (1 + (x - 5) ** 2)
    x, y, out = .15, 0., []
    while x < 5.75:
        out.append((x, y))
        y += slope(x + .005) * .01
        x += .01
    return out


def cheese(s, x, y):
    s.dot(x, y - 11, '#f2c14e', 10)
    s.ring(x, y - 11, 10, '#a58a3f', 2)
    s.dot(x - 3, y - 14, '#a58a3f', 1.8)
    s.dot(x + 4, y - 8, '#a58a3f', 1.8)


def draw(lang, t, num):
    # 1. three level spots
    s = Sheet(700, 300)
    pts = hills()
    p = lambda x, y: (10 + 118 * x, 205 - 46 * y)
    line = [p(x, y) for x, y in pts]
    s.poly([*line, (line[-1][0], 290), (line[0][0], 290)], GROUND)
    s.curve(line, '#7d8c62', 4)
    for x, name in ((1, 'hill'), (3, 'hollow'), (5, 'shelf')):
        u, v = min(line, key=lambda q: abs(q[0] - p(x, 0)[0]))
        s.line(u - 48, v, u + 48, v, INK, 2)
        cheese(s, u, v - 2)
        s.text(u, v + 28, t[name], bold=True)
    u, v = min(line, key=lambda q: abs(q[0] - p(1, 0)[0]))
    s.arrow(u + 18, v - 18, u + 58, v - 6, ORANGE, 2.5)
    s.arrow(u - 18, v - 18, u - 58, v - 6, ORANGE, 2.5)
    u, v = min(line, key=lambda q: abs(q[0] - p(5, 0)[0]))
    s.arrow(u - 18, v - 18, u - 58, v - 2, ORANGE, 2.5)
    s.save('01', lang, t['title1'])

    # 2. A and B with ramps
    s = Sheet(700, 300)
    for x0, sign, name in ((180, 1, 'A'), (520, -1, 'B')):
        y0 = 190 if sign > 0 else 80
        p = lambda x, y, x0=x0, y0=y0: (x0 + 480 * x, y0 - 960 * y)
        s.line(x0 - 150, y0, x0 + 150, y0, PALE, 2)
        s.curve(graph(p, lambda x, name=name: spot(name, x), -.29, .29, -1, 1), '#c4c4c4', 9)
        for x in (-.2, -.1, 0, .1, .2):
            m = sign * slope_a(x)
            y = spot(name, x)
            s.line(*p(x - .045, y - .045 * m), *p(x + .045, y + .045 * m), INK, 2.5)
        s.dot(x0, y0, ORANGE, 6)
        s.text(x0, 285, t['a'] if sign > 0 else t['b'], bold=True)
        one, two = (t['falls'], t['rises']) if sign > 0 else (t['rises'], t['falls'])
        far = y0 + 34 if sign > 0 else y0 - 24
        s.text(x0 - 105, far, one, size=15)
        s.text(x0, far, t['level'], size=15)
        s.text(x0 + 105, far, two, size=15)
        for x in (-2, -1, 0, 1, 2):
            s.text(x0 + 48 * x, 254, f'{num(x)} m' if x else num(0), GREY, size=13)
    s.save('02', lang, t['title2'])

    # 3. the path in one piece
    s = Sheet(700, 400)
    p = s.plane(360, 110, 95, xs=(-3, 3), ys=(-18, 4), step=1, unit_y=14, grid=False, num=num, names=('', 'm'), numbers=False)
    for k in (-3, -2, 1, 2):
        s.line(p(k, 0)[0], 106, p(k, 0)[0], 114, GREY, 1.5)
        s.text(p(k, 0)[0], 100, num(k), GREY, size=14)
    s.text(p(-1, 0)[0], 130, num(-1), GREY, size=14)
    s.text(p(3, 0)[0] - 10, 134, 'x (100 m)', size=15)
    for k in (-18, -10, -2, 2):
        s.line(356, p(0, k)[1], 364, p(0, k)[1], GREY, 1.5)
        s.text(350 if k < 0 else 372, p(0, k)[1] + (5 if k != -2 else 20), num(k), GREY, at='end' if k < 0 else 'start', size=14)
    s.line(*p(-3, -2), *p(2.3, -2), ORANGE, 1.5, '6 5')
    s.curve(graph(p, path, -3, 2.3, -18.1, 4.6), INK, 3)
    s.dot(*p(-1, 2), BLUE, 6)
    s.dot(*p(1, -2), BLUE, 6)
    s.dot(*p(-2, -2), ORANGE, 6)
    s.dot(*p(-3, -18), ORANGE, 6)
    s.text(p(-1, 2)[0], p(0, 2)[1] - 14, t['hill'], bold=True)
    s.text(p(1, -2)[0], p(0, -2)[1] + 26, t['hollow'], bold=True)
    s.text(p(-2, -2)[0] + 12, p(0, -2)[1] + 24, t['same'], at='start', size=15)
    s.text(p(-3, -18)[0] + 14, p(0, -18)[1] + 5, t['deep'], at='start', size=15)
    s.save('03', lang, t['title3'])

    # 4. C, D, E
    s = Sheet(700, 270)
    for x0, name, words in ((125, 'C', 'x³'), (350, 'D', 'x⁴'), (575, 'E', '−x⁴')):
        p = lambda x, y, x0=x0: (x0 + 180 * x, 122 - 640 * y)
        s.line(x0 - 100, 122, x0 + 100, 122, INK, 1.5)
        s.curve(graph(p, lambda x, name=name: spot(name, x), -.5, .5, -1, 1), BLUE, 3.5)
        s.dot(x0, 122, ORANGE, 6)
        s.text(x0, 28, f'{name}: {words}', bold=True)
        kind = {'C': 'shelf', 'D': 'hollow', 'E': 'hill'}[name]
        s.text(x0, 258, t[kind])
        s.text(x0 - 90, 142 if name != 'E' else 112, '−' + t['left'], GREY, size=13)
        s.text(x0 + 90, 142 if name != 'E' else 112, t['left'], GREY, size=13)
    s.save('04', lang, t['title4'])

    # 5. rails
    s = Sheet(700, 370)
    x0, unit = 90, 1.75
    for y0, soft in ((150, 0), (325, 1)):
        s.arrow(x0, y0, 670, y0, GREY, 1.5, head=8)
        s.arrow(x0, y0, x0, y0 - 115, GREY, 1.5, head=8)
        s.text(x0 + 8, y0 - 116, t['bend'], at='start', size=15)
        top = y0 - 75
        s.text(x0 - 10, top + 5, f'1/{R}', GREY, at='end', size=14)
        s.text(x0 - 10, y0 + 5, num(0), GREY, at='end', size=14)
        s.line(x0, top, 650, top, PALE, 1.5)
        a = 290
        b = a + LONG * unit * soft
        s.line(x0, y0, a, y0, BLUE, 5)
        s.line(a, y0, b, top, ORANGE, 4)
        s.line(b, top, 645, top, BLUE, 5)
        s.text((x0 + a) / 2, y0 - 14, t['straight'], size=15)
        s.text((b + 645) / 2, top - 14, t['circle'], size=15)
        if soft:
            s.text((a + b) / 2 + 26, y0 - 18, t['easy'], at='start', size=15)
            s.size(a, y0 + 24, b, y0 + 24, '')
            s.text(b + 12, y0 + 29, f'{LONG} m', at='start', size=15)
        else:
            s.text(a + 12, y0 - 32, t['jump'], at='start', size=15)
    s.save('05', lang, t['title5'])

    # 6. the road
    s = Sheet(700, 260)
    r = t['road']
    boxes(s, [(12 + 240 * (i % 3), 12 + 146 * (i // 3), *r[i]) for i in range(6)], [(0, 1), (1, 2), (2, 3), (2, 4), (2, 5)])
    s.save('06', lang, t['title6'])


both(draw, TEXT)
