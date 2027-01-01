"""The pictures of S2 1.3: the table with 305, the table without its red tray, the slip 35, and the cat in the tray.

The number is data. Without the middle tray the digits that are left read 35.
"""
import sys
from pathlib import Path

import kit
from lane import CREAM, DARK, INK, TABLE_FACE, TABLE_GAP, TRAY, TRAY_H, WOOD, cottage, guest, heap, heap_width, lane, table, table_width, willow
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from door import cloth, plate, ring_cat, slip, tub, yard  # noqa: E402

RODS = 305
DIGITS = tuple(int(d) for d in str(RODS))
SHORT = int(''.join(str(d) for d in DIGITS if d))           # what is left to read when the empty tray is gone
assert DIGITS == (3, 0, 5) and SHORT == 35 and 3 * 100 + 5 == RODS and 3 * 10 + 5 == SHORT

TEXT = {
    'en': dict(first='The counting table. Three big bundles in the blue tray, nothing in the red tray, five loose rods in the plain tray', away='Oliver carries the red tray away. On the table the blue tray with three big bundles and the plain tray with five rods now stand close together, and at the right a third of the table is free',
               paw='Euclid the cat holds one paw in a basket that is as small as the cup beside it', heaps='A slip with 35 between two heaps: three big bundles and five rods above, three red bundles and five rods below',
               back='The three trays are together again. The left card says 3, the right card says 5, and the middle card is empty', cat='The cat lies in the red tray, curled up into a ring with a hole in the middle. The card under the tray is still empty',
               new='A new basket with a cushion stands beside the table, and the cat sleeps in the red tray', home='Three plates in a row with the slips 3, 0 and 5, and a toy bear on one of them'),
    'vi': dict(first='Bàn đếm que: khay xanh có ba bó to, khay đỏ trống, khay gỗ có năm que lẻ', away='Oliver bê khay đỏ đi. Khay xanh với ba bó to và khay gỗ với năm que lẻ đứng sát nhau, phía bên phải bàn trống một khoảng',
               paw='Mèo Euclid đặt một chân vào chiếc giỏ bé bằng cái cốc bên cạnh', heaps='Tờ giấy ghi 35 ở giữa hai đống: ba bó to và năm que lẻ ở trên, ba bó đỏ và năm que lẻ ở dưới',
               back='Ba khay lại đủ. Thẻ bên trái ghi 3, thẻ bên phải ghi 5, thẻ ở giữa chưa ghi gì', cat='Mèo Euclid nằm trong khay đỏ, cuộn thành một vòng có lỗ ở giữa. Thẻ dưới khay vẫn chưa ghi gì',
               new='Chiếc giỏ mới có lót đệm đặt cạnh bàn, còn mèo Euclid ngủ trong khay đỏ', home='Ba cái đĩa xếp liền nhau với các tờ giấy 3, 0 và 5, trên một đĩa có con gấu bông'),
}


def empty_tray(x, y, k=1.0, turn=0):
    """The red tray as Oliver holds it, with its nine empty grooves. (x, y) is its middle."""
    fill, dark = TRAY['red']
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><rect x="-108" y="-143" width="216" height="286" rx="9" fill="{fill}" stroke="{dark}" stroke-width="5"/><rect x="-103" y="-138" width="206" height="35" rx="6" fill="#fff" fill-opacity=".3"/>'
    return g + ''.join(f'<rect x="{-84 + 68 * (i % 3)}" y="{-90 + 78 * (i // 3)}" width="32" height="70" rx="8" fill="{dark}" fill-opacity=".62"/>' for i in range(9)) + '</g>'


def cup(x, y, k=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"><path d="M24 -42 C48 -46 46 -14 20 -16" fill="none" stroke-width="5"/>'
            f'<path d="M-28 -52 L-22 -4 Q0 4 22 -4 L28 -52 Z" fill="#8fb4cf"/><ellipse cy="-52" rx="28" ry="7" fill="{CREAM}"/></g>')


def bear(x, y, k=1.0):
    """A small toy bear that lies on a plate."""
    g = f'<g transform="translate({x:.1f} {y:.1f}) scale({k})" stroke="{INK}" stroke-width="2" fill="#c08a52">' + ''.join(f'<circle cx="{a}" cy="{b}" r="{r}"/>' for a, b, r in ((-19, 2, 8), (19, 2, 8), (-12, 24, 9), (12, 24, 9), (-13, -35, 7), (13, -35, 7)))
    return g + f'<ellipse cy="8" rx="17" ry="19"/><circle cy="-22" r="16"/><ellipse cy="-17" rx="8" ry="6" fill="#ecd2a8" stroke="none"/><circle cx="-6" cy="-26" r="1.6" fill="{INK}"/><circle cx="6" cy="-26" r="1.6" fill="{INK}"/><circle cy="-19" r="2.2" fill="{INK}"/></g>'


def draw(lang, t, num):
    # 1: the table with 305
    s = Sheet(700, 430)
    yard(s)
    table(s, 22, 32, .94, *DIGITS)
    s.save('01', lang, t['first'])

    # 2: the red tray goes away
    s = Sheet(700, 420)
    yard(s)
    k, x, y = .7, 16, 70
    wide, deep = table_width(k=k), k * (TRAY_H + 2 * TABLE_GAP)           # the table keeps its size, and two trays are left on it
    for a in (x + 22 * k, x + wide - 42 * k):
        s.rect(a, y + deep, 20 * k, k * (TABLE_FACE + 34), DARK)
    s.rect(x - 6 * k, y, wide + 12 * k, deep, '#c69a68', DARK, 3 * k, r=8 * k)
    s.rect(x - 6 * k, y + deep - 4 * k, wide + 12 * k, k * TABLE_FACE, WOOD, DARK, 3 * k, r=5 * k)
    table(s, x, y, k, *DIGITS, trays=('blue', 'plain'), top=False)
    s.add(kit.person('oliver', 566, 396, 1.7, 1, 0), empty_tray(614, 304, .5), ''.join(f'<circle cx="{a}" cy="{b}" r="8" fill="#f2cfa9" stroke="{INK}" stroke-width="2"/>' for a, b in ((560, 312), (668, 296))))
    s.save('02', lang, t['away'])

    # 3: one paw
    s = Sheet(700, 350)
    lane(s, 130, houses=False)
    s.add(willow(60, 172, .9), cottage(560, 186, 1.15))
    s.add(kit.cat(310, 320, 2.9), cup(540, 320, 1.15))
    s.add(f'<path d="M352 262 Q392 262 408 288" fill="none" stroke="{INK}" stroke-width="17" stroke-linecap="round"/>')
    s.add(tub(414, 322, 66, 46, 5))
    s.save('03', lang, t['paw'])

    # 4: which heap is it?
    s = Sheet(700, 420)
    s.rect(0, 0, 700, 420, '#fbf3e2')
    s.line(30, 210, 670, 210, '#c9b68c', 3, '4 9')
    for y, big, red in ((176, 3, 0), (386, 0, 3)):
        s.add(heap(205, y, big, red, 5, .8))
        assert heap_width(big, red, 5, .8) < 475
    s.add(slip(104, 210, str(SHORT), 1.15, -3))
    s.save('04', lang, t['heaps'])

    # 5: the middle card is empty
    s = Sheet(700, 430)
    yard(s)
    table(s, 22, 32, .94, *DIGITS, digits=(3, '', 5))
    s.save('05', lang, t['back'])

    # 6: the cat in the tray
    s = Sheet(700, 430)
    yard(s)
    top = table(s, 22, 32, .94, *DIGITS, digits=(3, '', 5))
    x, y = top.groove('red', 5)
    s.add(ring_cat(x, y - 32, 2.15))
    s.save('06', lang, t['cat'])

    # 7: the new basket
    s = Sheet(700, 400)
    lane(s, 110, houses=False)
    top = table(s, 20, 96, .6)
    x, y = top.groove('red', 5)
    s.add(ring_cat(x, y - 20, 1.37))
    s.add(tub(540, 366, 190, 74, 7, inside='<ellipse cx="540" cy="290" rx="82" ry="13" fill="#e9b7a2" stroke="#8f5a47" stroke-width="2.4"/>'))
    s.add(kit.person('alice', 484, 268, 1.1, 1, -20), guest('greta', 626, 262, .95, -1))
    s.save('07', lang, t['new'])

    # 8: now you
    s = Sheet(700, 290)
    cloth(s)
    for x, name, digit in zip((138, 350, 562), ('blue', 'red', 'plain'), DIGITS, strict=True):
        s.add(plate(x, 145, name), slip(x - (28 if digit == 0 else 0), 145, str(digit), .88, 0, 76))
        if digit == 0:
            s.add(bear(x + 40, 149))
    s.save('08', lang, t['home'])


both(draw, TEXT)
