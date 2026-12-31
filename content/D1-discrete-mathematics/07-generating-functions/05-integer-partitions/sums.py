"""The numbers of D1 7.5: ways to pay a bill, with all coins, with odd coins only, and with no coin twice."""
from collections import Counter

SIZE = 13


def payments(n, largest=None):
    """All ways to pay n with coins of each whole value, the largest coin first."""
    largest = n if largest is None else largest
    if n == 0:
        return [()]
    return [(k, *rest) for k in range(min(n, largest), 0, -1) for rest in payments(n - k, k)]


def times(a, b, size=SIZE):
    a, b = list(a) + [0] * size, list(b) + [0] * size
    return [sum(a[k] * b[n - k] for k in range(n + 1)) for n in range(size)]


def table(last, size):
    """Row k: the line of the ways with coins 1 to k. The new card is the card above plus the card k pegs to the left."""
    row, rows = [1] + [0] * (size - 1), []
    for k in range(1, last + 1):
        row = row[:]
        for m in range(k, size):
            row[m] += row[m - k]
        rows.append(row)
    return rows


def bracket(k, sign, size=SIZE):
    """1 - x^k or 1 + x^k."""
    line = [0] * max(size, k + 1)
    line[0], line[k] = 1, sign
    return line[:size]


def turn(coins):
    """Read the tray by columns."""
    return tuple(sum(c > i for c in coins) for i in range(max(coins, default=0)))


def melt(coins):
    """Melt two equal coins into one until all coins are different."""
    have = Counter(coins)
    while any(v > 1 for v in have.values()):
        k = min(c for c, v in have.items() if v > 1)
        have[k] -= 2
        have[2 * k] += 1
    return tuple(sorted(have.elements(), reverse=True))


def halve(coins):
    out = []
    for c in coins:
        pieces = 1
        while c % 2 == 0:
            c, pieces = c // 2, 2 * pieces
        out += [c] * pieces
    return tuple(sorted(out, reverse=True))


ROWS = table(6, 7)
ALL = [len(payments(n)) for n in range(SIZE)]
ODD = [[p for p in payments(n) if all(c % 2 for c in p)] for n in range(SIZE)]
DIFFERENT = [[p for p in payments(n) if len(set(p)) == len(p)] for n in range(SIZE)]
START = (5, 3, 3, 1, 1, 1, 1)


if __name__ == '__main__':
    assert ALL == [1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77]
    assert ROWS[1] == [1, 1, 2, 2, 3, 3, 4] == times([1] * 7, [1, 0, 1, 0, 1, 0, 1], 7)
    assert ROWS[2] == [1, 1, 2, 3, 4, 5, 7] and ROWS[2][6] == ROWS[1][6] + ROWS[2][3] == 4 + 3
    assert ROWS == [[1] * 7, [1, 1, 2, 2, 3, 3, 4], [1, 1, 2, 3, 4, 5, 7], [1, 1, 2, 3, 5, 6, 9], [1, 1, 2, 3, 5, 7, 10], [1, 1, 2, 3, 5, 7, 11]]
    for k in range(1, 7):
        assert ROWS[k - 1] == [sum(max(p, default=0) <= k for p in payments(n)) for n in range(7)]
    big = table(200, 201)[-1]
    assert big[100] == 190569292 and big[200] == 3972999029388
    for n in range(SIZE):
        for p in payments(n):
            assert turn(turn(p)) == p and sum(turn(p)) == n and len(turn(p)) == max(p, default=0)
    few = [p for p in payments(6) if len(p) <= 2]
    assert few == [(6,), (5, 1), (4, 2), (3, 3)] and [turn(p) for p in few] == [(1,) * 6, (2, 1, 1, 1, 1), (2, 2, 1, 1), (2, 2, 2)]
    assert ODD[6] == [(5, 1), (3, 3), (3, 1, 1, 1), (1,) * 6] and DIFFERENT[6] == [(6,), (5, 1), (4, 2), (3, 2, 1)]
    assert [len(p) for p in ODD[:9]] == [len(p) for p in DIFFERENT[:9]] == [1, 1, 1, 2, 2, 3, 4, 5, 6]
    for n in range(SIZE):
        assert len(ODD[n]) == len(DIFFERENT[n])
        assert sorted(melt(p) for p in ODD[n]) == sorted(DIFFERENT[n])
        assert all(halve(melt(p)) == p for p in ODD[n]) and all(melt(halve(p)) == p for p in DIFFERENT[n])
    for k in range(1, 7):
        assert times(bracket(k, 1), bracket(k, -1)) == bracket(2 * k, -1)
    once, odd, top = [1], [1], [1]
    for k in range(1, 7):
        once = times(once, bracket(k, 1))
    for k in (1, 3, 5):
        odd = times(odd, [int(n % k == 0) for n in range(SIZE)])
    for k in (8, 10, 12):
        top = times(top, bracket(k, -1))
    assert once == times(top, odd) and top[:8] == [1] + [0] * 7 and top[8] == -1 and once[:8] == odd[:8]
    assert sum(START) == 15 and melt(START) == (6, 5, 4) and melt((1,) * 7) == (4, 2, 1)
    # Think about it
    assert ODD[7] == [(7,), (5, 1, 1), (3, 3, 1), (3, 1, 1, 1, 1), (1,) * 7] and DIFFERENT[7] == [(7,), (6, 1), (5, 2), (4, 3), (4, 2, 1)]
    assert melt((3, 3, 3, 1, 1)) == (6, 3, 2) and halve((12, 5)) == (5, 3, 3, 3, 3)
    assert [sum(set(p) <= {1, 5, 10} for p in payments(n)) for n in (5, 10)] == [2, 4]
    print('ok')
