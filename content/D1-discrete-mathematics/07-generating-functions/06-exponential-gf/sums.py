"""The numbers of D1 7.6: shirts with names on rods, in baskets and on hooks."""
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial

SIZE = 8
NAMES = 'ABCD'


def times(a, b):
    return [sum(a[k] * b[n - k] for k in range(n + 1)) for n in range(min(len(a), len(b)))]


def small(counts):
    """The cards of the line for things with names."""
    return [Fraction(c) / factorial(n) for n, c in enumerate(counts)]


def large(cards):
    """Back from the cards to the counts."""
    return [c * factorial(n) for n, c in enumerate(cards)]


def rods(n):
    """All ways to put n named shirts on two rods, where the order on a rod counts."""
    return [(p[:k], p[k:]) for k in range(n + 1) for p in permutations(NAMES[:n])]


def baskets(n, m, full=False):
    """All ways to throw n named shirts into m named baskets."""
    return [f for f in product(range(m), repeat=n) if not full or len(set(f)) == m]


def matches(p):
    """The shirts that hang on their own hook. p[i] is the shirt on the hook i."""
    return [i for i, shirt in enumerate(p) if i == shirt]


def orders(n, right=None):
    """All orders of n shirts on n hooks, or those with exactly this many shirts on their own hook."""
    return [p for p in permutations(range(n)) if right is None or len(matches(p)) == right]


E = small([1] * SIZE)
MINUS = small([(-1) ** n for n in range(SIZE)])
RODS = small([factorial(n) for n in range(SIZE)])
TOTALS = times(RODS, MINUS)
WRONG = [int(c) for c in large(TOTALS)]
NINE = [''.join(NAMES[i] for i in p) for p in orders(4, 0)]

if __name__ == '__main__':
    assert RODS == [1] * SIZE
    assert [len(set(rods(n))) for n in range(5)] == [1, 2, 6, 24, 120] == large(times(RODS, RODS))[:5]
    assert times([1, 1, 2], [1, 1, 2])[2] == 5
    assert large(times(E, E)) == [2 ** n for n in range(SIZE)]
    assert [len(baskets(n, 2)) for n in range(6)] == [2 ** n for n in range(6)]
    assert times(E, MINUS) == [1] + [0] * (SIZE - 1)
    e1 = [Fraction(0)] + E[1:]
    assert large(times(e1, e1))[4] == 14 == len(baskets(4, 2, True))
    assert large(times(times(e1, e1), e1))[4] == 36 == len(baskets(4, 3, True)) == 81 - 48 + 3
    assert large(times(e1, e1))[3] == 6
    assert WRONG[:7] == [1, 0, 1, 2, 9, 44, 265] == [len(orders(n, 0)) for n in range(7)]
    assert TOTALS[:5] == [1, 0, Fraction(1, 2), Fraction(1, 3), Fraction(3, 8)]
    for n in range(1, SIZE):
        assert WRONG[n] == n * WRONG[n - 1] + (-1) ** n
        assert factorial(n) == sum(comb(n, k) * WRONG[n - k] for k in range(n + 1))
    assert [len(orders(4, k)) for k in range(5)] == [9, 8, 6, 0, 1]
    assert [len(orders(3, k)) for k in range(4)] == [2, 3, 0, 1]
    d = 1
    for n in range(1, 11):
        d = n * d + (-1) ** n
    assert d == 1334961 and factorial(10) == 3628800 and round(d / factorial(10), 3) == .368
    assert [round(WRONG[n] / factorial(n), 3) for n in (4, 5, 6)] == [.375, .367, .368]
    print(NINE, 'ok')
