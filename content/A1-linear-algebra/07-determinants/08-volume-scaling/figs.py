"""The eight pictures of A1 7.8, drawn from the numbers of the town in the cupboard."""
from math import asinh, cos, pi, radians, sin, tan

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import FOURS, POND, STREETS, cells

GRASS, RED, STRAW, WATER = '#7fa65a', '#b8442f', '#e3bd62', '#8fb8d8'
TEXT = {
    'en': dict(knob='knob at', ribbon='ribbon', roof='paint', loaf='dough', dirs='directions', left='what is left', pond='round pond', ellipse='ellipse', inside='wholly in the water', edge='cut by the edge',
               gate='gate', number='number 4', before='before', after='after', vol='volume 0', area='area 6 times as large', town='the town', earth='on the earth', chart='on the map', degree='degrees',
               road=[('Knob', 's for each direction'), ('Small squares', 'one factor for all'), ('Any shape', '|det A| times'), ('The shape', 'is not in the number'), ('Curved gate', 'a number per place')],
               titles=['One segment of ribbon, one roof panel and one loaf become two segments, four panels and eight loaves', 'The curve of the powers of 0.9 from 0 to 100 directions falls towards 0',
                       'A disk on a net of small squares and the ellipse on a net of small parallelograms', 'A round pond and its three images: a circle, a flat ellipse and a leaning ellipse, all with the same area',
                       'A small town of blocks becomes a flat plan', 'Three equal strips at the heights 0 to 3 become strips from 0 to 1, 1 to 4 and 4 to 9',
                       'Three equal squares on the earth, and squares with the areas 1, 2 and 4 on the sea map', 'Five steps: knob, small squares, any shape, what the number does not tell, curved gate']),
    'vi': dict(knob='núm ở số', ribbon='ruy băng', roof='sơn', loaf='bột', dirs='số chiều', left='phần còn lại', pond='ao tròn', ellipse='hình elip', inside='nằm trọn trong nước', edge='bị bờ ao cắt',
               gate='cổng', number='số 4', before='trước khi qua cổng', after='sau khi qua cổng', vol='thể tích 0', area='diện tích gấp 6 lần', town='thị trấn', earth='trên Trái Đất', chart='trên bản đồ', degree='độ',
               road=[('Núm vặn', 'mỗi chiều một số s'), ('Ô vuông nhỏ', 'cùng một hệ số'), ('Mọi hình', 'gấp |det A| lần'), ('Hình dạng', 'định thức không cho biết'), ('Cổng cong', 'mỗi nơi một số')],
               titles=['Một đoạn ruy băng, một tấm mái và một ổ bánh thành hai đoạn, bốn tấm và tám ổ', 'Đường cong của lũy thừa của 0,9 từ 0 đến 100 chiều đi xuống sát 0',
                       'Hình tròn trên lưới ô vuông nhỏ và hình elip trên lưới hình bình hành nhỏ', 'Ao tròn và ba ảnh của ao: hình tròn, hình elip dẹt và hình elip nghiêng, diện tích bằng nhau',
                       'Một thị trấn nhỏ bằng khối thành một tấm bản đồ phẳng', 'Ba dải bằng nhau ở độ cao từ 0 đến 3 thành ba dải từ 0 đến 1, từ 1 đến 4 và từ 4 đến 9',
                       'Ba ô vuông bằng nhau trên Trái Đất, và ba ô vuông có diện tích 1, 2 và 4 trên bản đồ đi biển', 'Năm bước: núm vặn, ô vuông nhỏ, mọi hình, hình dạng, cổng cong']),
}


def space(x0, y0, k):
    return lambda x, y, z: (x0 + k * (x + .35 * y), y0 - k * (z + .3 * y))


def block(s, at, x, y, z, a, b, c, fill):
    """A box with the corner (x, y, z) and the sides a, b, c; the front, the right side and the top can be seen."""
    front = [(x, y, z), (x + a, y, z), (x + a, y, z + c), (x, y, z + c)]
    side = [(x + a, y, z), (x + a, y + b, z), (x + a, y + b, z + c), (x + a, y, z + c)]
    top = [(x, y, z + c), (x + a, y, z + c), (x + a, y + b, z + c), (x, y + b, z + c)]
    for face, colour, opacity in ((front, fill, 1), (side, INK, 1), (top, '#ffffff', 1)):
        s.poly([at(*p) for p in face], fill, INK, 1.2, 1)
        if colour != fill:
            s.poly([at(*p) for p in face], colour, INK, 1.2, .22 * opacity)


def through(m, x, y):
    return m[0][0] * x + m[0][1] * y, m[1][0] * x + m[1][1] * y


def ring(m, n=120):
    return [through(m, cos(2 * pi * i / n), sin(2 * pi * i / n)) for i in range(n)]


def orders(t, num):
    s, k = Sheet(700, 350), 48
    rows = ((t['ribbon'], '1', '2', 70), (t['roof'], '1', '4', 175), (t['loaf'], '1', '8', 318))
    for word, x, n in ((f"{t['knob']} 1", 210, 1), (f"{t['knob']} 2", 440, 2)):
        s.text(x, 28, word, bold=True, size=18)
        x0 = x - n * k / 2
        for i in range(n):
            s.rect(x0 + i * k, 64, k, 12, RED, INK, 1.3, 3, .8)
        at = space(x0 - .35 * n * k / 2, 182, k)
        for i in range(n):
            for j in range(n):
                s.poly([at(i, 1.6 * j, 0), at(i + 1, 1.6 * j, 0), at(i + 1, 1.6 * (j + 1), 0), at(i, 1.6 * (j + 1), 0)], BLUE, INK, 1.3, .5)
        at = space(x0 - .35 * n * k / 2, 328, k)
        for z in range(n):
            for j in reversed(range(n)):
                for i in range(n):
                    block(s, at, i, j, z, 1, 1, 1, STRAW)
    for word, _, times, y in rows:
        s.text(30, y, word, at='start', size=17)
        s.text(610, y, f'× {times}', bold=True, size=20)
    return s


def many(t, num):
    s = Sheet(700, 310)
    x0, y0, w, h = 90, 250, 5.4, 200
    for v in (0, .25, .5, .75, 1):
        s.line(x0, y0 - h * v, x0 + 100 * w, y0 - h * v, '#d8d2c2', 1)
        s.text(x0 - 10, y0 - h * v + 5, num(v), at='end', size=15)
    s.line(x0, y0, x0 + 100 * w, y0, INK, 1.6)
    s.line(x0, y0, x0, y0 - h, INK, 1.6)
    for n in range(0, 101, 20):
        s.line(x0 + n * w, y0, x0 + n * w, y0 + 5, INK, 1.4)
        s.text(x0 + n * w, y0 + 22, str(n), size=15)
    s.text(x0 + 50 * w, y0 + 46, t['dirs'], size=16)
    s.text(x0 - 60, 26, t['left'], at='start', size=16)
    s.curve([(x0 + n * w, y0 - h * .9 ** n) for n in range(101)], BLUE, 3)
    for n, value, dx, dy in ((3, '0.729', 14, -16), (10, '0.35', 14, -4), (50, '0.005', 0, -20)):
        y = y0 - h * .9 ** n
        s.dot(x0 + n * w, y, RED, 5)
        s.text(x0 + n * w + dx, y + dy + 4, f'{n}: {value}' if num(.5) == '0.5' else f'{n}: {value}'.replace('.', ','), at='start' if dx else 'middle', size=16)
    s.dot(x0 + 100 * w, y0 - h * .9 ** 100, RED, 5)
    s.text(x0 + 100 * w + 6, y0 - 14, '100: 0.000027' if num(.5) == '0.5' else '100: 0,000027', at='end', size=16)
    return s


def pond(t, num):
    s, k, n = Sheet(700, 370), 78, 5
    for m, cx, word, x in (([[1, 0], [0, 1]], 115, t['pond'], 115), (POND, 480, t['ellipse'], 480)):
        def at(x, y, m=m, cx=cx):
            u, v = through(m, x, y)
            return cx + k * u, 185 - k * v
        for a, b, whole in cells(n):
            s.poly([at(a / n, b / n), at((a + 1) / n, b / n), at((a + 1) / n, (b + 1) / n), at(a / n, (b + 1) / n)], BLUE, INK, .8, .5 if whole else .14)
        s.poly([(cx + k * u, 185 - k * v) for u, v in ring(m)], 'none', '#123a6b', 3, 1)
        s.text(x, 34, word, bold=True, size=18)
    s.arrow(222, 185, 280, 185, INK, 3, head=12)
    s.text(251, 170, t['gate'], size=16)
    for x, o, word in ((60, .5, t['inside']), (330, .14, t['edge'])):
        s.rect(x, 340, 18, 18, BLUE, INK, .8, 0, o)
        s.text(x + 28, 354, word, at='start', size=16)
    return s


def fours(t, num):
    s, k = Sheet(700, 340), 23
    s.poly([(50 + k * u, 130 - k * v) for u, v in ring([[1, 0], [0, 1]])], WATER, INK, 1.6, .9)
    s.text(50, 250, t['pond'], size=15)
    for m, cx in zip(FOURS, (190, 355, 575), strict=True):
        s.poly([(cx + k * u, 130 - k * v) for u, v in ring(m)], WATER, INK, 1.6, .9)
        s.matrix(cx - 32, 240, m, 32, 28)
        s.text(cx, 326, t['number'], size=16, bold=True)
    return s


def plan(t, num):
    s = Sheet(700, 210)
    houses = ((.2, 1.2, .8, .6, 1.6), (1.6, 1.3, .9, .5, .6), (.3, .2, .6, .6, .7), (1.3, .2, .5, .6, .9), (2.2, .2, .6, .7, .6))
    at = space(30, 150, 50)
    s.poly([at(0, 0, 0), at(3, 0, 0), at(3, 2, 0), at(0, 2, 0)], '#efe6cf', INK, 1.4, 1)
    fills = (RED, STRAW, BLUE, ORANGE, GRASS)
    for (x, y, a, b, c), f in zip(houses, fills, strict=True):
        block(s, at, x, y, 0, a, b, c, f)
    s.arrow(245, 115, 295, 115, INK, 3, head=12)
    flat = space(310, 150, 42)
    s.poly([flat(0, 0, 0), flat(6, 0, 0), flat(6, 6, 0), flat(0, 6, 0)], '#efe6cf', INK, 1.4, 1)
    for (x, y, a, b, _), f in zip(houses, fills, strict=True):
        s.poly([flat(2 * x, 3 * y, 0), flat(2 * (x + a), 3 * y, 0), flat(2 * (x + a), 3 * (y + b), 0), flat(2 * x, 3 * (y + b), 0)], f, INK, 1, .7)
    s.text(110, 190, t['town'], size=17)
    s.text(440, 190, f"{t['vol']}, {t['area']}", size=17, bold=True)
    return s


def strips(t, num):
    s, k, y0 = Sheet(700, 320), 28, 285
    fills = (STRAW, GRASS, BLUE)
    for x0, f, word in ((130, lambda y: y, t['before']), (430, lambda y: y * y, t['after'])):
        for a, b, fill in zip(STREETS, STREETS[1:], fills, strict=False):
            s.rect(x0, y0 - k * f(b), 4 * k, k * (f(b) - f(a)), fill, INK, 1.2, 0, .45)
            if x0 == 430:
                s.text(x0 + 4 * k + 14, y0 - k * (f(a) + f(b)) / 2 + 6, f'× {b * b - a * a}', at='start', bold=True, size=18)
        for i in range(1, 4):
            s.line(x0 + i * k, y0, x0 + i * k, y0 - k * f(3), GREY, 1)
        for v in STREETS:
            s.line(x0 - 6, y0 - k * f(v), x0 + 4 * k, y0 - k * f(v), INK, 2)
            s.text(x0 - 12, y0 - k * f(v) + 5, str(f(v)), at='end', size=16)
        s.text(x0 + 2 * k, y0 + 24, word, size=16)
    s.arrow(290, 240, 350, 240, INK, 3, head=12)
    s.text(320, 224, t['gate'], size=16)
    s.text(92, y0 - k * 3 - 16, 'y', size=17, italic=True)
    s.text(392, 26, 'y²', size=17, italic=True)
    return s


def chart(t, num):
    s, k, y0, side = Sheet(700, 340), 150, 290, .3
    s.text(190, 30, t['earth'], bold=True, size=17)
    s.text(500, 30, t['chart'], bold=True, size=17)
    for deg, times, fill, x in ((0, 1, STRAW, 440), (45, 2, GRASS, 440), (60, 4, BLUE, 570)):
        y, y1 = y0 - k * asinh(tan(radians(deg))), y0 - k * radians(deg)
        a, x1 = k * side, 160 if deg == 45 else 225
        for (xa, ya), (xb, yb) in (((110, y1), (275, y1)), ((275, y1), (345, y)), ((345, y), (660, y))):
            s.line(xa, ya, xb, yb, GREY, 1.2, '6 5')
        s.text(100, y1 + 5, f"{deg} {t['degree']}", at='end', size=16)
        s.rect(x1 - a / 2, y1 - a / 2, a, a, fill, INK, 1.4, 0, .75)
        b = a / cos(radians(deg))
        s.rect(x - b / 2, y - b / 2, b, b, fill, INK, 1.4, 0, .75)
        s.text(x, y + 6, f'× {times}', bold=True, size=18)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (orders, many, pond, fours, plan, strips, chart, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
