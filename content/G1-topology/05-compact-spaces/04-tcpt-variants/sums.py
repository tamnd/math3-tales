"""The numbers of G1 5.4: the halved string, the shoeboxes, the coins and the bites.

The theorems are tcpt-prop-compact-implies-limit-point, the comparison of the four conditions and tcpt-thm-metric-equivalence of the
handbook. The long shelf is the long ray; that it is countably and sequentially compact is cited there and is not checked here.
"""
from fractions import Fraction as F
from itertools import chain, combinations

HALVINGS = (0, 1, 3, 7, 10)
RUGS = [(F(-5), F(35)), (F(22), F(60)), (F(48), F(82)), (F(70), F(105))]  # on a string of 100 cm
REACH = 5  # each coin reaches 5 cm to each side
COINS = list(range(0, 100, 9))


def wild(n):
    """The place of bite number n of a worm without a plan, from 0 to 1. Each third bite falls between 0.55 and 0.75, where the glue is good."""
    x = F((n * n * 37 + 11 * n + n // 7) % 1009, 1008)
    return F(11, 20) + x / 5 if n % 3 == 0 else x


def halve(bites, times):
    """Halve the string, keep the half with more bites; return the pieces and one bite from each, each later than the one before."""
    lo, hi, pieces, chosen, last = F(0), F(1), [(F(0), F(1))], [], -1
    for _ in range(times):
        mid = (lo + hi) / 2
        left = [n for n, x in enumerate(bites) if lo <= x <= mid]
        right = [n for n, x in enumerate(bites) if mid <= x <= hi]
        (lo, hi), kept = ((lo, mid), left) if len(left) >= len(right) else ((mid, hi), right)
        last = next(n for n in kept if n > last)
        pieces.append((lo, hi))
        chosen.append(last)
    return pieces, chosen


def under(coin):
    """The numbers of the rugs under which the coin with this middle lies completely."""
    return [i for i, (a, b) in enumerate(RUGS, 1) if a <= max(coin - REACH, -5) and min(coin + REACH, 105) <= b]


if __name__ == '__main__':
    lengths = [F(100, 2 ** k) for k in HALVINGS]
    assert lengths[:3] == [100, 50, F(25, 2)] and 7.5 < 10 * lengths[3] < 8 and .9 < 10 * lengths[4] < 1  # the last two in millimetres
    assert 1000 / 2 ** 20 < .001
    bites = [wild(n) for n in range(20000)]
    pieces, chosen = halve(bites, 8)
    assert chosen == sorted(set(chosen)) and all(lo <= bites[n] <= hi for n, (lo, hi) in zip(chosen, pieces[1:], strict=True))
    # the shoeboxes, the first six of them: each open set over the right shoe of box 5 holds the left shoe of box 5
    boxes = [frozenset({(k, 'L'), (k, 'R')}) for k in range(1, 7)]
    opens = [frozenset(chain.from_iterable(c)) for k in range(7) for c in combinations(boxes, k)]
    assert len(opens) == 64 and all((5, 'L') in o for o in opens if (5, 'R') in o)
    assert all(frozenset(chain.from_iterable(boxes[:n])) != frozenset(chain.from_iterable(boxes)) for n in range(6))
    # the coins: each point of the string is under a coin, each coin is under one rug, and 21 middles is the most
    assert all(any(abs(F(x, 10) - c) < REACH for c in COINS) for x in range(1001)) and all(under(c) for c in COINS)
    assert all(under(F(x, 10)) for x in range(1001)) and 100 // REACH + 1 == 21
    # the bites of the first exercise: 1/n and 1 - 1/n in turn
    turn = [x for n in range(2, 2000) for x in (F(1, n), 1 - F(1, n))]
    assert turn[:6] == [F(1, 2), F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4)]
    assert all(x < F(1, 1000) for x in turn[2 * 1000::2]) and all(1 - x < F(1, 1000) for x in turn[2 * 1000 + 1::2])
    print('ok')
