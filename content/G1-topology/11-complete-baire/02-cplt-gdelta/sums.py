"""The numbers of G1 11.2: lists of doors, the bill of the porters, and Oliver's castle for fractions.

The two theorems (a list of doors gives a complete ruler, a complete ruler gives a list of doors) are @thm in handbook G1 11.2.
A program cannot check them for all walks, so it checks the numbers of the tale and the inequalities that the proofs use.
"""
from fractions import Fraction as F
from itertools import count, islice, pairwise
from math import ceil, gcd, log2, pi, sqrt


def fractions():
    """The list of the fractions from 0 to 1: 0, 1, 1/2, 1/3, 2/3, 1/4, 3/4, 1/5 and so on."""
    yield F(0)
    yield F(1)
    for q in count(2):
        yield from (F(p, q) for p in range(1, q) if gcd(p, q) == 1)


LIST = list(islice(fractions(), 400))
HALF = LIST.index(F(1, 2)) + 1  # the number of the door that keeps 1/2 out


def toll(x, q):
    """The toll that the porter of the fraction q takes from a guest at the place x."""
    return 1 / abs(x - q)


def share(n, x, y):
    """The part of the bill for door n on the way from x to y."""
    return min(abs(toll(x, LIST[n - 1]) - toll(y, LIST[n - 1])), 1) / 2**n


def bill(x, y, doors=60):
    """The distance with the new ruler. The doors after number 60 together cost less than 1/2**60."""
    return abs(x - y) + sum(share(n, x, y) for n in range(1, doors + 1))


TO_HALF = [.5 + sqrt(2) / 2**k for k in range(2, 8)]  # irrational places that come near to the missing 1/2
TO_ROOT = [sqrt(.5) * (1 + 1 / 2**k) for k in range(2, 8)]  # irrational places that come near to an irrational place

ROOT, GOLD, THIRD, PIECE = sqrt(.5), (sqrt(5) - 1) / 2, sqrt(1 / 3), pi - 3


def radius(n, k):
    """Half the width of the interval round fraction number k in door n of Oliver's castle."""
    return F(1, n * 2**(k - 1))


def turned_away(x):
    """The first door of Oliver's castle that does not let x in. Only the first 400 fractions are tried here: see the check below."""
    limit = max(1 / (2.0**k * abs(x - float(q))) for k, q in enumerate(LIST))
    return ceil(limit)


AWAY = {'root': turned_away(ROOT), 'gold': turned_away(GOLD), 'third': turned_away(THIRD), 'piece': turned_away(PIECE)}


if __name__ == '__main__':
    assert [str(q) for q in LIST[:12]] == ['0', '1', '1/2', '1/3', '2/3', '1/4', '3/4', '1/5', '2/5', '3/5', '4/5', '1/6']
    assert HALF == 3
    assert [round(x, 3) for x in TO_HALF] == [.854, .677, .588, .544, .522, .511]
    assert [round(abs(a - b), 3) for a, b in pairwise(TO_HALF)] == [.177, .088, .044, .022, .011]
    assert [round(bill(a, b), 3) for a, b in pairwise(TO_HALF)] == [.822, .607, .399, .289, .212]
    for k in range(2, 40):  # the toll at the door against 1/2 doubles with each step, so the porter takes his full part 1/8
        a, b = .5 + sqrt(2) / 2**k, .5 + sqrt(2) / 2**(k + 1)
        assert abs(toll(b, .5) / toll(a, .5) - 2) < 1e-3
        assert share(HALF, a, b) == 1 / 8
    assert [round(x, 3) for x in TO_ROOT] == [.884, .795, .751, .729, .718, .713]
    assert [round(abs(a - b), 3) for a, b in pairwise(TO_ROOT)] == [.088, .044, .022, .011, .006]
    assert [round(bill(a, b), 3) for a, b in pairwise(TO_ROOT)] == [.567, .431, .223, .131, .086]
    assert bill(ROOT * (1 + 2.0**-20), ROOT) < .0002  # this bill goes to 0

    # the first step by hand: the porters of 0, 1 and 1/2
    a, b = TO_HALF[:2]
    assert [round(toll(x, 0), 2) for x in (a, b)] == [1.17, 1.48] and [round(share(n, a, b), 2) for n in (1, 2, 3)] == [.15, .25, .12]
    assert [round(abs(toll(a, q) - toll(b, q)), 1) for q in (0, 1, .5)] == [.3, 3.7, 2.8]
    assert .70 < a - b + sum(share(n, a, b) for n in (1, 2, 3)) < .71

    # the climbing ruler of tale 11.1 as a ruler that builds doors
    f = lambda x: 1 / (x * (1 - x))
    places = [.45 + k / 1000 for k in range(1, 100)]
    assert all(abs(x - y) + abs(f(x) - f(y)) < .15 for x in places for y in places)

    # Figure 1: the guest at 0.62 comes through door 8 and not through door 9
    assert F(1, 9) < F(62, 100) - F(1, 2) < F(1, 8)

    # the open part to the right of 0, question 1
    one_door = lambda x, y: abs(x - y) + abs(1 / x - 1 / y)
    assert one_door(F(1, 2), F(1, 4)) == one_door(F(2), F(4)) == F(9, 4)

    # doors round 1/2: whoever is not 1/2 is sent away by some door
    for q in LIST[:200]:
        assert q == F(1, 2) or any(abs(q - F(1, 2)) >= F(1, n) for n in range(1, 500))

    # Oliver's castle: the intervals of door n have together at most the length 4/n
    for n in (1, 2, 8, 400):
        assert sum(2 * radius(n, k) for k in range(1, 60)) < F(4, n)
        assert F(4, n) - sum(2 * radius(n, k) for k in range(1, 60)) < F(1, 10**15)
    assert F(4, 400) == F(1, 100)
    assert AWAY == {'root': 2, 'gold': 3, 'third': 4, 'piece': 8}
    # Fractions after number 400 cannot let these guests in. Fraction number k has a denominator of at most k, and its interval is
    # 2/(n 2^k) to each side. A root of this kind keeps the distance 1/(10 k^2) from it, and pi keeps 1/k^42 (theorem of Mahler).
    assert all(2 / 2.0**k < 1 / (10 * k**2) and 42 * log2(k) < k - 1 for k in range(400, 1000))
    assert [round(x, 4) for x in (ROOT, GOLD, THIRD, PIECE)] == [.7071, .6180, .5774, .1416]
    print('ok')
