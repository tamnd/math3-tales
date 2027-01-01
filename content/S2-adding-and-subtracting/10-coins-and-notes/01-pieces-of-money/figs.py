"""The pictures of S2 10.1: a big coin of one shell, a small coin of ten, and the brown coins that one gets for the gold one.

The coins are numbers in lists, and the asserts compare their sums with the words of the tale.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from lane import COINS, DARK, guest, price
from sheet import Sheet, both
from shop import EDMUND, OLIVER, backdoor, board, counter, empty, finger, money, money_width, spinning_top

HAD, HAS, TOP_PRICE = 10, 1, 10
FOR_GOLD = [1] * 10
FOUR, SILVER = [1] * 4, 5
HOME = [5, 1, 20, 10, 2]                                                            # as they lie in the picture

assert COINS[1][0] == max(c[0] for c in COINS.values()) and COINS[10][0] == min(c[0] for c in COINS.values())   # the largest coin is the 1, the smallest is the 10
assert sum(FOR_GOLD) == HAD and HAD - HAS == 9
assert HAS < TOP_PRICE == HAD
assert sum(FOUR) < SILVER and len(FOUR) > 1
size = sorted(HOME, key=lambda v: money_width(v))
assert all(money_width(b) - money_width(a) >= 8 for a, b in zip(size, size[1:], strict=False))                  # one can see which of two pieces is larger
assert size == [10, 5, 2, 1, 20] and sorted(HOME) == [1, 2, 5, 10, 20]
assert [a for a, b in zip(size, sorted(HOME), strict=True) if a == b] == [20]                                   # only the note lies in the same place in both rows
assert sum([2, 2, 2]) > 5


def soap(x, y, n):
    """Pieces of soap in one pile."""
    return ''.join(f'<rect x="{x - 24 + (i % 2) * 4}" y="{y - 17 - 17 * i}" width="48" height="16" rx="6" fill="#e9b9c9" stroke="{DARK}" stroke-width="2"/>' for i in range(n))


def tens(s, x, y, place):
    """Ten places in two rows of five; place(i, x, y) draws the one with the number i."""
    for i in range(10):
        place(i, x + 82 * (i % 5), y + 84 * (i // 5))


TEXT = {
    'en': dict(two='On the counter behind the shop lie a large brown coin with a 1 and a small gold coin with a 10. Oliver looks at them, and Edmund counts soap',
               top='A red top with the price 10 stands on the counter. Oliver has put the large brown coin beside it, and Edmund bends over it',
               ten='One small gold coin at the left, and ten large brown coins at the right', nine='One brown coin and nine empty places',
               four='At the left four large brown coins, at the right one smaller silver coin with a 5', home='Five pieces of money lie mixed: 5, 1, 20, 10 and 2',
               had='he had', has='he has'),
    'vi': dict(two='Trên quầy sau cửa hàng có một đồng xu nâu to ghi số 1 và một đồng xu vàng nhỏ ghi số 10. Oliver đang nhìn, còn Edmund đếm xà phòng',
               top='Con quay đỏ giá 10 đứng trên quầy. Oliver đã đặt đồng xu nâu to bên cạnh, còn Edmund nhìn đồng xu',
               ten='Bên trái là một đồng xu vàng nhỏ, bên phải là mười đồng xu nâu to', nine='Một đồng xu nâu và chín chỗ trống',
               four='Bên trái bốn đồng xu nâu to, bên phải một đồng xu bạc nhỏ hơn ghi số 5', home='Năm mảnh tiền nằm lẫn lộn: 5, 1, 20, 10 và 2',
               had='lúc đầu', has='bây giờ'),
}


def draw(lang, t, num):
    s = Sheet(700, 440)
    backdoor(s, 290, 130)
    s.add(guest('edmund', 520, 330, 1.35, 1, -8))
    counter(s, 232, 246, 452, 96)
    s.add(soap(606, 300, 5), soap(660, 300, 3))
    s.add(kit.person('oliver', 176, 404, 1.35, 1, 22))
    s.add(money(10, 300, 296, 1.15), money(1, 400, 296, 1.15))
    s.save('01', lang, t['two'])

    s = Sheet(700, 440)
    backdoor(s, 290, 130)
    s.add(guest('edmund', 560, 330, 1.35, -1, -30))
    counter(s, 232, 246, 452, 96)
    s.add(spinning_top(300, 318, 1.1), price(350, 300, TOP_PRICE, .95), money(HAS, 496, 298, 1.15))
    s.add(kit.person('oliver', 176, 404, 1.35, 1, 10))
    s.save('02', lang, t['top'])

    s = Sheet(700, 250)
    board(s)
    s.add(money(10, 110, 120, 1.15), finger(110, 150, 0, .9, EDMUND))
    s.line(206, 40, 206, 210, '#c9a464', 3, '2 11')
    tens(s, 274, 84, lambda i, x, y: s.add(money(FOR_GOLD[i], x, y, 1.15)))
    s.save('03', lang, t['ten'])

    s = Sheet(700, 250)
    board(s)
    tens(s, 186, 84, lambda i, x, y: s.add(money(1, x, y, 1.15) if i < HAS else empty(x, y, 36)))
    s.save('04', lang, t['nine'])

    s = Sheet(700, 250)
    board(s)
    for i, v in enumerate(FOUR):
        s.add(money(v, 110 + 88 * (i % 2), 80 + 88 * (i // 2), 1.15))
    s.line(330, 40, 330, 210, '#c9a464', 3, '2 11')
    s.add(money(SILVER, 510, 124, 1.15), finger(334, 192, 0, .62, OLIVER))
    s.save('05', lang, t['four'])

    s = Sheet(700, 250)
    board(s)
    for v, x, y, turn in zip(HOME, (92, 212, 360, 500, 606), (78, 156, 92, 168, 84), (-8, 10, -6, 0, 12), strict=True):
        s.add(money(v, x, y, 1.15, turn))
    s.save('06', lang, t['home'])


both(draw, TEXT)
