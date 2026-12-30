"""The eight pictures of T1 12.2: the wall, the rope, the blocks of three, the stair, the pebbles, twos and threes, the two stacks and the road."""
import kit
from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import CUTS, GIANT, STAIR, THREES, TWOS

TEXT = {
    'en': dict(
        key='How many threes?', metres='metres', cut='cut in three', exponent='exponent n', always='always there', ofn='a three of n', threes='threes',
        heap='3 parts: one full heap', left='5 parts: 2 pebbles left over', heap3='heap of three', t3='threes in 2ⁿ + 1', t2='twos in 3ⁿ − 1', double='a double step',
        square='n² asks for', has='2ⁿ + 1 has', enough='it fits', short='too few',
        road=[('A long number', 'its digits are no help'), ('Depth', 'how often 3 divides it'), ('Look at small ones', 'one more than in n'),
              ('One step up', 'exponent × 3, one more'), ('Other primes', 'three conditions'), ('Weigh two depths', 'only n = 3 remains')],
        titles=['A wall with the 220 digits of 2 to the power 729 plus 1, the digits 3 in bold. Below it a rope maker with a cord of three knots, a cat and a door with a key',
                'Ropes of 513, 171, 57 and 19 metres. Each of the first three is cut in three equal parts',
                'Columns of blocks over the odd numbers 1 to 27. Each has one orange block, and one blue block more for each three in the number',
                'A stair with seven steps for the exponents 1, 3, 9, 27, 81, 243 and 729 and the depths 1 to 7',
                'Three parts give three pebbles in one heap. Five parts give one heap of three and two pebbles more',
                'Two stairs. The threes go 1, 2, 3, 4. The twos go 1, 3, 4, 5',
                'Pairs of stacks for k = 1, 2 and 3. The square needs 2, 4 and 6, the number has 2, 3 and 4',
                'Six steps from the long number to the only answer 3']),
    'vi': dict(
        key='Bao nhiêu số ba?', metres='mét', cut='cắt làm ba', exponent='số mũ n', always='lúc nào cũng có', ofn='thừa số 3 của n', threes='có mấy thừa số 3',
        heap='3 phần: đủ một đống', left='5 phần: lẻ ra 2 viên', heap3='đống ba viên', t3='mấy thừa số 3 trong 2ⁿ + 1', t2='mấy thừa số 2 trong 3ⁿ − 1', double='bậc cao gấp đôi',
        square='n² đòi', has='2ⁿ + 1 có', enough='vừa đủ', short='thiếu',
        road=[('Con số dài', 'chữ số không giúp gì'), ('Độ sâu', 'chia cho 3 được mấy lần'), ('Hỏi các cô em', 'nhiều hơn trong n đúng một'),
              ('Lên một bậc', 'số mũ × 3 thì thêm một'), ('Số nguyên tố khác', 'ba điều kiện'), ('So hai độ sâu', 'chỉ còn n = 3')],
        titles=['Bức tường mang 220 chữ số của 2 mũ 729 cộng 1, chữ số 3 in đậm. Bên dưới là ông thợ bện thừng với sợi dây ba nút, con mèo và cánh cửa cắm chìa khóa',
                'Các sợi thừng 513, 171, 57 và 19 mét. Ba sợi đầu đều được cắt làm ba đoạn bằng nhau',
                'Những cột khối trên các số lẻ từ 1 đến 27. Cột nào cũng có một khối cam, thêm một khối xanh cho mỗi thừa số 3 của số ấy',
                'Cầu thang bảy bậc cho các số mũ 1, 3, 9, 27, 81, 243, 729 với độ sâu từ 1 đến 7',
                'Ba phần cho ba viên sỏi thành một đống. Năm phần cho một đống ba viên và hai viên lẻ',
                'Hai cầu thang. Các thừa số 3 có 1, 2, 3, 4. Các thừa số 2 có 1, 3, 4, 5',
                'Từng cặp chồng khối với k = 1, 2, 3. Bình phương đòi 2, 4, 6 còn con số có 2, 3, 4',
                'Sáu bước từ con số dài đến đáp số duy nhất là 3']),
}


def wall(t, num):
    s, digits = Sheet(700, 330), str(GIANT)
    s.rect(6, 8, 688, 132, SAND, INK, 1.2, r=6)
    for i, c in enumerate(digits):
        row, k = divmod(i, 55)
        s.text(18 + k * 12.3, 38 + row * 29, c, ORANGE if c == '3' else INK, size=17, bold=c == '3')
    s.line(6, 316, 694, 316, GREY, 2)
    s.ring(130, 296, 58, 18, '#b08a5b', 9, dash='')
    s.ring(130, 280, 50, 14, '#b08a5b', 8, dash='')
    s.add(kit.person(('magnus', dict(h=138, coat='#7b5a3a', hair='#8d8a86')), 130, 284, .92, 1, 10))
    s.curve([(172, 184), (210, 206), (250, 200), (290, 214), (330, 208)], '#b08a5b', 4)
    for x, y in ((214, 206), (252, 200), (292, 214)):
        s.dot(x, y, '#7a4a2b', 7)
    s.add(kit.cat(390, 314, .95, look=-1))
    s.rect(500, 158, 92, 158, '#c9a36f', INK, 2, r=5)
    s.dot(576, 240, INK, 4)
    s.line(576, 240, 606, 240, ORANGE, 5)
    s.ring(616, 240, 10, 10, ORANGE, 5, dash='')
    s.text(546, 196, '2⁷²⁹ + 1', bold=True, size=17)
    s.text(420, 176, t['key'], size=16, italic=True)
    return s


def rope(t, num):
    s, x0, full = Sheet(700, 268), 30, 540
    for i, n in enumerate(CUTS):
        y, w = 40 + i * 58, full / 3**i
        s.line(x0, y, x0 + w, y, '#b08a5b', 11)
        s.text(max(x0 + w + 14, x0 + 40), y + 6, f"{n} {t['metres']}", at='start', bold=True, size=17)
        if i < 3:
            for k in (1, 2):
                s.line(x0 + k * w / 3, y - 14, x0 + k * w / 3, y + 14, ORANGE, 2.5)
            s.arrow(x0 + w / 6, y + 12, x0 + w / 6, y + 46, INK, 2)
            s.text(x0 + w / 3 + 14, y + 36, t['cut'], at='start', size=15)
    s.text(690, 240, '513 = 3 · 3 · 3 · 19', at='end', size=17)
    return s


def blocks(t, num):
    s, base, u = Sheet(700, 262), 176, 47
    for i, (n, k, d) in enumerate(THREES):
        x = 24 + i * u
        for j in range(d):
            s.rect(x, base - 34 * (j + 1), 38, 30, ORANGE if j == 0 else BLUE, r=4, opacity=.9 if j == 0 else .6)
        s.text(x + 19, base + 22, n, bold=k > 0)
    s.line(14, base + 2, 686, base + 2, INK, 1.5)
    s.text(676, base + 46, t['exponent'], at='end', size=15)
    s.rect(24, 230, 20, 18, ORANGE, r=4, opacity=.9)
    s.text(52, 245, t['always'], at='start', size=15)
    s.rect(230, 230, 20, 18, BLUE, r=4, opacity=.6)
    s.text(258, 245, t['ofn'], at='start', size=15)
    return s


def stair(t, num):
    s, base, w, h = Sheet(700, 298), 250, 88, 29
    for i, (n, d) in enumerate(STAIR):
        x = 60 + i * w
        s.rect(x, base - d * h, w, d * h, BLUE, r=0, opacity=.12 + .04 * i)
        s.line(x, base - d * h, x + w, base - d * h, INK, 3)
        s.line(x, base - d * h, x, base - (d - 1) * h, INK, 3)
        s.text(x + w / 2, base - d * h - 9, d, ORANGE if i == 6 else INK, size=19, bold=True)
        s.text(x + w / 2, base + 22, n)
    s.line(54, base, 682, base, INK, 1.5)
    s.text(14, 24, t['threes'], at='start', size=15)
    s.text(676, 293, t['exponent'], at='end', size=15)
    return s


def pebbles(t, num):
    s = Sheet(700, 232)
    for x0, parts, words in ((30, ['x²', '−x', '+1'], t['heap']), (320, ['x⁴', '−x³', '+x²', '−x', '+1'], t['left'])):
        for i, part in enumerate(parts):
            x = x0 + i * 70
            s.cell(x, 18, 60, 36, part, GREY, .15)
            s.arrow(x + 30, 60, x + 30, 92, INK, 2)
            loose = i >= len(parts) - len(parts) % 3 and len(parts) % 3
            s.path(f'M{x + 16} 118C{x + 14} 104 {x + 44} 102 {x + 45} 117C{x + 46} 132 {x + 17} 132 {x + 16} 118Z', fill=ORANGE if loose else '#a9a69c', stroke=INK, width=1.5)
        s.ring(x0 + 100, 117, 104, 25, BLUE, 2.5, dash='')
        s.text(x0 + 100, 168, t['heap3'], BLUE, size=15)
        s.text(x0 + (100 if len(parts) == 3 else 170), 206, words, bold=True)
    return s


def twos(t, num):
    s, base, h, w = Sheet(700, 268), 206, 28, 68
    for x0, steps, words, colour in ((20, STAIR[:4], t['t3'], BLUE), (375, TWOS, t['t2'], ORANGE)):
        for i, (n, d) in enumerate(steps):
            x = x0 + i * w
            for j in range(d):
                s.rect(x + 3, base - h * (j + 1) + 2, w - 6, h - 4, colour, r=3, opacity=.35)
            s.text(x + w / 2, base - d * h - 8, d, bold=True, size=18)
            s.text(x + w / 2, base + 22, f'n = {n}', size=15)
        s.line(x0 - 4, base + 2, x0 + 4 * w + 4, base + 2, INK, 1.5)
        s.text(x0 + 2 * w, base + 52, words, size=16)
    s.arrow(434, base - h - 4, 434, base - 3 * h + 2, INK, 2.5)
    s.text(372, base - 4 * h - 4, t['double'], at='start', size=15, bold=True)
    return s


def stacks(t, num):
    s, base, h = Sheet(700, 292), 214, 28
    for k in (1, 2, 3):
        x = 50 + (k - 1) * 224
        for dx, count, colour in ((0, 2 * k, BLUE), (84, k + 1, ORANGE)):
            for j in range(count):
                s.rect(x + dx, base - h * (j + 1) + 2, 58, h - 4, colour, r=3, opacity=.4)
            for j in range(count, 2 * k):
                s.rect(x + dx + 1, base - h * (j + 1) + 3, 56, h - 6, 'none', GREY, 1.2, r=3)
            s.text(x + dx + 29, base + 20, t['square'] if dx == 0 else t['has'], size=14)
            s.text(x + dx + 29, base + 42, count, bold=True, size=18)
        s.text(x + 71, base + 68, f"k = {k}: {t['enough'] if k == 1 else t['short']}", bold=k == 1)
    s.line(30, base + 1, 670, base + 1, INK, 1.5)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (wall, rope, blocks, stair, pebbles, twos, stacks, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
