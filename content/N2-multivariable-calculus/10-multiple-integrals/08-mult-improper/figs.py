"""The pictures of tale 10.8: the heap on the endless floor, its fences and slices, the bell, two chimney heaps, heaps next to pits."""
import sys
from math import exp, sqrt

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both

sys.path.insert(0, '..')
from snow import SIDE, SNOW, Map, Room
from sums import field, heap, reach, slab

TEXT = {
    'en': dict(
        east='east', north='north', m='{} m high', discs='whole discs', floor='seen from above', side='seen from the side', round='round', square='square', bigger='larger round', area='{} m²',
        bell='the bell', same='rectangle {} wide, 1 high', low='height 1/r', steep='height 1/r²', row='row: 0', first='column: 1', col='0', x='x, in metres',
        road=[('No wall', 'a fence that grows'), ('No minus', 'sums only go up'), ('Any fence', 'round or square'), ('Level slices', 'the heap holds π'),
              ('A bell', 'its area is √π'), ('Plus and minus', 'first take them as plus')],
        titles=['A heap on a floor without an end', 'A square fence between two round fences', 'Level slices of the heap', 'The area under the bell', 'Two heaps without a top',
                'A heap and a pit in each row', 'The road of the tale']),
    'vi': dict(
        east='đông', north='bắc', m='cao {} m', discs='cả hình tròn', floor='nhìn từ trên xuống', side='nhìn từ bên cạnh', round='tròn', square='vuông', bigger='tròn lớn hơn', area='{} m²',
        bell='cái chuông', same='hình chữ nhật rộng {}, cao 1', low='cao 1/r', steep='cao 1/r²', row='hàng: 0', first='cột: 1', col='0', x='x, tính bằng mét',
        road=[('Không có tường', 'hàng rào lớn dần'), ('Không có dấu trừ', 'tổng chỉ tăng'), ('Rào nào cũng được', 'tròn hay vuông'), ('Mặt cắt ngang', 'đống tuyết chứa π'),
              ('Cái chuông', 'diện tích bằng √π'), ('Cộng và trừ', 'thử toàn cộng trước')],
        titles=['Đống tuyết trên một cái sàn vô tận', 'Rào vuông nằm giữa hai rào tròn', 'Các mặt cắt ngang của đống tuyết', 'Diện tích dưới cái chuông', 'Hai đống tuyết không có đỉnh',
                'Mỗi hàng một ụ và một hố', 'Con đường của truyện']),
}


def ring(s, m, r, colour=BLUE, width=2, fill='none', dash='', opacity=1):
    x, y = m(0, 0)
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * m.u:.1f}" fill="{fill}" fill-opacity="{opacity}" stroke="{colour}" stroke-width="{width}" stroke-dasharray="{dash}"/>')


def first(t, num):
    s = Sheet(700, 330)
    r = Room(s, 205, 205, 50, 130)
    a = 2.1
    r.snow(heap, a, a, 42, -a, -a, net=12)
    p, q = r(0, -a), r(a, 0)
    s.text(p[0] - 14, p[1] + 26, t['east'], at='end', size=15)
    s.text(q[0] + 14, q[1] + 26, t['north'], at='start', size=15)
    m = Map(s, 560, 175, 58)
    m.field(-a, -a, a, a, '#ffffff', 1, GREY, 1)
    for d, shade in ((2, SNOW), (1, SIDE)):
        ring(s, m, d, BLUE, 1.8, shade)
    s.dot(*m(0, 0), INK, 4)
    s.text(m(0, 0)[0], m(0, 0)[1] - 12, t['m'].format(num(1)), bold=True, size=15)
    s.text(m(0, -1)[0], m(0, -1)[1] + 19, t['m'].format(num(heap(1, 0), 2)), bold=True, size=15)
    s.text(m(0, -2)[0], m(0, -2)[1] - 18, t['m'].format(num(heap(2, 0), 2)), bold=True, size=15)
    m.marks((-2, -1, 0, 1, 2), (-2, -1, 0, 1, 2), num, -a, -a)
    s.text(560, 30, t['floor'], size=15)
    return s


def fences(t, num):
    s = Sheet(700, 360)
    m = Map(s, 240, 180, 105)
    ring(s, m, sqrt(2), ORANGE, 2.4, '#fbf1e4', '9 6')
    m.field(-1, -1, 1, 1, SNOW, 1, INK, 2.4)
    ring(s, m, 1, BLUE, 2.6, SIDE)
    for a, b, words, y, colour in ((0, .8, t['round'] + ', a', 130, BLUE), (1, .55, t['square'] + ', 2a', 200, INK), (1.1, -.89, t['bigger'] + ', a√2', 274, ORANGE)):
        x, z = m(a if a else .6, b)
        s.line(x, z, 455, y - 5, colour, 1.3)
        s.text(462, y, words, colour, at='start', bold=True)
    s.dot(*m(0, 0), INK, 4)
    s.line(*m(0, 0), *m(1, 0), INK, 1.6)
    s.text(m(.5, 0)[0], m(.5, 0)[1] - 8, 'a', italic=True, size=18)
    return s


def slices(t, num):
    s = Sheet(700, 330)
    x0, y0, u, v, a = 180, 275, 74, 200, 2
    curve = [(x0 + u * k / 20, y0 - v * heap(k / 20, 0)) for k in range(-20 * a, 20 * a + 1)]
    s.poly([(x0 - a * u, y0), *curve, (x0 + a * u, y0)], SNOW, None)
    m = Map(s, 458, 160, 65)
    ring(s, m, reach(.1), INK, 1.5, SNOW)
    s.text(572, 62, t['discs'], at='start', size=15)
    for z, colour, tip, y in ((.1, ORANGE, .75, 92), (.5, BLUE, .5, 128), (.8, INK, .1, 164)):
        w = reach(z)
        s.line(x0 - u * w, y0 - v * z, x0 + u * w, y0 - v * z, colour, 5)
        s.text(x0 + u * w + 12, y0 - v * z - 4, num(z), colour, at='start', bold=True, size=15)
        ring(s, m, w, colour, 2.6, {.1: '#f7e3cb', .5: SIDE, .8: '#ffffff'}[z])
        s.line(*m(w * sqrt(1 - tip**2), w * tip), 566, y - 5, colour, 1.3)
        s.text(572, y, f'{num(z)}: ' + t['area'].format(num(slab(z), 2)), colour, at='start', bold=True, size=15)
    s.curve(curve, BLUE, 2.4)
    s.line(x0 - a * u, y0, x0 + a * u, y0, INK, 2)
    for k in range(-2, 3):
        s.text(x0 + k * u, y0 + 20, num(k), GREY, size=14)
    s.text(x0, y0 + 44, t['side'], size=15)
    s.text(458, y0 + 44, t['floor'], size=15)
    return s


def bell(t, num):
    s = Sheet(700, 250)
    x0, y0, u = 350, 185, 120
    curve = [(x0 + u * k / 25, y0 - u * exp(-(k / 25)**2)) for k in range(-68, 69)]
    s.poly([(curve[0][0], y0), *curve, (curve[-1][0], y0)], SNOW, None)
    w = sqrt(3.141592653589793) / 2
    s.curve(curve, BLUE, 2.8)
    for a, b in (((-w, 0), (-w, 1)), ((-w, 1), (w, 1)), ((w, 1), (w, 0))):
        s.line(x0 + u * a[0], y0 - u * a[1], x0 + u * b[0], y0 - u * b[1], ORANGE, 2.2, '8 5')
    s.line(curve[0][0] - 10, y0, curve[-1][0] + 10, y0, INK, 1.8)
    for k in (-2, -1, 0, 1, 2):
        s.line(x0 + k * u, y0, x0 + k * u, y0 + 6, INK, 1.4)
        s.text(x0 + k * u, y0 + 22, num(k), GREY, size=14)
    s.text(x0, y0 + 50, t['x'], size=15)
    s.text(x0, 42, t['same'].format('√π'), ORANGE, bold=True, size=15)
    s.text(x0 + 1.35 * u, y0 - 36, t['bell'], BLUE, at='start', bold=True, size=15)
    return s


def spires(t, num):
    s = Sheet(700, 400)
    top, v, u = 5.2, 60, 105
    for x0, p, words in ((175, 1, t['low']), (525, 2, t['steep'])):
        y0 = 360
        low = top**(-1 / p)
        rs = [low + (1 - low) * k / 60 for k in range(61)]
        right = [(x0 + u * r, y0 - v * r**-p) for r in rs]
        left = [(x0 - u * r, y0 - v * r**-p) for r in reversed(rs)]
        s.poly([(x0 - u, y0), *left, *right, (x0 + u, y0)], SNOW, None)
        for z in (1, 2, 4):
            r = z**(-1 / p)
            s.line(x0 - u * r, y0 - v * z, x0 + u * r, y0 - v * z, ORANGE, 4)
            s.text(x0 + u * r + 10, y0 - v * z - 5, t['area'].format(num(3.141592653589793 * r * r, 2)), ORANGE, at='start', bold=True, size=15)
            s.text(x0 - u - 14, y0 - v * z + 5, num(z), GREY, at='end', size=14)
        for side in (left, right):
            s.curve(side, BLUE, 2.5)
        for d in (-1, 1):
            s.line(x0 + d * u, y0, x0 + d * u, y0 - v, BLUE, 2.5)
        s.line(x0 - u, y0, x0 + u, y0, INK, 2)
        s.arrow(x0, y0 - v * top + 4, x0, y0 - v * top - 20, INK, 1.8)
        for k in (-1, 0, 1):
            s.text(x0 + k * u, y0 + 20, num(k), GREY, size=14)
        s.text(x0 + 24, 32, words, bold=True, at='start')
    return s


def pits(t, num):
    s = Sheet(700, 350)
    m = Map(s, 170, 290, 60)
    n = 4
    for i in range(n + 1):
        for j in range(n):
            k = field(i, j)
            m.field(i, j, i + 1, j + 1, {1: BLUE, -1: ORANGE, 0: '#ffffff'}[k], .3 if k else 1, GREY, 1)
            if k:
                x, y = m(i + .5, j + .5)
                s.text(x, y + 7, '+1' if k > 0 else '−1', BLUE if k > 0 else ORANGE, bold=True, size=20)
    m.field(0, 0, n, n, 'none', 1, INK, 3.5)
    m.field(0, 0, n + 1, n, 'none', 1, INK, 1.6)
    for j in range(n):
        s.text(m(n + 1, j + .5)[0] + 14, m(0, j + .5)[1] + 5, t['row'], at='start', size=15)
    for i in range(n):
        s.text(m(i + .5, 0)[0], m(0, 0)[1] + 24, t['col'] if i else t['first'], bold=not i, size=15)
    for i in range(n):
        s.text(m(i + .5, n)[0], m(0, n)[1] - 10, '⋮', GREY)
    return s


def road(t, num):
    s = Sheet(700, 210)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((first, fences, slices, bell, spires, pits, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
