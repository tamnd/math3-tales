"""The numbers of P1 8.3: the card with three lines, its mean, a rough note, coins for a whole tree, three gates in the fog, and a message that is sent again."""
from fractions import Fraction as F
from random import Random

TREES = {'sand': (1, 1, 2, 2, 2, 2, 2, 2, 2, 4), 'clay': (4, 4, 5, 6, 6), 'loam': (5, 6, 7, 8, 9)}
SOILS = tuple(TREES)
ALL = [y for s in SOILS for y in TREES[s]]
SHARE = {s: F(len(TREES[s]), 20) for s in SOILS}
G = {s: F(sum(TREES[s]), len(TREES[s])) for s in SOILS}
COINS = {'sand': 6, 'clay': 4, 'loam': 2}
GATES = ((2, False), (3, True), (5, True))                          # minutes, and does the path come back to the shed


def level():
    """Twenty trees after the baskets of each soil have been shared out evenly."""
    return [G[s] for s in SOILS for _ in TREES[s]]


def walk(r):
    minutes = 0
    while True:
        m, back = r.choice(GATES)
        minutes += m
        if not back:
            return minutes


if __name__ == '__main__':
    assert G == {'sand': 2, 'clay': 5, 'loam': 7} and SHARE == {'sand': F(1, 2), 'clay': F(1, 4), 'loam': F(1, 4)}
    assert sum(ALL) == sum(level()) == 80
    assert sum(SHARE[s] * G[s] for s in SOILS) == 4
    # a rough note first: sand or not
    rest = (SHARE['clay'] * G['clay'] + SHARE['loam'] * G['loam']) / (SHARE['clay'] + SHARE['loam'])
    assert rest == 6 == F(sum(TREES['clay'] + TREES['loam']), 10) and F(1, 2) * 2 + F(1, 2) * rest == 4
    # coins for a whole tree
    whole = {s: COINS[s] * sum(TREES[s]) for s in SOILS}
    assert whole == {'sand': 120, 'clay': 100, 'loam': 70} and F(sum(whole.values()), 20) == F(29, 2)
    card = {s: COINS[s] * G[s] for s in SOILS}
    assert card == {'sand': 12, 'clay': 20, 'loam': 14} and [SHARE[s] * card[s] for s in SOILS] == [6, 5, F(7, 2)]
    price = sum(COINS[s] * SHARE[s] for s in SOILS)
    assert price == F(9, 2) and price * 4 == 18
    # three gates: m = (2 + (3 + m) + (5 + m)) / 3
    m = F(10)
    assert (2 + (3 + m) + (5 + m)) / 3 == m and F(2 + 3 + 5, 3) == F(10, 3) and round(10 / 3, 2) == 3.33
    # the mean is finite: a walk of k tries lasts at most 5k minutes, and three tries is the mean number
    tries = sum(k * F(1, 3) * F(2, 3) ** (k - 1) for k in range(1, 200))
    assert abs(float(tries) - 3) < 1e-9 and 5 * 3 == 15
    r = Random(8)
    times = [walk(r) for _ in range(10000)]
    assert round(sum(times) / 10000, 1) == 9.9
    # the gate to the hotel is locked: m = ((3 + m) + (5 + m)) / 2 = m + 4 has no answer
    assert (3 + 5) / 2 == 4
    # a message: 1 second if it arrives (4/5), otherwise 5 seconds of waiting and once more
    t = F(9, 4)
    assert F(4, 5) * 1 + F(1, 5) * (5 + t) == t
    # pears: the left row gives 3 each time, the right row 0 or 6
    assert F(0 + 6, 2) == 3 and (F(1, 2) * F(1, 2), F(1, 2) * F(1, 2)) == (F(1, 4), F(1, 4))
    # think about it
    a = F(1, 2) * 1 + F(1, 2) * 4
    assert a == F(5, 2)
    n = F(6)                                                       # throws of a die until the six: n = 1 + 5/6 n
    assert 1 + F(5, 6) * n == n
    print('8.3: all right')
