"""The pictures of S2 8.5: one strip with the parts 28 and 42 and the whole 70, and three stories that hide one number each.

The strip has the unit 6 in each picture of the story.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
import kit
from floor import goat, hand, paper_sheet, pie, sheep, studio, swallow, table_top
from landing import crown
from lane import INK, RED, strips
from sheet import Sheet, both

ONE, TWO, U = 28, 42, 6
WHOLE = ONE + TWO
assert WHOLE == 70 and 28 + 2 == 30 and 30 + 40 == WHOLE and WHOLE - 30 == 40 and 40 + 2 == TWO and WHOLE - TWO == ONE
ABEL = WHOLE + ONE
assert ABEL == 98 and 50 + ABEL * U <= 650
WHITE, BLUE_PART = 9, 6
assert WHITE + BLUE_PART == 15
MID = (700 - WHOLE * U) // 2

TEXT = {
    'en': dict(left='A strip of two parts lies alone on a floor, 28 is white and 42 is blue, and the whole is 70', king='A king with a paper crown stands between 28 pies on the left and 42 pies on the right. Below them lies the strip, and a hand covers the number for the whole',
               birds='28 swallows fly away from a roof, and 42 swallows still sit on it. Below lies the strip, its part 28 is folded under, and a hand covers the number of the other part', abel='The upper strip has the parts 28 and 42, and the whole 70. The lower strip begins with 70 sheep, then come 28 goats, and it is longer',
               three='The same strip three times. Beside the crown the whole has a question mark, beside the swallow the blue part has one, beside the goat the white part has one', home='A strip of squares, some of them white and some of them blue'),
    'vi': dict(left='Một băng giấy gồm hai phần nằm trơ trọi trên sàn, 28 màu trắng, 42 màu xanh, tất cả là 70', king='Một ông vua đội vương miện giấy đứng giữa 28 chiếc bánh bên trái và 42 chiếc bánh bên phải. Bên dưới là băng giấy, một bàn tay che số tất cả',
               birds='28 con én bay khỏi mái nhà, 42 con vẫn đậu. Bên dưới là băng giấy, phần 28 đã gập đi, một bàn tay che số của phần kia', abel='Băng trên có hai phần 28 và 42, tất cả là 70. Băng dưới bắt đầu bằng 70 con cừu, tiếp theo là 28 con dê, và dài hơn',
               three='Vẫn băng giấy ấy vẽ ba lần. Cạnh vương miện, dấu hỏi ở chỗ tất cả. Cạnh con én, dấu hỏi ở phần xanh. Cạnh con dê, dấu hỏi ở phần trắng', home='Một băng giấy gồm các ô vuông, có ô trắng và ô xanh'),
}


def pies(s, x, y, n, columns, step=27):
    for i in range(n):
        s.add(pie(x + step * (i % columns), y + step * (i // columns)))


def swallows(s):
    """28 swallows in the air and 42 on the tiles of a roof."""
    s.poly([(30, 256), (90, 172), (560, 172), (620, 256)], RED, INK, 2.4)
    for j in (200, 228):
        s.line(70 - (j - 200) * .7, j, 580 + (j - 200) * .7, j, '#8e2f25', 2)
    for i in range(TWO):
        row, place = divmod(i, 14)
        s.add(swallow(108 + place * 34 - row * 4, 173 + 28 * row, .72, fly=False))
    for i in range(ONE):
        row, place = divmod(i, 7)
        s.add(swallow(232 + place * 66 + row * 12, 30 + row * 31 + 10 * (place % 2) - 4, .55, -12))


def draw(lang, t, num):
    # 1: a strip without a story
    s = studio(270, 50, scraps=((52, 110),))
    strips(s, MID, 146, [ONE, TWO], U, h=62, whole=WHOLE, size=30)
    s.save('01', lang, t['left'])

    # 2: the hungry king
    s = studio(440, 250)
    for x, n in ((20, 4), (480, 6)):                         # two white cloths, one for each part of the day
        s.rect(x, 22, 198, 36 + 27 * (n - 1), '#fffdf7', INK, 2, r=10)
    pies(s, 38, 40, ONE, 7)
    pies(s, 498, 40, TWO, 7)
    s.add(kit.person('oliver', 350, 268, 1.55, 1), crown(350, 100, 1.25))
    strips(s, MID, 352, [ONE, TWO], U, h=56, whole=' ', size=28)               # the number for the whole lies under the hand
    hand(s, 350, 292, 'oliver', 0, 1.15)
    s.save('02', lang, t['king'])

    # 3: the swallows
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 256, '#dfeef2')
    s.rect(0, 256, 700, 144, '#f6eedd')
    swallows(s)
    strips(s, MID, 286, [ONE, TWO], U, labels=[str(ONE), ''], h=56, folded=(0,), size=28)
    hand(s, MID + U * (ONE + TWO / 2), 294, 'alice', -6, 1.1)
    s.save('03', lang, t['birds'])

    # 4: seventy sheep and then the goats
    s = paper_sheet(310)
    strips(s, 50, 90, [ONE, TWO], U, h=56, whole=WHOLE, size=28)
    a, b, c = strips(s, 50, 206, [WHOLE, ONE], U, h=62, size=28, colours=(2, 3))
    s.add(sheep(a + 64, 258, 1.05), sheep(a + 130, 258, 1.05), sheep(b - 130, 258, 1.05), sheep(b - 64, 258, 1.05), goat(b + 34, 260, .95), goat(c - 36, 260, .95))
    s.save('04', lang, t['abel'])

    # 5: three question marks
    s = paper_sheet(440)
    for y, labels, whole in ((70, None, '?'), (208, [str(ONE), '?'], WHOLE), (346, ['?', str(TWO)], WHOLE)):
        strips(s, 200, y, [ONE, TWO], U, labels=labels, h=56, whole=whole, size=28)
    s.add(crown(106, 122, 1.7), swallow(104, 236, 1.5, -18), goat(104, 406, 1.6))
    s.save('05', lang, t['three'])

    # 6: fifteen squares
    s = table_top(150)
    for i in range(WHITE + BLUE_PART):
        s.rect(50 + 40 * i, 52, 40, 52, '#fffdf7' if i < WHITE else '#a9c9e8', INK, 2)
    s.save('06', lang, t['home'])


both(draw, TEXT)
