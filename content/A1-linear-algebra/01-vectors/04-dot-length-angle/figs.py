"""The seven pictures of A1 1.4: the wasted pull, the shadow, two triangles, five directions, the turning rope, the way out."""
from math import atan2, cos, degrees, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ANGLES, LANE, PULL, ROPE, SIDE, dot, shadow

FIELD, WOOD, APPLE = '#dfe8cf', '#9a7b4f', '#c0392b'
TEXT = {
    'en': dict(
        c=',', d='.', lane='the lane', way='the way out', rope='rope', light='light', shade='shadow p', rest='rest', third='third side', sides='two sides', right='right angle', other='no right angle',
        product='dot product', along='along the lane', back='backwards', ahead='forwards', long='length of the rope',
        road=[('A wasted pull', 'at a right angle'), ('Right angle', 'dot product 0'), ('Shadow', 'the projection'), ('Cosine', 'the angle'), ('A limit', 'Cauchy-Schwarz')],
        titles=['The professor stands in the field beside the lane and pulls the apple cart at a right angle to the lane', 'The rope (1, 3) throws the shadow (2, 1) on the lane (4, 2), and the rest (-1, 2) stands at a right angle',
                'A triangle with a right angle, where 20 + 5 = 25, and one without, where 20 + 10 is not 10', 'A pull of 100 at 0, 45, 90, 135 and 180 degrees, with the shadows 100, 70.7, 0, -70.7 and -100',
                'Ropes of one length in different directions from one point, and their shadows on the lane inside the circle', 'All four pull along the lane in front of the cart, and the wheel is out of the rut',
                'Five steps: a wasted pull, right angle, shadow, cosine, a limit']),
    'vi': dict(
        c=';', d=',', lane='con đường', way='lối xe cần đi', rope='sợi dây', light='ánh sáng', shade='bóng p', rest='phần còn lại', third='cạnh thứ ba', sides='hai cạnh', right='góc vuông', other='không vuông',
        product='tích vô hướng', along='dọc theo đường', back='ngả về sau', ahead='hướng tới trước', long='độ dài sợi dây',
        road=[('Cú kéo vô ích', 'vì vuông góc'), ('Góc vuông', 'tích vô hướng bằng 0'), ('Cái bóng', 'hình chiếu'), ('Côsin', 'góc giữa hai mũi tên'), ('Giới hạn', 'Cauchy-Schwarz')],
        titles=['Giáo sư đứng ngoài ruộng bên cạnh đường, kéo xe táo theo hướng vuông góc với con đường', 'Sợi dây (1; 3) in bóng (2; 1) lên con đường (4; 2), phần còn lại (-1; 2) vuông góc với đường',
                'Một tam giác vuông có 20 + 5 = 25, và một tam giác không vuông vì 20 + 10 khác 10', 'Lực kéo 100 ở các góc 0, 45, 90, 135 và 180 độ, với bóng là 100; 70,7; 0; -70,7 và -100',
                'Những sợi dây dài bằng nhau theo nhiều hướng từ một điểm, bóng của chúng trên đường đều nằm trong vòng tròn', 'Cả bốn người kéo dọc theo đường ở phía trước xe, và bánh xe đã ra khỏi rãnh',
                'Năm bước: cú kéo vô ích, góc vuông, cái bóng, côsin, giới hạn']),
}


def pair(t, v):
    return '(' + (t['c'] + ' ').join(str(x).replace('-', '−') for x in v) + ')'


def corner(s, x, y, a, size=13):
    """A right angle at (x, y); a is the direction of its first side in degrees."""
    c, d = cos(radians(a)), sin(radians(a))
    s.poly([(x + size * c, y - size * d), (x + size * (c - d), y - size * (d + c)), (x - size * d, y - size * c)], stroke=INK, width=1.5, closed=False)


def cart(s, x, y, rut):
    """The apple cart; (x, y) is the middle of the ground under it. With rut, the front wheel stands lower."""
    s.add(f'<g transform="rotate({5 if rut else 0} {x} {y})">')
    for i in range(9):
        s.add(f'<circle cx="{x - 56 + 14 * i}" cy="{y - 74 - 7 * (i % 2)}" r="8" fill="{APPLE if i % 3 else "#d98a2b"}"/>')
    s.poly([(x - 76, y - 72), (x + 76, y - 72), (x + 64, y - 34), (x - 64, y - 34)], WOOD, INK, 2)
    s.line(x + 70, y - 46, x + 112, y - 36, '#6e5330', 5)
    for dx in (-40, 40):
        s.add(f'<circle cx="{x + dx}" cy="{y - 24}" r="24" fill="#f3e6cc" stroke="{INK}" stroke-width="4"/><circle cx="{x + dx}" cy="{y - 24}" r="4" fill="{INK}"/>')
        for a in range(0, 180, 45):
            s.line(x + dx - 22 * cos(radians(a)), y - 24 - 22 * sin(radians(a)), x + dx + 22 * cos(radians(a)), y - 24 + 22 * sin(radians(a)), INK, 1.5)
    s.add('</g>')


def wasted(t, num):
    s = Sheet(700, 390)
    s.rect(0, 0, 700, 390, FIELD)
    s.rect(0, 232, 700, 132, SAND)
    s.line(0, 232, 700, 232, '#c9bda0', 2)
    s.line(0, 364, 700, 364, '#c9bda0', 2)
    s.path('M300 344Q392 370 470 348L470 356Q392 380 300 352Z', '#a08a60')
    cart(s, 330, 348, True)
    s.add(kit.person('abel', 294, 190, .92, 1, -40))
    s.line(330, 119, 330, 306, '#6e5330', 5)
    corner(s, 330, 232, 0, 20)
    s.add(kit.person('alice', 520, 206, .9, -1, 10), kit.person('oliver', 610, 206, .9, -1))
    s.arrow(520, 316, 640, 316, BLUE, 5, head=17)
    s.text(580, 300, t['way'], BLUE, bold=True)
    s.arrow(236, 206, 236, 100, ORANGE, 5, head=17)
    s.text(220, 158, t['rope'], ORANGE, at='end', bold=True)
    s.text(70, 306, t['lane'], size=15)
    return s


def shade(t, num):
    s = Sheet(700, 400)
    p = s.plane(230, 340, 82, (-1, 4), (0, 3), num=num)
    a, b, c, d = p(-1, -.25 - .5), p(4.4, 2.2 - .25), p(4.4, 2.2 + .25), p(-1, .25 - .5)
    s.poly([a, b, c, d], '#e9dcbb', opacity=.8)
    q = shadow(ROPE, LANE)
    for k in (.3, .65):
        x, y = k * 2, k
        s.arrow(*p(x - .95, y + 1.9), *p(x - .16, y + .32), '#d9b13a', 1.6, '4 4', head=8)
    s.text(p(-.35, 2.5)[0], p(-.35, 2.5)[1], t['light'], '#8a6a00', at='end', size=15)
    s.arrow(*p(0, 0), *p(*LANE), BLUE, 3, head=15)
    s.text(p(4.4, 2)[0] - 2, p(4.4, 2)[1] + 46, t['lane'], size=15)
    s.line(*p(0, 0), *p(*q), INK, 8)
    s.arrow(*p(*q), *p(*ROPE), GREY, 4, '7 5', head=14)
    s.arrow(*p(0, 0), *p(*ROPE), ORANGE, 5, head=17)
    corner(s, *p(*q), 26.57)
    s.text(p(*ROPE)[0] + 10, p(*ROPE)[1] - 10, 'v = ' + pair(t, ROPE), ORANGE, at='start', bold=True, size=18)
    s.text(p(*LANE)[0] + 12, p(*LANE)[1] - 14, 'u = ' + pair(t, LANE), BLUE, at='start', bold=True, size=18)
    s.text(p(1.55, .4)[0], p(1.55, .4)[1] + 8, f"{t['shade']} = {pair(t, q).replace('.0', '')}", at='start', bold=True)
    s.text(p(1.62, 2.02)[0] + 10, p(1.62, 2.02)[1] + 2, f"{t['rest']} {pair(t, SIDE)}", '#555', at='start', bold=True)
    return s


def triangles(t, num):
    s, k = Sheet(700, 340), 46
    for x0, v, word in ((90, SIDE, t['right']), (420, ROPE, t['other'])):
        y0 = 210

        def at(x, y, x0=x0, y0=y0):
            return x0 + k * x, y0 - k * y
        s.poly([at(0, 0), at(*LANE), at(*v)], PALE, opacity=.8)
        s.line(*at(*LANE), *at(*v), INK, 3, '7 5')
        s.arrow(*at(0, 0), *at(*LANE), BLUE, 4, head=15)
        s.arrow(*at(0, 0), *at(*v), ORANGE, 4, head=15)
        if v == SIDE:
            corner(s, x0, y0, 26.57)
        one, two = dot(LANE, LANE), dot(v, v)
        three = one + two - 2 * dot(LANE, v)
        s.text(x0 + k * 2.4, y0 - k * .75, one, BLUE, at='start', bold=True, size=18)
        s.text(*(at(v[0] / 2 - .25, v[1] / 2 - .1)), two, ORANGE, at='end', bold=True, size=18)
        s.text(at((4 + v[0]) / 2, 0)[0], at(0, (2 + v[1]) / 2)[1] - 14, three, bold=True, size=18)
        x = x0 + 75
        s.text(x, 256, f"{t['sides']}: {one} + {two} = {one + two}", size=16)
        s.text(x, 280, f"{t['third']}: {three}", size=16)
        s.text(x, 304, f"{t['product']}: {dot(LANE, v)}", size=16, bold=True)
        s.text(x, 328, word, size=15)
    return s


def five(t, num):
    s, k = Sheet(700, 250), 58
    for i, a in enumerate(ANGLES):
        x, y = 78 + 136 * i, 150
        c, d = k * cos(radians(a)), k * sin(radians(a))
        s.rect(x - 64, y - 5, 128, 10, '#e9dcbb')
        if abs(c) > 1:
            s.line(x, y, x + c, y, INK, 8)
        if a in (45, 135):
            s.line(x + c, y, x + c, y - d, GREY, 1.5, '4 4')
        up = 9 if a in (0, 180) else 0
        s.arrow(x, y - up, x + c, y - d - up, ORANGE, 4, head=14)
        s.dot(x, y, INK, 5)
        s.text(x, 50, f'{a}°', bold=True, size=20)
        part = round(PULL * cos(radians(a)), 1)
        s.text(x, 194, f'{part:g}'.replace('-', '−').replace('.', t['d']), bold=True, size=18)
    s.arrow(560, 232, 660, 232, BLUE, 3, head=12)
    s.text(550, 237, t['ahead'], BLUE, at='end', size=15)
    s.line(60, 232, 90, 232, INK, 8)
    s.text(100, 237, t['along'], at='start', size=15)
    return s


def turning(t, num):
    s, x, y, r = Sheet(700, 370), 350, 220, 180
    s.rect(60, y - 7, 580, 14, '#e9dcbb')
    s.arc(x, y, r, 0, 180, GREY, 1.5)
    for i, a in enumerate((25, 62, 125)):
        c, d = r * cos(radians(a)), r * sin(radians(a))
        level = y + (56, 28, 28)[i]
        s.line(x + c, y - d, x + c, level, GREY, 1.5, '5 4')
        s.arrow(x, y, x + c, y - d, ORANGE, 5, head=17)
        s.line(x, level, x + c, level, INK, 8)
        s.text(x + (r + 20) * cos(radians(a)), y - (r + 20) * sin(radians(a)) + 5, 'ABC'[i], ORANGE, bold=True, size=18)
        s.text(x - 16 if i == 0 else x + c + (16 if c > 0 else -16), level + 6, 'ABC'[i], bold=True, size=18)
        corner(s, x + c, y, 90 if c > 0 else 0, 10)
    s.dot(x, y, INK, 6)
    for e in (-1, 1):
        s.line(x + e * r, y - 14, x + e * r, y + 96, INK, 2)
    s.line(x, y, x, y + 96, INK, 2)
    s.size(x, y + 90, x + r, y + 90, t['long'], gap=22)
    s.size(x - r, y + 90, x, y + 90, t['long'], gap=22)
    return s


def together(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 300, FIELD)
    s.rect(0, 150, 700, 110, SAND)
    s.line(0, 150, 700, 150, '#c9bda0', 2)
    s.line(0, 260, 700, 260, '#c9bda0', 2)
    s.path('M20 238Q70 262 130 240L130 246Q70 270 20 244Z', '#a08a60')
    cart(s, 190, 232, False)
    s.line(300, 196, 660, 170, '#6e5330', 5)
    for who, x, k in (('oliver', 384, .95), ('alice', 456, .95), ('dealer', 540, .95), ('abel', 632, .92)):
        s.add(f'<g transform="rotate(12 {x} 244)">' + kit.person(who, x, 244, k, 1, 190 if who in ('oliver', 'alice') else 200) + '</g>')
    s.arrow(320, 282, 640, 282, ORANGE, 5, head=17)
    s.line(320, 292, 640, 292, INK, 6)
    s.text(306, 288, t['rope'], ORANGE, at='end', bold=True)
    for i in range(11):
        s.add(f'<circle cx="{24 + 20 * i}" cy="{274 + 9 * (i % 2)}" r="7" fill="{APPLE}"/>')
    s.arrow(330, 40, 470, 40, BLUE, 5, head=17)
    s.text(318, 46, t['way'], BLUE, at='end', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert round(degrees(atan2(LANE[1], LANE[0])), 2) == 26.57 and hypot(*LANE) > 4
    pictures = (wasted, shade, triangles, five, turning, together, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
