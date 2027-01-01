"""The pictures of S4 5.1: three boxes with 246 tiles, and a cap that carries what the column cannot hold.

A stick has ten tiles, a packet has ten sticks. Both keep the size K from picture to picture, also under the cap.
"""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from landing import CREAM, DARK, RUST
from lighthouse import GOLD, cap, guest, room
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from flooring import PACKET, STICK, button, packet, paper, stick, tiles, written  # noqa: E402

BOXES, EACH = 3, 246
HUNDREDS, TENS, ONES = 2, 4, 6
K, A = 1.05, 22                                                                     # the size of sticks and packets, and of a single tile
HOME = (307, 4)
assert HUNDREDS * 100 + TENS * 10 + ONES == EACH and BOXES * ONES == 18 and BOXES * TENS + 1 == 13 and BOXES * HUNDREDS + 1 == 7
assert BOXES * EACH == 738 and 738 - 628 == 110 and HOME[0] * HOME[1] == 1228

TEXT = {
    'en': dict(boxes='William, Alice and Oliver with three boxes, the first one open and empty; before them lie two packets, four sticks and six single tiles', singles='Three groups of six single tiles', stick='Eight single tiles on the floor, and William, whose cap lies on a stick of ten tiles',
               high='Six packets, two sticks and eight tiles on the floor, a note with the number 628, and William, whose cap stands very high', tens='Twelve sticks in three groups of four, and one more stick beside the cap', sum='The written sum 246 times 3 is 738 with two small digits 1, and William with his cap flat on his head',
               floor='Seven packets, three sticks and eight single tiles on the floor, and William with his cap flat on his head', home='A note with 307 times 4, four rows of seven buttons, a cap and four paper strips'),
    'vi': dict(boxes='Ông William, Alice và Oliver bên ba chiếc thùng, thùng thứ nhất đã mở và rỗng; trước mặt là hai kiện, bốn bó và sáu viên gạch lẻ', singles='Ba nhóm gạch lẻ, mỗi nhóm sáu viên', stick='Tám viên gạch lẻ trên sàn, còn mũ ông William nằm trên một bó mười viên',
               high='Sáu kiện, hai bó và tám viên gạch trên sàn, mảnh giấy ghi số 628, còn mũ ông William đội cao chót vót', tens='Mười hai bó chia thành ba nhóm, mỗi nhóm bốn bó, và thêm một bó nữa cạnh chiếc mũ', sum='Phép nhân 246 nhân 3 bằng 738 đặt theo cột, có hai chữ số 1 viết nhỏ, và ông William đội mũ ngay ngắn',
               floor='Bảy kiện, ba bó và tám viên gạch lẻ trên sàn, ông William đội mũ ngay ngắn', home='Mảnh giấy ghi 307 nhân 4, bốn hàng khuy áo, mỗi hàng bảy chiếc, một chiếc mũ và bốn dải giấy'),
}


def ground(s, colour='#dcbb8c'):
    s.rect(0, 0, s.w, s.h, colour)
    for i, y in enumerate(range(44, int(s.h), 44)):
        s.line(0, y, s.w, y, '#cda873', 1.6)
        for u in range(90 + (i * 130) % 260, 700, 260):
            s.line(u, y - 44, u, y, '#cda873', 1.6)


def box(s, x, y, empty=False):
    """A box for tiles, 132 x 96, with a tile on its label. (x, y) is the middle of its lower edge. empty: the lid is off, and one looks into it."""
    if empty:
        s.path(f'M{x - 66} {y - 96} L{x - 54} {y - 124} H{x + 54} L{x + 66} {y - 96} Z', fill='#5b4634', stroke=DARK, width=2.6)
        s.path(f'M{x - 54} {y - 124} V{y - 98} M{x + 54} {y - 124} V{y - 98}', stroke='#3f3026', width=2)
    else:
        s.rect(x - 71, y - 110, 142, 16, '#b88c54', DARK, 2.6, r=3)
    s.rect(x - 66, y - 96, 132, 96, '#c79f68', DARK, 2.6, r=3)
    s.path(f'M{x - 66} {y - 64}h132 M{x - 66} {y - 32}h132', stroke=DARK, width=1.6)
    s.rect(x - 34, y - 62, 68, 32, CREAM, DARK, 1.8, r=4)
    tiles(s, [(x - 11, y - 57)], 22)


def william(s, x, y, k, under=(), look=1, arm=-62):
    """William with sticks and packets between his head and his cap."""
    s.add(guest('william', x, y, k, look, arm, bare=bool(under)))
    top = y - 131 * k
    for thing in under:
        s.add((stick if thing == 'stick' else packet)(x, top, K))
        top -= (STICK[1] if thing == 'stick' else PACKET[1]) * K
    if under:
        s.add(cap(x, top + 1, k, 0) if look > 0 else f'<g transform="translate({2 * x} 0) scale(-1 1)">{cap(x, top + 1, k)}</g>')


def draw(lang, t, num):
    # 1: what is in a box
    s = Sheet(700, 430)
    room(s, None, 250, None)
    for i, x in enumerate((232, 376, 520)):
        box(s, x, 268, empty=not i)
    william(s, 84, 330, 1.5, arm=10)
    s.add(kit.person('oliver', 664, 310, 1.35, -1, -62), kit.person('alice', 612, 400, 1.35, -1, -20))
    for i in range(HUNDREDS):
        s.add(packet(206 + i * 136, 378, K))
    for i in range(TENS):
        s.add(stick(446, 378 - i * 18, K))
    tiles(s, [(490 + (i % 3) * 26, 328 + (i // 3) * 27) for i in range(ONES)], A)
    s.save('01', lang, t['boxes'])

    # 2: the singles of the three boxes
    s = Sheet(700, 230)
    ground(s)
    places = [(84 + b * 212 + (i % 3) * 40, 76 + (i // 3) * 42) for b in range(BOXES) for i in range(ONES)]
    assert len(places) == 18
    for b in range(BOXES):
        s.rect(66 + b * 212, 56, 144, 112, 'none', CREAM, 4, r=16)
    tiles(s, places, 32)
    s.save('02', lang, t['singles'])

    # 3: one stick goes under the cap
    s = Sheet(700, 400)
    room(s, None, 250, (560, 110))
    william(s, 190, 356, 1.75, ['stick'], arm=-30)
    tiles(s, [(340 + (i % 4) * 34, 296 + (i // 4) * 34) for i in range(8)], A)
    s.save('03', lang, t['stick'])

    # 4: all that lies on the floor, and a cap that is too high
    s = Sheet(700, 500)
    room(s, None, 300, None)
    william(s, 92, 450, 1.75, ['stick', 'packet'], arm=-62)
    s.add(kit.person('oliver', 360, 316, 1.35, 1, 52))
    for i in range(6):
        s.add(packet(238 + (i % 3) * 133, 396 + (i // 3) * 80, K))
    for i in range(2):
        s.add(stick(616, 394 + i * 20, K))
    tiles(s, [(580 + (i % 4) * 26, 424 + (i // 4) * 27) for i in range(8)], A)
    paper(s, 420, 60, 190, 110, -3)
    s.text(515, 134, 628, size=52, bold=True)
    s.save('04', lang, t['high'])

    # 5: twelve sticks and the one that has waited
    s = Sheet(700, 250)
    ground(s)
    for b in range(BOXES):
        s.rect(40 + b * 148, 46, 130, 146, 'none', CREAM, 4, r=16)
        for i in range(TENS):
            s.add(stick(105 + b * 148, 92 + i * 27, 1.35))
    s.add(cap(590, 92, 1.9), stick(590, 168, 1.35))
    s.text(500, 168, '+', size=44, bold=True)
    s.save('05', lang, t['tens'])

    # 6: the sum, and the flat cap
    s = Sheet(700, 400)
    room(s, None, 300, None)
    s.rect(52, 30, 396, 336, '#35433c', DARK, 9, r=5)
    s.rect(70, 48, 360, 300, '#fffdf7', r=3)
    written(s, 340, 148, EACH, BOXES, [], 738, lang, 62, carries=[(1, 1, RUST), (2, 1, RUST)], places=4.6, lines=1.25)
    william(s, 560, 372, 1.75, look=-1, arm=30)
    s.save('06', lang, t['sum'])

    # 7: everything lies on the floor
    s = Sheet(700, 420)
    room(s, None, 200, None)
    william(s, 76, 360, 1.75, arm=-20)
    for i in range(7):
        s.add(packet(212 + (i % 4) * 134, 288 + (i // 4) * 84, K))
    for i in range(3):
        s.add(stick(604, 312 + i * 18, K))
    tiles(s, [(570 + (i % 4) * 26, 354 + (i // 4) * 26 - 2) for i in range(8)], A - 1)
    s.save('07', lang, t['floor'])

    # 8: at home
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#dfe8d2')
    for i in range(28):
        s.add(button(54 + (i % 7) * 44, 70 + (i // 7) * 52, 1.3, ('#7a5a9b', '#3f8f5b', '#c2603c', '#2a6fbb')[i % 4]))
    paper(s, 358, 40, 164, 232, 2)
    written(s, 496, 104, HOME[0], HOME[1], [], ' ', lang, 38, places=4.1)
    s.add(cap(612, 120, 2.6))
    for y in (158, 196, 234, 272):
        s.rect(556, y, 112, 28, GOLD, DARK, 2, r=3)
        s.text(612, y + 22, 10, size=20, bold=True)
    s.save('08', lang, t['home'])


both(draw, TEXT)
