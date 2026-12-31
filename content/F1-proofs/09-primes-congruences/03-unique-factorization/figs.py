"""The 6 pictures of tale 9.3: letters to house 12, two ways down from 360, two bowls, house 60 in Even Street, the stamps of 360 in two heaps, the map."""
import os
import sys
from math import prod

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from postoffice import BLUE, GREY, INK, ORANGE, SAND, chart, stamp
from sheet import Sheet, both
from sums import even_recipes, recipe

TEXT = {
    'en': dict(
        titles=['Three letters to house 12', 'Two ways down from 360', 'Two bowls with the same product', 'House 60 in Even Street', 'The stamps of 360 in two heaps', 'What lies on what in tale 9.3'],
        house='house {}', street='Even Street', o='Oliver', a='Alice', same='the same six pieces', left='left bowl', right='right bowl', out='out together', stay='the products stay equal',
        boxes=[("Euclid's lemma", 'from tale 9.1'), ('There is a recipe', 'from Chapter 7'), ('No second recipe', 'stamps leave in pairs'),
               ('One recipe for each', 'number from 2 up'), ('Each divisor', 'is a choice of stamps')]),
    'vi': dict(
        titles=['Ba lá thư đến nhà số 12', 'Hai con đường từ 360 đi xuống', 'Hai chậu có tích bằng nhau', 'Nhà số 60 ở Phố Chẵn', 'Tem của 360 chia làm hai phần', 'Điều gì dựa vào điều gì trong truyện 9.3'],
        house='nhà số {}', street='Phố Chẵn', o='Oliver', a='Alice', same='vẫn sáu mảnh ấy', left='chậu trái', right='chậu phải', out='cùng rời chậu', stay='hai tích vẫn bằng nhau',
        boxes=[('Bổ đề Euclid', 'từ truyện 9.1'), ('Có công thức', 'từ Chương 7'), ('Không có công thức thứ hai', 'tem rời chậu từng đôi'),
               ('Mỗi số từ 2 trở lên', 'có một công thức duy nhất'), ('Mỗi ước', 'là một cách chọn tem')]),
}


def twelve(t, num):
    s, x = Sheet(700, 178), 14
    for ones in (0, 2, 10):
        s.rect(x, 14, 216, 144, SAND, INK, r=6)
        for i, p in enumerate(recipe(12)):
            stamp(s, x + 30 + 54 * i, 24, p, 46, 40, ORANGE, size=18)
        for k in range(ones):
            stamp(s, x + 10 + 40 * (k % 5), 72 + 36 * (k // 5), 1, 34, 30, GREY, .2, 15)
        if ones < 6:
            s.text(x + 108, 142, t['house'].format(12), size=18, bold=True)
        x += 228
    return s


def ways(t, num):
    s = Sheet(700, 330)
    trees = {
        't-o': (30, t['o'], [('36', 90), ('10', 240)], [('6', 40), ('6', 140), ('2', 210), ('5', 270)], [('2', 15, 0), ('3', 65, 0), ('2', 115, 1), ('3', 165, 1), ('2', 210, 2), ('5', 270, 3)]),
        't-a': (370, t['a'], [('8', 65), ('45', 225)], [('2', 15), ('2', 65), ('2', 115), ('5', 165), ('9', 250)],
                [('2', 15, 0), ('2', 65, 1), ('2', 115, 2), ('5', 165, 3), ('3', 225, 4), ('3', 275, 4)])}
    for x0, name, one, two, three in trees.values():
        s.text(x0 + 145, 22, name, size=17, bold=True)
        s.text(x0 + 145, 58, 360, size=22, bold=True)
        up = {0: 0, 1: 0, 2: 1, 3: 1} if name == t['o'] else {0: 0, 1: 0, 2: 0, 3: 1, 4: 1}
        for words, x in one:
            s.line(x0 + 145 + (x - 145) * .18, 66, x0 + x - (x - 145) * .1, 98, GREY, 2)
            s.text(x0 + x, 118, words, size=20)
        for i, (words, x) in enumerate(two):
            px = one[up[i]][1]
            s.line(x0 + px + (x - px) * .2, 126, x0 + x - (x - px) * .1, 162, GREY, 2)
            s.text(x0 + x, 182, words, size=20)
        for words, x, i in three:
            px = two[i][1]
            s.line(x0 + px + (x - px) * .2, 190, x0 + x, 222, GREY, 2)
            s.rect(x0 + x - 18, 226, 36, 36, {'2': BLUE, '3': ORANGE, '5': SAND}[words], INK, 1.5, 4, .4)
            s.text(x0 + x, 251, words, size=20, bold=True)
    s.path('M30 276v12H670v-12', stroke=INK, width=1.5)
    s.text(350, 316, t['same'], size=18, bold=True)
    return s


def bowls(t, num):
    s = Sheet(700, 270)
    for x, name, rest in ((30, 'left', 2), (430, 'right', 3)):
        s.path(f'M{x} 96C{x + 10} 236 {x + 230} 236 {x + 240} 96Z', SAND, INK, 2.5)
        for i in range(rest):
            stamp(s, x + 30 + 48 * i, 114, '?', 42, 38, BLUE)
        s.text(x + 48 + 48 * rest, 140, '. . .', size=22, bold=True)
        s.text(x + 120, 236, t[name], size=18, bold=True)
    stamp(s, 214, 28, 7, 52, 42, ORANGE)
    stamp(s, 434, 28, 7, 52, 42, ORANGE)
    s.path('M190 108Q180 60 206 50', stroke=ORANGE, width=2.5)
    s.arrow(202, 52, 212, 48, ORANGE, 2.5)
    s.path('M510 108Q520 60 494 50', stroke=ORANGE, width=2.5)
    s.arrow(498, 52, 488, 48, ORANGE, 2.5)
    s.line(272, 49, 428, 49, ORANGE, 2.5, '6 4')
    s.text(350, 38, t['out'], ORANGE, size=17, bold=True)
    s.text(350, 160, '=', size=40, bold=True)
    s.text(350, 262, t['stay'], size=17)
    return s


def sixty(t, num):
    s = Sheet(700, 200)
    for x, stamps, colour in zip((20, 480), even_recipes(60), (BLUE, ORANGE), strict=True):
        s.rect(x, 30, 200, 116, SAND, INK, r=6)
        for i, p in enumerate(stamps):
            stamp(s, x + 26 + 80 * i, 52, p, 68, 54, colour)
    s.poly([(272, 74), (350, 26), (428, 74)], ORANGE, INK, 2, .35)
    s.rect(284, 74, 132, 84, '#fff', INK, 2)
    s.text(350, 124, 60, size=30, bold=True)
    s.arrow(226, 100, 278, 116, BLUE, 2.5)
    s.arrow(474, 100, 422, 116, ORANGE, 2.5)
    s.text(350, 186, t['street'], size=18)
    s.text(120, 134, '2 · 30 = 60', size=16)
    s.text(580, 134, '6 · 10 = 60', size=16)
    return s


def share(t, num):
    s = Sheet(700, 132)
    for x, stamps, colour in ((10, (2, 2, 3), BLUE), (316, (2, 3, 5), ORANGE)):
        s.rect(x, 12, 264, 108, SAND, INK, r=10)
        for i, p in enumerate(stamps):
            stamp(s, x + 26 + 76 * i, 24, p, 60, 46, colour)
        s.text(x + 132, 106, prod(stamps), size=22, bold=True)
    s.text(295, 76, '·', size=40, bold=True)
    s.text(640, 76, '= 360', size=26, bold=True)
    return s


def chain(t, num):
    s = Sheet(700, 372)
    spots = {'lemma': (430, 12), 'recipe': (60, 108), 'second': (430, 108), 'one': (245, 204), 'use': (245, 300)}
    colour = {'lemma': BLUE, 'recipe': BLUE, 'one': ORANGE}
    chart(s, {k: (*spots[k], *box, colour.get(k)) for k, box in zip(spots, t['boxes'], strict=True)},
          [('lemma', 'second'), ('recipe', 'one'), ('second', 'one'), ('one', 'use')], w=230)
    return s


def draw(lang, t, num):
    for n, (picture, title) in enumerate(zip((twelve, ways, bowls, sixty, share, chain), t['titles'], strict=True), 1):
        picture(t, num).save(f'{n:02d}', lang, title)


both(draw, TEXT)
