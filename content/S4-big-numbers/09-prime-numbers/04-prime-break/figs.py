"""The pictures of S4 9.4: a number card on a thread, its two sides on two cards under it, and so on down to the primes.

A tree is a number, or a pair (left, right) of trees. The number on each upper card is the product of the two cards under it, calculated here.
"""
# ruff: noqa: E501
import kit
from lighthouse import CREAM, DARK, GOLD, INK, WOOD, rectangle, room
from sheet import Sheet, both

RED = '#b0302a'
SIXTY, ALICE, OLIVER = 60, ((2, 3), (2, 5)), ((2, 2), (3, 5))


def value(tree):
    return tree if isinstance(tree, int) else value(tree[0]) * value(tree[1])


def leaves(tree):
    return [tree] if isinstance(tree, int) else leaves(tree[0]) + leaves(tree[1])


def prime(n):
    return n > 1 and all(n % k for k in range(2, n))


assert value(ALICE) == value(OLIVER) == SIXTY and all(prime(n) for n in leaves(ALICE) + leaves(OLIVER))
assert sorted(leaves(ALICE)) == sorted(leaves(OLIVER)) == [2, 2, 3, 5] and [value(t) for t in ALICE + OLIVER] == [6, 10, 4, 15]

TEXT = {
    'en': dict(blanket='Two threads hang from a beam, each with a card 60; under the left card hang a 6 and a 10; below them lies a blanket of six rows of ten patches', first='Two cards with 60 on threads: under the left one hang 6 and 10, under the right one 4 and 15',
               one='A card with 5; under it a 1 and a 5, under that 5 again a 1 and a 5, and so on, down to the floor', trees='Both trees of cards down to the last row: 2, 3, 2 and 5 on the left, 2, 2, 3 and 5 on the right, with a red knot under each of these cards',
               floor='Eight cards lie on the floor, the cat sits between them, and Alice and Oliver look at them', home='Two cards with 48; under the left one hang 6 and 8, under the right one 4 and 12, under these hang empty cards, and more empty cards lie on the table with a pencil', names=('Alice', 'Oliver')),
    'vi': dict(blanket='Hai sợi chỉ buông từ thanh xà, mỗi sợi treo một tấm bìa số 60; dưới tấm bên trái treo số 6 và số 10; bên dưới là tấm chăn sáu hàng, mỗi hàng mười ô vải', first='Hai tấm bìa số 60 treo trên dây: dưới tấm bên trái treo số 6 và số 10, dưới tấm bên phải treo số 4 và số 15',
               one='Tấm bìa số 5; bên dưới treo số 1 và số 5, dưới số 5 ấy lại treo số 1 và số 5, cứ thế xuống tận sàn', trees='Cả hai chùm bìa đến hàng cuối cùng: bên trái là 2, 3, 2 và 5, bên phải là 2, 2, 3 và 5, dưới mỗi tấm bìa ấy có một nút chỉ đỏ',
               floor='Tám tấm bìa nằm trên sàn, con mèo ngồi ở giữa, Alice và Oliver đứng nhìn', home='Hai tấm bìa số 48; dưới tấm bên trái treo số 6 và số 8, dưới tấm bên phải treo số 4 và số 12, dưới nữa là những tấm bìa trống, trên bàn còn một xấp bìa trống và một chiếc bút chì', names=('Alice', 'Oliver')),
}


def card(x, y, words, k=1.0, turn=0, colour=CREAM, knot=False):
    """A number card; (x, y) is the hole at its upper edge, where the thread is tied."""
    w, h = 62, 50
    g = f'<g transform="translate({x:.1f} {y:.1f}) rotate({turn}) scale({k})"><path d="M{-w / 2} 2 Q{-w / 2} -5 {-w / 2 + 7} -5 H{w / 2 - 7} Q{w / 2} -5 {w / 2} 2 V{h - 5} H{-w / 2} Z" fill="{colour}" stroke="{INK}" stroke-width="2.2"/><circle cx="0" cy="2.5" r="3" fill="{DARK}"/>'
    if knot:
        g += f'<path d="M0 {h - 5} v8 M-7 {h + 14} L0 {h + 4} L7 {h + 14}" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/><circle cx="0" cy="{h + 4}" r="5" fill="{RED}"/>'
    return g + (f'<text x="0" y="37" text-anchor="middle" font-size="32" font-weight="bold" fill="{INK}">{words}</text>' if words != '' else '') + '</g>'


def hang(s, x, y, tree, spread, k=1.0, drop=110, show=9, knots=False, blank=9, depth=0):
    """Draw a tree of cards from the hole (x, y) down. show: how many rows are drawn. From the row blank on, the cards are empty."""
    if not isinstance(tree, int) and show > 1:
        for d, t in zip((-1, 1), tree, strict=True):
            s.line(round(x, 1), y + 45 * k, round(x + d * spread, 1), y + drop, DARK, 2)
            hang(s, x + d * spread, y + drop, t, spread * .47, k, drop, show - 1, knots, blank, depth + 1)
    s.add(card(x, y, '' if depth >= blank else value(tree), k, knot=knots and isinstance(tree, int)))


def beam(s):
    s.rect(0, 0, s.w, 20, WOOD, DARK, 2)


def paper(s, colour='#f6e0e2'):
    s.rect(0, 0, s.w, s.h, colour)
    beam(s)


def draw(lang, t, num):
    # 1: two threads, the first two cards, and the blanket
    s = Sheet(700, 530)
    paper(s)
    for x0, show in ((180, 2), (520, 1)):
        s.line(x0, 20, x0, 58, DARK, 2)
        hang(s, x0, 58, ALICE, 84, 1.25, 114, show)
    rectangle(s, 150, 264, 10, 6, 40, 'cloth')
    s.save('01', lang, t['blanket'])

    # 2: the first cards
    s = Sheet(700, 300)
    paper(s)
    for x0, tree, name in ((180, ALICE, t['names'][0]), (520, OLIVER, t['names'][1])):
        s.line(x0, 20, x0, 62, DARK, 2)
        hang(s, x0, 62, tree, 84, 1.25, 120, 2)
        s.text(x0, 276, name, size=24, bold=True)
    s.save('02', lang, t['first'])

    # 3: one and five, and one and five
    s = Sheet(700, 470)
    room(s, None, floor=430, window=None, colour='#f6e0e2')
    x, y = 190, 44
    s.line(x, 0, x, y, DARK, 2)
    for i in range(5):
        if i < 4:
            s.line(x, y + 45, x - 62, y + 86, DARK, 2)
            s.line(x, y + 45, x + 84, y + 86, DARK, 2)
            s.add(card(x - 62, y + 86, 1, .95))
        s.add(card(x, y, 5, 1.05))
        x, y = x + 84, y + 86
    s.add(kit.person('oliver', 636, 452, 1.5, -1, -20))
    s.add(f'<rect x="596" y="434" width="22" height="26" rx="3" fill="{WOOD}" stroke="{INK}" stroke-width="2"/><rect x="592" y="430" width="30" height="6" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/><rect x="592" y="458" width="30" height="6" fill="{WOOD}" stroke="{INK}" stroke-width="1.6"/>')
    s.save('03', lang, t['one'])

    # 4: both trees to the end
    s = Sheet(700, 430)
    paper(s)
    for x0, tree, name in ((180, ALICE, t['names'][0]), (520, OLIVER, t['names'][1])):
        s.line(x0, 20, x0, 50, DARK, 2)
        hang(s, x0, 50, tree, 84, 1.1, 118, 3, knots=True)
        s.text(x0, 404, name, size=24, bold=True)
    s.save('04', lang, t['trees'])

    # 5: eight cards on the floor
    s = Sheet(700, 420)
    room(s, 600, floor=196, window=(350, 100))
    s.add(kit.person('alice', 70, 300, 1.45, 1, -10), kit.person('oliver', 632, 306, 1.45, -1, 10), kit.cat(350, 306, 1.5))
    at = [(146, 258, -16), (246, 230, 12), (448, 226, -8), (546, 262, 18), (176, 336, 10), (282, 332, -12), (430, 334, 9), (540, 342, -14)]
    numbers = [5, 2, 3, 2, 2, 3, 5, 2]
    assert sorted(numbers) == sorted(leaves(ALICE) + leaves(OLIVER))
    for (x, y, turn), n in zip(at, numbers, strict=True):
        s.add(card(x, y, n, 1.15, turn, knot=True))
    s.save('05', lang, t['floor'])

    # 6: the cards for home
    s = Sheet(700, 510)
    paper(s, '#eef3e6')
    left, right = ((2, 3), (2, 4)), ((2, 2), (3, 4))
    assert value(left) == value(right) == 48 and [value(u) for u in left + right] == [6, 8, 4, 12]
    for x0, tree in ((180, left), (520, right)):
        s.line(x0, 20, x0, 50, DARK, 2)
        hang(s, x0, 50, tree, 84, 1.15, 118, 3, blank=2)
    s.rect(0, 462, 700, 48, WOOD, DARK, 2)
    for i, turn in enumerate((-5, 4, -2, 6, -3)):  # more cards, because this row is not yet the last one
        s.add(card(330 + 5 * i, 430 - 5 * i, '', 1.15, turn))
    for colour, w in ((INK, 12), (GOLD, 8)):
        s.path('M420 486 L520 474', stroke=colour, width=w, opacity=0, extra='stroke-linecap="round"')
    s.poly([(419, 492), (406, 488), (418, 481)], fill=INK)
    s.save('06', lang, t['home'])


both(draw, TEXT)
