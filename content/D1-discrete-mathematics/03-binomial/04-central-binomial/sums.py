"""The numbers of tale 3.4."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, isclose, pi, prod, sqrt
from random import Random

STEP = [comb(10, k) for k in range(11)]
TOSSES = (2, 4, 10, 20, 100)


def share(n):
    """The chance of exactly half heads in n tosses, n even."""
    return Fraction(comb(n, n // 2), 2 ** n)


SHARES = {n: share(n) for n in TOSSES}
MANY = {n: (float(share(n)), sum(comb(n, k) for k in range(2 * n // 5, 3 * n // 5 + 1)) / 2 ** n) for n in (10, 100, 1000)}
_coin = Random(8)
THROWS = [sum(_coin.randint(0, 1) for _ in range(10)) for _ in range(20)]
TALLY = Counter(THROWS)

if __name__ == '__main__':
    assert STEP == [1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1] and sum(STEP) == 1024
    assert Counter(sum(t) for t in product((0, 1), repeat=10)) == dict(enumerate(STEP))
    assert [Fraction(STEP[k + 1], STEP[k]) for k in range(6)] == [Fraction(10 - k, k + 1) for k in range(6)]
    assert [Fraction(x) for x in ('10', '9/2', '8/3', '7/4', '6/5', '5/6')] == [Fraction(STEP[k + 1], STEP[k]) for k in range(6)]
    fours, fives = [set(c) for c in combinations(range(10), 4)], [set(c) for c in combinations(range(10), 5)]
    assert sum(a < b for a in fours for b in fives) == 210 * 6 == 1260 == 252 * 5
    assert comb(9, 4) == comb(9, 5) == 126 and comb(7, 3) == comb(7, 4) == 35
    assert [round(float(p), 3) for p in SHARES.values()] == [.5, .375, .246, .176, .080]
    assert round(float(SHARES[100]), 4) == .0796 < 1 / 12
    assert share(6) == share(4) * Fraction(5, 6) == Fraction(20, 64) and 20 == 6 * 6 * 5 // 9
    for n in range(2, 201, 2):
        assert share(n) == prod(Fraction(j - 1, j) for j in range(2, n + 1, 2))
        assert Fraction(1, 2 * n) <= share(n) ** 2 < Fraction(1, n + 1)
    p, q = [Fraction(j - 1, j) for j in range(2, 11, 2)], [Fraction(j, j + 1) for j in range(2, 11, 2)]
    assert all(a < b for a, b in zip(p, q, strict=True)) and prod(p) * prod(q) == Fraction(1, 11) and prod(p) == Fraction(252, 1024)
    assert .0994 < sqrt(1 / 101) < .0996 and .0707 < sqrt(1 / 200) < .0708
    hundred = [comb(100, k) / 2 ** 100 for k in range(101)]
    assert round(hundred[49], 4) == .0780 and round(sum(hundred[45:56]), 3) == .729 and max(hundred) == hundred[50]
    assert isclose(1 / sqrt(pi * 50), .0798, abs_tol=5e-5)
    assert comb(20, 10) == 184756 == 4 * 11 * 13 * 17 * 19 and 11 * 13 * 17 * 19 == 46189
    assert 1024 / 11 < 94 and comb(12, 6) == 924 and 924 / 4096 < .23
    assert dict(TALLY) == {2: 2, 3: 2, 4: 3, 5: 5, 6: 4, 7: 3, 8: 1}
    assert [tuple(round(v, 3) for v in pair) for pair in MANY.values()] == [(.246, .656), (.08, .965), (.025, 1.0)] and .999 < MANY[1000][1] < 1
    assert share(2) == Fraction(1, 2) and Fraction(30, 36) == Fraction(5, 6)
    print('ok', THROWS, dict(sorted(TALLY.items())), float(share(1000)))
