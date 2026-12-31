"""The sums of D1 15.4: hats that are taken in the dark, counted by rows and by columns."""
from fractions import Fraction as F
from itertools import permutations, product
from math import e, factorial

NAMES = 'ABC'
ROWS = list(permutations(range(3)))                              # ROWS[r][k] is the owner of the hat that councillor k takes
MARKS = [[int(row[k] == k) for k in range(3)] for row in ROWS]   # 1 if councillor k has the own hat
OWN = [sum(m) for m in MARKS]
COLUMNS = [sum(m[k] for m in MARKS) for k in range(3)]
LIGHT = [F(1, 2)] + [F(1, 10)] * 5                               # the weights if a little light helps the right order


def by_rows(weights):
    return sum(w * n for w, n in zip(weights, OWN, strict=True))


def by_columns(weights):
    return [sum(w * m[k] for w, m in zip(weights, MARKS, strict=True)) for k in range(3)]


def own_hats(n):
    """How many orders of n hats have k hats on their own heads, for each k."""
    count = [0] * (n + 1)
    for row in permutations(range(n)):
        count[sum(i == x for i, x in enumerate(row))] += 1
    return count


def derangements(n):
    a, b = 1, 0
    for k in range(2, n + 1):
        a, b = b, (k - 1) * (a + b)
    return b


if __name__ == '__main__':
    assert ROWS[0] == (0, 1, 2) and OWN == [3, 1, 1, 0, 0, 1] and COLUMNS == [2, 2, 2] and sum(OWN) == 6
    dark = [F(1, 6)] * 6
    assert by_rows(dark) == 1 and by_columns(dark) == [F(1, 3)] * 3
    assert sum(LIGHT) == 1 and by_rows(LIGHT) == F(9, 5) == sum(by_columns(LIGHT)) and by_columns(LIGHT) == [F(6, 10)] * 3
    assert own_hats(3) == [2, 3, 0, 1]
    for n in range(1, 8):                                        # each number of hats up to 7, all orders
        count = own_hats(n)
        assert sum(k * c for k, c in enumerate(count)) == factorial(n) and count[0] == (derangements(n) if n > 1 else 0)
        assert n == 1 or count[n - 1] == 0
    assert factorial(10) == 3628800 and derangements(10) == 1334961 and round(1334961 / 3628800, 3) == .368 == round(1 / e, 3)
    # products
    assert F(sum(m[0] * m[1] for m in MARKS), 6) == F(1, 6) != F(1, 3) * F(1, 3) == F(1, 9)
    dice = list(product(range(1, 7), repeat=2))
    assert F(sum(range(1, 7)), 6) == F(7, 2) and F(sum(a + b for a, b in dice), 36) == 7
    assert F(sum(a * b for a, b in dice), 36) == F(49, 4) == F(7, 2) ** 2 and F(sum(a * a for a in range(1, 7)), 6) == F(91, 6)
    assert 5 * F(1, 10) == F(1, 2) and 40 * F(1, 2) == 20
    # Think about it: 23 guests, each comes with 0.9; the lamps: pays 6 for a six, costs 1
    assert 10 * F(9, 10) + 4 * F(1, 2) == 11
    assert F(1, 6) * 6 - 1 == 0 and 23 * F(9, 10) == F('20.7')
    print('ok')
