"""Each number of tale S4 8.2."""


def frames(n):
    """All pairs (rows, columns) with no more rows than columns."""
    return [(r, n // r) for r in range(1, n + 1) if n % r == 0 and r <= n // r]


if __name__ == '__main__':
    assert frames(24) == [(1, 24), (2, 12), (3, 8), (4, 6)]
    assert [n for n in range(1, 25) if 24 % n == 0] == [1, 2, 3, 4, 6, 8, 12, 24]
    assert divmod(24, 5) == (4, 4)
    assert min(r * c for r in range(5, 30) for c in range(r, 30)) == 25 > 24 > 18          # a short side of five or more needs too many
    assert 24 // 4 == 6 and 24 // 3 == 8 and 24 // 2 == 12
    assert frames(18) == [(1, 18), (2, 9), (3, 6)]
    assert 18 % 4 == 2
    assert frames(10) == [(1, 10), (2, 5)]
    assert frames(25) == [(1, 25), (5, 5)] and [25 % n for n in (2, 3, 4, 6, 8, 12)] == [1] * 6
    assert 17 * 21 == 357 and 10 * 21 == 210 and 7 * 21 == 147 and 210 + 147 == 357
