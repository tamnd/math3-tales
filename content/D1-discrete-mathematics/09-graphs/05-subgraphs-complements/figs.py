"""The seven pictures of D1 9.5: bridges that end in the water, parts of a map, two inspectors, bridges and ferries."""
from math import cos, hypot, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FERRIES, FOUR, FULL4, ISLES, LINES, ROW4, missing

NAMES = ('Allisk', 'Borrisk', 'Cattisk', 'Dunnisk', 'Emmisk')
TEXT = {
    'en': dict(
        parts=[('without Cattisk', 'induced'), ('cd is closed', 'spanning'), ('a, b, c without ac', 'neither')],
        bridges='bridges', ferries='ferries', keeps='a path', leaves='what it leaves out', walk='the same, pulled straight', shore=['one shore', 'the other shore'],
        road=[('Cattisk is gone', 'its bridges go too'), ('Subgraph', 'each line keeps both ends'), ('Two inspectors', 'close lines or close dots'),
              ('Complement', 'joined where G is not'), ('Two sums', 'a bridge or a ferry'), ('Clique', 'turns independent')],
        titles=['Four islands and a bridge from each of Allisk, Borrisk and Dunnisk that ends in the water, where Cattisk was. A cart has gone into the water',
                'Three subgraphs: the dots a, b, d, e with ab and de; all dots without the line cd; the dots a, b, c with ab and bc',
                'Four dots p, q, r, s with six lines. The ring pq, qr, rs, sp is orange, the lines pr and qs are dashed',
                'Two graphs on the dots a, b, c, d, e. On the left ab, ac, bc, cd, de, on the right ad, ae, bd, be, ce, dashed',
                'Two dots on the left, three on the right, six lines between them. Dashed lines join the two on the left, and every two on the right',
                'A path 1, 2, 3, 4 on a square, the three missing lines 13, 14, 24, and the same three lines as a straight path 3, 1, 4, 2',
                'Six steps from the lost island to the clique']),
    'vi': dict(
        parts=[('không có Cattisk', 'cảm sinh'), ('đóng cầu cd', 'bao trùm'), ('a, b, c, thiếu ac', 'không loại nào')],
        bridges='cầu', ferries='đò', keeps='một đường đi', leaves='phần nó bỏ trống', walk='phần ấy, kéo thẳng ra', shore=['bên này', 'bên kia'],
        road=[('Mất đảo Cattisk', 'cầu của đảo cũng đi'), ('Đồ thị con', 'đường giữ đủ hai đầu'), ('Hai ông thanh tra', 'đóng cầu hay đóng đảo'),
              ('Đồ thị bù', 'nối chỗ G không nối'), ('Hai tổng', 'hoặc cầu, hoặc đò'), ('Clique', 'hóa ra tập độc lập')],
        titles=['Bốn hòn đảo, và từ Allisk, Borrisk, Dunnisk mỗi đảo một cây cầu cụt giữa nước, ở chỗ trước kia là Cattisk. Một chiếc xe đã lao xuống nước',
                'Ba đồ thị con: các chấm a, b, d, e với ab và de; đủ các chấm nhưng không có đường cd; các chấm a, b, c với ab và bc',
                'Bốn chấm p, q, r, s với sáu đường. Vòng pq, qr, rs, sp màu cam, hai đường pr và qs nét đứt',
                'Hai đồ thị trên các chấm a, b, c, d, e. Bên trái là ab, ac, bc, cd, de, bên phải là ad, ae, bd, be, ce, nét đứt',
                'Hai chấm bên trái, ba chấm bên phải, sáu đường ở giữa. Nét đứt nối hai chấm bên trái, và nối từng cặp chấm bên phải',
                'Đường đi 1, 2, 3, 4 trên một hình vuông, ba đường còn thiếu 13, 14, 24, và ba đường ấy kéo thẳng thành đường đi 3, 1, 4, 2',
                'Sáu bước từ hòn đảo bị tẩy đến clique']),
}
WATER, LAND, WOOD, PALEGREY = '#cfe3ee', '#dfe8c8', '#a87b4f', '#b9c0c8'
DASH = '9 7'


def circle(x, y, r, names, turn=0):
    return {v: (x + r * sin(2 * pi * i / len(names) + turn), y - r * cos(2 * pi * i / len(names) + turn)) for i, v in enumerate(names)}


def link(s, p, q, bend=0, colour=INK, width=3, dash=''):
    """A line between two places. bend pushes its middle to one side."""
    (a, b), (c, d) = p, q
    n = hypot(c - a, d - b)
    mx, my = (a + c) / 2 + 2 * bend * (d - b) / n, (b + d) / 2 - 2 * bend * (c - a) / n
    s.path(f'M{a:.1f} {b:.1f}Q{mx:.1f} {my:.1f} {c:.1f} {d:.1f}', stroke=colour, width=width, extra='stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else ''))


def dots(s, at, r=15, colour=BLUE):
    for v, (x, y) in at.items():
        s.dot(x, y, colour, r, v)


def water(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, WATER)
    at = {'a': (110, 70), 'b': (110, 262), 'c': (320, 166), 'd': (500, 166), 'e': (630, 166)}
    for x, y in LINES:
        (p, q), (u, v) = at[x], at[y]
        if x == 'c':
            (p, q), (u, v) = (u, v), (p, q)
        k = .8 if 'c' in (x, y) else 1
        if x == 'c':
            k = .6
        u, v = p + k * (u - p), q + k * (v - q)
        s.line(p, q, u, v, INK, 15)
        s.line(p, q, u, v, WOOD, 11)
        if 'c' in (x, y):
            for w in (15, 24):
                s.path(f'M{u - w} {v + 14 + w / 3:.0f}Q{u} {v + 24 + w / 3:.0f} {u + w} {v + 14 + w / 3:.0f}', stroke=BLUE, width=2)
    for v, name in zip(ISLES, NAMES, strict=True):
        if v == 'c':
            continue
        x, y = at[v]
        rx = 56 if v != 'e' else 50
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="34" fill="{LAND}" stroke="{GREY}" stroke-width="1.5"/>')
        s.text(x, y + 6, name, bold=True)
    s.ring(320, 166, 40, 26, GREY, 1.5, '4 6')
    s.text(320, 174, '?', GREY, size=24, bold=True)
    # the cart, half under water
    s.rect(262, 252, 62, 20, WOOD, INK, 1.5, r=2)
    for x in (276, 310):
        s.dot(x, 276, '#fff', 11)
        s.ring(x, 276, 11, colour=INK, width=2.5, dash='')
        s.line(x - 11, 276, x + 11, 276, INK, 1.5)
        s.line(x, 265, x, 287, INK, 1.5)
    s.line(324, 262, 346, 262, INK, 2.5)
    s.path('M344 278C344 254 362 256 376 256C386 246 390 236 396 230L402 222L405 231L418 242L414 249L402 247C398 258 396 266 396 278Z', '#7a5a3c', INK, 1.5)
    s.dot(405, 238, INK, 1.6)
    s.path('M244 276Q258 268 272 276T300 276T328 276T356 276T384 276T412 276T428 276V304H244Z', WATER)
    s.path('M244 276Q258 268 272 276T300 276T328 276T356 276T384 276T412 276', stroke=BLUE, width=2.5)
    return s


def parts(t, num):
    s = Sheet(700, 235)
    keep = [('abde', ['ab', 'de']), ('abcde', ['ab', 'ac', 'bc', 'de']), ('abc', ['ab', 'bc'])]
    for k, ((chosen, lines), (name, kind)) in enumerate(zip(keep, t['parts'], strict=True)):
        x = 30 + 232 * k
        at = {'a': (x, 40), 'b': (x, 140), 'c': (x + 58, 90), 'd': (x + 116, 90), 'e': (x + 174, 90)}
        for a, b in LINES:
            on = a + b in lines
            s.line(*at[a], *at[b], INK if on else PALEGREY, 3.5 if on else 2.5, '' if on else '6 6')
        for v, (u, w) in at.items():
            if v in chosen:
                s.dot(u, w, BLUE, 15, v)
            else:
                s.dot(u, w, '#fff', 14)
                s.ring(u, w, 14, colour=PALEGREY, width=2, dash='4 4')
        s.text(x + 87, 192, name)
        s.text(x + 87, 217, kind, bold=True)
    return s


def inspectors(t, num):
    s = Sheet(700, 270)
    at = {'p': (260, 45), 'q': (440, 45), 'r': (440, 225), 's': (260, 225)}
    assert list(at) == list(FOUR)
    for a, b in FULL4:
        ring = a + b not in ('pr', 'qs')
        s.line(*at[a], *at[b], ORANGE if ring else INK, 6 if ring else 3, '' if ring else DASH)
    dots(s, at, 18)
    return s


def pair(t, num):
    s = Sheet(700, 300)
    for x, lines, dash, colour, words in ((175, LINES, '', INK, 'bridges'), (525, FERRIES, DASH, ORANGE, 'ferries')):
        at = circle(x, 135, 100, ISLES)
        for a, b in lines:
            s.line(*at[a], *at[b], colour, 3.5, dash)
        dots(s, at, 17)
        s.text(x, 280, f'{t[words]}: {", ".join(lines)}', bold=True)
    return s


def shores(t, num):
    s = Sheet(700, 310)
    at = {'1': (210, 95), '2': (210, 215), '3': (490, 55), '4': (490, 155), '5': (490, 255)}
    two = [a + b for a in '12' for b in '345']
    for a, b in two:
        s.line(*at[a], *at[b], INK, 3)
    for a, b in missing('12345', two):
        link(s, at[a], at[b], {'12': -32, '34': 22, '45': 22, '35': 80}[a + b], ORANGE, 4, DASH)
    dots(s, at, 17)
    s.text(150, 38, t['shore'][0], bold=True)
    s.text(600, 38, t['shore'][1], bold=True)
    s.add(kit.boat(105, 170, WOOD, .9, 1))
    s.add(kit.boat(630, 170, WOOD, .9, -1))
    return s


def own(t, num):
    s = Sheet(700, 230)
    for x, lines, colour, words in ((60, ROW4, INK, 'keeps'), (255, missing('1234', ROW4), ORANGE, 'leaves')):
        at = {'1': (x, 40), '2': (x + 110, 40), '3': (x + 110, 150), '4': (x, 150)}
        for a, b in lines:
            s.line(*at[a], *at[b], colour, 4)
        dots(s, at, 16)
        s.text(x + 55, 205, t[words], bold=True)
    at = {v: (455 + 68 * i, 95) for i, v in enumerate('3142')}
    for a, b in missing('1234', ROW4):
        s.line(*at[a], *at[b], ORANGE, 4)
    dots(s, at, 16)
    s.text(557, 205, t['walk'], bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((water, parts, inspectors, pair, shores, own, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
