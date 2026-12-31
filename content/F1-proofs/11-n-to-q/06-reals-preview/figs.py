"""The six pictures of F1 11.6: the lazy parcel, two heaps, the least bound at the click, three workshops, the nest, planks."""
from math import sqrt

import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import digits

GREEN, RED, ROOT = '#4d7c5a', '#b3261e', sqrt(2)
TEXT = {
    'en': dict(order='One line,|without gaps.', parcel='one dot', all='all numbers', empty='nothing', bigger='b + 1 is larger', smaller='b - 1 is a bound too', nob='b is no bound', isb='b is a bound',
               less='square less than 2', more='square more than 2', partner='partner', roll='roll', larger='larger than b, and in the heap', least='smaller, and a bound', two='only this is left: b · b = 2',
               cut='the cut', close='the closing in', dec='the decimals', nest=['whole numbers', 'with debts', 'fractions', 'the numbers of the rope'], ex=['0, 1, 2', '-3', '1/2', '√2'],
               planks=[[(60, 580, 'A number for the diagonal', 'the least bound b has b · b = 2')], [(60, 180, 'Wishes 1 and 2', 'calculate and compare'), (260, 180, 'Wish 3', 'a least bound'), (460, 180, 'The rolling', 'works on the rope too')],
                       [(60, 180, 'The old city', 'tales 11.1 to 11.4'), (260, 380, 'The gap in the rail', 'tale 11.5')]],
               titles=['A sheet with the order One line, without gaps, and an open parcel. In the parcel is a single dot', 'Above, a heap that fills the whole line, with b and b plus 1. Below, a line without a heap, with b and b minus 1',
                       'Three lines. In the first, the square of b is more than 2, and a roll leads to a smaller bound. In the second, it is less than 2. An arrow leads to the partner 2/b, a roll leads back near the edge, and the partner of that place is a larger number of the heap. In the third, b stands at the edge',
                       'Three pictures of the root of 2: a heap with its edge, a row of dots that closes in, and a ruler with 1.4, 1.41 and 1.414',
                       'Four frames, one in the other: whole numbers, with debts, fractions, the numbers of the rope. The outermost frame is dashed',
                       'Planks: a number for the diagonal lies on the three wishes and on the rolling. These lie on the old city and on the gap in the rail']),
    'vi': dict(order='Một đường thẳng,|không có khe hở.', parcel='một chấm', all='mọi số', empty='không có gì', bigger='b + 1 lớn hơn', smaller='b - 1 cũng là cận trên', nob='b không là cận trên', isb='b là cận trên',
               less='bình phương nhỏ hơn 2', more='bình phương lớn hơn 2', partner='số đi cặp', roll='lăn', larger='lớn hơn b, vẫn trong đống', least='nhỏ hơn, vẫn là cận trên', two='chỉ còn lại: b · b = 2',
               cut='nhát cắt', close='khép dần', dec='số thập phân', nest=['số tự nhiên', 'có thêm các món nợ', 'phân số', 'các số của sợi dây'], ex=['0, 1, 2', '-3', '1/2', '√2'],
               planks=[[(60, 580, 'Một số cho đường chéo', 'cận trên nhỏ nhất b có b · b = 2')], [(60, 180, 'Điều ước 1 và 2', 'tính toán và so sánh'), (260, 180, 'Điều ước 3', 'có cận trên nhỏ nhất'), (460, 180, 'Phép lăn', 'dùng được cả trên dây')],
                       [(60, 180, 'Thành phố cũ', 'truyện 11.1 đến 11.4'), (260, 380, 'Khe hở trên thanh ray', 'truyện 11.5')]],
               titles=['Một tờ đơn ghi Một đường thẳng, không có khe hở, và một gói hàng mở. Trong gói chỉ có một chấm', 'Ở trên, một đống phủ cả đường thẳng, có b và b cộng 1. Ở dưới, một đường không có đống nào, có b và b trừ 1',
                       'Ba đường. Ở đường thứ nhất, bình phương của b lớn hơn 2, lăn một lần thì tới một cận trên nhỏ hơn. Ở đường thứ hai, bình phương nhỏ hơn 2. Một mũi tên dẫn tới số đi cặp 2/b, lăn một lần thì về gần mép, và số đi cặp với chỗ ấy là một số lớn hơn trong đống. Ở đường thứ ba, b đứng ngay mép',
                       'Ba hình vẽ căn bậc hai của 2: một đống với cái mép, một hàng chấm khép dần, và một cây thước có 1,4; 1,41 và 1,414',
                       'Bốn khung lồng nhau: số tự nhiên, có thêm các món nợ, phân số, các số của sợi dây. Khung ngoài cùng vẽ nét đứt',
                       'Những tấm ván: một số cho đường chéo dựa trên ba điều ước và phép lăn. Chúng dựa trên thành phố cũ và khe hở của thanh ray']),
}
HEAP, BOUNDS = '#e8c9a0', '#cfdcf5'


def minus(words):
    return words.replace('-', '−')


def order(t, num):
    s = Sheet(700, 250)
    s.rect(60, 40, 230, 170, '#fff', INK, 2)
    for i, words in enumerate(t['order'].split('|')):
        s.text(82, 96 + i * 36, words, RED, at='start', italic=True, size=22)
    s.arrow(306, 126, 366, 126, GREY, 3)
    s.add(kit.person('oliver', 424, 222, 1.15, 1, 20))
    s.poly([(490, 130), (650, 130), (650, 216), (490, 216)], '#d9b98a', INK, 2)
    s.poly([(490, 130), (468, 100), (548, 100), (570, 130)], '#e8d3ae', INK, 2)
    s.poly([(650, 130), (672, 100), (592, 100), (570, 130)], '#e8d3ae', INK, 2)
    s.rect(530, 146, 80, 50, '#fff', GREY, 1.5)
    s.dot(570, 171, INK, 5)
    s.text(570, 78, t['parcel'], bold=True)
    return s


def heaps(t, num):
    s = Sheet(700, 290)
    s.rect(30, 62, 640, 28, HEAP)
    s.line(30, 76, 670, 76, INK, 3)
    s.text(40, 48, t['all'], ORANGE, at='start', bold=True)
    s.dot(400, 76, INK, 6)
    s.text(400, 114, 'b', bold=True, italic=True)
    s.arrow(410, 54, 488, 54, RED, 2.5)
    s.dot(500, 76, RED, 7)
    s.text(500, 114, t['bigger'], RED, bold=True)
    s.text(400, 40, t['nob'], RED, at='end')
    s.rect(30, 196, 640, 28, BOUNDS)
    s.line(30, 210, 670, 210, INK, 3)
    s.text(40, 182, t['empty'], ORANGE, at='start', bold=True)
    s.dot(400, 210, BLUE, 7)
    s.text(414, 248, minus(t['isb']), BLUE, at='start', bold=True)
    s.arrow(390, 188, 312, 188, BLUE, 2.5)
    s.dot(300, 210, BLUE, 7)
    s.text(314, 248, minus(t['smaller']), BLUE, at='end', bold=True)
    return s


def least(t, num):
    s, at = Sheet(700, 400), lambda q: 350 + 700 * (q - ROOT)
    for y, b, words, note, colour in ((74, 1.72, 'more', 'least', BLUE), (204, 1.2, 'less', 'larger', ORANGE), (334, ROOT, None, 'two', GREEN)):
        edge = at(b)
        s.rect(30, y - 13, at(ROOT) - 30, 26, HEAP)
        s.rect(at(ROOT), y - 13, 670 - at(ROOT), 26, BOUNDS)
        s.line(30, y, 670, y, INK, 3)
        if words:
            s.text(edge, y + 34, 'b', bold=True, italic=True, size=19)
            s.dot(edge, y, INK, 6)
            start = b if b > ROOT else 2 / b
            to = (start + 2 / start) / 2
            s.arrow(at(start) - 10, y + 24, at(to) + 4, y + 24, BLUE, 2.5)
            s.text((at(start) + at(to)) / 2, y + 48, t['roll'], BLUE)
            s.dot(at(to), y, BLUE, 6)
            if b > ROOT:
                s.text(edge, y - 26, t[words], INK)
                s.text(at(to) - 14, y + 48, t[note], colour, at='end', bold=True)
            else:
                s.text(34, y - 26, t[words], INK, at='start')
                s.path(f'M{edge} {y - 10}Q{(edge + at(start)) / 2} {y - 58} {at(start) - 4} {y - 12}', 'none', GREY, 2)
                s.arrow(at(start) - 14, y - 19, at(start) - 4, y - 11, GREY, 2)
                s.text((edge + at(start)) / 2, y - 44, t['partner'], GREY)
                s.dot(at(start), y, GREY, 6)
                s.text(at(start) + 12, y + 34, '2/b', bold=True, italic=True, size=19)
                s.dot(at(2 / to), y, colour, 7)
                s.text(at(2 / to) + 6, y + 58, t[note], colour, at='end', bold=True)
        else:
            s.dot(edge, y, colour, 9)
            s.text(edge, y + 36, t[note], colour, bold=True, size=18)
    return s


def workshops(t, num):
    s, at = Sheet(700, 300), lambda q: 210 + 440 * (q - 1)
    for y, name in ((50, 'cut'), (150, 'close'), (240, 'dec')):
        s.text(24, y + 6, t[name], at='start', bold=True)
        s.line(at(1), y, 670, y, INK, 2.5)
    s.rect(at(1) - 14, 36, at(ROOT) - at(1) + 14, 28, HEAP)
    s.line(at(1) - 14, 50, 670, 50, INK, 2.5)
    for x in (172, 180, 188):
        s.dot(x, 50, INK, 2)
    s.line(at(ROOT), 28, at(ROOT), 72, RED, 3)
    for q, colour, label in ((2, BLUE, '2'), (3 / 2, BLUE, '3/2'), (17 / 12, BLUE, None)):
        s.dot(at(q), 150, colour, 6)
        if label:
            s.text(at(q), 178, label, colour, bold=True)
    for n in range(4):
        q, h = float(digits(n)), 26 - 5 * n
        s.line(at(q), 240, at(q), 240 - h, INK, 2.4 if n < 2 else 1.6)
    s.text(at(1), 266, '1', bold=True)
    s.text(at(1.4), 266, num(1.4, 1), bold=True)
    s.arrow(at(ROOT) + 60, 212, at(ROOT) + 8, 232, GREY, 1.8)
    s.text(at(ROOT) + 66, 214, f"{num(1.41, 2)}; {num(1.414, 3)}; ...", at='start', bold=True)
    s.line(at(ROOT), 80, at(ROOT), 136, RED, 1.6, '4 5')
    s.line(at(ROOT), 160, at(ROOT), 212, RED, 1.6, '4 5')
    s.text(at(ROOT), 22, '√2', RED, bold=True)
    return s


def nest(t, num):
    s = Sheet(700, 330)
    frames = ((20, 16, 660, 298), (60, 58, 500, 236), (90, 104, 360, 170), (120, 152, 230, 100))
    for i, ((x, y, w, h), colour) in enumerate(zip(frames, ('#fdf6e6', '#e6edfb', '#e3eee6', '#f6dfc4'), strict=True)):
        s.rect(x, y, w, h, colour, None, r=14)
        if i:
            s.rect(x, y, w, h, 'none', INK, 2, r=14)
        else:
            s.path(f'M{x} {y}H{x + w}V{y + h}H{x}Z', 'none', INK, 2, extra='stroke-dasharray="9 7"')
        k = 3 - i
        s.text(x + 18, y + 28, t['nest'][k], at='start', bold=True)
    for x, y, words in ((235, 222, t['ex'][0]), (400, 200, minus(t['ex'][1])), (505, 180, t['ex'][2]), (620, 170, t['ex'][3])):
        s.text(x, y, words, size=20)
    return s


def planks(t, num):
    """Each plank lies on the planks that it touches."""
    s, rows = Sheet(700, 14 + 74 * len(t['planks'])), t['planks']
    for i, row in enumerate(rows):
        for x, w, title, line in row:
            s.rect(x, 8 + i * 74, w, 72, SAND, INK, r=5)
            s.text(x + w / 2, 38 + i * 74, title, bold=True)
            s.text(x + w / 2, 61 + i * 74, line, size=14)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((order, heaps, least, workshops, nest, planks), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
