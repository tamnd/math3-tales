"""The pictures of S2 1.4: the heap with the label 358, its three cards as they come out, the cards side by side and over each other, and the open blue band.

The number is data. The cards are its hundreds, its tens and its ones, and the heap is counted again after the band is open.
"""
import sys
from pathlib import Path

import kit
from lane import BLUE, BLUE_EDGE, CREAM, GOLD, INK, bundle, cottage, guest, heap, heap_width, lane, raft, rod, willow
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from door import card, closed_label, cloth, label, yard  # noqa: E402

RODS = 358
DIGITS = tuple(int(d) for d in str(RODS))
PARTS = tuple(d * 10 ** (2 - i) for i, d in enumerate(DIGITS))
HOME = (600, 40, 2)
OPEN = (DIGITS[0] - 1, DIGITS[1] + 10, DIGITS[2])         # one blue band is open: its ten bundles lie free
assert PARTS == (300, 50, 8) and sum(PARTS) == RODS and OPEN == (2, 15, 8)
assert OPEN[0] * 100 + OPEN[1] * 10 + OPEN[2] == RODS and sum(HOME) == 642
ROW = ''.join(map(str, PARTS))
assert ROW == '300508' and len(ROW) == 6

TEXT = {
    'en': dict(first='Before Greta\'s house lie three big bundles, five red bundles and eight loose rods with the label 358. It looks like one thick card, and Alice points at it', pull='The label 358 from near by. The card with the 8 is pulled out to the right, and a 0 looks out from under it',
               both='The 8 lies at the right. The card with the 50 is pulled out too, and under it stand the two zeros of the 300', three='On the left three cards: 300, 50 and 8. On the right eight loose rods, three big bundles and five red bundles, in another order', row='The cards 300, 50 and 8 lie side by side and show six digits',
               slide='The card 50 slides over the card 300 from the right, and the card 8 waits behind it', bow='One blue band is open. There are two big bundles, ten red bundles in a row with a dashed blue line round them, five more red bundles and eight loose rods, and the cat has the blue band in its mouth',
               home='Three paper cards: 600 has three fields, 40 has two fields and 2 has one field. A pencil lies beside them'),
    'vi': dict(first='Trước nhà bà Greta có ba bó to, năm bó đỏ và tám que lẻ cùng cái nhãn 358 trông như một tấm thẻ dày, Alice chỉ tay vào nhãn', pull='Cái nhãn 358 nhìn gần. Thẻ số 8 bị kéo sang phải, bên dưới ló ra một số 0',
               both='Thẻ 8 nằm bên phải. Thẻ 50 cũng bị kéo ra, bên dưới hiện ra hai số 0 của thẻ 300', three='Bên trái có ba thẻ: 300, 50 và 8. Bên phải có tám que lẻ, ba bó to và năm bó đỏ, xếp theo thứ tự khác', row='Ba thẻ 300, 50 và 8 nằm cạnh nhau, thành sáu chữ số',
               slide='Thẻ 50 trượt từ bên phải lên thẻ 300, thẻ 8 chờ phía sau', bow='Một sợi dây xanh đã tuột. Có hai bó to, mười bó đỏ nằm liền nhau trong một vòng xanh vẽ nét đứt, thêm năm bó đỏ và tám que lẻ, mèo Euclid ngậm sợi dây xanh',
               home='Ba tấm thẻ giấy: thẻ 600 có ba ô, thẻ 40 có hai ô, thẻ 2 có một ô. Bên cạnh có cây bút chì'),
}


def arrow(x, y, long, k=1.0):
    """A golden arrow to the left that starts at (x, y)."""
    return (f'<path d="M{x} {y} H{x - long + 16}" stroke="{INK}" stroke-width="{11 * k}" stroke-linecap="round"/><path d="M{x} {y} H{x - long + 16}" stroke="{GOLD}" stroke-width="{6 * k}" stroke-linecap="round"/>'
            f'<path d="M{x - long} {y} l22 -15 v30 z" fill="{GOLD}" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>')


def draw(lang, t, num):
    # 1: the heap and its label
    s = Sheet(700, 400)
    lane(s, 130, houses=False)
    s.add(willow(50, 170, .9), cottage(330, 200, 1.2), guest('greta', 470, 226, .9, -1))
    k = .54
    wide = heap_width(*DIGITS, k)
    assert 16 + wide < 585
    s.add(kit.person('alice', 520, 288, 1.25, 1, -40), heap(16, 376, *DIGITS, k), closed_label(686, 374, RODS, .62, -7))
    s.save('01', lang, t['first'])

    # 2: the 8 comes out
    s = Sheet(700, 320)
    lane(s, 90, houses=False)
    s.add(label(392, 262, RODS, 1.7, (0, 0, 74)), kit.person('alice', 610, 296, 1.7, -1, -6))
    s.save('02', lang, t['pull'])

    # 3: the 50 comes out too
    s = Sheet(700, 300)
    lane(s, 60, houses=False)
    s.add(label(338, 250, RODS, 1.45, (0, 148, 222)))
    s.save('03', lang, t['both'])

    # 4: which card belongs to which part?
    s = Sheet(700, 480)
    s.rect(0, 0, 700, 480, '#fbf3e2')
    for y, part, things in zip((146, 296, 446), PARTS, ((0, 0, DIGITS[2]), (DIGITS[0], 0, 0), (0, DIGITS[1], 0)), strict=True):
        s.add(card(222, y, part, 1.05), heap(310, y, *things, .82))
        assert 310 + heap_width(*things, .82) < 690
    s.save('04', lang, t['three'])

    # 5: side by side
    s = Sheet(700, 250)
    yard(s)
    x = 74
    for part in PARTS:
        x += 62 * len(str(part)) * 1.45
        s.add(card(x, 190, part, 1.45))
        x += 6
    assert x < 640
    s.save('05', lang, t['row'])

    # 6: one card slides over the other
    s = Sheet(700, 300)
    yard(s)
    s.add(card(350, 236, 300, 1.45), card(350 + 62 * 1.45 * 1.25, 231, 50, 1.45), card(626, 236, 8, 1.45), arrow(460, 62, 130))
    s.save('06', lang, t['slide'])

    # 7: the bow is open
    s = Sheet(700, 540)
    lane(s, 60, houses=False)
    k = .9
    for i in range(OPEN[0]):
        s.add(raft(110 + i * 142 * k, 190, k))
    s.add(kit.cat(470, 196, 1.9))
    s.add(f'<path d="M494 131 Q530 176 560 150 T640 176" fill="none" stroke="{BLUE_EDGE}" stroke-width="15" stroke-linecap="round"/><path d="M494 131 Q530 176 560 150 T640 176" fill="none" stroke="{BLUE}" stroke-width="10" stroke-linecap="round"/>')
    ten = [72 + i * 62 * k for i in range(10)]
    s.add(f'<rect x="36" y="212" width="588" height="146" rx="22" fill="#f6ecd0" stroke="{BLUE}" stroke-width="5" stroke-dasharray="16 11"/>')
    s.add(*(bundle(x, 346, k) for x in ten))
    five = [72 + i * 62 * k for i in range(OPEN[1] - len(ten))]
    s.add(*(bundle(x, 508, k) for x in five))
    s.add(*(rod(five[-1] + 62 + i * 24 * k, 508, k) for i in range(OPEN[2])))
    assert len(ten) + len(five) == OPEN[1]
    s.add(closed_label(676, 506, RODS, .66))
    s.save('07', lang, t['bow'])

    # 8: now you
    s = Sheet(700, 410)
    cloth(s)
    for y, part in zip((134, 256, 378), HOME, strict=True):
        s.add(card(560, y, part, 1.15))
    s.add(f'<g transform="translate(180 230) rotate(38)" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"><path d="M-110 -11 H84 V11 H-110 Z" fill="{GOLD}"/><path d="M-110 -11 h-18 q-6 0 -6 6 v10 q0 6 6 6 h18 z" fill="#d98a8a"/><path d="M84 -11 L122 0 L84 11 Z" fill="{CREAM}"/><path d="M110 -3.6 L122 0 L110 3.6 Z" fill="{INK}"/></g>')
    s.save('08', lang, t['home'])


both(draw, TEXT)
