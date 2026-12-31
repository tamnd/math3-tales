import os
import sys
from math import sin

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import cubic, cubic_slope, pair

RUST, GLASS, WALL = '#a8492e', '#d5e6ee', '#f7f2e6'

TEXT = {
    'en': dict(
        mat='mat', sill='window sill', stove='stove', plate='the plate', metres='metres from the mat', hours='time of day', chord='chord: 3 m in 1 hour',
        tangent='the same slope', missing='page missing', zero='slope 0', way='way in metres', minutes='minutes', gap='200 m',
        same=['Same speed', 'the gap is constant'], cubes=['Slope 3x²', 'moved up or down'], climbs='climbs', falls='falls', sign='slope',
        seconds='seconds', left='metres to the left', right='metres to the right', here='he can be here', never='not here',
        steps=[('The book', 'slope 0 at each instant'), ('Two places?', 'then a slope is not 0'), ('The missing page', 'one interval in one piece'),
               ('Same slope', 'the gap is constant'), ('The sign', 'plus is up, minus is down'), ('The bound', '8 m/s for 5 s, 40 m')],
        titles=['The room of the court with Euclid on the mat before the stove and an empty plate on the window sill three metres away',
                'A possible way of the cat from 0 to 3 metres between ten and eleven, its chord, and a tangent that is parallel to the chord',
                'The distance from the mat: 0 until a quarter past ten, 3 metres from half past ten, and a gap between the two',
                'Two curves of ways that always differ by 200 metres, and five curves of x cubed moved up and down with the point 1, 2 on one of them',
                'The curve with a top at minus 1 and a bottom at 3, and below it the signs plus, minus, plus of its slope',
                'The places that a cat can reach in five seconds make a wedge from 0 to 40 metres on both sides',
                'The steps of the tale in six boxes']),
    'vi': dict(
        mat='tấm thảm', sill='bậu cửa sổ', stove='lò sưởi', plate='cái đĩa', metres='cách thảm (mét)', hours='giờ', chord='dây cung: 3 m trong 1 giờ',
        tangent='dốc bằng dây cung', missing='mất trang', zero='độ dốc 0', way='quãng đường (mét)', minutes='phút', gap='200 m',
        same=['Cùng vận tốc', 'độ chênh không đổi'], cubes=['Độ dốc 3x²', 'dời lên hoặc dời xuống'], climbs='đi lên', falls='đi xuống', sign='dấu',
        seconds='giây', left='mét về bên trái', right='mét về bên phải', here='mèo có thể ở đây', never='không ở đây',
        steps=[('Quyển sổ', 'thời điểm nào cũng dốc 0'), ('Hai chỗ khác nhau?', 'thì có lúc dốc khác 0'), ('Trang bị mất', 'một khoảng liền một mảnh'),
               ('Cùng độ dốc', 'độ chênh không đổi'), ('Xét dấu', 'cộng thì lên, trừ thì xuống'), ('Mức chặn', '8 m/s trong 5 s, 40 m')],
        titles=['Phòng xử với mèo Euclid trên tấm thảm trước lò sưởi và cái đĩa không trên bậu cửa sổ cách đó ba mét',
                'Một đường đi có thể có của mèo từ 0 đến 3 mét giữa mười giờ và mười một giờ, dây cung, và một tiếp tuyến song song với dây cung',
                'Khoảng cách đến tấm thảm: bằng 0 đến mười giờ mười lăm, bằng 3 mét từ mười giờ ba mươi, ở giữa là chỗ trống',
                'Hai đường cong quãng đường luôn hơn kém nhau 200 mét, và năm đường cong x mũ ba dời lên dời xuống, một đường đi qua điểm 1, 2',
                'Đường cong có đỉnh tại trừ 1 và đáy tại 3, ở dưới là các dấu cộng, trừ, cộng của độ dốc',
                'Những chỗ mèo có thể tới trong năm giây tạo thành một cái nêm từ 0 đến 40 mét về cả hai bên',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def court(t, num):
    s = Sheet(700, 300)
    s.rect(0, 0, 700, 236, WALL)
    s.rect(0, 236, 700, 64, '#d9c3a0')
    s.rect(60, 90, 92, 146, '#5a5a60', INK, 1.5, 6)
    s.rect(76, 150, 60, 44, '#e2822e', INK, 1.5, 4)
    s.rect(94, 0, 24, 90, '#5a5a60')
    s.text(106, 128, t['stove'], '#fff', size=15)
    s.rect(500, 36, 140, 122, GLASS, INK, 2.5)
    s.line(570, 36, 570, 158, INK, 2.5)
    s.line(500, 97, 640, 97, INK, 2.5)
    s.rect(486, 158, 168, 12, '#b08a5b', INK, 1.5)
    s.add(f'<ellipse cx="560" cy="155" rx="34" ry="6" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
    s.text(560, 192, t['sill'], bold=True)
    s.add(f'<ellipse cx="220" cy="248" rx="66" ry="11" fill="{RUST}" fill-opacity=".55"/>')
    s.add(kit.cat(220, 246, 1))
    s.dot(220 + 8, 246 - 34, '#e9b93c', 4.5)
    s.text(220, 288, t['mat'], bold=True)
    s.line(560, 200, 560, 262, GREY, 1.5, '4 5')
    s.size(296, 262, 560, 262, '', gap=2)
    s.text(428, 254, '3 m', bold=True)
    s.rect(388, 178, 74, 8, '#b08a5b', INK, 1.2)
    for x in (396, 454):
        s.line(x, 186, x, 240, '#8a6a42', 5)
    s.rect(404, 171, 36, 7, '#fff', INK, 1.2)
    s.add(kit.person('alice', 352, 240, .95, look=1, arm=5))
    return s


def suppose(t, num):
    s = Sheet(700, 320)
    p = Plane(100, 270, 480, 72)

    def way(u):
        return 3 * (3 * u * u - 2 * u ** 3)
    s.arrow(100, 270, 668, 270, GREY, 1.5, head=8)
    s.arrow(100, 270, 100, 26, GREY, 1.5, head=8)
    s.text(110, 30, t['metres'], at='start', size=15)
    s.text(668, 310, t['hours'], at='end', size=15)
    for y in range(4):
        s.text(88, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
        s.line(95, p(0, y)[1], 100, p(0, y)[1], GREY, 1.5)
    s.text(100, 292, '10:00', GREY, size=14)
    s.text(p(1, 0)[0], 292, '11:00', GREY, size=14)
    s.line(*p(0, 0), *p(1, 3), INK, 2.5, '8 6')
    c = (1 - 3 ** -.5) / 2  # where 18 u (1 - u) = 3
    s.line(*p(c - .17, way(c) - .51), *p(c + .25, way(c) + .75), ORANGE, 3)
    s.curve([p(k / 100, way(k / 100)) for k in range(101)], BLUE, 3.5)
    for u in (0, c, 1):
        s.dot(*p(u, way(u)), INK, 6)
    s.text(p(.5, 0)[0] - 8, p(0, 1.95)[1], t['chord'], at='end', size=16)
    s.text(p(c, 0)[0] + 104, 240, t['tangent'], at='start', size=16)
    return s


def torn(t, num):
    s = Sheet(700, 310)
    p = Plane(90, 250, 220, 56)
    s.rect(p(1.25, 0)[0], 50, 55, 200, PALE, opacity=.8)
    s.arrow(90, 250, 668, 250, GREY, 1.5, head=8)
    s.arrow(90, 250, 90, 34, GREY, 1.5, head=8)
    s.text(100, 38, t['metres'], at='start', size=15)
    s.text(668, 294, t['hours'], at='end', size=15)
    for y in (0, 1, 2, 3):
        s.text(78, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
        s.line(85, p(0, y)[1], 90, p(0, y)[1], GREY, 1.5)
    for u, w in ((0, '9:00'), (1.25, '10:15'), (1.5, '10:30'), (2.5, '11:30')):
        s.text(p(u, 0)[0] + (-10 if u == 1.25 else 10 if u == 1.5 else 0), 272, w, GREY, size=14)
        s.line(p(u, 0)[0], 250, p(u, 0)[0], 255, GREY, 1.5)
    s.line(*p(0, 0), *p(1.25, 0), BLUE, 5)
    s.line(*p(1.5, 3), *p(2.5, 3), BLUE, 5)
    for u, y in ((0, 0), (1.25, 0), (1.5, 3), (2.5, 3)):
        s.dot(*p(u, y), INK, 6)
    s.text(p(.85, 0)[0], 234, t['zero'], size=16)
    s.text(p(2.2, 0)[0], p(0, 3)[1] - 14, t['zero'], size=16)
    s.text(p(1.375, 0)[0], 160, '?', RUST, bold=True, size=34)
    s.text(p(1.25, 0)[0] - 12, 130, t['missing'], RUST, at='end', bold=True)
    s.add(kit.cat(p(.4, 0)[0], 246, .7))
    s.add(kit.cat(p(1.75, 0)[0], p(0, 3)[1] - 4, .7, look=-1))
    return s


def brothers(t, num):
    s = Sheet(700, 370)
    s.text(180, 26, t['same'][0], bold=True, size=17)
    s.text(530, 26, t['cubes'][0], bold=True, size=17)
    p = Plane(76, 310, 24, .106)
    for y in (0, 1000, 2000):
        s.text(66, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
        s.line(71, p(0, y)[1], 76, p(0, y)[1], GREY, 1.5)
    for x in (0, 5, 10):
        s.text(p(x, 0)[0], 332, num(x), GREY, size=14)
    s.arrow(76, 310, 338, 310, GREY, 1.5, head=8)
    s.arrow(76, 310, 76, 54, GREY, 1.5, head=8)
    s.text(86, 58, t['way'], at='start', size=15)
    s.text(338, 300, t['minutes'], at='end', size=15)
    for d, colour in ((0, BLUE), (200, ORANGE)):
        s.curve([p(k / 10, pair(k / 10) + d) for k in range(101)], colour, 3.5)
    for x in (2, 5, 9):
        s.line(*p(x, pair(x)), *p(x, pair(x) + 200), INK, 2)
        s.text(p(x, 0)[0] + 9, p(0, pair(x) + 60)[1] + 14, t['gap'], at='start', size=14)
    s.text(180, 358, t['same'][1], size=16)
    q = Plane(530, 220, 84, 38)
    s.arrow(400, 220, 672, 220, GREY, 1.5, head=8)
    s.arrow(530, 316, 530, 50, GREY, 1.5, head=8)
    for c in (-1, 0, 1, 2):
        s.curve([q(k / 50, (k / 50) ** 3 + c) for k in range(-70, 71) if -2.4 < (k / 50) ** 3 + c < 4.2], BLUE if c == 1 else GREY, 3.8 if c == 1 else 2)
    s.dot(*q(1, 2), ORANGE, 7)
    s.line(*q(1, 0), *q(1, 2), GREY, 1.5, '4 5')
    s.line(*q(0, 2), *q(1, 2), GREY, 1.5, '4 5')
    s.text(q(0, 2)[0] - 9, q(0, 2)[1] - 6, num(2), INK, at='end', bold=True, size=15)
    s.text(q(1, 0)[0] + 13, 238, num(1), GREY, size=14)
    s.text(530, 358, t['cubes'][1], size=16)
    return s


def signs(t, num):
    s = Sheet(700, 400)
    p = Plane(282, 130, 66, 11)
    s.arrow(60, 130, 672, 130, GREY, 1.5, head=8)
    s.arrow(282, 300, 282, 28, GREY, 1.5, head=8)
    for x in (-3, -2, -1, 1, 2, 3, 4, 5):
        s.line(p(x, 0)[0], 130, p(x, 0)[0], 135, GREY, 1.5)
        if x not in (-3, -1):
            s.text(p(x, 0)[0] - (6 if x == -2 else 0), 121 if x == -2 else 150, num(x), GREY, size=14)
    s.text(p(-1, 0)[0], 150, num(-1), GREY, size=14)
    s.line(p(-1, 0)[0], 156, p(-1, 0)[0], 322, GREY, 1.5, '4 5')
    s.line(p(3, 0)[0], 240, p(3, 0)[0], 322, GREY, 1.5, '4 5')
    pieces = [(-3.3, -1, BLUE), (-1, 3, RUST), (3, 5.35, BLUE)]
    for a, b, colour in pieces:
        s.curve([p(a + (b - a) * k / 80, cubic(a + (b - a) * k / 80)) for k in range(81)], colour, 3.8)
    for x in (-1, 3):
        y = p(x, cubic(x))[1]
        s.line(p(x, 0)[0] - 40, y, p(x, 0)[0] + 40, y, ORANGE, 3)
        s.dot(p(x, 0)[0], y, INK, 6)
    s.text(p(-1, 0)[0] - 10, p(0, 5 / 3)[1] - 14, '(−1; 5/3)' if num(.5) == '0,5' else '(−1, 5/3)', size=15)
    s.text(p(3, 0)[0] + 20, p(0, -9)[1] + 24, '(3; −9)' if num(.5) == '0,5' else '(3, −9)', at='start', size=15)
    s.text(50, 350, t['sign'], at='end', size=15)
    for (a, b, colour), sign, word in zip(pieces, ('+', '−', '+'), ('climbs', 'falls', 'climbs'), strict=True):
        assert (cubic_slope((a + b) / 2) > 0) == (sign == '+')
        x1, x2 = p(a, 0)[0] + 3, p(b, 0)[0] - 3
        s.rect(x1, 326, x2 - x1, 38, colour, r=5, opacity=.18)
        s.text((x1 + x2) / 2, 354, sign, bold=True, size=24)
        s.text((x1 + x2) / 2, 386, t[word], size=16)
    return s


def wedge(t, num):
    s = Sheet(700, 320)
    p = Plane(130, 160, 98, 2.9)
    s.poly([p(0, 0), p(5, -40), p(5, 40)], BLUE, None, opacity=.18)
    for side in (-40, 40):
        s.line(*p(0, 0), *p(5, side), BLUE, 3)
    s.arrow(130, 160, 672, 160, GREY, 1.5, head=8)
    s.line(130, 290, 130, 30, GREY, 1.5)
    for x in (-40, -20, 0, 20, 40):
        s.line(125, p(0, x)[1], 130, p(0, x)[1], GREY, 1.5)
        if x:
            s.text(120, p(0, x)[1] + 5, num(abs(x)), GREY, at='end', size=14)
    s.curve([p(k / 40, 6 * sin(1.2 * k / 40)) for k in range(201)], ORANGE, 3)  # its slope is 7.2 at most
    s.dot(*p(5, 6 * sin(6)), ORANGE, 6)
    for y in (1, 2, 3, 4, 5):
        s.line(p(y, 0)[0], 160, p(y, 0)[0], 165, GREY, 1.5)
        s.text(p(y, 0)[0], 182, num(y), GREY, size=14)
    s.text(672, 146, t['seconds'], at='end', size=15)
    s.text(140, 34, t['left'], at='start', size=15)
    s.text(140, 298, t['right'], at='start', size=15)
    s.text(p(3.9, 0)[0], p(0, 16)[1], t['here'], size=16)
    s.text(p(1.4, 0)[0], p(0, 28)[1], t['never'], size=16)
    s.add(kit.cat(84, 172, .6))
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=206)
    return s


PICTURES = [court, suppose, torn, brothers, signs, wedge, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
