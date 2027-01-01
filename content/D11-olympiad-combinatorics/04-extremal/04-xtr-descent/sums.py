"""The numbers of D11 4.4: pairs of sails that leave no rest, their partners, and the stair down to 0."""
from fractions import Fraction as F
from math import isqrt

LARGEST = 120                                             # all pairs of sails up to this side are tried
PAIRS = [(1, 1), (8, 2), (27, 3), (30, 8), (64, 4), (112, 30)]


def packets(a, b):
    """The cloth of two square sails, divided by one hammock and its patch."""
    return F(a * a + b * b, 1) / (a * b + 1)


def partner(a, b):
    return packets(a, b) * b - a


def stair(a, b):
    """The numbers of the stair from the pair (a, b), down to the last one."""
    steps = [a, b]
    while steps[-1] > 0:
        steps.append(int(partner(steps[-2], steps[-1])))
    return steps


def square(k):
    return k == int(k) and isqrt(int(k)) ** 2 == k


if __name__ == '__main__':
    tried = [(a, b) for a in range(1, LARGEST + 1) for b in range(1, a + 1)]
    assert len(tried) == 7260 == 120 * 121 // 2
    whole = [(a, b) for a, b in tried if packets(a, b).denominator == 1]
    assert whole == PAIRS and [packets(*p) for p in whole] == [1, 4, 9, 4, 16, 4]
    assert 30 * 30 + 8 * 8 == 964 and 30 * 8 + 1 == 241 and 4 * 241 == 964
    # a further search, in which each result is a square and each stair ends at 0 with the root of the result before it
    found = [(a, b) for b in range(1, 200) for a in range(b, 1001) if (a * a + b * b) % (a * b + 1) == 0]
    for a, b in found:
        k, steps = packets(a, b), stair(a, b)
        assert square(k) and steps[-1] == 0 and steps[-2] ** 2 == k
        assert all(x > y for x, y in zip(steps[1:], steps[2:], strict=False)) and steps[0] >= steps[1]
        assert all(x * x + y * y == k * (x * y + 1) for x, y in zip(steps, steps[1:], strict=False))
    assert {(125, 5), (216, 6), (240, 27), (418, 112)} <= set(found)
    # Oliver's rule: a side and its cube
    assert all(packets(b ** 3, b) == b * b for b in range(1, 50))
    assert [p for p in PAIRS if p[0] != p[1] ** 3] == [(30, 8), (112, 30)]
    # with 4 and 8 kept, the whole numbers that fit beside 8 are 30 and 2
    assert [x for x in range(1000) if x * x + 64 == 4 * (8 * x + 1)] == [2, 30] == [x for x in range(33) if x * (32 - x) == 60]
    assert [stair(*p) for p in PAIRS] == [[1, 1, 0], [8, 2, 0], [27, 3, 0], [30, 8, 2, 0], [64, 4, 0], [112, 30, 8, 2, 0]]
    assert packets(8, 2) == F(68, 17) == 4 and 4 * 2 - 8 == 0 and 4 * 30 - 8 == 112 and 4 * 112 - 30 == 418
    # the three checks for any pair, also if the result is no whole number: product and sum of the partners
    for a, b in tried:
        k = packets(a, b)
        assert a * partner(a, b) == b * b - k and partner(a, b) < b
    # fractions
    a, b = F(13, 2), F(1, 2)
    assert a * a + b * b == F(85, 2) and a * b + 1 == F(17, 4) and packets(a, b) == 10 and not square(10)
    assert partner(a, b) == F(-3, 2) and partner(a, b) * b + 1 == F(1, 4) and F(9, 4) + F(1, 4) == 10 * F(1, 4)
    # question 1 and question 3
    assert stair(240, 27) == [240, 27, 3, 0] and packets(240, 27) == 9
    assert all(x * x != 2 * y * y for y in range(1, 2000) for x in (isqrt(2 * y * y), isqrt(2 * y * y) + 1))
    assert all((2 * y - x) ** 2 - 2 * (x - y) ** 2 == 2 * y * y - x * x for x in range(40) for y in range(40))
    # question 2: for 7 no pair at all, and for 1 only the pair (1, 1)
    assert not [p for p in found if packets(*p) == 7] and [p for p in found if packets(*p) == 1] == [(1, 1)]
