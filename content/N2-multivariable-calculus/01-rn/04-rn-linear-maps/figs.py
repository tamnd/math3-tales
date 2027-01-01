"""The six pictures of N2 1.4, drawn from the numbers in sums.py."""
import math

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ROAD, G, stretch, wash

TEXT = {
    'en': dict(
        before='before', after='after', east='east', northeast='north-east', north='north', west='west', length='length after the wash', longest='longest', shortest='shortest',
        entry='largest number', root='root of all squares', steep='steepest place {}',
        road=[('The bar slides', '(x, y) becomes (x + y, y)'), ('Ask length 1', 'the edge of the spot'), ('The one between', 'longer than east or north'),
              ('One number', 'the operator norm'), ('A promise', 'for all arrows, near is near'), ('No largest one', 'waves closer and closer')],
        titles=['A square grid with a disc and three arrows, and beside it the same grid leaning to the right with an oval and the three arrows (1, 0), (1, 1) and (7, 4)',
                'A curve over the angles 0 to 180 degrees that begins at 1, has the top 1.618 at 58.3 degrees, passes 1.414 at 90 and has the lowest point 0.618 at 148.3',
                'A circle with two arrows at a right angle, and a leaning oval with the same two arrows of the lengths 1.618 and 0.618',
                'A line of numbers from 1 to 1.8 with marks at 1, 1.414, 1.581, 1.618 and 1.732',
                'One, two and five waves of the same height on the same length, with the steepness 6.3, 12.6 and 31.4',
                'Six boxes: the bar slides, ask length 1, the one between, one number, a promise, no largest one']),
    'vi': dict(
        before='trước', after='sau', east='đông', northeast='đông bắc', north='bắc', west='tây', length='độ dài sau khi giặt', longest='dài nhất', shortest='ngắn nhất',
        entry='số lớn nhất', root='căn của tổng mọi bình phương', steep='chỗ dốc nhất {}',
        road=[('Thanh gỗ trượt', '(x; y) thành (x + y; y)'), ('Hỏi mũi tên dài 1', 'mép của vết súp'), ('Mũi tên ở giữa', 'dài hơn đông và bắc'),
              ('Một con số', 'chuẩn toán tử'), ('Một lời hứa', 'mọi mũi tên, gần vẫn gần'), ('Không có số lớn nhất', 'sóng mỗi lúc một sát nhau')],
        titles=['Lưới ô vuông với hình tròn và ba mũi tên, bên cạnh là lưới ấy ngả sang phải với hình bầu dục và ba mũi tên (1; 0), (1; 1) và (7; 4)',
                'Đường cong trên các góc từ 0 đến 180 độ: bắt đầu ở 1, đỉnh 1,618 ở 58,3 độ, qua 1,414 ở 90 độ, thấp nhất 0,618 ở 148,3 độ',
                'Đường tròn với hai mũi tên vuông góc, và hình bầu dục nghiêng với hai mũi tên ấy, dài 1,618 và 0,618',
                'Trục số từ 1 đến 1,8 với các dấu ở 1; 1,414; 1,581; 1,618 và 1,732',
                'Một, hai và năm làn sóng cao bằng nhau trên cùng một quãng, với độ dốc 6,3; 12,6 và 31,4',
                'Sáu ô: thanh gỗ trượt, hỏi mũi tên dài 1, mũi tên ở giữa, một con số, một lời hứa, không có lớn nhất']),
}


def pair(v, num):
    return '(' + ('; ' if num(.5) == '0,5' else ', ').join(num(float(x)) for x in v) + ')'


def same(x, y):
    return x, y


CIRCLE = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 360, 4)]


def maps(t, num):
    s = Sheet(700, 330)
    u = 44
    for x0, rule, name in ((62, same, 'before'), (322, wash, 'after')):
        def at(x, y, x0=x0, rule=rule):
            a, b = rule(x, y)
            return x0 + u * a, 262 - u * b
        for i in range(-1, 4):
            s.line(*at(i, -1), *at(i, 4), PALE, 1.4)
        for j in range(-1, 5):
            s.line(*at(-1, j), *at(3, j), PALE, 1.4)
        s.line(*at(-1, -1), *at(3, -1), GREY, 6), s.line(*at(-1, 4), *at(3, 4), GREY, 6)
        s.poly([at(*q) for q in CIRCLE], ORANGE, ORANGE, 2, opacity=.25)
        s.arrow(*at(0, 0), *at(*ROAD), INK, 3, head=12)
        s.arrow(*at(0, 0), *at(1, 0), BLUE, 4, head=11), s.arrow(*at(0, 0), *at(0, 1), ORANGE, 4, head=11)
        x, y = at(3, 4)
        s.text(x0 + 2 * u if name == 'after' else x0 + u, 26, t[name], bold=True)
        s.text(x + 8, y + 20, pair(rule(*ROAD), num), at='start', size=15)
        x, y = at(1, 0)
        s.text(x + 6, y + 18, pair(rule(1, 0), num), at='start', size=15)
        x, y = at(0, 1)
        if name == 'after':
            s.text(x - 8, y - 8, pair(rule(0, 1), num), at='end', size=15)
        else:
            s.text(x - 4, y - 8, pair(rule(0, 1), num), at='end', size=15)
    return s


def curve(t, num):
    s = Sheet(700, 340)

    def at(a, v):
        return 70 + 3.2 * a, 280 - 130 * v
    for v in (0, .5, 1, 1.5):
        s.line(*at(0, v), *at(180, v), PALE if v else INK, 1.5)
        s.text(58, at(0, v)[1] + 5, num(v), at='end', size=14)
    for a, name in ((0, 'east'), (45, 'northeast'), (90, 'north'), (135, ''), (180, 'west')):
        s.line(*at(a, 0), at(a, 0)[0], 286, INK, 1.5)
        s.text(at(a, 0)[0], 302, f'{a}°', size=14)
        if name:
            s.text(at(a, 0)[0], 322, t[name], size=14)
    s.text(40, 24, t['length'], at='start', bold=True)
    s.curve([at(a, stretch(a)) for a in range(0, 181, 2)], BLUE, 3.5)
    for a, v, dx, dy in ((0, 1, 10, 26), (45, stretch(45), -12, -4), (58.28, G, 2, -14), (90, stretch(90), 14, 0), (148.28, 1 / G, 0, 28)):
        x, y = at(a, v)
        s.dot(x, y, ORANGE if a == 58.28 else INK, 6)
        s.text(x + dx, y + dy, num(v, 3) if a else '1', at={45: 'end', 90: 'start', 0: 'start'}.get(a, 'middle'), bold=a == 58.28)
    return s


def oval(t, num):
    s = Sheet(700, 300)
    u = 84
    best = math.radians(58.2825)
    one, two = (math.cos(best), math.sin(best)), (-math.sin(best), math.cos(best))
    for cx, rule, name in ((150, same, 'before'), (460, wash, 'after')):
        def at(q, cx=cx, rule=rule):
            a, b = rule(*q)
            return cx + u * a, 168 - u * b
        s.text(cx, 26, t[name], bold=True)
        s.poly([at(q) for q in CIRCLE], ORANGE, ORANGE, 2, opacity=.22)
        s.arrow(*at((0, 0)), *at(one), ORANGE, 4.5, head=14), s.arrow(*at((0, 0)), *at(two), BLUE, 4.5, head=14)
        s.dot(*at((0, 0)), INK, 4)
        a, b = at(one), at(two)
        if name == 'before':
            s.text(a[0] + 8, a[1] - 6, '1', at='start', bold=True), s.text(b[0] - 8, b[1] - 6, '1', at='end', bold=True)
        else:
            s.text(a[0] + 10, a[1] + 2, t['longest'], at='start'), s.text(a[0] + 10, a[1] + 22, num(G, 3), at='start', bold=True)
            s.text(b[0] - 14, b[1] - 24, t['shortest'], at='end'), s.text(b[0] - 14, b[1] - 4, num(1 / G, 3), at='end', bold=True)
    return s


def ladder(t, num):
    s = Sheet(700, 210)

    def at(v):
        return 60 + 720 * (v - 1)
    s.line(at(1) - 20, 120, at(1.8) + 20, 120, INK, 2)
    for k in range(9):
        x = at(1 + k / 10)
        s.line(x, 114, x, 126, INK, 1.5)
        s.text(x, 145, num(1 + k / 10), size=14)
    s.rect(at(1), 112, at(math.sqrt(3)) - at(1), 16, SAND, GREY, 1, opacity=.7)
    for v, name, row, side in ((1, t['entry'], 0, 'start'), (math.sqrt(2), t['north'], 0, 'end'), (math.sqrt(2.5), t['northeast'], 1, 'end'), (G, t['longest'], 0, 'start'), (math.sqrt(3), t['root'], 2, 'end')):
        x = at(v)
        y = (78, 42, 186)[row]
        s.line(x, 120, x, y + 8 if row < 2 else 168, INK, 1.2)
        s.dot(x, 120, ORANGE if name == t['longest'] else BLUE, 7)
        label = f'{name} {num(v, 3) if v > 1 else 1}'
        s.text(x - 6 if side == 'start' else x + 6, y, label, at=side, bold=name == t['longest'])
    return s


def waves(t, num):
    s = Sheet(700, 230)
    w = 190
    for k, n in enumerate((1, 2, 5)):
        x0, y0 = 30 + 226 * k, 100
        s.line(x0, y0, x0 + w, y0, GREY, 1.5)
        s.line(x0, y0 - 60, x0 + w, y0 - 60, GREY, 1, '4 5')
        pts = [(x0 + w * i / 200, y0 - 60 * math.sin(2 * math.pi * n * i / 200)) for i in range(201)]
        s.curve(pts, BLUE, 3)
        s.line(x0, y0 + 24, x0, y0 - 24, ORANGE, 0)
        d = 60 * 2 * math.pi * n / w
        r = 26 / math.hypot(1, d)
        s.line(x0 + w / (2 * n) - r, y0 - d * r, x0 + w / (2 * n) + r, y0 + d * r, ORANGE, 5)
        s.size(x0, 184, x0 + w, 184)
        s.text(x0 + w / 2, 202, '1', size=14)
        s.text(x0 + w / 2, 224, t['steep'].format(num(2 * math.pi * n, 1)), bold=True, size=15)
        s.text(x0 + w, y0 - 66, '1', at='end', size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, make in enumerate((maps, curve, oval, ladder, waves, road)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
