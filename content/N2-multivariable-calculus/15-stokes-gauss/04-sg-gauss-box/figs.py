"""The seven pictures of N2 15.4. The flows come from sums.py."""
from math import cos, hypot, pi, radians, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import CUBES, NORTH, SIX, SOUTH, slant

TEXT = {
    'en': dict(
        east='east', north='north', up='up', out='speed 8', south='south half', northern='north half', alice='Alice', oliver='Oliver', wall='the wall between them', height='height', metres='metres to the north',
        cut='the stick, cut 20 times', speed='speed northwards', sum='growth on the way: 8', skin='skin', part='part along n',
        lid='lid', bottom='bottom', mantle='round wall', inside='inside: ', zero='0',
        road=[('Six walls', '48 go out'), ('The wall between', '+3 and −3'), ('Smaller cubes', 'divergence times volume'),
              ('One stick', 'end minus beginning'), ('Slanting skin', 'larger, but less along n'), ('The cat in the box', 'a hole inside?')],
        titles=['A box, one metre by two by three, with arrows at the east wall, the north wall and the top, and the numbers 6, 24 and 18',
                'The south half with 15 and the north half with 33, drawn apart. At the wall between them stand +3 and −3',
                'Six squares as the view from the east, with the numbers 3, 5, 7 in the south and 9, 11, 13 in the north',
                'A stick from south to north with bars for the speed y³, which grows from 0 to 8 in orange steps',
                'The same stick ends at a straight skin and at two slanting skins with the angles 60 and 75 degrees',
                'The lid of the pipe with 36π, the bottom with 0 and the round wall with 72π, and beside them the pipe with 108π',
                'Six boxes: six walls, the wall between, smaller cubes, one stick, slanting skin, the cat in the box']),
    'vi': dict(
        east='đông', north='bắc', up='lên cao', out='tốc độ 8', south='nửa nam', northern='nửa bắc', alice='Alice', oliver='Oliver', wall='vách ngăn giữa hai nửa', height='độ cao', metres='số mét về phía bắc',
        cut='chiếc que, cắt thành 20 khúc', speed='tốc độ về phía bắc', sum='phần tăng dọc đường: 8', skin='vỏ', part='phần theo n',
        lid='nắp', bottom='đáy', mantle='mặt tròn xung quanh', inside='bên trong: ', zero='0',
        road=[('Sáu mặt hộp', '48 chảy ra'), ('Vách ngăn', '+3 và −3'), ('Hình nhỏ dần', 'độ phân kỳ nhân thể tích'),
              ('Một chiếc que', 'cuối trừ đầu'), ('Vỏ nghiêng', 'lớn hơn, phần theo n ít hơn'), ('Mèo trong hộp', 'lỗ ở bên trong?')],
        titles=['Cái hộp dài một mét, hai mét, cao ba mét, có mũi tên ở mặt đông, mặt bắc và nắp, với các số 6, 24 và 18',
                'Nửa nam với số 15 và nửa bắc với số 33, vẽ tách ra. Ở vách ngăn giữa hai nửa có +3 và −3',
                'Sáu ô vuông nhìn từ phía đông, với các số 3, 5, 7 ở phía nam và 9, 11, 13 ở phía bắc',
                'Một chiếc que từ nam lên bắc với các cột chỉ tốc độ y³, tăng từ 0 tới 8 theo các bậc màu cam',
                'Cùng một chiếc que kết thúc ở một lớp vỏ thẳng và hai lớp vỏ nghiêng với góc 60 và 75 độ',
                'Nắp ống với 36π, đáy với 0 và mặt tròn xung quanh với 72π, bên cạnh là cái ống với 108π',
                'Sáu ô: sáu mặt hộp, vách ngăn, hình nhỏ dần, một chiếc que, vỏ nghiêng, mèo trong hộp']),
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


def box(s, q, lo, hi, fill=True):
    """Seen from the east, a little from the north: the walls east, north and top are in front."""
    (a, b, c), (d, e, f) = lo, hi
    for u, v in (((a, b, c), (d, b, c)), ((a, b, c), (a, e, c)), ((a, b, c), (a, b, f))):
        s.line(*q(*u), *q(*v), GREY, 1.3, '4 4')
    for wall in ([(d, b, c), (d, e, c), (d, e, f), (d, b, f)], [(a, e, c), (d, e, c), (d, e, f), (a, e, f)], [(a, b, f), (d, b, f), (d, e, f), (a, e, f)]):
        s.poly([q(*p) for p in wall], BLUE if fill else None, INK, 2, .1 if fill else 1)


def compass(s, q, t, at, size=.55):
    o = q(*at)
    for axis, name in enumerate((t['east'], t['north'], t['up'])):
        p = q(*(c + size * (i == axis) for i, c in enumerate(at)))
        s.arrow(*o, *p, GREY, 2, head=9)
        k = 15 / hypot(p[0] - o[0], p[1] - o[1])
        x, y = p[0] + k * (p[0] - o[0]), p[1] + k * (p[1] - o[1])
        s.text(x, y + 5, name, at='middle' if axis == 2 else ('end' if x < o[0] else 'start'), size=14)


def six(t, num):
    s = Sheet(700, 430)
    q = Space(300, 352, 88, az=118, el=20)
    box(s, q, (0, 0, 0), (1, 2, 3))
    for at, way_, value in (((1, 1, 1.5), (1, 0, 0), SIX[0]), ((.5, 2, 1.5), (0, 1, 0), SIX[2]), ((.5, 1, 3), (0, 0, 1), SIX[4])):
        u, v = q(*at), q(*(a + b * (1.15 if way_[0] else .75) for a, b in zip(at, way_, strict=True)))
        s.dot(*u, ORANGE, 4), s.arrow(*u, *v, ORANGE, 5, head=15)
        side = 1 if v[0] > u[0] + 20 else (-1 if v[0] < u[0] - 20 else 0)
        s.text(v[0] + (side * 12 or 16), v[1] + 7, num(value), at='start' if side >= 0 else 'end', bold=True, size=20)
    compass(s, q, t, (1.2, -1.5, 0), .7)
    for (x, y), word, at in ((q(1, 0, 1.5), '3 m', 'end'), (q(1, 1, 0), '2 m', 'middle'), (q(.5, 2, 0), '1 m', 'start')):
        s.text(x - (10 if at == 'end' else -8 if at == 'start' else 0), y + (22 if at != 'end' else 5), word, at=at, size=15)
    return s


def halves(t, num):
    s = Sheet(700, 400)
    for x0, lo, hi, total, word in ((120, (0, 0, 0), (1, 1, 3), sum(SOUTH), t['south'] + ', ' + t['alice']), (455, (0, 1, 0), (1, 2, 3), sum(NORTH), t['northern'] + ', ' + t['oliver'])):
        q = Space(0, 0, 88, az=118, el=20)
        u, v = q(0, lo[1], 0)
        q = Space(x0 - u, 318 - v, 88, az=118, el=20)
        box(s, q, lo, hi)
        x, y = q(1, (lo[1] + hi[1]) / 2, .6)
        s.text(x, y + 9, num(total), bold=True, size=26), s.text(x0 + 10, 392, word, size=15)
        a, b = (q(.5, 1, 1.7), q(.5, 1.9, 1.7)) if lo[1] == 0 else (q(.5, .02, 1.7), q(.5, 1, 1.7))
        s.arrow(*a, *b, ORANGE, 5, head=15), s.dot(*(a if lo[1] == 0 else b), ORANGE, 4 if lo[1] == 0 else 0)
        s.text((a[0] + b[0]) / 2 + (18 if lo[1] == 0 else -14), (a[1] + b[1]) / 2 - 16, num(SOUTH[2] if lo[1] == 0 else NORTH[3], 0, True), bold=True, size=20)
        wall = q(.5, 1, 2.55)
        s.line(*wall, 318 + (-34 if lo[1] == 0 else 34), 42, GREY, 1.3)
    s.text(318, 32, t['wall'], size=15)
    return s


def cubes(t, num):
    s = Sheet(700, 350)
    w, x0, y0 = 92, 260, 296
    for j in range(2):
        for k in range(3):
            s.rect(x0 + j * w, y0 - (k + 1) * w, w, w, SAND, GREY, 1.5)
            s.text(x0 + (j + .5) * w, y0 - (k + .5) * w + 8, num(CUBES[j][k]), bold=True, size=22)
    s.size = 15
    for k in range(4):
        s.text(x0 - 12, y0 - k * w + 5, num(k), at='end')
    for j in range(3):
        s.text(x0 + j * w, y0 + 20, num(j))
    s.text(x0 - 40, 34, t['height'], at='end'), s.text(x0 + w, y0 + 44, t['metres'])
    s.line(x0 + w, y0 - 3 * w - 6, x0 + w, y0, ORANGE, 4)
    return s


def stick(t, num):
    s = Sheet(700, 370)
    x0, y0, u, v = 100, 300, 270, 31
    for k in range(0, 9, 2):
        s.line(x0 - 5, y0 - k * v, x0 + 2 * u, y0 - k * v, PALE, 1.2), s.text(x0 - 12, y0 - k * v + 5, num(k), at='end', size=15)
    for k in range(20):
        low, top = (k / 10)**3, ((k + 1) / 10)**3
        s.rect(x0 + k * u / 10 + 2, y0 - v * low, u / 10 - 4, v * low, BLUE, None, opacity=.4)
        s.rect(x0 + k * u / 10 + 2, y0 - v * top, u / 10 - 4, v * (top - low), ORANGE, None, opacity=.75)
    s.curve([(x0 + u * k / 30, y0 - v * (k / 30)**3) for k in range(61)], BLUE, 3)
    s.rect(x0, y0 + 2, 2 * u, 14, SAND, INK, 1.5)
    for k in range(1, 20):
        s.line(x0 + k * u / 10, y0 + 2, x0 + k * u / 10, y0 + 16, GREY, 1)
    for k in range(3):
        s.text(x0 + k * u, y0 + 36, num(k), size=15)
    s.text(x0 + u, y0 + 60, t['metres'], size=15)
    s.text(x0 - 40, 26, t['speed'], at='start', size=15)
    x = x0 + 2 * u + 14
    s.line(x, y0, x, y0 - 8 * v, ORANGE, 4), s.poly([(x, y0 - 8 * v - 4), (x - 7, y0 - 8 * v + 12), (x + 7, y0 - 8 * v + 12)], ORANGE)
    s.text(x0 + 2 * u - 110, 90, t['sum'], at='end', bold=True)
    s.line(x0 + 2 * u - 104, 86, x - 6, 100, GREY, 1.3)
    return s


def skins(t, num):
    s = Sheet(700, 330)
    for i, a in enumerate((0, 60, 75)):
        x0, y0, w = 110 + 235 * i, 190, 26
        c, d = cos(radians(a)), sin(radians(a))
        rise = lambda x, c=c, d=d: x * d / c  # noqa: E731   the skin is square to n = (-sin, cos)
        s.poly([(x0 - w / 2, 290), (x0 + w / 2, 290), (x0 + w / 2, y0 - rise(w / 2)), (x0 - w / 2, y0 + rise(w / 2))], BLUE, None, opacity=.25)
        s.line(x0 - w / 2, 290, x0 - w / 2, y0 + rise(w / 2), BLUE, 2), s.line(x0 + w / 2, 290, x0 + w / 2, y0 - rise(w / 2), BLUE, 2)
        m = 78 if a == 0 else (112 if a == 60 else 108)
        s.line(x0 - m * c, y0 + m * d, x0 + m * c, y0 - m * d, GREY, 2)
        k = w / 2 / c
        s.line(x0 - k * c, y0 + k * d, x0 + k * c, y0 - k * d, ORANGE, 6)
        L = 92
        s.arrow(x0, y0, x0, y0 - L, BLUE, 3.5, head=12)
        if a:
            s.arrow(x0, y0, x0 - L * d, y0 - L * c, INK, 2, head=10)
            s.arrow(x0, y0, x0 - L * c * d, y0 - L * c * c, ORANGE, 4.5, head=11 if a == 60 else 9)
            s.line(x0, y0 - L, x0 - L * c * d, y0 - L * c * c, GREY, 1.3, '4 4')
            s.text(x0 - L * d - 12, y0 - L * c - 4, 'n', bold=True)
        else:
            s.text(x0 + 14, y0 - L + 8, 'n', bold=True, at='start')
        s.text(x0, 26, num(a) + '°', bold=True)
        s.text(x0, 312, t['skin'] + ' ' + num(slant(a)[0], 2 if a == 75 else 0) + ', ' + t['part'] + ' ' + num(slant(a)[1], (0, 1, 2)[i]), size=15)
    return s


def pipe(t, num):
    s = Sheet(700, 350)
    x, a, b, top, low = 130, 70, 17, 90, 270
    s.path(f'M{x - a} {top}L{x - a} {low}A{a} {b} 0 0 0 {x + a} {low}L{x + a} {top}', BLUE, INK, 2, .1)
    s.poly([(x + a * cos(c), top + b * sin(c)) for c in CIRCLE], '#dbe6f4', INK, 2)
    s.text(x, 190, '108π', bold=True, size=24), s.text(x, 330, t['inside'] + '72π + 36π', size=15)
    s.text(250, 190, '=', size=28)
    y = 100
    s.poly([(345 + 62 * cos(c), y - 15 + 62 * sin(c) * .55) for c in CIRCLE], BLUE, INK, 2, .1)
    s.text(345, y - 9, '36π', bold=True, size=20), s.text(345, y + 46, t['lid'], size=15)
    s.poly([(345 + 62 * cos(c), 240 + 62 * sin(c) * .55) for c in CIRCLE], BLUE, INK, 2, .1)
    s.text(345, 246, '0', bold=True, size=20), s.text(345, 301, t['bottom'], size=15)
    s.rect(440, 104, 226, 122, '#e9f0fa', INK, 2)
    s.text(553, 172, '72π', bold=True, size=22), s.text(553, 252, t['mantle'], size=15)
    s.text(423, 172, '+', size=22), s.text(345, 172, '+', size=22)
    s.text(553, 92, '4π', size=14), s.text(674, 172, '3', size=14, at='start')
    return s


def draw(lang, t, num):
    for i, make in enumerate((six, halves, cubes, stick, skins, pipe)):
        make(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])
    s = Sheet(700, 214)
    s.road(t['road'])
    s.save('07', lang, t['titles'][6])


both(draw, TEXT)
