"""The eight pictures of A1 13.3: an umbrella that is lost, four rooms, a band of two, area, and the way back."""
from math import atan2, cos, degrees, hypot, pi, radians, sin

from kit import person
from sheet import BLUE, GREY, INK, ORANGE, PALE, SAND, Sheet, both
from sums import OUT1, OUT2, P1, P2, S1, S2, V1, V2, A, M, go

GRASS = '#7da57a'
FARMER = ('clara', dict(coat='#55753a', hair='#b98a55', h=136))
TEXT = {
    'en': dict(
        comma=', ', broom='the broom', pole='a pole, 5 long', umbrella='the umbrella', nothing='nothing', front='Before the slot', behind='Behind the slot',
        rooms=['1. pulled', '2. lost', '3. reached', '4. never reached'], inn='goes in', out='comes out', first='The first player', second='The second player', whole='The lunch machine',
        arm1='arm of the first', arm2='arm of the second', send1='from the first', send2='from the second', both='together', measure='They measure', send='They send',
        area='area', farmer="farmer's machine", lunch='lunch machine', back=['Last machine', 'Middle machine', 'First machine'], bdo=['turns back', 'divides', 'turns back'],
        right='to the right', left='to the left', road=[('Rank', 'count the σ that are not 0'), ('Four rooms', 'the arms of both crosses'), ('Players', 'pieces σuvᵀ that add up'),
                                                       ('Area', 'multiply all σ'), ('The way back', '1/σ, if no σ is 0')],
        titles=['A flat broom goes into the machine 3 0 / 4 0 and comes out 5 long along (3, 4). The upright umbrella becomes 0',
                'Four lines: (1, 0) and (0, 1) before the slot, (3, 4) and (−4, 3) behind it. Oliver stands on the last one with a basket',
                'Three arrows (1, 0), (1, 1) and (1, 3) go in, and the same arrow (3, 4) comes out',
                'The arrow (1, 0) with its shadows on the two arms, and the two answers (1.5, 4.5) and (1.5, −0.5) that add up to (3, 4)',
                'The matrix 3 0 / 4 5 is the sum of 1.5 1.5 / 4.5 4.5 and 1.5 −1.5 / −0.5 0.5',
                'A small square, a slanted figure of area 15, and a line of area 0',
                'An ellipse goes through three machines in the opposite order and becomes a circle',
                'Five boxes: rank, four rooms, players, area, the way back']),
    'vi': dict(
        comma='; ', broom='cây chổi', pole='cây sào dài 5', umbrella='chiếc ô', nothing='không có gì', front='Phía trước khe', behind='Phía sau khe',
        rooms=['1. được kéo', '2. bị mất', '3. đến được', '4. không đến được'], inn='đi vào', out='đi ra', first='Người thứ nhất', second='Người thứ hai', whole='Máy 3 0 / 4 5',
        arm1='cánh của người thứ nhất', arm2='cánh của người thứ hai', send1='của người thứ nhất', send2='của người thứ hai', both='cộng lại', measure='Hai người đo', send='Hai người gửi ra',
        area='diện tích', farmer='máy của bác nông dân', lunch='máy 3 0 / 4 5', back=['Máy cuối', 'Máy giữa', 'Máy đầu'], bdo=['xoay trở lại', 'chia', 'xoay trở lại'],
        right='sang phải', left='sang trái', road=[('Hạng', 'đếm các σ khác 0'), ('Bốn gian', 'các cánh của hai chữ thập'), ('Nhạc công', 'cộng các phần σuvᵀ'),
                                                   ('Diện tích', 'nhân tất cả các σ'), ('Đường quay về', '1/σ, khi không σ nào bằng 0')],
        titles=['Cây chổi nằm ngang vào máy 3 0 / 4 0 thì ra dài 5 theo hướng (3; 4). Chiếc ô đứng thì thành 0',
                'Bốn đường thẳng: (1; 0) và (0; 1) ở phía trước khe, (3; 4) và (−4; 3) ở phía sau. Oliver ôm rổ đứng trên đường cuối cùng',
                'Ba mũi tên (1; 0), (1; 1) và (1; 3) đi vào, cùng một mũi tên (3; 4) đi ra',
                'Mũi tên (1; 0) với hai hình chiếu trên hai cánh, và hai câu trả lời (1,5; 4,5) và (1,5; −0,5) cộng lại thành (3; 4)',
                'Ma trận 3 0 / 4 5 là tổng của 1,5 1,5 / 4,5 4,5 và 1,5 −1,5 / −0,5 0,5',
                'Một hình vuông nhỏ, một hình bình hành diện tích 15, và một đoạn thẳng diện tích 0',
                'Hình elip đi qua ba cỗ máy theo thứ tự ngược lại và thành hình tròn',
                'Năm ô: hạng, bốn gian, nhạc công, diện tích, đường quay về']),
}


def umbrella(x, y, size=60, tilt=0, colour=BLUE):
    """An open umbrella whose handle ends at (x, y)."""
    k = size / 60
    return (f'<g transform="translate({x} {y}) rotate({tilt}) scale({k})"><path d="M0 -58V-6q0 7 -7 7t-6 -7" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M-32 -34C-30 -66 30 -66 32 -34q-8 -7 -16 0q-8 -7 -16 0q-8 -7 -16 0q-8 -7 -16 0z" fill="{colour}" fill-opacity=".85" stroke="{INK}" stroke-width="1.5"/><path d="M0 -58v-7" stroke="{INK}" stroke-width="3"/></g>')


def broom(x, y, size=60):
    """A broom that lies flat, with its middle at (x, y)."""
    return (f'<g transform="translate({x} {y}) scale({size / 60})"><path d="M-32 0H14" stroke="#8a5a24" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M14 -5L32 -11V11L14 5z" fill="#d9b25a" stroke="#8a5a24" stroke-width="1.5"/></g>')


def machine(s, x, y, plate, w=104, h=92):
    """The iron box with its brass plate. (x, y) is the middle."""
    s.rect(x - w / 2, y - h / 2, w, h, GREY, INK, 2, 8, .25)
    s.rect(x - 32, y - 27, 64, 54, '#e8c766', INK, 1.5, 4)
    for i, row in enumerate(plate):
        for j, v in enumerate(row):
            s.text(x - 14 + 28 * j, y - 5 + 24 * i, v, bold=True, size=17)


def grid(s, x, y, u, xs, ys):
    for i in range(xs[0], xs[1] + 1):
        s.line(x + i * u, y - ys[0] * u, x + i * u, y - ys[1] * u, PALE if i else GREY, 1 if i else 1.5)
    for j in range(ys[0], ys[1] + 1):
        s.line(x + xs[0] * u, y - j * u, x + xs[1] * u, y - j * u, PALE if j else GREY, 1 if j else 1.5)


def ray(s, p, x, y, u, colour, width=4, dash=''):
    s.arrow(x, y, x + p[0] * u, y - p[1] * u, colour, width, dash)


def square(s, p, q, cx, cy, d=10):
    a, b = ((v[0] / hypot(*v) * d, -v[1] / hypot(*v) * d) for v in (p, q))
    s.poly([(cx + a[0], cy + a[1]), (cx + a[0] + b[0], cy + a[1] + b[1]), (cx + b[0], cy + b[1])], stroke=INK, width=1.5, closed=False)


def point(t, num, p):
    return f"({num(p[0])}{t['comma']}{num(p[1])})"


def lost(t, num):
    s = Sheet(700, 370)
    for y, k in ((110, 0), (290, 1)):
        machine(s, 330, y, M)
        s.arrow(228, y, 270, y, INK, 2.5)
        s.arrow(390, y, 432, y, INK, 2.5)
        if k == 0:
            s.add(broom(70, y))
            s.text(70, y + 38, t['broom'], size=15)
            ray(s, (1, 0), 150, y, 34, ORANGE)
        else:
            s.add(umbrella(76, y + 34, 74))
            s.text(70, y + 60, t['umbrella'], size=15)
            ray(s, (0, 1), 166, y + 17, 34, BLUE)
        s.text(166, y + 44, point(t, num, ((1, 0), (0, 1))[k]), bold=True)
    ray(s, (3, 4), 470, 180, 34, ORANGE)
    s.text(588, 90, point(t, num, (3, 4)), at='start', bold=True)
    s.text(588, 114, t['pole'], at='start', size=15)
    s.dot(470, 290, BLUE, 6)
    s.text(490, 288, point(t, num, (0, 0)), at='start', bold=True)
    s.text(490, 312, t['nothing'], at='start', size=15)
    s.line(20, 210, 680, 210, PALE, 1.5)
    return s


def rooms(t, num):
    s = Sheet(700, 370)
    x, y = 130, 200
    s.text(x, 28, t['front'], bold=True)
    s.line(x - 110, y, x + 130, y, ORANGE, 5)
    s.line(x, y - 130, x, y + 130, BLUE, 5, '9 8')
    square(s, (1, 0), (0, 1), x, y, 14)
    s.text(x + 24, y + 24, t['rooms'][0], at='start', bold=True)
    s.text(x + 24, y + 45, point(t, num, (1, 0)), at='start')
    s.text(x + 12, y - 110, t['rooms'][1], at='start', bold=True)
    s.text(x + 12, y - 89, point(t, num, (0, 1)), at='start')
    machine(s, 326, y, M, 90)
    s.arrow(264, y - 26, 278, y - 26, INK, 2.5)
    s.arrow(374, y - 26, 390, y - 26, INK, 2.5)
    x, y = 562, 220
    s.text(x, 28, t['behind'], bold=True)
    s.line(x - 84, y + 112, x + 108, y - 144, ORANGE, 5)
    s.line(x + 100, y + 75, x - 120, y - 90, BLUE, 5, '9 8')
    square(s, (3, 4), (-4, 3), x, y, 14)
    s.text(x + 34, y - 32, t['rooms'][2], at='start', bold=True, size=15)
    s.text(x + 46, y - 11, point(t, num, (3, 4)), at='start')
    s.text(x - 94, y + 18, t['rooms'][3], at='middle', bold=True)
    s.text(x - 94, y + 39, point(t, num, (-4, 3)), at='middle')
    s.add(person('oliver', x - 108, y - 84, .72, 1, -5))
    s.path(f'M{x - 92} {y - 116}h40l-6 24h-28z', '#d9b25a', '#8a5a24', 1.5)
    return s


def three(t, num):
    s, u = Sheet(700, 250), 42
    x, y = 60, 190
    grid(s, x, y, u, (0, 3), (0, 4))
    s.line(x + u, y + 8, x + u, y - 4 * u, INK, 1.5, '5 5')
    for p, c in (((1, 3), BLUE), ((1, 1), GREY), ((1, 0), ORANGE)):
        ray(s, p, x, y, u, c)
        s.text(x + u + 10, y - p[1] * u + (20 if p[1] == 0 else 6), point(t, num, p), at='start', bold=True)
    s.text(x + 1.5 * u, 236, t['inn'], size=15)
    machine(s, 330, 106, M)
    s.arrow(222, 106, 268, 106, INK, 2.5)
    s.arrow(390, 106, 436, 106, INK, 2.5)
    x = 480
    grid(s, x, y, u, (0, 4), (0, 4))
    ray(s, (3, 4), x, y, u, ORANGE, 5)
    s.text(x + 3 * u + 10, y - 4 * u + 16, point(t, num, (3, 4)), at='start', bold=True)
    s.text(x + 2 * u, 236, t['out'], size=15)
    return s


def plates(t, num):
    s, y, w, h = Sheet(700, 190), 62, 66, 48

    def shade(colour):
        return lambda i, j, m=None: (colour, .25)

    for x, m, c, name in ((36, A, GREY, 'whole'), (270, P1, ORANGE, 'first'), (504, P2, BLUE, 'second')):
        s.matrix(x, y, [[num(round(v, 10)) for v in row] for row in m], w, h, shade(c))
        s.text(x + 68, 32, t[name], bold=True)
    s.text(222, y + 56, '=', size=24)
    s.text(456, y + 56, '+', size=24)
    return s


def players(t, num):
    s = Sheet(700, 390)
    x, y, u = 165, 235, 130
    s.text(160, 28, t['measure'], bold=True)
    for v, c in ((V1, ORANGE), (V2, BLUE)):
        s.line(x - v[0] * u * .95, y + v[1] * u * .95, x + v[0] * u, y - v[1] * u, c, 1.5, '6 5')
        s.arrow(x, y, x + v[0] * u, y - v[1] * u, c, 2)
        k = v[0]
        s.line(x, y, x + k * v[0] * u, y - k * v[1] * u, c, 7)
        s.line(x + k * v[0] * u, y - k * v[1] * u, x + u, y, GREY, 1.5, '4 4')
    s.arrow(x, y, x + u, y, INK, 4)
    s.text(x + u + 8, y + 6, point(t, num, (1, 0)), at='start', bold=True)
    s.text(x + 98, y - 96, t['arm1'], at='start', size=14)
    s.text(x - 60, y - 118, t['arm2'], at='middle', size=14)
    s.text(x + 24, y - 44, num(V1[0], 3), at='end', bold=True)
    s.text(x + 22, y + 56, num(V2[0], 3), at='end', bold=True)
    s.arrow(352, 195, 398, 195, INK, 2.5)
    x, y, u = 450, 300, 52
    s.text(x + 90, 28, t['send'], bold=True)
    grid(s, x, y, u, (0, 4), (-1, 5))
    ray(s, OUT1, x, y, u, ORANGE)
    s.arrow(x + OUT1[0] * u, y - OUT1[1] * u, x + 3 * u, y - 4 * u, BLUE, 4)
    ray(s, OUT2, x, y, u, BLUE, 2, '6 5')
    ray(s, (3, 4), x, y, u, INK, 4)
    s.text(x + 1.5 * u - 8, y - 4.5 * u - 13, point(t, num, (1.5, 4.5)), bold=True)
    s.text(x + 1.5 * u + 8, y + .5 * u + 12, point(t, num, (1.5, -.5)), at='start', bold=True)
    s.text(x + 3 * u + 8, y - 4 * u + 4, point(t, num, (3, 4)), at='start', bold=True)
    return s


def areas(t, num):
    s, u = Sheet(700, 330), 26
    s.rect(60, 160, u, u, ORANGE, INK, 2, 0, .5)
    s.text(73, 215, f"{t['area']} 1", bold=True)
    s.arrow(120, 160, 250, 110, INK, 2.5)
    s.text(170, 100, t['lunch'], size=15)
    s.arrow(120, 222, 440, 296, INK, 2.5)
    s.text(200, 280, t['farmer'], size=15)
    x, y = 300, 240
    s.poly([(x, y), (x + 3 * u, y - 4 * u), (x + 3 * u, y - 9 * u + 0), (x, y - 5 * u)], ORANGE, INK, 2, .5)
    s.text(x + 3 * u + 14, 100, f"{t['area']} 15", at='start', bold=True)
    x, y = 490, 312
    s.line(x, y, x + 3 * u, y - 4 * u, ORANGE, 5)
    s.text(x + 3 * u + 24, y - 40, f"{t['area']} 0", at='middle', bold=True)
    return s


def back(t, num):
    s, y, w, h = Sheet(700, 290), 70, 138, 150

    def blob(m, cx, cy, u):
        s.poly([(cx + p[0] * u, cy - p[1] * u) for p in (go(m, (cos(i * pi / 90), sin(i * pi / 90))) for i in range(180))], '#f0d9ae', '#8a5a24', 2)

    blob(A, 45, 145, 12)
    for k, x in enumerate((118, 282, 446)):
        s.rect(x, y, w, h, (BLUE, ORANGE, BLUE)[k], INK, 2, 10, .13)
        for dx in (28, w - 28):
            s.dot(x + dx, y + h + 14, INK, 14)
            s.dot(x + dx, y + h + 14, '#fff', 5)
        cx, cy = x + w / 2, y + 58
        s.text(cx, 30, t['back'][k], bold=True, size=17)
        s.text(cx, 54, t['bdo'][k], size=15)
        if k == 1:
            s.text(cx, cy - 12, f'1/{num(S1, 2)} ≈ {num(1 / S1, 2)}', size=16, bold=True)
            s.text(cx, cy + 20, f'1/{num(S2, 2)} ≈ {num(1 / S2, 2)}', size=16, bold=True)
            s.text(cx, y + 130, 'Σ⁻¹', size=20, bold=True)
        else:
            s.ring(cx, cy, 34, 34, INK, 2, '')
            angle = -degrees(atan2(3, 1)) if k == 0 else 45
            s.line(cx, cy, cx + 30, cy, GREY, 1.5, '4 4')
            s.arrow(cx, cy, cx + 30 * cos(radians(angle)), cy - 30 * sin(radians(angle)), INK, 3)
            s.arc(cx, cy, 16, 0, angle, ORANGE, 2.5)
            s.text(cx + 40, cy + (46 if k == 0 else -26), num(abs(angle), None if k else 1) + '°', size=15, bold=True, at='start' if k else 'middle')
            s.text(cx, y + 130, 'Uᵀ' if k == 0 else 'V', size=20, bold=True)
            s.text(cx, y + h + 54, t['left' if k else 'right'], size=15)
        if k < 2:
            s.arrow(x + w + 4, y + 75, x + 160, y + 75, INK, 2.5)
    s.arrow(80, 145, 114, 145, INK, 2.5)
    s.arrow(588, 145, 616, 145, INK, 2.5)
    blob(((1, 0), (0, 1)), 650, 145, 24)
    s.line(10, y + h + 28, 690, y + h + 28, GREY, 1.5)
    return s


def road(t, num):
    s = Sheet(700, 180)
    for i, (title, line) in enumerate(t['road']):
        x, y = (12 + 236 * i, 14) if i < 3 else (130 + 236 * (i - 3), 98)
        s.rect(x, y, 204, 68, SAND, INK, r=9)
        s.text(x + 102, y + 29, title, bold=True)
        s.text(x + 102, y + 51, line, size=14)
    return s


def draw(lang, t, num):
    pictures = (lost, rooms, three, players, plates, areas, back, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
