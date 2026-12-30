"""The seven pictures of the workshop of T1 6: three questions, a cross, two walks, the yard of the cart, a plate, and two floors that want to be one."""
from math import isqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import HOUSES, crosses, walk

GREEN, RED = '#398d76', '#c2410c'
TEXT = {
    'en': dict(
        ask=[['Is it a', 'square?'], ['Do primes that leave 3', 'come an even number', 'of times?'], ['Divide by 4 as long as', 'you can. Does the rest', 'leave 7 by 8?']],
        yes='yes', no='no', floors=['1 floor', '2 floors', '4 floors', '3 floors'], cross='the cross (1, 1, 7)', sum='1 + 4 · 7 = 29', cross1='cross', square='square sails',
        first='first dance', second='second dance', house=dict(bakery='bakery', school='school', mayor='mayor', goose='goose'), well='well', step='first turn',
        plate='radius 5', two='25 + 25 = 50', one='49', left='and 1',
        titles=['Three questions in a row. Yes to the first gives one floor, yes to the second two, yes to the third four, and no to all gives three',
                'A windmill in the form of a cross: one tile in the middle and four sails with seven tiles each',
                'Two chains of mills with 65 tiles. Nine mills lead from the cross (1, 1, 16) to (1, 4, 4), seven from the cross (5, 5, 2) to (7, 2, 2)',
                'Squared paper with the well and four houses: the bakery at 3 and 4, the school at 1 and 3, the mayor at 5 and 0, the goose at 3 and 1',
                'The same yard. One crossing in five is blue, and three of the houses are on blue ones. The goose is not',
                'A circle with radius 5 on squared paper. The crossings inside and on it are marked, and the columns have 1, 7, 9, 9, 9, 11, 9, 9, 9, 7 and 1',
                'Two floors of five by five tiles, an arrow, and one floor of seven by seven with a single tile beside it']),
    'vi': dict(
        ask=[['Có phải là số', 'chính phương?'], ['Số nguyên tố dư 3', 'nào cũng có mặt', 'một số chẵn lần?'], ['Chia cho 4 đến khi hết', 'chia được. Còn lại', 'chia 8 dư 7?']],
        yes='có', no='không', floors=['1 sàn', '2 sàn', '4 sàn', '3 sàn'], cross='chữ thập (1, 1, 7)', sum='1 + 4 · 7 = 29', cross1='chữ thập', square='cánh vuông',
        first='điệu thứ nhất', second='điệu thứ hai', house=dict(bakery='lò bánh', school='trường học', mayor='trưởng làng', goose='con ngỗng'), well='giếng', step='vòng đầu',
        plate='bán kính 5', two='25 + 25 = 50', one='49', left='và 1',
        titles=['Ba câu hỏi nối tiếp. Có ở câu đầu là một sàn, có ở câu hai là hai sàn, có ở câu ba là bốn sàn, không ở cả ba câu là ba sàn',
                'Cối xay hình chữ thập: một viên ở giữa và bốn cánh, mỗi cánh bảy viên',
                'Hai dãy cối xay có 65 viên. Chín cối xay đi từ chữ thập (1, 1, 16) đến (1, 4, 4), bảy cối xay đi từ chữ thập (5, 5, 2) đến (7, 2, 2)',
                'Giấy kẻ ô với cái giếng và bốn nơi: lò bánh ở 3 và 4, trường học ở 1 và 3, trưởng làng ở 5 và 0, con ngỗng ở 3 và 1',
                'Vẫn khu làng ấy. Cứ năm ngã tư có một ngã tư màu xanh, và ba nơi nằm trên ngã tư màu xanh. Con ngỗng thì không',
                'Đường tròn bán kính 5 trên giấy kẻ ô. Các ngã tư ở trong và ở trên đường tròn được đánh dấu, các cột có 1, 7, 9, 9, 9, 11, 9, 9, 9, 7 và 1',
                'Hai sàn năm nhân năm viên, một mũi tên, và một sàn bảy nhân bảy với một viên lẻ bên cạnh']),
}


def mill(s, cx, cy, k, m, edge=1.5):
    """The mill m with its centre at (cx, cy) and tiles of width k, in the colours of tale 6.2."""
    x, y, z = m
    c = x / 2
    for a, b, w, h, colour, opacity in ((-c, -c, x, x, BLUE, .5), (-c, c, y, z, ORANGE, .3), (c, c - y, z, y, GREEN, .3), (c - y, -c - z, y, z, ORANGE, .3), (-c - z, -c, z, y, GREEN, .3)):
        for i in range(w):
            for j in range(h):
                s.rect(cx + (a + i) * k + .4, cy - (b + j + 1) * k + .4, k - .8, k - .8, colour, colour, .6, 1, opacity)
        s.rect(cx + a * k, cy - (b + h) * k, w * k, h * k, 'none', INK, edge)


def questions(t, num):
    s = Sheet(700, 240)
    for i, (x, w) in enumerate(((14, 136), (205, 180), (440, 180))):
        s.rect(x, 24, w, 92, SAND, INK, 1.5, 10)
        for j, line in enumerate(t['ask'][i]):
            s.text(x + w / 2, 75 - 10 * (len(t['ask'][i]) - 1) + 20 * j, line, size=15)
        s.arrow(x + w / 2, 118, x + w / 2, 176, GREEN, 2.5)
        s.text(x + w / 2 + 10, 150, t['yes'], GREEN, 'start', 15)
        s.rect(x + w / 2 - 48, 180, 96, 36, GREEN, None, r=8, opacity=.2)
        s.text(x + w / 2, 204, t['floors'][i], bold=True)
    s.arrow(152, 70, 203, 70, ORANGE, 2.5)
    s.text(176, 60, t['no'], ORANGE, size=14)
    s.arrow(387, 70, 438, 70, ORANGE, 2.5)
    s.text(411, 60, t['no'], ORANGE, size=14)
    s.path('M621 70H654V166', stroke=ORANGE, width=2.5)
    s.arrow(654, 160, 654, 176, ORANGE, 2.5)
    s.text(660, 60, t['no'], ORANGE, size=14)
    s.rect(608, 180, 88, 36, GREEN, None, r=8, opacity=.2)
    s.text(652, 204, t['floors'][3], bold=True)
    return s


def cross29(t, num):
    s = Sheet(700, 330)
    mill(s, 250, 165, 20, (1, 1, 7), 2)
    s.text(440, 230, t['cross'], at='start', bold=True)
    s.text(440, 258, t['sum'], at='start')
    return s


def two_walks(t, num):
    s = Sheet(700, 370)
    for row, start in enumerate(crosses(65)):
        way, y = walk(start), 90 + 180 * row
        mill(s, 80, y, 4.2, way[0], 1.2)
        mill(s, 620, y, 6, way[-1], 1.2)
        for x, m, word in ((80, way[0], t['cross1']), (620, way[-1], t['square'])):
            s.text(x, y + 84 if row == 0 else y + 66, '({}, {}, {})'.format(*m), bold=True, size=15)
            s.text(x, y + 102 if row == 0 else y + 84, word, size=15)
        inner = len(way) - 2
        xs = [168] + [168 + 364 * (i + 1) / (inner + 1) for i in range(inner)] + [532]
        for i in range(len(xs) - 1):
            s.line(xs[i], y, xs[i + 1], y, ORANGE if i % 2 == 0 else BLUE, 4)
        for x in xs[1:-1]:
            s.dot(x, y, INK, 6)
        s.text(350, y + 34, ' · '.join('({},{},{})'.format(*m) for m in way[1:1 + (inner + 1) // 2]), size=14)
        s.text(350, y + 54, ' · '.join('({},{},{})'.format(*m) for m in way[1 + (inner + 1) // 2:-1]), size=14)
    s.line(215, 24, 245, 24, ORANGE, 4)
    s.text(252, 29, t['first'], at='start', size=15)
    s.line(375, 24, 405, 24, BLUE, 4)
    s.text(412, 29, t['second'], at='start', size=15)
    return s


def yard(t, num, answer=False):
    s, u = Sheet(700, 430), 42
    def at(x, y): return 280 + x * u, 230 - y * u
    for x in range(-4, 7):
        s.line(*at(x, -4), *at(x, 5), GREY, .7)
    for y in range(-4, 6):
        s.line(*at(-4, y), *at(6, y), GREY, .7)
    for x in range(-4, 7):
        for y in range(-4, 6):
            if answer and (x - 2 * y) % 5 == 0:
                s.dot(*at(x, y), BLUE, 7)
    s.arrow(*at(0, 0), *at(2, 1), INK, 3)
    def label(x, y, words, colour=INK, bold=False, dy=-14):
        px, py = at(x, y)
        w = 9.2 * len(words) + 8
        s.rect(px - w / 2, py + dy - 15, w, 20, '#fff', r=4, opacity=.92)
        s.text(px, py + dy, words, colour, size=15, bold=bold)
    label(0, 0, t['well'], dy=28)
    for name, (x, y) in HOUSES.items():
        px, py = at(x, y)
        colour = ORANGE if name == 'goose' and answer else GREEN
        s.path(f'M{px - 11} {py + 10}v-14l11 -10l11 10v14z', '#fff', colour, 2.5)
        label(x, y, t['house'][name], colour, True, 30)
        if answer and name != 'goose':
            s.dot(px, py, BLUE, 6)
    return s


def blue_yard(t, num):
    return yard(t, num, True)


def plate(t, num):
    s, u = Sheet(700, 400), 30
    def at(x, y): return 350 + x * u, 178 - y * u
    for v in range(-5, 6):
        s.line(*at(v, -5.5), *at(v, 5.5), GREY, .7)
        s.line(*at(-5.5, v), *at(5.5, v), GREY, .7)
    s.add(f'<circle cx="350" cy="178" r="{5 * u}" fill="{ORANGE}" fill-opacity=".12" stroke="{ORANGE}" stroke-width="2.5"/>')
    for x in range(-5, 6):
        h = isqrt(25 - x * x)
        for y in range(-h, h + 1):
            s.dot(*at(x, y), BLUE, 5)
        s.text(at(x, 0)[0], 372, 2 * h + 1, bold=True)
    s.arrow(350, 178, *at(4, 3), INK, 2.5)
    s.text(526, 60, t['plate'], at='start')
    s.text(530, 372, '= 81', at='start', bold=True)
    return s


def wedding(t, num):
    s, k = Sheet(700, 250), 24
    def floor(x, bottom, side, colour):
        for i in range(side):
            for j in range(side):
                s.rect(x + i * k, bottom - (j + 1) * k, k - 2, k - 2, colour, colour, 1, 2, .38)
    floor(30, 190, 5, BLUE)
    floor(170, 190, 5, GREEN)
    s.arrow(310, 120, 375, 120, INK, 2.5)
    floor(405, 190, 7, ORANGE)
    s.rect(602, 166, 22, 22, ORANGE, INK, 2, 2, .7)
    s.add(kit.person('oliver', 664, 192, .85, -1))
    s.text(159, 222, t['two'], bold=True)
    s.text(488, 222, t['one'], bold=True)
    s.text(613, 222, t['left'], bold=True)
    return s


def draw(lang, t, num):
    pictures = (questions, cross29, two_walks, yard, blue_yard, plate, wedding)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
