"""The eight pictures of A1 1.5: the umbrella, the map, the side view, four cases, a path, two ways to hold a plane, the roof, the way."""
from math import cos, hypot, radians, sin

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import FLY_A, FLY_B, FOOT, GAP, LAMP, NORMAL, ROOF, START, STEP, A, B, at, minus, size

SKY, HILL, GLASS, SHADE = '#cfe3f0', '#b9c99a', '#bcdcea', '#555555'
TEXT = {
    'en': dict(
        c=',', d='.', east='km to the east', north='km to the north', high='height in km', plane='aeroplane', gap='1 km', only='The axis of the heights is stretched.', minutes='minutes',
        cases=[('They cross', 'one common point'), ('Parallel', 'no common point'), ('The same line', 'all points common'), ('Skew', 'no common point')],
        path='x + 2y = 7', two='two pens', one='one pencil', lamp='lamp', roof='roof', side='seen from the side', dist='distance', points='x, y and z in metres',
        road=[('A line', 'a point and an arrow'), ('Two lines', 'cross, parallel, skew'), ('An equation', 'and its normal'), ('A plane', 'two pens or one pencil'), ('A distance', 'along the normal')],
        titles=['Oliver stands on a tree stump with a saucepan on his head and an umbrella, and two white trails cross above the observatory', 'The map of two flight lines: both go through (24, 10), A after 2 minutes and B after 3 minutes',
                'From the side, A flies at 9 kilometres and B at 10 kilometres above the same place of the map', 'Four small pictures: two lines that cross, two parallel lines, one line with two names, a road under a bridge',
                'The line x + 2y = 7 with the step (2, -1) and the normal (1, 2) at a right angle', 'A sheet with two pens in it, and a sheet with a pencil that stands upright on it',
                'The glass roof through three points on the axes, with a lamp above it, and the distance 0.71 metres along the normal', 'Five steps: a line, two lines, an equation, a plane, a distance']),
    'vi': dict(
        c=';', d=',', east='km về phía đông', north='km về phía bắc', high='độ cao (km)', plane='máy bay', gap='1 km', only='Trục độ cao vẽ giãn ra cho dễ nhìn.', minutes='phút',
        cases=[('Cắt nhau', 'một điểm chung'), ('Song song', 'không có điểm chung'), ('Trùng nhau', 'mọi điểm đều chung'), ('Chéo nhau', 'không có điểm chung')],
        path='x + 2y = 7', two='hai cây bút mực', one='một cây bút chì', lamp='đèn', roof='mái kính', side='nhìn từ bên cạnh', dist='khoảng cách', points='x, y và z tính bằng mét',
        road=[('Đường thẳng', 'một điểm, một mũi tên'), ('Hai đường', 'cắt, song song, chéo'), ('Phương trình', 'và pháp tuyến'), ('Mặt phẳng', 'bút mực hoặc bút chì'), ('Khoảng cách', 'theo pháp tuyến')],
        titles=['Oliver đứng trên gốc cây cụt, đầu đội nồi, tay cầm ô, hai vệt trắng cắt nhau phía trên đài thiên văn', 'Bản đồ hai đường bay: cả hai đi qua (24; 10), A sau 2 phút và B sau 3 phút',
                'Nhìn từ bên cạnh, A bay ở độ cao 9 kilômét và B ở 10 kilômét phía trên cùng một chỗ của bản đồ', 'Bốn hình nhỏ: hai đường cắt nhau, hai đường song song, một đường có hai tên, con đường dưới cây cầu',
                'Đường thẳng x + 2y = 7 với bước (2; -1) và vector pháp tuyến (1; 2) vuông góc với nó', 'Một tờ giấy có hai cây bút mực nằm trong, và một tờ giấy có cây bút chì đứng vuông góc trên đó',
                'Mái kính đi qua ba điểm trên ba trục, ngọn đèn phía trên, và khoảng cách 0,71 mét theo pháp tuyến', 'Năm bước: đường thẳng, hai đường, phương trình, mặt phẳng, khoảng cách']),
}


def pair(t, v):
    return '(' + (t['c'] + ' ').join(str(x).replace('-', '−') for x in v) + ')'


def corner(s, x, y, a, b, k=13):
    """A right angle at (x, y); a and b are the directions of its sides in degrees, seen on the sheet."""
    p, q = (k * cos(radians(a)), -k * sin(radians(a))), (k * cos(radians(b)), -k * sin(radians(b)))
    s.poly([(x + p[0], y + p[1]), (x + p[0] + q[0], y + p[1] + q[1]), (x + q[0], y + q[1])], stroke=INK, width=1.5, closed=False)


def umbrella(t, num):
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, SKY)
    for x1, y1, x2, y2 in ((90, 150, 520, 40), (170, 24, 600, 138)):
        s.line(x1, y1, x2, y2, '#ffffff', 9)
        k = hypot(x2 - x1, y2 - y1)
        c, d = (x2 - x1) / k, (y2 - y1) / k
        s.poly([(x2 + 34 * c, y2 + 34 * d), (x2 - 6 * d, y2 + 6 * c), (x2 + 6 * d, y2 - 6 * c)], '#ffffff', INK, 1.5)
        for w in (-1, 1):
            s.poly([(x2 + 18 * c, y2 + 18 * d), (x2 + 2 * c - 24 * w * d, y2 + 2 * d + 24 * w * c), (x2 + 8 * c, y2 + 8 * d)], '#ffffff', INK, 1.5)
    s.path('M0 330Q190 296 360 304T700 322V420H0Z', HILL)
    s.rect(500, 238, 116, 82, SAND, INK, 2)
    s.path('M494 238A64 58 0 0 1 622 238Z', '#c7ccd1', INK, 2)
    s.poly([(552, 184), (566, 181), (574, 238), (556, 238)], '#4a5560')
    s.rect(545, 276, 26, 44, '#9a7b4f', INK, 1.5)
    s.path('M218 378L226 334H274L284 378Z', '#8a6a45', INK, 2)
    s.add(f'<ellipse cx="250" cy="334" rx="24" ry="7" fill="#d9bd8c" stroke="{INK}" stroke-width="1.5"/>')
    s.add(kit.person('oliver', 250, 336, .9, 1, 60))
    # the saucepan sits on the hair, which is 118 * .9 above the feet
    s.path('M228 236H272V216Q250 208 228 216Z', '#7d8790', INK, 2)
    s.line(228, 224, 196, 218, '#7d8790', 6)
    s.line(270, 262, 316, 176, INK, 3)
    s.path('M268 172Q290 120 356 158Q350 164 338 168Q326 162 312 174Q296 160 268 172Z', ORANGE, INK, 2)
    s.add(kit.person('alice', 390, 372, .9, -1, 10), kit.person('abel', 460, 386, .9, -1))
    return s


def the_map(t, num):
    s = Sheet(700, 556)
    p = s.plane(90, 260, 10.4, (0, 50), (-26, 22), grid=False, numbers=False, num=num)
    for x in (12, 24, 36, 48):
        s.line(*p(x, -.6), *p(x, .6), INK, 1.5)
        s.text(p(x, 0)[0] + (0 if x != 12 else 14), p(x, 0)[1] + 20, x, size=14)
    for y in (-20, -10, 10, 20):
        s.line(*p(-.6, y), *p(.6, y), INK, 1.5)
        s.text(p(0, y)[0] - 12, p(0, y)[1] + 5, num(y), at='end', size=14)
    s.text(690, p(0, 0)[1] + 42, t['east'], at='end', size=15)
    s.text(104, 28, t['north'], at='start', size=15)
    x, y = p(24, 10)
    s.ring(x, y, 17, 17, INK, 2, '4 4')
    s.text(x - 20, y - 16, pair(t, (24, 10)), at='end', bold=True, size=17)
    for q, v, colour, side in ((A, FLY_A, BLUE, 1), (B, FLY_B, ORANGE, -1)):
        s.line(*p(*q[:2]), *p(*at(q, v, 4)[:2]), colour, 3)
        for k in range(5):
            a, b = p(*at(q, v, k)[:2])
            s.dot(a, b, colour, 6)
            if side == 1:
                s.text(a + (14 if k == 2 else 4), b + (34 if k == 2 else 24), k, colour, bold=True) if k else s.text(a + 16, b - 12, k, colour, bold=True)
            else:
                s.text(a + (18 if k == 3 else 16), b + (-20 if k == 3 else 8), k, colour, at='start', bold=True)
    e, f = p(48, 20)
    s.text(e, f - 14, f"{t['plane']} A", BLUE, bold=True)
    e, f = p(29, 22)
    s.text(e - 14, f + 2, f"{t['plane']} B", ORANGE, at='end', bold=True)
    return s


def from_side(t, num):
    s = Sheet(700, 310)

    def p(x, z):
        return 100 + 11 * x, 60 + 100 * (10 - z)
    s.line(100, 24, 100, 230, INK, 1.8)
    s.line(100, 230, 680, 230, INK, 1.8)
    s.line(92, 218, 108, 206, INK, 1.8)
    s.line(92, 210, 108, 198, INK, 1.8)
    s.text(112, 30, t['high'], at='start', size=15)
    s.text(680, 272, t['east'], at='end', size=15)
    for z in (9, 10):
        s.text(86, p(0, z)[1] + 5, z, at='end')
    for x in (0, 12, 24, 36, 48):
        s.line(p(x, 9)[0], 226, p(x, 9)[0], 234, INK, 1.5)
        s.text(p(x, 9)[0], 252, x, size=14)
    x = p(24, 9)[0]
    s.line(x, 68, x, 152, INK, 2, '5 5')
    s.text(x - 10, 116, t['gap'], at='end', bold=True)
    for q, v, colour, name in ((A, FLY_A, BLUE, 'A'), (B, FLY_B, ORANGE, 'B')):
        z = q[2]
        s.line(*p(q[0], z), *p(q[0] + 4 * v[0], z), colour, 3)
        for k in range(5):
            a, b = p(q[0] + k * v[0], z)
            s.dot(a, b, colour, 6)
            s.text(a + (10 if a < 110 else 0), b + (24 if name == 'A' else -13), k, colour, bold=True)
        a, b = p(q[0] + 4 * v[0], z)
        s.text(*((a - 4, b - 14, f"{t['plane']} {name}") if name == 'A' else (a + 14, b + 6, f"{t['plane']} {name}")), colour, at='end' if name == 'A' else 'start', bold=True)
    s.text(100, 298, t['only'], at='start', size=15)
    return s


def cases(t, num):
    s = Sheet(700, 250)
    for i, (word, more) in enumerate(t['cases']):
        x = 12 + 173 * i
        s.rect(x, 12, 157, 160, PALE, INK, 1.2, 8)
        m = x + 78
        if i == 0:
            s.line(x + 22, 140, x + 135, 50, BLUE, 4)
            s.line(x + 22, 60, x + 135, 130, ORANGE, 4)
            # the common point of both
            u = (140 - 60) / (90 / 113 + 70 / 113)
            s.dot(x + 22 + u, 140 - u * 90 / 113, INK, 6)
        elif i == 1:
            s.line(x + 22, 120, x + 120, 40, BLUE, 4)
            s.line(x + 42, 150, x + 140, 70, ORANGE, 4)
        elif i == 2:
            s.line(x + 22, 140, x + 135, 48, BLUE, 9)
            s.line(x + 22, 140, x + 135, 48, ORANGE, 4, '12 10')
        else:
            s.poly([(x + 30, 160), (x + 74, 160), (x + 108, 30), (x + 92, 30)], '#e2d3ad')
            s.line(x + 52, 158, x + 100, 34, BLUE, 4)
            for u in (24, 128):
                s.rect(x + u, 92, 10, 58, '#9a9a94')
            s.poly([(x + 10, 80), (x + 150, 80), (x + 150, 96), (x + 10, 96)], '#c4c4bd', INK, 1.2)
            s.line(x + 10, 85, x + 150, 85, ORANGE, 4)
        s.text(m, 200, word, bold=True)
        s.text(m, 224, more, size=14)
    return s


def path(t, num):
    s = Sheet(700, 370)
    p = s.plane(130, 320, 66, (-1, 7), (0, 4), num=num, names=('x', 'y'))
    s.line(*p(-.6, 3.8), *p(7.2, -.1), GREY, 7)
    a = at(START, STEP, 0)
    s.arrow(*p(*a), *p(*at(START, STEP, 1)), BLUE, 4, head=15)
    foot = at(START, STEP, 2)
    s.arrow(*p(*foot), *p(foot[0] + NORMAL[0], foot[1] + NORMAL[1]), ORANGE, 4, head=15)
    corner(s, *p(*foot), 63.43, 153.43, 14)
    s.dot(*p(*a), INK, 6)
    s.dot(*p(*foot), INK, 6)
    s.text(p(*a)[0] + 8, p(*a)[1] - 14, pair(t, a), at='start', bold=True)
    s.text(p(*foot)[0] - 6, p(*foot)[1] + 26, pair(t, foot), at='end', bold=True)
    s.text(p(2.2, 2.4)[0] + 14, p(2.2, 2.4)[1] - 10, 'v = ' + pair(t, STEP), BLUE, at='start', bold=True, size=17)
    s.text(p(6, 3)[0] + 10, p(6, 3)[1] - 2, 'n = ' + pair(t, NORMAL), ORANGE, at='start', bold=True, size=17)
    s.text(p(6.6, .2)[0] + 10, p(6.6, .2)[1] - 18, t['path'], at='start', bold=True)
    return s


def hold(t, num):
    s = Sheet(700, 300)
    for x, name in ((20, 'two'), (370, 'one')):
        s.poly([(x, 224), (x + 220, 224), (x + 310, 116), (x + 90, 116)], '#fffdf6', INK, 2)
        s.text(x + 150, 270, t[name], bold=True, size=17)
        m, n = x + 118, 184
        if name == 'two':
            s.arrow(m, n, m + 104, n, BLUE, 7, head=18)
            s.arrow(m, n, m + 42, n - 50, ORANGE, 7, head=18)
            s.text(m + 112, n + 6, 'u', BLUE, at='start', bold=True, size=18)
            s.text(m + 52, n - 44, 'v', ORANGE, at='start', bold=True, size=18)
        else:
            for a, b in ((92, 0), (38, -45), (-62, 18)):
                s.arrow(m + 30, n, m + 30 + a, n + b, GREY, 3, head=12)
            s.poly([(m + 30, n), (m + 23, n - 20), (m + 37, n - 20)], '#e9c79a', INK, 1.5)
            s.rect(m + 23, n - 124, 14, 104, ORANGE, INK, 1.5)
            s.rect(m + 23, n - 134, 14, 11, '#e7a0a0', INK, 1.5)
            s.poly([(m + 37, n - 12), (m + 53, n - 12), (m + 53, n)], stroke=INK, width=1.5, closed=False)
            s.text(m + 50, n - 100, 'n', ORANGE, at='start', bold=True, size=18)
            m += 30
        s.dot(m, n, INK, 6)
        s.text(m - 12, n + 24, 'p', bold=True, size=18)
    return s


def roof(t, num):
    s, u = Sheet(700, 370), 88

    def p(x, y, z):
        return 160 + u * y - .5 * u * x, 190 - 1.25 * u * z + .42 * u * x
    for e, name in (((3.5, 0, 0), 'x'), ((0, 2.45, 0), 'y'), ((0, 0, 1.4), 'z')):
        s.arrow(*p(0, 0, 0), *p(*e), INK, 1.8, head=9)
        a, b = p(*e)
        s.text(a + (-12 if name != 'y' else 12), b + 6, name, italic=True)
    s.poly([p(*q) for q in ROOF], GLASS, BLUE, 2.5, .72)
    # the pole goes straight up from the glass, where z = 1/6
    s.line(*p(1, 1, 1 / 6), *p(*LAMP), '#8a6a45', 5)
    s.line(*p(*LAMP), *p(*FOOT), ORANGE, 4)
    s.dot(*p(*FOOT), INK, 4)
    s.dot(*p(*LAMP), '#e0b400', 9)
    s.text(p(*LAMP)[0] + 16, p(*LAMP)[1] - 10, f"{t['lamp']} {pair(t, LAMP)}", at='start', bold=True)
    for q, dx, dy, side in zip(ROOF, (14, 0, 14), (20, 26, -4), ('start', 'middle', 'start'), strict=True):
        s.dot(*p(*q), BLUE, 5)
        s.text(p(*q)[0] + dx, p(*q)[1] + dy, pair(t, q), BLUE, at=side, bold=True, size=15)
    s.text(190, 354, t['points'], size=15)
    # the side view keeps true lengths: 105 for one metre, in the plane of the lamp, its foot and (3, 0, 0)
    k, x, y, a = 105, 405, 262, 16
    long = hypot(*minus(FOOT, ROOF[0]))
    assert abs(hypot(long, GAP) - size(minus(LAMP, ROOF[0]))) < 1e-9
    c, d = cos(radians(a)), sin(radians(a))

    def q(m, n):
        return x + k * (m * c - n * d), y - k * (m * d + n * c)
    s.line(*q(-.25, 0), *q(2.7, 0), GLASS, 12)
    s.line(*q(-.25, 0), *q(2.7, 0), BLUE, 2.5)
    s.arrow(*q(0, 0), *q(long, GAP), GREY, 3, '7 5', head=13)
    s.line(*q(long, 0), *q(long, GAP), ORANGE, 5)
    corner(s, *q(long, 0), a + 90, a + 180, 13)
    s.dot(*q(long, GAP), '#e0b400', 9)
    s.dot(*q(0, 0), BLUE, 5)
    s.text(q(0, 0)[0] + 2, q(0, 0)[1] + 28, pair(t, ROOF[0]), BLUE, bold=True, size=15)
    s.text(q(long, GAP)[0], q(long, GAP)[1] - 16, t['lamp'], bold=True)
    s.text(q(1.0, GAP / 2)[0] - 6, q(1.0, GAP / 2)[1] - 14, pair(t, minus(LAMP, ROOF[0])), SHADE, bold=True, size=15)
    s.text(q(long, .3)[0] + 10, q(long, .3)[1] + 2, '5/7', ORANGE, at='start', bold=True, size=18)
    s.text(q(1.3, 0)[0] + 6, q(1.3, 0)[1] + 30, t['roof'], BLUE, bold=True)
    s.text(540, 354, t['side'], size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (umbrella, the_map, from_side, cases, path, hold, roof, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
