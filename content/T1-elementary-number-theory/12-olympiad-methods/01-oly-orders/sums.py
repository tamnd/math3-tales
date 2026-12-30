"""The numbers of T1 12.1: guests, buns and the walk of 2 on the dial of a prime."""
from math import gcd

GUESTS = list(range(2, 11))
BUNS = [2**n - 1 for n in GUESTS]
LEFT = [b % n for b, n in zip(BUNS, GUESTS, strict=True)]


def walk(p, a=2):
    """The places of 1, a, a^2, ... on the dial of p, up to the first return to 1."""
    out, x = [1], a % p
    while x != 1:
        out.append(x)
        x = x * a % p
    return out


def order(p, a=2):
    return len(walk(p, a))


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5) + 1))


def first_prime(n):
    return next(d for d in range(2, n + 1) if n % d == 0)


DIALS = (3, 5, 7)
ORDERS = [(p, order(p)) for p in (3, 5, 7, 11, 13, 17, 31, 73)]
TRIALS = [k for k in range(1, 46) if k % 11 == 1 and k > 1]
GROW = [(a, a - 1) for a in range(2, 7)]

if __name__ == '__main__':
    assert BUNS == [3, 7, 15, 31, 63, 127, 255, 511, 1023] and LEFT == [1, 1, 3, 1, 3, 1, 7, 7, 3]
    assert (2**11 - 1, 2**12 - 1, (2**12 - 1) % 12, 2**15 - 1, 2**35 - 1) == (2047, 4095, 3, 32767, 34359738367)
    assert len(str(2**77 - 1)) == 24
    assert [walk(p) for p in DIALS] == [[1, 2], [1, 2, 4, 3], [1, 2, 4]]
    assert ORDERS == [(3, 2), (5, 4), (7, 3), (11, 10), (13, 12), (17, 8), (31, 5), (73, 9)]
    assert 2**21 - 1 == 2097151 == 7 * 299593 and 21 % order(3) and not 21 % order(7)
    # no number up to 3000 divides 2^n - 1, and with another base the first prime divides a - 1
    assert not [n for n in range(2, 3000) if pow(2, n, n) == 1]
    for a in range(2, 20):
        for n in range(2, 600):
            if pow(a, n, n) == 1 % n:
                assert (a - 1) % first_prime(n) == 0
    # with the plus sign the first prime is 3
    plus = [n for n in range(2, 3000) if (pow(2, n, n) + 1) % n == 0]
    assert plus[:3] == [3, 9, 27] and all(first_prime(n) == 3 for n in plus) and 2**9 + 1 == 513 == 9 * 57
    # the back-at-1 steps are the multiples of the order, and the order divides p - 1
    for p in filter(is_prime, range(3, 200)):
        d = order(p)
        assert (p - 1) % d == 0 and d < p and all((pow(2, n, p) == 1) == (n % d == 0) for n in range(1, 400))
    assert (3**2 - 1, 4**3 - 1, 5**2 - 1, 6**5 - 1) == (8, 63, 24, 7775) and 7775 == 5 * 1555 and (4**15 - 1) % 15 == 3
    assert not [n for n in (2, 3, 4) if (6**n - 1) % n == 0]
    assert TRIALS == [12, 23, 34, 45] and [k for k in TRIALS if is_prime(k)] == [23] and 23 * 89 == 2047 and 45**2 < 2047 < 46**2
    # the questions: 91 guests, dough that grows three times, 8191
    assert first_prime(91) == 7 and 91 % 3 == 1 and not [n for n in range(3, 2000, 2) if pow(3, n, n) == 1]
    tries = [k for k in range(14, 91, 13)]
    assert tries == [14, 27, 40, 53, 66, 79] and [k for k in tries if is_prime(k)] == [53, 79] and is_prime(8191) and 90**2 < 8191 < 91**2
    # the history note on 641
    line = [k for k in range(65, 642, 64) if is_prime(k)]
    assert line == [193, 257, 449, 577, 641] and [q for q in line if (2**32 + 1) % q == 0] == [641] and order(641) == 64 and gcd(64, 640) == 64
    assert 2**32 + 1 == 4294967297 == 641 * 6700417 and 511 == 7 * 73
    print('ok')
