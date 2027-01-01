"""The pictures of S2 10.4: a kite for 36 is paid with a note of 50, and the change is counted up from the price.

CHANGE is the list of coins in the order in which Edmund lays them down. STOPS is computed from it.
"""
import os
import sys
from itertools import accumulate

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from lane import CREAM, DARK, jump, lane, open_line, price, strips
from sheet import Sheet, both
from shop import board, cup, kite, money, pay, purse, sock, spoon

PRICE, NOTE, CHANGE = 36, 50, [2, 2, 10]
STOPS = list(accumulate(CHANGE, initial=PRICE))
HOME = dict(cup=13, spoon=8, sock=16)
WRONG = [10, 2, 1]

assert STOPS == [36, 38, 40, 50] and sum(CHANGE) == 14 == NOTE - PRICE
assert PRICE + sum(CHANGE) == NOTE
assert [20 - n for n in HOME.values()] == [7, 12, 4]
assert sum(WRONG) == 13 and 50 - 47 == 3 and 47 + 13 == 60


def card(s, x, y, w, h):
    s.rect(x, y, w, h, CREAM, DARK, 3, 16)


TEXT = {
    'en': dict(way='Two pictures of Oliver. At the left he walks to the shop, and he has one note of 50. At the right he comes back with a red kite and three coins: 2, 2 and 10',
               line='A line. At one place stands 36 with the kite over it, and farther right stands 50 with the blue note over it', jumps='The same line with three jumps. Over them lie a 2, a 2 and a 10. Two slips of paper on the line are empty',
               bar='A long strip with the number 50, and under it a strip of the same length in four parts: 36, 2, 2 and 10', home='A cup for 13, a wooden spoon for 8 and a sock for 16. In front lie a note of 20 and the coins 1, 1, 2, 2, 5 and 10',
               wrong='A purse with the price 47, a note of 50, and the coins 10, 2 and 1'),
    'vi': dict(way='Hai tranh vẽ Oliver. Bên trái cậu đi đến tiệm, có một tờ 50. Bên phải cậu đi về với cái diều đỏ và ba đồng xu: 2, 2 và 10',
               line='Một vạch thẳng. Chỗ số 36 có cái diều ở trên, xa hơn về bên phải là số 50 với tờ tiền xanh', jumps='Vẫn vạch ấy, có ba bước nhảy. Phía trên là đồng 2, đồng 2 và đồng 10. Hai mẩu giấy trên vạch còn trống',
               bar='Một băng giấy dài ghi 50, bên dưới là một băng dài đúng bằng thế chia bốn phần: 36, 2, 2 và 10', home='Cái cốc giá 13, cái thìa gỗ giá 8, chiếc tất giá 16. Phía trước có tờ 20 và các đồng xu 1, 1, 2, 2, 5 và 10',
               wrong='Cái ví giá 47, một tờ 50, và ba đồng xu 10, 2 và 1'),
}


def chalk(s, y):
    at = open_line(s, 60, y, 580, 35, 51, (), 24, dust=False)
    for n in (PRICE, NOTE):
        s.line(at(n), y - 10, at(n), y + 10, DARK, 4)
        s.text(at(n), y + 42, n, size=28, bold=True)
    return at


def draw(lang, t, num):
    s = Sheet(700, 400)
    lane(s, 150)
    s.rect(346, 0, 8, 400, CREAM)
    s.add(kit.person('oliver', 90, 340, 1.35, 1))
    card(s, 158, 196, 170, 110)
    s.add(money(50, 243, 251, 1.0))
    s.add(kit.person('oliver', 616, 340, 1.35, -1))
    card(s, 372, 124, 180, 254)
    s.add(kite(462, 196, .88, 12, tail=False))
    pay(s, 390, 334, [2, 2, 10], .82, 12)
    s.save('01', lang, t['way'])

    s = Sheet(700, 300)
    board(s)
    at = chalk(s, 216)
    s.add(kite(at(PRICE), 120, .95, 8, tail=False), money(NOTE, at(NOTE) - 12, 130, 1.0))
    s.save('02', lang, t['line'])

    s = Sheet(700, 300)
    board(s)
    at = chalk(s, 216)
    for a, b, v in zip(STOPS, STOPS[1:], CHANGE, strict=False):
        jump(s, at(a), at(b), 204, 30 if v == 2 else 46)
        s.add(money(v, (at(a) + at(b)) / 2, 122 if v == 2 else 92, 1.05))
    for n in STOPS[1:-1]:
        s.line(at(n), 206, at(n), 226, DARK, 4)
        s.rect(at(n) - 24, 230, 48, 38, '#fffdf7', DARK, 2, 5)
    s.save('03', lang, t['jumps'])

    s = Sheet(700, 400)
    board(s)
    strips(s, 50, 104, [NOTE], 12, h=52, colours=(1,), size=28)
    edges = strips(s, 50, 174, [PRICE, *CHANGE], 12, h=52, colours=(0, 2, 2, 3), size=24)
    s.add(money(NOTE, 350, 54, .9))
    s.add(kite(edges[0] + 216, 306, .9, 0, tail=False))
    for v, x in zip(CHANGE, (edges[1] - 24, edges[2] + 20, (edges[3] + edges[4]) / 2), strict=True):
        s.add(money(v, x, 272, .8))
    s.save('04', lang, t['bar'])

    s = Sheet(700, 360)
    board(s)
    for thing, x, n in ((cup, 130, HOME['cup']), (spoon, 350, HOME['spoon']), (sock, 560, HOME['sock'])):
        s.add(thing(x, 92, .95), price(x - 44, 188, n, .95))
    s.add(money(20, 112, 286, 1.0))
    pay(s, 222, 286, [1, 1, 2, 2, 5, 10], 1.0, 16)
    s.save('05', lang, t['home'])

    s = Sheet(700, 270)
    board(s)
    s.add(purse(112, 52, 1.2), price(56, 200, 47, 1.2), money(50, 300, 140, 1.15))
    s.line(412, 40, 412, 230, '#c9a464', 3, '2 11')
    pay(s, 450, 140, WRONG, 1.15, 16)
    s.save('06', lang, t['wrong'])


both(draw, TEXT)
