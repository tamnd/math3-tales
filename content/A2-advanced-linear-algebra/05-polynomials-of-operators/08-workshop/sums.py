"""The numbers of the workshop of A2 Chapter 5: bowls, five machines, Number Eight and seven puzzles."""
from fractions import Fraction
from itertools import product

SHARE = [[Fraction(1, 2)] * 2] * 2
QUARTER = [[Fraction(3, 4), Fraction(1, 4)], [Fraction(1, 4), Fraction(3, 4)]]
MACHINES = [[[1, 0, 1], [0, 1, 0], [0, 0, 2]], [[1, 1, 0], [0, 1, 0], [0, 0, 2]], [[1, 1, 1], [0, 1, 0], [0, 0, 1]],
            [[1, 1, 0], [0, 2, 1], [0, 0, 3]], [[2, 1, 0], [1, 2, 0], [0, 0, 3]]]
FEWEST = [(1, 2), (1, 1, 2), (1, 1), (1, 2, 3), (1, 3)]
CASE = MACHINES[1]


def go(a, v, beats=1):
    for _ in range(beats):
        v = tuple(sum(p * q for p, q in zip(row, v, strict=True)) for row in a)
    return v


def mul(a, b):
    return [list(r) for r in zip(*(go(a, c) for c in zip(*b, strict=True)), strict=True)]


def less(a, c):
    return [[u - c * (i == j) for j, u in enumerate(row)] for i, row in enumerate(a)]


def fed(a, roots):
    out = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for c in roots:
        out = mul(out, less(a, c))
    return out


def silent(rows):
    return not any(any(row) for row in rows)


def eight(d):
    """One beat of Number Eight."""
    return (d[1], d[2], 0, 0, -d[5], d[4], -d[7], d[6] - d[7])


def back(d):
    """After how many beats the push is there again, or 0 if it does not come back."""
    now = d
    for n in range(1, 30):
        now = eight(now)
        if now == d:
            return n
    return 0


def times(p, q, clock=0):
    """The product of two recipes, from the constant term up."""
    out = [0] * (len(p) + len(q) - 1)
    for i, u in enumerate(p):
        for j, v in enumerate(q):
            out[i + j] += u * v
    return [u % clock for u in out] if clock else out


if __name__ == '__main__':
    # the bowls
    assert go(SHARE, (10, 4)) == (7, 7) == go(SHARE, (10, 4), 2) and mul(SHARE, SHARE) == SHARE
    assert [go(QUARTER, (32, 0), n) for n in range(4)] == [(32, 0), (24, 8), (20, 12), (18, 14)]
    b = -Fraction(12, 8)
    c = -(20 + 24 * b) / 32
    assert (b, c) == (-Fraction(3, 2), Fraction(1, 2)) and times([-1, 1], [-Fraction(1, 2), 1]) == [c, b, 1]
    assert 18 == -b * 20 - c * 24 and 14 == -b * 12 - c * 8 and silent(fed(QUARTER, [1, Fraction(1, 2)]))
    assert go(QUARTER, (1, 1)) == (1, 1) and go(QUARTER, (1, -1)) == (Fraction(1, 2), -Fraction(1, 2))
    # the five machines: the fewest factors, found by trying all
    for a, best in zip(MACHINES, FEWEST, strict=True):
        tries = [sorted(r) for n in range(1, 4) for r in product((1, 2, 3), repeat=n) if silent(fed(a, r))]
        assert min(map(len, tries)) == len(best) and sorted(best) in tries
        assert all(r == sorted(best) for r in tries if len(r) == len(best))
    assert fed(CASE, [1, 2]) == [[0, -1, 0], [0, 0, 0], [0, 0, 0]]
    # Number Eight: when a push comes back
    found = {back(d) for d in product((0, 1), repeat=8)} | {back((0, 0, 0, 0) + d) for d in product(range(-2, 3), repeat=4)}
    assert found == {0, 1, 3, 4, 12}
    assert back((0,) * 4 + (1, 0, 0, 0)) == 4 and back((0,) * 6 + (1, 0)) == 3 and back((0,) * 4 + (1, 0, 1, 0)) == 12
    assert eight((1,) * 8) == (1, 1, 0, 0, -1, 1, -1, 0)
    # the puzzles
    assert times([1, 1, 1], [1, 0, 1]) == [1, 1, 2, 1, 1] and times([1, 1, 1], [-1, 1]) == [-1, 0, 0, 1]
    assert times([1, 1, 1], [1, 1, 1]) == [1, 2, 3, 2, 1] and times([1, 1, 1], [1, 1, 1], 2) == [1, 0, 1, 0, 1]
    assert [(x ** 4 + x ** 2 + 1) % 2 for x in (0, 1)] == [1, 1]
    m = [[0, 1], [-2, 3]]
    ten = [[int(i == j) for j in range(2)] for i in range(2)]
    for _ in range(10):
        ten = mul(ten, m)
    assert ten == [[-1022, 1023], [-2046, 2047]] and silent(fed(m, [1, 2]))
    one = [[1, 1, 0], [0, -1, 1], [0, 0, 2]]
    assert silent(fed(one, [1, -1, 2])) and not any(silent(fed(one, r)) for r in ([1, -1], [1, 2], [-1, 2]))
    assert silent(fed(mul(one, one), [1, 4])) and not silent(fed(mul(one, one), [1])) and not silent(fed(mul(one, one), [4]))
    two = [[0, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -2, 3]]
    assert silent(fed(two, [1, -1, 2])) and not any(silent(fed(two, r)) for r in ([1, -1], [1, 2], [-1, 2]))
    cut = [[5, 4], [-1, 1]]
    n = less(cut, 3)
    assert n == [[2, 4], [-1, -2]] and silent(mul(n, n)) and mul(mul(cut, cut), cut) == [[81, 108], [-27, -27]]
    assert [[p + q for p, q in zip(u, v, strict=True)] for u, v in zip([[1, 1], [0, 2]], [[1, 0], [0, 0]], strict=True)] == [[2, 1], [0, 2]]
    assert silent(fed([[1, 1], [0, 2]], [1, 2])) and silent(fed([[1, 0], [0, 0]], [0, 1])) and not silent(fed([[2, 1], [0, 2]], [2]))
    print('ok')
