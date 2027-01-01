"""The pictures of the workshop: four bills on a line, grain in a quarter disc, the potato, two boards, and the round floor."""
import sys
from math import cos, pi, radians, sin, sqrt

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both

sys.path.insert(0, '..')
from snow import SIDE, SNOW, Map, Room
from sums import BILLS, grains, high, low, potato

TEXT = {
    'en': dict(
        east='east', north='north', under='lower sum {}', over='upper sum {}', bills='the four bills, in cubic metres', cut='cut {}', cm2='{} cm²', lie='the potato from the side', paper='three cuts on paper',
        board='the board', gone='cut out', tent='the tent', slab='slice at z', side='side 2√(1 − z²)', squares='squares', rings='rings and pieces',
        titles=['Four bills and a net with four strips', 'A hundred grains on a quarter disc', 'A potato in slices', 'The board and the tent', 'A round floor, measured in two ways']),
    'vi': dict(
        east='đông', north='bắc', under='tổng dưới {}', over='tổng trên {}', bills='bốn tờ hóa đơn, tính bằng mét khối', cut='mặt cắt {}', cm2='{} cm²', lie='củ khoai nhìn từ bên cạnh', paper='ba mặt cắt trên giấy',
        board='tấm ván', gone='cắt bỏ', tent='cái lều', slab='mặt cắt tại z', side='cạnh 2√(1 − z²)', squares='ô vuông', rings='vòng và múi',
        titles=['Bốn tờ hóa đơn và tấm lưới bốn dải', 'Một trăm hạt thóc và một phần tư hình tròn', 'Củ khoai tây cắt lát', 'Tấm ván và cái lều', 'Một cái sàn tròn, đo bằng hai cách']),
}


def circle(s, x, y, r, fill='none', stroke=BLUE, width=2, opacity=1):
    s.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{width}"/>')


def bills(t, num):
    s = Sheet(700, 430)
    n = 4
    cells = [(i / n, j / n, (i + 1) / n, (j + 1) / n) for i in range(n) for j in range(n)]
    for x0, k, colour in ((30, 0, BLUE), (375, 2, ORANGE)):  # a box up to the lowest and a box up to the highest place of each field
        r = Room(s, x0, 205, 165, 90)
        r.floor(1, 1, n, n)
        r.boxes([(*c, c[k]**2 + c[k + 1]**2) for c in cells if c[k] + c[k + 1] > 0], strength=.25, colour=colour)
        r.names(1, 1, t['east'], t['north'])

    def x(v): return 90 + 500 * v
    y = 370
    s.rect(x(float(low(n))), y - 14, 500 * float(high(n) - low(n)), 28, SIDE, None)
    s.line(x(0), y, x(1), y, INK, 2)
    for v in (0, 1):
        s.line(x(v), y - 6, x(v), y + 6, INK, 2)
        s.text(x(v), y + 26, num(v), GREY, size=15)
    for v in BILLS:
        s.line(x(v), y - 20, x(v), y + 14, ORANGE, 4)
        s.text(x(v) + {.6: -8, .72: 10}.get(v, 0), y - 27, num(v, 2), ORANGE, bold=True, size=15)
    s.text(x(float(low(n))), y + 32, t['under'].format(num(float(low(n)), 3)), BLUE, size=15)
    s.text(x(float(high(n))), y + 46, t['over'].format(num(float(high(n)), 3)), BLUE, size=15)
    s.text(x(0), y - 55, t['bills'], at='start', size=15)
    return s


def quarter(t, num):
    s = Sheet(700, 350)
    m = Map(s, 215, 310, 280)
    m.field(0, 0, 1, 1, '#f3eee2', 1)
    s.poly([m(0, 0), *(m(cos(pi * k / 120), sin(pi * k / 120)) for k in range(61))], '#cfe2f4', BLUE, 2.2)
    m.field(0, 0, 1, 1, 'none', 1, INK, 1.8)
    for x, y in grains(100):
        circle(s, *m(x, y), 4.6, ORANGE if x * x + y * y <= 1 else 'none', INK, 1.3)
    m.marks((0, 1), (1,), num)
    return s


def spud(t, num):
    s = Sheet(700, 330)
    u, x0, y0 = 38, 172, 150

    def oval(cx, cy, a, b, fill, stroke, width=2):
        s.add(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{a * u:.1f}" ry="{b * u:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
    oval(x0, y0, 4, 2.5, '#ead9b5', INK, 2.2)
    for k in range(-3, 4):
        h = 2.5 * sqrt(1 - k * k / 16)
        s.line(x0 + k * u, y0 - h * u, x0 + k * u, y0 + h * u, ORANGE if k in (0, 2, 3) else GREY, 3 if k in (0, 2, 3) else 1.8)
    for k in range(-4, 5):
        s.text(x0 + k * u, 275, num(k), GREY, size=14)
    s.line(x0 - 4 * u, 255, x0 + 4 * u, 255, INK, 1.5)
    for k in range(-4, 5):
        s.line(x0 + k * u, 250, x0 + k * u, 260, INK, 1.5)
    s.text(x0, 312, t['lie'], size=15)
    cx, cy = 472, 150
    for k in range(-3, 4):
        s.line(cx + k * u, cy - 3 * u, cx + k * u, cy + 3 * u, '#d5dbe0', 1)
        s.line(cx - 3 * u, cy + k * u, cx + 3 * u, cy + k * u, '#d5dbe0', 1)
    for k, fill in ((0, '#f4ead2'), (2, '#ead9b5'), (3, '#d9bf8a')):
        q = sqrt(1 - k * k / 16)
        oval(cx, cy, 3 * q, 2.5 * q, fill, ORANGE)
    for k, y, w in ((0, 55, .75), (2, 140, .1), (3, 225, -.62)):
        q = sqrt(1 - k * k / 16)
        s.line(cx + 3 * q * u * cos(w), cy - 2.5 * q * u * sin(w), 600, y, INK, 1.3)
        s.text(606, y, t['cut'].format(num(k)), at='start', size=15)
        s.text(606, y + 19, t['cm2'].format(num(potato(k), 2)), at='start', bold=True, size=15)
    s.text(cx, 312, t['paper'], size=15)
    return s


def riddles(t, num):
    s = Sheet(700, 330)
    m = Map(s, 50, 265, 95)
    m.field(0, 0, 2, 2, 'none', 1, GREY, 1.2)
    s.poly([m(0, 0), m(2, 0), m(2, 1), m(1, 1), m(1, 2), m(0, 2)], SIDE, INK, 2.4)
    m.marks((0, 1, 2), (1, 2), num)
    s.text(*m(1.5, 1.45), t['gone'], GREY, size=15)
    s.text(m(1, 0)[0], 315, t['board'], size=15)
    r = Room(s, 285, 195, 78, 100)

    def ring(z):
        w = sqrt(1 - z * z)
        return [r(1 - w, 1 - w, z), r(1 + w, 1 - w, z), r(1 + w, 1 + w, z), r(1 - w, 1 + w, z)]
    for k in range(61):  # first the outline of all slices together, then the same slices without an edge
        s.poly(ring(k / 60), SNOW, INK, 3.6)
    for k in range(61):
        s.poly(ring(k / 60), SNOW, None)
    steps = [k / 24 for k in range(25)]
    for k, colour in ((1, SNOW), (2, SIDE)):  # the south side and the east side
        a, b = [ring(z)[k - 1] for z in steps], [ring(z)[k] for z in reversed(steps)]
        s.poly([*a, *b], colour, INK, 1.8)
    s.line(*ring(1)[3], *ring(.58)[3], INK, 1.8)  # the back ridge, which one can just see over the top
    near = ring(.5)
    s.poly(near, ORANGE, ORANGE, 2, .3)
    s.line(*near[2], near[2][0] + 20, near[2][1], ORANGE, 1.4)
    s.text(near[2][0] + 24, near[2][1] - 4, t['slab'], ORANGE, at='start', bold=True, size=15)
    s.text(near[2][0] + 24, near[2][1] + 16, t['side'], ORANGE, at='start', size=14)
    s.text(r(1, 1)[0], 315, t['tent'], size=15)
    return s


def door(t, num):
    s = Sheet(700, 350)
    u = 125
    for x0, words in ((180, t['squares']), (520, t['rings'])):
        y0 = 155
        if x0 < 300:
            for i in range(-4, 4):
                for j in range(-4, 4):
                    a, b = max(abs(i), abs(i + 1)), max(abs(j), abs(j + 1))
                    if (a - 1)**2 + (b - 1)**2 < 16:
                        s.rect(x0 + i * u / 4, y0 + j * u / 4, u / 4, u / 4, SNOW if a * a + b * b <= 16 else '#f2c79b', GREY, 1)
        else:
            circle(s, x0, y0, u, SNOW, GREY, 1)
            for k, colour in ((0, BLUE), (3, ORANGE)):
                w = [radians(30 * i / 10) for i in range(11)]
                s.poly([(x0 + u * (k + 1) / 4 * cos(a), y0 - u * (k + 1) / 4 * sin(a)) for a in w] + [(x0 + u * k / 4 * cos(a), y0 - u * k / 4 * sin(a)) for a in reversed(w)], colour, INK, 1.4, .6)
            for k in (1, 2, 3):
                circle(s, x0, y0, u * k / 4, 'none', GREY, 1)
            for k in range(12):
                s.line(x0, y0, x0 + u * cos(pi * k / 6), y0 - u * sin(pi * k / 6), GREY, 1)
        circle(s, x0, y0, u, 'none', INK, 2.6)
        s.text(x0, 325, words, bold=True)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((bills, quarter, spud, riddles, door), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
