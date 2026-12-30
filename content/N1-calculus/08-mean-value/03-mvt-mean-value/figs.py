import os
import sys
from fractions import Fraction as F
from math import sqrt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..'] * 4, 'figs'))
import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import DRIVE, EIGHTEEN, east, gap, north, speed

RUST, LAKE, SNOW = '#a8492e', '#cfe3ec', '#eef3f5'

TEXT = {
    'en': dict(
        upper='upper post', lower='lower post', first='10:00', last='10:30', way='9 km of road', none='nobody saw anything here', lake='lake',
        gap='metres ahead', behind='metres behind', minutes='minutes after ten', speed='speed in km/h', mean='18', ahead='gap in metres',
        chord='chord, slope 1/2', tangent='tangent at 1, slope 1/2', curve='√x',
        north='km north', east='km east', door='door', bench='bench', crow='line of the crow', walk='1.25 hours',
        steps=[('Two stamps', '9 km in half an hour, 18'), ('The even sledge', 'the gap is 0 at both ends'), ('Rolle', 'the gap is level once'),
               ('Mean value theorem', 'tangent as steep as the chord'), ('An unknown c', 'but its limits are known'), ('Cauchy', 'one instant for two')],
        titles=['A road along a lake with an upper post and a lower post, two stamps with 10:00 and 10:30, and a sledge between them',
                'Three possible lines for the gap between the two sledges. Each one begins and ends at 0 and is level somewhere',
                'Above, the speed of Oliver over thirty minutes with four instants at 18. Below, the gap between him and the even sledge',
                'The curve of the root from 0 to 4 with its chord and with the tangent at 1 that is parallel to it',
                'The curved walk of the judge from her door to the bench, the straight line of the crow, and her direction after 1.25 hours',
                'The steps of the tale in six boxes']),
    'vi': dict(
        upper='trạm trên', lower='trạm dưới', first='10 giờ', last='10 giờ 30', way='9 km đường', none='khúc này không ai trông thấy gì', lake='hồ',
        gap='ở trước (mét)', behind='ở sau (mét)', minutes='số phút sau mười giờ', speed='vận tốc (km/h)', mean='18', ahead='độ chênh (mét)',
        chord='dây cung, hệ số góc 1/2', tangent='tiếp tuyến tại 1, hệ số góc 1/2', curve='√x',
        north='km về phía bắc', east='km về phía đông', door='cửa nhà', bench='ghế băng', crow='đường chim bay', walk='1,25 giờ',
        steps=[('Hai dấu đóng', '9 km trong nửa giờ, 18'), ('Chiếc xe chạy đều', 'độ chênh hai đầu bằng 0'), ('Rolle', 'có lúc độ chênh nằm ngang'),
               ('Giá trị trung bình', 'tiếp tuyến dốc như dây cung'), ('Chẳng biết c', 'nhưng biết hai mức chặn'), ('Cauchy', 'một thời điểm cho hai')],
        titles=['Con đường ven hồ có trạm trên và trạm dưới, hai dấu đóng ghi 10 giờ và 10 giờ 30, và chiếc xe trượt ở giữa',
                'Ba đường có thể có của độ chênh giữa hai xe. Đường nào cũng bắt đầu và kết thúc ở 0 và có chỗ nằm ngang',
                'Ở trên là vận tốc của Oliver trong ba mươi phút với bốn thời điểm bằng 18. Ở dưới là độ chênh giữa cậu và chiếc xe chạy đều',
                'Đường cong căn bậc hai từ 0 đến 4 với dây cung và tiếp tuyến tại 1 song song với dây cung',
                'Đường đi cong của bà thẩm phán từ cửa nhà đến ghế băng, đường chim bay thẳng, và hướng đi của bà sau 1,25 giờ',
                'Sáu ô ghi lại các bước của câu chuyện']),
}


def sledge(s, x, y, k=1.0):
    """A sledge with Oliver; (x, y) is the middle of its runner."""
    s.path(f'M{x - 34 * k} {y - 9 * k}V{y}H{x + 30 * k}Q{x + 44 * k} {y} {x + 44 * k} {y - 14 * k}', stroke=INK, width=2.5)
    s.rect(x - 38 * k, y - 16 * k, 72 * k, 7 * k, '#b08a5b', INK, 1.2)
    s.add(kit.person('oliver', x, y - 16 * k, .5 * k, arm=10))


def pony(s, x, y, k=1.0):
    """A small horse that looks to the right; (x, y) is the ground under it."""
    coat = '#7a5a3a'
    for dx in (-24, -15, 15, 24):
        s.line(x + dx * k, y - 26 * k, x + (dx + (3 if dx > 0 else -2)) * k, y, coat, 5.5 * k)
    s.add(f'<ellipse cx="{x}" cy="{y - 34 * k:.1f}" rx="{31 * k:.1f}" ry="{14 * k:.1f}" fill="{coat}"/>')
    s.poly([(x + 14 * k, y - 38 * k), (x + 31 * k, y - 66 * k), (x + 41 * k, y - 60 * k), (x + 30 * k, y - 30 * k)], coat, coat, 3)
    s.poly([(x + 30 * k, y - 67 * k), (x + 37 * k, y - 68 * k), (x + 55 * k, y - 54 * k), (x + 50 * k, y - 48 * k), (x + 36 * k, y - 53 * k)], coat, coat, 3)
    s.poly([(x + 31 * k, y - 68 * k), (x + 33 * k, y - 77 * k), (x + 37 * k, y - 68 * k)], coat)
    s.path(f'M{x + 27 * k} {y - 68 * k}Q{x + 12 * k} {y - 62 * k} {x + 10 * k} {y - 44 * k}', stroke=INK, width=4 * k)
    s.path(f'M{x - 30 * k} {y - 38 * k}Q{x - 44 * k} {y - 30 * k} {x - 40 * k} {y - 14 * k}', stroke=INK, width=4 * k)
    s.dot(x + 40 * k, y - 60 * k, '#fff', 1.6)


def stamp(s, x, y, words):
    s.rect(x - 52, y - 19, 104, 38, '#fff', RUST, 2.5, 6)
    s.text(x, y + 6, words, RUST, bold=True, size=17)


def two_stamps(t, num):
    s = Sheet(700, 280)
    s.rect(0, 120, 700, 160, SNOW)
    s.path('M150 280C170 236 260 222 350 224S540 238 560 280Z', LAKE)
    s.text(350, 262, t['lake'], size=15, italic=True)
    s.line(70, 186, 630, 186, GREY, 9)
    for x, who, when in ((70, 'upper', 'first'), (630, 'lower', 'last')):
        s.rect(x - 24, 124, 48, 50, '#e8d3b5', INK, 1.5)
        s.poly([(x - 32, 124), (x, 100), (x + 32, 124)], RUST, INK, 1.5)
        s.rect(x - 8, 146, 16, 28, '#7a5a3a')
        stamp(s, x + (10 if x < 300 else -10), 62, t[when])
        s.text(x + (10 if x < 300 else -10), 30, t[who], bold=True)
    sledge(s, 300, 182, 1.05)
    pony(s, 412, 182, .82)
    s.line(340, 160, 388, 156, INK, 1.5)
    s.text(350, 84, t['none'], size=16, italic=True)
    s.size(108, 206, 592, 206, '', gap=2)
    s.text(192, 228, t['way'], size=15)
    return s


def unknown(t, num):
    s = Sheet(700, 300)
    p = Plane(90, 150, 17.4, .11)
    s.arrow(90, 150, 672, 150, GREY, 1.5, head=8)
    s.arrow(90, 280, 90, 22, GREY, 1.5, head=8)
    shapes = [('', BLUE, lambda u: 900 * u * (1 - u) * 4 * (.55 + .6 * u) * .8), ('9 6', INK, lambda u: -1000 * u * (1 - u) * 4 * (1.2 - .9 * u) * .8),
              ('2 7', ORANGE, lambda u: 3600 * u * (1 - u) * (1 - 2 * u) * 1.3)]
    for dash, colour, shape in shapes:
        pts = [p(30 * k / 200, shape(k / 200)) for k in range(201)]
        d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
        s.path(d, stroke=colour, width=3.2, extra=f'stroke-dasharray="{dash}" stroke-linecap="round"' if dash else '')
        for k in range(1, 200):
            if (pts[k][1] - pts[k - 1][1]) * (pts[k + 1][1] - pts[k][1]) <= 0 and pts[k][1] != pts[k - 1][1]:
                s.line(pts[k][0] - 30, pts[k][1], pts[k][0] + 30, pts[k][1], RUST, 3)
    for m in (0, 30):
        s.dot(*p(m, 0), INK, 7)
    s.text(82, 176, t['first'], at='end', bold=True)
    s.text(p(30, 0)[0] + 8, 176, t['last'], at='start', bold=True)
    s.text(80, 155, '0', at='end', size=15)
    s.text(100, 28, t['gap'], at='start', size=15)
    s.text(100, 284, t['behind'], at='start', size=15)
    return s


def drive(t, num):
    s = Sheet(700, 470)
    p = Plane(80, 170, 19, 4.1)
    q = Plane(80, 350, 19, .092)
    for m in EIGHTEEN:
        s.line(*p(float(m), 18), *q(float(m), float(gap(m))), ORANGE, 1.5, '4 5')
    s.line(*p(0, 18), *p(30, 18), INK, 1.5, '7 5')
    for v in (-9, 0, 9, 18, 27):
        s.text(68, p(0, v)[1] + 5, num(v), INK if v == 18 else GREY, at='end', size=14, bold=v == 18)
    s.arrow(80, 170, 674, 170, GREY, 1.5, head=8)
    s.arrow(80, 232, 80, 34, GREY, 1.5, head=8)
    s.text(90, 38, t['speed'], at='start', size=15)
    s.curve([p(float(a), float(v)) for a, v in DRIVE], BLUE, 3.5)
    s.arrow(80, 350, 674, 350, GREY, 1.5, head=8)
    s.arrow(80, 432, 80, 262, GREY, 1.5, head=8)
    s.text(142, 264, t['ahead'], at='start', size=15)
    for g in (-600, 0, 600):
        s.text(68, q(0, g)[1] + 5, num(g), GREY, at='end', size=14)
    s.curve([q(k / 5, float(gap(F(k, 5)))) for k in range(151)], BLUE, 3.5)
    for m in EIGHTEEN:
        s.dot(*p(float(m), float(speed(m))), ORANGE, 6)
        s.dot(*q(float(m), float(gap(m))), ORANGE, 6)
    for m in (0, 5, 10, 15, 20, 25, 30):
        s.line(q(m, 0)[0], 436, q(m, 0)[0], 441, GREY, 1.5)
        s.text(q(m, 0)[0], 457, num(m), GREY, size=14)
    s.line(80, 436, 652, 436, GREY, 1.5)
    s.text(674, 424, t['minutes'], at='end', size=15)
    return s


def tilted(t, num):
    s = Sheet(700, 340)
    p = Plane(90, 290, 135, 112)
    for x in range(5):
        s.text(p(x, 0)[0], 312, num(x), GREY, size=14)
        s.line(p(x, 0)[0], 290, p(x, 0)[0], 295, GREY, 1.5)
    for y in (1, 2):
        s.line(85, p(0, y)[1], 90, p(0, y)[1], GREY, 1.5)
        s.text(78, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
    s.arrow(90, 290, 668, 290, GREY, 1.5, head=8)
    s.arrow(90, 290, 90, 24, GREY, 1.5, head=8)
    s.text(676, 295, 'x', at='start', size=15, italic=True)
    s.line(*p(1, 0), *p(1, 1), GREY, 1.5, '4 5')
    s.line(*p(0, 0), *p(4, 2), INK, 2.5, '8 6')
    s.line(*p(-.0, .5), *p(3.1, 2.05), ORANGE, 3)
    s.curve([p((k / 100) ** 2, k / 100) for k in range(201)], BLUE, 3.5)
    for x in (0, 1, 4):
        s.dot(*p(x, sqrt(x)), INK, 6)
    s.text(p(2.6, 1.3)[0] + 14, p(2.6, 1.3)[1] + 34, t['chord'], at='start', size=16)
    s.text(496, 48, t['tangent'], at='end', size=16)
    s.text(p(3.6, 0)[0], p(0, 1.9)[1] - 14, t['curve'], BLUE, bold=True, size=18)
    return s


def walk(t, num):
    s = Sheet(700, 360)
    p = Plane(180, 310, 110)
    for x in (0, 1, 2):
        s.line(*p(x, 0), *p(x, 2.5), PALE, 1)
        s.text(p(x, 0)[0], 332, num(x), GREY, size=14)
    for y in (0, 1, 2):
        s.line(*p(0, y), *p(2.4, y), PALE, 1)
        s.text(168, p(0, y)[1] + 5, num(y), GREY, at='end', size=14)
    s.arrow(180, 310, 470, 310, GREY, 1.5, head=8)
    s.arrow(180, 310, 180, 22, GREY, 1.5, head=8)
    s.text(478, 315, t['east'], at='start', size=15)
    s.text(170, 30, t['north'], at='end', size=15)
    s.line(*p(0, 0), *p(1.25, 2.5), INK, 2.5, '8 6')
    s.curve([p(east(k / 100), north(k / 100)) for k in range(251)], BLUE, 3.5)
    a = p(east(1.25), north(1.25))
    s.arrow(a[0] - 26, a[1] + 52, a[0] + 40, a[1] - 80, ORANGE, 3.5)
    for at in (p(0, 0), p(1.25, 2.5), a):
        s.dot(*at, INK, 6)
    s.text(p(0, 0)[0] - 10, 290, t['door'], at='end', bold=True)
    s.text(p(1.25, 2.5)[0] + 14, p(0, 2.5)[1] + 4, t['bench'], at='start', bold=True)
    s.text(p(.62, 1.24)[0] + 16, p(0, 1.24)[1] + 4, t['crow'], at='start', size=16)
    s.text(a[0] + 18, a[1] + 8, t['walk'], at='start', bold=True)
    s.rect(534, 110, 150, 178, '#f4efe6', r=8)
    s.add(kit.person(('clara', dict(coat='#3c3f52', hair='#8d8a86')), 609, 270, .95, look=-1, arm=25))
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['steps'], w=210)
    return s


PICTURES = [two_stamps, unknown, drive, tilted, walk, road]


def draw(lang, t, num):
    for n, picture in enumerate(PICTURES, 1):
        picture(t, num).save(f'{n:02d}', lang, t['titles'][n - 1])


both(draw, TEXT)
