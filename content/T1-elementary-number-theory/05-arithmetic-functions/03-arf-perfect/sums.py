"""The numbers of T1 5.3: the first perfect numbers, the chain that doubles, the rows of ones, 120, 945 and the pair 220 and 284."""

LIMIT = 10000


def divisors(n):
    small = [d for d in range(1, int(n ** .5) + 1) if n % d == 0]
    return sorted(set(small + [n // d for d in small]))


def rest(n):
    """The sum of the smaller divisors."""
    return sum(divisors(n)) - n


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))


ONES = range(2, 14)
GOOD = [k for k in ONES if prime(2 ** k - 1)]
PERFECT = [2 ** (k - 1) * (2 ** k - 1) for k in (2, 3, 5, 7, 13, 17)]
CHAIN = [15 * 2 ** i for i in range(3)]
EXTRA = [d for d in divisors(120) if d not in (1, 2, 4, 8, 15, 30, 60, 120)]

if __name__ == '__main__':
    assert [(n, rest(n)) for n in (6, 10, 11, 12, 28)] == [(6, 6), (10, 8), (11, 1), (12, 16), (28, 28)]
    assert PERFECT == [6, 28, 496, 8128, 33550336, 8589869056] and all(rest(n) == n for n in PERFECT)
    assert [n for n in range(1, LIMIT) if rest(n) == n] == [6, 28, 496, 8128]
    assert [len(str(n)) for n in PERFECT] == [1, 2, 3, 4, 8, 10] and [n % 10 for n in PERFECT] == [6, 8, 6, 8, 6, 6]
    assert 1 + 2 + 4 + 7 + 14 == 28 and [7, 14, 28] == [1 + 2 + 4, 7 + 7, 14 + 14] and 16 * 31 == 496 and 1 + 2 + 4 + 8 + 16 == 31
    assert 64 * 127 == 8128 and 248 * 2 == 496
    assert EXTRA == [3, 5, 6, 10, 12, 20, 24, 40] and sum(EXTRA) == 120 and rest(120) == 240 and 1 + 2 + 4 + 8 + 15 + 30 + 60 == 120
    assert GOOD == [2, 3, 5, 7, 13] and 2 ** 11 - 1 == 2047 == 23 * 89 and 2 ** 13 - 1 == 8191 and 4096 * 8191 == 33550336
    assert 63 == 3 * 21 == 7 * 9 and 3 * (1 + 4 + 16) == 63
    assert all(rest(4 * m) != 4 * m for m in range(1, 2001, 2) if m != 7)  # with two blocks 2 there is only 28
    assert 945 == 27 * 5 * 7 and rest(945) == 975 and [n for n in range(1, 946, 2) if rest(n) > n] == [945]
    assert min(n for n in range(1, 100) if rest(n) > n) == 12 and sum(rest(n) > n for n in range(1, 201)) == 46
    assert rest(220) == 284 and rest(284) == 220 and divisors(284) == [1, 2, 4, 71, 142, 284] and sum(divisors(220)) == 504 == 220 + 284
    assert all(220 <= n for n in range(1, 2000) if rest(rest(n) or 1) == n and rest(n) != n and rest(n))
    assert 3 + 2 + 1 == 6 and 7 * 73 == 511 == 2 ** 9 - 1
    # the general claims up to LIMIT
    for n in range(2, LIMIT, 2):
        k = next(k for k in range(1, 20) if n % 2 ** k) - 1
        m = n // 2 ** k
        assert (rest(n) == n) == (prime(m) and m == 2 ** (k + 1) - 1)
    for k in range(2, 31):
        assert prime(k) or not prime(2 ** k - 1)
    # the questions at the end
    assert rest(24) == 36 and rest(56) == 64 and 56 == 2 * 28 and rest(20) == 22 and rest(32) == 31
    assert all(rest(6 * j) > 6 * j for j in range(2, 200)) and rest(2 ** 9) == 2 ** 9 - 1
