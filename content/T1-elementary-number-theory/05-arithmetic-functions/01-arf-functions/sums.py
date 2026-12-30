"""The numbers of T1 5.1: the answers of the counters for 12, 360, 361 and the numbers beside them."""
from math import gcd, log

LIMIT = 2000


def primes_in(n):
    """The suitcase of n: its primes with their multiplicity, from the smallest one up."""
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def tau(n):
    return len(divisors(n))


def sigma(n, k=1):
    return sum(d ** k for d in divisors(n))


def phi(n):
    return sum(gcd(k, n) == 1 for k in range(1, n + 1))


def small_omega(n):
    return len(set(primes_in(n)))


def big_omega(n):
    return len(primes_in(n))


def mu(n):
    return 0 if small_omega(n) < big_omega(n) else (-1) ** big_omega(n)


def liouville(n):
    return (-1) ** big_omega(n)


def mangoldt(n):
    return log(primes_in(n)[0]) if small_omega(n) == 1 else 0.0


RANGE = range(349, 372)
BARS = {n: tau(n) for n in RANGE}

if __name__ == '__main__':
    assert primes_in(360) == [2, 2, 2, 3, 3, 5] and primes_in(361) == [19, 19] and primes_in(1) == []
    assert divisors(12) == [1, 2, 3, 4, 6, 12] and [tau(12), sigma(12), phi(12)] == [6, 28, 4] and sigma(12, 2) == 210
    assert [tau(360), sigma(360), phi(360), small_omega(360), big_omega(360), mu(360), liouville(360), mangoldt(360)] == [24, 1170, 96, 3, 6, 0, 1, 0]
    assert [small_omega(12), big_omega(12), mu(12), liouville(12), mangoldt(12)] == [2, 3, 0, -1, 0]
    assert divisors(361) == [1, 19, 361] and tau(400) == 15 and tau(5040) == 60 and [d for d in range(1, 13) if 5040 % d] == [11] and 5038 % 11 == 0
    assert primes_in(359) == [359] and primes_in(364) == [2, 2, 7, 13] and tau(64) == 7 and tau(30) == 8 and sigma(12) - 12 == 16
    assert [5 * k % 12 or 12 for k in range(1, 13)] == [5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7, 12] and {4 * k % 12 or 12 for k in range(1, 13)} == {4, 8, 12}
    assert all((len({s * k % 12 for k in range(12)}) == 12) == (gcd(s, 12) == 1) for s in range(1, 13))
    assert [tau(n) for n in (358, 359, 361, 364)] == [4, 2, 3, 12]
    assert all(tau(n) < 24 for n in range(1, 360))  # the record of 360
    assert [n for n in RANGE if BARS[n] == 2] == [349, 353, 359, 367] and max(BARS.values()) == 24
    assert [k for k in range(1, 13) if gcd(k, 12) == 1] == [1, 5, 7, 11] and gcd(8, 9) == 1 and phi(1) == 1
    assert mu(30) == -1 and mu(6) == 1 and mu(1) == 1 and sum(mu(n) == 0 for n in range(1, 101)) == 39
    assert len([d for d in divisors(360) if d * d <= 360]) == 12 and 18 * 20 == 360
    # the general claims, checked up to LIMIT
    for n in range(1, LIMIT + 1):
        case, count = primes_in(n), 1
        for p in set(case):
            count *= case.count(p) + 1
        assert count == tau(n)
        assert (small_omega(n) == big_omega(n)) == all(n % (k * k) for k in range(2, 45))
        assert abs(sum(mangoldt(d) for d in divisors(n)) - log(n)) < 1e-9
        assert (tau(n) % 2 == 1) == (round(n ** .5) ** 2 == n)
    # the questions at the end
    assert primes_in(175) == [5, 5, 7] and tau(175) == tau(12) and mu(175) == mu(12) and phi(175) == 120 and sigma(175) == 248
    assert tau(361 * 2) == tau(361 * 5) == 6 and tau(19 ** 3) == 4
