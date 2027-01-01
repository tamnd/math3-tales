"""The pictures of A2 2.5: the endless store, three keys, missing directions, the chain, two curves, x as a quarter turn."""
from math import cos, radians, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Plane, Sheet, both
from sums import CUBE, KEYS, TWIN, I, at, divide, readings

WOOD, IRON = '#e2c79f', '#c9c4ba'
TEXT = {
    'en': dict(store='the store V', locks=('p(1) = 0', 'p(2) = 0', 'p(3) = 0'), keys=('first key', 'second key', 'third key'),
               subs=('plane', 'line', 'point 0'), codim='codimension', dim='dimension', all='all of V', lock='lock', less='takes away 1',
               passed=('first lock passed', 'two locks passed', 'three locks passed'), times='times x', square='2x, from (1 + x)²',
               road=[('Shelves', 'endless less endless'), ('Three locks', 'codimension 3'), ('Independent', 'lock 4 turns by itself'),
                     ('One by one', '1 + 1 + 1 = 3'), ('Remainder', 'a name for the coset'), ('x² and −1', 'one shadow')],
               titles=['A long row of shelves with the recipes 1, x, x², x³ and so on, and a door with three locks',
                       'Three curves of degree 2. Each has the value 1 at one of the places 1, 2, 3 and the value 0 at the two others',
                       'A plane, a line and the point 0 in space, with one, two and three missing directions',
                       'Four boxes, one inside the other: V, then what passes one lock, two locks, three locks',
                       'The curves of x³ and 6x² − 11x + 6 with common points at 1, 2 and 3',
                       'The plane of the remainders a + bx with the points 1, x, −1 and −x, and the points 1 + x and 2x',
                       'Six steps from the shelves to a number with the square −1']),
    'vi': dict(store='gian kho V', locks=('p(1) = 0', 'p(2) = 0', 'p(3) = 0'), keys=('chìa thứ nhất', 'chìa thứ hai', 'chìa thứ ba'),
               subs=('mặt phẳng', 'đường thẳng', 'điểm 0'), codim='đối chiều', dim='số chiều', all='cả V', lock='ổ khóa', less='lấy mất 1',
               passed=('qua ổ thứ nhất', 'qua hai ổ', 'qua cả ba ổ'), times='nhân x', square='2x, từ (1 + x)²',
               road=[('Dãy kệ', 'vô tận trừ vô tận'), ('Ba ổ khóa', 'đối chiều 3'), ('Độc lập', 'ổ thứ tư tự quay'),
                     ('Từng ổ một', '1 + 1 + 1 = 3'), ('Phần dư', 'tên của lớp kề'), ('x² và −1', 'chung một bóng')],
               titles=['Một dãy kệ dài với các công thức 1, x, x², x³ và cứ thế, cùng một cánh cửa có ba ổ khóa',
                       'Ba đường cong bậc 2. Mỗi đường có giá trị 1 tại một trong ba chỗ 1, 2, 3 và giá trị 0 tại hai chỗ kia',
                       'Một mặt phẳng, một đường thẳng và điểm 0 trong không gian, với một, hai và ba hướng còn thiếu',
                       'Bốn hộp lồng nhau: V, rồi phần qua được một ổ khóa, hai ổ khóa, ba ổ khóa',
                       'Đường cong của x³ và của 6x² − 11x + 6 với các điểm chung tại 1, 2 và 3',
                       'Mặt phẳng các phần dư a + bx với các điểm 1, x, −1 và −x, cùng các điểm 1 + x và 2x',
                       'Sáu bước từ dãy kệ đến một số có bình phương bằng −1']),
}


def curve(s, p, poly, a, b, colour, width=3):
    s.curve([p(a + (b - a) * k / 60, float(at(poly, a + (b - a) * k / 60))) for k in range(61)], colour, width)


def store(t, num):
    s = Sheet(700, 330)
    s.rect(20, 40, 190, 260, WOOD, INK, 2.4, r=4)
    for k, word in enumerate(t['locks']):
        y = 88 + 78 * k
        s.rect(34, y - 24, 162, 50, IRON, INK, 1.6, r=8)
        s.dot(58, y - 4, INK, 6)
        s.poly([(55, y - 2), (61, y - 2), (64, y + 13), (52, y + 13)], INK)
        s.text(134, y + 7, word, size=17, bold=True)
    s.text(460, 28, t['store'], size=17, bold=True)
    x, w, h = 236, 88, 190
    for name in ('1', 'x', 'x²', 'x³', 'x⁴', 'x⁵', 'x⁶', 'x⁷', 'x⁸', 'x⁹'):
        s.rect(x, 170 - h / 2, w, h, SAND, INK, 1.6)
        s.line(x, 170 - h * .1, x + w, 170 - h * .1, INK, 1.4)
        if w > 26:
            s.text(x + w / 2, 170 - h * .24, name, size=max(14, w * .28), bold=True)
        x, w, h = x + w + 4, w * .8, h * .8
    s.dot(x + 8, 170, INK, 2.5)
    s.dot(x + 18, 170, INK, 2)
    s.dot(x + 27, 170, INK, 1.5)
    s.add(person('oliver', 560, 322, .8, -1))
    return s


def keys(t, num):
    s = Sheet(700, 290)
    for k, (key, word) in enumerate(zip(KEYS, t['keys'], strict=True)):
        p = Plane(12 + 232 * k, 180, 54, 64)
        s.line(*p(.3, 0), *p(3.8, 0), GREY, 1.6)
        for y in (1, 2):
            s.line(*p(.3, y), *p(3.8, y), PALE, 1.2)
        lo, hi = (.65, 3.55)
        while float(at(key, lo)) > 2.1 or float(at(key, lo)) < -.8:
            lo += .01
        while float(at(key, hi)) > 2.1 or float(at(key, hi)) < -.8:
            hi -= .01
        curve(s, p, key, lo, hi, BLUE)
        for x, y in zip((1, 2, 3), readings(key), strict=True):
            s.dot(*p(x, int(y)), ORANGE if y else INK, 7)
            s.text(p(x, 0)[0], 258, x, size=16)
            dx = 10 * (2 - x) if k == 1 else 0
            s.text(p(x, int(y))[0] + dx, p(x, int(y))[1] + (-14 if y else 25), int(y), size=16, bold=True)
        s.text(p(2, 0)[0], 24, word, size=17, bold=True)
    return s


def subs(t, num):
    s = Sheet(700, 330)
    for k, word in enumerate(t['subs']):
        ox, oy, u = 118 + 232 * k, 180, 34

        def q(x, y, z, ox=ox, oy=oy, u=u):
            return ox + u * (x + .45 * y), oy - u * (z + .4 * y)

        ends = ((2.4, 0, 0), (0, 2.8, 0), (0, 0, 2.6))
        for a, b, c in ends:
            s.line(*q(-a, -b, -c), *q(a, b, c), '#c9c9c9', 1.4)
        if k == 0:
            s.poly([q(-2, -2, 0), q(2, -2, 0), q(2, 2, 0), q(-2, 2, 0)], '#bcd3ea', BLUE, 2, .85)
        if k == 1:
            s.line(*q(-2.4, 0, 0), *q(2.4, 0, 0), BLUE, 5)
        for e in ends[2 - k:]:
            f = tuple(c * .72 for c in e)
            s.arrow(*q(0, 0, 0), *q(*f), ORANGE, 4)
        s.dot(*q(0, 0, 0), BLUE if k == 2 else INK, 8 if k == 2 else 5)
        s.text(ox, 28, word, size=18, bold=True)
        s.text(ox, 292, f"{t['dim']} {2 - k}", size=16)
        s.text(ox, 316, f"{t['codim']} {k + 1}", size=16, bold=True)
    return s


def chain(t, num):
    s = Sheet(700, 370)
    fills, names = ('#f5f1e8', '#e8eff8', '#cfdff1', '#b1cbe6'), ('V', 'W\u2081', 'W\u2082', 'W\u2083 = W')
    words = (t['all'], *t['passed'])
    for k in range(4):
        x, y = 20 + 34 * k, 16 + 76 * k
        s.rect(x, y, 660 - 68 * k, 342 - 80 * k - (4 * k if k else 0), fills[k], INK, 1.8, r=8)
        s.text(x + 18, y + 46, names[k], at='start', size=20, bold=True)
        s.text(x + 132, y + 46, words[k], at='start', size=16)
        if k < 3:
            s.text(x + 640 - 68 * k, y + 46, f"{t['lock']} {k + 1}: {t['less']}", ORANGE, 'end', 16, bold=True)
    return s


def curves(t, num):
    s, p = Sheet(700, 470), Plane(110, 410, 108, 5.8)
    for y in range(0, 61, 10):
        s.line(*p(0, y), *p(4.1, y), PALE, 1)
        s.text(p(0, y)[0] - 12, p(0, y)[1] + 5, y, at='end', size=15)
    for x in range(5):
        s.text(p(x, 0)[0], p(0, 0)[1] + 32, x, size=16)
    s.line(*p(0, 0), *p(4.1, 0), GREY, 1.6)
    curve(s, p, CUBE, 0, 4, BLUE, 3)
    curve(s, p, TWIN, 0, 4, ORANGE, 3)
    for x, y, dx, dy, side in ((1, 1, 0, -16, 'middle'), (2, 8, -14, -8, 'end'), (3, 27, -14, -8, 'end')):
        assert at(CUBE, x) == at(TWIN, x) == y
        s.dot(*p(x, y), INK, 7)
        s.text(p(x, y)[0] + dx, p(x, y)[1] + dy, y, at=side, size=17, bold=True)
    s.text(p(4, 64)[0] + 12, p(0, 64)[1] + 2, 'x³', BLUE, 'start', 18, bold=True)
    s.text(p(4, 58)[0] + 12, p(0, 58)[1] + 10, '6x² − 11x + 6', ORANGE, 'start', 17, bold=True)
    return s


def turn(t, num):
    s, p = Sheet(700, 430), Plane(300, 250, 88)
    for k in range(-2, 3):
        s.line(*p(k, -1.6), *p(k, 2.3), PALE, 1)
        s.line(*p(-2.2, k), *p(2.2, k), PALE, 1) if k > -2 else None
    s.arrow(*p(-2.2, 0), *p(2.4, 0), GREY, 1.6)
    s.arrow(*p(0, -1.6), *p(0, 2.55), GREY, 1.6)
    s.text(p(2.4, 0)[0] + 10, p(0, 0)[1] + 6, 'a', at='start', size=17, italic=True)
    s.text(p(0, 0)[0], p(0, 2.55)[1] - 10, 'b', size=17, italic=True)
    spots, words = [(divide([0] * n + [1], I)[1] + [0])[:2] for n in range(4)], ('1', 'x', '\u22121', '\u2212x')
    for k, start in enumerate((8, 98, 188, 278)):
        s.arc(*p(0, 0), 88, start, start + 66, BLUE, 2.6)
        a, b = radians(start + 66), radians(start + 76)
        s.arrow(300 + 88 * cos(a), 250 - 88 * sin(a), 300 + 88 * cos(b), 250 - 88 * sin(b), BLUE, 2.6)
        (x, y), (dx, dy) = spots[k], ((22, -14), (24, -10), (-24, -14), (28, 22))[k]
        s.dot(*p(x, y), INK, 8)
        s.text(p(x, y)[0] + dx, p(x, y)[1] + dy, words[k], size=19, bold=True)
    s.text(p(-1, 1)[0] - 4, p(-1, 1)[1] + 6, t['times'], BLUE, 'end', 16, bold=True)
    for (x, y), word in (((1, 1), '1 + x'), ((0, 2), t['square'])):
        s.dot(*p(x, y), ORANGE, 8)
        s.text(p(x, y)[0] + 16, p(x, y)[1] - 10, word, at='start', size=18, bold=True)
    s.add(person('alice', 620, 400, .85, -1))
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((store, keys, subs, chain, curves, turn, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
