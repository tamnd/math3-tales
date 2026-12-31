"""The numbers of D1 7.1: bundles of shirts and towels, the product of two lines, and two dice."""
from itertools import product
from math import comb

SHIRTS = [0, 2, 1, 3]        # the card on peg n: how many bundles of n shirts
TOWELS = [0, 1, 2, 0, 1]     # the card on peg n: how many bundles of n towels
DIE = [0, 1, 1, 1, 1, 1, 1]


def times(a, b, size=None):
    """The product of two lines: c_n is the sum of a_k b_(n-k)."""
    size = size or len(a) + len(b) - 1
    a, b = a + [0] * size, b + [0] * size
    return [sum(a[k] * b[n - k] for k in range(n + 1)) for n in range(size)]


def bundles(line):
    """The bundles one by one, each with its size and its own ribbon."""
    return [(n, ribbon) for n, card in enumerate(line) for ribbon in range(card)]


PARCELS = [(a, b) for a in bundles(SHIRTS) for b in bundles(TOWELS)]
PRODUCT = times(SHIRTS, TOWELS)
COLOURS = [n + 1 for n in range(8)]                       # bundles of n shirts, each white or blue
ONES = [1] * 8
THREE = times(COLOURS, ONES, 8)
DICE = times(DIE, DIE)


if __name__ == '__main__':
    assert len(bundles(SHIRTS)) == 6 and len(bundles(TOWELS)) == 4 and len(PARCELS) == 24
    assert PRODUCT == [0, 0, 2, 5, 5, 8, 1, 3] and sum(PRODUCT) == 24
    for n, card in enumerate(PRODUCT):
        assert card == sum(a[0] + b[0] == n for a, b in PARCELS)
    assert [SHIRTS[k] * TOWELS[k] for k in range(4)] == [0, 2, 2, 0]    # Oliver's way
    for n in range(8):
        assert COLOURS[n] == len({(w, n - w) for w in range(n + 1)})
        assert THREE[n] == sum(w + b + t == n for w, b, t in product(range(n + 1), repeat=3)) == comb(n + 2, 2)
    assert THREE[:5] == [1, 3, 6, 10, 15]
    assert times([1, 1], [1, 1]) == [1, 2, 1] and times([1, 2, 1], [1, 2, 1]) == [1, 4, 6, 4, 1]
    assert times([0, 0, 1], SHIRTS) == [0, 0] + SHIRTS and times([1], SHIRTS) == SHIRTS
    assert times(SHIRTS, TOWELS) == times(TOWELS, SHIRTS)
    assert times(times(SHIRTS, TOWELS), DIE) == times(SHIRTS, times(TOWELS, DIE))
    assert DICE[2:] == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1] and sum(DICE) == 36
    for n in range(2, 13):
        assert DICE[n] == sum(i + j == n for i, j in product(range(1, 7), repeat=2))
    # Think about it: a bundle of 1 shirt more, and three dice
    assert times([0, 3, 1, 3], TOWELS)[5] == 9
    assert times(DICE, DIE)[4] == 3 == sum(sum(d) == 4 for d in product(range(1, 7), repeat=3))
    print('ok')
