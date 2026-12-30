"""The numbers of T1 12.4: the primes of 2^n - 1 year by year, the first year of each prime and what is left when the old shares are taken away."""
from math import gcd, log2


def primes_of(n):
    """The prime factors of n, each as often as it divides n."""
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    return out + [n] * (n > 1)


def first_year(p):
    """The first n for which p divides 2^n - 1: the order of 2 on the dial of p."""
    n, x = 1, 2 % p
    while x != 1:
        n, x = n + 1, x * 2 % p
    return n


GUESTS = {n: primes_of(2**n - 1) for n in range(1, 31)}
NEW = {n: sorted({p for p in GUESTS[n] if first_year(p) == n}) for n in GUESTS}
SHARE = {}
for _n in GUESTS:  # the share of the year n: 2^n - 1 without the shares of the earlier years d that divide n
    SHARE[_n] = 2**_n - 1
    for _d in range(1, _n):
        if _n % _d == 0:
            SHARE[_n] //= SHARE[_d]
RHYTHM = [3, 7, 5, 31, 127, 17]
ELEVEN = [k * 11 + 1 for k in range(1, 9)]


def new_prime(a, b, n):
    return any(all((a**k - b**k) % p for k in range(1, n)) for p in primes_of(a**n - b**n))


if __name__ == '__main__':
    assert [GUESTS[n] for n in range(1, 13)] == [[], [3], [7], [3, 5], [31], [3, 3, 7], [127], [3, 5, 17], [7, 73], [3, 11, 31], [23, 89], [3, 3, 5, 7, 13]]
    assert [first_year(p) for p in RHYTHM] == [2, 3, 4, 5, 7, 8] and first_year(11) == 10 and first_year(13) == 12
    assert [n for n in NEW if not NEW[n]] == [1, 6]
    assert all(p % n == 1 for n in NEW for p in NEW[n] if n > 1)
    assert 1023 // 3 // 31 == 11 and 63 // 3 // 7 == 3 and 4095 // 3 // 7 // 5 // 3 == 13
    assert [SHARE[n] for n in range(2, 13)] == [3, 7, 5, 31, 3, 127, 17, 73, 11, 2047, 13]
    assert SHARE[18] == 57 == 3 * 19 and SHARE[20] == 205 == 5 * 41 and SHARE[21] == 2359 == 7 * 337
    # in the share of a year there is at most one old guest, once, and it is the largest prime of the year
    for n in range(2, 31):
        old = [p for p in primes_of(SHARE[n]) if first_year(p) < n]
        assert old in ([], [max(primes_of(n))])
        assert (SHARE[n] > max(primes_of(n))) == (n != 6)
    assert min((SHARE[n], n) for n in range(7, 31)) == (11, 10) and log2(SHARE[29]) > 28 and SHARE[30] == 331
    # year 11
    assert ELEVEN == [12, 23, 34, 45, 56, 67, 78, 89] and [p for p in ELEVEN if primes_of(p) == [p]] == [23, 67, 89]
    assert 2047 == 23 * 89 and 2047 % 67 == 37
    # the two kinds of exceptions
    odd = [(a, b, n) for a in range(2, 11) for b in range(1, a) if gcd(a, b) == 1 for n in range(2, 13) if not new_prime(a, b, n)]
    assert odd == [(2, 1, 6), (3, 1, 2), (5, 3, 2), (7, 1, 2), (9, 7, 2)]
    assert 25 - 9 == 16 == 2 * 8 and 49 - 1 == 48 == 6 * 8 and 81 - 49 == 32 == 2 * 16 and 16 - 1 == 15 == 3 * 5
    # 2^n - 1 is a power of 3 only for n = 2 (and n = 1, with 3^0)
    assert [n for n in range(1, 31) if set(GUESTS[n]) == {3}] == [2]
    # questions
    assert primes_of(3**4 - 1) == [2, 2, 2, 2, 5] and new_prime(3, 1, 4)
    assert first_year(73) == 9 and [n for n in range(1, 31) if 73 in GUESTS[n]] == [9, 18, 27]
    assert SHARE[14] == 43 and 2**14 - 1 == 16383 == 3 * 127 * 43
    # the guest 7 in year 21: one seven in the years 3 to 18, two in year 21
    assert [GUESTS[n].count(7) for n in range(3, 22, 3)] == [1, 1, 1, 1, 1, 1, 2] and GUESTS[21] == [7, 7, 127, 337] and first_year(337) == 21
    # the shares divide out without a remainder up to year 30
    for n in range(2, 31):
        rest = 2**n - 1
        for d in (d for d in range(1, n) if n % d == 0):
            assert rest % SHARE[d] == 0
            rest //= SHARE[d]
        assert rest == SHARE[n]
    # the note on Cataldi: right for 17, 19 and 31, wrong for 23, 29 and 37
    assert [n for n in (17, 19, 23, 29, 31, 37) if primes_of(2**n - 1) == [2**n - 1]] == [17, 19, 31]
    assert (2**23 - 1) % 47 == 0 and 47 % 23 == 1 and 2**23 - 1 == 8388607 == 47 * 178481
    print('ok')
