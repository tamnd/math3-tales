"""The numbers of T1 2.7: the division 1 : 7 and its remainders, periods, the nines, tails, and the prime dials that dancer 10 visits completely."""
import runpy
from math import gcd
from pathlib import Path

HERE = Path(__file__).parent
ONE = runpy.run_path(str(HERE.with_name('01-ord-order') / 'sums.py'))
order, way = ONE['order'], ONE['way']


def divide(k, n, digits):
    """The remainders and the digits of the long division k : n."""
    rest, out = [k], []
    for _ in range(digits):
        out.append(rest[-1] * 10 // n)
        rest.append(rest[-1] * 10 % n)
    return rest, out


REST, DIGITS = divide(1, 7, 6)


def sieve(top):
    good = bytearray([1]) * top
    good[0:2] = b'\0\0'
    for i in range(2, int(top ** .5) + 1):
        if good[i]:
            good[i * i::i] = bytes(len(range(i * i, top, i)))
    return [i for i in range(top) if good[i]]


PRIMES = sieve(100_000)


def visits_all(a, p):
    """Is a a primitive root of the prime p? One look for each prime divisor of p - 1, as in 2.3."""
    if a % p == 0:
        return False
    m, q = p - 1, 2
    while q * q <= m:
        if m % q == 0:
            if pow(a, (p - 1) // q, p) == 1:
                return False
            while m % q == 0:
                m //= q
        q += 1
    return m == 1 or pow(a, (p - 1) // m, p) != 1


def share(a=10):
    """The share of the good primes after each prime below 100000, 2 and 5 included in the count."""
    good, out = 0, []
    for i, p in enumerate(PRIMES, 1):
        good += visits_all(a, p) if p > 2 else 0
        out.append((p, good / i))
    return out


LOW = [p for p in PRIMES if p < 100 and p not in (2, 5)]
PERIOD = {p: order(10, p) for p in LOW}
GOOD = [p for p in LOW if PERIOD[p] == p - 1]


def tail(n):
    """The digits before the ring starts, and the length of the ring, from the remainders."""
    rest, seen = 1, {}
    while rest not in seen:
        seen[rest] = len(seen)
        rest = rest * 10 % n
    return seen[rest], len(seen) - seen[rest]


if __name__ == '__main__':
    assert REST == [1, 3, 2, 6, 4, 5, 1] and DIGITS == [1, 4, 2, 8, 5, 7] and way(3, 7) == REST[:6] == way(10, 7)
    assert 100 == 7 * 14 + 2
    assert divide(3, 7, 6)[1] == [4, 2, 8, 5, 7, 1] and divide(2, 7, 6)[1] == [2, 8, 5, 7, 1, 4]
    assert divide(1, 13, 6) == ([1, 10, 9, 12, 3, 4, 1], [0, 7, 6, 9, 2, 3]) and divide(2, 13, 6) == ([2, 7, 5, 11, 6, 8, 2], [1, 5, 3, 8, 4, 6])
    assert [order(10, n) for n in (3, 11, 37, 101, 7, 13, 17)] == [1, 2, 3, 4, 6, 6, 16]
    assert [divide(1, n, k)[1] for n, k in ((3, 1), (11, 2), (37, 3), (101, 4))] == [[3], [0, 9], [0, 2, 7], [0, 0, 9, 9]]
    assert divide(1, 17, 16)[1] == [0, 5, 8, 8, 2, 3, 5, 2, 9, 4, 1, 1, 7, 6, 4, 7]
    # the nines
    assert 999999 == 7 * 142857 == 27 * 7 * 11 * 13 * 37 and 99 == 9 * 11 and 999 == 27 * 37 and 9999 == 9 * 11 * 101 and 99999 == 9 * 41 * 271
    small = [p for p in PRIMES if p < 1000 and p not in (2, 5)]
    assert {k: [p for p in small if order(10, p) == k] for k in range(1, 7)} == {1: [3], 2: [11], 3: [37], 4: [101], 5: [41, 271], 6: [7, 13]}
    assert divide(1, 41, 5)[1] == [0, 2, 4, 3, 9] and divide(1, 271, 5)[1] == [0, 0, 3, 6, 9] and 99999 == 41 * 2439 == 271 * 369
    # tails
    assert divide(1, 12, 4) == ([1, 10, 4, 4, 4], [0, 8, 3, 3]) and tail(12) == (2, 1) and divide(1, 8, 3) == ([1, 2, 4, 0], [1, 2, 5]) and tail(6) == (1, 1)
    assert divide(1, 6, 3) == ([1, 4, 4, 4], [1, 6, 6]) and divide(1, 40, 3) == ([1, 10, 20, 0], [0, 2, 5]) and 40 == 2 ** 3 * 5 and 10 ** 6 == 7 * 142857 + 1
    for n in range(2, 400):
        m, a, b = n, 0, 0
        while m % 2 == 0:
            m, a = m // 2, a + 1
        while m % 5 == 0:
            m, b = m // 5, b + 1
        assert tail(n) == (max(a, b), order(10, m) if m > 1 else 1)
        if gcd(n, 10) == 1:
            assert (10 ** order(10, n) - 1) % n == 0
    # the good dials
    assert GOOD == [7, 17, 19, 23, 29, 47, 59, 61, 97] and len(LOW) == 23
    assert [p for p in PRIMES if visits_all(10, p) and p < 200] == GOOD + [109, 113, 131, 149, 167, 179, 181, 193]
    ten, two = share(10)[-1][1], share(2)[-1][1]
    assert len(PRIMES) == 9592 and round(100 * ten, 1) == 37.7 and round(100 * two, 1) == 37.6
    product = 1.0
    for p in PRIMES:
        product *= 1 - 1 / (p * (p - 1))
    assert round(product, 4) == .3740 or round(product, 5) == .37396
    assert all(pow(4, (p - 1) // 2, p) == 1 for p in PRIMES[1:500])
    # the questions
    assert order(10, 21) == 6 == order(10, 7) and order(10, 27) == 3 and 999 == 27 * 37 and tail(14) == (1, 6) and tail(75) == (2, 1)
    print('ok')
