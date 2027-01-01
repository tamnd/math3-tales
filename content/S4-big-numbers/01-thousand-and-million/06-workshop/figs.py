"""The pictures of the workshop of S4 Chapter 1: the rope, two rows of cups, the paper counter, and the puzzles."""
# ruff: noqa: E501
import sys
from pathlib import Path

import kit
from landing import CREAM, DARK, GOLD, INK, RUST, WOOD
from lighthouse import board, wall
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from thousand import big, block, button, card, corner, counter, glass, group, knot_rope, peg, sticks, walls  # noqa: E402

GLASSES = {'A': 3050, 'B': 3500, 'C': 3005}
COUNTERS = {'A': 2399, 'B': 9899, 'C': 99999}
LAYERS, ROWS, BOXES = 2, 3, 4                                                    # 234 boxes of 1000 lumps
ROPES = {'A': (1000, 10, 6), 'B': (100000, 10, 4.5), 'C': (10000, 5, 3)}            # the card, the spaces, the height of the peg
assert [top / n * t for top, n, t in ROPES.values()] == [600, 45000, 6000]

TEXT = {
    'en': dict(rope='A rope with eleven knots; at the top knot hangs the card 1000, and four more cards lie beside it; the red peg is in the middle between the third and the fourth knot above the 0',
               game='Two rows of four cups with the cards 1000, 100, 10 and 1; in the upper row are 0, 4, 2 and 6 buttons, in the lower row 0, 1, 9 and 3; a die shows 5', make='A card with six pairs of slits; a strip with digits goes up behind the card, comes out through the lower slit and goes back through the upper slit, so that one digit is seen',
               glasses='Three rows of four glasses, A, B and C, and three boards with the numbers 3500, 3005 and 3050', counters='Three counters: A shows 002399, B shows 009899, C shows 099999', boxes='In the corner between the three sticks lie 2 full layers of boxes, and on them 3 full rows and 4 boxes more',
               ropes='Rope A has ten spaces and the card 1000, and its peg is at the sixth knot above the 0; rope B has ten spaces and the card 100 000, and its peg is in the middle between the fourth and the fifth knot; rope C has five spaces and the card 10 000, and its peg is at the third knot',
               three='Four empty glasses with the cards 1000, 100, 10 and 1, and three buttons in front of them', cat='Euclid hangs over the card at the top of the rope; the peg is at the third knot above the 0, and beside it stands 30 000'),
    'vi': dict(rope='Một sợi dây có mười một cái nút; nút trên cùng treo tấm thẻ 1000, bên cạnh có bốn tấm thẻ nữa; chiếc kẹp đỏ ở chính giữa nút thứ ba và nút thứ tư phía trên số 0',
               game='Hai hàng, mỗi hàng bốn chiếc cốc có thẻ 1000, 100, 10 và 1; hàng trên có 0, 4, 2 và 6 cái cúc, hàng dưới có 0, 1, 9 và 3 cái cúc; viên xúc xắc hiện 5 chấm', make='Một tấm bìa có sáu cặp khe; dải giấy ghi chữ số đi lên ở phía sau, chui ra ở khe dưới rồi chui lại vào khe trên, nên chỉ thấy một chữ số',
               glasses='Ba hàng cốc A, B và C, mỗi hàng bốn chiếc, và ba tấm bảng ghi 3500, 3005 và 3050', counters='Ba chiếc máy đếm: A hiện 002399, B hiện 009899, C hiện 099999', boxes='Trong góc giữa ba cây thước có 2 lớp hộp đầy, bên trên có thêm 3 dãy đầy và 4 chiếc hộp nữa',
               ropes='Dây A có mười khoảng, thẻ 1000, chiếc kẹp ở nút thứ sáu phía trên số 0; dây B có mười khoảng, thẻ 100 000, chiếc kẹp ở chính giữa nút thứ tư và nút thứ năm; dây C có năm khoảng, thẻ 10 000, chiếc kẹp ở nút thứ ba',
               three='Bốn chiếc cốc rỗng có thẻ 1000, 100, 10 và 1, phía trước có ba cái cúc', cat='Euclid ngồi che mất tấm thẻ trên cùng của sợi dây; chiếc kẹp ở nút thứ ba phía trên số 0, bên cạnh ghi 30 000'),
}


def name(s, x, y, letter):
    s.dot(x, y, INK, 19)
    s.text(x, y + 9, letter, '#fff', size=26, bold=True)


def label(s, x, y, words, size=24):
    w = (len(words) * .56 + .9) * size
    s.rect(round(x - w / 2, 1), y, round(w, 1), size * 1.45, CREAM, INK, 2, r=5)
    s.text(x, y + size * 1.07, words, size=size, bold=True)


def die(x, y, n, k=1.0):
    spots = {1: [(0, 0)], 5: [(0, 0), (-16, -16), (16, -16), (-16, 16), (16, 16)]}[n]
    return group(x, y, k, '<rect x="-31" y="-31" width="62" height="62" rx="11" fill="#fffdf7" stroke-width="2.6"/>' + ''.join(f'<circle cx="{a}" cy="{b}" r="6" fill="{INK}" stroke="none"/>' for a, b in spots), -9)


def glasses(s, xs, y, digits, k, labels=True, size=22):
    for x, d, w in zip(xs, digits, (1000, 100, 10, 1), strict=True):
        s.add(glass(x, y, d, k))
        if labels:
            label(s, x, y + 6, str(w), size)


def draw(lang, t, num):
    # 1: the rope with five cards
    s = Sheet(700, 440)
    wall(s)
    s.rect(60, 12, 320, 416, '#fffaf0', '#b79a6a', 2)
    at = knot_rope(s, 130, 56, 33, over=40)
    card(s, *at(10), '1000', 28)
    card(s, *at(0), '0', 28)
    s.add(peg(*at(3.5), 1.2))
    s.text(226, at(3.5)[1] + 13, '= ?', RUST, 'start', 38, bold=True)
    for i, n in enumerate((100, 10000, 100000, 1000000)):
        label(s, 540, 50 + i * 88, big(n), 32)
    s.save('01', lang, t['rope'])

    # 2: the game
    s = Sheet(700, 480)
    s.rect(0, 0, 700, 480, '#cfe2e3')
    s.line(20, 240, 540, 240, '#8fb0b3', 3, '8 8')
    xs = [84 + i * 132 for i in range(4)]
    glasses(s, xs, 172, (0, 4, 2, 6), 1.14)
    glasses(s, xs, 416, (0, 1, 9, 3), 1.14)
    s.add(die(626, 240, 5, 1.25))
    s.save('02', lang, t['game'])

    # 3: the paper counter
    s = Sheet(700, 470)
    s.rect(0, 0, 700, 470, '#cfe2e3')
    digits = (0, 0, 2, 3, 9, 9)
    x0, y0, gap, w, h = 36, 130, 68, 46, 58
    for i, d in enumerate(digits):                                              # the strips behind the card, each at its own height
        x = x0 + 22 + i * gap
        s.rect(x, 22, w, 430, '#fffdf7', INK, 1.8)
        for v in (d - 3, d - 2, d + 2, d + 3):
            if 0 <= v <= 9:
                s.text(x + w / 2, 245 + (v - d) * h, str(v), size=42, bold=True)
    s.rect(x0, y0, gap * 6 + 22, 200, '#e9c890', INK, 2.6, r=8)
    for i, d in enumerate(digits):
        x = x0 + 22 + i * gap
        s.rect(x, 201, w, h, '#fffdf7', INK, 1.4)
        s.text(x + w / 2, 245, str(d), size=42, bold=True)
        for y in (201, 201 + h):
            s.line(x - 5, y, x + w + 5, y, INK, 4)
    # from the side: the card with its two slits, and the strip that comes out between them
    s.line(590, 120, 590, 196, '#b98a4e', 9)
    s.line(590, 206, 590, 254, '#b98a4e', 9)
    s.line(590, 264, 590, 350, '#b98a4e', 9)
    s.path('M572 430 V290 Q572 260 590 259 Q610 258 610 244 V216 Q610 202 590 201 Q572 200 572 170 V60', stroke=RUST, width=5)
    s.arrow(572, 90, 572, 40, RUST, 5, head=16)
    s.save('03', lang, t['make'])

    # 4: which board?
    s = Sheet(700, 620)
    s.rect(0, 0, 700, 620, '#cba06b')
    for i, (letter, n) in enumerate(GLASSES.items()):
        y = 176 + i * 200
        name(s, 26, y - 134, letter)
        glasses(s, [106 + j * 98 for j in range(4)], y - 20, [int(d) for d in f'{n:04d}'], .94, size=18)
    for i, n in enumerate((3500, 3005, 3050)):
        board(s, 490, 44 + i * 200, str(n), .58)
    s.save('04', lang, t['glasses'])

    # 5: one visitor more
    s = Sheet(700, 430)
    wall(s)
    for i, (letter, n) in enumerate(COUNTERS.items()):
        name(s, 70, 76 + i * 138, letter)
        counter(s, 124, 20 + i * 138, n, 1.1)
    s.save('05', lang, t['counters'])

    # 6: boxes in the corner
    s = Sheet(700, 570)
    u = 27
    point = corner(350, 254, u)
    walls(s, point, 17, 22)
    sticks(s, point)
    block(s, point, (0, 0, 0), (10, 10, LAYERS))
    block(s, point, (0, 0, LAYERS), (10, ROWS, 1))
    block(s, point, (0, ROWS, LAYERS), (BOXES, 1, 1))
    s.save('06', lang, t['boxes'])

    # 7: three ropes
    s = Sheet(700, 500)
    s.rect(0, 0, 700, 500, '#fffaf0')
    for i, (letter, (top, spaces, height)) in enumerate(ROPES.items()):
        x = (74, 290, 540)[i]
        at = knot_rope(s, x, 90, 350 / spaces, spaces, over=70)
        card(s, *at(spaces), big(top), 27)
        card(s, *at(0), '0', 27)
        s.add(peg(*at(height), 1.1))
        name(s, x + 60, 32, letter)
    s.save('07', lang, t['ropes'])

    # 8: three buttons, four glasses
    s = Sheet(700, 340)
    s.rect(0, 0, 700, 340, '#cba06b')
    glasses(s, [100 + i * 166 for i in range(4)], 180, (0, 0, 0, 0), 1.2, size=26)
    for i in range(3):
        s.add(button(272 + i * 78, 290, 27))
    s.save('08', lang, t['three'])

    # 9: the cat on the card
    s = Sheet(700, 470)
    wall(s)
    s.rect(160, 12, 330, 446, '#fffaf0', '#b79a6a', 2)
    at = knot_rope(s, 240, 140, 28, over=126)
    card(s, *at(10), '       ', 30)
    s.rect(262, 166, 190, 13, WOOD, DARK, 2)
    s.add(kit.cat(350, 167, 2.1))
    card(s, *at(0), '0', 28)
    s.add(peg(*at(3), 1.2, side=-1))
    a, b = at(3)
    s.rect(a + 24, b - 24, 130, 48, GOLD, INK, 2.2, r=5)
    s.text(a + 89, b + 11, big(30000), size=30, bold=True)
    s.save('09', lang, t['cat'])


if __name__ == '__main__':
    both(draw, TEXT)
