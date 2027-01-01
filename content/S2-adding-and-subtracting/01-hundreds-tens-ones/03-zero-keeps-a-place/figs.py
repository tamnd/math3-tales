"""The pictures of S2 1.3: the table with 305, the table without its red tray, the slip 35, and the cat in the tray.

The number is data. Without the middle tray the digits that are left read 35.
"""
import sys
from pathlib import Path

import kit
from lane import CREAM, INK, TRAY, cottage, euclid_asleep, guest, heap, heap_width, lane, table, table_width, willow
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from door import cloth, plate, slip, tub, yard  # noqa: E402

RODS = 305
DIGITS = tuple(int(d) for d in str(RODS))
SHORT = int(''.join(str(d) for d in DIGITS if d))           # what is left to read when the empty tray is gone
HOME = ((3, 0, 5), (3, 5, 0))
assert DIGITS == (3, 0, 5) and SHORT == 35 and 3 * 100 + 5 == RODS and 3 * 10 + 5 == SHORT

TEXT = {
    'en': dict(first='The counting table. Three big bundles in the blue tray, nothing in the red tray, five loose rods in the plain tray', away='Oliver carries the red tray away. On the table only the blue tray with three big bundles and the plain tray with five rods are left',
               paw='Euclid the cat holds one paw in a basket that is as small as the cup beside it', heaps='A slip with 35 between two heaps: three big bundles and five rods above, three red bundles and five rods below',
               back='The three trays are together again. The left card says 3, the right card says 5, and the middle card is empty', cat='The cat lies curled up in the red tray, and the middle card says 0',
               new='A new basket with a cushion stands beside the table, and the cat sleeps in the red tray', home='Two rows of three plates. The slips say 3, 0, 5 in the first row and 3, 5, 0 in the second, and a toy bear sits on each 0'),
    'vi': dict(first='Bàn đếm que: khay xanh có ba bó to, khay đỏ trống, khay gỗ có năm que lẻ', away='Oliver bê khay đỏ đi. Trên bàn chỉ còn khay xanh với ba bó to và khay gỗ với năm que lẻ',
               paw='Mèo Euclid đặt một chân vào chiếc giỏ bé bằng cái cốc bên cạnh', heaps='Tờ giấy ghi 35 ở giữa hai đống: ba bó to và năm que lẻ ở trên, ba bó đỏ và năm que lẻ ở dưới',
               back='Ba khay lại đủ. Thẻ bên trái ghi 3, thẻ bên phải ghi 5, thẻ ở giữa chưa ghi gì', cat='Mèo Euclid cuộn tròn trong khay đỏ, thẻ ở giữa ghi 0',
               new='Chiếc giỏ mới có lót đệm đặt cạnh bàn, còn mèo Euclid ngủ trong khay đỏ', home='Hai dãy, mỗi dãy ba cái đĩa. Dãy trên ghi 3, 0, 5, dãy dưới ghi 3, 5, 0, mỗi số 0 có một chú gấu bông ngồi cạnh'),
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
    s = Sheet(700, 430)
    yard(s)
    two = ('blue', 'plain')
    assert table_width(two, .88) < 430
    table(s, 22, 40, .88, *DIGITS, trays=two)
    s.add(kit.person('oliver', 560, 402, 1.75, 1, 0), empty_tray(610, 308, .56), ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="#f2cfa9" stroke="{INK}" stroke-width="2"/>' for x, y in ((550, 318), (670, 300))))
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
    top = table(s, 22, 32, .94, *DIGITS, digits=(3, 0, 5))
    x, y = top.groove('red', 5)
    s.add(euclid_asleep(x, y - 30, 1.88))
    s.save('06', lang, t['cat'])

    # 7: the new basket
    s = Sheet(700, 400)
    lane(s, 110, houses=False)
    top = table(s, 20, 96, .6)
    x, y = top.groove('red', 5)
    s.add(euclid_asleep(x, y - 19, 1.2))
    s.add(tub(540, 366, 190, 74, 7, inside='<ellipse cx="540" cy="290" rx="82" ry="13" fill="#e9b7a2" stroke="#8f5a47" stroke-width="2.4"/>'))
    s.add(kit.person('alice', 484, 268, 1.1, 1, -20), guest('greta', 626, 262, .95, -1))
    s.save('07', lang, t['new'])

    # 8: now you
    s = Sheet(700, 440)
    cloth(s)
    for y, digits in zip((124, 316), HOME, strict=True):
        assert sorted(digits) == sorted(DIGITS)
        for x, name, digit in zip((150, 350, 550), ('blue', 'red', 'plain'), digits, strict=True):
            s.add(plate(x, y, name, .93), slip(x - (26 if digit == 0 else 0), y, str(digit), .82, 0, 76))
            if digit == 0:
                s.add(bear(x + 38, y + 4, .95))
    s.save('08', lang, t['home'])


both(draw, TEXT)
