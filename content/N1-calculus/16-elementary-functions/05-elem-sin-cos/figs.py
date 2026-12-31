"""The seven pictures of N1 16.5: the tanks, the pipes, the soap, minute 10, both levels, the mixture and the map."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import PLACES, TEN

TEXT = {
    'en': dict(
        tank='tank {}', minute='minute {}', mark='mark', stands='stands still', falls='falls', rises='rises', first='tap 1', x='minutes', y='metres', pipe='number of the pipe', c='tank 3: cos x', s='tank 4: sin x',
        reach='reach', at_y='minute y', later='x minutes later', one='start 1: (1, 0)', two='start 2: (0, 1)', start='start {}',
        boxes=dict(law=('The rules', 'sin′ = cos, cos′ = −sin'), sums=('Two sums', 'the pipes, dealt out'), ring=('One distance', 'cos² + sin² = 1'), add=('Rule for adding', 'values at x + y')),
        titles=['Two tanks with a red mark. At the start tank 3 stands one metre above the mark and tank 4 at the mark. After one minute they stand at 0.54 and 0.84. Tank 3 falls, tank 4 rises',
                'A row of the pipes 0 to 7. The even ones go to tank 3 with the signs plus, minus, plus, minus, the odd ones to tank 4 with plus, minus, plus, minus',
                'Seven places on a circle with radius 1 around Oliver, numbered 0 to 6. A smaller grey ring shows the reach of 0.8',
                'The sums after each pipe jump between about 1450 and −1300 and then settle close to 0',
                'Two waves between −1 and 1 over ten minutes. The cosine starts at 1, the sine at 0',
                'On the left a place made of two arrows along the starts. On the right the same picture, turned',
                'A map: the rules lead to the two sums, to the constant distance and to the values at x plus y. The constant distance also leads to the values at x plus y']),
    'vi': dict(
        tank='bể {}', minute='phút {}', mark='vạch', stands='đứng yên', falls='tụt', rises='dâng', first='vòi 1', x='phút', y='mét', pipe='số thứ tự của ống', c='bể 3: cos x', s='bể 4: sin x',
        reach='tầm tay', at_y='phút y', later='x phút sau', one='chỗ 1: (1; 0)', two='chỗ 2: (0; 1)', start='chỗ {}',
        boxes=dict(law=('Luật cãi nhau', 'sin′ = cos, cos′ = −sin'), sums=('Hai chuỗi', 'các ống, chia lần lượt'), ring=('Một khoảng cách', 'cos² + sin² = 1'), add=('Công thức cộng', 'giá trị tại x + y')),
        titles=['Hai bể có vạch đỏ. Lúc đầu bể 3 cao hơn vạch một mét, bể 4 ngang vạch. Sau một phút hai mức là 0,54 và 0,84. Bể 3 tụt, bể 4 dâng',
                'Hàng ống từ 0 đến 7. Ống chẵn về bể 3 với dấu cộng, trừ, cộng, trừ, ống lẻ về bể 4 cũng với dấu cộng, trừ, cộng, trừ',
                'Bảy vị trí đánh số từ 0 đến 6 trên đường tròn bán kính 1 quanh Oliver. Vòng xám nhỏ hơn là tầm tay 0,8',
                'Tổng sau từng ống nhảy qua lại giữa khoảng 1450 và −1300 rồi lắng xuống gần 0',
                'Hai làn sóng nằm giữa −1 và 1 trong mười phút. Cosin bắt đầu ở 1, sin bắt đầu ở 0',
                'Bên trái là một vị trí ghép từ hai mũi tên theo hai chỗ xuất phát. Bên phải là hình ấy đã xoay đi',
                'Sơ đồ: luật dẫn đến hai chuỗi, đến khoảng cách không đổi và đến các giá trị tại x cộng y. Khoảng cách không đổi cũng dẫn đến các giá trị tại x cộng y']),
}


def frame(s, box, xs, ys, xname, yname, num):
    """A graph in the box (left, top, width, height) with the marks xs and ys. It returns the function from values to places."""
    (x0, y0, w, h), a, b, c, d = box, xs[0], xs[-1], ys[0], ys[-1]

    def at(x, y):
        return x0 + (x - a) / (b - a) * w, y0 + h - (y - c) / (d - c) * h
    for v in ys:
        s.line(*at(a, v), *at(b, v), GREY if v == 0 else PALE, 1.5 if v == 0 else 1)
        s.text(x0 - 9, at(a, v)[1] + 5, num(v), '#666', at='end', size=14)
    for v in xs:
        s.line(at(v, c)[0], y0 + h, at(v, c)[0], y0 + h + 5, GREY, 1.2)
        s.text(at(v, c)[0], y0 + h + 21, num(v), '#666', size=14)
    s.line(x0, y0 + h, x0 + w, y0 + h, GREY, 1.5)
    s.text(x0 + w, y0 + h + 42, xname, at='end', size=15)
    s.text(x0 - 24, y0 - 14, yname, at='start', size=15)
    return at


def chart(s, boxes, places, links, w=212, h=64):
    """The map of the steps. places: name to the middle of its box. links: pairs of names in one row or one column."""
    for name, (x, y) in places.items():
        s.rect(x - w / 2, y - h / 2, w, h, SAND, INK, r=9)
        s.text(x, y - 5, boxes[name][0], bold=True)
        s.text(x, y + 17, boxes[name][1], size=14)
    for a, b in links:
        (x1, y1), (x2, y2) = places[a], places[b]
        if y1 == y2:
            side = 1 if x2 > x1 else -1
            s.arrow(x1 + side * (w / 2 + 3), y1, x2 - side * (w / 2 + 3), y2, INK, 2)
        else:
            s.arrow(x1, y1 + h / 2 + 3, x2, y2 - h / 2 - 3, INK, 2)


def tanks(t, num):
    s = Sheet(700, 330)
    middle, unit = 185, 95
    for k, (a, b) in enumerate(PLACES[:2]):
        left = 60 + 330 * k
        s.text(left + 125, 30, t['minute'].format(k), bold=True)
        for j, level in enumerate((a, b)):
            x, y = left + 150 * j, middle - unit * level
            s.rect(x, y, 100, 295 - y, BLUE, opacity=.3)
            s.poly([(x, 60), (x, 295), (x + 100, 295), (x + 100, 60)], stroke=INK, width=2.5, closed=False)
            s.line(x, y, x + 100, y, BLUE, 3)
            s.line(x - 8, middle, x + 108, middle, ORANGE, 2.5)
            s.text(x + 50, 318, t['tank'].format(3 + j), size=15)
            s.text(x + 50, y - 9, num(level), bold=True)
            speed = -b if j == 0 else a
            word = t['stands'] if speed == 0 else t['falls'] if speed < 0 else t['rises']
            if speed:
                s.arrow(x + 50, 212 if speed < 0 else 255, x + 50, (212 if speed < 0 else 255) - 50 * speed, INK, 3)
            s.text(x + 50, 285, word, size=15)
    s.text(343, middle - 10, t['mark'], ORANGE, size=15)
    return s


def dealt(t, num):
    s = Sheet(700, 290)
    terms = ('1', 'x', 'x²/2', 'x³/6', 'x⁴/24', 'x⁵/120', 'x⁶/720', 'x⁷/5040')
    for k, name in enumerate((t['first'], t['tank'].format(3), t['tank'].format(4))):
        s.text(20, 52 + 98 * k, name, at='start', bold=True)
    for n, term in enumerate(terms):
        x, row = 94 + 75 * n, 1 + n % 2
        s.cell(x, 26, 71, 42, term, GREY, .15)
        colour = ORANGE if n % 4 > 1 else BLUE
        s.cell(x, 26 + 98 * row, 71, 42, ('−' if n % 4 > 1 else '+') + term, colour, .22)
        if n < 7:
            y1, y2 = 26 + 98 * row, 26 + 98 * (3 - row)
            s.arrow(x + 46, y1 + (46 if row == 1 else -4), x + 75 + 20, y2 + (-5 if row == 1 else 47), INK, 1.8, head=9)
    return s


def soap(t, num):
    s = Sheet(700, 430)
    x0, y0, r = 350, 212, 165
    s.line(x0 - 200, y0, x0 + 200, y0, PALE, 1.5)
    s.line(x0, y0 - 200, x0, y0 + 200, PALE, 1.5)
    s.ring(x0, y0, r, r, BLUE, 2, '5 5')
    s.ring(x0, y0, .8 * r, .8 * r, GREY, 2, None)
    s.text(x0, y0 + .8 * r - 10, f"{t['reach']} {num(.8)}", '#666', size=15)
    a, b = PLACES[1]
    s.line(x0, y0, x0 + r * a, y0 - r * b, INK, 2)
    s.line(x0 + r * a, y0 - r * b, x0 + r * a, y0, ORANGE, 2.5)
    s.line(x0, y0, x0 + r * a, y0, BLUE, 2.5)
    s.text(x0 + r * a - 6, y0 - 26, num(b, 4), at='end', size=15)
    s.text(x0 + r * a / 2, y0 + 20, num(a, 4), size=15)
    s.text(x0 + r * a / 2 - 12, y0 - r * b / 2 - 6, '1', bold=True)
    for k, (a, b) in enumerate(PLACES):
        s.dot(x0 + r * a, y0 - r * b, ORANGE, 9)
        s.text(x0 + (r + 24) * a, y0 - (r + 24) * b + 6, str(k), bold=True)
    s.dot(x0, y0, INK, 7)
    return s


def ten(t, num):
    s = Sheet(700, 380)
    numbers = tuple(range(1, 30, 2))
    at = frame(s, (80, 40, 570, 280), numbers, (-1500, -1000, -500, 0, 500, 1000, 1500), t['pipe'], t['y'], num)
    places, total = [], 0
    for n, v in zip(numbers, TEN, strict=False):
        total += v
        places.append((n, total))
    s.curve([at(n, v) for n, v in places], GREY, 1.5)
    for n, v in places:
        s.dot(*at(n, v), BLUE if v > 0 else ORANGE, 6)
    for k in (3, 4, 5):
        n, v = places[k]
        s.text(at(n, v)[0] + 11, at(n, v)[1] + 5, num(v), at='start', bold=True)
    s.text(at(24, 0)[0], at(0, 160)[1], num(sin(10), 3), bold=True)
    return s


def levels(t, num):
    s = Sheet(700, 320)
    at = frame(s, (60, 40, 500, 220), tuple(range(11)), (-1, -.5, 0, .5, 1), t['x'], t['y'], num)
    s.curve([at(k / 20, cos(k / 20)) for k in range(201)], BLUE, 3.5)
    s.curve([at(k / 20, sin(k / 20)) for k in range(201)], ORANGE, 3.5)
    s.text(at(10, 0)[0] + 10, at(0, cos(10))[1] + 9, t['c'], BLUE, at='start', bold=True, size=15)
    s.text(at(10, 0)[0] + 10, at(0, sin(10))[1] + 1, t['s'], ORANGE, at='start', bold=True, size=15)
    return s


def mixture(t, num):
    s = Sheet(700, 350)
    y, x, r = .62, .7, 175
    for x0, turn, title in ((110, 0, t['at_y']), (470, x, t['later'])):
        y0 = 290

        def spot(a, b, x0=x0, turn=turn, y0=y0):
            return x0 + r * (a * cos(turn) - b * sin(turn)), y0 - r * (a * sin(turn) + b * cos(turn))
        s.path('M' + ' L'.join(f'{x0 + r * cos(k * pi / 80):.1f} {y0 - r * sin(k * pi / 80):.1f}' for k in range(-4, 61 if turn else 45)), stroke=PALE, width=2)
        a, b = cos(y), sin(y)
        s.arrow(x0, y0, *spot(1, 0), GREY, 1.8)
        s.arrow(x0, y0, *spot(0, 1), GREY, 1.8)
        s.line(x0, y0, *spot(a, 0), BLUE, 4.5)
        s.line(*spot(a, 0), *spot(a, b), ORANGE, 4.5)
        s.arrow(x0, y0, *spot(a, b), INK, 2.5)
        s.dot(*spot(a, b), INK, 7)
        p, q = spot(1, 0), spot(0, 1)
        s.text(p[0] + 8, p[1] + 5, t['start'].format(1), at='start', size=15)
        s.text(q[0] - 10, q[1] + 2, t['start'].format(2), at='end', size=15)
        u, v = spot(a / 2, 0), spot(a, b / 2)
        s.text(u[0] + (16 if turn else 0), u[1] + 22, 'cos y', BLUE, at='start' if turn else 'middle', bold=True)
        s.text(v[0] + (10 if not turn else 6), v[1] + (6 if not turn else -6), 'sin y', ORANGE, at='start', bold=True)
        s.text(x0 + (40 if turn else 90), 38, title, bold=True)
    s.text(110, 336, t['one'], size=15)
    s.text(300, 336, t['two'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 300)
    left, right = 170, 530
    chart(s, t['boxes'], dict(law=(left, 150), sums=(right, 46), ring=(right, 150), add=(right, 254)), [('law', 'ring'), ('ring', 'add')])
    s.arrow(left + 109, 128, right - 109, 60, INK, 2)
    s.arrow(left + 109, 172, right - 109, 240, INK, 2)
    return s


PICTURES = [tanks, dealt, soap, ten, levels, mixture, road]


def draw(lang, t, num):
    for i, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{i:02d}', lang, t['titles'][i - 1])


if __name__ == '__main__':
    both(draw, TEXT)
