"""The six pictures of T1 7.4, drawn from the errors of the leap wheels."""
from math import cos, pi, sin

from sheet import BLUE, GREY, INK, ORANGE, Sheet, both
from sums import YEAR, turn

GREEN, BRASS = '#398d76', '#b58b45'
TEXT = {
    'en': dict(
        teeth='teeth', pin='pin', pins='pins', error='error after one turn, in days', wheel='teeth q', oliver="Oliver's wheel", records='records',
        little='too little', much='too much', e29='error of 29', e4='minus the error of 4', sum='error of 25: 0.055', year='0.2422', add='each step: + 8 above, + 33 below', next='next floor', product='error times q²', none='292: almost nothing left',
        road=[('One full turn', 'the fair test'), ('Five records', '1, 4, 29, 33, 128'), ('Mixtures', '25 = 29 − 4'), ('Opposite sides', 'the errors add up'), ('One year', '23/95 beats 8/33'), ('A large floor', 'stop just above it')],
        titles=['Three toothed wheels with 4, 30 and 33 teeth, and on them 1, 7 and 8 orange pins',
                'Bars for the wheels from 1 to 40 teeth. The bars of 1, 4, 29 and 33 are lower than all bars before them',
                'A line with zero in the middle. An arrow of 0.0238 to the right, and one of 0.0312 is put behind it, also to the right',
                'A number line with 7/29, 15/62, 23/95, 31/128 on the left and 8/33 on the right of 0.2422',
                'Bars for 3, 22/7, 333/106 and 355/113 with the next floors 7, 15, 1 and 292',
                'Six steps: one full turn, five records, mixtures, opposite sides, one year, a large floor']),
    'vi': dict(
        teeth='răng', pin='chốt', pins='chốt', error='sai số sau một vòng, tính bằng ngày', wheel='số răng q', oliver='bánh của Oliver', records='kỷ lục',
        little='còn thiếu', much='quá tay', e29='sai số của 29', e4='bớt đi sai số của 4', sum='sai số của 25: 0,055', year='0,2422', add='mỗi bậc: tử + 8, mẫu + 33', next='tầng kế tiếp', product='sai số nhân q²', none='292: gần như không còn gì',
        road=[('Một vòng trọn', 'phép thử công bằng'), ('Năm kỷ lục', '1, 4, 29, 33, 128'), ('Bánh ghép', '25 = 29 − 4'), ('Sai hai phía', 'sai số cộng dồn'), ('Một năm', '23/95 hơn 8/33'), ('Tầng mang số lớn', 'dừng ngay phía trên')],
        titles=['Ba bánh răng có 4, 30 và 33 răng, trên đó gắn 1, 7 và 8 chốt màu cam',
                'Các thanh cho bánh từ 1 đến 40 răng. Thanh của 1, 4, 29 và 33 thấp hơn mọi thanh đứng trước',
                'Một đường thẳng có số 0 ở giữa. Mũi tên 0,0238 sang phải, nối tiếp là mũi tên 0,0312 cũng sang phải',
                'Trục số có 7/29, 15/62, 23/95, 31/128 ở bên trái và 8/33 ở bên phải số 0,2422',
                'Các thanh cho 3, 22/7, 333/106 và 355/113 với các tầng kế tiếp 7, 15, 1 và 292',
                'Sáu bước: một vòng trọn, năm kỷ lục, bánh ghép, sai hai phía, một năm, tầng mang số lớn']),
}


def leap(s, x, y, r, teeth, pins, colour):
    pts, d = [], min(12, 40 / teeth + 5)
    for i in range(teeth):
        for part, radius in ((0, r - d), (.28, r - d), (.36, r), (.64, r), (.72, r - d)):
            a = 2 * pi * (i + part - .5) / teeth - pi / 2
            pts.append((x + radius * cos(a), y + radius * sin(a)))
    s.poly(pts, colour, INK, 1.3, .45)
    s.dot(x, y, INK, 5)
    for k in range(pins):
        a = 2 * pi * round(k * teeth / pins) / teeth - pi / 2
        s.dot(x + (r - 4) * cos(a), y + (r - 4) * sin(a), ORANGE, 6)


def wheels(t, num):
    s = Sheet(700, 270)
    for x, r, q, p, c in ((100, 44, 4, 1, BRASS), (320, 92, 30, 7, GREY), (560, 98, 33, 8, BLUE)):
        leap(s, x, 112, r, q, p, c)
        s.text(x, 246, f"{q} {t['teeth']}, {p} {t['pin'] if p == 1 else t['pins']}", bold=True)
    return s


def records(t, num):
    s, x0, y0, k = Sheet(700, 330), 52, 270, 440
    for v in (.1, .2, .3, .4, .5):
        s.line(x0, y0 - v * k, 690, y0 - v * k, '#e2ded5', 1)
        s.text(x0 - 8, y0 - v * k + 5, num(v), at='end', size=14)
    s.line(x0, y0, 690, y0, INK, 2)
    for q in range(1, 41):
        e, x = abs(float(turn(q)[1])), x0 + 4 + 15.8 * (q - 1)
        colour = ORANGE if q in (1, 4, 29, 33) else GREY if q == 30 else BLUE
        s.rect(x, y0 - max(e * k, 1), 12, max(e * k, 1), colour, opacity=1 if colour != BLUE else .35)
        if q in (1, 4, 29, 30, 33):
            s.text(x + 6 - 3 * (q == 29) + 3 * (q == 30), y0 + 19, q, ORANGE if q != 30 else INK, size=14, bold=True)
    s.text(x0, 24, t['error'], at='start', size=15)
    s.text(690, 312, t['wheel'], at='end', size=15)
    x = x0 + 4 + 15.8 * 29 + 6
    s.text(x, 32, t['oliver'], size=15, bold=True)
    s.arrow(x, 40, x, y0 - .266 * k - 4, INK, 1.8, head=8)
    return s


def mixture(t, num):
    s, x0, y, k = Sheet(700, 250), 300, 120, 6300
    s.line(30, y, 680, y, GREY, 1.5)
    s.line(x0, y - 60, x0, y + 74, INK, 1.5, '5 5')
    s.text(x0, y - 70, '0', bold=True)
    s.arrow(x0, y + 28, x0 - .0312 * k, y + 28, GREY, 3)
    s.text(x0 - .0156 * k, y + 54, '4: −0.0312' if num(.5) == '0.5' else '4: −0,0312', size=15)
    s.arrow(x0, y - 22, x0 + .0238 * k, y - 22, BLUE, 4)
    s.arrow(x0 + .0238 * k, y - 22, x0 + .055 * k, y - 22, ORANGE, 4)
    s.text(x0 + .0119 * k, y - 36, t['e29'], BLUE, size=15)
    s.text(x0 + .0394 * k, y - 36, t['e4'], ORANGE, size=15)
    s.arrow(x0, y + 28, x0 + .055 * k, y + 28, INK, 4)
    s.text(x0 + .0275 * k, y + 54, t['sum'], bold=True, size=15)
    s.text(40, 28, t['much'], GREY, 'start', size=15)
    s.text(676, 28, t['little'], GREY, 'end', size=15)
    return s


def steps(t, num):
    s, y, lo, hi = Sheet(700, 230), 130, .24125, .2426
    def at(v):
        return 40 + (float(v) - lo) / (hi - lo) * 620
    s.line(20, y, 680, y, INK, 2)
    x = at(YEAR)
    s.line(x, 58, x, 170, ORANGE, 2.5)
    s.text(x, 48, t['year'], ORANGE, bold=True)
    marks = [(7, 29), (15, 62), (23, 95), (31, 128)]
    for i, (p, q) in enumerate(marks):
        colour = BLUE if i in (0, 3) else GREEN
        s.dot(at(p / q), y, colour, 7)
        if i < 3:
            s.text(at(p / q) - 10 * (i == 2), y + 32, f'{p}/{q}', colour, bold=True)
            a, b = at(p / q), at(marks[i + 1][0] / marks[i + 1][1])
            s.path(f'M{a:.1f} {y - 10}Q{(a + b) / 2:.1f} {y - 10 - .2 * (b - a) - 16:.1f} {b - 2:.1f} {y - 11}', stroke=GREY, width=1.8)
    s.text(at(31 / 128) - 14, y + 74, '31/128', BLUE, 'end', bold=True)
    s.path(f'M{at(31 / 128):.1f} {y + 9}L{at(31 / 128):.1f} {y + 69}L{at(31 / 128) - 10:.1f} {y + 69}', stroke=GREY, width=1.2)
    s.dot(at(8 / 33), y, BLUE, 7)
    s.text(at(8 / 33), y + 32, '8/33', BLUE, bold=True)
    s.text(40, 218, t['add'], at='start', size=15)
    return s


def floors(t, num):
    s, x0, k = Sheet(700, 250), 230, 420
    s.text(80, 30, 'p/q', bold=True)
    s.text(170, 30, t['next'], size=15)
    s.text(x0, 30, t['product'], at='start', size=15)
    for i, (p, q, a) in enumerate(((3, 1, 7), (22, 7, 15), (333, 106, 1), (355, 113, 292))):
        y, v = 46 + 48 * i, q * q * abs(pi - p / q)
        s.text(80, y + 24, f'{p}/{q}' if q > 1 else '3', size=18, bold=True)
        s.cell(140, y, 60, 36, a, ORANGE, .12 if a < 200 else .5, bold=True)
        s.bar(x0, y + 5, max(v * k, 2), 26, BLUE)
        s.text(x0 + v * k + 12, y + 24, num(v, 3), at='start')
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((wheels, records, mixture, steps, floors, road), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
