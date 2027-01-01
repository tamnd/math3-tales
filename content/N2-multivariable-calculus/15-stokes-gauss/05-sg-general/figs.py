"""The seven pictures of N2 15.5. The ends of the stick come from sums.py."""
from math import cos, hypot, pi, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import ENDS, STICK

WARM = '#f6d98a'
LIGHT = '#f2cf6b'
TEXT = {
    'en': dict(
        r1='distance 1', r2='distance 2', a1='area 1, strength 1', a2='area 4, strength ¼', snow='snow', hollow='hollow', outer='outer skin', inner='inner skin', light='light', out='counted outwards', grow='grows by 7',
        speed='speed to the east', metres='decimetres to the east', hoops='two hoops in the pond', globes='two globes round the candle', drain='hole',
        road=[('The dark lantern', 'the sheet says 0'), ('Each globe', '4π goes through it'), ('The two skins', '4π − 4π'),
              ('A stick with four ends', '8 − 1 − 1 + 8 = 14'), ('The snow cat', 'any skin round the flame'), ('The land of the cranes', 'only the rim is known')],
        titles=['Oliver reads a sheet beside a lantern of snow that stands on a bench. Euclid sits on the other side',
                'Light from a flame goes through a square window at the distance 1 and covers four such squares at the distance 2',
                'A ring of snow round a candle that shines to all sides. Eight arrows point away from the outer skin, eight arrows point from the inner skin into the hollow. Outside +4π, inside −4π',
                'A stick through the ring of snow with the numbers 8, −1, −1, 8 at its ends, and below it the curve of the speed from −8 to −1 and from 1 to 8',
                'A cube and a cat with a flame inside, each with 4π, in the cat a small globe round the flame, and a cat with the flame beside it, with 0',
                'A ring between two hoops with 2π outside and −2π inside, and a shell between two globes with 4π and −4π',
                'Six boxes: the dark lantern, each globe, the two skins, a stick with four ends, the snow cat, the land of the cranes']),
    'vi': dict(
        r1='khoảng cách 1', r2='khoảng cách 2', a1='diện tích 1, độ mạnh 1', a2='diện tích 4, độ mạnh ¼', snow='tuyết', hollow='khoang rỗng', outer='vỏ ngoài', inner='vỏ trong', light='ánh sáng', out='tính theo chiều ra', grow='tăng thêm 7',
        speed='tốc độ về phía đông', metres='số đề-xi-mét về phía đông', hoops='hai vành trong bể', globes='hai mặt cầu quanh ngọn nến', drain='lỗ',
        road=[('Chiếc đèn tối om', 'bài tính bảo là 0'), ('Mỗi mặt cầu', 'có 4π đi qua'), ('Hai lớp vỏ', '4π − 4π'),
              ('Que cắt tuyết bốn lần', '8 − 1 − 1 + 8 = 14'), ('Con mèo tuyết', 'vỏ nào quanh lửa cũng thế'), ('Vùng đất của sếu', 'chỉ biết phần rìa')],
        titles=['Oliver đọc tờ giấy bên chiếc đèn tuyết đặt trên ghế dài. Euclid ngồi phía bên kia',
                'Ánh sáng từ ngọn lửa đi qua một ô cửa vuông ở khoảng cách 1 và phủ bốn ô như thế ở khoảng cách 2',
                'Một vòng tuyết quanh ngọn nến chiếu ra mọi phía. Tám mũi tên chỉ ra xa từ vỏ ngoài, tám mũi tên từ vỏ trong chỉ vào khoang rỗng. Ngoài là +4π, trong là −4π',
                'Một chiếc que xuyên qua vòng tuyết với các số 8, −1, −1, 8 ở các đầu, phía dưới là đường cong tốc độ từ −8 tới −1 và từ 1 tới 8',
                'Một hình lập phương và một con mèo có ngọn lửa ở trong, mỗi hình 4π, trong con mèo có mặt cầu nhỏ quanh ngọn lửa, và một con mèo có ngọn lửa ở bên cạnh, với số 0',
                'Dải giữa hai vành với 2π ở ngoài và −2π ở trong, và lớp tuyết giữa hai mặt cầu với 4π và −4π',
                'Sáu ô: chiếc đèn tối om, mỗi mặt cầu, hai lớp vỏ, que cắt mặt tuyết bốn lần, con mèo tuyết, vùng đất của sếu']),
}
CIRCLE = [2 * pi * k / 72 for k in range(73)]


class Space:
    """A view from above and from the south: east goes right, north goes back, up goes up."""

    def __init__(self, x0, y0, unit, az=28, el=24):
        self.o, self.u, self.a, self.e = (x0, y0), unit, radians(az), radians(el)

    def __call__(self, x, y, z=0):
        x, y, z = float(x), float(y), float(z)
        right, back = x * cos(self.a) + y * sin(self.a), y * cos(self.a) - x * sin(self.a)
        return self.o[0] + self.u * right, self.o[1] - self.u * (z * cos(self.e) + back * sin(self.e))


def way(s, points, colour=ORANGE, width=3.5, head=13, heads=(1,)):
    """A curve with arrow heads at the given parts of its length."""
    s.curve(points if 1 not in heads else points[:-1], colour, width)
    for part in heads:
        k = max(2, round(part * (len(points) - 1)))
        j = k - 1
        while j and hypot(points[k][0] - points[j][0], points[k][1] - points[j][1]) < 1.4 * head:
            j -= 1
        (a, b), (c, d) = points[j], points[k]
        size = hypot(c - a, d - b)
        u, v = (c - a) / size * head, (d - b) / size * head
        s.poly([(c, d), (c - u - .45 * v, d - v + .45 * u), (c - u + .45 * v, d - v - .45 * u)], colour)


def flame(s, x, y, k=1):
    s.rect(x - 5 * k, y, 10 * k, 24 * k, '#ffffff', INK, 1.5)
    s.path(f'M{x} {y - 26 * k}C{x + 11 * k} {y - 10 * k} {x + 7 * k} {y} {x} {y - 2 * k}C{x - 7 * k} {y} {x - 11 * k} {y - 10 * k} {x} {y - 26 * k}Z', ORANGE, None)


def ball(s, x, y, r, colour, width=2, fill=None, opacity=1):
    if fill:
        s.poly([(x + r * cos(a), y + r * sin(a)) for a in CIRCLE], fill, None, opacity=opacity)
    s.ring(x, y, r, r, colour, width, '')


def scene(t, num):
    s = Sheet(700, 330)
    s.line(20, 306, 680, 306, INK, 2)
    for r, o in ((175, .12), (135, .18), (100, .25)):
        s.poly([(350 + r * cos(a), 176 + r * sin(a) * .74) for a in CIRCLE], WARM, None, opacity=o)
    s.rect(270, 246, 160, 12, SAND, INK, 2), s.rect(284, 258, 10, 48, SAND, INK, 2), s.rect(406, 258, 10, 48, SAND, INK, 2)
    ball(s, 350, 180, 66, INK, 2, '#ffffff')
    ball(s, 350, 180, 33, GREY, 1.5, WARM, .9)
    flame(s, 350, 182, .9)
    s.add(kit.person('oliver', 205, 306, 1.35, 1, 62), kit.cat(510, 306, 1.1, INK, -1))
    s.poly([(246, 176), (282, 170), (288, 206), (252, 212)], '#ffffff', INK, 1.8)
    for k in range(4):
        s.line(254, 184 + 6.5 * k, 278, 180 + 6.5 * k, GREY, 1.5)
    return s


def window(t, num):
    s = Sheet(700, 400)
    q = Space(90, 190, 215, az=18, el=16)
    w = .28
    near = [(1, a * w, b * w) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    far = [(2, 2 * b, 2 * c) for _, b, c in near]
    for v in far:
        s.line(*q(0, 0, 0), *q(*v), WARM, 2.5)
    s.poly([q(*p) for p in far], WARM, INK, 2, .55)
    s.line(*q(2, 0, -2 * w), *q(2, 0, 2 * w), INK, 1.5), s.line(*q(2, -2 * w, 0), *q(2, 2 * w, 0), INK, 1.5)
    s.poly([q(*p) for p in near], WARM, INK, 2, .9)
    for v in far:
        s.line(*q(1, v[1] / 2, v[2] / 2), *q(*v), ORANGE, 1.8)
    for u in near:
        s.line(*q(0, 0, 0), *q(*u), ORANGE, 1.8)
    flame(s, *q(0, 0, .03), 1.1)
    for p, a, b in ((q(1, 0, 0), t['r1'], t['a1']), (q(2, 0, 0), t['r2'], t['a2'])):
        s.text(p[0] + (-30 if a == t['r1'] else 60), 364, a, bold=True, size=15), s.text(p[0] + (-30 if a == t['r1'] else 60), 386, b, size=15)
    return s


def shell(s, x, y, u, arrows=True, light=False):
    ball(s, x, y, 2 * u, INK, 2.5, BLUE, .16)
    ball(s, x, y, u, INK, 2.5, '#ffffff')
    for k in range(8 * light):
        c, d = cos(k * pi / 4 + .39), sin(k * pi / 4 + .39)
        s.arrow(x + 24 * c, y + 24 * d, x + (2 * u + 62) * c, y + (2 * u + 62) * d, LIGHT, 8, head=18)
    if arrows:
        for k in range(8):
            c, d = cos(k * pi / 4 + .39), sin(k * pi / 4 + .39)
            s.arrow(x + 2 * u * c, y + 2 * u * d, x + (2 * u + 40) * c, y + (2 * u + 40) * d, BLUE, 3, head=11)
        for k in range(8):
            c, d = cos(k * pi / 4 + .39), sin(k * pi / 4 + .39)
            s.arrow(x + u * c, y + u * d, x + (u - 24) * c, y + (u - 24) * d, ORANGE, 3, head=9)


def two(t, num):
    s = Sheet(700, 370)
    x, y, u = 260, 185, 66
    shell(s, x, y, u, light=True)
    flame(s, x, y - 2, .8)
    s.line(500, 268, 540, 268, LIGHT, 8), s.text(550, 273, t['light'], at='start')
    for word, value, colour, yy in ((t['outer'], '+4π', BLUE, 108), (t['inner'], '−4π', ORANGE, 196)):
        s.text(500, yy, word, at='start'), s.text(500, yy + 26, value, colour, at='start', bold=True, size=20)
    s.line(492, 103, x + 2 * u * cos(.62), y - 2 * u * sin(.62), GREY, 1.3), s.line(492, 191, x + u, y + 3, GREY, 1.3)
    s.text(x, y + 1.5 * u + 8, t['snow'], size=15)
    return s


def four(t, num):
    s = Sheet(700, 570)
    x, y, u = 330, 150, 62
    shell(s, x, y, u, False)
    s.line(x - 3.3 * u, y, x + 3.3 * u, y, GREY, 1.5)
    for a, b in ((-2, -1), (1, 2)):
        s.line(x + a * u, y, x + b * u, y, BLUE, 7)
    for p, side, value in zip(STICK, (-1, 1, -1, 1), ENDS, strict=True):
        s.arrow(x + p * u, y, x + p * u + side * 36, y, ORANGE, 3.5, head=11)
        s.text(x + p * u + side * 22, y - 14, num(value, 0, True), bold=True)
    s.text(694, 120, t['out'], size=15, at='end')
    y0, v = 396, 14
    s.line(x - 3 * u, y0, x + 3 * u, y0, INK, 1.5)
    for k in (-8, -1, 1, 8):
        s.line(x - 2.7 * u, y0 - k * v, x + 2.7 * u, y0 - k * v, PALE, 1.2), s.text(x - 2.9 * u, y0 - k * v + 5, num(k), at='end', size=15)
    for a, b in ((-2, -1), (1, 2)):
        for p in (a, b):
            s.line(x + p * u, y + 8, x + p * u, y0 + 8 * v, GREY, 1, '4 4')
        s.curve([(x + (a + (b - a) * k / 20) * u, y0 - v * (a + (b - a) * k / 20)**3) for k in range(21)], BLUE, 4)
        m = x + (b + .18 if a < 0 else a - .18) * u
        s.arrow(m, y0 - v * a**3, m, y0 - v * b**3, ORANGE, 3, head=11)
        s.text(m + (8 if a < 0 else -8), y0 - v * (-3.7 if a < 0 else 5) + 5, t['grow'], at='start' if a < 0 else 'end', size=15)
    for p in STICK:
        s.text(x + p * u, y0 + 8 * v + 20, num(p), size=15)
    s.text(x, y0 + 8 * v + 20, '0', size=15), s.text(x, y0 + 8 * v + 42, t['metres'], size=15)
    s.text(40, y0 - 8 * v - 22, t['speed'], at='start', size=15)
    return s


CAT = ('M{a} 250C{b} 210 {b} 170 {c} 150C{d} 130 {d} 108 {e} 92L{f} 46L{g} 74L{h} 74L{i} 46L{j} 92C{k} 108 {k} 130 {l} 150C{m} 170 {m} 210 {n} 250Z')


def cat(s, x):
    spots = dict(a=-62, b=-72, c=-36, d=-52, e=-44, f=-42, g=-16, h=16, i=42, j=44, k=52, l=36, m=72, n=62)
    s.path(CAT.format(**{k: x + v for k, v in spots.items()}), BLUE, INK, 2.5, .14)


def rays(s, x, y, r, n=10):
    for k in range(n):
        c, d = cos(2 * pi * k / n + .31), sin(2 * pi * k / n + .31)
        if d * r > 108:
            continue
        long = r if d < -.6 else min(r, 98)
        s.arrow(x + 32 * c, y + 32 * d, x + long * c, y + long * d, ORANGE, 2, head=8)


def skins(t, num):
    s = Sheet(700, 345)
    s.line(20, 251, 680, 251, GREY, 1.5)
    s.rect(50, 110, 140, 140, '#e3ecf8', INK, 2.5)
    rays(s, 120, 180, 96), flame(s, 120, 178, .9)
    cat(s, 340), ball(s, 340, 186, 31, INK, 1.8, '#ffffff'), rays(s, 340, 186, 136), flame(s, 340, 187, .9)
    cat(s, 560), flame(s, 662, 226, .9)
    for k in range(5):
        a = pi + .1 + k * .17
        s.arrow(662 + 24 * cos(a), 214 + 24 * sin(a), 662 + (192 + 11 * k) * cos(a), 214 + (192 + 11 * k) * sin(a), ORANGE, 2, head=8)
    for x, word in ((120, '4π'), (340, '4π'), (560, '0')):
        s.text(x, 332, word, bold=True, size=24)
    return s


def pair(t, num):
    s = Sheet(700, 360)
    for x, kind in ((180, 0), (520, 1)):
        y, u = 190, 62
        shell(s, x, y, u, bool(kind))
        if kind:
            flame(s, x, y - 2, .8)
        else:
            way(s, [(x + 2 * u * cos(a), y - 2 * u * sin(a)) for a in CIRCLE], BLUE, 3.5, 14, (.12, .45, .78))
            way(s, [(x + u * cos(a), y + u * sin(a)) for a in CIRCLE], ORANGE, 3.5, 13, (.2, .55, .9))
            s.dot(x, y, INK, 7), s.text(x, y + 28, t['drain'], size=15)
        s.text(x, 24, t['globes'] if kind else t['hoops'], bold=True)
        n = '4π' if kind else '2π'
        s.text(x, 356, f'{n} − {n} = 0', bold=True, size=18)
    return s


def draw(lang, t, num):
    for i, make in enumerate((scene, window, two, four, skins, pair)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
