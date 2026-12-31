"""The numbers of F1 6.7: bounds of banners, badges, multiples and fractions."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm

BANNERS = [12, 9, 15, 11]
BADGES = {0: '', 2: 'K', 5: 'L', 7: 'B', 6: 'KL', 10: 'KB', 4: 'LB', 12: 'KLB'}
SNAIL = [1 - F(1, 2 ** n) for n in range(1, 7)]
NEXT = {'doctor': 'K', 'smith': 'L', 'one': 'KLB', 'two': 'KLC', 'mayor': 'KLBC'}
ABOVE = [F(2), F(3, 2), F(142, 100), F(1415, 1000)]


def inside(a, b):
    return set(a) <= set(b)


def bounds(things, some, rule):
    return [u for u in things if all(rule(s, u) for s in some)]


def least(things, rule):
    return [a for a in things if all(rule(a, b) for b in things)]


def maximal(things, rule):
    return [a for a in things if not any(a != b and rule(a, b) for b in things)]


if __name__ == '__main__':
    size = lambda a, b: a <= b   # noqa: E731
    up = bounds(range(60), BANNERS, size)
    assert up == list(range(15, 60)) and least(up, size) == [15]
    seven = [b for p, b in BADGES.items() if p != 12]
    assert maximal(seven, inside) == ['KL', 'KB', 'LB'] and maximal(BADGES.values(), inside) == ['KLB']
    for a, b in combinations(BADGES.values(), 2):
        u = least(bounds(BADGES.values(), [a, b], inside), inside)
        assert len(u) == 1 and set(u[0]) == set(a) | set(b)
    assert bounds(BADGES.values(), 'KL', inside) == ['KL', 'KLB']
    both = bounds(NEXT.values(), 'KL', inside)
    assert both == ['KLB', 'KLC', 'KLBC'] and least(both, inside) == [] and least(both[:2], inside) == [] and maximal(both, inside) == ['KLBC']
    assert [n for n in range(1, 50) if n % 4 == 0 == n % 6] == [12, 24, 36, 48] and lcm(4, 6) == 12 and gcd(4, 6) == 2
    assert all((u + 1) / 2 == v and u < v < 1 for u, v in zip(SNAIL, SNAIL[1:], strict=False))
    print('snail', *SNAIL)
    assert all(u * u > 2 for u in ABOVE) and F(1414, 1000) ** 2 < 2
    print('squares', *(float(u * u) for u in ABOVE), float(F(1414, 1000) ** 2))
    print('ok')
