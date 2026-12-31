"""The numbers of P1 2.6: three hosts and three doors, three ways to hear of a boy, and a shoe print. Each chance is found twice."""
from fractions import Fraction as F
from itertools import product

MORNINGS, FAMILIES, ADULTS, RARE = 300, 400, 5001, F(1, 1000)


def host(kind, door):
    """The guest points at door 1 and the breakfast is behind `door`. The answer gives a weight to each door that the host opens (0: none)."""
    if kind == 'knows':
        return {1: {2: F(1, 2), 3: F(1, 2)}, 2: {3: F(1)}, 3: {2: F(1)}}[door]
    if kind == 'waiter':
        return {2: F(1, 2), 3: F(1, 2)}
    return {2: F(1, 2), 3: F(1, 2)} if door == 1 else {0: F(1)}


def mornings(kind, door, opened):
    return MORNINGS * F(1, 3) * host(kind, door).get(opened, F(0))


def change(kind, opened=3):
    """The chance that changing the door wins, if the host has opened an empty door."""
    left = {d: mornings(kind, d, opened) for d in (1, 2, 3) if d != opened}
    return left[5 - opened] / sum(left.values())


def boys(way):
    """The chance of two boys: (asked for at least one, asked for the older one, met one of the two)."""
    all_ = [(a + b, k) for a, b in product('BG', repeat=2) for k in (0, 1)]
    ok = {'one': lambda f, k: 'B' in f, 'older': lambda f, k: f[0] == 'B', 'met': lambda f, k: f[k] == 'B'}[way]
    left = [f for f, k in all_ if ok(f, k)]
    return F(left.count('BB'), len(left))


def guilty(adults, rare):
    n = adults - 1
    return F(1, adults) / (F(1, adults) + rare * F(n, adults))


if __name__ == '__main__':
    assert [mornings('knows', d, 3) for d in (1, 2, 3)] == [50, 100, 0] and [mornings('knows', d, 2) for d in (1, 2, 3)] == [50, 0, 100]
    assert [mornings('waiter', d, 3) for d in (1, 2, 3)] == [50, 50, 50] and [mornings('meek', d, 3) for d in (1, 2, 3)] == [50, 0, 0]
    assert [change(k) for k in ('knows', 'waiter', 'meek')] == [F(2, 3), F(1, 2), 0]
    # the short way: changing wins if and only if the first door was wrong
    assert sum(mornings('knows', d, o) for d in (2, 3) for o in (2, 3)) / MORNINGS == F(2, 3)
    assert [boys(w) for w in ('one', 'older', 'met')] == [F(1, 3), F(1, 2), F(1, 2)]
    # 400 families: 100 of each order. A boy opens in 100 + 50 + 50 of them
    assert F(100, 300) == boys('one') and F(100, 200) == boys('older') == F(100, 100 + 50 + 50)
    assert (ADULTS - 1) * RARE == 5 and guilty(ADULTS, RARE) == F(1, 6) == 1 / (1 + 5000 * RARE)
    # with a proof before it: ten people had the key, one of them did it
    assert guilty(10, RARE) == F(1000, 1009) and round(float(guilty(10, RARE)), 3) == .991 and 9 * RARE == F(9, 1000)
    # think about it: four doors, the host opens two empty ones; a shoe that one of 100 has
    assert F(3, 4) == 1 - F(1, 4) and guilty(5001, F(1, 100)) == F(1, 51)
