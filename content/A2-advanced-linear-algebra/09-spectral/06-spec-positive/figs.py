"""The six pictures of A2 9.6. Passes, readings, mirrors and grains come from sums.py."""
from math import atan2, cos, degrees, pi, sin
from random import Random

from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import ALICE, GRAINS, OLIVER, P, reading, run

TEXT = {
    'en': dict(
        each='each pass times', start='start', want='ordered: 9', one='pass 1', two='pass 2', alice='Alice', oliver='Oliver', push='push (1, −1)', after='after 1 pass', shows='gauge', mirror='mirror',
        before='before', behind='after the root of P', average=['averages 1, 1 and 0', 'averages 5, 5 and 4'],
        road=[('The order', 'P, in two passes'), ('Numbers on rods', '9 and 1'), ('A root on each rod', '3 or −3, 1 or −1'), ('Four machines', 'all are right'), ('Nothing against itself', 'only numbers from 0 up'), ('One is left', '3 and 1')],
        titles=['Two scales from 0 to 21. The jumps with 4.5 end at 20.25, those with 3 end at 9',
                'A plane with two broken paths from (1, 0) to (5, 4), one over (2, 1) and one over (1, 2)',
                'Two pictures of the push (1, −1). On the left the answer is the same arrow, on the right the opposite one',
                'Three mirrors through the middle. A dot and its mirror image, with a double arrow between them',
                'On the left a round cloud with four large grains, on the right a long slanting cloud',
                'Six steps from the order to the one positive root']),
    'vi': dict(
        each='mỗi lượt nhân', start='lúc đầu', want='đơn đặt: 9', one='lượt 1', two='lượt 2', alice='Alice', oliver='Oliver', push='cú đẩy (1, −1)', after='sau 1 lượt', shows='đồng hồ', mirror='gương',
        before='trước', behind='sau căn bậc hai của P', average=['trung bình 1, 1 và 0', 'trung bình 5, 5 và 4'],
        road=[('Đơn đặt hàng', 'P, trong hai lượt'), ('Số trên các thanh', '9 và 1'), ('Căn trên mỗi thanh', '3 hoặc −3, 1 hoặc −1'), ('Bốn cỗ máy', 'cái nào cũng đúng'), ('Không đẩy lùi', 'chỉ có số từ 0 trở lên'), ('Còn lại một', '3 và 1')],
        titles=['Hai thước từ 0 đến 21. Các bước nhảy với 4,5 dừng ở 20,25, các bước nhảy với 3 dừng ở 9',
                'Mặt phẳng có hai đường gấp khúc từ (1, 0) đến (5, 4), một đường qua (2, 1), một đường qua (1, 2)',
                'Hai hình vẽ cú đẩy (1, −1). Bên trái câu trả lời là chính mũi tên ấy, bên phải là mũi tên ngược lại',
                'Ba tấm gương đi qua tâm. Một chấm và ảnh của nó, ở giữa là mũi tên hai đầu',
                'Bên trái là đám mây tròn có bốn hạt lớn, bên phải là đám mây dài nằm xiên',
                'Sáu bước từ đơn đặt hàng đến căn bậc hai không âm duy nhất']),
}


def jumps(t, num):
    s = Sheet(700, 300)
    x0, u = 50, 29
    for y, f, colour in ((100, 4.5, ORANGE), (230, 3, BLUE)):
        s.line(x0, y, x0 + 21.5 * u, y, GREY, 1.5)
        for k in range(0, 22, 3):
            s.line(x0 + u * k, y - 4, x0 + u * k, y + 4, GREY, 1.5)
            s.text(x0 + u * k, y + 22, num(k), GREY, size=14)
        a = 1
        for word in (t['one'], t['two']):
            b = a * f
            xa, xb, top = x0 + u * a, x0 + u * b, 44 if b - a > 7 else 30
            s.path(f'M {xa} {y - 6} C {xa} {y - top * 1.3} {xb} {y - top * 1.3} {xb} {y - 9}', 'none', colour, 2.5)
            s.arrow(xb, y - 16, xb, y - 5, colour, 2.5)
            s.text((xa + xb) / 2, y - top - 10, word, colour, size=14)
            s.dot(xb, y, colour, 5)
            a = b
        s.dot(x0 + u, y, INK, 5)
        s.text(x0 + 21.5 * u, y - 72, f"{t['each']} {num(f)}", colour, 'end', 15, True)
    for top, low in ((92, 106), (128, 222), (256, 266)):
        s.line(x0 + 9 * u, top, x0 + 9 * u, low, INK, 1.5, '5 5')
    s.text(x0 + 9 * u, 282, t['want'], size=15, bold=True)
    return s


def paths(t, num):
    s = Sheet(700, 360)
    p = s.plane(160, 300, 58, (0, 6), (0, 4), num=num)
    s.arrow(*p(0, 0), *p(1, 0), INK, 4)
    for m, colour, dash in ((ALICE, BLUE, ''), (OLIVER, ORANGE, '9 5')):
        half = run(m, (1, 0))
        s.arrow(*p(1, 0), *p(*half), colour, 3, dash)
        s.arrow(*p(*half), *p(*run(m, half)), colour, 3, dash)
        s.dot(*p(*half), colour, 6)
    s.text(p(2, 1)[0] + 14, p(2, 1)[1] + 16, t['alice'] + ' (2, 1)', BLUE, 'start', 15, True)
    s.text(p(1, 2)[0] - 30, p(1, 2)[1] - 52, t['oliver'] + ' (1, 2)', ORANGE, 'start', 15, True)
    s.dot(*p(*run(P, (1, 0))), INK, 7)
    s.text(p(5, 4)[0] + 14, p(5, 4)[1] - 2, '(5, 4)', at='start', size=15, bold=True)
    return s


def against(t, num):
    s = Sheet(700, 290)
    for x, m, colour, word in ((170, ALICE, BLUE, t['alice']), (490, OLIVER, ORANGE, t['oliver'])):
        y, u = 130, 82
        s.line(x - u * 1.25, y - u * 1.25, x + u * 1.25, y + u * 1.25, PALE, 9)
        b = run(m, (1, -1))
        same = b == (1, -1)
        s.arrow(x + u * b[0] * .03, y - u * b[1] * .03, x + u * b[0], y - u * b[1], colour, 9 if same else 5, head=20)
        s.arrow(x, y, x + u, y + u, INK, 3)
        s.dot(x, y, INK, 5)
        s.text(x + u + 14, y + u - 8, t['push'], at='start', size=14)
        s.text(x + (u * .62 if same else -u - 10), y + (u * .2 if same else -u + 22), t['after'], colour, 'start' if same else 'end', 15, True)
        s.text(x, 275, f"{word}, {t['shows']}: {num(reading(m, (1, -1)))}", size=15, bold=True)
    return s


def mirrors(t, num):
    s = Sheet(700, 240)
    place = (1.05, .2)
    for x, half in ((120, atan2(1, 2)), (350, pi / 2.3), (580, pi * .78)):
        y, u = 104, 76
        s.line(x - 92 * cos(half), y + 92 * sin(half), x + 92 * cos(half), y - 92 * sin(half), INK, 4)
        c, d = cos(2 * half), sin(2 * half)
        image = c * place[0] + d * place[1], d * place[0] - c * place[1]
        a, b = (x + u * place[0], y - u * place[1]), (x + u * image[0], y - u * image[1])
        dx, dy = b[0] - a[0], b[1] - a[1]
        r = (dx * dx + dy * dy) ** .5
        ux, uy = dx / r, dy / r
        m = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        s.arrow(*m, b[0] - 9 * ux, b[1] - 9 * uy, GREY, 2)
        s.arrow(*m, a[0] + 9 * ux, a[1] + 9 * uy, GREY, 2)
        s.dot(*a, BLUE, 7)
        s.dot(*b, ORANGE, 7)
        s.ring(x, y, 6, 6, INK, 2.5, '')
        s.text(x, 226, f"{t['mirror']}: {num(round(degrees(half)))}°", size=15)
    return s


def clouds(t, num):
    s = Sheet(700, 400)
    r = Random(6)
    cloud = [(r.gauss(0, 1), r.gauss(0, 1)) for _ in range(260)]
    for x, m, word, average in ((140, [[1, 0], [0, 1]], t['before'], t['average'][0]), (470, ALICE, t['behind'], t['average'][1])):
        y, u = 176, 25
        s.line(x - 130 if x < 300 else x - 190, y, x + 130 if x < 300 else x + 200, y, GREY, 1)
        s.line(x, y - 168, x, y + 168, GREY, 1)
        for k in (-3, 3):
            s.line(x + u * k, y - 4, x + u * k, y + 4, GREY, 1.5)
            s.line(x - 4, y - u * k, x + 4, y - u * k, GREY, 1.5)
            s.text(x + u * k, y + 22, num(k), GREY, size=14)
            s.text(x - 10, y - u * k + 5, num(k), GREY, 'end', 14)
        for v in cloud:
            a, b = run(m, v)
            if abs(a) < 7.2 and abs(b) < 6.5:
                s.dot(x + u * a, y - u * b, '#b9c4d2', 2)
        for g in GRAINS:
            a, b = run(m, g)
            s.dot(x + u * a, y - u * b, ORANGE, 7)
        s.text(x, 366, word, size=15, bold=True)
        s.text(x, 388, average, size=14)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (jumps, paths, against, mirrors, clouds, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
