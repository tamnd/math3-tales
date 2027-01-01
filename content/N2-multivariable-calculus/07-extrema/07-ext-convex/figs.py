"""The seven pictures of N2 7.7: walking down in the fog."""
import runpy
from math import hypot
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import STEPS, f, hut, walk

land = runpy.run_path(str(Path(__file__).parent.with_name('01-ext-critical') / 'land.py'))
LINE = '#c9a27c'
GREEN = '#3a7d44'
TEXT = {
    'en': dict(
        map='the map', space='from the south', x='100 m east', y='100 m north', down='down', well='the well', start='start', who=['Professor Abel, t = 0.01', 'Alice, t = 0.1', 'Oliver, t = 0.21'], steps='number of steps', height='height (10 m)', best='best', far='after 10 steps',
        valley=['bends 1 and 10, t = 2/11', 'bends 1 and 2, t = 2/3'], factor=['each step leaves 9/11 of the way', 'each step leaves 1/3 of the way'], rope='rope', hull=['a convex ground', 'not a convex ground'], low='level and lowest', not_low='level, but not lowest', ends=['ends in the hollow', 'stops on the pass', 'leaves the map'],
        road=[('Feel the slope', 'here, with the stick'), ('Go against it', 'stride times slope'), ('Fell enough?', 'if not, halve the stride'), ('Nearly level?', 'if not, feel again')],
        titles=['The valley with the start at (4, 1). The steepest way down does not point to the well', 'The walks of Professor Abel, Alice and Oliver on the map', 'The height after each step for four strides', 'Two valleys with the best stride for each', 'A rope over a convex ground and over a ground with a hill', 'Three walks down on the map of the hut', 'The rule for the fog in four steps']),
    'vi': dict(
        map='bản đồ', space='nhìn từ phía nam', x='100 m về đông', y='100 m về bắc', down='xuống', well='giếng', start='xuất phát', who=['Giáo sư Abel, t = 0,01', 'Alice, t = 0,1', 'Oliver, t = 0,21'], steps='số bước', height='độ cao (10 m)', best='tốt nhất', far='sau 10 bước',
        valley=['độ cong 1 và 10, t = 2/11', 'độ cong 1 và 2, t = 2/3'], factor=['sau mỗi bước còn 9/11 quãng đường', 'sau mỗi bước còn 1/3 quãng đường'], rope='sợi dây', hull=['mặt đất lồi', 'mặt đất không lồi'], low='nằm ngang và thấp nhất', not_low='nằm ngang, chưa thấp nhất', ends=['đến chỗ trũng', 'dừng ở đèo', 'ra khỏi bản đồ'],
        road=[('Dò độ dốc', 'tại đây, bằng cây gậy'), ('Đi ngược lại', 'hệ số nhân độ dốc'), ('Đã xuống đủ?', 'chưa thì chia đôi'), ('Gần nằm ngang?', 'chưa thì dò lại')],
        titles=['Thung lũng với chỗ xuất phát (4; 1). Hướng xuống dốc nhất không chỉ về phía cái giếng', 'Đường đi của giáo sư Abel, Alice và Oliver trên bản đồ', 'Độ cao sau mỗi bước với bốn hệ số bước', 'Hai thung lũng, mỗi nơi một hệ số bước tốt nhất', 'Sợi dây trên mặt đất lồi và trên mặt đất có đồi', 'Ba lối đi xuống trên bản đồ nhà gỗ', 'Quy tắc đi trong sương gồm bốn việc']),
}


def ground(s, q, box, levels, w=10, width=1.5):
    for z in levels:
        for chain in land['contour'](lambda x, y: f(x, y, w), z + 1e-9, box, 90):
            s.curve([q(*c) for c in [*chain[::2], chain[-1]]], LINE, width)


def first(t, num, lang):
    s = Sheet(700, 330)
    q = Sheet().plane(75, 160, 62, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
    s.text(215, 26, t['map'], bold=True)
    s.text(550, 26, t['space'], bold=True)
    box = (-.78, 5, -1.6, 1.6)
    ground(s, q, box, (.5, 2, 4.5, 8, 13, 18))
    for v in range(5):
        s.text(q(v, 0)[0], 284, num(v), GREY, size=14)
    for v in (-1, 0, 1):
        s.text(18, q(0, v)[1] + 5, num(v), GREY, size=14, at='end')
    s.text(205, 312, t['x'], size=15)
    s.text(6, 52, t['y'], at='start', size=15)
    s.line(*q(4, 1), *q(0, 0), GREY, 2, '6 5')
    s.arrow(*q(4, 1), *q(3.6, 0), BLUE, 4)
    s.dot(*q(4, 1), ORANGE, 7)
    s.dot(*q(0, 0), INK, 6)
    s.rect(q(0, 0)[0] - 40, q(0, 0)[1] + 9, 80, 19, '#fff', r=4, opacity=.85)
    s.text(q(0, 0)[0], q(0, 0)[1] + 24, t['well'], size=14)
    s.rect(q(4, 1)[0] + 4 - (36 if lang == 'vi' else 20), q(4, 1)[1] - 26, 72 if lang == 'vi' else 40, 17, '#fff', r=4, opacity=.85)
    s.text(q(4, 1)[0] + 4, q(4, 1)[1] - 12, t['start'], size=14, bold=True)
    a = 50 if lang == 'vi' else 44
    s.rect(q(3.7, 0)[0] - 18 - a, q(0, .2)[1] - 14, a + 4, 19, '#fff', r=4, opacity=.85)
    s.text(q(3.7, 0)[0] - 16, q(0, .2)[1], t['down'], BLUE, at='end', size=14, bold=True)
    sp = land['Space'](470, 205, 36, 6.5, -24, 40)
    sp.surface(s, f, (-1, 5, -1.6, 1.6), 24, 0, 25)
    s.curve([sp(4 - 4 * k / 20, 1 - k / 20, f(4 - 4 * k / 20, 1 - k / 20)) for k in range(21)], GREY, 2)
    way = [sp(4 - .4 * k / 10, 1 - k / 10, f(4 - .4 * k / 10, 1 - k / 10)) for k in range(11)]
    s.curve(way[:9], BLUE, 4)
    s.arrow(*way[8], *way[10], BLUE, 4, head=9)
    s.dot(*sp(4, 1, 13), ORANGE, 6)
    s.dot(*sp(0, 0, 0), INK, 5)
    s.save('01', lang, t['titles'][0])


def three(t, num, lang):
    s = Sheet(700, 250)
    for k, (key, name) in enumerate(zip(('small', 'good', 'long'), t['who'], strict=True)):
        q = Sheet().plane(36 + 233 * k, 135, 43, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
        s.text(118 + 233 * k, 26, name, bold=True, size=15)
        ground(s, q, (-.6, 4.5, -1.95, 1.95), (.5, 2, 4.5, 8, 13, 18), width=1.2)
        way = [tuple(map(float, c)) for c in walk(STEPS[key], 10 if k < 2 else 6)]
        s.curve([q(*c) for c in way], BLUE, 2.5)
        for c in way[1:]:
            s.dot(*q(*c), BLUE, 4)
        s.dot(*q(4, 1), ORANGE, 6)
        s.dot(*q(0, 0), INK, 5)
        s.rect(q(0, 0)[0] - 27, q(0, 0)[1] + 9, 58, 18, '#fff', r=4, opacity=.85)
        s.text(q(0, 0)[0] + 2, q(0, 0)[1] + 23, t['well'], size=14)
    s.save('02', lang, t['titles'][1])


def heights(t, num, lang):
    s = Sheet(700, 380)

    def q(k, z):
        return 70 + 48 * k, 320 - 8.2 * z
    for z in range(0, 35, 5):
        s.line(*q(0, z), *q(10, z), PALE if z else GREY, 1.2)
        s.text(58, q(0, z)[1] + 5, num(z), GREY, at='end', size=14)
    for k in range(11):
        s.text(q(k, 0)[0], 342, str(k), GREY, size=14)
    names = dict(small=(GREY, '0.01'), good=(BLUE, '0.1'), best=(GREEN, '2/11'), long=(ORANGE, '0.21'))
    for key, (colour, _) in names.items():
        way = [float(f(*c)) for c in walk(STEPS[key], 10)]
        s.curve([q(k, z) for k, z in enumerate(way)], colour, 2.5)
        for k, z in enumerate(way):
            s.dot(*q(k, z), colour, 4)
    for key, dy in (('small', 0), ('good', -12), ('best', 6), ('long', 0)):
        colour, word = names[key]
        end = float(f(*walk(STEPS[key], 10)[-1]))
        word = 't = ' + (word.replace('.', ',') if lang == 'vi' else word) + (f' ({t["best"]})' if key == 'best' else '')
        s.text(q(10, 0)[0] + (16 if key == 'best' else 12), q(0, end)[1] + 5 + dy, word, colour, at='start', size=15, bold=True)
    s.text(20, 30, t['height'], at='start', size=15)
    s.text(310, 368, t['steps'], size=15)
    s.save('03', lang, t['titles'][2])


def zigzag(t, num, lang):
    s = Sheet(700, 270)
    for k, (w, step) in enumerate(((10, 2 / 11), (2, 2 / 3))):
        q = Sheet().plane(50 + 350 * k, 145, 66, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)
        s.text(170 + 350 * k, 26, t['valley'][k], bold=True, size=15)
        ground(s, q, (-.6, 4.4, -1.35, 1.35), (.5, 2, 4.5, 8, 13) if k == 0 else (.1, .5, 2, 4.5, 8), w)
        way = walk(step, 12, (4., 1.), w)
        s.curve([q(*c) for c in way], BLUE, 2.5)
        for c in way[1:]:
            s.dot(*q(*c), BLUE, 3.5)
        s.dot(*q(4, 1), ORANGE, 6)
        s.dot(*q(0, 0), INK, 5)
        s.text(170 + 350 * k, 258, t['factor'][k], size=15)
    s.save('04', lang, t['titles'][3])


def rope(t, num, lang):
    s = Sheet(700, 280)

    def bowl(x):
        return .5 * x * x

    def hill(x):
        return .5 * (x * x - 2) ** 2 * .5 + .18 * x + .35
    for k, (g, a, b, low) in enumerate(((bowl, -1.9, 1.5, 0), (hill, -1.47, 1.35, 1.37))):
        def p(x, z, k=k):
            return 175 + 350 * k + 70 * x, 215 - 62 * z
        s.text(175 + 350 * k, 26, t['hull'][k], bold=True)
        pts = [p(-2.1 + 4.2 * i / 80, g(-2.1 + 4.2 * i / 80)) for i in range(81)]
        s.poly([*pts, (p(2.1, 0)[0], 235), (p(-2.1, 0)[0], 235)], SAND)
        s.curve(pts, INK, 3)
        s.line(*p(a, g(a)), *p(b, g(b)), ORANGE, 3)
        s.dot(*p(a, g(a)), ORANGE, 6)
        s.dot(*p(b, g(b)), ORANGE, 6)
        x = (a + b) / 2
        s.text(p(x, 0)[0] + (0 if k == 0 else 12), p(0, (g(a) + g(b)) / 2)[1] + (-14 if k == 0 else 26), t['rope'], ORANGE, size=15, bold=True)
        s.line(p(low, 0)[0] - 30, p(0, g(low))[1], p(low, 0)[0] + 30, p(0, g(low))[1], BLUE, 5)
        s.text(175 + 350 * k, 262, t['low' if k == 0 else 'not_low'], BLUE, size=15, bold=True)
    s.save('06', lang, t['titles'][4])


def at_hut(t, num, lang):
    s = Sheet(700, 370)
    q = Sheet().plane(190, 170, 72, xs=(0, 0), ys=(0, 0), grid=False, numbers=False)

    def h(x, y):
        return 1200 + 100 * (3 * x - x ** 3 + 3 * y - y ** 3)
    land['lines'](s, h, [900, 1000, 1100, 1200 + 1e-6, 1300, 1400, 1500], q, (-2, 2, -2, 2), 800, 1600, width=1.5)
    for v in range(-2, 3):
        s.text(q(v, 0)[0], 334, num(v), GREY, size=14)
        s.text(34, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.rect(*q(-2, 2), 288, 288, stroke=GREY)
    s.text(190, 360, t['x'].replace('100 m', 'km'), size=15)
    for (start, colour) in (((.9, .2), BLUE), ((1, -.5), INK), ((1.1, .2), ORANGE)):
        way = hut(*start, t=.0004, n=90)
        s.curve([q(*c) for c in way], colour, 3)
        s.dot(*q(*start), colour, 5)
        if colour != ORANGE:
            s.ring(*q(*way[-1]), 8, colour=colour, width=3, dash='')
        else:
            (a, b), (c, d) = q(*way[-4]), q(*way[-1])
            k = hypot(c - a, d - b)
            s.arrow(a, b, c + 8 * (c - a) / k, d + 8 * (d - b) / k, colour, 3)
    for k, (colour, word) in enumerate(zip((BLUE, INK, ORANGE), t['ends'], strict=True)):
        y = 120 + 44 * k
        s.line(400, y, 440, y, colour, 3.5)
        s.dot(400, y, colour, 5)
        s.text(456, y + 5, word, at='start', size=16)
    s.save('05', lang, t['titles'][5])


def draw(lang, t, num):
    for picture in (first, three, heights, zigzag, rope, at_hut):
        picture(t, num, lang)
    s = Sheet(700, 150)
    for k, (title, line) in enumerate(t['road']):
        x = 8 + 173 * k
        s.rect(x, 20, 156, 68, SAND, INK, r=9)
        s.text(x + 78, 49, title, bold=True, size=15)
        s.text(x + 78, 71, line, size=14)
        if k < 3:
            s.arrow(x + 157, 54, x + 172, 54, INK, 2, head=8)
    s.curve([(x, y) for x, y in ((605, 90), (605, 122), (86, 122), (86, 102))], INK, 2)
    s.arrow(86, 112, 86, 92, INK, 2, head=9)
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
