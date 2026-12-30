"""The numbers of T1 8.6: the miss -1, the board up to 100 and the two families for the miss 7."""
from math import isqrt, sqrt


def tower(d):
    """One round of the tower: the numbers on the floors after the first, and (x, y, miss) on each floor of the round."""
    r, m, q = isqrt(d), 0, 1
    a, old, now, part, out = r, (1, 0), (r, 1), [], []
    while True:
        out.append((*now, now[0] ** 2 - d * now[1] ** 2))
        m = a * q - m
        q = (d - m * m) // q
        a = (r + m) // q
        part.append(a)
        if q == 1:
            return part, out
        old, now = now, (a * now[0] + old[0], a * now[1] + old[1])


def forbidden(d):
    """The smallest n in 4, 3, 7, 11, ... that divides d and never divides a square and 1. None if there is no such n."""
    for n in range(3, d + 1):
        if d % n == 0 and all((x * x + 1) % n for x in range(n)):
            return n
    return None


def times(d, a, b):
    return a[0] * b[0] + d * a[1] * b[1], a[0] * b[1] + a[1] * b[0]


SQUARES = {n: sorted({x * x % n for x in range(n)}) for n in (3, 4, 5, 7, 13)}
BOARD = {d: 'square' if isqrt(d) ** 2 == d else 'yes' if len(tower(d)[0]) % 2 else 'forbidden' if forbidden(d) else 'other' for d in range(1, 101)}
ROUND_29, ROUND_34 = tower(29), tower(34)
WRONG = (29718, 3805)
BLUE_ONES = [(3, 1), (13, 9), (75, 53)]
ORANGE_ONES = [(5, 3), (27, 19), (157, 111)]
STEP = 3 + 2 * sqrt(2)
WINDOW = (sqrt(7), STEP * sqrt(7))

if __name__ == '__main__':
    assert SQUARES == {3: [0, 1], 4: [0, 1], 5: [0, 1, 4], 7: [0, 1, 2, 4], 13: [0, 1, 3, 4, 9, 10, 12]}
    yes = [d for d in BOARD if BOARD[d] == 'yes']
    assert yes == [2, 5, 10, 13, 17, 26, 29, 37, 41, 50, 53, 58, 61, 65, 73, 74, 82, 85, 89, 97]
    assert [d for d in BOARD if BOARD[d] == 'other'] == [34]
    assert not any(forbidden(d) for d in yes) and sum(v == 'forbidden' for v in BOARD.values()) == 69
    assert WRONG[0] ** 2 - 61 * WRONG[1] ** 2 == -1 and WRONG[0] ** 2 == 883159524 and 61 * WRONG[1] ** 2 == 883159525
    assert times(61, WRONG, WRONG) == (1766319049, 226153980)
    assert not any(isqrt(61 * y * y - 1) ** 2 == 61 * y * y - 1 for y in range(1, 3805))
    assert ROUND_29 == ([2, 1, 1, 2, 10], [(5, 1, -4), (11, 2, 5), (16, 3, -5), (27, 5, 4), (70, 13, -1)])
    assert ROUND_34 == ([1, 4, 1, 10], [(5, 1, -9), (6, 1, 2), (29, 5, -9), (35, 6, 1)])
    assert times(29, (70, 13), (70, 13)) == (9801, 1820)
    for d in range(2, 400):
        if isqrt(d) ** 2 != d and len(tower(d)[0]) % 2 == 0:
            assert not any(isqrt(d * y * y - 1) ** 2 == d * y * y - 1 for y in range(1, 300))
    for family in (BLUE_ONES, ORANGE_ONES):
        assert all(x * x - 2 * y * y == 7 for x, y in family)
        assert all(times(2, a, (3, 2)) == b for a, b in zip(family, family[1:], strict=False))
    small = [(x, y) for y in range(200) for x in (isqrt(7 + 2 * y * y),) if x * x == 7 + 2 * y * y]
    assert small == sorted(BLUE_ONES + ORANGE_ONES)
    assert [7 + 2 * y * y for y in range(6)] == [7, 9, 15, 25, 39, 57] and WINDOW[1] / 2 / sqrt(2) < 6
    assert [3 + 2 * y * y for y in range(4)] == [3, 5, 11, 21] and STEP * sqrt(3) / 2 / sqrt(2) < 4
    assert (5 ** 2 - 13, 2 ** 2) == (12, 4) and round(WINDOW[1], 2) == 15.42 and round(2 * sqrt(2), 2) == 2.83 and round(15.42 / 2.83, 2) == 5.45
    x, y = tower(313)[1][-1][:2]
    assert x * x - 313 * y * y == -1 and times(313, (x, y), (x, y)) == (32188120829134849, 1819380158564160)
    print('sums of 8.6 agree', WINDOW, (x, y), [round(a + b * sqrt(2), 2) for a, b in small])
