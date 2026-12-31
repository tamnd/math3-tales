"""The six pictures of P1 7.6, drawn from the three ways, the rings and the landings in sums.py."""
from math import cos, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import DENSITY, across, landings, peg

TEXT = {
    'en': dict(
        long='long', short='short', side='side', who=['Oliver: 1/3', 'Alice: 1/2', 'the kite maker: 1/4'], first='first point',
        inner='the inner piece', outer='the outer piece', step='step in r', turn='angle',
        names=['Oliver', 'Alice', 'the kite maker'], area=['1/3', '1/2', '1/4'], axis='distance from the centre',
        peg='peg', one='1 step', two='2 steps', law='density of the distance', steps='steps from the peg', best='largest at 1',
        road=[('A long straw', 'distance below 1/2'), ('Three ways', '1/3, 1/2, 1/4'), ('Rings', 'density 2r on the table'),
              ('The factor', 'r: more room outside'), ('Round the peg', 'distance and direction'), ('The next cloud', 'fathers and sons')],
        titles=['A round table with a triangle of chalk whose corners lie on the edge. One straw passes near the centre and its piece on the table is longer than a side, another passes near the edge and its piece is shorter',
                'Three round tables. On the first an arc of a third of the edge is marked, on the second the inner half of a ruler, on the third a disc with half the radius',
                'A table with rings of equal width. One piece of a ring lies near the centre and one further out, both over the same angle, and the outer piece is larger',
                'Three curves for the density of the distance from 0 to 1: one that climbs steeply at the end, a level one, and a straight line from 0 to 2. The areas from 0 to 1/2 are marked',
                'On the left two hundred points round a peg with circles at 1 and 2 steps. On the right the curve of the density of the distance, 0 at the peg and largest at 1',
                'Six steps: a long straw, three ways, rings, the factor, round the peg, the next cloud']),
    'vi': dict(
        long='dài', short='ngắn', side='cạnh', who=['Oliver: 1/3', 'Alice: 1/2', 'bác thợ diều: 1/4'], first='điểm thứ nhất',
        inner='ô trong nhỏ', outer='ô ngoài lớn', step='bước theo r', turn='góc',
        names=['Oliver', 'Alice', 'bác thợ diều'], area=['1/3', '1/2', '1/4'], axis='khoảng cách đến tâm',
        peg='cọc', one='1 bước', two='2 bước', law='mật độ của khoảng cách', steps='số bước tính từ cọc', best='lớn nhất ở 1',
        road=[('Cọng rơm dài', 'khoảng cách dưới 1/2'), ('Ba cách', '1/3, 1/2, 1/4'), ('Những vành tròn', 'trên bàn, mật độ 2r'),
              ('Hệ số diện tích', 'r: ở ngoài rộng hơn'), ('Quanh cái cọc', 'khoảng cách và hướng'), ('Đám mây kế tiếp', 'những người cha và con')],
        titles=['Một bàn tròn có tam giác phấn với ba đỉnh trên mép. Một cọng rơm đi gần tâm có đoạn trên bàn dài hơn cạnh, một cọng khác đi gần mép có đoạn ngắn hơn',
                'Ba cái bàn tròn. Trên bàn thứ nhất tô một cung bằng một phần ba mép, trên bàn thứ hai là nửa trong của cây thước, trên bàn thứ ba là hình tròn có nửa bán kính',
                'Một cái bàn với những vành rộng như nhau. Một mảnh vành ở gần tâm và một mảnh ở xa hơn, cùng chắn một góc, mảnh ngoài lớn hơn',
                'Ba đường mật độ của khoảng cách từ 0 đến 1: một đường lên rất dốc ở cuối, một đường nằm ngang, và một đường thẳng từ 0 đến 2. Diện tích từ 0 đến 1/2 được tô',
                'Bên trái là hai trăm điểm quanh một cái cọc với hai đường tròn ở 1 và 2 bước. Bên phải là đường mật độ của khoảng cách, bằng 0 ở cọc và lớn nhất ở 1',
                'Sáu bước: cọng rơm dài, ba cách, những vành tròn, hệ số diện tích, quanh cái cọc, đám mây kế tiếp']),
}
WOOD, STRAW = '#ecd9ba', '#a07400'


def table(s, x, y, r):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WOOD}" stroke="#8a6a45" stroke-width="3"/>')


def corners(x, y, r, turn=90):
    return [(x + r * cos(radians(turn + k)), y - r * sin(radians(turn + k))) for k in (0, 120, 240)]


def sector(x, y, a, b, start, end):
    """The outline of a piece of a ring between the radii a and b."""
    q = [radians(start + (end - start) * k / 24) for k in range(25)]
    return [(x + b * cos(v), y - b * sin(v)) for v in q] + [(x + a * cos(v), y - a * sin(v)) for v in reversed(q)]


def straw(s, x, y, r, d, turn, colour=STRAW, over=.17, width=5):
    (a, b), (c, e) = across(d, radians(turn))
    dx, dy = c - a, e - b
    n = sqrt(dx * dx + dy * dy)
    dx, dy = dx / n * over, dy / n * over
    s.line(x + r * (a - dx), y - r * (b - dy), x + r * (c + dx), y - r * (e + dy), colour, width)
    return (x + r * a, y - r * b), (x + r * c, y - r * e)


def chalk(t, num):
    s = Sheet(700, 340)
    x, y, r = 350, 170, 138
    table(s, x, y, r)
    s.poly(corners(x, y, r), stroke='#fff', width=5)
    s.poly(corners(x, y, r), stroke=GREY, width=1.5)
    for d, turn, words, at in ((.2, 215, t['long'], (446, 326)), (.8, 30, t['short'], (510, 96))):
        for p in straw(s, x, y, r, d, turn):
            s.dot(*p, BLUE if d < .5 else ORANGE, 6)
        s.text(*at, words, size=18, bold=True)
    s.dot(x, y, INK, 4)
    s.text(x - 56, y + 88, t['side'], size=16)
    return s


def three(t, num):
    s = Sheet(700, 270)
    r, y = 92, 124
    for k in range(3):
        x = 120 + 230 * k
        table(s, x, y, r)
        if k == 0:
            s.poly(corners(x, y, r), stroke=GREY, width=1.5)
            s.arc(x, y, r, 210, 330, BLUE, 8)
            s.dot(x, y - r, INK, 6)
            s.text(x, y - r - 12, t['first'], size=14)
        elif k == 1:
            s.line(x, y, x + r, y, '#fff', 12)
            s.line(x, y, x + r / 2, y, BLUE, 10)
            for j in range(1, 10):
                s.line(x + r * j / 10, y - 5, x + r * j / 10, y + 5, INK, 1)
            s.dot(x, y, INK, 5)
        else:
            s.add(f'<circle cx="{x}" cy="{y}" r="{r / 2}" fill="{BLUE}" fill-opacity=".75"/>')
            s.dot(x, y, INK, 5)
        s.text(x, 250, t['who'][k], size=17, bold=True)
    return s


def rings(t, num):
    s = Sheet(700, 330)
    x, y, r = 350, 306, 280
    start, end = 62, 92
    for k in range(1, 11):
        s.arc(x, y, r * k / 10, 0, 180, '#b9a98c' if k < 10 else '#8a6a45', 1.2 if k < 10 else 3)
    s.line(x - r - 8, y, x + r + 8, y, GREY, 1.5)
    for v in (start, end):
        s.line(x, y, x + r * cos(radians(v)), y - r * sin(radians(v)), GREY, 1.2, '5 5')
    s.poly(sector(x, y, r * .2, r * .3, start, end), ORANGE, INK, 1.5, .85)
    s.poly(sector(x, y, r * .8, r * .9, start, end), BLUE, INK, 1.5, .85)
    s.arc(x, y, 34, start, end, INK, 2)
    s.text(x + 24, y - 6, 'θ', at='start', size=17, italic=True)
    s.dot(x, y, INK, 4)
    for a, words, colour in ((.25, t['inner'], '#fff8ec'), (.85, t['outer'], '#fff')):
        v = radians(end)
        px, py = x + r * a * cos(v), y - r * a * sin(v)
        w = 116
        s.line(px - 4, py, px - 40, py, INK, 1.2)
        s.rect(px - 40 - w, py - 14, w, 28, colour, GREY, 1, 6)
        s.text(px - 40 - w / 2, py + 5, words, size=15)
    return s


def laws(t, num):
    s = Sheet(700, 290)
    w, u = 176, 76
    for k, way in enumerate(('rim', 'radius', 'lentil')):
        x, y = 46 + 224 * k, 230
        half = [(x + w * i / 200, y - u * DENSITY[way](i / 200)) for i in range(101)]
        s.poly([*half, (x + w / 2, y), (x, y)], BLUE, opacity=.35)
        s.curve([(x + w * i / 400, y - u * DENSITY[way](i / 400)) for i in range(400) if DENSITY[way](i / 400) <= 2.42], BLUE, 3)
        s.line(x, y, x + w + 6, y, GREY, 1.5)
        s.line(x, y, x, y - 2.45 * u, GREY, 1.5)
        for v, words in ((0, 0), (.5, '1/2'), (1, 1)):
            s.text(x + w * v, y + 19, words, size=14)
        for v in (1, 2):
            s.line(x - 4, y - v * u, x + 4, y - v * u, GREY, 1.5)
            s.text(x - 9, y - v * u + 5, v, at='end', size=14)
        s.text(x + (w / 4 if k < 2 else w * .36), y - (.26 if k < 2 else .2) * u, t['area'][k], size=17, bold=True)
        s.text(x + w / 2, 24, t['names'][k], size=16, bold=True)
        s.text(x + w / 2, y + 44, t['axis'], size=14)
    return s


def field(t, num):
    s = Sheet(700, 330)
    x, y, u = 175, 160, 48
    for a, b in landings():
        s.dot(x + a * u, y - b * u, BLUE, 2.8)
    for k in (1, 2):
        s.ring(x, y, k * u, colour=INK, width=1.6)
    s.line(x + u * .707, y - u * .707, 330, 66, GREY, 1)
    s.line(x + 2 * u * .8, y + 2 * u * .6, 330, 262, GREY, 1)
    s.text(334, 62, t['one'], at='start', size=15)
    s.text(334, 276, t['two'], at='start', size=15)
    s.dot(x, y, ORANGE, 7)
    x0, y0, w, h = 440, 260, 68, 290
    s.curve([(x0 + w * i / 40, y0 - h * peg(i / 40)) for i in range(131)], BLUE, 3)
    s.line(x0, y0, x0 + 3.4 * w, y0, GREY, 1.5)
    s.line(x0, y0, x0, y0 - .7 * h, GREY, 1.5)
    s.line(x0 + w, y0, x0 + w, y0 - h * peg(1), INK, 1.5, '6 5')
    for v in range(4):
        s.text(x0 + v * w, y0 + 20, v, size=14)
    s.text(x0 + 1.6 * w, y0 + 44, t['steps'], size=15)
    s.text(x0 + 1.6 * w, 40, t['law'], size=16, bold=True)
    s.text(x0 + w + 14, y0 - h * peg(1) - 6, t['best'], at='start', size=15)
    s.dot(x0, y0, ORANGE, 6)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'], w=204)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((chalk, three, rings, laws, field, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
