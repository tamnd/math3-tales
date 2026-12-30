import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Plane, Sheet, both
from sums import CAUGHT, HIT, ROOT, TURNS, ball, cat, fifth, pancake, pancake_speed

RUST, CAKE, PAN = '#a8492e', '#d9a55b', '#4a4a55'

TEXT = {
    'en': dict(
        still='speed 0', second='time in seconds', high='height in metres',
        cases=['once higher', 'once lower', 'neither'], table='table', floor='floor',
        ball=['The ball', 'corner', 'seconds'], clock=['The station clock', 'jump', 'hours', 'number shown'],
        once=['x⁵ + x − 1', 'never level, one zero'], three=['x³ − 3x', 'three zeros, two level places'],
        steps=[('The pancake', 'speed 0 at the top'), ('The cat', 'one metre, and one metre again'), ('Highest or lowest', 'one of them is inside'),
               ('Rolle’s theorem', 'slope 0 somewhere inside'), ('Three conditions', 'equal ends, no jump, slopes'), ('Counting', 'never level: at most one zero')],
        titles=['The curve of the pancake’s height with the pancake at seven instants and an arrow for its speed at each of them',
                'Three small curves that begin and end at one metre: one goes up, one goes down, one stays level',
                'The height of the cat over four seconds with two level tangents, near 1.03 and near 3.37 seconds',
                'The height of a ball that bounces has a corner at the floor, and the number of a clock falls from 24 to 0',
                'The curve of x to the fifth plus x minus 1 with one zero, and the curve of x cubed minus 3x with three zeros and two level places',
                'The steps of the tale in six boxes']),
    'vi': dict(
        still='vận tốc 0', second='thời gian (giây)', high='độ cao (mét)',
        cases=['có lúc cao hơn', 'chỉ có lúc thấp hơn', 'không cao, không thấp hơn'], table='mặt bàn', floor='sàn',
        ball=['Quả bóng', 'góc nhọn', 'giây'], clock=['Đồng hồ nhà ga', 'chỗ nhảy', 'giờ', 'số hiện ra'],
        once=['x⁵ + x − 1', 'không nằm ngang, một nghiệm'], three=['x³ − 3x', 'ba nghiệm, hai chỗ nằm ngang'],
        steps=[('Cái bánh rán', 'trên cao nhất vận tốc 0'), ('Con mèo', 'một mét, rồi lại một mét'), ('Cao nhất, thấp nhất', 'có một chỗ nằm ở giữa'),
               ('Định lý Rolle', 'ở giữa có độ dốc 0'), ('Ba điều kiện', 'đầu bằng nhau, liền, có dốc'), ('Đếm nghiệm', 'có nhiều nhất một nghiệm')],
        titles=['Đường cong độ cao của cái bánh, có vẽ cái bánh tại bảy thời điểm và mũi tên vận tốc tại mỗi thời điểm',
                'Ba đường cong nhỏ bắt đầu và kết thúc ở một mét: một đường đi lên, một đường đi xuống, một đường nằm ngang',
                'Độ cao của mèo trong bốn giây với hai tiếp tuyến nằm ngang, gần giây 1,03 và giây 3,37',
                'Độ cao của quả bóng nảy có góc nhọn ở sàn, và con số của đồng hồ rơi từ 24 về 0',
                'Đường cong x mũ năm cộng x trừ 1 có một nghiệm, và đường cong x mũ ba trừ 3x có ba nghiệm và hai chỗ nằm ngang',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def axes(s, x0, y0, right, top, xs, ys, p, names, num, digits=None):
    """Two axes from the corner (x0, y0) with the marks xs and ys and the two names."""
    for x in xs:
        a = p(x, 0)[0]
        s.line(a, y0, a, y0 + 5, GREY, 1.5)
        s.text(a, y0 + 22, num(x), GREY, size=14)
    for y in ys:
        b = p(0, y)[1]
        s.line(x0 - 5, b, x0, b, GREY, 1.5)
        s.text(x0 - 10, b + 5, num(y, digits), GREY, at='end', size=14)
    s.arrow(x0, y0, right, y0, GREY, 1.5, head=8)
    s.arrow(x0, y0, x0, top, GREY, 1.5, head=8)
    s.text(right, y0 + 42, names[0], at='end', size=15)
    s.text(x0 + 10, top + 4, names[1], at='start', size=15)


def cake(t, num):
    s = Sheet(700, 390)
    p = Plane(80, 300, 540, 182)
    axes(s, 80, 300, 668, 30, (.2, .4, .5, .6, .8), (.4, .8, 1.2), p, ('', t['high']), num)
    s.text(350, 350, t['second'], size=15)
    s.text(80, 342, 0, GREY, size=14)
    s.text(602, 342, 1, GREY, size=14)
    s.curve([p(k / 100, pancake(k / 100)) for k in range(101)], GREY, 1.5)
    for x in (0, .2, .4, .5, .6, .8, 1):
        a, b = p(x, pancake(x))
        s.add(f'<ellipse cx="{a:.1f}" cy="{b:.1f}" rx="21" ry="6.5" fill="{CAKE}" stroke="{INK}" stroke-width="1.5"/>')
        v = pancake_speed(x)
        if v:
            s.arrow(a, b - 9 if v > 0 else b + 9, a, b - 9 - 13 * v if v > 0 else b + 9 - 13 * v, ORANGE, 3)
            s.text(a + (-9 if x == .4 else 24 if x == .8 else 16 if x == .6 else 9), b - 12 - 6.5 * v if v > 0 else b + 18 - 6.5 * v, num(v), at='end' if x == .4 else 'start', size=15)
    s.text(p(.5, 0)[0], p(0, 1.25)[1] - 16, t['still'], RUST, bold=True, size=17)
    s.path(f'M{p(0, 0)[0] - 30} 309 Q{p(0, 0)[0]} 322 {p(0, 0)[0] + 30} 309', stroke=PAN, width=4)
    s.path(f'M{p(1, 0)[0] - 30} 309 Q{p(1, 0)[0]} 322 {p(1, 0)[0] + 30} 309', stroke=PAN, width=4)
    return s


def three_cases(t, num):
    s = Sheet(700, 250)
    for i in range(3):
        x = 122 + i * 228
        s.rect(x - 106, 16, 212, 180, SAND, r=8)
        s.line(x - 92, 106, x + 92, 106, GREY, 1.5, '5 5')
        shape = [lambda u: 66 * (1 - u * u) * (1 + .5 * u), lambda u: -66 * (1 - u * u) * (1 - .4 * u), lambda u: 0][i]
        pts = [(x + 84 * k / 50, 106 - shape(k / 50)) for k in range(-50, 51)]
        s.curve(pts, BLUE, 3.5)
        if i < 2:
            q = min(pts, key=lambda c: c[1]) if i == 0 else max(pts, key=lambda c: c[1])
            s.line(q[0] - 40, q[1], q[0] + 40, q[1], ORANGE, 3)
            s.dot(*q, INK, 5)
        else:
            s.line(x - 40, 106, x + 40, 106, ORANGE, 4)
        for e in (-84, 84):
            s.dot(x + e, 106, INK, 5)
        s.text(x - 92, 94 if i == 1 else 128, num(1) + ' m', at='start', size=14)
        s.text(x, 224, t['cases'][i], size=15)
    return s


def curtain(t, num):
    s = Sheet(700, 350)
    p = Plane(80, 290, 138, 116)
    for k in range(12):
        s.rect(p(k / 3, 0)[0], 40, 23, 250, '#f3e3df', opacity=.7)
    axes(s, 80, 290, 668, 26, range(5), (0, 1, 2), p, (t['second'], t['high']), num)
    s.line(*p(0, 1), *p(4, 1), GREY, 1.5, '5 5')
    s.text(p(0, 1)[0] + 16, p(0, 1)[1] + 22, t['table'], at='start', size=15)
    s.curve([p(k / 50, cat(k / 50)) for k in range(201)], BLUE, 3.5)
    for c, d in zip(TURNS, (-18, 30), strict=True):
        s.line(p(c, 0)[0] - 70, p(c, cat(c))[1], p(c, 0)[0] + 70, p(c, cat(c))[1], ORANGE, 3)
        s.dot(*p(c, cat(c)), INK, 6)
        s.text(p(c, 0)[0] + (34 if d < 0 else 0), p(c, cat(c))[1] + d, f't ≈ {num(c)}', RUST, bold=True)
    for e in (0, 4):
        s.dot(*p(e, 1), INK, 6)
    s.add(kit.cat(p(4, 0)[0] + 26, p(4, 1)[1] + 2, .62, look=-1))
    return s


def breakers(t, num):
    s = Sheet(700, 320)
    s.text(180, 24, t['ball'][0], bold=True, size=17)
    s.text(530, 24, t['clock'][0], bold=True, size=17)
    p = Plane(70, 260, 560, 170)
    axes(s, 70, 260, 326, 54, (0, .1, .2, .3, .4), (0, .5, 1), p, (t['ball'][2], t['high']), num)
    s.curve([p(k / 200, ball(k / 200)) for k in range(81)], BLUE, 3.5)
    s.dot(*p(0, 1), INK, 6)
    s.dot(*p(CAUGHT, 1), INK, 6)
    s.dot(*p(HIT, 0), RUST, 7)
    s.text(p(HIT, 0)[0], 178, t['ball'][1], RUST, bold=True)
    s.arrow(p(HIT, 0)[0], 186, p(HIT, 0)[0], 246, RUST, 1.5, head=8)
    q = Plane(424, 260, 9.2, 7.4)
    axes(s, 424, 260, 676, 54, (0, 6, 12, 18, 24), (0, 12, 24), q, (t['clock'][2], t['clock'][3]), num)
    s.line(*q(0, 0), *q(23.7, 23.7), BLUE, 3.5)
    s.line(*q(24, 23), *q(24, 1), RUST, 1.5, '5 5')
    s.add(f'<circle cx="{q(24, 24)[0]:.1f}" cy="{q(24, 24)[1]:.1f}" r="5.5" fill="#fff" stroke="{BLUE}" stroke-width="2.5"/>')
    s.dot(*q(0, 0), INK, 6)
    s.dot(*q(24, 0), INK, 6)
    s.text(q(24, 0)[0] - 10, 214, t['clock'][1], RUST, bold=True, at='end')
    return s


def zeros(t, num):
    s = Sheet(700, 330)
    for x0, key, fun, v in ((175, 'once', fifth, 36), (525, 'three', lambda x: x ** 3 - 3 * x, 36)):
        p = Plane(x0, 162, 62, v)
        s.rect(x0 - 155, 36, 310, 252, SAND, r=8)
        s.arrow(x0 - 148, 162, x0 + 148, 162, GREY, 1.5, head=8)
        s.arrow(x0, 284, x0, 44, GREY, 1.5, head=8)
        for n in (-2, -1, 1, 2):
            s.line(p(n, 0)[0], 162, p(n, 0)[0], 167, GREY, 1.5)
            s.text(p(n, 0)[0], 183, num(n), GREY, size=14)
        for n in (-2, 2):
            s.line(x0 - 5, p(0, n)[1], x0, p(0, n)[1], GREY, 1.5)
            s.text(x0 - 9, p(0, n)[1] + 5, num(n), GREY, at='end', size=14)
        s.curve([p(k / 100, fun(k / 100)) for k in range(-220, 221) if -3.25 <= fun(k / 100) <= 3.25], BLUE, 3.5)
        s.text(x0, 26, t[key][0], bold=True, size=17)
        s.text(x0, 314, t[key][1], size=16)
    p = Plane(175, 162, 62, 36)
    s.dot(*p(ROOT, 0), INK, 6)
    s.text(p(ROOT, 0)[0] + 24, 152, num(ROOT, 4), at='start', bold=True, size=15)
    p = Plane(525, 162, 62, 36)
    for x in (-3 ** .5, 0, 3 ** .5):
        s.dot(*p(x, 0), INK, 6)
    for x, y in ((-1, 2), (1, -2)):
        s.line(p(x, y)[0] - 42, p(x, y)[1], p(x, y)[0] + 42, p(x, y)[1], ORANGE, 3)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=212)
    return s


PICTURES = [cake, three_cases, curtain, breakers, zeros, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
