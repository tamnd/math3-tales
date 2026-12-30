"""The six pictures of T1 4.2: the path in the fog, the table in even and odd, the ways home, the steps of two, the slate."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import SEVEN, SUMS, TWO

SHE = ('nell', dict(coat='#a9772a', hair='#c9c5bd'))
STONE, MARSH = '#efece4', '#c9b98f'
EVEN, ODD = '#cfe0f2', '#f6d3b0'
TEXT = {
    'en': dict(
        marsh='marsh', far='far half', near='near half', bell='bell', kitchen='kitchen', gate='gate',
        head=['walk', 'strokes', 'way home', 'muddy', 'sum'], all='all', even='even', odd='odd',
        walks='walk', home='way home', clean='clean', muddy='muddy', stop='stops at', silent='no stroke', two='steps of 2',
        x='walk', y='strokes', line='height 7k/11',
        road=[('Five walks', 'steps of 7, half the way'), ('Mud', 'counts the far half'), ('Ways home', '1 to 5, shuffled'),
              ('Bell', 'counts full rounds'), ('Even or odd', 'mud + bell is even'), ('Dots', 'below a line')],
        titles=['A round path of eleven stones in the fog. A bell hangs over stone 0, and stones 6 to 10 lie in a marsh. Oliver walks. Alice with a brush and Quennadom stand by the house',
                'A table with the five walks. The cells are blue for even and orange for odd numbers. The first and the last cell of each row have the same colour',
                'Five arrows from the walks 1 to 5 to the ways home 4, 3, 1, 5, 2. The arrows of the walks 1, 3 and 4 are orange',
                'A path of eleven stones with five walks to the stones 2, 4, 6, 8 and 10. The last three are in the marsh, and no walk reaches stone 0 again',
                'Dots below a slanted line: none above 1, one above 2 and 3, two above 4, three above 5',
                'Six steps: five walks, mud, ways home, bell, even or odd, dots']),
    'vi': dict(
        marsh='đầm lầy', far='nửa xa', near='nửa gần', bell='chuông', kitchen='bếp', gate='cổng',
        head=['chuyến', 'tiếng chuông', 'đường về', 'lấm bùn', 'tổng'], all='tất cả', even='chẵn', odd='lẻ',
        walks='chuyến', home='đường về', clean='sạch', muddy='lấm bùn', stop='dừng ở', silent='chuông không kêu', two='bước dài 2',
        x='chuyến', y='tiếng chuông', line='độ cao 7k/11',
        road=[('Năm chuyến đi', 'bước dài 7, đi một nửa'), ('Bùn', 'đếm nửa xa'), ('Đường về', 'từ 1 đến 5, xáo thứ tự'),
              ('Chuông', 'đếm số vòng'), ('Chẵn hay lẻ', 'bùn + chuông là số chẵn'), ('Những chấm', 'dưới một đường xiên')],
        titles=['Con đường tròn mười một phiến đá trong sương. Chuông treo trên phiến 0, các phiến 6 đến 10 nằm trong đầm lầy. Oliver đang đi. Alice cầm bàn chải và bà Quennadom đứng cạnh nhà',
                'Bảng năm chuyến đi. Ô xanh là số chẵn, ô cam là số lẻ. Ô đầu và ô cuối của mỗi hàng cùng màu',
                'Năm mũi tên nối các chuyến từ 1 đến 5 với các đường về 4, 3, 1, 5, 2. Mũi tên của chuyến 1, 3 và 4 màu cam',
                'Con đường mười một phiến đá với năm chuyến đi tới các phiến 2, 4, 6, 8 và 10. Ba phiến cuối ở trong đầm lầy, không chuyến nào trở lại phiến 0',
                'Các chấm nằm dưới một đường xiên: trên 1 không có, trên 2 và 3 có một, trên 4 có hai, trên 5 có ba',
                'Sáu bước: năm chuyến đi, bùn, đường về, chuông, chẵn hay lẻ, những chấm']),
}


def at(x, y, r, k, n):
    a = radians(360 * k / n)
    return x + r * sin(a), y - r * cos(a)


def path(s, x, y, r, t, marked=(), wide=34):
    """The path of eleven stones with its marsh on the far half."""
    s.path('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in [at(x, y, r + wide, 5.5 + i / 8, 11) for i in range(41)] + [at(x, y, r - wide, 10.5 - i / 8, 11) for i in range(41)]) + 'Z',
           MARSH, opacity=.55)
    s.ring(x, y, r, colour=GREY, dash='')
    for k in range(11):
        p = at(x, y, r, k, 11)
        fill = '#fff' if k not in marked else ORANGE if k > 5 else BLUE
        s.add(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="17" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
        s.text(p[0], p[1] + 5.5, k, '#fff' if k in marked else INK, bold=True)


def bell(s, x, y):
    s.path(f'M{x - 26} {y + 48}V{y - 22}H{x + 26}V{y + 48}', stroke='#8a6a45', width=5)
    s.path(f'M{x - 13} {y + 8}C{x - 11} {y - 16} {x + 11} {y - 16} {x + 13} {y + 8}L{x + 17} {y + 14}H{x - 17}Z', '#d9a941', INK, 1.5)
    s.dot(x, y + 18, INK, 4)


def fog(t, num):
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#eef2f0')
    x, y, r = 235, 218, 128
    path(s, x, y, r, t)
    bell(s, x, y - r - 40)
    s.text(x + 44, y - r - 38, t['bell'], at='start', size=15)
    s.text(x - r - 40, y - r + 4, t['marsh'], size=16, italic=True)
    s.text(x - 44, y + 36, t['far'], size=15)
    s.text(x + 50, y + 36, t['near'], size=15)
    s.line(x, y - 62, x, y + 104, GREY, 1.5, '5 5')
    for cx, cy, rx in ((90, 372, 130), (300, 384, 150), (420, 60, 70), (60, 40, 80)):
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="22" fill="#fff" opacity=".85"/>')
    s.add(kit.person('oliver', 402, 256, .8, -1))
    s.rect(500, 176, 170, 144, '#e8d9bd', INK, 2)
    s.poly([(484, 178), (585, 104), (686, 178)], '#a8593a', INK, 2)
    s.rect(598, 206, 56, 50, '#fdf3cf', INK, 2)
    s.text(626, 282, t['kitchen'], size=15)
    s.rect(516, 218, 60, 102, '#7a5a3c', INK, 2)
    s.add(kit.person('alice', 546, 330, .84, -1, 10))
    s.rect(498, 268, 18, 8, '#b98a55', INK, 1)
    s.add('<clipPath id="w"><rect x="599" y="207" width="54" height="48"/></clipPath><g clip-path="url(#w)">' + kit.person(SHE, 624, 330, .82, -1) + '</g>')
    s.rect(598, 206, 56, 50, 'none', INK, 2)
    return s


def parity(t, num):
    s, xs = Sheet(700, 382), (20, 172, 304, 436, 580)
    w = 100

    def cell(x, y, v, bold=False):
        s.rect(x, y, w, 36, EVEN if v % 2 == 0 else ODD, GREY if not bold else INK, 1.5, 6)
        s.text(x + w / 2, y + 24, f"{v}  {t['even'] if v % 2 == 0 else t['odd']}", size=15, bold=bold)
    for x, words in zip(xs, t['head'], strict=True):
        s.text(x + w / 2, 28, words, size=16, bold=True)
    rows = [*SUMS, tuple(sum(c) for c in zip(*SUMS, strict=True))]
    for i, row in enumerate(rows):
        y = 44 + i * 46 + (14 if i == 5 else 0)
        for j, (x, v) in enumerate(zip(xs, row, strict=True)):
            cell(x, y, v, j in (0, 4) or i == 5)
        for x, sign in ((288, '+'), (420, '+'), (558, '=')):
            s.text(x, y + 25, sign, size=18, bold=True)
    s.line(20, 281, 680, 281, INK, 2)
    s.text(70, 358, '1 + 2 + 3 + 4 + 5', size=15)
    s.path('M222 342V348H486V342', stroke=INK, width=1.5)
    s.text(354, 366, '7 + 3 = 10', size=15)
    return s


def shuffle(t, num):
    s = Sheet(700, 236)
    for k in range(1, 6):
        x = 150 + k * 90
        for y in (56, 180):
            s.add(f'<circle cx="{x}" cy="{y}" r="19" fill="{SAND}" stroke="{INK}" stroke-width="1.5"/>')
            s.text(x, y + 6, k, size=17, bold=True)
    for k, _, _, _, d, m in SEVEN:
        x1, x2 = 150 + k * 90, 150 + d * 90
        u = hypot(x2 - x1, 124)
        c, d = 22 * (x2 - x1) / u, 22 * 124 / u
        s.arrow(x1 + c, 56 + d, x2 - c, 180 - d, ORANGE if m else BLUE, 3.5 if m else 2.5)
    s.text(196, 62, t['walks'], at='end', bold=True)
    s.text(196, 186, t['home'], at='end', bold=True)
    for x, c, words in ((250, ORANGE, t['muddy']), (430, BLUE, t['clean'])):
        s.line(x, 219, x + 34, 219, c, 3.5)
        s.text(x + 44, 224, words, at='start', size=15)
    return s


def two(t, num):
    s = Sheet(700, 330)
    x, y, r = 250, 178, 112
    path(s, x, y, r, t, [w[3] for w in TWO], 28)
    bell(s, x, y - r - 34)
    s.text(x + 40, y - r - 32, t['silent'], at='start', size=15)
    for i, w in enumerate(TWO):
        rad = 78 - 12 * i
        s.curve([at(x, y, rad, j / 6, 11) for j in range(6 * w[3] - 1)], ORANGE if w[5] else BLUE, 2.5)
        s.arrow(*at(x, y, rad, w[3] - .5, 11), *at(x, y, rad, w[3], 11), ORANGE if w[5] else BLUE, 2.5, head=9)
    s.text(x - r - 34, y - r + 10, t['marsh'], size=16, italic=True)
    s.text(560, 100, t['two'], size=17, bold=True)
    for i, w in enumerate(TWO):
        yy = 132 + 30 * i
        s.line(470, yy - 5, 496, yy - 5, ORANGE if w[5] else BLUE, 4)
        s.text(506, yy, f"{t['stop']} {w[3]}: {t['muddy'] if w[5] else t['clean']}", at='start')
    return s


def slate(t, num):
    s = Sheet(700, 330)
    p = s.plane(170, 276, 74, (0, 6), (0, 3), names=(t['x'], t['y']), num=num)
    s.line(*p(0, 0), *p(5.4, 5.4 * 7 / 11), INK, 2.5)
    s.text(p(5.4, 0)[0] + 10, p(0, 5.4 * 7 / 11)[1] + 6, t['line'], at='start', size=15)
    for k, _, strokes, *_ in SEVEN:
        for j in range(1, strokes + 1):
            s.dot(*p(k, j), BLUE, 9)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for k, make in enumerate((fog, parity, shuffle, two, slate, road)):
        make(t, num).save(f'{k + 1:02d}', lang, t['titles'][k])


both(draw, TEXT)
