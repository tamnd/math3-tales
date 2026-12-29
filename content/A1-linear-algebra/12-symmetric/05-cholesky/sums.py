"""Every number of A1 12.5 that a reader can check."""
from math import isclose, sqrt

K = ((4, 2, 2), (2, 5, 3), (2, 3, 6))


def times(m, v): return tuple(sum(p * q for p, q in zip(r, v, strict=True)) for r in m)
def product(a, b): return tuple(tuple(sum(p * q for p, q in zip(r, c, strict=True)) for c in zip(*b, strict=True)) for r in a)
def flip(m): return tuple(zip(*m, strict=True))


def split(a):
    """The left half of the box, or the number under the root that stopped the work."""
    n = len(a)
    h = [[0.0] * n for _ in a]
    for j in range(n):
        d = a[j][j] - sum(x * x for x in h[j][:j])
        if d <= 0: return d
        h[j][j] = sqrt(d)
        for i in range(j + 1, n): h[i][j] = (a[i][j] - sum(p * q for p, q in zip(h[i][:j], h[j][:j], strict=True))) / h[j][j]
    return h


def down(h, b):
    y = []
    for r, t in zip(h, b, strict=True): y.append((t - sum(p * q for p, q in zip(r, y, strict=False))) / r[len(y)])
    return y


def up(h, y):
    n = len(y); x = [0.0] * n
    for i in reversed(range(n)): x[i] = (y[i] - sum(h[k][i] * x[k] for k in range(i + 1, n))) / h[i][i]
    return x


# the table of the kiln, its half, and the box put together again
L = ((2, 0, 0), (1, 2, 0), (1, 1, 2))
assert flip(K) == K and product(L, flip(L)) == K and split(K) == [list(map(float, r)) for r in L]
# the tale: 500, 300 and 200 pots, the stairs down and the stairs up
assert times(K, (5, 3, 2)) == (30, 31, 31) and down(L, (30, 31, 31)) == [15, 8, 4] and up(L, (15, 8, 4)) == [5, 3, 2]
assert (5 + 3 + 2) * 100 == 1000
assert (2 * 15, 15 + 2 * 8, 15 + 8 + 2 * 4) == (30, 31, 31) and (2 * 2, 2 * 3 + 2, 2 * 5 + 3 + 2) == (4, 8, 15)
# the first hundred on the lowest floor
assert times(K, (1, 0, 0)) == (4, 2, 2)
# last spring: with four hundred, four hundred and two hundred the lowest floor is two hairs too high and the middle floor three hairs too low
assert times(K, (4, 4, 2)) == (28, 34, 32)
# the table of the spoiled bowls does not split
assert split(((1, 2), (2, 1))) == -3
# the other two kilns of the play
for t, x, y in (((30, 31, 31), (5, 3, 2), [15, 8, 4]), ((22, 37, 28), (2, 6, 1), [11, 13, 2]), ((18, 25, 41), (1, 1, 6), [9, 8, 12])):
    assert times(K, x) == t and down(L, t) == y and up(L, y) == list(x)
assert [sum(x) for x in ((5, 3, 2), (2, 6, 1), (1, 1, 6))] == [10, 9, 8]
# puzzle 1: a box with two floors
h = split(((9, 3), (3, 5)))
assert h == [[3, 0], [1, 2]] and down(h, (21, 17)) == [7, 5] and up(h, [7, 5]) == [1.5, 2.5] and times(((9, 3), (3, 5)), (1.5, 2.5)) == (21, 17)
# puzzle 2: the root that is not a whole number
h = split(((4, 2), (2, 3)))
assert h[0] == [2, 0] and h[1][0] == 1 and isclose(h[1][1], sqrt(2))
# puzzle 3: where the work stops
assert split(((1, 2, 0), (2, 5, 3), (0, 3, 8))) == -1 and split(((1, 2, 0), (2, 5, 3), (0, 3, 10))) == [[1, 0, 0], [2, 1, 0], [0, 3, 1]]
# puzzle 4: the sum of the squares of a row is the number in the corner, so nothing in the row can grow
for r, a in zip(L, (4, 5, 6), strict=True): assert sum(x * x for x in r) == a and max(r) <= sqrt(a)
# the cost for a thousand floors
n = 1000
assert round(n ** 3 / 3 / 1e6) == 333 and round(2 * n ** 3 / 3 / 1e6) == 667
