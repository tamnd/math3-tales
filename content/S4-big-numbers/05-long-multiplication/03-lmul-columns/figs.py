"""The pictures of S4 5.3: the floor of the boat shed, 25 rows of 46 tiles, from above.

The first 5 rows are sand, and the rows of the second line of the sum are blue. So the two lines of the written sum have the same two colours.
"""
# ruff: noqa: E501
import sys
from pathlib import Path

from landing import CREAM, DARK, INK, RUST
from lighthouse import GOLD, TINTS, guest, quay, rectangle
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from flooring import above, barrow, barrow_above, boards, paper, scissors, squared, stick, written  # noqa: E402

WIDE, ROWS = 46, (5, 20)
A, X, Y = 11.5, 92, 64
SAND, BLUE = TINTS[:2]
HOME = (13, 34)
assert WIDE * ROWS[0] == 230 and WIDE * 2 == 92 and WIDE * ROWS[1] == 920 == 10 * 92 and 230 + 920 == 1150 and 230 + 92 == 322
assert HOME[0] * 4 == 52 and HOME[0] * 3 == 39 and HOME[0] * 30 == 390 and 52 + 390 == 442 == HOME[0] * HOME[1]

TEXT = {
    'en': dict(shed='The floor of the boat shed from above: five rows of 46 tiles lie at the top, and twenty rows are missing', note="Oliver's sum 46 times 25 with the lines 230 and 92 and the result 322; William with a cart in which nine sticks and two tiles lie",
               two='The same floor with two more rows, and beside it an empty cart', ten='Ten strips, and each strip has two rows and 92 tiles', tie='The beginning of ten strips; the first tile of each strip is marked, and ten marked tiles lie beside them as one stick, with an empty place under it',
               sum='The full floor in two colours and the written sum 46 times 25 with two lines in the same colours', home='A short strip of squared paper with 4 rows and a long one with 30 rows, scissors, and the sum 13 times 34 without its result'),
    'vi': dict(shed='Sàn nhà để thuyền nhìn từ trên xuống: phía trên đã lát năm hàng, mỗi hàng 46 viên, còn thiếu hai mươi hàng', note='Phép nhân 46 nhân 25 của Oliver có hai dòng 230 và 92, kết quả 322; ông William đẩy xe chở chín bó và hai viên gạch',
               two='Vẫn sàn ấy, thêm hai hàng nữa, bên cạnh là chiếc xe trống', ten='Mười dải gạch, mỗi dải có hai hàng và 92 viên', tie='Phần đầu của mười dải gạch; viên đầu tiên của mỗi dải tô vàng, bên cạnh là một bó mười viên vàng, phía dưới còn một chỗ trống',
               sum='Cả sàn nhà có hai màu, bên cạnh là phép nhân 46 nhân 25 đặt theo cột với hai dòng tô hai màu ấy', home='Một mảnh giấy kẻ ô có 4 hàng và một mảnh có 30 hàng, một chiếc kéo, và phép nhân 13 nhân 34 chưa có kết quả'),
}


def shed(s, laid):
    """The floor with its chalk line after 5 rows. laid: pairs (how many rows, colour) from the top."""
    boards(s, X, Y, WIDE * A, 25 * A)
    row = 0
    for rows, tint in laid:
        rectangle(s, X, Y + row * A, WIDE, rows, A, tints=[tint])
        row += rows
    s.line(X, Y + 5 * A, X + WIDE * A, Y + 5 * A, CREAM, 5)
    s.rect(X, Y, WIDE * A, 25 * A, 'none', INK, 4)
    s.text(X + WIDE * A / 2, Y - 14, WIDE, size=28, bold=True)
    for top, rows in ((0, 5), (5, 20)):
        s.path(f'M{X - 12} {Y + top * A + 3} h-10 V{Y + (top + rows) * A - 3} h10', stroke=DARK, width=3, opacity=0)
        s.text(X - 30, Y + (top + rows / 2) * A + 10, rows, at='end', size=28, bold=True)


def draw(lang, t, num):
    second = ('920', 0) if lang == 'en' else ('92', 1)
    # 1: five rows lie, twenty are missing
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f6ead0')
    shed(s, [(5, SAND)])
    s.add(above('william', 470, 152, 1, 180), above('oliver', 230, 250, 1, 180), above('alice', 320, 262, 1, 160))
    s.save('01', lang, t['shed'])

    # 2: Oliver's sum, and the cart that comes
    s = Sheet(700, 430)
    quay(s, 300, door_at=None)
    paper(s, 34, 26, 236, 300, -2)
    written(s, 232, 92, WIDE, 25, [('230', 0), ('92', 0)], 322, lang, 46, places=3.9, lines=1.06)
    s.add(guest('william', 384, 396, 1.6, 1, -12))
    load = ''.join(stick(-22 + (i % 2) * 62, -87 - (i // 2) * 15, 1) for i in range(8)) + stick(-22, -147, 1) + f'<rect x="12" y="-167" width="20" height="20" fill="{SAND}"/><rect x="36" y="-167" width="20" height="20" fill="{SAND}"/>'
    s.add(barrow(552, 396, 1.15, load))
    s.save('02', lang, t['note'])

    # 3: two rows, and the cart is empty
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f6ead0')
    shed(s, [(5, SAND), (2, BLUE)])
    s.add(barrow_above(390, 232, 1.05, 0), above('william', 266, 232, 1, -90), above('oliver', 540, 262, 1, 150))
    s.save('03', lang, t['two'])

    # 4: ten strips of two rows
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#f6ead0')
    for i in range(10):
        rectangle(s, 50, 20 + i * 37, WIDE, 2, 11.5, tints=[BLUE])
        s.text(50 + WIDE * 11.5 + 44, 20 + i * 37 + 21, 92, size=27, bold=True)
    s.save('04', lang, t['ten'])

    # 5: ten first tiles make one stick
    s = Sheet(700, 372)
    s.rect(0, 0, 700, 372, '#f6ead0')
    a, high, cols = 15, 35, 15
    for i in range(10):
        y = 14 + i * high
        rectangle(s, 30, y, cols, 2, a, tints=[BLUE])
        s.rect(30, y, a, a, GOLD, RUST, 3)
        s.path(f'M{30 + cols * a - 7} {y - 3} l8 9 l-7 9 l7 9 l-6 11 h20 v-38 Z', fill='#f6ead0')
    s.path('M286 110 H402 M386 96 L404 110 L386 124', stroke=RUST, width=5, opacity=0)
    s.add(stick(548, 131, 3.6, GOLD))
    s.path('M440 200 h216 v50 h-216 Z', stroke=DARK, width=2.4, opacity=0, extra='stroke-dasharray="9 7"')
    s.text(548, 238, '?', size=36, bold=True)
    s.save('05', lang, t['tie'])

    # 6: the floor and the two lines of the sum
    s = Sheet(700, 350)
    s.rect(0, 0, 700, 350, '#f6ead0')
    a, x, y = 7.6, 62, 82
    rectangle(s, x, y, WIDE, 25, a, down=ROWS, tints=[SAND, None, BLUE])
    s.text(x + WIDE * a / 2, y - 14, WIDE, size=26, bold=True)
    s.text(x - 12, y + 2.5 * a + 9, 5, at='end', size=26, bold=True)
    s.text(x - 12, y + 15 * a + 9, 20, at='end', size=26, bold=True)
    paper(s, 450, 22, 220, 306, 1)
    written(s, 634, 84, WIDE, 25, [('230', 0), second], 1150, lang, 44, places=4.1, colours=[SAND, BLUE], mark=(1, RUST), lines=1.12)
    s.save('06', lang, t['sum'])

    # 7: at home
    s = Sheet(700, 400)
    s.rect(0, 0, 700, 400, '#dfe8d2')
    squared(s, 60, 60, 13, 4, 11)
    squared(s, 250, 40, 13, 30, 11)
    for x, y, n in ((60 + 71, 50, 13), (250 + 71, 30, 13)):
        s.text(x, y, n, size=24, bold=True)
    s.text(50, 60 + 22 + 8, 4, at='end', size=24, bold=True)
    s.text(240, 40 + 165 + 8, 30, at='end', size=24, bold=True)
    s.add(scissors(124, 240, 1.3, 90))
    paper(s, 450, 50, 200, 300, 2)
    written(s, 610, 116, HOME[0], HOME[1], [], ' ', lang, 46, places=3.3)
    s.save('07', lang, t['home'])


both(draw, TEXT)
