"""The eight pictures of G1 11.5: the washed chart, two charts of one road, the half of a strip, four houses, a square in a strip, the chart for 5, switches."""
from math import atan, degrees, radians, tan

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import BLOCKS, HOUSES, NEXT_DOOR

BAIRE = ('dealer', dict(coat='#4b6b62', hair='#4a3a2c'))

TEXT = {
    'en': dict(
        wide='nearer than 1', narrow='nearer than 1/2', near='near to x', ground='nearer than 1 km', scope='nearer than 10°', side='near = side by side', block='near = same block',
        strip='nearer than 0.2', stops=['1/2', '3/4', '7/8'], first='all stops from 1/2 on', third='all stops from 7/8 on', five='divided by 5', more='divided by 25',
        regions=['region 1', 'region 1/2', 'region 1/3'], dots='and so on', left='on no list', off='off', on='on',
        boxes=[('Ruler', ['How far is it', 'from x to y?']), ('Strips', ['uniformly continuous', 'Cauchy filter', 'complete']), ('Open sets', ['continuous', 'arriving', 'compact'])],
        lost=['forgets', 'forgets'], what=['the numbers', 'to compare places'],
        titles=['A cloth on a line with two strips along the diagonal and a vertical slice above x, and Baire beside it',
                'Two charts. On the left a strip of the same width everywhere, on the right a strip that becomes wider and wider',
                'A wide strip with a narrow strip inside. A staircase goes from the diagonal at x to y and to z, and the point (x, z) lies in the wide strip',
                'Two tables with four rows and four columns, on the left three diagonals are coloured, on the right two blocks of two by two',
                'A strip along the diagonal and two squares on the diagonal. The large one sticks out of the strip and the small one lies inside',
                'A square of fifty times fifty cells with many parallel lines in the direction of the diagonal',
                'A row of switches, three lists that contain some of them, and one switch that is on no list',
                'Three boxes: ruler, strips, open sets, with two arrows from left to right']),
    'vi': dict(
        wide='cách nhau dưới 1', narrow='cách nhau dưới 1/2', near='ở gần x', ground='cách nhau dưới 1 km', scope='cách nhau dưới 10°', side='gần = sát vách', block='gần = cùng khu',
        strip='cách nhau dưới 0,2', stops=['1/2', '3/4', '7/8'], first='mọi chặng kể từ 1/2', third='mọi chặng kể từ 7/8', five='chia hết cho 5', more='chia hết cho 25',
        regions=['vùng 1', 'vùng 1/2', 'vùng 1/3'], dots='và cứ thế', left='không có trong danh sách nào', off='tắt', on='bật',
        boxes=[('Thước', ['Từ x tới y', 'bao xa?']), ('Dải', ['liên tục đều', 'bộ lọc Cauchy', 'đầy đủ']), ('Tập mở', ['liên tục', 'tới nơi', 'compact'])],
        lost=['quên mất', 'quên mất'], what=['các con số', 'cách so hai nơi'],
        titles=['Tấm vải trên dây phơi có hai dải dọc theo đường chéo và một lát cắt đứng phía trên x, bên cạnh là ông Baire',
                'Hai tấm bảng. Bên trái là dải rộng như nhau ở mọi chỗ, bên phải là dải càng lúc càng rộng',
                'Một dải rộng, bên trong có dải hẹp. Bậc thang đi từ đường chéo ở x tới y rồi tới z, và điểm (x; z) nằm trong dải rộng',
                'Hai bảng bốn hàng bốn cột, bên trái tô ba đường chéo, bên phải tô hai khu hai nhân hai',
                'Một dải dọc theo đường chéo và hai hình vuông trên đường chéo. Hình lớn thò ra ngoài dải, hình nhỏ nằm gọn bên trong',
                'Hình vuông năm mươi nhân năm mươi ô với nhiều đường song song theo hướng đường chéo',
                'Một hàng công tắc, ba danh sách chứa vài công tắc, và một công tắc không có trong danh sách nào',
                'Ba ô: thước, dải, tập mở, với hai mũi tên từ trái sang phải']),
}


def strip(s, p, end, w, opacity, start=0):
    """All pairs in the square from start to end that are nearer than w."""
    a, b = start, end
    s.poly([p(a, a), p(a, a + w), p(b - w, b), p(b, b), p(b, b - w), p(a + w, a)], ORANGE, opacity=opacity)
    s.line(*p(a, a + w), *p(b - w, b), ORANGE, 2, '6 5')
    s.line(*p(a + w, a), *p(b, b - w), ORANGE, 2, '6 5')


def key(s, x, y, rows):
    for k, (opacity, words) in enumerate(rows):
        s.rect(x, y + 32 * k, 26, 18, ORANGE, ORANGE, 1.5, r=2, opacity=opacity)
        s.text(x + 36, y + 14 + 32 * k, words, at='start', size=15)


def cloth(t, num):
    s = Sheet(700, 370)
    s.curve([(10, 26), (190, 34), (380, 34), (690, 22)], GREY, 2)
    s.rect(76, 40, 290, 306, SAND, r=3)
    for x in (100, 342):
        s.rect(x - 4, 24, 8, 26, SAND, INK, 1.5, r=2)
    p = s.plane(92, 318, 64, (0, 4), (0, 4), grid=False, numbers=False)
    strip(s, p, 4, 1, .16)
    strip(s, p, 4, .5, .28)
    s.line(*p(0, 0), *p(4, 4), INK, 1.8)
    s.line(*p(2.4, 0), *p(2.4, 1.4), GREY, 1.4, '4 4')
    s.line(*p(2.4, 1.4), *p(2.4, 3.4), BLUE, 5)
    s.text(p(2.4, 0)[0], 338, 'x', bold=True)
    s.text(364, 338, 'x', GREY, size=15, italic=True)
    s.text(82, 62, 'y', GREY, size=15, italic=True)
    key(s, 410, 70, [(.16, t['wide']), (.45, t['narrow'])])
    s.rect(410, 134, 26, 6, BLUE, r=1)
    s.text(446, 142, t['near'], at='start', size=15)
    s.add(kit.person(BAIRE, 520, 318, .95, -1))
    return s


def two(t, num):
    s = Sheet(700, 360)
    for k, x0 in enumerate((44, 392)):
        p = s.plane(x0, 300, 43, (0, 6), (0, 6), num=num)
        if k:
            up = [(v / 50, tan(radians(degrees(atan(v / 50)) + 10))) for v in range(301) if degrees(atan(v / 50)) < 79]
            up = [(a, b) for a, b in up if b <= 6]
            top = tan(radians(degrees(atan(6)) - 10))
            up.append((top, 6))
            s.poly([p(0, 0), *(p(a, b) for a, b in up), p(6, 6), *(p(b, a) for a, b in reversed(up))], ORANGE, opacity=.22)
            for edge in (up, [(b, a) for a, b in up]):
                s.path('M' + 'L'.join('{:.1f} {:.1f}'.format(*p(*q)) for q in edge), stroke=ORANGE, extra='stroke-dasharray="6 5"')
            s.line(*p(0, 0), *p(6, 6), INK, 1.8)
        else:
            strip(s, p, 6, 1, .22)
            s.line(*p(0, 0), *p(6, 6), INK, 1.8)
        s.text(x0 + 129, 348, t['scope' if k else 'ground'], bold=True, size=15)
    return s


def half(t, num):
    s = Sheet(700, 340)
    p = s.plane(60, 296, 128, (0, 2), (0, 2), grid=False, numbers=False)
    strip(s, p, 2, 1, .14)
    strip(s, p, 2, .5, .28)
    s.line(*p(0, 0), *p(2, 2), INK, 1.8)
    x, y, z = .55, 1, 1.42
    for v, name in ((x, 'x'), (y, 'y'), (z, 'z')):
        s.text(p(v, 0)[0], 316, name, bold=True)
        s.text(46, p(0, v)[1] + 5, name, bold=True)
        s.line(*p(v, 0), *p(v, v), GREY, 1, '3 4')
        s.line(*p(0, v), *p(v, v), GREY, 1, '3 4')
        s.dot(*p(v, v), INK, 4)
    s.arrow(*p(x, x), p(x, y)[0], p(x, y)[1] + 5, BLUE, 2.5)
    s.arrow(*p(x, y), p(y, y)[0] - 4, p(y, y)[1], BLUE, 2.5)
    s.arrow(*p(y, y), p(y, z)[0], p(y, z)[1] + 5, BLUE, 2.5)
    for q in ((x, y), (y, z)):
        s.dot(*p(*q), BLUE, 5.5)
    s.dot(*p(x, z), ORANGE, 7)
    key(s, 380, 54, [(.14, t['wide']), (.45, t['narrow'])])
    s.dot(393, 136, BLUE, 5.5)
    s.text(416, 141, '(x, y), (y, z)' if num(.5) == '0.5' else '(x; y), (y; z)', at='start', size=15)
    s.dot(393, 164, ORANGE, 7)
    s.text(416, 169, '(x, z)' if num(.5) == '0.5' else '(x; z)', at='start', size=15)
    X = lambda v: 330 + 200 * v
    s.line(400, 262, 660, 262, INK, 2)
    for v, name in ((x, 'x'), (y, 'y'), (z, 'z')):
        s.dot(X(v), 262, INK, 5)
        s.text(X(v), 288, name, bold=True)
    for a, b in ((x, y), (y, z)):
        s.path(f'M{X(a)} 254Q{(X(a) + X(b)) / 2} 214 {X(b)} 254', stroke=BLUE, width=2.5)
    s.path(f'M{X(x)} 252Q{(X(x) + X(z)) / 2} 150 {X(z)} 252', stroke=ORANGE, width=2.5)
    return s


def houses(t, num):
    s = Sheet(700, 330)
    c = 56
    for k, (chart, name) in enumerate(((NEXT_DOOR, t['side']), (BLOCKS, t['block']))):
        x0, y0 = 70 + 350 * k, 260
        for a in HOUSES:
            s.text(x0 + (a - .5) * c, y0 + 22, str(a), bold=True)
            s.text(x0 - 16, y0 - (a - .5) * c + 6, str(a), bold=True)
            for b in HOUSES:
                x, y = x0 + (a - 1) * c, y0 - b * c
                s.rect(x, y, c, c, ORANGE if (a, b) in chart else 'none', GREY, 1.2, r=0, opacity=.55 if a == b else .28)
        s.text(x0 + 2 * c, 316, name, bold=True, size=15)
        if not k:
            m = lambda a, b: (x0 + (a - .5) * c, y0 - (b - .5) * c)
            s.arrow(*m(1, 1), *m(1, 2), BLUE, 2.5)
            s.arrow(*m(1, 2), *m(2, 2), BLUE, 2.5)
            s.arrow(*m(2, 2), *m(2, 3), BLUE, 2.5)
            u, v = m(1, 3)
            s.line(u - 12, v - 12, u + 12, v + 12, INK, 3.5)
            s.line(u - 12, v + 12, u + 12, v - 12, INK, 3.5)
    return s


def square(t, num):
    s = Sheet(700, 370)
    x0, y0, u = 70, 320, 520
    p = lambda a, b: (x0 + (a - .45) * u, y0 - (b - .45) * u)
    s.rect(*p(.45, 1), .55 * u, .55 * u, stroke=GREY, width=1.2, r=0)
    strip(s, p, 1, .2, .22, .45)
    s.line(*p(.45, .45), *p(1, 1), INK, 1.8)
    for start, colour in ((.5, INK), (.875, BLUE)):
        x, y = p(start, 1)
        s.rect(x, y, (1 - start) * u, (1 - start) * u, colour if start > .6 else 'none', colour, 2.5, r=0, opacity=.2)
    for n in range(1, 8):
        v = 1 - .5**n
        s.dot(*p(v, v), INK, 4.5 if n < 5 else 3)
        if n < 4:
            s.text(p(v, 0)[0], 342, t['stops'][n - 1], size=14)
            s.line(p(v, 0)[0], 318, p(v, 0)[0], 324, GREY, 1.5)
            s.text(60, p(0, v)[1] + 5, t['stops'][n - 1], size=14, at='end')
    s.text(p(1, 0)[0] + 2, 342, '1', size=14)
    s.text(60, p(0, 1)[1] + 5, '1', size=14, at='end')
    key(s, 420, 70, [(.22, t['strip'])])
    s.rect(420, 108, 26, 26, stroke=INK, width=2.5, r=0)
    s.text(456, 127, t['first'], at='start', size=15)
    s.rect(420, 150, 26, 26, BLUE, BLUE, 2.5, r=0, opacity=.2)
    s.text(456, 169, t['third'], at='start', size=15)
    s.add(kit.person('alice', 520, 330, .85, -1))
    return s


def fives(t, num):
    s = Sheet(700, 370)
    x0, y0, c = 60, 330, 6.2
    s.rect(x0, y0 - 50 * c, 50 * c, 50 * c, stroke=GREY, width=1, r=0)
    for d in range(-45, 50, 5):
        a, b = max(0, -d), min(50, 50 - d)
        s.add(''.join(f'<rect x="{x0 + x * c:.1f}" y="{y0 - (x + d + 1) * c:.1f}" width="{c}" height="{c}" fill="{INK if d % 25 == 0 else ORANGE}" fill-opacity="{.85 if d % 25 == 0 else .6}"/>' for x in range(a, b)))
    for v in (0, 10, 20, 30, 40):
        s.text(x0 + (v + .5) * c, y0 + 20, str(v), GREY, size=14)
        s.text(x0 - 8, y0 - (v + .5) * c + 5, str(v), GREY, size=14, at='end')
    s.text(x0 + 50 * c + 14, y0 + 20, 'x', GREY, size=15, italic=True)
    s.text(x0 - 12, y0 - 50 * c - 2, 'y', GREY, size=15, italic=True)
    for k, (colour, o, words) in enumerate(((ORANGE, .6, 'five'), (INK, .85, 'more'))):
        s.rect(410, 60 + 34 * k, 20, 20, colour, r=0, opacity=o)
        s.text(442, 76 + 34 * k, f'y \u2212 x {t[words]}', at='start', size=15)
    s.add(kit.person('oliver', 500, 320, .9, -1))
    return s


def switches(t, num):
    s = Sheet(700, 270)
    lists = ((1, 4), (2, 4, 9), (0, 6, 10))
    out, X = 7, lambda k: 150 + 42 * k
    for k in range(13):
        x, on = X(k), k == out
        s.rect(x - 11, 30, 22, 44, ORANGE if on else PALE, INK, 1.8, r=5, opacity=.8 if on else 1)
        s.add(f'<circle cx="{x}" cy="{42 if on else 62}" r="7" fill="{INK}"/>')
    s.text(X(out), 20, t['on'], bold=True, size=14)
    s.text(118, 57, t['off'], size=14, at='end')
    for k, (row, name) in enumerate(zip(lists, t['regions'], strict=True)):
        y = 108 + 36 * k
        s.text(118, y + 5, name, at='end', size=15)
        s.line(X(0) - 10, y, X(12) + 10, y, PALE, 1.5)
        for m in row:
            s.dot(X(m), y, BLUE, 7)
    s.text(X(3) + 21, 216, t['dots'], GREY, size=14)
    s.line(X(out), 80, X(out), 226, ORANGE, 2, '5 5')
    s.text(X(out), 248, t['left'], bold=True, size=15)
    return s


def way(t, num):
    s = Sheet(700, 190)
    for k, (title, lines) in enumerate(t['boxes']):
        x = 8 + 262 * k
        s.rect(x, 24, 160, 142, SAND, INK, r=9)
        s.text(x + 80, 56, title, bold=True)
        for m, words in enumerate(lines):
            s.text(x + 80, 88 + 26 * m, words, size=15)
        if k < 2:
            s.arrow(x + 165, 95, x + 257, 95, INK, 2)
            s.text(x + 211, 78, t['lost'][k], size=14)
            for m, words in enumerate(t['what'][k].split(' ', 1) if k == 0 else t['what'][k].rsplit(' ', 1)):
                s.text(x + 211, 118 + 18 * m, words, size=14)
    return s


def draw(lang, t, num):
    for i, make in enumerate((cloth, two, half, houses, square, fives, switches, way)):
        make(t, num).save(f'0{i + 1}', lang, t['titles'][i])


both(draw, TEXT)
