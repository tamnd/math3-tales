"""The pictures of S2 10.2: seven pieces of money as they roll out of a purse, and the same seven in a row.

ROLLED and ROW are the same pieces in two orders. The numbers under the pieces are computed from the lists.
"""
import os
import sys
from itertools import accumulate

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from lane import DARK, guest
from sheet import Sheet, both
from shop import ALICE, backdoor, board, counter, cup, finger, money, money_width, purse, shop_bell, spread

ROLLED = [2, 50, 10, 1, 20, 5, 10]
ROW = sorted(ROLLED, reverse=True)
STOP = 3                                                                            # Alice's finger lies on the piece with this index when the bell rings
HOME = [20, 20, 10, 5, 2, 2, 1]

assert ROW == [50, 20, 10, 10, 5, 2, 1] and len(ROW) == 7
assert list(accumulate(ROLLED)) == [2, 52, 62, 63, 83, 88, 98]
assert list(accumulate(ROW)) == [50, 70, 80, 90, 95, 97, 98]
assert list(accumulate(ROW[::-1])) == [1, 3, 8, 18, 28, 48, 98]
assert list(accumulate(ROW))[STOP] == 90 and ROW[STOP] == 10
assert list(accumulate(HOME)) == [20, 40, 50, 55, 57, 59, 60]
assert sum([10, 10, 5, 1]) == 26


def so_far(s, x, y, n):
    """How much it is up to this piece, on a slip of paper."""
    s.rect(x - 22, y, 44, 36, '#fffdf7', DARK, 2, 5)
    s.text(x, y + 26, n if n is not None else '', size=24, bold=True)


TEXT = {
    'en': dict(rolled='An open purse. Out of it seven pieces of money have rolled. From left to right: 2, 50, 10, 1, 20, 5 and 10', bell='Edmund is counting at the counter. Behind him the cat pulls the cord of the shop bell',
               row='The seven pieces in a row: 50, 20, 10, 10, 5, 2, 1. Under the first two stand 50 and 70', stop="The same row. Alice's finger lies on the fourth piece",
               both='Two rows with the same seven pieces. Above: 2, 50, 10, 1, 20, 5, 10. Below: 50, 20, 10, 10, 5, 2, 1. Under each row three slips of paper are empty', home='A cup lies on its side, and before it lie seven pieces of paper money'),
    'vi': dict(rolled='Một cái ví mở toang, bảy mảnh tiền đã lăn ra ngoài. Từ trái sang phải: 2, 50, 10, 1, 20, 5 và 10', bell='Ông Edmund đang đếm tiền ở quầy. Sau lưng ông, con mèo kéo dây chuông cửa',
               row='Bảy mảnh tiền xếp thành dãy: 50, 20, 10, 10, 5, 2, 1. Dưới hai mảnh đầu ghi 50 và 70', stop='Vẫn dãy ấy. Ngón tay Alice nằm trên mảnh thứ tư',
               both='Hai dãy cùng có bảy mảnh tiền ấy. Dãy trên: 2, 50, 10, 1, 20, 5, 10. Dãy dưới: 50, 20, 10, 10, 5, 2, 1. Mỗi dãy có ba ô còn trống', home='Một cái cốc nằm nghiêng, trước miệng cốc là bảy mảnh tiền giấy'),
}
LIE = ((-4, 14), (8, -9), (-10, 12), (6, -16), (-8, 8), (10, -14), (-4, 10))                       # how far each piece has rolled up or down, and how it is turned
SHOWN = ({0, 1, 2, 4}, {0, 1, 2, 4})                                                                  # the slips of picture 5 with a number on them, for both rows


def draw(lang, t, num):
    s = Sheet(700, 320)
    board(s)
    s.add(purse(190, 84, 1.2, 104))
    for a, b, turn in ((236, 76, 0), (262, 104, 30), (230, 116, 60)):                                  # the way out of the purse
        s.path(f'M{a} {b} q14 2 22 12', stroke='#c9a464', width=3, extra=f'transform="rotate({turn} {a} {b})"')
    x = 34
    for v, (dy, turn) in zip(ROLLED, LIE, strict=True):
        wide = money_width(v, 1.05)
        s.add(money(v, x + wide / 2, 226 + dy, 1.05, turn))
        x += wide + 17
    assert x < 700
    s.save('01', lang, t['rolled'])

    s = Sheet(700, 440)
    backdoor(s, 290, 130, bell=False)
    s.add(shop_bell(252, 96, True))
    s.path('M252 124 Q262 180 250 236', stroke=DARK, width=3)
    s.add(kit.cat(228, 306, 1.35))
    s.path('M236 264 Q246 252 251 236', stroke=kit.INK, width=8, extra='stroke-linecap="round"')
    s.add(guest('edmund', 480, 330, 1.35, 1, -50))
    counter(s, 300, 246, 388, 96)
    for v, x, y, turn in zip(ROLLED, (334, 386, 448, 492, 554, 624, 654), (272, 312, 272, 314, 279, 320, 272), (14, -8, 0, -16, 7, 0, 0), strict=True):
        s.add(money(v, x, y, .66, turn))
    s.save('02', lang, t['bell'])

    s = Sheet(700, 230)
    board(s)
    for i, (x, n) in enumerate(zip(spread(s, ROW, 78, 30, 670, 1.1), accumulate(ROW), strict=True)):
        so_far(s, x, 140, n if i < 2 else None)
    s.save('03', lang, t['row'])

    s = Sheet(700, 230)
    board(s)
    places = spread(s, ROW, 78, 30, 670, 1.1)
    s.add(finger(places[STOP], 104, 0, 1.15, ALICE))
    s.save('04', lang, t['stop'])

    s = Sheet(700, 380)
    board(s)
    s.line(20, 190, 680, 190, '#c9a464', 3, '2 11')
    for pieces, y, shown in ((ROLLED, 66, SHOWN[0]), (ROW, 246, SHOWN[1])):
        for i, (x, n) in enumerate(zip(spread(s, pieces, y, 30, 670, 1.1), accumulate(pieces), strict=True)):
            so_far(s, x, y + 54, n if i in shown else None)
    s.save('05', lang, t['both'])

    s = Sheet(700, 300)
    board(s)
    s.add(cup(96, 158, 1, 82))
    for v, x, y, turn in zip([10, 2, 20, 1, 20, 5, 2], (206, 268, 352, 418, 548, 500, 640), (96, 220, 90, 222, 92, 226, 216), (0, 16, -8, 0, 12, 0, -14), strict=True):
        s.add(money(v, x, y, 1.1, turn))
    s.save('06', lang, t['home'])


assert sorted([10, 2, 20, 1, 20, 5, 2]) == sorted(HOME)
both(draw, TEXT)
