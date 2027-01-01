"""Each number of S4 9.4: sixty is taken apart in every possible way, and the last row is always the same."""
from math import prod


def prime(n):
    return n > 1 and all(n % k for k in range(2, n))


def ends(n):
    """All last rows that one can reach, without a card 1."""
    pairs = [(a, n // a) for a in range(2, n) if n % a == 0]
    return {tuple(sorted(p + q)) for a, b in pairs for p in ends(a) for q in ends(b)} if pairs else {(n,)}


if __name__ == '__main__':
    assert 6 * 10 == 4 * 15 == 2 * 30 == 60 and 2 * 3 == 6 and 2 * 5 == 10 and 2 * 2 == 4 and 3 * 5 == 15 and 5 * 6 == 30
    assert ends(60) == {(2, 2, 3, 5)} and ends(48) == {(2, 2, 2, 2, 3)} and ends(90) == {(2, 3, 3, 5)} and 9 * 10 == 6 * 15 == 90
    assert 6 * 8 == 4 * 12 == 48 and 2 * 4 == 8 and 3 * 4 == 2 * 6 == 12
    for n in range(2, 101):
        (row,) = ends(n)
        assert prod(row) == n and all(prime(p) for p in row)
    assert [n for n in (14, 19, 21) if prime(n)] == [19] and 2 * 7 == 14 and 3 * 7 == 21 and 2 * 2 * 7 == 28
    assert 23 * 73 == 1679 and prime(23) and prime(73) and ends(1679) == {(23, 73)}
    assert 1 * 5 == 5 and 2 * 4 == 8                                                # eight cards fall down
