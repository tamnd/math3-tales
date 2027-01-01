"""The pictures of S2 8.3: 132 stitches and 87 stitches, two strips that do not start at the same place, and the piece that sticks out.

Both strips have the unit 4 on the table, and the wall is the place where both must start.
"""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from floor import hammer, hand, needle, paper_sheet, spoon, table_top, wall_and_table
from lane import CREAM, INK, RED, euclid_asleep, strips
from sheet import both

NELL, WILLIAM, U, WALL, EDGE = 132, 87, 4, 70, 616
MORE = NELL - WILLIAM
LATE = 288                                                   # where William's strip starts while the cat is in the way
assert MORE == 45 and 3 + 10 + 32 == MORE and 87 + 3 == 90 and 90 + 10 == 100 and 100 + 32 == NELL and NELL + WILLIAM == 219
assert WALL + U * NELL < EDGE < LATE + U * WILLIAM <= 640    # Nell's strip ends on the table, and William's hangs over its edge
EIGHT, FIVE, SPOON = 8, 5, 62
assert EIGHT - FIVE == 3 and 300 + FIVE * SPOON > 60 + EIGHT * SPOON

TEXT = {
    'en': dict(ends='A sail covers the left part of a table. Two strips of paper come out from under it, and the lower one with the hammer goes further to the right', cat='The upper strip with 132 starts at the wall. The lower strip with 87 starts far away from the wall, because Euclid the cat sleeps between them',
               wall='Both strips start at the wall now, and the upper one with 132 is longer than the lower one with 87', end='The strips 132 and 87 lie end to end, and the bracket over both says 219',
               more='The strip for 132 is divided where the strip for 87 ends. The first part is 87, and the piece that sticks out has a question mark', home='Two rows of spoons on a table, eight in the upper row and five in the lower row, and the lower row starts further to the right'),
    'vi': dict(ends='Tấm buồm phủ kín nửa bàn bên trái. Hai băng giấy thò ra, băng có hình cái búa ở dưới vươn xa hơn về bên phải', cat='Băng trên ghi 132 bắt đầu sát tường. Băng dưới ghi 87 bắt đầu cách tường một quãng xa, vì mèo Euclid nằm ngủ ở giữa',
               wall='Bây giờ cả hai băng đều bắt đầu sát tường, băng trên ghi 132 dài hơn băng dưới ghi 87', end='Hai băng 132 và 87 nằm nối đầu nhau, dấu ngoặc phía trên ghi 219',
               more='Băng 132 được chia ở chỗ băng 87 kết thúc. Phần đầu là 87, khúc thừa ra có dấu hỏi', home='Hai hàng thìa trên bàn, hàng trên tám chiếc, hàng dưới năm chiếc, hàng dưới bắt đầu lùi sang bên phải'),
}


def two(s, late, top=54, gap=112, labels=True):
    """Nell's strip above and William's strip below; late is the x where William's starts."""
    strips(s, WALL, top, [NELL], U, labels=None if labels else [''], h=62, size=30)
    strips(s, late, top + gap, [WILLIAM], U, labels=None if labels else [''], h=62, size=30, colours=(2,))
    s.add(needle(WALL + U * NELL - 42, top + 32, 1.15), hammer(late + U * WILLIAM - 38, top + gap + 30, 1.15))


def fat(s, x, y):
    """A tea spoon, a little wider than it should be, so that one can count it on a phone."""
    s.add(f'<g transform="translate({x} {y}) scale(1 1.7)">{spoon(0, 0, .6)}</g>')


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
    s.save('04', lang, t['end'])

    # 5: the piece that sticks out
    s = wall_and_table(270, EDGE, WALL)
    a, b, _ = strips(s, WALL, 54, [WILLIAM, MORE], U, labels=[str(WILLIAM), '?'], h=62, size=30, colours=(0, 0))
    strips(s, WALL, 166, [WILLIAM], U, h=62, size=30, colours=(2,))
    assert b - a == U * WILLIAM
    s.line(b, 34, b, 246, RED, 3.4, '8 7')
    s.add(needle(WALL + 58, 86, 1.15), hammer(WALL + 42, 196, 1.15))
    s.save('05', lang, t['more'])

    # 6: spoons at home
    s = table_top(210)
    for i in range(EIGHT):
        fat(s, 60 + SPOON * i, 74)
    for i in range(FIVE):
        fat(s, 300 + SPOON * i, 150)
    s.save('06', lang, t['home'])


both(draw, TEXT)
