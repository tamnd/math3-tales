"""The seven pictures of N2 13.2: the field at the stream, its crumbs and its strips, drawn from the numbers of sums.py."""
import sys
from math import cos, pi, sin, sqrt
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit
from fields import FARMER, GRASS, GREEN, WATER, bend, step, vane
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import whole_tiles, wind

TEXT = {
    'en': dict(
        stream='stream, y = x²', hedge='hedge, y = x', walk='the walk', wind='the wind', start='(0, 0)', far='(1, 1)', tile='38 whole tiles', crumb='crumbs',
        slant='one step along the stream', e='dx to the east', n='dy to the north', P='P, the eastward wind', Q='Q, the northward wind',
        gran='grandmother: strips to the north', aunt='aunt: strips to the east', up=['upper end:', 'walked to the west', 'wind 1/4'], low=['lower end:', 'walked to the east', 'wind 1/8'],
        left=['left end:', 'walked to the south', 'wind 1/16'], right=['right end:', 'walked to the north', 'wind 1/4'],
        shapes=['disc', 'triangle', 'field at the stream', 'horseshoe'], rows=['north', 'east'], yes='one piece', no='two pieces',
        road=[('Square tiles', 'crumbs along the stream'), ('A slanting step', 'one east and one north'), ('Strips to the north', 'the half with P'),
              ('Strips to the east', 'the half with Q'), ('Both halves', 'the law, now with a bend'), ('Elementary region', 'the scythe stays down')],
        titles=['A thin field between a bent stream below and a straight hedge above, with small arrows of the wind and the walk round it',
                'The field with 38 square tiles inside. Between the tiles and the edge small pieces stay uncovered',
                'A piece of the stream with one slanting step, and below it a step to the east and a step to the north',
                'The field in strips to the north. The strip at x = 1/2 is dark and has an arrow to the east at its lower end and one to the west at its upper end',
                'The field in strips to the east. The strip at y = 1/4 is dark and has an arrow to the south at its left end and one to the north at its right end',
                'Disc, triangle, the field at the stream and a horseshoe, each cut by one strip to the north and one strip to the east',
                'Six steps: tiles, the slanting step, strips to the north, strips to the east, both halves, elementary region']),
    'vi': dict(
        stream='suối, y = x²', hedge='hàng giậu, y = x', walk='đường đi', wind='gió', start='(0; 0)', far='(1; 1)', tile='38 ô nằm trọn', crumb='mẩu vụn',
        slant='một bước dọc theo suối', e='dx sang đông', n='dy lên bắc', P='P, gió về phía đông', Q='Q, gió về phía bắc',
        gran='bà ngoại: các dải lên bắc', aunt='dì: các dải sang đông', up=['đầu trên:', 'đi về phía tây', 'gió 1/4'], low=['đầu dưới:', 'đi về phía đông', 'gió 1/8'],
        left=['đầu bên trái:', 'đi về phía nam', 'gió 1/16'], right=['đầu bên phải:', 'đi về phía bắc', 'gió 1/4'],
        shapes=['hình tròn', 'tam giác', 'ruộng bên suối', 'móng ngựa'], rows=['lên bắc', 'sang đông'], yes='một mảnh', no='hai mảnh',
        road=[('Những ô vuông', 'mẩu vụn dọc bờ suối'), ('Một bước xiên', 'một sang đông, một lên bắc'), ('Các dải lên bắc', 'nửa của P'),
              ('Các dải sang đông', 'nửa của Q'), ('Cả hai nửa', 'định lý cho bờ cong'), ('Miền đơn giản', 'không phải nhấc lưỡi hái')],
        titles=['Thửa ruộng hẹp giữa con suối cong ở dưới và hàng giậu thẳng ở trên, có các mũi tên nhỏ của gió và đường đi vòng quanh',
                'Thửa ruộng có 38 ô vuông bên trong. Giữa các ô và mép còn những mẩu nhỏ chưa phủ',
                'Một đoạn suối với một bước xiên, bên dưới là một bước sang đông và một bước lên bắc',
                'Thửa ruộng chia thành các dải lên bắc. Dải ở x = 1/2 tô đậm, đầu dưới có mũi tên sang đông, đầu trên có mũi tên sang tây',
                'Thửa ruộng chia thành các dải sang đông. Dải ở y = 1/4 tô đậm, đầu trái có mũi tên xuống nam, đầu phải có mũi tên lên bắc',
                'Hình tròn, tam giác, ruộng bên suối và hình móng ngựa, mỗi hình có một dải lên bắc và một dải sang đông',
                'Sáu bước: ô vuông, bước xiên, dải lên bắc, dải sang đông, cả hai nửa, miền đơn giản']),
}


def stream(p, a=0.0, b=1.0, n=60):
    return [p(a + (b - a) * k / n, (a + (b - a) * k / n) ** 2) for k in range(n + 1)]


def field(s, p, fill=GRASS, water=True):
    """The field, with the water below the stream."""
    if water:
        edge = stream(p)
        s.poly(edge + [(x + 16, y + 26) for x, y in reversed(edge)], fill=WATER)
    s.poly(stream(p) + [p(1, 1)], fill=fill)


def outline(s, p, width=3.5):
    bend(s, stream(p), BLUE, width, (.55,))
    step(s, p(1, 1), p(0, 0), BLUE, width)


def words(s, x, y, lines, at='start', size=15):
    for k, line in enumerate(lines):
        s.text(x, y + 20 * k, line, at=at, size=size, bold=k == 0)


def first(t, num):
    s = Sheet(700, 440)
    p = s.plane(130, 390, 300, (0, 1), (0, 1), grid=False, num=num, names=('x', 'y'))
    field(s, p)
    outline(s, p)
    for x, y in ((.25, .15), (.5, .36), (.7, .58), (.85, .78), (1, 1)):
        vane(s, p, wind, x, y, .15, width=2.4)
    s.text(268, 220, t['hedge'], at='end')
    s.text(395, 348, t['stream'], at='start')
    s.text(456, 112, t['far'], at='start', size=15)
    s.line(530, 180, 562, 180, BLUE, 3.5)
    s.text(572, 185, t['walk'], size=15, at='start')
    s.arrow(530, 210, 562, 210, ORANGE, 2.4)
    s.text(572, 215, t['wind'], size=15, at='start')
    s.add(kit.person(FARMER, 200, 180, .8))
    return s


def second(t, num):
    s = Sheet(700, 400)
    p = Plane(110, 372, 345)
    field(s, p)
    n = 20
    for i, j in whole_tiles(n):
        x, y = p(i / n, (j + 1) / n)
        s.rect(x, y, 345 / n, 345 / n, ORANGE, '#fff', 1.5, opacity=.55)
    s.curve(stream(p), INK, 2)
    s.line(*p(0, 0), *p(1, 1), INK, 2)
    s.add(kit.person('oliver', 190, 190, .9))
    s.rect(500, 200, 18, 18, ORANGE, opacity=.55)
    s.text(528, 215, t['tile'], at='start')
    s.rect(500, 234, 18, 18, GRASS, INK, 1)
    s.text(528, 249, t['crumb'], at='start')
    s.text(p(0, 0)[0] - 8, 390, t['start'], GREY, size=14)
    s.text(p(1, 1)[0] + 10, 34, t['far'], GREY, size=14, at='start')
    return s


def third(t, num):
    s = Sheet(700, 360)
    p = Plane(-150, 420, 620)
    edge = stream(p, .2, .92)
    s.poly(edge + [(700, edge[-1][1]), (700, 360), (edge[0][0], 360)], fill=WATER)
    s.curve(edge, '#7fa9c4', 2.5)
    a, b = p(.55, .3025), p(.78, .6084)
    corner = (b[0], a[1])
    s.arrow(*a, *corner, ORANGE, 4, head=15)
    s.arrow(*corner, *b, GREEN, 4, head=15)
    s.arrow(*a, *b, BLUE, 4.5, head=16)
    for q in (a, b):
        s.dot(*q, INK, 5)
    s.text((a[0] + b[0]) / 2 - 20, (a[1] + b[1]) / 2 - 12, t['slant'], at='end', bold=True)
    s.text((a[0] + corner[0]) / 2, a[1] + 24, t['e'], bold=True)
    s.text((a[0] + corner[0]) / 2, a[1] + 46, t['P'], size=15)
    s.text(corner[0] + 14, (corner[1] + b[1]) / 2, t['n'], bold=True, at='start')
    s.text(corner[0] + 14, (corner[1] + b[1]) / 2 + 22, t['Q'], size=15, at='start')
    return s


def strips(t, num, north):
    s = Sheet(700, 430)
    p = s.plane(190, 376, 320, (0, 1), (0, 1), grid=False, num=num, names=('x', 'y'))
    field(s, p, SAND, water=False)
    n = 16
    for k in range(n):
        a, b = k / n, (k + 1) / n
        m = (a + b) / 2
        if north:
            s.poly([p(a, m * m), p(b, m * m), p(b, m), p(a, m)], fill=GRASS, stroke='#fff', width=1.5)
        else:
            s.poly([p(m, a), p(sqrt(m), a), p(sqrt(m), b), p(m, b)], fill=GRASS, stroke='#fff', width=1.5)
    h = .022
    if north:
        s.poly([p(.5 - h, .25), p(.5 + h, .25), p(.5 + h, .5), p(.5 - h, .5)], fill=GREEN)
    else:
        s.poly([p(.25, .25 - h), p(.5, .25 - h), p(.5, .25 + h), p(.25, .25 + h)], fill=GREEN)
    s.curve(stream(p), BLUE, 2.5)
    s.line(*p(0, 0), *p(1, 1), BLUE, 2.5)
    if north:
        (x0, y0), (x1, y1) = p(.5, .25), p(.5, .5)
        s.arrow(x0 - 30, y0 + 9, x0 + 34, y0 + 9, BLUE, 4, head=14)
        s.arrow(x1 + 30, y1 - 9, x1 - 34, y1 - 9, BLUE, 4, head=14)
        words(s, x1 - 152, y1 - 62, t['up'])
        words(s, x0 + 70, y0 - 2, t['low'])
        s.line(x0, 376, x0, 382, GREY, 1.5)
        s.text(x0, 397, '1/2', GREY, size=14)
    else:
        (x0, y0), (x1, y1) = p(.25, .25), p(.5, .25)
        s.arrow(x0 - 9, y0 - 30, x0 - 9, y0 + 34, BLUE, 4, head=14)
        s.arrow(x1 + 9, y1 + 30, x1 + 9, y1 - 34, BLUE, 4, head=14)
        words(s, 24, y0 - 78, t['left'])
        s.line(104, y0 - 43, x0 - 20, y0 - 12, GREY, 1.5)
        words(s, x1 + 34, y1 + 6, t['right'])
        s.text(180, y0 + 5, '1/4', GREY, at='end', size=14)
    s.text(690, 30, t['gran'] if north else t['aunt'], at='end', bold=True, size=17)
    return s


def fourth(t, num):
    return strips(t, num, True)


def fifth(t, num):
    return strips(t, num, False)


def shape(k, x, y):
    """The four fields in a square of side 1, as lists of points. (x, y) is the corner at the lower left on the sheet, one unit is 120."""
    p = Plane(x, y, 120)
    if k == 0:
        return p, [p(.5 + .5 * cos(pi * i / 40), .5 + .5 * sin(pi * i / 40)) for i in range(80)]
    if k == 1:
        return p, [p(0, 0), p(1, .2), p(.35, 1)]
    if k == 2:
        return p, [*stream(p), p(1, 1)]
    return p, [p(0, 0), p(1, 0), p(1, 1), p(.7, 1), p(.7, .35), p(.3, .35), p(.3, 1), p(0, 1)]


# for each field: the strip to the north (x, from, to) and the pieces of the strip to the east (y, from, to)
CUTS = (((.35, .5 - sqrt(.25 - .0225), .5 + sqrt(.25 - .0225)), ((.65, .5 - sqrt(.25 - .0225), .5 + sqrt(.25 - .0225)),)),
        ((.35, .07, 1), ((.45, .1575, .35 + .65 * .55 / .8),)),
        ((.6, .36, .6), ((.3, .3, sqrt(.3)),)),
        ((.5, 0, .35), ((.7, 0, .3), (.7, .7, 1))))


def sixth(t, num):
    s = Sheet(700, 250)
    for k in range(4):
        p, points = shape(k, 34 + 172 * k, 180)
        s.poly(points, fill=GRASS, stroke=INK, width=2)
        (x, a, b), pieces = CUTS[k]
        s.line(*p(x, a), *p(x, b), BLUE, 6)
        for y, c, d in pieces:
            s.line(*p(c, y), *p(d, y), ORANGE, 6)
        s.text(94 + 172 * k, 42, t['shapes'][k], bold=True)
        for j, (row, colour) in enumerate(zip(t['rows'], (BLUE, ORANGE), strict=True)):
            s.line(16 + 172 * k, 203 + 24 * j, 30 + 172 * k, 203 + 24 * j, colour, 6)
            s.text(38 + 172 * k, 208 + 24 * j, f"{row}: {t['no'] if k == 3 and j else t['yes']}", size=14, at='start')
    return s


def seventh(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


PICTURES = (first, second, third, fourth, fifth, sixth, seventh)


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
