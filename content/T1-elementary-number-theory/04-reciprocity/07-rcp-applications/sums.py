"""T1 4.7: the primes that divide n^2 + 1, n^2 + n + 1 and n^3 - 2, and what the Fermat numbers say to a 3."""


def primes(bound):
    sieve = bytearray([1]) * bound
    sieve[:2] = b'\0\0'
    for p in range(2, int(bound ** .5) + 1):
        if sieve[p]:
            sieve[p * p::p] = bytes(len(range(p * p, bound, p)))
    return [p for p in range(bound) if sieve[p]]


def factors(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    return out + [n] if n > 1 else out


def sign(a, p):
    return 0 if a % p == 0 else 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def comes(p, f):
    """Does p divide f(n) for some n? The n from 0 to p - 1 are enough."""
    return any(f(n) % p == 0 for n in range(p))


def first(n):
    return n * n + 1


def second(n):
    return n * n + n + 1


def cube(n):
    return n ** 3 - 2


BOOK = [(n, first(n), factors(first(n))) for n in range(1, 14)]
P = primes(400)

if __name__ == '__main__':
    assert [v for _, v, _ in BOOK] == [2, 5, 10, 17, 26, 37, 50, 65, 82, 101, 122, 145, 170]
    assert sorted({p for _, _, f in BOOK for p in f}) == [2, 5, 13, 17, 29, 37, 41, 61, 101] and first(23) == 530 == 10 * 53
    assert [first(n) % 11 for n in range(11)] == [1, 2, 5, 10, 6, 4, 4, 6, 10, 5, 2] and first(5) == 26 == 2 * 13
    assert [first(n) % 7 for n in range(7)] == [1, 2, 5, 3, 3, 5, 2]
    for p in P[1:]:
        assert comes(p, first) == (p % 4 == 1) == (sign(-1, p) == 1)
        assert comes(p, second) == (p == 3 or p % 3 == 1) == (sign(-3, p) >= 0)
        assert comes(p, lambda n: n * n - 2) == (p % 8 in (1, 7))
        if p > 3:
            assert sign(-3, p) == sign(p, 3) and sign(-3, p) == sign(-1, p) * sign(3, p)
    # n^2 - a: whether p comes depends only on what p leaves on division by 4a
    for a in range(2, 13):
        seen = {}
        for p in P[1:]:
            if a % p:
                assert seen.setdefault(p % (4 * a), comes(p, lambda n, a=a: n * n - a)) == comes(p, lambda n, a=a: n * n - a)
    assert [second(n) for n in range(1, 12)] == [3, 7, 13, 21, 31, 43, 57, 73, 91, 111, 133]
    assert sorted({p for n in range(1, 12) for p in factors(second(n))}) == [3, 7, 13, 19, 31, 37, 43, 73]
    assert all(4 * second(n) == (2 * n + 1) ** 2 + 3 and second(n) % 2 for n in range(200)) and not comes(2, second) and comes(2, first)
    assert [(p, sign(-1, p), sign(3, p), sign(-3, p), p % 3) for p in (5, 7, 11, 13, 17, 19)] == [
        (5, 1, -1, -1, 2), (7, -1, -1, 1, 1), (11, -1, 1, -1, 2), (13, 1, 1, 1, 1), (17, 1, -1, -1, 2), (19, -1, -1, 1, 1)]
    assert second(21) == 463 and factors(463) == [463] and 7 * 13 == 91 and second(273) == 74803 and factors(74803) == [19, 31, 127]
    # the door with the cube
    ones = [p for p in P if p % 3 == 1]
    assert all(comes(p, cube) for p in P if p % 3 != 1) and [p for p in ones if p < 160 and comes(p, cube)] == [31, 43, 109, 127, 157]
    for p in ones:
        assert comes(p, cube) == any(p == a * a + 27 * b * b for a in range(1, 21) for b in range(1, 5))
    assert [n ** 3 % 7 for n in range(7)] == [0, 1, 1, 6, 1, 6, 6] and 4 ** 3 - 2 == 62 == 2 * 31 and (31, 43) == (4 + 27, 16 + 27)
    # the numbers 2^(2^m) + 1 are values at the first door
    F = [2 ** 2 ** m + 1 for m in range(6)]
    assert F == [3, 5, 17, 257, 65537, 4294967297] and first(65536) == F[5] and all(factors(v) == [v] for v in F[:5])
    assert all(v % 4 == 1 and v % 3 == 2 for v in F[1:])
    assert [pow(3, 2 ** k, 17) for k in range(4)] == [3, 9, 13, 16] and pow(3, 2 ** 31, F[5]) == 10324303
    assert F[5] == 641 * 6700417 and 641 % 4 == 6700417 % 4 == 1 and first(16) == 257 and first(1) == 2
    # the questions at the end
    assert 7 % 36 == 43 % 36 and comes(43, cube) and not comes(7, cube) and 11 % 7 == 4 == (2 * 5 + 1) % 7
    assert 21 * 21 + 21 + 1 == 463
    assert first(27) == 730 == 10 * 73 and 73 % 4 == 1 and 73 % 3 == 1 and second(8) == 73
    assert [n for n in range(23) if (n * n - 2) % 23 == 0] == [5, 18] and [n * n % 5 for n in range(5)] == [0, 1, 4, 4, 1]
    assert 4 * (6 * 6 + 6 - 1) == 13 * 13 - 5
    for p in P[1:]:
        assert comes(p, lambda n: n * n + n - 1) == (p == 5 or p % 5 in (1, 4))
    assert [n * n + n - 1 for n in range(1, 9)] == [1, 5, 11, 19, 29, 41, 55, 71]
    print('ok')
