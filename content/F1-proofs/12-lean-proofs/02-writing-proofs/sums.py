"""Numbers of F1 12.2: odd numbers have odd squares, the square of 25 counters in four parts, and one letter for two numbers."""

K = 2
SIDE = 2 * K + 1
PARTS = ((2 * K) ** 2, 2 * K, 2 * K, 1)  # the square of 5 by 5 counters: 16 + 4 + 4 + 1
PAIRS = 2 * K**2 + 2 * K


def odd_square(k):
    """The square of 2k + 1, and the same number written as pairs and one left over."""
    return (2 * k + 1) ** 2, 2 * (2 * k * k + 2 * k) + 1


if __name__ == '__main__':
    assert SIDE == 5 and PARTS == (16, 4, 4, 1) and sum(PARTS) == SIDE**2 == 25 and PAIRS == 12 and 2 * PAIRS + 1 == 25
    assert all(a == b and a % 2 == 1 for a, b in map(odd_square, range(1000)))
    assert all(p % 2 == 0 for p in PARTS[:3])
    # with 4 in place of 2 the reason fails: 6 is no multiple of 4, but its square is
    assert 6 % 4 == 2 and 6 * 6 == 36 == 4 * 9
    # one letter for two odd numbers: 4k + 2 leaves out 3 + 5
    assert 3 + 5 == 8 and 8 not in [4 * k + 2 for k in range(100)]
    assert all((2 * k + 1) + (2 * m + 1) == 2 * (k + m + 1) for k in range(50) for m in range(50))
    print('F1 12.2: all numbers of the tale are right')
