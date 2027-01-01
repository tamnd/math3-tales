"""Each number of tale S4 8.5."""


def meet(a, b, end):
    """The seconds up to end at which both lamps flash."""
    return [n for n in range(1, end + 1) if n % a == 0 and n % b == 0]


def common(a, b):
    """The lengths into which both ribbons can be cut."""
    return [d for d in range(1, a + 1) if a % d == 0 and b % d == 0]


if __name__ == '__main__':
    assert meet(4, 6, 48) == [12, 24, 36, 48] and 4 * 6 == 24 and 3 * 4 == 2 * 6 == 12
    assert [n for n in range(13, 24) if n % 4 == 0 or n % 6 == 0] == [16, 18, 20]
    assert meet(6, 9, 54) == [18, 36, 54] and 6 * 9 == 54 and 3 * 6 == 2 * 9 == 18
    assert common(12, 18) == [1, 2, 3, 6] and 12 // 6 == 2 and 18 // 6 == 3
    assert meet(2, 3, 12) == [6, 12] and meet(3, 6, 18) == [6, 12, 18]
    assert all(a * b in meet(a, b, a * b) for a in range(1, 30) for b in range(1, 30))      # two lamps always meet again, at the latest at a x b
    assert meet(3, 5, 15) == [15] == [3 * 5] and meet(4, 6, 24)[0] < 4 * 6
    assert 13 * 17 == 221 == meet(13, 17, 221)[0] and 1803 + 221 == 2024 and 2024 + 221 == 2245
