"""The pictures of tale 10.4: the long room, cuts to the north and to the east, the squeeze, the blue room and the corner without a bound."""
import sys
from math import cos, exp, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both

sys.path.insert(0, '..')
from snow import Map, Room
from sums import area_east, area_north, column, snow

TEXT = {
    'en': dict(
        east='to the east, x', north='to the north, y', map='The floor from above', alice='Alice', oliver='Oliver', paper='the cuts on paper', area='area of the cut, A(x)', areab='area of the cut, B(y)',
        below='boxes below', above='boxes above', total='area 2.8', at='x = {}', aty='y = {}', square='{} m²', f='height, dm', snow='snow', pit='pit',
        road=[('A cut', 'x stays, y runs'), ('Its area A(x)', 'an ordinary integral'), ('Add the cuts', 'the iterated integral'), ('Rows or columns', 'the same total'),
              ('Fubini', 'both orders agree'), ('No bound', 'the order can matter')],
        titles=['The long room and two ways to cut', 'Three cuts to the north', 'The volume as the area under A(x)', 'Three cuts to the east', 'The areas of the cuts between two sums',
                'Cuts of one shape through the blue room', 'A heap and a pit at one corner', 'The road of the tale']),
    'vi': dict(
        east='về đông, x', north='về bắc, y', map='Sàn phòng nhìn từ trên', alice='Alice', oliver='Oliver', paper='các mặt cắt trên giấy', area='diện tích mặt cắt, A(x)', areab='diện tích mặt cắt, B(y)',
        below='các hộp dưới', above='các hộp trên', total='diện tích 2,8', at='x = {}', aty='y = {}', square='{} m²', f='chiều cao, dm', snow='tuyết', pit='hố',
        road=[('Một mặt cắt', 'x đứng yên, y chạy'), ('Diện tích A(x)', 'tích phân bình thường'), ('Cộng các lát', 'tích phân lặp'), ('Cộng hàng hay cột', 'cùng một tổng'),
              ('Định lý Fubini', 'hai thứ tự, một số'), ('Không bị chặn', 'phải coi chừng thứ tự')],
        titles=['Căn phòng dài và hai cách cắt', 'Ba mặt cắt theo hướng bắc', 'Thể tích là diện tích dưới A(x)', 'Ba mặt cắt theo hướng đông', 'Diện tích các mặt cắt nằm giữa hai tổng',
                'Các mặt cắt cùng một dáng của căn phòng xanh', 'Một đống tuyết và một cái hố ở cùng một góc', 'Con đường của truyện']),
}


def h(x, y):
    return 1.2 + .4 * x - .6 * y * y


def north(r, x, n=24):
    return [(x, 0, 0), *((x, k / n, h(x, k / n)) for k in range(n + 1)), (x, 1, 0)]


def east(y):
    return [(0, y, 0), (0, y, h(0, y)), (2, y, h(2, y)), (2, y, 0)]


def long_room(t, num):
    s = Sheet(700, 325)
    r = Room(s, 25, 185, 115)
    r.floor(2, 1)
    r.snow(h, 2, 1, 20, m=14)
    s.curve([r(1, k / 20, h(1, k / 20)) for k in range(21)], BLUE, 4)
    s.line(*r(1, 0), *r(1, 0, h(1, 0)), BLUE, 4)
    s.line(*r(0, .5, h(0, .5)), *r(2, .5, h(2, .5)), ORANGE, 4)
    s.line(*r(2, .5), *r(2, .5, h(2, .5)), ORANGE, 4)
    r.names(2, 1, t['east'], t['north'])
    m = Map(s, 440, 235, 115)
    s.text(555, 70, t['map'], bold=True)
    m.field(0, 0, 2, 1, PALE, 1, INK)
    s.line(*m(1, 0), *m(1, 1), BLUE, 4)
    s.line(*m(0, .5), *m(2, .5), ORANGE, 4)
    s.text(m(1, 0)[0] + 8, m(0, .18)[1], t['alice'], BLUE, at='start', bold=True)
    s.text(m(1.5, 0)[0], m(0, .5)[1] - 9, t['oliver'], ORANGE, bold=True)
    m.marks((0, 1, 2), (.5, 1), num)
    s.text(555, 278, t['east'], size=15)
    s.text(440, 105, t['north'], at='start', size=15)
    return s


def cuts(t, num):
    s = Sheet(700, 400)
    r = Room(s, 62, 200, 106)
    r.floor(2, 1, fill=PALE)
    for x in (0, 1, 2):
        r.slice(north(r, x), BLUE, .45)
        p = r(x, 0)
        s.text(p[0] - 6, p[1] + 20, t['at'].format(x), at='end', size=15)
    r.names(2, 1, '', t['north'])
    s.text(540, 24, t['paper'], bold=True)
    y0, u = 34, 62
    for x in (0, 1, 2):
        y0 += u * h(x, 0) + 16
        pts = [(490 + u * i / 24, y0 - u * h(x, i / 24)) for i in range(25)]
        s.poly([(490, y0), *pts, (490 + u, y0)], BLUE, INK, 1.6, .3)
        s.text(478, y0 - u / 2, t['at'].format(x), at='end', size=15)
        s.text(490 + u + 14, y0 - u / 2, t['square'].format(num(float(area_north(x)))), at='start', bold=True)
    return s


def graph(s, x0, y0, u, v, across, up, top, num, marks=True):
    """Axes for a curve: across and up are the numbers on them. Returns the map of the axes."""
    def at(x, y): return float(x0 + u * x), float(y0 - v * y)
    s.arrow(*at(0, 0), at(across[-1], 0)[0] + 36, y0, INK, 1.7)
    s.arrow(*at(0, 0), x0, at(0, top)[1], INK, 1.7)
    for x in across if marks else ():
        s.line(at(x, 0)[0], y0, at(x, 0)[0], y0 + 5, INK, 1.2)
        s.text(at(x, 0)[0], y0 + 21, num(x), GREY, size=14)
    for y in up:
        s.line(x0 - 5, at(0, y)[1], x0, at(0, y)[1], INK, 1.2)
        s.text(x0 - 10, at(0, y)[1] + 5, num(y), GREY, at='end', size=14)
    return at


def line(t, num):
    s = Sheet(700, 340)
    at = graph(s, 150, 285, 190, 115, (0, .5, 1, 1.5, 2), (1, 1.4, 1.8), 2.15, num)
    s.poly([at(0, 0), at(0, 1), at(2, 1.8), at(2, 0)], BLUE, None, 0, .22)
    s.poly([at(1, 0), at(1, 1.4), at(1.1, 1.44), at(1.1, 0)], ORANGE, INK, 1.4, .8)
    s.line(*at(0, 1), *at(2, 1.8), BLUE, 3)
    s.line(*at(0, 1.4), *at(1, 1.4), GREY, 1, '4 4')
    s.line(*at(2, 0), *at(2, 1.8), INK, 1.3)
    s.text(at(1.5, 0)[0], at(0, .7)[1], t['total'], bold=True)
    s.text(162, 46, t['area'], at='start', size=15)
    s.text(150 + 190 * 2 + 46, 290, 'x', italic=True, at='start')
    return s


def cuts_east(t, num):
    s = Sheet(700, 360)
    r = Room(s, 15, 190, 105)
    r.floor(2, 1, fill=PALE)
    for y in (1, .5, 0):
        r.slice(east(y), ORANGE, .5)
        p = r(2, y)
        s.text(p[0] + 8, p[1] + 16, t['aty'].format(num(y)), at='start', size=15)
    p = r(1, 0)
    s.text(p[0] - 14, p[1] + 26, t['east'], at='end', size=15)
    at = graph(s, 430, 300, 212, 68, (0, .5, 1), (2, 2.9, 3.2), 3.75, num)
    curve = [at(k / 30, area_east(k / 30)) for k in range(31)]
    s.poly([at(0, 0), *curve, at(1, 0)], ORANGE, None, 0, .28)
    s.curve(curve, ORANGE, 3)
    for y in (.5, 1):
        s.line(*at(y, 1.25 if y < 1 else 0), *at(y, area_east(y)), INK, 1, '4 4')
        s.line(*at(0, area_east(y)), *at(y, area_east(y)), INK, 1, '4 4')
    s.text(at(.5, 0)[0], at(0, .75)[1], t['total'], bold=True)
    s.text(442, 48, t['areab'], at='start', size=15)
    s.text(684, 305, 'y', italic=True, at='start')
    return s


def squeeze(t, num):
    s = Sheet(700, 360)
    at = graph(s, 110, 305, 190, 125, (0, 1, 2), (.825, 1.225, 1.525, 1.925), 2.2, lambda v: num(v, 3) if v % 1 else num(v))
    for i in (0, 1):
        foot = 0
        for which, colour in ((0, BLUE), (1, ORANGE)):
            v = float(column(i, which))
            x, y = at(i, v)
            s.rect(x, y, 190, at(0, foot)[1] - y, colour, INK, 1.5, opacity=.35)
            foot = v
    s.line(*at(0, 1), *at(2, 1.8), INK, 3.2)
    s.text(at(2, 1.8)[0] + 12, at(0, 1.8)[1] + 5, 'A(x)', at='start', bold=True)
    s.text(520, 180, t['above'], ORANGE, at='start', bold=True)
    s.text(520, 240, t['below'], BLUE, at='start', bold=True)
    s.text(122, 42, t['area'], at='start', size=15)
    s.text(536, 310, 'x', italic=True, at='start')
    return s


def shapes(t, num):
    s = Sheet(700, 350)
    at = graph(s, 190, 295, 260, 33, (0, .5, 1), (1, 2.72, 4.48, 7.39), 8.2, num)
    for x, tint in ((1, .2), (.5, .3), (0, .45)):
        curve = [at(k / 30, exp(x + k / 30)) for k in range(31)]
        s.poly([at(0, 0), *curve, at(1, 0)], BLUE, None, 0, tint * .6)
        s.curve(curve, BLUE, 2.6)
        s.text(at(1, 0)[0] + 12, curve[-1][1] + 5, t['at'].format(num(x)), at='start')
    s.text(202, 32, t['f'], at='start', size=15)
    s.text(320, 338, t['north'], size=15)
    return s


def corner(t, num):
    s = Sheet(700, 370)
    m = Map(s, 50, 320, 265)
    s.poly([m(0, 0), m(1, 0), m(1, 1)], BLUE, None, 0, .28)
    s.poly([m(0, 0), m(0, 1), m(1, 1)], ORANGE, None, 0, .35)
    m.field(0, 0, 1, 1, None, 1, INK)
    s.line(*m(0, 0), *m(1, 1), INK, 1.6)
    for k in range(5):
        pts = [m(2**-k * cos(j * pi / 80), 2**-k * sin(j * pi / 80)) for j in range(41)]
        for a, b in zip(pts[::2], pts[1::2], strict=False):
            s.line(*a, *b, INK, 1.4)
    s.text(*m(.84, .18), t['snow'], BLUE, bold=True)
    s.text(*m(.2, .84), t['pit'], INK, bold=True)
    m.marks((0, .5, 1), (.5, 1), num)
    s.text(182, 358, t['east'], size=15)
    s.text(50, 42, t['north'], at='start', size=15)
    at = graph(s, 430, 188, 200, 125, (1,), (-1, -.5, .5, 1), 1.18, num, marks=False)
    s.line(430, 188, 430, 188 + 145, INK, 1.7)
    for sign, colour, name in ((1, BLUE, t['alice']), (-1, ORANGE, t['oliver'])):
        curve = [at(k / 40, sign / (1 + (k / 40)**2)) for k in range(41)]
        s.poly([at(0, 0), *curve, at(1, 0)], colour, None, 0, .3)
        s.curve(curve, colour, 2.6)
        s.text(at(.45, 0)[0], at(0, sign * .36)[1] + 5, name + (': π/4' if sign > 0 else ': −π/4'), bold=True)
    s.text(at(1, 0)[0] + 8, 206, num(1), GREY, at='start', size=14)
    s.text(at(1, 0)[0] + 27, 178, 'x', BLUE, italic=True, bold=True)
    s.text(at(1, 0)[0] + 27, 209, 'y', ORANGE, italic=True, bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert abs(h(1, .5) - float(snow(1, .5 * 1))) < 1e-9
    for n, (picture, title) in enumerate(zip((long_room, cuts, line, cuts_east, squeeze, shapes, corner, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
