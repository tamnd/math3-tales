"""The sums of S3 6.5: dividing by one, by the number itself, zero divided, and no division by zero."""


def share(things, baskets):
    """Share one by one in rounds. Without a basket nobody can begin, and the function says None."""
    if baskets == 0:
        return None
    each, rounds = [0] * baskets, things // baskets
    for _ in range(rounds):
        each = [e + 1 for e in each]
    assert sum(each) == things and len(set(each)) == 1
    return each[0]


if __name__ == '__main__':
    assert (share(8, 1), share(8, 8), share(0, 8), share(8, 0)) == (8, 1, 0, None)
    for answer in range(0, 1001):               # putting back: no number times 0 makes the eight eggs
        assert answer * 0 != 8 and answer * 0 == 0
    assert 14 * 0 == 100 * 0 == 0
    assert [share(6, c) for c in (6, 3, 2, 1, 0)] == [1, 2, 3, 6, None] and share(0, 6) == 0
    assert (share(9, 1), share(9, 9), share(0, 9)) == (9, 1, 0) and share(0, 5) == 0 and share(5, 0) is None
    assert share(100, 100) == 1 < share(3, 1) == 3
    for n in range(1, 101):
        assert share(n, 1) == n and share(n, n) == 1 and share(0, n) == 0
