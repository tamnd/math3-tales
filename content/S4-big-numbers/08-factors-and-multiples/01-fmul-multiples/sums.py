"""Each number of tale S4 8.1."""

EVERY = 6


def flashes(second):
    return second % EVERY == 0


if __name__ == '__main__':
    assert [n for n in range(1, 31) if flashes(n)] == [6, 12, 18, 24, 30]
    assert not flashes(20) and divmod(20, 6) == (3, 2) and 18 < 20 < 24
    assert flashes(42) and 42 == 7 * 6
    assert not flashes(50) and 8 * 6 == 48 and 50 - 48 == 2 and 48 + 6 == 54 and flashes(54) and not flashes(49)
    assert not flashes(44) and 44 - 42 == 2 and 72 == 12 * 6 == 60 + 2 * 6 and 60 == 10 * 6
    assert 18 + 24 == 42 and 3 + 4 == 7
    assert all(flashes(a + b) for a in range(0, 200, 6) for b in range(0, 200, 6))
    assert not flashes(3) and [n for n in range(1, 13) if n % 3 == 0] == [3, 6, 9, 12]
    assert 60 // 20 == 3 and 3 * 5 == 15                                           # the note: three groups of five in one minute
