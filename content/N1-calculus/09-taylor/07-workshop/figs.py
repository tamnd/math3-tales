"""The five pictures of the workshop of Chapter 9. The numbers come from sums.py."""
import os
import sys
from math import ceil, cos, floor, pi, radians, sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CANDLE, bell, bell_copy, brook, gap, reach, wave

TEXT = {
    'en': dict(ruler='ruler', gap='gap', title1='A piece of a round plate under a ruler that touches it. At 4 centimetres from the nail the gap is 7 millimetres',
               candle='candle', coffee='coffee', paper='the paper, unrolled', title2='A candle held at a slant in a cup of coffee, and the unrolled paper with a stain whose edge is a wave',
               stain='edge of the stain', title3='The sine on the paper in centimetres with the copies T1, T3 and T5 and the places where they leave it by half a millimetre',
               bell='the bell', title4='The curve 1/(1+x²) from minus 2 to 2 with its copies of degree 4 and 10, which leave it near minus 1 and 1',
               brook='the brook', title5='A meadow with three straight sides and a brook. 40 squares lie inside it, and 54 cover it'),
    'vi': dict(ruler='thước', gap='khe hở', title1='Một mảnh đĩa tròn nằm dưới cây thước chạm vào nó. Cách cây đinh 4 xentimét, khe hở là 7 milimét',
               candle='cây nến', coffee='cà phê', paper='tờ giấy đã trải ra', title2='Cây nến cầm nghiêng trong tách cà phê, và tờ giấy trải ra có vết cà phê với mép là một con sóng',
               stain='mép vết cà phê', title3='Đường sin trên giấy, tính bằng xentimét, với các bản chép T1, T3, T5 và những chỗ chúng rời nó nửa milimét',
               bell='cái chuông', title4='Đường 1/(1+x²) từ âm 2 đến 2 với các bản chép bậc 4 và bậc 10, rời khỏi nó ở gần âm 1 và 1',
               brook='con suối', title5='Đồng cỏ có ba cạnh thẳng và một con suối. 40 ô nằm bên trong, 54 ô phủ kín nó'),
}
BROWN, WAX = '#8a5a33', '#f6ecd2'


def graph(p, f, a, b, low, high, steps=400):
    """The points of the graph of f from a to b that lie between low and high."""
    xs = [a + (b - a) * i / steps for i in range(steps + 1)]
    return [p(x, f(x)) for x in xs if low <= f(x) <= high]


def draw(lang, t, num):
    # 1. the piece of the plate
    s = Sheet(700, 270)
    p = lambda x, g: (300 + 45 * x, 70 + 45 * g)
    rim = [p(x / 20, gap(abs(x) / 20)) for x in range(-90, 141)]
    s.poly([*rim, p(6.1, 4.0), p(4.2, 3.0), p(2.6, 3.7), p(.8, 2.5), p(-1.2, 3.3), p(-2.8, 2.4), p(-3.6, 2.8)], WAX, INK)
    s.curve(rim, INK, 4)
    s.rect(p(-5.6, 0)[0], 42, 45 * 14, 28, SAND, GREY)
    for i in range(-5, 9):
        s.line(p(i, 0)[0], 70, p(i, 0)[0], 60, GREY, 1.5)
        if i >= 0:
            s.text(p(i, 0)[0], 57, num(i), GREY, size=13)
    s.text(p(-3.6, 0)[0], 58, t['ruler'], GREY, size=14)
    x, y = p(4, 0)
    s.line(x, y, x, p(4, gap(4))[1], ORANGE, 4)
    s.line(x, p(4, gap(4))[1] + 6, x, 130, ORANGE, 1.5)
    s.text(x, 150, f"{t['gap']} 7 mm", ORANGE, bold=True)
    s.dot(*p(0, 0), ORANGE, 7)
    s.save('01', lang, t['title1'])

    # 2. the candle in the coffee
    s = Sheet(700, 300)
    c, k = cos(radians(45)), sin(radians(45))
    q = lambda along, across: (165 + along * c + across * k, 175 - along * k + across * c)
    s.poly([(50, 175), (280, 175), (262, 265), (68, 265)], '#c9a27c')
    r = 28
    s.poly([q(-62, -r), q(135, -r), q(135, r), q(-62, r)], WAX, INK)
    s.poly([q(-62, -r), q(-r, -r), q(r, r), q(-62, r)], '#a9744a')
    s.line(50, 175, 280, 175, BROWN, 3)
    s.curve([(45, 150), (66, 268), (264, 268), (285, 150)], INK, 3)
    s.curve([q(135, 0), q(148, 0)], INK, 2)
    s.text(214, 50, t['candle'], at='end', size=15)
    s.text(250, 252, t['coffee'], INK, at='end', size=15)
    s.arrow(305, 160, 355, 160, INK, 2.5)
    p = lambda x, y: (385 + 44 * x, 160 - 44 * y)
    s.rect(385, 65, 44 * 2 * pi, 170, WAX, INK)
    edge = [p(2 * pi * i / 120, sin(2 * pi * i / 120)) for i in range(121)]
    s.poly([*edge, (385 + 88 * pi, 235), (385, 235)], '#c9a27c')
    s.curve(edge, BROWN, 4)
    s.text(385 + 44 * pi, 262, t['paper'], size=15)
    s.save('02', lang, t['title2'])

    # 3. the copies on the stain
    s = Sheet(700, 330)
    p = lambda x, y: (75 + 80 * x, 160 - 54 * y)
    s.arrow(75, 160, 640, 160, GREY, 1.5, head=8)
    s.line(75, 30, 75, 290, GREY, 1.5)
    for i in range(1, 7):
        s.line(p(i, 0)[0], 156, p(i, 0)[0], 164, GREY, 1.5)
        s.text(p(i, 0)[0] + 13 * (i == 5), 149 if i == 5 else 181, f'{i} cm', GREY, size=13)
    for i in (-2, -1, 0, 1, 2):
        s.text(66, p(0, i)[1] + 5, num(i), GREY, at='end', size=13)
    s.curve(graph(p, lambda x: 2 * sin(x / 2), 0, 6.6, -3, 3), '#c79a72', 9)
    for n, end in ((1, 2.4), (3, 5.7), (5, 6.6)):
        s.curve(graph(p, lambda x, n=n: CANDLE * wave(n, x / CANDLE), 0, end, -2.4, 2.4), BLUE, 2.5)
        s.dot(*p(reach(n), 2 * sin(reach(n) / 2)), ORANGE, 6)
    s.dot(*p(0, 0), INK, 6)
    s.text(p(2.4, 0)[0] + 8, p(0, 2.4)[1] + 2, 'T₁', BLUE, at='start', bold=True)
    s.text(p(5.65, 0)[0] - 14, p(0, -2.2)[1], 'T₃', BLUE, at='end', bold=True)
    s.text(p(5.7, 0)[0], p(0, 1.55)[1], 'T₅', BLUE, at='start', bold=True)
    s.text(p(6.6, 0)[0] - 6, p(0, -.75)[1], t['stain'], BROWN, at='middle', size=14)
    s.save('03', lang, t['title3'])

    # 4. the bell
    s = Sheet(700, 330)
    p = lambda x, y: (350 + 160 * x, 235 - 130 * y)
    s.arrow(20, 235, 685, 235, GREY, 1.5, head=8)
    for x in (-2, -1, 0, 1, 2):
        s.line(p(x, 0)[0], 231, p(x, 0)[0], 239, GREY, 1.5)
        s.text(p(x, 0)[0] + (12 if abs(x) == 1 else 0), 256, num(x), GREY, size=14)
    for x in (-1, 1):
        s.line(p(x, 0)[0], 25, p(x, 0)[0], 310, ORANGE, 2, '7 6')
    s.curve(graph(p, bell, -2, 2, -1, 2), '#c4c4c4', 9)
    for n in (4, 10):
        s.curve(graph(p, lambda x, n=n: bell_copy(n, x), -1.3, 1.3, -.55, 1.6, 900), BLUE, 2.5)
    s.dot(*p(0, 1), ORANGE, 7)
    s.text(p(1.22, 0)[0], p(0, 1.5)[1], 'T₄', BLUE, at='start', bold=True)
    s.text(p(1.12, 0)[0], p(0, -.45)[1], 'T₁₀', BLUE, at='start', bold=True)
    s.text(p(1.75, 0)[0], p(0, .42)[1], t['bell'], GREY, bold=True)
    s.save('04', lang, t['title4'])

    # 5. the meadow
    s = Sheet(700, 330)
    p = lambda x, y: (120 + 46 * x, 310 - 46 * y)
    for i in range(10):
        ys = [brook(i + j / 200) for j in range(201)]
        for j in range(ceil(max(ys))):
            s.rect(*p(i, j + 1), 46, 46, '#9fbf86' if j < floor(min(ys)) else '#e3ecd6', '#ffffff')
    s.line(*p(0, 0), *p(10, 0), INK, 3)
    s.line(*p(0, 0), *p(0, brook(0)), INK, 3)
    s.line(*p(10, 0), *p(10, brook(10)), INK, 3)
    s.curve(graph(p, brook, 0, 10, 0, 7), BLUE, 5)
    s.text(p(10, 0)[0] + 10, p(0, brook(10))[1] + 5, t['brook'], BLUE, at='start', bold=True)
    s.save('05', lang, t['title5'])


both(draw, TEXT)
