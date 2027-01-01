"""The pictures of the workshop of S3 chapter 3: the empty tray, three crosses, a plate with wool, and eight puzzles.

The numbers of each picture stand here as data, and the asserts hold the answers that the text gives.
"""
import sys
from math import cos, pi, sin
from pathlib import Path

import kit
from landing import jump
from market import CREAM, DARK, GOLD, INK, LIGHT, RUST, chalk_line, cloth, guest, hundred, label, nest, rack_side, tray
from sheet import Sheet, both

sys.path.append(str(Path(__file__).parents[1]))
from store import bowl, coin, plank, store  # noqa: E402

CARD = (10, 5, 40, 15, 8, 30, 2, 60, 20)                                    # the game: one card and one throw
DICE, STEP = (3, 4), {1: 2, 2: 2, 3: 5, 4: 5, 5: 10, 6: 10}
WOOL = [2 * i % 10 for i in range(4)]                                       # the wool of the twos, not yet finished
PAIRS = 7                                                                   # puzzle 1
PLACES = ((4, 0), (0, 4))                                                   # puzzle 2: racks, and eggs in the bowl
ROWS = {2: (8, 16, 23, 34), 5: (15, 40, 52, 65), 10: (30, 90, 45, 60)}      # puzzle 3: one number in each row is wrong
PURSES = {5: 5, 10: 3}                                                      # puzzle 4
NESTS = (8, 5)                                                              # puzzle 5
ENDS = (5, 0, 4, 7)                                                         # puzzle 6
GOAL, WALKERS = 20, (('alice', 2), ('oliver', 5), ('rufus', 10))            # puzzle 7
SEEN, TOGETHER = {5: 2, 10: 1, 2: 3}, 31                                    # puzzle 8

products = {step * n for step in (2, 5, 10) for n in range(1, 7)}
assert len(products) == 14 and len(set(CARD)) == 9 and set(CARD) <= products and DICE[0] * STEP[DICE[1]] == 15 and 15 in CARD
assert WOOL == [0, 2, 4, 6] and 2 * PAIRS == 14 and [10 * a + b for a, b in PLACES] == [40, 4]
assert {n: [m for m in row if m % n] for n, row in ROWS.items()} == {2: [23], 5: [52], 10: [45]} and 52 % 2 == 0 and 45 % 5 == 0 and all(23 % n for n in ROWS)
assert [value * many for value, many in PURSES.items()] == [25, 30] and NESTS[0] * NESTS[1] == 40
assert {n: [end for end in ENDS if end in {n * i % 10 for i in range(10)}] for n in (2, 5, 10)} == {2: [0, 4], 5: [5, 0], 10: [0]}
assert [GOAL // step for _, step in WALKERS] == [10, 4, 2] and all(10 % step == 0 for _, step in WALKERS)
assert TOGETHER - sum(value * many for value, many in SEEN.items()) == 5

TEXT = {
    'en': dict(play='The Hundred Tray without eggs, with the numbers from 1 to 100 under its nests, and Rufus beside it', game='A card with nine numbers, two dice that show three and four, and a small key: one or two is a step of 2, three or four a step of 5, five or six a step of 10',
               make='Three plates with ten slits and the digits from 0 to 9: without wool, with wool from 0 to 2, and with wool from 0 to 2, 4 and 6', boots='Pairs of boots in a row', places='Two places on the shelf: four full racks with an empty bowl, and four eggs in a bowl without a rack',
               rows='Three strips of paper. Twos: 8, 16, 23, 34. Fives: 15, 40, 52, 65. Tens: 30, 90, 45, 60', twos='twos', fives='fives', tens='tens', purses='On the left five silver coins with a wavy edge, on the right three tiny golden coins', nests='Eight nests with five eggs in each',
               paws='Four labels. A black paw hides the first digit of each, and one sees only the last digits 5, 0, 4 and 7', walk='Three chalk lines from 0 to 20. Alice begins with a jump of 2, Oliver with a jump of 5 and Rufus with a jump of 10',
               coin='Two coins with a wavy edge, three coins with a hole, one tiny coin, the cat, and a label with the number 31', turn='A tray with three rows of seven nests, and the same tray after a quarter turn'),
    'vi': dict(play='Khay một trăm chưa có trứng, dưới các ổ ghi số từ 1 đến 100, chú Rufus đứng bên cạnh', game='Một tấm thẻ có chín số, hai con xúc xắc ra ba chấm và bốn chấm, cùng bảng ghi nhớ: một hoặc hai chấm là bước 2, ba hoặc bốn chấm là bước 5, năm hoặc sáu chấm là bước 10',
               make='Ba cái đĩa có mười khe và các chữ số từ 0 đến 9: đĩa chưa có len, đĩa có len từ 0 đến 2, đĩa có len từ 0 qua 2, 4 đến 6', boots='Một dãy ủng xếp từng đôi', places='Hai chỗ trên kệ: bốn vỉ đầy cạnh cái bát không, và cái bát có bốn quả trứng mà không có vỉ nào',
               rows='Ba dải giấy. Bước 2: 8, 16, 23, 34. Bước 5: 15, 40, 52, 65. Bước 10: 30, 90, 45, 60', twos='bước 2', fives='bước 5', tens='bước 10', purses='Bên trái có năm đồng bạc viền lượn sóng, bên phải có ba đồng vàng bé xíu', nests='Tám ổ, mỗi ổ năm quả trứng',
               paws='Bốn tờ nhãn. Chân mèo đen che mất chữ số đầu, chỉ còn thấy các chữ số cuối 5, 0, 4 và 7', walk='Ba vạch phấn từ 0 đến 20. Alice nhảy bước đầu 2 đơn vị, Oliver 5 đơn vị, chú Rufus 10 đơn vị',
               coin='Hai đồng xu viền lượn sóng, ba đồng có lỗ, một đồng bé xíu, con mèo và tờ nhãn ghi số 31', turn='Một khay có ba hàng, mỗi hàng bảy ổ, và vẫn khay ấy sau khi xoay một phần tư vòng'),
}


def die(s, x, y, n, size=70):
    """One dice with its middle at (x, y)."""
    s.rect(x - size / 2, y - size / 2, size, size, '#fffdf7', INK, 2.6, r=size * .17)
    d = size * .26
    for a, b in {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)],
                 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1)]}[n]:
        s.dot(x + a * d, y + b * d, INK, size * .085)


def plate(s, x, y, path=(), r=104):
    """A paper plate with ten slits. path: the digits that the wool has passed."""
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fffdf7" stroke="{INK}" stroke-width="2.4"/>')
    at = lambda n, d, more=0: (x + d * r * sin(2 * pi * n / 10 + more), y - d * r * cos(2 * pi * n / 10 + more))   # noqa: E731
    for n in range(10):
        (a, b), (c, d) = at(n, 1), at(n, .78)
        s.path(f'M{a:.1f} {b:.1f} L{c:.1f} {d:.1f}', stroke=INK, width=2.6, opacity=0, extra='stroke-linecap="round"')
        a, b = at(n, .885, .2)
        s.text(round(a, 1), round(b + 7, 1), str(n), size=20, bold=True)
    for m, n in zip(path, path[1:], strict=False):
        (a, b), (c, d) = at(m, .78), at(n, .78)
        s.path(f'M{a:.1f} {b:.1f} L{c:.1f} {d:.1f}', stroke=RUST, width=5, opacity=0, extra='stroke-linecap="round"')
    if path:
        a, b = at(path[0], .78)
        s.dot(round(a, 1), round(b, 1), RUST, 6)
        (a, b), (c, d), (e, f) = at(path[-1], .78), at(path[-1], 1.02), at(path[-1], 1.02, .3)
        s.path(f'M{a:.1f} {b:.1f} L{c:.1f} {d:.1f} Q{(c - x) * 1.18 + x:.1f} {(d - y) * 1.18 + y:.1f} {(e - x) * 1.1 + x:.1f} {(f - y) * 1.1 + y:.1f}', stroke=RUST, width=5, opacity=0, extra='stroke-linecap="round"')


def boot(x, y, side, k=1.0):
    """One rubber boot from the side, 40 x 74 times k. side = 1 points to the right. (x, y) is the middle of its sole."""
    return (f'<g transform="translate({x:.1f} {y}) scale({k * side} {k})" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-18 0 V-70 H2 V-26 Q20 -24 20 -6 V0 Z" fill="#4d7c5a"/>'
            f'<path d="M-18 0 H21 V-6 H-18 Z" fill="#2f4d38"/><path d="M-18 -70 H2 V-60 H-18 Z" fill="{GOLD}"/></g>')


def paw(x, y, k=1.0):
    """The front leg and the paw of a black cat that come from above. (x, y) is the middle of the paw."""
    toe = ''.join(f'<path d="M{a} 20 v11" stroke="#8d897f" stroke-width="2.4" stroke-linecap="round"/>' for a in (-9, 9))
    return f'<g transform="translate({x} {y}) scale({k})"><path d="M-20 -130 L-26 8 Q-28 36 0 36 Q28 36 26 8 L20 -130 Z" fill="{kit.INK}"/>{toe}</g>'


def draw(lang, t, num):
    # 1: the play
    s = Sheet(700, 440)
    store(s, 400)
    hundred(s, 236, 220, .88, eggs=set())
    s.add(guest('rufus', 580, 424, 1.55, -1, 22))
    s.save('01', lang, t['play'])

    # 2: three crosses in a row
    s = Sheet(700, 330)
    cloth(s)
    for i, n in enumerate(CARD):
        row, column = divmod(i, 3)
        s.rect(36 + 90 * column, 30 + 90 * row, 90, 90, '#fffdf7', INK, 2.4)
        s.text(81 + 90 * column, 88 + 90 * row, str(n), size=36, bold=True)
    die(s, 440, 82, DICE[0], 84)
    die(s, 570, 82, DICE[1], 84)
    s.rect(370, 148, 296, 154, CREAM, DARK, 2, r=8)
    for i, n in enumerate((2, 5, 10)):
        y = 175 + 50 * i
        for j, face in enumerate(f for f in STEP if STEP[f] == n):
            die(s, 408 + 52 * j, y, face, 40)
        s.arrow(496, y, 548, y, INK, 3.4, head=12)
        s.text(604, y + 11, str(n), size=32, bold=True)
    s.save('02', lang, t['game'])

    # 3: the plate with wool
    s = Sheet(700, 250)
    s.rect(0, 0, 700, 250, '#e6ecdc')
    for x, path in ((118, ()), (350, WOOL[:2]), (582, WOOL)):
        plate(s, x, 125, path)
    s.save('03', lang, t['make'])

    # 4: boots
    s = Sheet(700, 180)
    store(s, 150)
    for i in range(PAIRS):
        for side in (-1, 1):
            s.add(boot(56 + 98 * i + side * 21, 162, side))
    s.save('04', lang, t['boots'])

    # 5: four and four
    s = Sheet(700, 310)
    store(s, 400, 200, posts=(24, 346, 664))
    for x, (racks, loose) in zip((124, 540), PLACES, strict=True):
        for i in range(racks):
            s.add(rack_side(x, 200 - 35 * i, .74))
        s.add(bowl(x + (182 if racks else 0), 200, .8, loose))
        label(s, x + (84 if racks else 0), 254, '', 36, 96)
    s.save('05', lang, t['places'])

    # 6: one number too many
    s = Sheet(700, 290)
    s.rect(0, 0, 700, 290, '#e6ecdc')
    for i, (n, word) in enumerate(((2, 'twos'), (5, 'fives'), (10, 'tens'))):
        y = 22 + 86 * i
        s.rect(20, y, 130, 70, LIGHT, DARK, 2.4, r=8)
        s.text(85, y + 43, t[word], size=25, bold=True)
        s.rect(164, y, 516, 70, '#fffdf7', INK, 2)
        for j, m in enumerate(ROWS[n]):
            s.text(228 + 129 * j, y + 48, str(m), size=38, bold=True)
    s.save('06', lang, t['rows'])

    # 7: two purses
    s = Sheet(700, 220)
    cloth(s)
    for i in range(PURSES[5]):
        s.add(coin(74 + 84 * (i % 3) + 42 * (i // 3), 70 + 82 * (i // 3), 5, 1.35))
    for i in range(PURSES[10]):
        s.add(coin(476 + 76 * i, 110, 10, 1.35))
    s.line(366, 30, 366, 190, INK, 2.4, dash='8 8')
    s.save('07', lang, t['purses'])

    # 8: fives for the racks
    s = Sheet(700, 240)
    cloth(s, '#e8dcc0')
    for i in range(NESTS[0]):
        s.add(nest(98 + 168 * (i % 4), 112 + 108 * (i // 4), NESTS[1], 1.22))
    s.save('08', lang, t['nests'])

    # 9: four paws
    s = Sheet(700, 210)
    s.rect(0, 0, 700, 210, '#ecdcbd')
    for i, end in enumerate(ENDS):
        x = 96 + 170 * i
        s.rect(x - 66, 70, 132, 108, CREAM, DARK, 2.6, r=6)
        s.text(x + 30, 148, str(end), size=72, bold=True)
        s.add(paw(x - 28, 112, 1.05))
    s.save('09', lang, t['paws'])

    # 10: three ways to twenty
    s = Sheet(700, 430)
    s.rect(0, 0, 700, 430, '#6f7f86')
    for i, (who, step) in enumerate(WALKERS):
        y = 104 + 140 * i
        at = chalk_line(s, 90, y, 28, GOAL, labels={0, GOAL}, size=22, floor=False)
        s.add(guest(who, 44, y + 20, .56, 1, -50, holds=False) if who == 'rufus' else kit.person(who, 44, y + 20, .68, 1))
        jump(s, at(0), at(step), y - 14, 16 + 2 * step, '#ffe08a')
    s.save('10', lang, t['walk'])

    # 11: the coin under the cat
    s = Sheet(700, 260)
    cloth(s)
    for v, x, y in ((5, 76, 84), (2, 180, 76), (10, 268, 104), (2, 92, 184), (5, 204, 180), (2, 318, 186)):
        s.add(coin(x, y, v, 1.45))
    s.add(kit.cat(458, 222, 2.6, kit.INK, -1))
    label(s, 614, 130, TOGETHER, 46)
    s.save('11', lang, t['coin'])

    # 12: the next door
    s = Sheet(700, 380)
    cloth(s, '#e8dcc0')
    tray(s, 200, 190, 3, 7, 1, eggs=False)
    tray(s, 560, 190, 3, 7, 1, eggs=False, turn=1)
    s.arrow(384, 190, 452, 190, INK, 4, head=14)
    s.save('12', lang, t['turn'])


if __name__ == '__main__':
    both(draw, TEXT)
