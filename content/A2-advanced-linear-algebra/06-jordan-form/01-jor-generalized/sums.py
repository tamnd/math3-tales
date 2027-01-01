"""The numbers of A2 6.1: the arrows in Edmund's basket, and what is left of them when the doubling is taken away."""
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parents[1]))
from stairs import at, less, power, ranks

A = ((2, 1), (0, 2))
LONG = ((2, 1, 0), (0, 2, 1), (0, 0, 2))
B = ((3, 1, 0), (0, 3, 0), (1, 1, 2))
ARROWS = ((1, 0), (0, 1), (1, 1))
BEATS = (0, 1, 2, 4, 10)


def walk(m):
    """The arrow (0, 1) after m beats of A."""
    return at(power(A, m), (0, 1))


def vanished(a, number, beats=4):
    """The sizes of the kernels of (a - number)^k for k = 0, 1, ..., beats."""
    return [len(a) - r for r in ranks(less(a, number), beats)]


if __name__ == '__main__':
    assert [at(A, v) for v in ARROWS] == [(2, 0), (1, 2), (3, 2)]
    s = less(A, 2)
    assert s == ((0, 1), (0, 0)) and at(s, (0, 1)) == (1, 0) and at(s, (1, 0)) == (0, 0)
    # only the arrows with y = 0 keep their direction: a small search with whole numbers
    kept = [(x, y) for x in range(-6, 7) for y in range(-6, 7) if (x, y) != (0, 0) and at(A, (x, y))[0] * y == at(A, (x, y))[1] * x]
    assert kept and all(y == 0 for _, y in kept)
    # two roads to the arrow after m beats: beat by beat, and the short rule
    v = (0, 1)
    for m in range(1, 101):
        v = at(A, v)
        assert v == walk(m) == (m * 2 ** (m - 1), 2 ** m)
    assert [walk(m) for m in (1, 2, 3, 4, 10)] == [(1, 2), (4, 4), (12, 8), (32, 16), (5120, 1024)]
    assert walk(100)[0] == 50 * walk(100)[1]
    t = less(LONG, 2)
    assert at(t, (5, 7, 4)) == (7, 4, 0) and at(t, (7, 4, 0)) == (4, 0, 0) and at(t, (4, 0, 0)) == (0, 0, 0)
    assert vanished(LONG, 2) == [0, 1, 2, 3, 3] and vanished(A, 2) == [0, 1, 2, 2, 2]
    u = less(B, 3)
    assert u == ((0, 1, 0), (0, 0, 0), (1, 1, -1)) and power(u, 2) == ((0, 0, 0), (0, 0, 0), (-1, 0, 1))
    for w in [(x, y, z) for x in range(-3, 4) for y in range(-3, 4) for z in range(-3, 4)]:
        once, twice, often = at(u, w), at(power(u, 2), w), at(power(u, 3), w)
        assert once == (w[1], 0, w[0] + w[1] - w[2]) and twice == (0, 0, w[2] - w[0])
        assert (once == (0, 0, 0)) == (w[1] == 0 and w[0] == w[2])
        assert (twice == (0, 0, 0)) == (often == (0, 0, 0)) == (w[0] == w[2])
    assert vanished(B, 3) == [0, 1, 2, 2, 2] and vanished(B, 2) == [0, 1, 1, 1, 1]
    assert at(B, (0, 0, 1)) == (0, 0, 2) and at(u, (0, 0, 1)) == (0, 0, -1)
    assert at(B, (0, 1, 0)) == (1, 3, 1) and at(u, (0, 1, 0)) == (1, 0, 1)
    # question 2 and 3
    q = ((5, 1, 0), (0, 5, 0), (0, 0, 1))
    assert vanished(q, 5) == [0, 1, 2, 2, 2] and vanished(q, 1) == [0, 1, 1, 1, 1]
    assert at(power(((1, 1), (0, 1)), 10), (0, 1)) == (10, 1)
    print('ok')
