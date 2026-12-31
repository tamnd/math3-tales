"""The numbers of tale 9.5: turns of the crank on clocks with 7, 10 and other numbers of hours, the six letters, the partners, and 341."""
from math import factorial, gcd


def path(a, n, turns):
    """The hours at which the hand stands: 1, then after each turn."""
    hours = [1 % n]
    for _ in range(turns):
        hours.append(hours[-1] * a % n)
    return hours


def partner(a, n):
    """The hour b with a * b at 1, or None."""
    return next((b for b in range(n) if a * b % n == 1 % n), None)


def units(n):
    return [a for a in range(1, n + 1) if gcd(a, n) == 1]


if __name__ == '__main__':
    assert path(3, 7, 6) == [1, 3, 2, 6, 4, 5, 1]
    assert [path(a, 7, 6) for a in (1, 2)] == [[1] * 7, [1, 2, 4, 1, 2, 4, 1]] and [path(2, n, n - 1)[-1] for n in (7, 9, 11, 15, 341)] == [1, 4, 1, 4, 1]
    assert [path(a, 7, 6) for a in range(3, 7)] == [[1, 3, 2, 6, 4, 5, 1], [1, 4, 2, 1, 4, 2, 1], [1, 5, 4, 6, 2, 3, 1], [1, 6, 1, 6, 1, 6, 1]]
    assert sum(path(a, 7, 6)[1:].count(1) for a in range(1, 7)) == 15  # the calls of the bird
    assert path(2, 11, 10) == [1, 2, 4, 8, 5, 10, 9, 7, 3, 6, 1]
    assert path(2, 10, 6) == [1, 2, 4, 8, 6, 2, 4] and all(1 not in path(a, 10, 100)[1:] for a in (0, 2, 4, 5, 6, 8)) and path(3, 10, 4) == [1, 3, 9, 7, 1]
    assert [3 * a % 7 for a in range(1, 7)] == [3, 6, 2, 5, 1, 4] and factorial(6) == 720 and 720 % 7 == 6 and 3 ** 6 == 729 == 104 * 7 + 1
    assert [2 * a % 10 for a in range(1, 10)] == [2, 4, 6, 8, 0, 2, 4, 6, 8]
    assert [partner(a, 7) for a in range(1, 7)] == [1, 4, 5, 2, 3, 6] and [a for a in range(10) if partner(a, 10) is not None] == [1, 3, 7, 9] == units(10)
    assert 3 * 7 == 21 and 9 * 9 == 81 and [3 * a % 10 for a in units(10)] == [3, 9, 1, 7] and [path(a, 10, 4)[4] for a in units(10)] == [1] * 4
    for n in range(2, 80):
        for a in range(n):
            assert (partner(a, n) is not None) == (gcd(a, n) == 1) == (1 in path(a, n, n)[1:])
            if gcd(a, n) == 1:
                assert pow(a, len(units(n)), n) == 1
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
        assert len(units(p)) == p - 1 and all(pow(a, p - 1, p) == 1 for a in range(1, p)) and all(a ** p % p == a % p for a in range(40))
    assert 100 == 16 * 6 + 4 and pow(3, 100, 7) == 4 == 81 % 7
    assert 341 == 11 * 31 and 2 ** 10 == 1024 == 3 * 341 + 1 and pow(2, 340, 341) == 1 and 340 == 34 * 10
    assert [n for n in range(3, 342, 2) if pow(2, n - 1, n) == 1 and any(n % d == 0 for d in range(2, n))] == [341]  # the first one
    assert pow(2, 8, 9) == 4 and 256 == 28 * 9 + 4
    # the secret and think about it
    assert [len(units(n)) for n in (10, 12, 7)] == [4, 4, 6] and units(12) == [1, 5, 7, 11]
    assert 100 == 64 + 32 + 4 and [pow(3, 2 ** k, 7) for k in range(7)] == [3, 2, 4, 2, 4, 2, 4] and 4 * 2 * 4 == 32 and 32 % 7 == 4
    assert partner(4, 9) == 7 and pow(5, 100, 13) == 1 and 100 == 8 * 12 + 4 and 25 % 13 == 12 and pow(5, 4, 13) == 1
    assert 17 * 53 == 901 == 15 * 60 + 1 and partner(17, 60) == 53
    assert path(5, 12, 2) == [1, 5, 1] and all(a * a % 12 == 1 for a in units(12)) and 2 ** 5 - 2 == 30
    print('ok')
