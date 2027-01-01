"""The numbers of A2 6.5: the plate behind the curtain, the count of the falls, and the zeros of Number Eight."""
import sys
from itertools import product
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from stairs import at, beside, block, columns, left, less, mul, named, parts, power, rank, ranks

HIDDEN = ((0, -1, 0, 0), (-1, 0, 1, 0), (0, -1, 0, 0), (-1, -2, 1, 0))
CALLS = [4, 2, 1, 0]
EIGHT = beside(block(3), block(1), ((0, -1), (1, 0)), ((0, -1), (1, -1)))
EIGHT_CALLS = [8, 6, 5, 4, 4]
TWINS = (((1, 1, 0), (0, 1, 0), (0, 0, 1)), ((1, 0, 1), (0, 1, 0), (0, 0, 1)))
SEVEN = beside(block(3, 1), block(1, 1), block(1, 1), block(2, -3))


def falls(r):
    return [a - b for a, b in zip(r, r[1:], strict=False)]


def exactly(r):
    """How many stairs have exactly 1, 2, ... steps, by the formula with three neighbours."""
    r = [*r, r[-1]]
    return [r[k - 1] - 2 * r[k] + r[k + 1] for k in range(1, len(r) - 1)]


if __name__ == '__main__':
    for a, b, c, d in product(range(-2, 3), repeat=4):
        v = (a, b, c, d)
        assert at(HIDDEN, v) == (-b, c - a, -b, c - a - 2 * b)
        p, q = -b, c - a
        assert at(HIDDEN, v) == (p, q, p, q + 2 * p)
        assert at(power(HIDDEN, 2), v) == (a - c, 0, a - c, 2 * a - 2 * c) and at(power(HIDDEN, 3), v) == (0,) * 4
    assert ranks(HIDDEN, 3) == CALLS == left((3, 1), 3) and falls(CALLS) == [2, 1, 1] and exactly(CALLS) == [1, 0, 1] and named(CALLS) == [3, 1]
    assert left((2, 2), 3) == [4, 2, 0, 0]
    # a set for the plate behind the curtain, so the stairs are really there
    top = (1, 0, 0, 0)
    s = columns(at(power(HIDDEN, 2), top), at(HIDDEN, top), top, (1, 0, 1, 0))
    assert rank(s) == 4 and mul(HIDDEN, s) == mul(s, beside(block(3), block(1)))
    # the count names each set, up to seven steps, and no two sets have one list
    for n in range(1, 8):
        lists = {}
        for p in parts(n):
            r = ranks(beside(*(block(k) for k in p)), n)
            assert r == left(p, n) and named(r) == list(p) and exactly(r) == [p.count(k) for k in range(1, n + 1)]
            lists[tuple(r)] = p
        assert len(lists) == len(parts(n))
    # Number Eight
    assert ranks(EIGHT, 4) == EIGHT_CALLS and falls(EIGHT_CALLS) == [2, 1, 1, 0] and named(EIGHT_CALLS) == [3, 1]
    # other numbers never lose rank
    for k in (1, 2, 3):
        assert ranks(block(k, 5), 4) == [k] * 5
    assert ranks(less(beside(block(2, 2), block(1, 3)), 2), 3) == [3, 2, 1, 1] and ranks(less(beside(block(2, 2), block(1, 3)), 3), 2) == [3, 2, 2]
    # two plates that look different
    assert [ranks(less(a, 1), 2) for a in TWINS] == [[3, 1, 0]] * 2 and named([3, 1, 0]) == [2, 1]
    assert ranks(beside(block(2), block(2)), 2) == [4, 2, 0] and ranks(beside(block(2), block(1), block(1)), 2) == [4, 1, 0]
    for n in (1, 2, 3):                                      # up to three steps, the sum and the longest stair are enough
        assert len({p[0] for p in parts(n)}) == len(parts(n))
    # the questions
    assert ranks(less(SEVEN, 1), 4) == [7, 4, 3, 2, 2] and ranks(less(SEVEN, -3), 3) == [7, 6, 5, 5]
    assert named([7, 4, 3, 2, 2]) == [3, 1, 1] and named([7, 6, 5, 5]) == [2]
    assert (5, 3, 0) not in {tuple(left(p, 2)) for p in parts(5)}
    print('ok')
