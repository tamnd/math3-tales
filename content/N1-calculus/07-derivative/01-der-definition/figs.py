"""The pictures of N1 7.1: the channel, the two rows of averages, the turning line, the two curves, the third power."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import STEPS, average, cube, way

MILLER = ('nell', dict(h=142, coat='#7d6247', hair='#cfc8b8'))
TEXT = {
    'en': dict(titles=['The channel with the marks of the seconds', 'Averages before and after the wheel', 'Lines through two points and the tangent', 'The distance and its derivative', 'Two tangents of the third power', 'The steps of the tale'],
               gate='gate', wheel='place of the wheel', sec='s', before='before the wheel', after='after the wheel', speed='level line: 2 m/s, the speed at t = 10',
               times=['1 second', '1 tenth', '1 hundredth'], secant=['from 4 to 10: slope 1.4', 'from 7 to 10: slope 1.7'], tangent='tangent: slope 2', way='distance (m)', deriv='speed (m/s)', time='time (s)',
               slope='slope 2', height='height 2', again='meets again at −2', touch='touches at 1', cross='crosses at 0', level='tangent at 0', road=[
                   ('Marks', 'place at each second'), ('An average', 'distance over time'), ('Shorter and shorter', 'before and after'), ('Not at the instant', '0/0 gives no answer'),
                   ('Closing in', 'the limit for h to 0'), ('The derivative', 'slope of the tangent')]),
    'vi': dict(titles=['Cái máng với dấu phấn của từng giây', 'Tốc độ trung bình trước và sau bánh xe', 'Các đường thẳng qua hai điểm và tiếp tuyến', 'Quãng đường và đạo hàm', 'Hai tiếp tuyến của lũy thừa bậc ba', 'Các bước của câu chuyện'],
               gate='cửa nước', wheel='chỗ đặt bánh xe', sec='s', before='trước bánh xe', after='sau bánh xe', speed='đường ngang: 2 m/s, tốc độ tại t = 10',
               times=['1 giây', '1 phần mười', '1 phần trăm'], secant=['từ 4 đến 10: độ dốc 1,4', 'từ 7 đến 10: độ dốc 1,7'], tangent='tiếp tuyến: độ dốc 2', way='quãng đường (m)', deriv='tốc độ (m/s)', time='thời gian (s)',
               slope='độ dốc 2', height='độ cao 2', again='gặp lại tại −2', touch='chạm tại 1', cross='cắt qua tại 0', level='tiếp tuyến tại 0', road=[
                   ('Dấu phấn', 'chỗ đến sau mỗi giây'), ('Tốc độ trung bình', 'đường chia thời gian'), ('Ngắn dần', 'phía trước và phía sau'), ('Không đúng lúc ấy', '0/0 không trả lời'),
                   ('Tiến dần tới 2', 'giới hạn khi h về 0'), ('Đạo hàm', 'độ dốc tiếp tuyến')]),
}


def channel(s, lang, t, num):
    x = lambda m: 90 + 48 * m
    m = float(way(7))
    s.add(kit.person('oliver', x(m) + 46, 156 + 42 * (x(m) - 34) / 610 + 6, .9, 1, -20))
    s.poly([(80, 168), (690, 210), (690, 250), (80, 250)], SAND)
    s.poly([(80, 156), (690, 198), (690, 210), (80, 168)], BLUE, opacity=.35)
    y = lambda m: 156 + 42 * (x(m) - 80) / 610
    for i in range(11):
        w = float(way(i))
        last = i in (0, 10)
        s.line(x(w), y(w) + 14, x(w), y(w) + (32 if last or i > 4 else 24), ORANGE if last else INK, 2.5)
        if i in (0, 3, 4, 5, 6, 7, 8, 9, 10):
            s.text(x(w), y(w) + 48, f'{i} s', bold=last, size=15)
    s.rect(82, 92, 7, 62, INK)
    s.text(86, 84, t['gate'])
    s.rect(x(m) - 8, y(m) - 8, 16, 12, '#b8814f', INK, 1, 3)
    s.add(kit.person(MILLER, 34, 250, 1, 1, 18))
    s.line(x(10), y(10) - 10, x(10), 96, ORANGE, 2, '6 5')
    s.text(x(10), 84, t['wheel'], bold=True)


def averages(s, lang, t, num):
    s.line(60, 160, 660, 160, ORANGE, 3)
    s.text(350, 24, t['speed'], bold=True)
    s.text(48, 166, '2', bold=True)
    for side, xs, colour in ((-1, (110, 210, 300), BLUE), (1, (590, 490, 400), INK)):
        for k, (h, px) in enumerate(zip(STEPS, xs, strict=True)):
            v = float(average(way, 10, side * h))
            py = 160 - side * (110, 52, 14)[k]
            s.line(px, 160, px, py, colour, 1.5)
            s.dot(px, py, colour, 6)
            s.text(px, py + (22 if side < 0 else -12), num(v, k + 1), size=16, bold=True)
            s.text(px, 160 + (-10 if side < 0 else 22), t['times'][k], size=14)
    s.text(200, 312, t['before'], bold=True)
    s.text(500, 312, t['after'], bold=True)


def turning(s, lang, t, num):
    p = s.plane(70, 330, 42, (0, 13), (0, 15), step=5, unit_y=19, grid=True, names=('', ''))
    s.text(400, 366, t['time'], size=15)
    s.text(84, 24, t['way'], at='start', size=15)
    for a, c in ((4, GREY), (7, INK)):
        m = (10 - float(way(a))) / (10 - a)
        ends = [(x, 10 + m * (x - 10)) for x in (a - 1.6, 12.6)]
        s.line(*p(*ends[0]), *p(*ends[1]), c, 2, '7 5')
        s.dot(*p(a, float(way(a))), c, 5)
    s.line(*p(5.2, .4), *p(12.6, 15.2), ORANGE, 3)
    s.curve([p(i / 10, (i / 10) ** 2 / 10) for i in range(124)])
    s.dot(*p(10, 10), ORANGE, 7)
    s.text(120, 186, t['tangent'], bold=True, at='start', size=15)
    for (px, py), k in (((116, 214), 0), ((116, 242), 1)):
        s.line(px - 26, py - 5, px - 4, py - 5, (GREY, INK)[k], 2.5, '7 5')
        s.text(px + 4, py, t['secant'][k], at='start', size=15)
    s.line(90, 181, 112, 181, ORANGE, 3)


def pair(s, lang, t, num):
    p = s.plane(90, 190, 42, (0, 12), (0, 15), step=5, unit_y=10)
    q = s.plane(90, 390, 42, (0, 12), (0, 3), step=1, unit_y=42, grid=False, numbers=False)
    for i in (5, 10):
        s.text(q(i, 0)[0], 410, i, GREY, size=14)
    for j in (1, 2):
        s.text(80, q(0, j)[1] + 5, j, GREY, at='end', size=14)
    s.curve([p(i / 10, (i / 10) ** 2 / 10) for i in range(121)])
    s.line(*q(0, 0), *q(12, 2.4), BLUE, 2.5)
    s.line(*p(8, 6), *p(12, 14), ORANGE, 3)
    s.line(*p(10, 10), *p(10, 0), GREY, 1.5, '5 5')
    s.line(p(10, 0)[0], 216, *q(10, 0), GREY, 1.5, '5 5')
    s.dot(*p(10, 10), ORANGE)
    s.dot(*q(10, 2), ORANGE)
    s.text(p(10, 10)[0] - 14, p(10, 10)[1] - 6, t['slope'], at='end', bold=True)
    s.text(q(10, 2)[0] - 14, q(10, 2)[1] - 8, t['height'], at='end', bold=True)
    s.text(104, 28, t['way'], at='start')
    s.text(104, 262, t['deriv'], at='start')
    s.text(350, 432, t['time'])


def third(s, lang, t, num):
    p = s.plane(210, 200, 62, (-2, 2), (-8, 8), step=1, unit_y=19, grid=False, numbers=False)
    pts = [i / 50 for i in range(-104, 104)]
    s.curve([p(x, cube(x)) for x in pts])
    s.line(*p(-2.25, -8.75), *p(3, 7), ORANGE, 2.5)
    for a in (1, -2):
        s.dot(*p(a, cube(a)), ORANGE)
    s.text(p(1, 1)[0] + 16, p(1, 1)[1] + 12, t['touch'], at='start')
    s.text(p(-2, -8)[0] - 6, p(-2, -8)[1] + 30, t['again'], at='start')
    for i in (-2, -1, 1, 2):
        s.text(p(i, 0)[0] + (8 if i == 1 else 0), 200 + (18 if i > 0 else -10), str(i).replace('-', '−'), GREY, size=14)
    q = s.plane(540, 200, 110, (-1, 1), (-1, 1), unit_y=130, grid=False, numbers=False)
    s.line(410, 200, 670, 200, ORANGE, 3)
    s.curve([q(i / 50, cube(i / 50)) for i in range(-54, 55)])
    s.dot(*q(0, 0), ORANGE)
    s.text(552, 226, t['cross'], at='start')
    s.text(410, 188, t['level'], at='start')


def road(s, lang, t, num):
    s.road(t['road'])


def draw(lang, t, num):
    for i, (picture, h) in enumerate(((channel, 265), (averages, 325), (turning, 380), (pair, 445), (third, 400), (road, 215))):
        s = Sheet(700, h)
        picture(s, lang, t, num)
        s.save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
