"""The pictures of S2 10.5: seventy shells, three things that each cost less, and the pairs that one can buy.

PRICES and MONEY hold the scene. Each heap of money in a picture is checked against its price and against the whole money.
"""
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import kit
from lane import RUST, guest, price, shell, strips
from sheet import Sheet, both
from shop import backdoor, ball, board, book, cap, counter, cup, money, pay, sock, spoon, spread, tagged

MONEY = [20, 20, 10, 5, 5, 2, 2, 2, 2, 1, 1]
PRICES = dict(ball=46, book=38, cap=29)
THING = dict(ball=ball, book=book, cap=cap)
ON_BALL, REST = [20, 20, 5, 1], [10, 5, 2, 2, 2, 2, 1]
ON_BOOK, ON_CAP, LEFT = [20, 10, 5, 2, 1], [20, 5, 2, 2], [2, 1]
PAIRS = (('ball', 'cap'), ('ball', 'book'), ('book', 'cap'))
HOME = dict(cup=24, sock=19, spoon=28)
PURSE = [20, 10, 5, 5, 2, 2, 2, 2, 1, 1]
PAID = dict(cup=[20, 2, 2], sock=[10, 5, 2, 2], spoon=[20, 5, 2, 1])                 # each price can be laid exactly, and so can each pair that one can buy

same = lambda *heaps: sum((Counter(h) for h in heaps), Counter()) == Counter(MONEY)                                     # noqa: E731
assert sum(MONEY) == 70 and all(p < 70 for p in PRICES.values()) and sum(PRICES.values()) == 113
assert sum(ON_BALL) == 46 and sum(REST) == 24 and same(ON_BALL, REST)
assert sum(ON_BOOK) == 38 and sum(ON_CAP) == 29 and sum(LEFT) == 3 and same(ON_BOOK, ON_CAP, LEFT)
assert [PRICES[a] + PRICES[b] for a, b in PAIRS] == [75, 84, 67]
assert sum(REST) + 20 == 44 >= PRICES['cap'] and sum(ON_BALL) - 20 == 26 < PRICES['ball']
assert 46 - 3 == 43 and 70 - 29 == 41
assert all(sum(PAID[k]) == n for k, n in HOME.items())
assert all(not Counter(h) - Counter(PURSE) for h in (*PAID.values(), PAID['cup'] + PAID['sock'], PAID['sock'] + PAID['spoon']))
assert sum(PURSE) == 50 and [24 + 19, 19 + 28, 24 + 28] == [43, 47, 52]

TEXT = {
    'en': dict(three='A ball for 46, a book for 38 and a cap for 29. In front of them lies money: 20, 20, 10, 5, 5, 2, 2, 2, 2, 1, 1', arms='Oliver wears the cap and holds the ball and the book. Edmund stands behind his counter, where the money lies, and holds out his hand',
               paid='At the left the ball with 20, 20, 5 and 1. At the right the book and the cap, and under them 10, 5, 2, 2, 2, 2 and 1', moved='The same money, but one note of 20 has moved from the ball to the cap. Its old place is empty',
               pairs='Three pairs of paper strips beside a line at 70: ball and cap, ball and book, book and cap', left='The book with 20, 10, 5, 2 and 1, the cap with 20, 5, 2 and 2, and beside them a 2 and a 1',
               home='A cup for 24, a sock for 19 and a spoon for 28, and the money 20, 10, 5, 5, 2, 2, 2, 2, 1, 1'),
    'vi': dict(three='Quả bóng giá 46, quyển sách giá 38, cái mũ giá 29. Phía trước là tiền: 20, 20, 10, 5, 5, 2, 2, 2, 2, 1, 1', arms='Oliver đội mũ, ôm quả bóng và quyển sách. Ông Edmund đứng sau quầy có bày tiền, chìa tay ra',
               paid='Bên trái là quả bóng với 20, 20, 5 và 1. Bên phải là quyển sách và cái mũ, bên dưới có 10, 5, 2, 2, 2, 2 và 1', moved='Vẫn số tiền ấy, nhưng một tờ 20 đã chuyển từ quả bóng sang cái mũ. Chỗ cũ để trống',
               pairs='Ba cặp băng giấy bên một vạch ở số 70: bóng và mũ, bóng và sách, sách và mũ', left='Quyển sách với 20, 10, 5, 2 và 1, cái mũ với 20, 5, 2 và 2, bên cạnh còn đồng 2 và đồng 1',
               home='Cái cốc giá 24, chiếc tất giá 19, cái thìa giá 28, và tiền: 20, 10, 5, 5, 2, 2, 2, 2, 1, 1'),
}


def halves(s, moved):
    """The ball with its money at the left, the book and the cap with the rest at the right."""
    board(s)
    s.line(318, 24, 318, s.h - 24, '#c9a464', 3, '2 11')
    tagged(s, ball, 150, 104, PRICES['ball'])
    if moved:
        tagged(s, cap, 510, 104, PRICES['cap'])
    else:
        tagged(s, book, 430, 104, PRICES['book'])
        tagged(s, cap, 600, 104, PRICES['cap'])
    s.add(money(20, 90, 210, .92))
    if moved:
        s.add('<rect x="172" y="178" width="121" height="64" rx="8" fill="#fdf6e3" fill-opacity=".6" stroke="#6b4a2b" stroke-width="2.2" stroke-dasharray="6 6"/>')
        s.add(money(20, 598, 210, .92))
    else:
        s.add(money(20, 232, 210, .92))
    s.add(money(5, 110, 288, .92), money(1, 190, 288, .92))
    pay(s, 346, 210, [10, 5, 2], .92, 14)
    pay(s, 346, 288, [2, 2, 2, 1], .92, 14)


def draw(lang, t, num):
    s = Sheet(700, 330)
    board(s)
    for (name, n), x in zip(PRICES.items(), (150, 350, 550), strict=True):
        tagged(s, THING[name], x, 112, n, 1.1, 1.0)
    spread(s, MONEY, 262, 32, 668, .72)
    s.save('01', lang, t['three'])

    s = Sheet(700, 440)
    backdoor(s, 290, 130)
    s.add(guest('edmund', 470, 330, 1.35, -1, 0))
    counter(s, 330, 246, 358, 96)
    pay(s, 356, 270, MONEY[:4], .6, 18)
    pay(s, 352, 314, MONEY[4:], .6, 20)
    s.add(kit.person('oliver', 232, 404, 1.35, 1, -14))
    s.add(cap(233, 262, .62), book(286, 346, .8), ball(204, 372, .74))
    s.save('02', lang, t['arms'])

    for name, key in (('03', 'paid'), ('04', 'moved')):
        s = Sheet(700, 340)
        halves(s, name == '04')
        s.save(name, lang, t[key])

    s = Sheet(700, 470)
    board(s)
    unit, x = 6.7, 76
    for i, pair in enumerate(PAIRS):
        y = 108 + 124 * i
        edges = strips(s, x, y, [PRICES[p] for p in pair], unit, h=48, colours=tuple(dict(ball=1, book=3, cap=2)[p] for p in pair), size=26)
        for p, a, b in zip(pair, edges, edges[1:], strict=False):
            s.add(THING[p]((a + b) / 2, y - 5, .62))
    at = x + 70 * unit
    s.line(at, 54, at, 440, RUST, 5)
    s.text(at - 10, 44, 70, size=30, bold=True)
    s.add(shell(at + 24, 34, .9))
    s.save('05', lang, t['pairs'])

    s = Sheet(700, 340)
    board(s)
    tagged(s, book, 130, 104, PRICES['book'])
    tagged(s, cap, 386, 104, PRICES['cap'])
    for where, heap in ((40, ON_BOOK), (296, ON_CAP)):
        pay(s, where, 210, heap[:2], .92, 14)
        pay(s, where, 288, heap[2:], .92, 14)
    s.line(276, 24, 276, 316, '#c9a464', 3, '2 11')
    s.line(528, 24, 528, 316, '#c9a464', 3, '2 11')
    s.add(money(2, 612, 120, 1.05), money(1, 612, 220, 1.05))
    s.save('06', lang, t['left'])

    s = Sheet(700, 360)
    board(s)
    for thing, x, n in ((cup, 130, HOME['cup']), (sock, 350, HOME['sock']), (spoon, 560, HOME['spoon'])):
        s.add(thing(x, 92, .95), price(x - 44, 188, n, .95))
    spread(s, PURSE, 286, 34, 666, .92)
    s.save('07', lang, t['home'])


both(draw, TEXT)
