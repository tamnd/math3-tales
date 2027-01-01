"""The pictures of S2 1.2: the order 246, the table with 642, two baskets, and the same table with 246.

The order is data, and the wrong table has the same three digits from right to left.
"""
import sys
from pathlib import Path
from random import Random

import kit
from lane import DARK, WILLOW, WILLOW_EDGE, cottage, guest, lane, raft, rod, table, willow
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from door import cloth, greta_undoes, plate, slip, tub, yard  # noqa: E402

ORDER = 246
DIGITS = tuple(int(d) for d in str(ORDER))                 # for the blue, the red and the plain tray
WRONG = DIGITS[::-1]                                       # Oliver begins with the loose rods
PLATES = (4, 6, 2)                                         # the slips of "Now you"
ROLLS = (5, 4, 3)
assert DIGITS == (2, 4, 6) and 100 * WRONG[0] + 10 * WRONG[1] + WRONG[2] == 642
assert sum(ROLLS) == 12 and sorted(PLATES) == sorted(DIGITS) and PLATES not in (DIGITS, WRONG)
NUMBERS = sorted({100 * a + 10 * b + c for a in DIGITS for b in DIGITS for c in DIGITS if len({a, b, c}) == 3})
assert NUMBERS == [246, 264, 426, 462, 624, 642]           # the answers of "Now you"

TEXT = {
    'en': dict(wrong='The counting table. Six big bundles in the blue tray, four bundles in the red tray, two loose rods in the plain tray, and a slip with 246', bath='Alice looks out of a woven basket that is as big as a bath. Oliver, Greta and the cat are beside it',
               two='Two big bundles on the left and two loose rods on the right, and a slip with a 2 under each', undo='Only a low ring is left of the big basket. Alice stands in it, rods lie everywhere, and Greta pulls one more rod out of the ring',
               cards='The three trays are empty, and the cards under them say 2, 4 and 6', right='Two big bundles in the blue tray, four bundles in the red tray, six loose rods in the plain tray, and the cards 2, 4, 6',
               rolls='A basket with twelve rolls stands on the sand, and Alice holds her foot beside it', home='Three plates in a row on a blue, a red and a yellow napkin, with the slips 4, 6 and 2'),
    'vi': dict(wrong='Bàn đếm que: khay xanh có sáu bó to, khay đỏ có bốn bó, khay gỗ có hai que lẻ, và một tờ giấy ghi 246', bath='Alice ló ra khỏi một chiếc giỏ to như bồn tắm. Oliver, bà Greta và mèo Euclid ở bên cạnh',
               two='Hai bó to ở bên trái, hai que lẻ ở bên phải, dưới mỗi bên có tờ giấy ghi số 2', undo='Chiếc giỏ to chỉ còn một vành thấp. Alice đứng trong đó, que nằm khắp nơi, bà Greta đang rút thêm một que ra khỏi vành giỏ',
               cards='Ba khay đều trống, các thẻ bên dưới ghi 2, 4 và 6', right='Hai bó to ở khay xanh, bốn bó ở khay đỏ, sáu que lẻ ở khay gỗ, các thẻ ghi 2, 4, 6',
               rolls='Chiếc giỏ đựng mười hai cái bánh mì đặt trên cát, Alice đứng bên cạnh', home='Ba cái đĩa xếp liền nhau trên khăn xanh, khăn đỏ, khăn vàng, với các tờ giấy ghi 4, 6 và 2'),
}


def roll(x, y, k=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})"><ellipse rx="15" ry="11" fill="#d99a4e" stroke="{DARK}" stroke-width="2"/>'
            '<path d="M-7 -4 Q0 -8 7 -4" fill="none" stroke="#f6dfb2" stroke-width="3" stroke-linecap="round"/></g>')


def draw(lang, t, num):
    # 1: what Oliver laid on the table
    s = Sheet(700, 450)
    yard(s)
    top = table(s, 22, 42, .94, *WRONG)
    s.add(slip(top.digit('red')[0], top.digit('red')[1] + 22, str(ORDER), .95, -3))
    s.save('01', lang, t['wrong'])

    # 2: the bread basket
    s = Sheet(700, 400)
    lane(s, 130, houses=False)
    s.add(willow(40, 170, .9), cottage(588, 190, 1.15), kit.person('oliver', 78, 356, 1.4, 1, 10), guest('greta', 636, 372, 1.15, -1))
    s.add(tub(330, 366, 330, 150, 12, inside=kit.person('alice', 322, 336, 1.45, 1, 30)))
    s.add(kit.cat(534, 372, 1.3, '#26241f', -1))
    s.save('02', lang, t['bath'])

    # 3: two and two
    s = Sheet(700, 330)
    s.rect(0, 0, 700, 330, '#fbf3e2')
    s.line(350, 30, 350, 300, '#c9b68c', 3, '4 9')
    s.add(raft(98, 210, 1.15), raft(254, 210, 1.15), rod(480, 210, 1.15), rod(560, 210, 1.15))
    s.add(slip(176, 274, '2', .9, 0, 74), slip(520, 274, '2', .9, 0, 74))
    s.save('03', lang, t['two'])

    # 4: Greta undoes the basket
    s = Sheet(700, 400)
    lane(s, 110, houses=False)
    dice = Random(11)
    for _ in range(30):
        x, y = dice.uniform(60, 440), dice.choice((dice.uniform(214, 262), dice.uniform(356, 388)))
        s.add(rod(x, y, .6, dice.choice((-1, 1)) * dice.uniform(70, 110)))
    s.add(tub(270, 340, 330, 36, 4, inside=kit.person('alice', 262, 336, 1.45, 1, 50)))
    hand = (560 - 44 * 1.3, 366 - 101 * 1.3)
    d = f'M414 306 q14 -30 26 -18 t24 -22 t20 -18 L{hand[0] + 34:.0f} {hand[1] - 16:.0f}'      # one rod, still bent from the weaving
    s.add(greta_undoes(560, 366, 1.3, -1), *(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>' for c, w in ((WILLOW_EDGE, 11), (WILLOW, 6.5))),
          f'<circle cx="{hand[0]:.0f}" cy="{hand[1]:.0f}" r="6.4" fill="{kit.SKIN}"/>')
    s.save('04', lang, t['undo'])

    # 5: the digits lie under the trays
    s = Sheet(700, 440)
    yard(s)
    table(s, 22, 42, .94, digits=DIGITS)
    s.save('05', lang, t['cards'])

    # 6: two hundred and forty-six
    s = Sheet(700, 440)
    yard(s)
    table(s, 22, 42, .94, *DIGITS, digits=True)
    s.save('06', lang, t['right'])

    # 7: the basket for the baker
    s = Sheet(700, 360)
    lane(s, 130, houses=False)
    s.add(willow(50, 170, .9), cottage(588, 190, 1.15))
    heap = ''.join(roll(330 + 38 * (i - (n - 1) / 2), 240 - 27 * row, 1.2) for row, n in enumerate(ROLLS) for i in range(n))
    assert heap.count('<ellipse') == 12
    s.add(tub(330, 324, 216, 66, 6, inside=heap), kit.person('alice', 150, 330, 1.45, 1, 10), guest('greta', 620, 336, 1.15, -1), kit.cat(500, 332, 1.3, '#26241f', -1))
    s.save('07', lang, t['rolls'])

    # 8: now you
    s = Sheet(700, 290)
    cloth(s)
    for x, name, digit in zip((138, 350, 562), ('blue', 'red', 'plain'), PLATES, strict=True):
        s.add(plate(x, 145, name), slip(x, 145, str(digit), 1, 0, 80))
    s.save('08', lang, t['home'])


both(draw, TEXT)
