"""The pictures of S2 10.3: 87 shells as 87 brown coins, and the same 87 as five pieces of money.

ROWS says how many rows of ten each piece of Alice stands for. The program checks that her pieces are the fewest possible and that the coins in the picture are as many as the text says.
"""
import os
import sys
from itertools import combinations

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from lane import COINS, DARK, INK, guest, price
from sheet import Sheet, both
from shop import backdoor, board, bucket, counter, empty, fewest, lamp, least_count, money, money_width, pay, spread

PRICE = 87
ALICE = [50, 20, 10, 5, 2]
BOX = [50, 20, 10, 10, 5, 2, 1]                                                     # all that is in her box when the first note lies there: a second ten is there too
SLIPS = [20, 20, 10, 10, 10, 5, 5, 2, 2, 1, 1, 1]
HANDS = dict(A=[20, 5], B=[10, 10, 5], C=[5, 5, 5, 5], D=[10, 5, 5, 5])

assert sum(ALICE) == PRICE and fewest(PRICE) == ALICE and least_count(PRICE) == 5
assert not [v for v in ALICE[1:] if v not in BOX] and BOX.count(10) == 2
assert divmod(PRICE, 10) == (8, 7) and PRICE - 50 == 37 and 37 - 20 == 17 and 17 - 10 == 7
assert min(len(c) for n in range(1, 8) for c in combinations(SLIPS, n) if sum(c) == 43) == 4 == len([20, 20, 2, 1])
assert sum([20, 10, 10, 2, 1]) == sum([10, 10, 10, 5, 5, 2, 1]) == 43
assert {k: sum(v) for k, v in HANDS.items()} == dict(A=25, B=25, C=20, D=25)
assert fewest(87, (10, 5, 2, 1)) == [10] * 8 + [5, 2]
ways = {(a, b, c) for a in range(7) for b in range(4) for c in range(2) if a + 2 * b + 5 * c == 6}
assert len(ways) == 5


def ones(x, y, n, step, k, gone=0):
    """Brown coins in rows of ten from the upper left corner. gone: how many of the first ones are only an empty place. Returns SVG."""
    return ''.join((empty if i < gone else lambda a, b, r: money(1, a, b, k))(x + step * (i % 10 + .5), y + step * (i // 10 + .5), 31 * k) for i in range(n))


def box(x, y, w, h, s):
    """Alice's tin box from above."""
    s.rect(x, y, w, h, '#b9c4ca', DARK, 3, 14)
    s.rect(x + 9, y + 9, w - 18, h - 18, '#e7ecee', DARK, 2, 8)


TIN = f'<g stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"><path d="M-30 -6 L-24 -32 H36 L30 -6 Z" fill="#8f999f"/><rect x="-30" y="-6" width="60" height="26" rx="3" fill="#b9c4ca"/><path d="M-30 4 H30" stroke="#fff" stroke-width="3" stroke-opacity=".7"/></g>'

TEXT = {
    'en': dict(one='Two blue lamps on the counter with the price 87. Oliver stands beside a bucket full of brown coins', two='Brown coins in rows of ten, and a last row that is not full',
               three='Alice holds out a small tin box. Edmund looks for a bucket behind her. On the counter lie the brown coins of Oliver in rows, and Oliver stands beside his lamp', four='The blue note lies beside five empty rows. Three full rows and seven coins are still there. In the tin box lie a 50, a 20, two 10s, a 5, a 2 and a 1',
               five='Five pieces of money, 50, 20, 10, 5 and 2, and beside each one as many brown coins as it is worth', six='A label with the price 43 and twelve slips of paper money', seven='Four plates with money, A, B, C and D'),
    'vi': dict(one='Hai cái đèn xanh trên quầy, giá 87. Oliver đứng cạnh một xô đầy xu nâu', two='Xu nâu xếp thành từng dãy mười đồng, dãy cuối còn thiếu',
               three='Alice chìa ra một cái hộp sắt nhỏ. Ông Edmund rướn người tìm cái xô sau lưng cô bé. Trên quầy còn mấy dãy xu nâu của Oliver, Oliver đứng cạnh cái đèn của mình', four='Tờ 50 nằm cạnh năm dãy trống. Còn lại ba dãy đầy và bảy đồng xu. Trong hộp sắt có 50, 20, hai đồng 10, 5, 2 và 1',
               five='Năm mảnh tiền 50, 20, 10, 5 và 2, cạnh mỗi mảnh là từng ấy xu nâu', six='Nhãn giá ghi 43 và mười hai mảnh tiền giấy', seven='Bốn cái đĩa đựng tiền: A, B, C và D'),
}


def shop(s, edmund):
    backdoor(s, 290, 130)
    s.add(edmund)
    counter(s, 300, 246, 388, 96)


def draw(lang, t, num):
    s = Sheet(700, 440)
    shop(s, guest('edmund', 440, 330, 1.35, -1, -70))
    s.add(lamp(540, 318, .95), lamp(636, 318, .95), price(350, 300, PRICE, 1.0))
    s.add(kit.person('oliver', 176, 404, 1.35, 1, -30), bucket(244, 412, .78))
    s.save('01', lang, t['one'])

    s = Sheet(700, 400)
    board(s)
    s.add(ones(150, 24, PRICE, 39, .56))
    s.save('02', lang, t['two'])

    s = Sheet(700, 440)
    shop(s, guest('edmund', 420, 326, 1.35, -1, -20))
    for i in range(PRICE):                                                                            # Oliver's rows still lie there
        s.add(f'<circle cx="{334 + 13.4 * (i % 10):.1f}" cy="{253 + 10.3 * (i // 10):.1f}" r="5" fill="{COINS[1][1]}" stroke="{COINS[1][2]}" stroke-width="1.2"/>')
    s.add(lamp(636, 322, .95), price(484, 302, PRICE, .95))
    s.add(kit.person('oliver', 46, 410, 1.3, 1, -30), lamp(104, 420, .8))
    s.add(kit.person('alice', 206, 404, 1.35, 1, 12))
    s.add(f'<g transform="translate(272 300)">{TIN}</g>')
    s.save('03', lang, t['three'])

    s = Sheet(700, 410)
    board(s)
    s.add(money(50, 160, 24 + 2.5 * 36, 1.1), ones(300, 24, PRICE, 36, .52, 50))
    box(24, 222, 262, 164, s)
    spread(s, BOX[:2], 266, 42, 268, .78)
    spread(s, BOX[2:], 340, 40, 270, .74)
    s.save('04', lang, t['four'])

    s = Sheet(700, 500)
    board(s)
    y = 24
    for v in ALICE:
        rows = max(1, v // 10)
        tall = max(rows * 30, 62 if v in (20, 10) else 56)
        if v != 50:
            s.line(24, y - 6, 676, y - 6, '#c9a464', 2.4, '2 9')
        s.add(money(v, 130, y + tall / 2, .8 if v >= 20 else 1))
        s.add(ones(300, y + tall / 2 - rows * 15, v, 30, .43))
        y += tall + 12
    s.save('05', lang, t['five'])

    s = Sheet(700, 330)
    board(s)
    s.add(price(290, 50, 43, 1.1))
    spread(s, SLIPS[:5], 130, 62, 638, 1)
    spread(s, SLIPS[5:], 226, 90, 610, 1)
    s.save('06', lang, t['six'])

    s = Sheet(700, 360)
    board(s)
    for (name, pieces), (x, y) in zip(HANDS.items(), ((190, 96), (510, 96), (190, 264), (510, 264)), strict=True):
        s.add(f'<ellipse cx="{x}" cy="{y}" rx="140" ry="74" fill="#fdfaf0" stroke="{DARK}" stroke-width="2.6"/><ellipse cx="{x}" cy="{y}" rx="116" ry="58" fill="none" stroke="#d9cfb4" stroke-width="2"/>')
        wide = sum(money_width(v, .78) for v in pieces) + 10 * (len(pieces) - 1)
        pay(s, x - wide / 2, y, pieces, .78, 10)
        s.text(x - 158, y - 50, name, size=30, bold=True)
    s.save('07', lang, t['seven'])


both(draw, TEXT)
