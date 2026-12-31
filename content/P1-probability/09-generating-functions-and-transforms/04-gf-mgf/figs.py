"""The seven pictures of P1 9.4."""
import runpy
from math import exp
from pathlib import Path

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Plane, Sheet, both
from sums import CLOCK, bell, curve, hill

ONE = runpy.run_path(str(Path(__file__).parent.with_name('01-gf-pgf') / 'figs.py'))
TEXT = {
    'en': dict(
        bell='the bell', book='the family book', bread='the sandwich', wrong='wrong by (minutes)', factor='factor', chance='chance',
        x='hours', thick='thickness', before='area under blue: 1', after='whole area under orange: 2', steps='slope 3 = the mean', wall='here the curve ends: t = 1/3', t='t', m='M(t)',
        one='area 1', big=('whole area under', 'orange: about 1.65'), move='moved by 1', days='days', tail='after the factor',
        road=[('A rail', 'any value, factor e to the tx'), ('Thickness', 'an integral adds the strips'), ('Slopes at 0', 'all means of the powers'),
              ('The series', 'the same without integrals'), ('Sums', 'the functions multiply'), ('A thick tail', 'infinite: nothing to read')],
        titles=['The archivist with a sandwich, Alice and Oliver at a table with a closed book, and a bell on the wall beside the door',
                'A coat hanger with a rail from minus 1 to 2. Tickets 0.3, 0.5 and 0.2 hang at minus 1, at one half and at 2',
                'Two falling curves over the hours. The lower one has the area 1, the upper one falls half as fast and has the area 2',
                'A curve that starts low on the left, passes through the height 1 at 0 with a slope of 3, and climbs beside a dashed line at one third',
                'Two hills. The blue one has its top over 0, the orange one is higher and has its top over 1',
                'A curve that falls to almost nothing and near 2000 days shoots up out of the picture',
                'Six boxes: a rail, thickness, slopes at 0, the series, sums, a thick tail']),
    'vi': dict(
        bell='chuông', book='cuốn gia phả', bread='bánh mì', wrong='sai số (phút)', factor='thừa số', chance='xác suất',
        x='giờ', thick='độ dày', before='diện tích dưới đường xanh: 1', after='toàn bộ diện tích dưới đường cam: 2', steps='độ dốc 3 = kỳ vọng', wall='đường cong dừng ở đây: t = 1/3', t='t', m='M(t)',
        one='diện tích 1', big=('toàn bộ diện tích dưới', 'đường cam: khoảng 1,65'), move='dời đi 1', days='ngày', tail='sau khi nhân thừa số',
        road=[('Thanh trượt', 'mọi giá trị, thừa số e mũ tx'), ('Độ dày', 'tích phân cộng các dải'), ('Độ dốc tại 0', 'kỳ vọng của mọi lũy thừa'),
              ('Chuỗi', 'không cần tích phân nữa'), ('Tổng', 'nhân các hàm với nhau'), ('Đuôi dày', 'vô hạn, không đọc được')],
        titles=['Ông giữ kho cầm bánh mì, Alice và Oliver bên bàn có cuốn sách đã gấp lại, chiếc chuông trên tường cạnh cửa',
                'Chiếc móc áo có thanh trượt từ âm 1 đến 2. Các thẻ 0,3; 0,5; 0,2 treo tại âm 1, tại một phần hai và tại 2',
                'Hai đường cong đi xuống theo số giờ. Đường dưới có diện tích 1, đường trên giảm chậm bằng nửa và có diện tích 2',
                'Đường cong bắt đầu thấp ở bên trái, qua độ cao 1 tại 0 với độ dốc 3, rồi leo dọc theo đường đứt nét tại một phần ba',
                'Hai ngọn đồi. Ngọn xanh có đỉnh trên số 0, ngọn cam cao hơn và có đỉnh trên số 1',
                'Đường cong đi xuống gần sát 0, rồi gần 2000 ngày thì vọt lên khỏi hình',
                'Sáu ô: thanh trượt, độ dày, độ dốc tại 0, chuỗi, tổng, đuôi dày']),
}


def axis(s, x0, y0, unit, unit_y, values, end, words=str):
    """One axis to the right with numbers under it, from the first value to the place end on the sheet."""
    q = Plane(x0, y0, unit, unit_y)
    s.arrow(q(values[0], 0)[0], y0, end, y0, GREY, 1.5, head=8)
    for v in values:
        s.text(q(v, 0)[0], y0 + 20, words(v), GREY, size=14)
    return q


def area(s, q, f, a, b, colour, opacity):
    points = [q(a + (b - a) * i / 120, f(a + (b - a) * i / 120)) for i in range(121)]
    s.poly([q(a, 0), *points, q(b, 0)], colour, opacity=opacity)
    s.curve(points, colour, 3)


def draw(lang, t, num):
    names = iter(t['titles'])

    s = Sheet(700, 310)
    s.rect(0, 0, 700, 270, '#f1efe8')
    s.rect(0, 270, 700, 40, '#d9d2c2')
    s.rect(560, 70, 110, 200, ONE['WOOD'], INK, 2.5)
    s.dot(576, 176, INK, 5)
    s.path('M476 92q0 -30 22 -30q22 0 22 30l6 10h-56z', '#c79a2b', INK, 2)
    s.dot(498, 107, INK, 5)
    s.line(498, 62, 498, 48, INK, 3)
    s.text(498, 36, t['bell'], size=15)
    s.add(kit.person(ONE['ARCHIVIST'], 110, 272, 1.05, 1, 10))
    s.path('M150 168l34 -10l2 12l-34 10z', '#d9a860', INK, 1.5)
    s.path('M151 176l34 -10', stroke='#4d7c5a', width=4)
    s.text(150, 146, t['bread'], at='start', size=15)
    s.add(kit.person('alice', 410, 272, .95, -1), kit.person('oliver', 468, 272, .95, 1, 30))
    s.rect(200, 206, 160, 12, '#8a6a42', INK, 2)
    s.rect(216, 218, 12, 52, '#8a6a42', INK, 2)
    s.rect(332, 218, 12, 52, '#8a6a42', INK, 2)
    s.rect(236, 178, 88, 28, '#7b4b5a', INK, 2, r=3)
    s.rect(240, 184, 84, 16, '#fff', INK, 1)
    s.path('M312 184v30l-5 -5l-5 5v-30', '#c79a2b', INK, 1)
    s.text(280, 168, t['book'], size=15)
    s.save('01', lang, next(names))

    s = Sheet(700, 250)
    x0, unit = 290, 130
    s.path('M365 40v-10q14 -2 12 -14q-4 -12 -16 -8', stroke=INK, width=3)
    s.path('M365 40L130 92H600Z', stroke=ONE['WOOD'], width=6)
    s.line(130, 92, 600, 92, INK, 3)
    for v in range(-1, 3):
        s.line(x0 + unit * v, 86, x0 + unit * v, 98, INK, 1.5)
    for i, (v, c) in enumerate(CLOCK.items()):
        x = x0 + unit * float(v)
        s.rect(x - 9, 84, 18, 16, ONE['COLOURS'][i], INK, 1.5, r=3)
        s.line(x, 100, x, 118, INK, 2)
        ONE['ticket'](s, x, 118, num(float(c)), colour=ONE['COLOURS'][i])
        s.text(x, 178, ('s⁻¹', num(.5).join(['s^', '']), 's²')[i] if i != 1 else 's', bold=True)
        if i == 1:
            s.text(x + 15, 171, num(.5), at='middle', size=14, bold=True)
        s.text(x, 206, num(float(v)), GREY, size=15)
    s.text(14, 140, t['chance'], at='start', size=15)
    s.text(14, 178, t['factor'], at='start', size=15)
    s.text(365, 236, t['wrong'], GREY, size=15)
    s.save('02', lang, next(names))

    s = Sheet(700, 320)
    q = axis(s, 90, 260, 40, 560, range(0, 15, 2), 670)
    s.text(370, 306, t['x'], size=15)
    for v in (.1, .2, .3):
        s.line(*q(0, v), *q(14, v), PALE, 1)
        s.text(80, q(0, v)[1] + 5, num(v), GREY, at='end', size=14)
    s.arrow(90, 260, 90, 50, GREY, 1.5, head=8)
    area(s, q, lambda x: exp(x / 6) * bell(x), 0, 14, ORANGE, .25)
    area(s, q, bell, 0, 14, BLUE, .4)
    s.text(90, 36, t['thick'], size=15)
    s.arrow(200, 84, *q(.9, .24), BLUE, 1.5, head=8)
    s.text(206, 80, t['before'], at='start', bold=True)
    s.arrow(300, 124, *q(4.2, .165), ORANGE, 1.5, head=8)
    s.text(306, 120, t['after'], at='start', bold=True)
    s.save('03', lang, next(names))

    s = Sheet(700, 400)
    q = axis(s, 380, 350, 260, 58, (-1, -.5, 0), 560, num)
    s.arrow(380, 350, 380, 42, GREY, 1.5, head=8)
    s.text(380, 32, t['m'], size=15)
    s.text(570, 355, t['t'], at='start', size=15)
    for v in range(1, 6):
        s.line(*q(-1, v), *q(.6, v), PALE, 1)
        s.text(q(-1, 0)[0] - 10, q(0, v)[1] + 5, v, GREY, at='end', size=14)

    s.line(*q(1 / 3, 0), *q(1 / 3, 5.2), GREY, 1.8, '6 5')
    s.text(q(1 / 3, 0)[0], 392, t['wall'], size=15)
    s.curve([q(-1 + i / 100 * 1.2667, curve(-1 + i / 100 * 1.2667)) for i in range(101)], BLUE, 3)
    s.line(*q(-.28, 1 - .84), *q(.3, 1.9), ORANGE, 2.5)
    s.dot(*q(0, 1), ORANGE, 6)
    s.text(q(-.05, 0)[0], q(0, 1.5)[1], t['steps'], at='end', bold=True)
    s.save('04', lang, next(names))

    s = Sheet(700, 330)
    q = axis(s, 300, 270, 72, 300, range(-3, 5), 606, num)
    area(s, q, lambda x: exp(x) * hill(x), -3, 4, ORANGE, .25)
    area(s, q, hill, -3, 4, BLUE, .35)
    for v, f in ((0, hill), (1, lambda x: exp(x) * hill(x))):
        s.line(*q(v, 0), *q(v, f(v)), INK, 1.5, '5 5')
    s.arrow(*q(0, .72), *q(1, .72), INK, 2)
    s.text(q(.5, 0)[0], q(0, .75)[1], t['move'], size=15)
    s.text(q(-1.3, 0)[0], q(0, .33)[1], t['one'], at='end', bold=True)
    for i, words in enumerate(t['big']):
        s.text(q(1.9, 0)[0], q(0, .56)[1] + 20 * i, words, at='start', bold=True)
    s.save('05', lang, next(names))

    s = Sheet(700, 310)
    q = axis(s, 110, 250, .24, 1.6, (1, *range(500, 2001, 500)), 615, lambda v: f'{v:,}' if lang == 'en' else str(v))
    for v in (50, 100):
        s.line(*q(0, v), *q(2000, v), PALE, 1)
        s.text(100, q(0, v)[1] + 5, v, GREY, at='end', size=14)
    s.arrow(110, 250, 110, 40, GREY, 1.5, head=8)
    s.curve([q(x, exp(.01 * x) / x ** 2) for x in range(1, 2011)], ORANGE, 3)
    s.dot(*q(1000, exp(10) / 1e6), INK, 5)
    s.text(q(1000, 0)[0], 232, num(exp(10) / 1e6, 3), size=15)
    s.dot(*q(2000, exp(20) / 4e6), INK, 5)
    s.text(q(2000, 0)[0] - 14, q(0, 121)[1] + 5, '121', at='end', size=15)
    s.text(350, 296, t['days'], size=15)
    s.text(110, 26, t['tail'], size=15)
    s.save('06', lang, next(names))

    s = Sheet(700, 214)
    s.road(t['road'], w=206)
    s.save('07', lang, next(names))


if __name__ == '__main__':
    both(draw, TEXT)
