"""The pictures of S2 8.3: 132 stitches and 87 stitches, two strips that do not start at the same place, and the piece that sticks out.

Both strips have the unit 4 on the table, and the wall is the place where both must start.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from floor import hammer, hand, needle, paper_sheet, table_top, wall_and_table
from lane import CREAM, INK, RED, euclid_asleep, strips
from sheet import both

NELL, WILLIAM, U, WALL, EDGE = 132, 87, 4, 70, 660
MORE = NELL - WILLIAM
LATE = 288                                                   # where William's strip starts while the cat is in the way
assert MORE == 45 and 3 + 10 + 32 == MORE and 87 + 3 == 90 and 90 + 10 == 100 and 100 + 32 == NELL and NELL + WILLIAM == 219
assert WALL + U * NELL < LATE + U * WILLIAM < EDGE             # William's strip ends further to the right, and both lie on the table
EIGHT, FIVE, PEG, LEFT, IN = 8, 5, 62, 46, 346
assert EIGHT - FIVE == 3 and EIGHT + FIVE + 3 == 16 and IN + FIVE * PEG > LEFT + EIGHT * PEG + 100

TEXT = {
    'en': dict(ends='A sail covers the left part of a table. Two strips of paper come out from under it, and the lower one with the hammer goes further to the right', cat='The upper strip with 132 starts at the wall. The lower strip with 87 starts far away from the wall, because Euclid the cat sleeps between them',
               wall='Both strips start at the wall now, and the upper one with 132 is longer than the lower one with 87', end='The strips 132 and 87 lie end to end, and the bracket over both says 219',
               more='The bracket over the strip with the needle says 132. It is divided where the strip for 87 ends. The first part is 87, and the piece that sticks out has a question mark', home='Two rows of clothes pegs on a table, eight in the upper row and five in the lower row, and the lower row starts and ends further to the right'),
    'vi': dict(ends='Tấm buồm phủ kín nửa bàn bên trái. Hai băng giấy thò ra, băng có hình cái búa ở dưới vươn xa hơn về bên phải', cat='Băng trên ghi 132 bắt đầu sát tường. Băng dưới ghi 87 bắt đầu cách tường một quãng xa, vì mèo Euclid nằm ngủ ở giữa',
               wall='Bây giờ cả hai băng đều bắt đầu sát tường, băng trên ghi 132 dài hơn băng dưới ghi 87', end='Hai băng 132 và 87 nằm nối đầu nhau, dấu ngoặc phía trên ghi 219',
               more='Dấu ngoặc trên băng có hình cái kim ghi 132. Băng ấy được chia ở chỗ băng 87 kết thúc. Phần đầu là 87, khúc thừa ra có dấu hỏi', home='Hai hàng kẹp phơi quần áo trên bàn, hàng trên tám chiếc, hàng dưới năm chiếc, hàng dưới xếp lệch sang bên phải'),
}


def two(s, late, top=54, gap=112, labels=True):
    """Nell's strip above and William's strip below; late is the x where William's starts."""
    strips(s, WALL, top, [NELL], U, labels=None if labels else [''], h=62, size=30)
    strips(s, late, top + gap, [WILLIAM], U, labels=None if labels else [''], h=62, size=30, colours=(2,))
    s.add(needle(WALL + U * NELL - 42, top + 32, 1.15), hammer(late + U * WILLIAM - 38, top + gap + 30, 1.15))


def peg(s, x, y):
    """A wooden clothes peg that lies along the row, 60 wide; (x, y) is the middle of its left end."""
    s.add(f'<g transform="translate({x} {y})" stroke="{INK}" stroke-width="2" stroke-linejoin="round"><path d="M1 -13 L20 -16 L59 -12 V12 L20 16 L1 13 L1 4 L24 0 L1 -4 Z" fill="#f1cf8e"/><path d="M24 0 H59"/>'
          f'<rect x="26" y="-18" width="9" height="36" rx="3" fill="#9aa7af"/></g>')


def draw(lang, t, num):
    # 1: only the right ends
    s = wall_and_table(270, EDGE, WALL)
    two(s, LATE, labels=False)
    s.path('M0 0 H330 Q352 60 334 130 Q350 200 326 270 H0 Z', CREAM, INK, 2.4)
    s.path('M70 0 Q86 130 66 270 M200 0 Q216 130 196 270', stroke='#b9aa88', width=2.4, opacity=0, extra='stroke-dasharray="7 6"')
    s.save('01', lang, t['ends'])

    # 2: the cat in the way
    s = wall_and_table(270, EDGE, WALL)
    two(s, LATE)
    s.add(euclid_asleep(182, 200, 2.0))
    s.save('02', lang, t['cat'])

    # 3: at the wall
    s = wall_and_table(300, EDGE, WALL)
    two(s, WALL)
    hand(s, 190, 222, 'alice', -14, 1.1)
    s.save('03', lang, t['wall'])

    # 4: end to end
    s = paper_sheet(200)
    strips(s, 65, 100, [NELL, WILLIAM], 2.6, h=62, whole=NELL + WILLIAM, size=30, colours=(0, 2))
    s.add(needle(65 + 2.6 * NELL - 42, 132, 1.1), hammer(65 + 2.6 * (NELL + WILLIAM) - 32, 130, 1.1))
    s.save('04', lang, t['end'])

    # 5: the piece that sticks out
    s = wall_and_table(306, EDGE, WALL)
    a, b, _ = strips(s, WALL, 92, [WILLIAM, MORE], U, labels=[str(WILLIAM), ''], h=62, whole=NELL, size=30, colours=(0, 0))
    s.text(b + 48, 134, '?', size=30, bold=True)
    strips(s, WALL, 204, [WILLIAM], U, h=62, size=30, colours=(2,))
    assert b - a == U * WILLIAM
    s.line(b, 84, b, 284, RED, 3.4, '8 7')
    s.add(needle(WALL + U * NELL - 42, 124, 1.15), hammer(WALL + U * WILLIAM - 38, 234, 1.15))
    s.save('05', lang, t['more'])

    # 6: pegs at home
    s = table_top(210)
    for i in range(EIGHT):
        peg(s, LEFT + PEG * i, 72)
    for i in range(FIVE):
        peg(s, IN + PEG * i, 146)
    s.save('06', lang, t['home'])


both(draw, TEXT)
