"""D1 7, the workshop: school multiplication as a product of lines, the washed dice, slips drawn from a hat, and all answers of the puzzles."""
import random
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import comb, factorial


def times(a, b, n=None):
    """The product of two lines, up to peg n - 1."""
    n = n or len(a) + len(b) - 1
    return [sum(a[i] * b[k - i] for i in range(k + 1) if i < len(a) and k - i < len(b)) for k in range(n)]


def divide(c, a, n):
    """The line that gives c when it is multiplied by a, up to peg n - 1."""
    b = []
    for k in range(n):
        known = sum(a[i] * b[k - i] for i in range(1, k + 1) if i < len(a))
        b.append(Fraction((c[k] if k < len(c) else 0) - known) / a[0])
    return b


# The strips: 213 and 112 with the units on peg 0. PLACES has the pairs of cards for all five places of the strips.
UPPER, LOWER = [3, 1, 2], [2, 1, 1]
PLACES = [[(UPPER[i], LOWER[k - i]) for i in range(3) if 0 <= k - i < 3] for k in range(5)]
CARDS = times(UPPER, LOWER)

# The dice: Oliver's faces, and the ways of the sums 2 to 12 with two ordinary dice.
OLIVER = [1, 2, 2, 3, 3, 4]
ORDINARY = list(range(1, 7))


def ways(first, second):
    """How many of the 36 throws give each sum."""
    return Counter(a + b for a, b in product(first, second))


GOAL = [ways(ORDINARY, ORDINARY)[s] for s in range(2, 13)]
SECOND = [1, 3, 4, 5, 6, 8]


# The slips: how many orders have 0, 1, 2 and more slips at their own place, and one evening of the computer.
def matches(n):
    found = Counter(sum(k == v for k, v in enumerate(p)) for p in permutations(range(n)))
    return [found[k] for k in range(n + 1)]


FOUR = matches(4)


def evening(n, rounds, seed):
    rng, out = random.Random(seed), Counter()
    for _ in range(rounds):
        p = list(range(n))
        rng.shuffle(p)
        out[sum(k == v for k, v in enumerate(p))] += 1
    return [out[k] for k in range(n + 1)]


EVENING = evening(4, 40, 7)
SUIT = evening(13, 40, 7)


def expected(n, k):
    """In how many of 40 rounds the line expects k right slips among n."""
    d = [1]
    for m in range(1, n + 1):
        d.append(m * d[-1] + (-1)**m)
    return 40 * comb(n, k) * d[n - k] / factorial(n)


def payments(n, coins):
    """All payments of n pence as lists of coins, the largest first."""
    if n == 0:
        return [[]]
    return [[c, *rest] for c in sorted(coins, reverse=True) if c <= n for rest in payments(n - c, [d for d in coins if d <= c])]


def ropes(n):
    """All ways for n like shirts: each is a tuple of shirts, and a shirt is the tuple of what hangs in it."""
    if n == 0:
        return [()]
    return [(a, *b) for k in range(n) for a in ropes(k) for b in ropes(n - 1 - k)]


if __name__ == '__main__':
    # experiment 1
    assert CARDS == [6, 5, 8, 3, 2] and 213 * 112 == 23856 == sum(c * 10**k for k, c in enumerate(CARDS))
    assert times([4, 1], [7, 2]) == [28, 15, 2] and 14 * 27 == 378 == 28 + 150 + 200
    # the dice: divide peg by peg, and try all dice with faces 1 to 9
    faces = [0] + [OLIVER.count(k) for k in range(1, 5)]
    assert faces == [0, 1, 2, 2, 1] and GOAL == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
    line = divide(GOAL, faces[1:], 11)
    assert line == [1, 0, 1, 1, 1, 1, 0, 1, 0, 0, 0]
    assert [k + 1 for k, c in enumerate(line) if c] == SECOND
    good = [d for d in combinations_with_replacement(range(1, 10), 6) if [ways(OLIVER, d)[s] for s in range(2, 13)] == GOAL]
    assert good == [tuple(SECOND)]
    start = ways(OLIVER, ORDINARY)
    assert [start[s] for s in range(2, 13)] == [1, 3, 5, 6, 6, 6, 5, 3, 1, 0, 0]
    # slips
    assert FOUR == [9, 8, 6, 0, 1] and sum(k * v for k, v in enumerate(FOUR)) == 24
    for n in range(1, 8):
        assert sum(k * v for k, v in enumerate(matches(n))) == factorial(n)
    assert (EVENING, SUIT[:5], sum(SUIT[5:])) == ([12, 15, 10, 0, 3], [18, 8, 10, 2, 2], 0)
    assert sum(k * v for k, v in enumerate(EVENING)) == 47 and sum(k * v for k, v in enumerate(SUIT)) == 42
    assert [round(expected(4, k), 1) for k in range(5)] == [15.0, 13.3, 10.0, 0.0, 1.7]
    assert [round(expected(13, k), 1) for k in range(4)] == [14.7, 14.7, 7.4, 2.5]
    assert round(40 - sum(expected(13, k) for k in range(4)), 1) == 0.8
    assert SUIT[:5] == [18, 8, 10, 2, 2] and sum(k * n for k, n in enumerate(SUIT)) == 42 == 8 + 2 * 10 + 3 * 2 + 4 * 2
    # puzzle 1: 52 x 34 on the strips
    assert times([2, 5], [4, 3]) == [8, 26, 15] and 52 * 34 == 1768 == 8 + 260 + 1500
    # puzzle 2: ones and twos
    assert len(payments(10, [1, 2])) == 6 and sum(1 for t in range(51)) == 51
    assert divide([1], times([1, -1], [1, 0, -1]), 101)[100] == 51
    # puzzle 3: squares and their totals
    cube = times(times([1, -1], [1, -1]), [1, -1])
    squares = divide([0, 1, 1], cube, 12)
    assert squares == [k * k for k in range(12)] and squares[:5] == [0, 1, 4, 9, 16]
    assert [sum(squares[:k + 1]) for k in range(5)] == [0, 1, 5, 14, 30]
    # puzzle 4: a rule and its card
    rule = [0, 1]
    while len(rule) < 12:
        rule.append(4 * rule[-1] - 3 * rule[-2])
    assert rule == [(3**k - 1) // 2 for k in range(12)] and rule[:5] == [0, 1, 4, 13, 40]
    assert divide([0, 1], times([1, -1], [1, -3]), 12) == rule
    # puzzle 5: ropes by the number of shirts directly on the rope
    on = Counter(len(r) for r in ropes(4))
    assert [on[k] for k in range(1, 5)] == [5, 5, 3, 1] and len(ropes(4)) == 14
    cat = [len(ropes(k)) for k in range(6)]
    assert times(cat, cat, 3)[2] == 5 and times(times(cat, cat, 3), cat, 2)[1] == 3
    # puzzle 6: Glaisher with three
    for n in range(1, 16):
        left = [p for p in payments(n, range(1, n + 1)) if all(c % 3 for c in p)]
        right = [p for p in payments(n, range(1, n + 1)) if max(Counter(p).values()) < 3]
        assert len(left) == len(right)
        if n == 6:
            assert len(left) == 7
    # puzzle 7: an even number of shirts in the red basket
    for n in range(8):
        assert sum(1 for w in product('rbw', repeat=n) if w.count('r') % 2 == 0) == (3**n + 1) // 2
    assert (3**4 + 1) // 2 == 41
    # puzzle 8: x/(1-x)^2 at 1/10
    assert Fraction(1, 10) / Fraction(9, 10)**2 == Fraction(10, 81) and str(10**20 // 81)[:16] == '1234567901234567'
    assert abs(sum(k / 10**k for k in range(1, 40)) - 10 / 81) < 1e-15
    # puzzle 9: dice with four faces
    assert ways([1, 2, 2, 3], [1, 3, 3, 5]) == ways(range(1, 5), range(1, 5))
    only = [d for d in combinations_with_replacement(range(1, 9), 4) if ways([1, 2, 2, 3], d) == ways(range(1, 5), range(1, 5))]
    assert only == [(1, 3, 3, 5)] and divide([1, 2, 3, 4, 3, 2, 1], [1, 2, 1], 7) == [1, 0, 2, 0, 1, 0, 0]
    print('ok')
