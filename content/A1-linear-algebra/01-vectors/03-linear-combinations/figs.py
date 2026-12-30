"""The seven pictures of A1 1.3: three lamps in the attic, the recipe, the cat, the plane of yellow, the net, the line."""
from math import atan2, cos, hypot, pi, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import GOAL, LOST, SKY, VIOLET, P, Q, U, V

NIGHT, RED, GREEN, GOLD = '#26304a', '#c0392b', '#2f8f4e', '#c79a12'
TEXT = {
    'en': dict(
        c=',', sheet='the white sheet', lamps=['red', 'green', 'blue'], yellow='yellow', recipe=['7 of red', '3 of green', '9 of blue'], sky='the evening sky', made=['orange', 'lemon', 'apple green'],
        never='violet: impossible', plane='all mixtures of red and green', right='right', up='up', start='origin', lost='cannot be reached', netu='3 steps of u', netv='2 steps of v',
        road=[('Lamps', 'three vectors'), ('Dials', 'the weights'), ('Mixture', 'linear combination'), ('One too many?', 'yellow = red + green'), ('All mixtures', 'the span')],
        titles=['Three lamps with dials shine on a white sheet, and where the lights overlap they add', 'Seven parts of red, three of green and nine of blue make the colour of the evening sky, (7, 3, 9)',
                'A black cat lies on the blue lamp, a yellow lamp stands beside it, and violet cannot be made',
                'The red, green and yellow arrows lie in one plane, and the blue arrow stands upright on it', 'A leaning net made by the arrows (2, 1) and (1, 3), with the way to (8, 9)',
                'The arrows (1, 2) and (2, 4) lie on one line, and the place (4, 3) is beside the line', 'Five steps: lamps, dials, mixture, one too many, all mixtures']),
    'vi': dict(
        c=';', sheet='tấm vải trắng', lamps=['đỏ', 'xanh lá', 'xanh lam'], yellow='vàng', recipe=['7 phần đỏ', '3 phần xanh lá', '9 phần xanh lam'], sky='trời chiều hôm qua', made=['cam', 'vàng chanh', 'xanh táo non'],
        never='tím: không pha được', plane='mọi màu pha từ đỏ và xanh lá', right='phải', up='lên', start='gốc tọa độ', lost='không đến được', netu='3 bước u', netv='2 bước v',
        road=[('Những chiếc đèn', 'ba vector'), ('Núm vặn', 'các hệ số'), ('Màu pha ra', 'tổ hợp tuyến tính'), ('Có đèn thừa?', 'vàng = đỏ + xanh lá'), ('Mọi màu', 'không gian sinh')],
        titles=['Ba chiếc đèn có núm vặn chiếu lên một tấm vải trắng, chỗ các vùng sáng chồng lên nhau thì ánh sáng cộng lại', 'Bảy phần đỏ, ba phần xanh lá và chín phần xanh lam cho màu trời chiều (7; 3; 9)',
                'Con mèo đen nằm trên đèn xanh lam, bên cạnh có một đèn vàng, và không pha được màu tím',
                'Các mũi tên đỏ, xanh lá và vàng nằm trong một mặt phẳng, mũi tên xanh lam dựng đứng trên mặt phẳng ấy', 'Tấm lưới xiên của hai mũi tên (2; 1) và (1; 3), với đường đi đến (8; 9)',
                'Hai mũi tên (1; 2) và (2; 4) nằm trên một đường thẳng, điểm (4; 3) nằm ngoài đường ấy', 'Năm bước: đèn, núm vặn, màu pha ra, có đèn thừa không, mọi màu']),
}


def pair(t, v):
    return '(' + (t['c'] + ' ').join(str(x).replace('-', '−') for x in v) + ')'


def light(v, full=10):
    """The colour on a screen for an amount of light. A screen code grows like the amount to the power 1/2.2."""
    return '#' + ''.join(f'{round(255 * min(1, c / full) ** (1 / 2.2)):02x}' for c in v)


def dial(s, x, y, value, colour, r=24, mark=True):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    for i in range(11):
        a = pi * (1.25 - 1.5 * i / 10)
        s.line(x + (r - 6) * cos(a), y - (r - 6) * sin(a), x + (r - 2) * cos(a), y - (r - 2) * sin(a), INK, 1.2)
    a = pi * (1.25 - 1.5 * value / 10)
    s.line(x, y, x + (r - 9) * cos(a), y - (r - 9) * sin(a), colour, 4)
    if mark:
        s.text(x, y + r + 18, value, bold=True, size=16)


def lamp(s, x, y, colour, on=True):
    s.path(f'M{x - 15} {y - 42}H{x + 15}L{x + 22} {y - 8}H{x - 22}Z', colour if on else '#7f8794', INK, 1.5)
    s.rect(x - 26, y - 8, 52, 8, '#5a4632', INK, 1.2)
    s.rect(x - 9, y - 50, 18, 8, '#5a4632', INK, 1.2)


def lens(circles):
    pts = [(x + r * cos(k * pi / 90), y + r * sin(k * pi / 90)) for x, y, r in circles for k in range(180)
           if all(hypot(x + r * cos(k * pi / 90) - a, y + r * sin(k * pi / 90) - b) <= c + .01 for a, b, c in circles)]
    mx, my = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
    return sorted(pts, key=lambda p: atan2(p[1] - my, p[0] - mx))


def attic(t, num):
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, NIGHT)
    s.rect(170, 20, 360, 220, '#3a4560', '#8b93a5', 2)
    c = [(310, 105, 68), (390, 105, 68), (350, 165, 68)]
    for i, one in enumerate(c):
        s.poly(lens([one]), light([10 * (j == i) for j in range(3)]))
    for i, j in ((0, 1), (0, 2), (1, 2)):
        s.poly(lens([c[i], c[j]]), light([10 * (k in (i, j)) for k in range(3)]))
    s.poly(lens(c), light((10, 10, 10)))
    s.text(182, 40, t['sheet'], '#fff', at='start', size=14)
    s.rect(130, 340, 440, 12, '#7a5a3a')
    s.rect(150, 352, 10, 48, '#7a5a3a')
    s.rect(540, 352, 10, 48, '#7a5a3a')
    for x, colour, name in zip((200, 350, 500), ((10, 0, 0), (0, 10, 0), (0, 0, 10)), t['lamps'], strict=True):
        lamp(s, x - 30, 340, light(colour))
        dial(s, x + 28, 314, 10, INK, 20, False)
        s.text(x, 376, name, '#fff', bold=True)
    s.add(kit.person('alice', 60, 392, 1.25, 1, 20), kit.person('oliver', 640, 392, 1.2, -1, -20))
    return s


def recipe(t, num):
    s = Sheet(700, 270)
    for i, (weight, word) in enumerate(zip(SKY, t['recipe'], strict=True)):
        x, colour = 80 + 150 * i, [10 * (j == i) for j in range(3)]
        dial(s, x, 60, weight, INK, 34)
        s.rect(x - 45, 130, 90, 62, light([weight * (j == i) for j in range(3)]), INK, 1.2)
        s.text(x, 218, word, size=15, bold=True)
        s.text(x, 240, pair(t, [c * weight // 10 for c in colour]), size=15)
        s.text(x + 75, 170, '+' if i < 2 else '=', size=26, bold=True)
    s.rect(540, 112, 120, 98, light(SKY), INK, 1.5)
    s.text(600, 98, t['sky'], size=15, bold=True)
    s.text(600, 240, pair(t, SKY), size=18, bold=True)
    return s


def cat_on_lamp(t, num):
    s = Sheet(700, 370)
    s.rect(0, 0, 700, 196, NIGHT)
    s.rect(0, 180, 700, 14, '#7a5a3a')
    for x, colour, name, on in ((90, (10, 0, 0), t['lamps'][0], 1), (250, (0, 10, 0), t['lamps'][1], 1), (410, (10, 10, 0), t['yellow'], 1), (585, (0, 0, 10), t['lamps'][2], 0)):
        lamp(s, x, 180, light(colour), on)
        s.text(x, 216, name, bold=True)
    s.path('M535 134C520 104 552 92 588 96C628 92 652 110 640 134Z', '#0f1013', '#cdd3de', 1.5)
    s.add('<circle cx="540" cy="112" r="16" fill="#0f1013" stroke="#cdd3de" stroke-width="1.5"/>')
    s.path('M528 103L526 86L540 97ZM542 97L553 87L552 104Z', '#0f1013', '#cdd3de', 1.5)
    s.path('M530 113q4 3 8 0M542 113q4 3 8 0', stroke='#cdd3de', width=1.6)
    s.path('M640 130C664 128 662 158 640 154', stroke='#0f1013', width=9)
    s.path('M600 84L610 84L600 74L610 74M622 70L634 70L622 57L634 57', stroke='#cdd3de', width=2)
    for x, colour, name in zip((90, 250, 410), ((10, 4, 0), (10, 9, 0), (5, 9, 0)), t['made'], strict=True):
        s.rect(x - 55, 246, 110, 60, light(colour), INK, 1.2)
        s.text(x, 330, name, size=15)
        s.text(x, 352, pair(t, colour), size=15, bold=True)
    s.rect(530, 246, 110, 60, light(VIOLET), INK, 1.2)
    s.line(530, 246, 640, 306, '#fff', 4)
    s.line(530, 306, 640, 246, '#fff', 4)
    s.text(585, 330, t['never'], size=15)
    s.text(585, 352, pair(t, VIOLET), size=15, bold=True)
    return s


def flat(t, num):
    s, ox, oy = Sheet(700, 385), 250, 215

    def at(r, g, b):
        return ox + 170 * g - 75 * r, oy + 62 * r + 22 * g - 150 * b
    s.poly([at(0, 0, 0), at(1.5, 0, 0), at(1.5, 1.9, 0), at(0, 1.9, 0)], SAND, GREY, 1)
    s.line(*at(1, 0, 0), *at(1, 1, 0), GREY, 1.5, '5 5')
    s.line(*at(0, 1, 0), *at(1, 1, 0), GREY, 1.5, '5 5')
    for v, colour, name, (dx, dy), side in (((1, 0, 0), RED, t['lamps'][0], (-14, 0), 'end'), ((0, 1, 0), GREEN, t['lamps'][1], (8, -10), 'start'),
                                            ((1, 1, 0), GOLD, t['yellow'], (14, 14), 'start'), ((0, 0, 1), BLUE, t['lamps'][2], (12, 4), 'start')):
        x, y = at(*v)
        s.arrow(ox, oy, x, y, colour, 5, head=17)
        s.text(x + dx, y + dy, f'{name} {pair(t, v)}', colour if colour != GOLD else '#8a6a00', at=side, bold=True)
    s.dot(ox, oy, INK, 5)
    s.text(at(1.5, .1, 0)[0] + 10, 372, t['plane'], at='start', size=15)
    return s


def net(t, num):
    s, k = Sheet(700, 450), 36
    p = s.plane(170, 400, k, (0, 10), (0, 10), grid=False, step=2)
    s.text(p(10, 0)[0] + 24, 405, t['right'], at='start', size=15)
    s.text(p(0, 10)[0] - 14, p(0, 10)[1] - 10, t['up'], at='end', size=15)

    def inside(a, d):
        """The part of the line a + t d inside the square from 0 to 10."""
        low, high = -99, 99
        for i in (0, 1):
            ends = sorted(((0 - a[i]) / d[i], (10 - a[i]) / d[i]))
            low, high = max(low, ends[0]), min(high, ends[1])
        return (low, high) if low < high else None
    for d, e in ((U, V), (V, U)):
        for m in range(-12, 13):
            a = m * e[0], m * e[1]
            if part := inside(a, d):
                s.line(*p(a[0] + part[0] * d[0], a[1] + part[0] * d[1]), *p(a[0] + part[1] * d[0], a[1] + part[1] * d[1]), '#c3cad3', 1.2)
    for i in range(3):
        s.arrow(*p(i * U[0], i * U[1]), *p((i + 1) * U[0], (i + 1) * U[1]), BLUE, 4, head=14)
    for i in range(2):
        s.arrow(*p(6 + i * V[0], 3 + i * V[1]), *p(7 + i * V[0], 6 + i * V[1]), ORANGE, 4, head=14)
    s.arrow(*p(0, 0), *p(*V), ORANGE, 3, '7 5', head=13)
    s.dot(*p(*GOAL), INK, 7)
    s.text(p(*GOAL)[0] + 14, p(*GOAL)[1] + 5, pair(t, GOAL), at='start', bold=True, size=18)
    s.text(p(4, 1)[0] + 6, p(4, 1)[1] + 6, t['netu'], BLUE, at='start', bold=True)
    s.text(p(7.4, 6)[0], p(7.4, 6)[1] + 6, t['netv'], ORANGE, at='start', bold=True)
    s.text(p(.5, 2.4)[0] - 4, p(.5, 2.4)[1], 'v', ORANGE, at='end', bold=True, size=18)
    s.text(p(1, .5)[0], p(1, .5)[1] - 10, 'u', BLUE, bold=True, size=18)
    return s


def one_line(t, num):
    s = Sheet(700, 370)
    p = s.plane(270, 290, 50, (-1, 5), (-1, 5), num=num)
    s.text(p(5, 0)[0] + 24, 295, t['right'], at='start', size=15)
    s.text(p(0, 5)[0] - 14, p(0, 5)[1] - 8, t['up'], at='end', size=15)
    s.line(*p(-.7, -1.4), *p(2.7, 5.4), GREY, 2, '6 5')
    s.arrow(p(0, 0)[0] - 7, p(0, 0)[1] - 3, p(*Q)[0] - 7, p(*Q)[1] - 3, ORANGE, 4, head=16)
    s.arrow(*p(0, 0), *p(*P), BLUE, 5, head=16)
    s.text(p(*P)[0] + 14, p(*P)[1] + 10, pair(t, P), BLUE, at='start', bold=True)
    s.text(p(*Q)[0] - 20, p(*Q)[1] + 6, pair(t, Q), ORANGE, at='end', bold=True)
    x, y = p(*LOST)
    s.ring(x, y, 10, colour=INK, width=2.5, dash='4 3')
    s.text(x + 18, y - 2, pair(t, LOST), at='start', bold=True)
    s.text(x + 18, y + 18, t['lost'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (attic, recipe, cat_on_lamp, flat, net, one_line, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
