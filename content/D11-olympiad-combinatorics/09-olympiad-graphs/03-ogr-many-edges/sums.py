"""The numbers of tale 9.3: six posts, ropes and triangles."""
from fractions import Fraction
from itertools import combinations
from math import ceil, comb

PAIRS = list(combinations(range(1, 7), 2))
STAR = [(1, k) for k in range(2, 7)]
SEVEN = [(1, 2), (2, 3), (3, 4), (4, 5), (1, 5), (1, 6), (4, 6)]  # a loop of five; post 6 has the same neighbours as post 5
NINE = [(a, b) for a in (1, 2, 3) for b in (4, 5, 6)]
TENTH = (1, 2)
PRISM = [(1, 2), (2, 3), (1, 3), (4, 5), (5, 6), (4, 6), (1, 4), (2, 5), (3, 6)]
FIRST = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5), (5, 6), (1, 6)]  # the first picture, with the triangle 1, 2, 3


def near(net, v):
    return {a + b - v for a, b in net if v in (a, b)}


def triangles(net):
    e = set(net)
    posts = sorted({p for r in net for p in r})
    return [t for t in combinations(posts, 3) if all(p in e for p in combinations(t, 2))]


def full(net):
    e = set(net)
    return not triangles(net) and all(triangles(sorted(e | {p})) for p in PAIRS if p not in e)


def most(n):
    """(n - 1) + (n - 3) + ... , the ropes at two posts that go away at a time."""
    return sum(range(n - 1, 0, -2))


def table(net):
    """Each rope: the two numbers of neighbours, what is beyond six, and the neighbours in common."""
    return {(a, b): (len(near(net, a)), len(near(net, b)), len(near(net, a)) + len(near(net, b)) - 6, len(near(net, a) & near(net, b))) for a, b in net}


if __name__ == '__main__':
    assert full(STAR) and len(STAR) == 5 and full(SEVEN) and len(SEVEN) == 7 and near(SEVEN, 5) == near(SEVEN, 6) == {1, 4}
    assert full(NINE) and len(NINE) == 9 and not triangles(NINE)
    assert triangles(FIRST) == [(1, 2, 3)]
    assert [most(n) for n in range(2, 9)] == [1, 2, 4, 6, 9, 12, 16] and all(most(n) == n * n // 4 for n in range(2, 50))
    for n in range(3, 60):
        steps = list(range(n - 1, 0, -2))
        assert sum(steps) == (n * n if n % 2 == 0 else n * n - 1) // 4 and len(steps) == n // 2 and steps[-1] == 1 + n % 2
    ten = NINE + [TENTH]
    assert triangles(ten) == [(1, 2, 4), (1, 2, 5), (1, 2, 6)]
    t = table(ten)
    assert t[(1, 2)] == (4, 4, 2, 3)
    assert all(t[(a, b)] == (4, 3, 1, 1) for a in (1, 2) for b in (4, 5, 6)) and all(t[(3, b)] == (3, 3, 0, 0) for b in (4, 5, 6))
    assert sum(r[2] for r in t.values()) == 2 + 6 == 8 and sum(r[3] for r in t.values()) == 9 == 3 * 3
    assert 4 * 4 * 2 + 3 * 3 * 4 == 68 and 68 - 10 * 6 == 8
    # all nets with six posts
    sizes, least = set(), {9: 99, 10: 99}
    for m in range(16):
        for net in combinations(PAIRS, m):
            d = [len(near(net, v)) for v in range(1, 7)]
            assert sum(len(near(net, a)) + len(near(net, b)) for a, b in net) == sum(x * x for x in d)
            k = len(triangles(net))
            if m >= 10:
                assert k > 0 and 3 * k >= sum(x * x for x in d) - 6 * m
            if m == 10:
                assert sum(x * x for x in d) >= 68
            if m in least:
                least[m] = min(least[m], k)
            if k == 0 and m >= 5 and full(net):
                sizes.add(m)
            assert 3 * k * 6 >= m * (4 * m - 36)
    assert sizes == {5, 7, 8, 9} and least == {9: 0, 10: 3}
    assert len(triangles(PRISM)) == 2 and all(len(near(PRISM, v)) == 3 for v in range(1, 7)) and len(PRISM) == 9
    assert 6 * 9 - 9 * 6 == 0
    assert ceil(Fraction(10 * (40 - 36), 18)) == 3 and ceil(Fraction(26 * (104 - 100), 30)) == 4 and most(10) == 25 and comb(6, 2) == 15
