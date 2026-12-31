"""The seven pictures of D1 16.3, drawn from the boats of sums.py."""
from math import log2

import kit
from sheet import BLUE, GREY, INK, ORANGE, PALE, Sheet, both
from sums import KINDS, NOON, digits, doubler, fall, square, steady

TEXT = {
    'en': dict(
        steady='Steady', square='Square', doubler='Doubler', km='km', noon='noon', hours=['8', '9', '10', '11', '12', '1'], clock="o'clock",
        always='doubling: always 2', cube='the cube', minute='from minute n to the next', digits='digits', digit='digit', quay='quay', after='after minute',
        one='1 metre', half='half a metre',
        road=[('A long morning', 'Steady leads'), ('One more minute', '2 against 1.331'), ('Doubling', 'beats each power'),
              ('Factorial', 'beats each doubling'), ('Logarithm', 'hardly moves'), ('The prize', 'for the least work')],
        titles=['Three curves from 8 until after 12: Steady in front until shortly before noon, then Doubler rises steeply',
                "Three bars at one o'clock: 72, 90 and 1049 kilometres",
                'Points for the factor of the cube, which fall below the level line at 2 from n = 4 on',
                'Nine bars with the number of digits for n = 100, from 1 to 201', 'A ruler from 0 to 8 metres. At each metre stands a minute: 1, 2, 4, 8 up to 256',
                'Bundles of 1, 2 and 4 parts, laid in rows between half a metre and one metre',
                'Six steps: morning, one more minute, doubling, factorial, logarithm, prize']),
    'vi': dict(
        steady='Bền Bỉ', square='Bình Phương', doubler='Gấp Đôi', km='km', noon='giữa trưa', hours=['8', '9', '10', '11', '12', '13'], clock='giờ',
        always='gấp đôi: luôn là 2', cube='lập phương', minute='từ phút n sang phút sau', digits='chữ số', digit='chữ số', quay='bến', after='sau phút',
        one='1 mét', half='nửa mét',
        road=[('Buổi sáng dài', 'Bền Bỉ dẫn đầu'), ('Thêm một phút', '2 so với 1,331'), ('Gấp đôi', 'thắng mọi lũy thừa'),
              ('Giai thừa', 'thắng mọi phép gấp đôi'), ('Logarit', 'gần như đứng yên'), ('Giải thưởng', 'cho kẻ ít việc nhất')],
        titles=['Ba đường từ 8 giờ đến quá 12 giờ: Bền Bỉ dẫn đầu đến gần trưa, rồi Gấp Đôi vọt lên',
                'Ba thanh lúc một giờ chiều: 72, 90 và 1049 ki-lô-mét',
                'Các điểm là hệ số của lập phương, từ n = 4 trở đi nằm dưới đường ngang ở 2',
                'Chín thanh cho số chữ số khi n = 100, từ 1 đến 201', 'Cây thước từ 0 đến 8 mét. Ở mỗi mét ghi số phút: 1, 2, 4, 8 cho đến 256',
                'Những bó 1, 2 và 4 phần, xếp thành hàng, nằm giữa nửa mét và một mét',
                'Sáu bước: buổi sáng, thêm một phút, gấp đôi, giai thừa, logarit, giải thưởng']),
}


def morning(t, num):
    s = Sheet(700, 370)
    p = s.plane(80, 320, 1.9, (0, 260), (0, 80), unit_y=3.4, step=300, grid=False, names=(t['clock'], t['km']), numbers=False)
    for v in (20, 40, 60, 80):
        s.line(*p(0, v), *p(260, v), PALE, 1)
        s.text(70, p(0, v)[1] + 5, v, GREY, at='end', size=14)
    for h in range(5):
        s.text(p(60 * h, 0)[0], 341, t['hours'][h], size=15)
    s.line(*p(NOON, 0), *p(NOON, 80), GREY, 1.5, '4 4')
    s.curve([p(n, steady(n) / 1000) for n in (0, 260)], INK, 2.5)
    s.curve([p(n, square(n) / 1000) for n in range(0, 261, 4)], BLUE, 3)
    s.curve([p(n, doubler(n) / 1000) for n in range(0, 245)], ORANGE, 3)
    for n, f, word, colour, dy in ((260, steady, 'steady', INK, 10), (260, square, 'square', BLUE, 2), (244, doubler, 'doubler', ORANGE, 8)):
        x, y = p(n, f(n) / 1000)
        s.text(x + 8, y + dy, t[word], colour, at='start', bold=True)
    s.text(p(NOON, 0)[0] - 8, p(0, 76)[1], t['noon'], at='end', size=15)
    return s


def one(t, num):
    s = Sheet(700, 190)
    for k, (word, v, colour) in enumerate(((t['steady'], steady(300), INK), (t['square'], square(300), BLUE), (t['doubler'], doubler(300), ORANGE))):
        y = 30 + k * 50
        s.text(130, y + 20, word, at='end', bold=True)
        s.bar(144, y, v / 1048576 * 430, 28, colour, .8)
        s.text(154 + v / 1048576 * 430, y + 20, f"{round(v / 1000)} {t['km']}", at='start')
    s.line(144, 18, 144, 172, INK, 1.5)
    return s


def factor(t, num):
    s = Sheet(700, 360)
    p = s.plane(80, 310, 33, (0, 16), (0, 5), unit_y=48, step=1, grid=False, names=('n', ''), numbers=False)
    for v in range(1, 6):
        s.line(*p(0, v), *p(16, v), PALE, 1)
        s.text(70, p(0, v)[1] + 5, v, GREY, at='end', size=14)
    for n in range(1, 17):
        s.text(p(n, 0)[0], 330, n, GREY, size=14)
        if n >= 4:
            s.line(*p(n, 2), *p(n, fall(n)), BLUE, 6)
    s.line(*p(0, 2), *p(16, 2), BLUE, 3)
    s.line(*p(0, 1), *p(16, 1), GREY, 1.5, '4 4')
    for n in range(2, 17):
        s.dot(*p(n, fall(n)), ORANGE, 6)
    s.text(p(6, 0)[0], p(0, 2.16)[1], t['always'], at='start', bold=True)
    s.text(p(2, 0)[0] + 14, p(0, fall(2))[1] + 4, t['cube'], at='start', bold=True)
    s.line(p(10, 0)[0], p(0, fall(10))[1] + 8, p(10, 0)[0], p(0, .78)[1], ORANGE, 1.5)
    s.text(p(10, 0)[0], p(0, .45)[1], f'2 : {num(fall(10), 3)} > {num(1.5, 1)}', size=15, bold=True)
    s.text(p(2, 0)[0] + 14, p(0, 4.7)[1], t['minute'], at='start', size=15)
    return s


def ladder(t, num):
    s = Sheet(700, 340)
    for k, (word, v) in enumerate(KINDS):
        y, d = 18 + k * 35, digits(v)
        s.text(118, y + 19, word, at='end', bold=True)
        s.bar(132, y, d * 2.2, 24, BLUE if k < 5 else ORANGE, .8)
        s.text(142 + max(d * 2.2, 3), y + 18, f"{d} {t['digits'] if d > 1 else t['digit']}", at='start', size=15)
    s.line(132, 10, 132, 330, INK, 1.5)
    return s


def ruler(t, num):
    s = Sheet(700, 210)
    s.line(60, 110, 660, 110, INK, 3)
    for m in range(9):
        x = 60 + m * 75
        s.line(x, 100, x, 120, INK, 2.5)
        s.text(x, 142, f"{m} m", size=16, bold=True)
        s.text(x, 188, 2**m, size=16)
        s.line(x, 150, x, 168, GREY, 1.5)
    s.add(kit.boat(60 + 75 * log2(240) - 14, 96, ORANGE, .8))
    s.text(12, 206, f"{t['after']}", at='start', size=14)
    s.text(60, 88, t['quay'], size=15)
    s.text(300, 88, f"{t['after']} 240", at='start', size=15)
    s.arrow(420, 83, 60 + 75 * log2(240) - 48, 83, GREY, 1.5)
    return s


def bundles(t, num):
    s, unit = Sheet(700, 290), 400
    for row, parts in enumerate(([2], [3, 4], [5, 6, 7, 8])):
        x, y = 90, 60 + row * 66
        for k in parts:
            w = unit / k
            s.rect(x, y, w - 3, 42, BLUE, INK, 1, r=3, opacity=.35)
            s.text(x + w / 2 - 1, y + 27, f'1/{k}', bold=True)
            x += w
        s.text(560, y + 27, num(sum(1 / k for k in parts), 3) + ' m', at='start', bold=True)
    for v, word in ((.5, t['half']), (1, t['one'])):
        s.line(90 + v * unit, 44, 90 + v * unit, 256, ORANGE, 2, '6 5')
        s.text(90 + v * unit, 32, word, size=15)
    s.line(90, 44, 90, 256, INK, 2)
    s.text(90, 32, '0', size=15)
    return s


def road(t, num):
    s = Sheet(700, 214)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    for i, picture in enumerate((morning, one, factor, ladder, ruler, bundles, road)):
        picture(t, num).save(f'{i + 1:02d}', lang, t['titles'][i])


both(draw, TEXT)
