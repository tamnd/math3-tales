"""The pictures of tale 10.5: the room below the stairs, its limits, the easy direction, two floors, the pile in the corner and the road."""
import sys
from math import exp

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both

sys.path.insert(0, '..')
from snow import EDGE, SIDE, SNOW, Map, Room, mix
from sums import A, B, C, level

TEXT = {
    'en': dict(
        east='to the east, x', north='to the north, y', map='The floor from above', room='room', corridor='corridor', wall='y = x', alice='Alice cuts at x', oliver='Oliver cuts at y',
        first='y from x to 1', second='y from 0 to x', nlong='cut to the north, x = 0.25', elong='cuts to the east', height='height, dm', gutter='y = x²', step='y = x',
        missing='missing', part='{} m²', high='z = {}', half='half the height', above='seen from above', same='the same areas',
        road=[('Floor with a slant', '0 outside the room'), ('Inner limits', 'enter and leave'), ('Outer limits', 'plain numbers'), ('Draw the floor', 'then change the order'),
              ('The easier way', 'a rectangle, no curve'), ('Level slices', 'the rule of Cavalieri')],
        titles=['The room below the stairs', 'Cuts to the north and to the east', 'The room and the corridor', 'A hard cut and three easy cuts', 'The puddle and the floor without a corner',
                'The pile in the corner and its level slices', 'A straight stack and a leaning stack', 'The road of the tale']),
    'vi': dict(
        east='về đông, x', north='về bắc, y', map='Sàn phòng nhìn từ trên', room='phòng', corridor='hành lang', wall='y = x', alice='Alice cắt tại x', oliver='Oliver cắt tại y',
        first='y từ x đến 1', second='y từ 0 đến x', nlong='cắt về bắc, x = 0,25', elong='cắt về đông', height='chiều cao, dm', gutter='y = x²', step='y = x',
        missing='khuyết', part='{} m²', high='z = {}', half='nửa chiều cao', above='nhìn từ trên xuống', same='diện tích như nhau',
        road=[('Sàn có tường chéo', 'ngoài phòng cho bằng 0'), ('Cận ở trong', 'chỗ vào và chỗ ra'), ('Cận ở ngoài', 'là những con số'), ('Vẽ cái sàn', 'rồi mới đổi thứ tự'),
              ('Hướng dễ hơn', 'chỉ là hình chữ nhật'), ('Mặt cắt ngang', 'nguyên lý Cavalieri')],
        titles=['Căn phòng dưới gầm cầu thang', 'Cắt về bắc và cắt về đông', 'Căn phòng và hành lang', 'Một mặt cắt khó và ba mặt cắt dễ', 'Vũng sữa và cái sàn khuyết góc',
                'Đống tuyết ở góc sân và các mặt cắt ngang', 'Chồng thẳng và chồng nghiêng', 'Con đường của truyện']),
}


def h(y):
    """The height of the snow in metres."""
    return exp(y * y) / 10


def triangle(m, fill=SIDE, opacity=1):
    m.s.poly([m(0, 0), m(0, 1), m(1, 1)], fill, INK, 2, opacity)


def below(t, num):
    s = Sheet(700, 350)
    r = Room(s, 45, 205, 165, 300)
    r.floor(1, 1, fill=PALE, colour=GREY)
    n = 24
    # the snow: first its top, then the side along the slanting wall that one sees
    for k in range(n):
        y, z = k / n, (k + 1) / n
        s.poly([r(0, y, h(y)), r(y, y, h(y)), r(z, z, h(z)), r(0, z, h(z))], mix(SNOW, SIDE, .15 + .5 * y), mix(SNOW, SIDE, .15 + .5 * y), .8)
    s.poly([r(0, 0), *(r(k / n, k / n, h(k / n)) for k in range(n + 1)), r(1, 1)], mix(SIDE, EDGE, .3), EDGE, 1.4)
    s.curve([r(0, k / n, h(k / n)) for k in range(n + 1)], EDGE, 1.4)
    s.line(*r(0, 1, h(1)), *r(1, 1, h(1)), EDGE, 1.4)
    s.line(*r(0, 0), *r(1, 1), INK, 2.4)
    r.names(1, 1, t['east'], t['north'])
    s.text(*r(.68, .25), t['corridor'], GREY, size=15)
    s.text(r(.28, .7, h(.7))[0], r(.28, .7, h(.7))[1] + 5, t['room'], bold=True, size=15)
    m = Map(s, 450, 285, 205)
    s.text(552, 36, t['map'], bold=True)
    m.field(0, 0, 1, 1, PALE, 1, GREY)
    triangle(m)
    s.text(*m(.3, .68), t['room'], bold=True)
    s.text(*m(.7, .22), t['corridor'], GREY)
    a = m(.5, .5)
    s.text(a[0] + 10, a[1] + 16, t['wall'], at='start', size=15, italic=True)
    m.marks((0, 1), (1,), num)
    for p in ((0, 0), (0, 1), (1, 1)):
        s.dot(*m(*p), INK, 4)
    s.text(552, 330, t['east'], size=15)
    s.text(450, 66, t['north'], at='start', size=15)
    return s


def ways(t, num):
    s = Sheet(700, 345)
    for i, x0 in enumerate((70, 410)):
        m = Map(s, x0, 275, 220)
        triangle(m, SNOW)
        for k in (1, 2, 3):
            c = k / 4
            a, b = (m(c, c), m(c, 1)) if i == 0 else (m(0, c), m(c, c))
            s.arrow(*a, *b, BLUE if i == 0 else ORANGE, 3)
        m.marks((0, .25, .5, .75, 1) if i == 0 else (0, 1), (1,) if i == 0 else (.25, .5, .75, 1), num)
        s.text(x0 + 110, 30, t['alice' if i == 0 else 'oliver'], BLUE if i == 0 else ORANGE, bold=True)
        a = m(.66, .6)
        s.text(a[0] + 6, a[1] + 14, t['wall'], at='start', size=15, italic=True)
        s.text(x0 + 110, 325, t['east'], size=15)
    return s


def sides(t, num):
    s = Sheet(700, 345)
    for i, x0 in enumerate((70, 410)):
        m = Map(s, x0, 275, 220)
        m.field(0, 0, 1, 1, PALE, 1, GREY)
        corner = (0, 1) if i == 0 else (1, 0)
        s.poly([m(0, 0), m(*corner), m(1, 1)], SIDE if i == 0 else ORANGE, INK, 2, 1 if i == 0 else .4)
        for k in range(1, 8):
            c = k / 8
            s.arrow(*m(c, c if i == 0 else 0), *m(c, 1 if i == 0 else c), BLUE if i == 0 else INK, 2)
        m.marks((0, 1), (1,), num)
        s.text(x0 + 110, 30, t['first' if i == 0 else 'second'], bold=True)
        words = t['room' if i == 0 else 'corridor']
        x, y = m(.3, .72) if i == 0 else m(.72, .24)
        s.rect(x - 5 * len(words) - 4, y - 17, 10 * len(words) + 8, 24, '#ffffff', r=5, opacity=.9)
        s.text(x, y, words, bold=True)
        s.text(x0 + 110, 325, t['east'], size=15)
    return s


def easy(t, num):
    s = Sheet(700, 345)
    u, v = 190, 75  # one metre of cut and one decimetre of height
    x0, y0 = 75, 275
    s.arrow(x0, y0, x0 + u + 35, y0, INK, 1.7)
    s.arrow(x0, y0, x0, 52, INK, 1.7)
    curve = [(x0 + u * y, y0 - v * exp(y * y)) for y in (.25 + .75 * k / 30 for k in range(31))]
    s.poly([(x0 + u * .25, y0), *curve, (x0 + u, y0)], BLUE, INK, 1.6, .35)
    for z in (1, 2, 2.72):
        s.line(x0 - 5, y0 - v * z, x0, y0 - v * z, INK, 1.2)
        s.text(x0 - 9, y0 - v * z + 5, num(z), GREY, at='end', size=14)
    for y in (0, .25, 1):
        s.text(x0 + u * y, y0 + 20, num(y), GREY, size=14)
    s.text(x0 + u * .62, y0 - 45, '?', size=30, bold=True)
    s.text(x0 + u + 38, y0 + 5, 'y', at='start', italic=True)
    s.text(x0 + 110, 28, t['nlong'], BLUE, bold=True)
    s.text(x0 + 8, 60, t['height'], at='start', size=15)
    s.text(x0 + 110, 325, t['north'], size=15)
    x = 375
    s.text(520, 28, t['elong'], ORANGE, bold=True)
    for y in (.5, .75, 1):
        w, k = u * y * .55, v * exp(y * y)
        s.rect(x, y0 - k, w, k, ORANGE, INK, 1.6, opacity=.45)
        s.text(x + w / 2, y0 + 20, f'y = {num(y)}', size=14)
        s.text(x + w / 2, y0 - k - 9, num(exp(y * y)) + ' dm', GREY, size=14)
        x += w + 32
    s.text(520, 325, t['east'], size=15)
    return s


def floors(t, num):
    s = Sheet(700, 355)
    m = Map(s, 70, 290, 230)
    n = 40
    s.poly([*(m(k / n, (k / n)**2) for k in range(n + 1)), m(0, 0)], SIDE, None)
    s.curve([m(k / n, (k / n)**2) for k in range(n + 1)], INK, 2)
    s.line(*m(0, 0), *m(1, 1), INK, 2)
    s.arrow(*m(.65, .65**2), *m(.65, .65), BLUE, 3.4)
    s.arrow(*m(.25, .25), *m(.5, .25), ORANGE, 3.4)
    s.arrow(*m(0, 0), *m(1.12, 0), INK, 1.5)
    s.arrow(*m(0, 0), *m(0, 1.12), INK, 1.5)
    m.marks((0, 1), (1,), num)
    s.text(m(.5, .5)[0] - 12, m(.5, .5)[1] - 8, t['step'], at='end', size=15, italic=True)
    s.text(m(.84, .7)[0] + 14, m(.84, .7)[1] + 16, t['gutter'], at='start', size=15, italic=True)
    m = Map(s, 430, 290, 105)
    m.field(1, 1, 2, 2, PALE, 1, GREY)
    s.text(*m(1.5, 1.45), t['missing'], GREY, size=15)
    s.poly([m(0, 0), m(2, 0), m(2, 1), m(1, 1), m(1, 2), m(0, 2)], SIDE, INK, 2.2)
    s.line(*m(1, 0), *m(1, 1), ORANGE, 4, '9 5')
    for x in (.25, .75):
        s.arrow(*m(x, 0), *m(x, 2), BLUE, 2)
    for x in (1.25, 1.75):
        s.arrow(*m(x, 0), *m(x, 1), BLUE, 2)
    for x, y, k in ((.5, 1, 2), (1.5, .5, 1)):
        s.text(*m(x, y), t['part'].format(k), bold=True, size=14)
    m.marks((0, 1, 2), (1, 2), num)
    for x0 in (185, 535):
        s.text(x0, 340, t['east'], size=15)
    return s


def pile(t, num):
    s = Sheet(700, 350)
    a, b, c = A, float(B), float(C)
    tops = (0, .3, .6, .9)

    def r(x, y, z=0):
        """Seen from the open side: the corner is at the back, east goes to the lower left and north to the lower right."""
        return 222 + 98 * (y - x) * .883, 175 + 98 * ((x + y) * .47 - z)
    for x, y in ((a, 0), (0, b)):
        s.poly([r(0, 0), r(x, y), r(x, y, c + .2), r(0, 0, c + .2)], PALE, GREY, 1)
    for z in tops:
        k = 1 - z / c
        s.poly([r(0, 0, z), r(a * k, 0, z), r(0, b * k, z)], ORANGE if z == .6 else SNOW if z == 0 else mix(SNOW, BLUE, .3), INK, 1.5)
        q = r(0, b * k, z)
        s.text(q[0] + (40 if z == .3 else 9), q[1] + (16 if z == 0 else 4), t['high'].format(num(z)), at='start', size=14)
    for p in ((a, 0), (0, b)):
        s.line(*r(*p), *r(0, 0, c), INK, 2)
    s.line(*r(a, 0), *r(0, b), INK, 2)
    q = r(0, 0, c)
    s.text(q[0], q[1] - 24, t['high'].format(num(c)), size=14)
    q = r(a, 0)
    s.text(q[0] + 18, q[1] + 24, t['east'], size=15)
    q = r(0, b)
    s.text(q[0] + 12, q[1] + 42, t['north'], size=15)
    m = Map(s, 455, 275, 108)
    s.text(560, 46, t['above'], bold=True)
    for z in tops:
        k = 1 - z / c
        s.poly([m(0, 0), m(a * k, 0), m(0, b * k)], ORANGE if z == .6 else SNOW if z == 0 else BLUE, INK, 1.6, 1 if z == 0 else .6 if z == .6 else .22)
    m.marks((0, .5, 1, 1.5, 2), (.75, 1.5), num)
    q = m(.72, 1.13)
    s.text(q[0], q[1], f'{t["part"].format(num(float(level(0))))}', at='start', bold=True, size=15)
    q = m(1.0, .0)
    s.line(q[0] - 26, q[1] - 12, 640, 200, INK, 1.1)
    s.text(645, 192, t['part'].format(num(float(level(.6)), 3)), ORANGE, at='middle', bold=True, size=15)
    s.text(560, 325, t['east'], size=15)
    return s


def stacks(t, num):
    s = Sheet(700, 290)
    n, w, k, y0 = 14, 170, 13, 245
    for x0, lean in ((80, 0), (370, 1)):
        for i in range(n):
            shift = lean * 110 * (i / n)**1.5
            colour = ORANGE if i == 8 else SNOW
            s.rect(x0 + shift, y0 - (i + 1) * k, w, k, colour, INK, 1.1, opacity=.8 if i == 8 else 1)
    s.line(55, y0, 660, y0, INK, 2)
    y = y0 - 8.5 * k
    s.line(80 + w + 4, y, 370 + 110 * (8 / n)**1.5 - 4, y, INK, 1.2, '6 5')
    s.text(350, 34, t['same'], ORANGE, bold=True)
    s.arrow(312, 42, 322, y - 6, ORANGE, 1.6)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((below, ways, sides, easy, floors, pile, stacks, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
