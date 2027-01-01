"""The eight pictures of A2 1.7: the change of shift, one dial and two, one jar, times 1 + i, the mirror, the tower, four members, the road."""
from math import cos, hypot, pi, sin

from kit import cat, person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FACTOR, FOUR, Z, four, mirror, times

FORSOLK = ('boris', dict(coat='#5d6b52', hair='#4a4038'))
DAY = ('nell', dict(coat='#d9a86c', hair='#3a2d26'))
NIGHT = ('magnus', dict(h=140, coat='#3d4a7a', hair='#8d8a86'))
TEXT = {
    'en': dict(
        night='night shift', day='day shift', right='right', up='up', one=('the whole plane', 'only one line'), turn='times i', mirror='mirror', size='dimension {}', products='products',
        road=[('Two cards', 'a 1 and a 2'), ('One jar or two', 'who may use i?'), ('Times 1 + i', 'one entry or four'),
              ('The mirror', 'for the day only'), ('The tower', 'jars times jars'), ('Finite fields', '4 yes, 6 no')],
        titles=['A door with one nail. On the left a woman of the day shift with a card 2, on the right a man of the night shift with a card 1. Between them a basket with the jars 1 and i, and Forsolk on his stool',
                'On the left a round dial with a hand to the point 3 to the right and 2 up. On the right two dials, one at 3 and one at 2',
                'On the left a whole plane is coloured and 3 + 2i lies in it. On the right only the horizontal line is coloured, 3 + 2i lies above it',
                'A dashed square with the corners 0, 1, 1 + i, i, and the turned square with the corners 0, 1 + i, 2i, -1 + i',
                'The points 3 + 2i, -2 + 3i, 3 - 2i, and the two ends -2 - 3i and 2 + 3i',
                'Three boxes, one above the other, with the fractions, the numbers a + b√2 and the numbers u + v√3. Beside them one jar, two jars, four jars',
                'Four dots, 0, 1, w and w + 1. Arrows lead from 1 to w, to w + 1 and back to 1',
                'Six steps: two cards, one jar or two, times 1 + i, the mirror, the tower, finite fields']),
    'vi': dict(
        night='ca đêm', day='ca ngày', right='sang phải', up='lên trên', one=('cả mặt phẳng', 'chỉ một đường thẳng'), turn='nhân với i', mirror='soi gương', size='số chiều {}', products='các tích',
        road=[('Hai tấm thẻ', 'số 1 và số 2'), ('Một lọ hay hai', 'ai được dùng i?'), ('Nhân với 1 + i', 'một số hay bốn số'),
              ('Tấm gương', 'chỉ cho ca ngày'), ('Tòa tháp', 'lọ nhân với lọ'), ('Trường hữu hạn', '4 thì có, 6 thì không')],
        titles=['Cánh cửa có một cây đinh. Bên trái là một người ca ngày cầm thẻ số 2, bên phải là một người ca đêm cầm thẻ số 1. Ở giữa là cái giỏ đựng lọ 1 và lọ i, và ông Forsolk ngồi trên ghế đẩu',
                'Bên trái là một mặt số tròn có kim chỉ tới điểm sang phải 3, lên trên 2. Bên phải là hai mặt số, một chỉ 3, một chỉ 2',
                'Bên trái cả mặt phẳng được tô màu, 3 + 2i nằm trong đó. Bên phải chỉ đường nằm ngang được tô màu, 3 + 2i nằm phía trên',
                'Hình vuông nét đứt có các đỉnh 0, 1, 1 + i, i, và hình vuông đã quay có các đỉnh 0, 1 + i, 2i, -1 + i',
                'Các điểm 3 + 2i, -2 + 3i, 3 - 2i, và hai điểm cuối -2 - 3i và 2 + 3i',
                'Ba ô xếp chồng lên nhau: trường số hữu tỉ, các số a + b√2 và các số u + v√3. Bên cạnh là một lọ, hai lọ, bốn lọ',
                'Bốn chấm 0, 1, w và w + 1. Các mũi tên đi từ 1 đến w, đến w + 1 rồi trở về 1',
                'Sáu bước: hai tấm thẻ, một lọ hay hai, nhân với 1 + i, tấm gương, tòa tháp, trường hữu hạn']),
}


def jar(s, x, y, label, w=46, h=44, colour=SAND):
    """A jar whose foot is at y."""
    s.rect(x - w * .36, y - h - 9, w * .72, 10, '#8a6a45', INK, 1.5, 2)
    s.rect(x - w / 2, y - h, w, h, colour, INK, 1.8, 7)
    s.text(x, y - h / 2 + 7, label, size=18, bold=True)


def noon(t, num):
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#2f3040')
    s.path('M350 8L110 296H590Z', fill='#fdf6de', opacity=.9)
    s.rect(0, 296, 700, 34, '#4a4438')
    s.rect(278, 46, 144, 250, '#8a6a45', INK, 2, 3)
    s.dot(350, 86, GREY, 5)
    s.dot(408, 190, '#f2b632', 5)
    for x, who, look, card in ((190, DAY, 1, 2), (510, NIGHT, -1, 1)):
        s.add(person(who, x, 312, 1.1, look, 34))
        u = x + 78 * look
        s.rect(u - 20, 138, 40, 50, '#fff', INK, 1.8, 3)
        s.text(u, 174, card, size=30, bold=True)
    jar(s, 322, 290, '1', colour='#fdf6de')
    jar(s, 374, 290, 'i', colour='#f3dcc0')
    s.path('M288 284h120l-12 38h-96z', '#a9793f', INK, 2)
    for k in range(5):
        s.line(306 + 21 * k, 288, 310 + 19 * k, 318, '#6b4a2c', 1.5)
    s.rect(620, 286, 60, 7, '#6b4a2c', INK, 1.5, 2)
    for x in (626, 674):
        s.line(x, 293, x, 314, '#6b4a2c', 5)
    s.add(person(FORSOLK, 650, 308, .9, -1), cat(80, 314, .8, INK, 1))
    return s


def dials(t, num):
    s = Sheet(700, 330)
    s.rect(30, 46, 280, 240, '#fff', r=120)
    s.ring(170, 170, 124, colour=INK, width=2.5, dash='')
    for k in range(-4, 5):
        r = (124**2 - (28 * k) ** 2) ** .5
        s.line(170 + 28 * k, 170 - r, 170 + 28 * k, 170 + r, PALE, 1.2)
        s.line(170 - r, 170 + 28 * k, 170 + r, 170 + 28 * k, PALE, 1.2)
    s.line(46, 170, 294, 170, GREY, 1.5)
    s.line(170, 46, 170, 294, GREY, 1.5)
    s.arrow(170, 170, 170 + 28 * Z[0], 170 - 28 * Z[1], BLUE, 4)
    s.text(228, 98, '3 + 2i', BLUE, size=18, bold=True)
    s.text(170, 24, t['night'], bold=True)
    s.text(530, 24, t['day'], bold=True)
    for x, a, name in ((440, Z[0], t['right']), (620, Z[1], t['up'])):
        s.arc(x, 180, 70, -20, 200, INK, 2.5)
        for k in range(-4, 5):
            w = pi / 2 - k * pi / 7.2
            s.line(x + 60 * cos(w), 180 - 60 * sin(w), x + 70 * cos(w), 180 - 70 * sin(w), INK, 1.5)
            s.text(x + 46 * cos(w), 185 - 46 * sin(w), num(k), GREY, size=14)
        w = pi / 2 - a * pi / 7.2
        s.arrow(x, 180, x + 34 * cos(w), 180 - 34 * sin(w), BLUE, 4, head=9)
        s.text(x, 226, a, BLUE, size=22, bold=True)
        s.text(x, 256, name)
    return s


def reach(t, num):
    s = Sheet(700, 300)
    for x0, all_of_it, name in ((60, True, t['night']), (420, False, t['day'])):
        p = s.plane(x0 + 62, 190, 44, (-1, 4), (-1, 3), names=('', 'i'), numbers=False)
        if all_of_it:
            s.rect(x0 + 18, 58, 220, 176, ORANGE, opacity=.28)
        else:
            s.line(x0 + 10, 190, x0 + 250, 190, ORANGE, 7)
        s.text(x0 + 128, 20, name, bold=True)
        s.dot(*p(1, 0), ORANGE, 8)
        s.text(p(1, 0)[0], 214, '1', bold=True)
        s.dot(*p(*Z), BLUE, 8)
        s.text(p(*Z)[0] + 2, p(*Z)[1] - 14, '3 + 2i', BLUE, bold=True)
        s.text(x0 + 128, 272, t['one'][0 if all_of_it else 1])
    return s


def square(t, num):
    s = Sheet(700, 330)
    p = s.plane(350, 284, 110, (-2, 2), (0, 2), names=('', ''), numbers=False)
    unit = [(0, 0), (1, 0), (1, 1), (0, 1)]
    new = [times(FACTOR, v) for v in unit]
    s.poly([p(*v) for v in new], BLUE, BLUE, 2.5, .3)
    s.poly([p(*v) for v in new], stroke=BLUE, width=2.5)
    s.add('<g stroke-dasharray="7 5">')
    s.poly([p(*v) for v in unit], stroke=ORANGE, width=3)
    s.add('</g>')
    for v, name, dx, dy, at in ((new[1], '1 + i', 14, 4, 'start'), (new[2], '2i', 16, 2, 'start'), (new[3], '−1 + i', -14, 4, 'end')):
        s.dot(*p(*v), BLUE, 7)
        s.text(p(*v)[0] + dx, p(*v)[1] + dy, name, BLUE, at=at, size=18, bold=True)
    s.dot(*p(0, 1), ORANGE, 7)
    s.text(p(0, 1)[0] - 14, p(0, 1)[1] + 6, 'i', ORANGE, at='end', size=18, bold=True)
    s.dot(*p(1, 0), ORANGE, 7)
    s.text(p(1, 0)[0], p(1, 0)[1] + 26, '1', ORANGE, size=18, bold=True)
    s.text(p(0, 0)[0], p(0, 0)[1] + 26, '0', size=18, bold=True)
    return s


def between(s, a, b, colour, gap=13):
    """An arrow from near a to near b."""
    d = hypot(b[0] - a[0], b[1] - a[1])
    u, v = (b[0] - a[0]) / d * gap, (b[1] - a[1]) / d * gap
    s.arrow(a[0] + u, a[1] + v, b[0] - u, b[1] - v, colour, 2.5)


def ways(t, num):
    s = Sheet(700, 360)
    p = s.plane(330, 178, 46, (-4, 4), (-3, 3), names=('', ''), numbers=False)
    i = (0, 1)
    first, second = times(i, Z), mirror(Z)
    for a, b, colour in ((Z, first, BLUE), (first, mirror(first), BLUE), (Z, second, ORANGE), (second, times(i, second), ORANGE)):
        between(s, p(*a), p(*b), colour)
    for v, name, colour, dx, dy, at in ((Z, 'z = 3 + 2i', INK, 14, 0, 'start'), (first, 'iz = −2 + 3i', BLUE, -14, 4, 'end'), (mirror(first), '−2 − 3i', BLUE, -14, 6, 'end'),
                                        (second, '3 − 2i', ORANGE, 14, 10, 'start'), (times(i, second), '2 + 3i', ORANGE, 14, -2, 'start')):
        s.dot(*p(*v), colour, 8)
        s.text(p(*v)[0] + dx, p(*v)[1] + dy, name, colour, at=at, size=17, bold=True)
    s.text(p(-2, 0)[0] - 10, p(0, -.6)[1], t['mirror'], BLUE, at='end', size=15)
    s.text(p(-.95, 0)[0], p(0, 3)[1] - 8, t['turn'], BLUE, size=15)
    s.text(p(3, 0)[0] + 10, p(0, -.6)[1], t['mirror'], ORANGE, at='start', size=15)
    s.text(p(2.6, 0)[0], p(0, -1)[1] + 5, t['turn'], ORANGE, at='end', size=15)
    return s


def tower(t, num):
    s = Sheet(700, 330)
    floors = (('ℚ', ('1',)), ('ℚ(√2)', ('1', '√2')), ('ℚ(√2, √3)', ('1', '√2', '√3', '√6')))
    for k, (name, jars) in enumerate(floors):
        y = 246 - 112 * k
        s.rect(40, y, 190, 62, SAND, INK, 2, 8)
        s.text(135, y + 38, name, size=20, bold=True)
        for n, label in enumerate(jars):
            jar(s, 410 + 72 * n, y + 62, label, 56, 46, '#f3dcc0' if n >= len(jars) / 2 and k else '#fff')
        s.text(366, y + 38, t['size'].format(len(jars)), at='end')
        if k:
            s.arrow(135, y + 110, 135, y + 66, BLUE, 3)
            s.text(152, y + 94, '· 2', BLUE, at='start', size=18, bold=True)
    return s


def members(t, num):
    s = Sheet(700, 290)
    place = {(1, 0): (230, 232), (0, 1): (350, 44), (1, 1): (470, 232), (0, 0): (350, 170)}
    w = (0, 1)
    for v, at in place.items():
        if any(v):
            between(s, at, place[four(w, v)], BLUE, 44)
        s.ring(*at, 38, colour=INK, width=2, dash='')
        s.add(f'<circle cx="{at[0]}" cy="{at[1]}" r="37" fill="{SAND if any(v) else "#fff"}"/>')
        s.text(at[0], at[1] + 7, FOUR[v], size=20, bold=True)
    for x, y, at in ((268, 130, 'end'), (432, 130, 'start'), (350, 262, 'middle')):
        s.text(x, y, '· w', BLUE, at=at, size=18, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((noon, dials, reach, square, ways, tower, members, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
