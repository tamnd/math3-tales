"""The numbers of N2 7.6: nine poles and one flat board. Ways are in metres, heights in spans."""
from fractions import Fraction as F
from itertools import combinations

SPOTS = [(x, y) for y in (1, 0, -1) for x in (-1, 0, 1)]
POLES = dict(zip(SPOTS, (1, 4, 7, 1, 3, 5, 1, 2, 3), strict=True))
BEST, GREEDY = (3, 2, 1), (4, 3, 0)


def board(b, x, y):
    return b[0] + b[1] * x + b[2] * y


def misses(b, poles=None):
    """Pole minus board at each pole."""
    return {q: h - board(b, *q) for q, h in (poles or POLES).items()}


def total(b, poles=None):
    return sum(m * m for m in misses(b, poles).values())


def level(m):
    """The sum of the squares for a level board of the height m over three poles of the heights 1, 1 and 7."""
    return 2 * (m - 1) ** 2 + (m - 7) ** 2


def solve(poles):
    """The three equations by elimination."""
    rows = [[F(1), F(x), F(y)] for x, y in poles]
    h = [F(v) for v in poles.values()]
    a = [[sum(r[i] * r[j] for r in rows) for j in range(3)] + [sum(r[i] * v for r, v in zip(rows, h, strict=True))] for i in range(3)]
    for i in range(3):
        k = next(k for k in range(i, 3) if a[k][i])
        a[i], a[k] = a[k], a[i]
        a[i] = [v / a[i][i] for v in a[i]]
        for j in range(3):
            if j != i:
                a[j] = [u - a[j][i] * v for u, v in zip(a[j], a[i], strict=True)]
    return tuple(r[3] for r in a)


if __name__ == '__main__':
    assert [level(m) for m in (1, 2, 3, 4)] == [36, 27, 24, 27]
    assert 0 + 0 + 6 < 2 + 2 + 4  # with plain misses the board at 1 would win
    assert list(misses(GREEDY).values()) == [0, 0, 0, 0, -1, -2, 0, -2, -4] and total(GREEDY) == 25
    assert misses(BEST) == {(x, y): x * y for x, y in SPOTS} and total(BEST) == 4
    assert all(misses((F(31, 10), 2, 1)).values()) and total((F(31, 10), 2, 1)) == F(409, 100)
    assert sum(POLES.values()) == 27 and sum(x * h for (x, y), h in POLES.items()) == 12 and sum(y * h for (x, y), h in POLES.items()) == 6
    assert [sum(h for (x, y), h in POLES.items() if x == k) for k in (-1, 1)] == [3, 15]
    assert [sum(h for (x, y), h in POLES.items() if y == k) for k in (-1, 1)] == [6, 12]
    assert solve(POLES) == BEST
    e = F(1, 1000)
    for b in (BEST, GREEDY, (1, F(1, 2), -2)):
        m = misses(b)
        want = (-2 * sum(m.values()), -2 * sum(x * v for (x, y), v in m.items()), -2 * sum(y * v for (x, y), v in m.items()))
        for i in range(3):
            up, down = ([v + (d if j == i else 0) for j, v in enumerate(b)] for d in (e, -e))
            assert (total(up) - total(down)) / (2 * e) == want[i]
    assert [-2 * sum(misses(GREEDY).values()), sum(misses(GREEDY).values())] == [18, -9]
    for a in (F(-1), F(1, 3), F(2)):
        for b in (F(0), F(1, 2)):
            for c in (F(-3), F(1, 7)):
                assert total((3 + a, 2 + b, 1 + c)) == 4 + 9 * a * a + 6 * b * b + 6 * c * c
    assert total((4, 3, 0)) == 4 + 9 + 6 + 6
    line = {(x, 0): POLES[x, 0] for x in (-1, 0, 1)}
    assert all(total((3, 2, r), line) == 0 for r in (-5, 0, 1, 9)) and total((3, 4, 1), line) == 8
    # no board touches more than five of the poles
    assert max(sum(not m for m in misses(solve({q: POLES[q] for q in t})).values()) for t in combinations(SPOTS, 3)
               if (t[1][0] - t[0][0]) * (t[2][1] - t[0][1]) != (t[2][0] - t[0][0]) * (t[1][1] - t[0][1])) == 5
    # the matrix of the box
    rows = [(1, x, y) for x, y in SPOTS]
    assert [[sum(r[i] * r[j] for r in rows) for j in range(3)] for i in range(3)] == [[9, 0, 0], [0, 6, 0], [0, 0, 6]]
    assert [sum(r[i] * h for r, h in zip(rows, POLES.values(), strict=True)) for i in range(3)] == [27, 12, 6]
    # Figure 5: the heights on the contour lines
    assert [total((3, 2, 1 + r)) for r in (0, 1, 2)] == [4, 10, 28] and total((3, 0, 0)) == 34
    assert [total((3, q, 1), line) for q in range(5)] == [8, 2, 0, 2, 8]
    # the sprout of the potato
    days = {-1: 2, 0: 3, 1: 7}
    p, q = F(sum(days.values()), 3), F(sum(x * h for x, h in days.items()), 2)
    assert (p, q, p + 2 * q) == (4, F(5, 2), 9)
    price = sum((h - p - q * x) ** 2 for x, h in days.items())
    assert all(sum((h - p - a - (q + b) * x) ** 2 for x, h in days.items()) > price for a in (-e, 0, e) for b in (-e, 0, e) if a or b)
    # the questions
    assert solve({(-1, -1): 1, (1, -1): 1, (-1, 1): 1, (1, 1): 5}) == (2, 1, 1)
    four = {(-1, -1): 1, (1, -1): 1, (-1, 1): 1, (1, 1): 5}
    assert list(misses((2, 1, 1), four).values()) == [1, -1, -1, 1] and total((2, 1, 1), four) == 4
    wrong = dict(POLES) | {(1, 1): 16}
    assert solve(wrong) == (4, F(7, 2), F(5, 2))
    print('ok')
