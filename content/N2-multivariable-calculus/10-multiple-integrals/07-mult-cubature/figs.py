"""The pictures of tale 10.7: the lake with its grains, the band of the usual mistake, two hands, the slanting board, nets and prices."""
import random
import sys
from math import sqrt

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both

sys.path.insert(0, '..')
from snow import Map, Room
from sums import area, edge, lakes, oliver, throw, usual, wet

LAND, WATER = '#f3eee2', '#cfe2f4'
TEXT = {
    'en': dict(
        east='km to the east, x', north='km to the north, y', hits='{} on the lake', alice='even throw', oliver='hand low in the middle', truth='5.00', grains='{} grains', area='area, km²',
        less='too little', more='too much', gap='the gap', board='board', snow='snow', line='line', square='square', cube='cube', dirs='{} directions', net='net', throw='throw',
        road=[('Grain on a map', 'share of the grains'), ('Monte Carlo', 'mean height × floor'), ('Usual mistake', 'shrinks like 1/√N'), ('An even hand', 'else it goes wrong'),
              ('Middle points', 'only the bend is left'), ('Many directions', 'now the throw is cheap')],
        titles=['A hundred grains on the map of the lake', 'The band of the usual mistake', 'An even throw and an uneven throw', 'The slant cancels in each field', 'Two rods in each direction',
                'The price of half the mistake', 'The road of the tale']),
    'vi': dict(
        east='km về đông, x', north='km về bắc, y', hits='{} hạt trên hồ', alice='ném đều', oliver='tay giữ thấp ở giữa', truth='5,00', grains='{} hạt', area='diện tích, km²',
        less='thiếu', more='thừa', gap='khe hở', board='tấm ván', snow='mặt tuyết', line='đoạn thẳng', square='hình vuông', cube='hình lập phương', dirs='{} hướng', net='lưới', throw='ném',
        road=[('Thóc trên bản đồ', 'tỉ lệ hạt trúng hồ'), ('Monte Carlo', 'cao trung bình × sàn'), ('Sai số thường gặp', 'nhỏ dần như 1/√N'), ('Rơi cho đều', 'nếu không là sai'),
              ('Các điểm giữa', 'chỉ còn lại độ cong'), ('Nhiều hướng', 'giờ thì ném rẻ hơn')],
        titles=['Một trăm hạt thóc trên bản đồ cái hồ', 'Dải sai số thường gặp', 'Ném đều và ném không đều', 'Trong mỗi ô, độ nghiêng tự bù trừ', 'Mỗi hướng hai que',
                'Cái giá để sai số còn một nửa', 'Con đường của truyện']),
}


def lake(s, x0, y0, unit, spots, t, num, r=4.2):
    m = Map(s, x0, y0, unit)
    m.field(0, 0, 4, 3, LAND, 1, INK, 1.6)
    s.poly([m(*p) for p in edge()], WATER, BLUE, 2)
    for p in spots:
        x, y = m(*p)
        s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{ORANGE if wet(*p) else "none"}" stroke="{INK}" stroke-width="1.3"/>')
    m.marks(range(5), (1, 2, 3), num)
    return m


def first(t, num):
    s = Sheet(700, 450)
    spots = lakes()[0][1]
    lake(s, 110, 395, 118, spots, t, num, 5)
    s.text(346, 438, t['east'], size=15)
    s.text(82, 26, t['north'], at='start', size=15)
    s.text(592, 220, t['hits'].format(40), ORANGE, at='start', bold=True, size=15)
    return s


def band(t, num):
    s = Sheet(700, 360)
    y0, v = 190, 75  # the height of the lake with 5 square kilometres, and one square kilometre

    def y(a): return y0 - v * (a - 5)
    sizes, x = (100, 400, 1600, 6400), 100
    r = random.Random(7)
    for n in sizes:
        u = usual(n)
        s.rect(x, y(5 + u), 130, 2 * v * u, BLUE, None, opacity=.25)
        for k in range(20):
            a = area(n, sum(wet(*p) for p in throw(r, n)))
            s.dot(x + 8 + 6 * k, y(a), INK, 3)
        s.text(x + 65, 340, t['grains'].format(num(n)), bold=True, size=15)
        x += 145
    s.line(100, y0, 665, y0, ORANGE, 2)
    for a in (4, 5, 6):
        s.line(88, y(a), 95, y(a), INK, 1.2)
        s.text(82, y(a) + 5, num(a), GREY, at='end', size=14)
    s.line(95, y(6.9), 95, y(3.3), INK, 1.5)
    s.text(104, 40, t['area'], at='start', size=15)
    return s


def hands(t, num):
    s = Sheet(700, 320)
    for x0, spots, words, hits in ((35, lakes()[0][1], t['alice'], 40), (375, oliver(), t['oliver'], 85)):
        lake(s, x0, 255, 72, spots, t, num, 3.4)
        s.text(x0 + 144, 25, words, bold=True)
        s.text(x0 + 144, 304, t['hits'].format(hits), ORANGE, bold=True, size=15)
    return s


def slant(t, num):
    s = Sheet(700, 360)
    x0, y0, w, v = 110, 310, 480, 120

    def f(x): return .75 + .7 * x + .55 * (x - .5) + .9 * (x - .5)**2

    def at(x, z): return x0 + w * x, y0 - v * z
    def board(x): return f(.5) + 1.25 * (x - .5)
    curve = [at(k / 60, f(k / 60)) for k in range(61)]
    s.poly([at(0, 0), *curve, at(1, 0)], WATER, None)
    s.poly([*curve, at(1, board(1)), at(0, board(0))], ORANGE, None, 0, .45)
    s.curve(curve, BLUE, 2.8)
    s.line(*at(0, board(0)), *at(1, board(1)), INK, 2.4)
    s.line(*at(0, f(.5)), *at(1, f(.5)), INK, 1.5, '7 5')
    s.line(*at(.5, 0), *at(.5, f(.5)), INK, 2)
    s.dot(*at(.5, f(.5)), INK, 5)
    s.line(*at(0, 0), *at(1, 0), INK, 2)
    for x in (0, 1):
        s.line(*at(x, 0), *at(x, f(x)), INK, 1.4)
    for x, words in ((.16, t['less']), (.84, t['more'])):
        a, b = at(x, f(.5)), at(x, board(x))
        s.arrow(a[0], a[1], b[0], b[1] + (4 if x > .5 else -4), INK, 2)
        s.text(a[0], a[1] + (-10 if x < .5 else 22), words, bold=True, size=15)
    s.text(at(1, 0)[0] + 10, at(1, f(1))[1] + 2, t['snow'], BLUE, at='start', size=15)
    s.text(at(1, 0)[0] + 10, at(1, board(1))[1] + 14, t['board'], at='start', size=15)
    s.text(at(0, 0)[0] - 8, (at(0, f(0))[1] + at(0, board(0))[1]) / 2 + 5, t['gap'], ORANGE, at='end', size=15, bold=True)
    s.text(at(.5, 0)[0], y0 + 24, 'c', size=17, bold=True)
    return s


def twos(t, num):
    s = Sheet(700, 300)
    s.line(40, 220, 190, 220, INK, 2)
    for k in (1, 3):
        s.dot(40 + 150 * k / 4, 220, ORANGE, 7)
    m = Map(s, 265, 220, 150)
    m.field(0, 0, 1, 1, PALE, 1, INK, 2)
    m.net(1, 1, 2, 2)
    for i in (.25, .75):
        for j in (.25, .75):
            s.dot(*m(i, j), ORANGE, 7)
    r = Room(s, 493, 173, 90, 100, tilt=19)
    r.box(0, 0, 1, 1, 1, opacity=.35, colour=BLUE, strength=.1)
    for i in (.25, .75):
        for j in (.75, .25):
            s.line(*r(i, j, .25), *r(i, j, .75), GREY, 1.2)
            for k in (.25, .75):
                s.dot(*r(i, j, k), ORANGE, 7)
    for x, words, n in ((115, t['line'], 2), (340, t['square'], 4), (578, t['cube'], 8)):
        s.text(x, 250, words, size=15)
        s.text(x, 280, num(n), bold=True, size=19)
    return s


def prices(t, num):
    s = Sheet(700, 450)
    for i, (n, most) in enumerate(((2, 2), (4, 4), (10, 32), (20, 1024))):
        x = 85 + 155 * i
        s.text(x + 60, 30, t['dirs'].format(n), bold=True, size=15)
        for y, count, colour in ((55, most, BLUE), (285, 4, ORANGE)):
            side = {2: 2, 4: 2, 32: 8, 1024: 32}[count]
            step = {2: 22, 8: 14, 32: 3.8}[side]
            for k in range(count):
                a, b = x + 60 - step * (side - 1) / 2 + step * (k % side), y + 62 - step * ((count - 1) // side) / 2 + step * (k // side)
                s.add(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{min(7, step * .38):.1f}" fill="{colour}"/>')
            s.text(x + 60, y + 150, num(count), bold=True)
    s.line(20, 232, 690, 232, GREY, 1)
    s.text(20, 122, t['net'], BLUE, at='start', bold=True)
    s.text(20, 352, t['throw'], ORANGE, at='start', bold=True)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    assert usual(100) == sqrt(.35)
    for n, (picture, title) in enumerate(zip((first, band, hands, slant, twos, prices, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
