"""T1 4.6: the symbol for a bottom that is not prime. It keeps the law, a no is certain, a yes is not."""
from math import gcd, prod


def primes(bound):
    return [p for p in range(2, bound) if all(p % d for d in range(2, int(p ** .5) + 1))]


def factors(n):
    out, d = [], 2
    while n > 1:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    return out


def sign(a, p):
    return 0 if a % p == 0 else 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def jacobi(a, n):
    """By the definition, with the prime factors of n."""
    return prod(sign(a, p) for p in factors(n))


def quick(a, n):
    """By the law, without a factor. Gives the sign and the pairs (top, bottom) that were met."""
    a, t, seen = a % n, 1, [(a % n, n)]
    while a:
        while a % 2 == 0:
            a //= 2
            t = -t if n % 8 in (3, 5) else t
        t = -t if a % 4 == n % 4 == 3 else t
        a, n = n % a, a
        seen.append((a, n))
    return (t if n == 1 else 0), seen


def squares(n):
    return sorted({x * x % n for x in range(1, n) if gcd(x, n) == 1})


UNITS = [a for a in range(1, 15) if gcd(a, 15) == 1]
ROWS = [(a, sign(a, 3), sign(a, 5), jacobi(a, 15), a in squares(15)) for a in UNITS]
CATCH = [(a, jacobi(a, 15), pow(a, 7, 15)) for a in (2, 4, 7, 14)]
QUARTERS = {(s, t): sum(1 for a in range(1, 893) if (sign(a, 19), sign(a, 47)) == (s, t)) for s in (1, -1) for t in (1, -1)}

if __name__ == '__main__':
    assert ROWS == [(1, 1, 1, 1, True), (2, -1, -1, 1, False), (4, 1, 1, 1, True), (7, 1, -1, -1, False), (8, -1, -1, 1, False),
                    (11, -1, 1, -1, False), (13, 1, -1, -1, False), (14, -1, 1, -1, False)]
    assert squares(15) == [1, 4] and jacobi(6, 15) == 0
    assert (jacobi(77, 15), jacobi(15, 77), 77 % 15) == (1, 1, 2) and [p % 4 for p in (7, 11, 3, 5)] == [3, 3, 3, 1] and 77 % 4 == 1 and 15 % 4 == 3
    t, seen = quick(1001, 9907)
    assert (7 % 3, 7 % 5, 7 * 7 % 15) == (1, 2, 4) and 1001 == 8 * 125 + 1 and 29 == 8 * 3 + 5 and 893 == 8 * 111 + 5 and 9907 < 100 ** 2
    assert t == -1 == sign(1001, 9907) and 9907 in primes(10000) and [x for x, _ in seen][:6] == [1001, 898, 103, 37, 29, 8]
    assert 9907 % 1001 == 898 == 2 * 449 and 1001 % 449 == 103 and 449 % 103 == 37 and 103 % 37 == 29 and 37 % 29 == 8 and (1001 % 8, 29 % 8) == (1, 5)
    assert [n % 4 for n in (1001, 449, 103, 37, 29)] == [1, 1, 3, 1, 1] and 1001 == 7 * 11 * 13
    odd = range(3, 200, 2)
    for n in odd:
        assert jacobi(2, n) == (1 if n % 8 in (1, 7) else -1)
        for m in range(1, 200, 2):
            assert quick(m, n)[0] == jacobi(m, n)
            if gcd(m, n) == 1 and m > 1:
                assert jacobi(m, n) * jacobi(n, m) == (-1 if m % 4 == n % 4 == 3 else 1)
                a, b = (sum(p % 4 == 3 for p in factors(v)) for v in (m, n))
                assert (a * b % 2 == 1) == (m % 4 == n % 4 == 3) and (a % 2 == 1) == (m % 4 == 3)
        assert all(jacobi(a, n) == 1 for a in squares(n))
    assert CATCH == [(2, 1, 8), (4, 1, 4), (7, -1, 13), (14, -1, 14)]
    assert 893 == 19 * 47 and jacobi(2, 893) == -1 and pow(2, 446, 893) == 747 and set(QUARTERS.values()) == {207} and 4 * 207 == 18 * 46 == 828
    # at least half of the numbers without a common factor expose an odd number that is not prime
    for n in odd:
        if n not in primes(200):
            units = [a for a in range(1, n) if gcd(a, n) == 1]
            assert 2 * sum(pow(a, (n - 1) // 2, n) != jacobi(a, n) % n for a in units) >= len(units)
    # the questions at the end
    assert jacobi(2, 21) == -1 and jacobi(5, 21) == 1 and 5 not in squares(21) and jacobi(2, 9) == 1 and 2 not in squares(9) and squares(9) == [1, 4, 7]
    assert quick(21, 55)[0] == -1 == jacobi(21, 55) and 55 % 21 == 13 and 21 % 13 == 8 and 13 % 8 == 5
    assert pow(2, 10, 21) == 16
    print('ok')
