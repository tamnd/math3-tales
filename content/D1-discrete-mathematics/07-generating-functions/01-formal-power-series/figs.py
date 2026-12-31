"""The eight pictures of D1 7.1, drawn from the cards on the lines."""
import sys
from pathlib import Path

from sheet import BLUE, GREY, INK, ORANGE, SAND, Sheet, both
from sums import COLOURS, DICE, PRODUCT, SHIRTS, THREE, TOWELS, bundles

sys.path.append(str(Path(__file__).parents[1]))
from washing import key, washing

TEXT = {
    'en': dict(
        shirts='shirts', towels='towels', peg='number of the peg', card='card 2 on peg 1: two bundles of one shirt', off='wrong peg', wrong="Oliver's line", right='peg 1 and peg 1 make peg 2',
        two='1 shirt + 1 towel = 2 pieces', pieces='pieces in the parcel', products='products', sum='sum', turned='towels, turned', line='shirts', moved='times x²',
        five='five pieces', across='bundles of towels', down='bundles of shirts',
        dice='sum of the two dice', ways='number of throws', stripe='peg {}', total='sum {}',
        road=[('Peg and card', 'the size and how many'), ('A line A', 'all cards as one thing'), ('All pairs', '24 parcels on the floor'),
              ('Turn and slide', 'the pegs add up to n'), ('The product', 'pegs add, cards multiply'), ('No end?', 'n + 1 terms are enough')],
        titles=['Two washing lines with numbered pegs. Shirts: 0, 2, 1, 3, 0, 0. Towels: 0, 1, 2, 0, 1, 0',
                'Oliver multiplies the cards on each peg and gets 0, 2, 2, 0. Beside it one shirt and one towel make two pieces',
                'A table of 6 bundles of shirts and 4 bundles of towels with the number of pieces in each parcel. Eight squares have a 5',
                'The shirt line above the turned towel line. Under the columns stand the products 0, 2, 0, 6, 0, 0 with the sum 8',
                'The shirt line 0, 2, 1, 3 and the same cards two pegs further, with two zeros in front',
                'A table of products of the lines 1, 2, 3, 4, 5 and 1, 1, 1, 1, 1. The squares whose pegs add up to 3 are coloured. The sums are 1, 3, 6, 10, 15',
                'A line with the cards 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 on the pegs 2 to 12',
                'Six steps: peg and card, a line, all pairs, turn and slide, the product, no end']),
    'vi': dict(
        shirts='áo', towels='khăn', peg='số của kẹp', card='thẻ ghi 2 ở kẹp số 1: hai bó, mỗi bó một áo', off='nhầm kẹp', wrong='dây của Oliver', right='kẹp 1 với kẹp 1 làm thành kẹp 2',
        two='1 áo + 1 khăn = 2 món', pieces='số món trong gói', products='các tích', sum='tổng', turned='khăn (ngược)', line='áo', moved='nhân với x²',
        five='năm món', across='các bó khăn', down='các bó áo',
        dice='tổng của hai con xúc xắc', ways='số cách gieo', stripe='kẹp {}', total='tổng {}',
        road=[('Kẹp và thẻ', 'cỡ và số lượng'), ('Một dây A', 'mọi thẻ gộp thành một vật'), ('Mọi cặp', '24 gói trên sàn'),
              ('Quay rồi trượt', 'số kẹp cộng lại thành n'), ('Phép nhân', 'kẹp cộng, thẻ nhân'), ('Không có cuối?', 'chỉ cần n + 1 số hạng')],
        titles=['Hai dây phơi có kẹp đánh số. Dây áo: 0, 2, 1, 3, 0, 0. Dây khăn: 0, 1, 2, 0, 1, 0',
                'Oliver nhân hai thẻ ở mỗi kẹp và được 0, 2, 2, 0. Bên cạnh, một áo với một khăn là hai món',
                'Bảng 6 bó áo và 4 bó khăn, mỗi ô ghi số món của gói. Có tám ô ghi số 5',
                'Dây áo nằm trên dây khăn đã quay ngược. Dưới các cột là các tích 0, 2, 0, 6, 0, 0 với tổng 8',
                'Dây áo 0, 2, 1, 3 và cũng những thẻ ấy dời đi hai kẹp, phía trước là hai số 0',
                'Bảng tích của hai dây 1, 2, 3, 4, 5 và 1, 1, 1, 1, 1. Tô màu các ô có tổng số kẹp là 3. Các tổng là 1, 3, 6, 10, 15',
                'Sợi dây có các thẻ 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1 ở kẹp số 2 đến 12',
                'Sáu bước: kẹp và thẻ, một dây, mọi cặp, quay rồi trượt, phép nhân, không có cuối']),
}
GREEN, RED = '#398d76', '#b3261e'


def full(line, size):
    return (line + [0] * size)[:size]


def lines(t, num):
    s = Sheet(700, 260)
    at = washing(s, 180, 66, full(SHIRTS, 7), 66, name=t['shirts'], hot=(1,))
    washing(s, 180, 182, full(TOWELS, 7), 66, colour=ORANGE, name=t['towels'])
    s.text(at(0) - 12, 24, t['peg'] + ':', at='end', size=14, italic=True)
    s.line(at(0) - 6, 26, at(0) - 2, 38, GREY, 1.2)
    s.line(at(1), 110, at(1), 118, GREY, 1.2)
    s.text(at(1) - 19, 132, t['card'], at='start', size=14, italic=True)
    return s


def wrong(t, num):
    s = Sheet(700, 330)
    at = washing(s, 210, 50, full(SHIRTS, 4), 66, name=t['shirts'], mist=False, hot=(1,))
    washing(s, 210, 146, full(TOWELS, 4), 66, colour=ORANGE, name=t['towels'], mist=False, hot=(1,))
    washing(s, 210, 256, [a * b for a, b in zip(SHIRTS, TOWELS, strict=False)], 66, colour=GREY, name=t['wrong'], mist=False, hot=(1,), hot_colour=INK)
    s.line(at(1) - 24, 299, at(1) + 24, 263, RED, 3)
    s.text(at(1), 320, t['off'], RED, size=15, bold=True)
    s.text(at(1) + 33, 124, '·', size=26, bold=True)
    s.line(at(1) - 26, 206, at(3) + 26, 206, GREY, 1.2)
    x = 560
    s.rect(x - 78, 66, 58, 40, BLUE, BLUE, 2, 6, .2)
    s.text(x - 49, 92, 1, bold=True, size=18)
    s.text(x, 94, '+', size=22, bold=True)
    s.rect(x + 20, 66, 58, 40, ORANGE, ORANGE, 2, 6, .2)
    s.text(x + 49, 92, 1, bold=True, size=18)
    s.text(x, 136, t['two'], size=15, bold=True)
    s.arrow(x, 150, x, 196, INK, 2)
    s.text(x, 222, t['right'], size=14)
    return s


def floor(t, num):
    s, x0, y0, w, h = Sheet(700, 372), 236, 80, 84, 42
    left, top = bundles(SHIRTS), bundles(TOWELS)
    s.text(x0 + 2 * w, 24, t['across'], size=15, italic=True)
    s.text(x0 - 60, 60, t['down'], at='end', size=15, italic=True)
    for j, (b, _) in enumerate(top):
        s.rect(x0 + j * w + 16, 36, w - 32, 32, ORANGE, ORANGE, 1.5, 6, .15)
        s.text(x0 + j * w + w / 2, 58, b, bold=True)
    for i, (a, _) in enumerate(left):
        y = y0 + i * h
        s.rect(x0 - 62, y + 4, 48, h - 8, BLUE, BLUE, 1.5, 6, .15)
        s.text(x0 - 38, y + 27, a, bold=True)
        for j, (b, _) in enumerate(top):
            hit = a + b == 5
            s.rect(x0 + j * w + 2, y + 2, w - 4, h - 4, GREEN if hit else SAND, GREEN if hit else None, 2, 4, .3 if hit else 1)
            s.text(x0 + j * w + w / 2, y + 27, a + b, bold=hit)
    key(s, x0, y0 + 6 * h + 26, GREEN, t['five'])
    return s


def turned(t, num):
    s = Sheet(700, 318)
    x0, step = 210, 76
    top, low = full(SHIRTS, 6), full(TOWELS, 6)[::-1]
    for k in (1, 3):
        s.rect(x0 + k * step - 30, 14, 60, 268, GREEN, None, 0, 8, .12)
    at = washing(s, x0, 52, top, step, name=t['shirts'], mist=False, hot=(1, 3))
    washing(s, x0, 160, low, step, colour=ORANGE, name='', mist=False, hot=(1, 3), pegs=False, post=False)
    s.text(x0 - 61, 186, t['turned'], at='end', bold=True)
    for k in range(6):
        s.text(at(k), 146, 5 - k, size=14)
        s.text(at(k), 116, '·', size=24, bold=True)
        s.text(at(k), 236, '=', size=16)
        s.text(at(k), 264, top[k] * low[k], bold=top[k] * low[k] > 0, size=18)
        if k < 5:
            s.text(at(k) + step / 2, 264, '+')
    s.text(x0 - 61, 264, t['products'], at='end')
    s.text(at(5), 304, f"{t['sum']} = {PRODUCT[5]}", bold=True, size=18)
    return s


def moved(t, num):
    s = Sheet(700, 250)
    at = washing(s, 190, 50, full(SHIRTS, 6), 72, name=t['line'], hot=(1, 2, 3))
    washing(s, 190, 178, [0, 0] + SHIRTS, 72, name=t['moved'], hot=(3, 4, 5), colour=GREEN)
    for k in (1, 2, 3):
        s.arrow(at(k) + 8, 96, at(k + 2) - 8, 150, GREY, 1.8, head=9)
    return s


def stripes(t, num):
    n, s, x0, y0, c = 5, Sheet(700, 372), 200, 70, 52
    tint = [(BLUE, .08)] * 3 + [(ORANGE, .3)] + [(BLUE, .08)]
    s.text(x0 - 56, 28, t['shirts'], at='end', bold=True)
    s.text(x0 + 2.5 * c, 18, t['towels'], bold=True)
    for k in range(n):
        s.text(x0 + k * c + c / 2, 58, 1, bold=True)
        s.text(x0 - 18, y0 + k * c + 32, COLOURS[k], bold=True)
        s.text(x0 - 56, y0 + k * c + 32, t['stripe'].format(k), at='end', size=14)
        s.text(x0 + k * c + c / 2, 38, t['stripe'].format(k), size=14)
    for i in range(n):
        for j in range(n - i):
            colour, o = tint[i + j]
            s.rect(x0 + j * c + 2, y0 + i * c + 2, c - 4, c - 4, colour, None, 0, 4, o)
            s.text(x0 + j * c + c / 2, y0 + i * c + 32, COLOURS[i], bold=i + j == 3)
    for d in range(n):
        s.rect(500, y0 + d * 46, 150, 36, tint[d][0], None, 0, 5, tint[d][1])
        s.text(514, y0 + d * 46 + 24, t['stripe'].format(d), at='start', size=15)
        s.text(636, y0 + d * 46 + 24, t['total'].format(THREE[d]), at='end', bold=True)
    s.text(575, 52, t['pieces'], size=14, italic=True)
    return s


def dice(t, num):
    s = Sheet(700, 330)
    x0, step, base, u = 96, 50, 250, 32
    for n in range(2, 13):
        x = x0 + (n - 2) * step
        s.rect(x - 17, base - DICE[n] * u, 34, DICE[n] * u, ORANGE if n == 7 else BLUE, opacity=.8)
        s.text(x, base - DICE[n] * u - 8, DICE[n], bold=True)
        s.text(x, base + 24, n)
    s.line(x0 - 30, base, x0 + 10 * step + 30, base, GREY, 2)
    s.text(x0 + 5 * step, base + 54, t['dice'], size=15)
    s.text(x0 - 30, 30, t['ways'], at='start', size=15)
    return s


def road(t, num):
    s = Sheet(700, 215)
    s.road(t['road'])
    return s


def draw(lang, t, num):
    pictures = (lines, wrong, floor, turned, moved, stripes, dice, road)
    for n, (picture, title) in enumerate(zip(pictures, t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
