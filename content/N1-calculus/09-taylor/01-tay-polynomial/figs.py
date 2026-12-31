"""The five pictures of tale 9.1. The numbers come from sums.py."""
import os
import sys
from math import exp

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import LEFT, REACH, cube, horn, steep

TEXT = {
    'en': dict(horn='The horn', needle='needle', mouth='mouth', nail='nail', ten='10 cm', cm='cm', wall='After the winter', glass='Under the glass',
               one=('height 1, slope 1,', 'bend 1, ...'), title1='A gramophone horn from the side, the wall with the scraps, and one scrap under a strong glass',
               right='to the right of the nail (cm)', radius='radius (cm)', ramp='ramp', oliver="Oliver's copy", true='horn', half='with half of the square',
               title2='The horn and three copies close to the nail', holds='Orange: here the copy is right to 1 mm.', title3='Four copies of the horn with more and more numbers',
               full='T₃ is the curve', title4='The curve x cubed, and its copies with two, three and four numbers at the nail 1',
               slide='slide', wallx='wall', title5='The slide 1/(1-x) and three of its copies',
               road=[('The scrap', ('height, slope, bend', 'and so on')), ('The powers', ('x to the k says one', 'number, and it is k!')), ('Taylor polynomial', ('one more number,', 'one more piece')),
                     ('A polynomial', ('is its own copy,', 'at each place')), ('The horn', ('more numbers, and the', 'copy holds farther')), ('The slide', ('behind the wall', 'no number helps'))],
               title6='The scrap leads to the powers and to the Taylor polynomial. Then the way forks into three cases'),
    'vi': dict(horn='Loa kèn', needle='đầu kim', mouth='miệng loa', nail='đinh', ten='10 cm', cm='cm', wall='Sau mùa đông', glass='Dưới kính lúp',
               one=('cao 1, dốc 1,', 'uốn 1, ...'), title1='Loa kèn nhìn ngang, bức tường còn các mẩu giấy, và một mẩu giấy dưới kính lúp',
               right='cách đinh về bên phải (cm)', radius='bán kính (cm)', ramp='vạch dốc', oliver='bản của Oliver', true='loa kèn', half='với nửa bình phương',
               title2='Loa kèn và ba bản chép ở sát cây đinh', holds='Màu cam: chỗ bản chép sai không tới 1 mm.', title3='Bốn bản chép loa kèn, mỗi bản dùng nhiều số hơn',
               full='T₃ trùng với nó', title4='Đường x mũ ba và các bản chép dùng hai, ba, bốn số ở cây đinh 1',
               slide='cầu trượt', wallx='bức tường', title5='Cầu trượt 1/(1-x) và ba bản chép của nó',
               road=[('Mẩu giấy', ('độ cao, độ dốc,', 'độ uốn, vân vân')), ('Các lũy thừa', ('x mũ k chỉ nói một số,', 'và số đó là k!')), ('Đa thức Taylor', ('thêm một số,', 'thêm một mảnh')),
                     ('Đa thức', ('là bản chép của chính', 'mình, ở mọi chỗ')), ('Loa kèn', ('thêm số thì bản chép', 'đúng xa hơn')), ('Cầu trượt', ('sau bức tường, thêm', 'số cũng vô ích'))],
               title6='Từ mẩu giấy tới các lũy thừa rồi tới đa thức Taylor. Sau đó đường chia làm ba ngả'),
}


def graph(p, f, a, b, low, high, steps=300):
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


def draw(lang, t, num):
    # 1. the horn, the wall, the scrap under the glass
    s = Sheet(700, 350)
    x0, y0, u = 160, 180, 52
    up = [(x0 + u * i / 20, y0 - u * exp(i / 20)) for i in range(-40, 21)]
    down = [(x, 2 * y0 - y) for x, y in up]
    s.poly(up + down[::-1], SAND, None)
    s.curve(up, BLUE, 3)
    s.curve(down, GREY, 1.5)
    s.arrow(35, y0, 245, y0, GREY, 1.5, head=8)
    s.text(250, y0 + 5, 'x', at='start')
    s.line(x0, y0, x0, y0 - u, INK, 1.5, '4 4')
    s.dot(x0, y0 - u, ORANGE, 5)
    s.text(x0 - 8, y0 - u - 10, t['nail'], at='end')
    s.text(x0 + 5, y0 - 20, t['ten'], at='start', size=14)
    for k in (-2, -1, 1):
        s.text(x0 + k * u - (14 if k == 1 else 0), y0 + 42, num(k), GREY, size=14)
    s.text(x0 - 2 * u, y0 - 22, t['needle'], size=15)
    s.text(x0 + u, 28, t['mouth'], size=15)
    s.text(x0 - 40, 345, t['horn'], bold=True)
    s.text(370, 345, t['wall'], bold=True)
    s.rect(290, 60, 160, 220, SAND)
    for i in range(3):
        for j in range(3):
            x, y = 318 + 52 * i, 92 + 52 * j
            s.dot(x, y, '#ffffff', 7)
            s.ring(x, y, 7, colour=GREY, width=1, dash='')
            s.line(x - 4, y + 3, x + 4, y - 3, BLUE, 1.5)
            s.dot(x, y, ORANGE, 2)
    s.add(kit.cat(370, 280, 1.0))
    s.line(422, 196, 482, 172, GREY, 1.2, '5 4')
    cx, cy, r = 575, 150, 92
    s.dot(cx, cy, '#ffffff', r)
    s.ring(cx, cy, r, colour=INK, width=5, dash='')
    s.line(cx + 66, cy + 66, cx + 112, cy + 112, INK, 9)
    p = lambda x, y: (cx + 150 * x, cy - 150 * (y - 1))
    s.curve([p(i / 100, exp(i / 100)) for i in range(-46, 38)], BLUE, 4)
    s.dot(cx, cy, ORANGE, 7)
    s.text(cx + 14, cy + 22, t['nail'], at='start')
    for i, line in enumerate(t['one']):
        s.text(cx - 10, 278 + 21 * i, line)
    s.text(cx, 345, t['glass'], bold=True)
    s.save('01', lang, t['title1'])

    # 2. close to the nail
    s = Sheet(700, 370)
    x0, y0, a, b = 80, 315, 215, 112
    p = lambda x, y: (x0 + a * x, y0 - b * (y - 10))
    for k in range(5):
        s.line(*p(k / 2, 10), *p(k / 2, 12.4), PALE, 1)
        s.text(p(k / 2, 10)[0], y0 + 20, num(k / 2), GREY, size=14)
    for k in range(5):
        s.line(*p(0, 10 + k / 2), *p(2, 10 + k / 2), PALE, 1)
        s.text(x0 - 10, p(0, 10 + k / 2)[1] + 5, num(10 + k / 2), GREY, at='end', size=14)
    s.arrow(x0, y0, x0 + 2 * a + 22, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, p(0, 12.4)[1] - 12, GREY, 1.5, head=8)
    s.text(x0 + a, y0 + 44, t['right'], size=15)
    s.text(x0 - 40, 22, t['radius'], at='start', size=15)
    line = lambda g: [p(i / 20, 10 * g(i / 200)) for i in range(41)]
    s.curve(line(exp), '#c4c4c4', 9)
    s.curve(line(lambda x: 1 + x), INK, 2)
    s.curve(line(lambda x: 1 + x + x * x), ORANGE, 2.5)
    s.curve(line(lambda x: horn(2, x)), BLUE, 2.5)
    s.dot(*p(0, 10), ORANGE, 6)
    s.text(p(2, 12.4)[0] + 10, p(2, 12.4)[1] + 2, t['oliver'], ORANGE, at='start')
    s.text(p(2, 12.2)[0] + 10, p(2, 12.2)[1] - 1, t['true'], GREY, at='start')
    s.text(p(2, 12.2)[0] + 10, p(2, 12.2)[1] + 18, t['half'], BLUE, at='start', size=14)
    s.text(p(2, 12)[0] + 10, p(2, 12)[1] + 18, t['ramp'], at='start')
    s.save('02', lang, t['title2'])

    # 3. four copies
    s = Sheet(700, 300)
    for k, n in enumerate((1, 2, 3, 7)):
        x0, y0, u = 122 + 172 * k, 190, 48
        p = lambda x, y: (x0 + u * x, y0 - u * y)
        s.line(*p(-2.1, 0), *p(1.15, 0), GREY, 1.5)
        s.curve([p(i / 20, exp(i / 20)) for i in range(-40, 21)], '#c4c4c4', 9)
        s.curve([p(i / 20, horn(n, i / 20)) for i in range(-40, 21)], BLUE, 2.5)
        s.line(*p(-LEFT[n] / 10, 0), *p(min(REACH[n], 10) / 10, 0), ORANGE, 6)
        s.dot(*p(0, 1), ORANGE, 5)
        s.text(x0 - 40, 60, f'T{"₀₁₂₃₄₅₆₇"[n]}', size=20, bold=True)
        if k == 0:
            s.text(*p(-1.95, .42), t['needle'], size=14, at='middle')
            s.text(p(1, 0)[0] + 12, y0 + 22, t['mouth'], size=14, at='end')
    s.text(350, 285, t['holds'])
    s.save('03', lang, t['title3'])

    # 4. Oliver's secret curve
    s = Sheet(700, 330)
    for k, words in enumerate(('T₁', 'T₂', t['full'])):
        p = s.plane(110 + 225 * k, 190, 45, xs=(-1, 2), ys=(-2, 6), unit_y=22, numbers=False)
        for v in (1, 2):
            s.text(p(v, 0)[0], p(v, 0)[1] + 18, num(v), GREY, size=14)
        s.curve(graph(p, lambda x: x**3, -1.3, 2, -2, 6), '#c4c4c4', 9)
        s.curve(graph(p, lambda x: cube(k + 1, x), -1.3, 2.2, -2, 6), BLUE, 2.5)
        s.dot(*p(1, 1), ORANGE, 6)
        s.text(p(.5, -2)[0], 285, words, bold=True)
        if k == 0:
            s.text(p(1, 1)[0] - 10, p(1, 1)[1] - 10, t['nail'], at='end', size=15)
        for v in (4, 6) if k == 1 else (2, 4, 6):
            s.text(p(0, v)[0] - 8, p(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.save('04', lang, t['title4'])

    # 5. the slide
    s = Sheet(700, 400)
    p = s.plane(230, 235, 150, xs=(-1, 2), ys=(-6, 8), unit_y=23, step=1, numbers=False)
    for k in (-1, 1, 2):
        s.text(p(k, 0)[0] + (12 if k == 1 else 0), p(k, 0)[1] + (20 if k < 2 else -9), num(k), GREY, size=14)
    for k in (-6, -4, -2, 2, 4, 6, 8):
        s.text(p(0, k)[0] - 8, p(0, k)[1] + 5, num(k), GREY, at='end', size=14)
    s.text(p(2, 0)[0] + 24, p(2, 0)[1] + 5, 'x', at='start')
    s.line(*p(1, -6), *p(1, 8), INK, 2, '7 6')
    s.text(p(1, -6)[0], p(1, -6)[1] + 20, t['wallx'])
    s.curve(graph(p, lambda x: 1 / (1 - x), -.9, .999, -6, 8, 900), '#c4c4c4', 9)
    s.curve(graph(p, lambda x: 1 / (1 - x), 1.001, 2.1, -6, 8, 900), '#c4c4c4', 9)
    for n, w in ((1, 2), (2, 2), (4, 3)):
        g = graph(p, lambda x: steep(n, x), -.9, 2.1, -6, 8, 900)
        s.curve(g, BLUE, w)
        x, y = g[-1]
        s.text(x + 14, y + (4 if n > 1 else 18), f'T{"₀₁₂₃₄"[n]}', at='start' if n == 1 else 'start', bold=True)
    s.dot(*p(0, 1), ORANGE, 6)
    s.text(p(0, 1)[0] + 10, p(0, 1)[1] + 18, t['nail'], at='start', size=15)
    s.text(p(1.55, -1.8)[0] + 30, p(1.55, -1.8)[1] + 32, t['slide'], at='start')
    s.text(p(-1, .5)[0] - 2, p(-1, .5)[1] + 5, t['slide'], at='end')
    s.save('05', lang, t['title5'])

    # 6. the road
    s = Sheet(700, 260)
    r = t['road']
    boxes(s, [(12 + 240 * (i % 3), 12 + 146 * (i // 3), *r[i]) for i in range(6)], [(0, 1), (1, 2), (2, 3), (2, 4), (2, 5)])
    s.save('06', lang, t['title6'])


both(draw, TEXT)
