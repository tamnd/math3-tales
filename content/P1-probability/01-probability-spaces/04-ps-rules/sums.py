"""The numbers of P1 1.4: signs together, at least one six, and fifty lamps on a road."""
from fractions import Fraction as F
from itertools import product
from random import Random

PLACES = [F(30, 100), F(25, 100), F(20, 100), F(15, 100), F(10, 100)]  # invented, garden first
TOGETHER = [1 - sum(PLACES[:k]) for k in range(1, 6)]  # the first k signs are true together
LAMPS, OUT = 50, F(1, 1000)


def six(n):
    """The chance of at least one six in n throws of a good die, no throw knows the others."""
    return 1 - F(5, 6) ** n


def pearls(n):
    return F(n, 6)


APART = 1 - (1 - OUT) ** LAMPS

if __name__ == '__main__':
    assert sum(PLACES) == 1 and all(p < F(1, 2) for p in PLACES)
    assert TOGETHER == [F(7, 10), F(45, 100), F(1, 4), F(1, 10), 0]
    # with any five weights below a half and the sum 1: four signs together are below a half
    r = Random(4)
    for _ in range(5000):
        w = [r.random() for _ in range(5)]
        w = [x / sum(w) for x in w]
        if max(w) < .5:
            assert all(sum(w) - sum(w[:j] + w[j + 1:]) < .5 for j in range(5)) and min(1 - x for x in w) > .5
    # sixes: formula and count of all rows
    for n in range(1, 7):
        rows = list(product(range(1, 7), repeat=n))
        assert six(n) == F(sum(6 in row for row in rows), len(rows))
    assert six(2) == F(11, 36) and six(4) == F(671, 1296) and six(6) == F(31031, 46656)
    assert [round(float(six(n)), 3) for n in (1, 2, 4, 6, 7)] == [.167, .306, .518, .665, .721]
    assert [round(float(pearls(n)), 3) for n in (1, 2, 4, 6, 7)] == [.167, .333, .667, 1, 1.167]
    # lamps
    assert LAMPS * OUT == F(1, 20) and round(float(APART), 4) == .0488 and APART < LAMPS * OUT
    # the first dark lamp gives disjoint pieces
    assert sum(OUT * (1 - OUT) ** k for k in range(LAMPS)) == APART
    # three events: numbers 1 to 30 with 2, 3, 5
    a, b, c = ({n for n in range(1, 31) if n % d == 0} for d in (2, 3, 5))
    assert [len(x) for x in (a, b, c, a & b, a & c, b & c, a & b & c, a | b | c)] == [15, 10, 6, 5, 3, 2, 1, 22]
    assert 15 + 10 + 6 - 5 - 3 - 2 + 1 == 22
    # Pepys and Newton
    from math import comb
    def least(n, k):
        return 1 - sum(comb(n, j) * F(1, 6) ** j * F(5, 6) ** (n - j) for j in range(k))
    assert [round(float(least(6 * k, k)), 3) for k in (1, 2, 3)] == [.665, .619, .597]
    print('ok')
