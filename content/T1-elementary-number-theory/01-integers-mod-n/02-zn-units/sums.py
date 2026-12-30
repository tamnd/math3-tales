"""The sums of T1 1.2. The pictures take their numbers from here."""
from math import gcd, prod


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


def inverse(a, n):
    """The b with a b = 1 at n, by trying all, and None if there is none."""
    found = [b for b in range(1, n) if a * b % n == 1]
    assert len(found) <= 1
    return found[0] if found else None


def hooks(a, n=12):
    """hooks(a)[k] is the hook of ticket k under the rule: times a."""
    return [a * k % n for k in range(n)]


def heaps(a, n=12):
    """For each hook the tickets that hang there."""
    to = hooks(a, n)
    return [[k for k in range(n) if to[k] == h] for h in range(n)]


def orbit(a, n=12):
    """The hooks that one visits from 0 by steps of a, until one is back at 0."""
    out = [0]
    while True:
        x = (out[-1] + a) % n
        if x == 0:
            return out
        out.append(x)


PHI = {n: len(units(n)) for n in range(2, 31)}
PAIRS = sorted({tuple(sorted((a, inverse(a, 20)))) for a in units(20)})

if __name__ == '__main__':
    assert hooks(5) == [0, 5, 10, 3, 8, 1, 6, 11, 4, 9, 2, 7]
    assert all(5 * hooks(5)[k] % 12 == k for k in range(12))
    assert [h for h in range(12) if heaps(4)[h]] == [0, 4, 8] and heaps(4)[8] == [2, 5, 8, 11]
    assert units(12) == [1, 5, 7, 11]
    assert len(orbit(5)) == 12 and orbit(4) == [0, 4, 8] and orbit(3) == [0, 3, 6, 9]
    for n in range(2, 200):
        for a in range(1, n):
            one, zero = inverse(a, n) is not None, any(a * b % n == 0 for b in range(1, n))
            assert one != zero and one == (gcd(a, n) == 1)
            assert one == (len(orbit(a, n)) == n)
        assert all(pow(a, len(units(n)), n) == 1 for a in units(n))
        P = prod(units(n)) % n
        assert P == 0 or gcd(P, n) == 1
    assert PAIRS == [(1, 1), (3, 7), (9, 9), (11, 11), (13, 17), (19, 19)]
    assert [5 * a % 12 for a in units(12)] == [5, 1, 11, 7]
    assert [PHI[n] for n in (7, 8, 10, 12, 20, 29, 30)] == [6, 4, 4, 4, 8, 28, 8]
    assert units(30) == [1, 7, 11, 13, 17, 19, 23, 29]
    assert 2026 == 8 * 253 + 2 and pow(7, 2026, 30) == 19
    assert [pow(7, k, 30) for k in range(1, 5)] == [7, 19, 13, 1]
    assert [pow(2, k, 12) for k in range(1, 6)] == [2, 4, 8, 4, 8] and 49 % 12 == 1
    assert [7 * k % 12 for k in range(12)] == [0, 7, 2, 9, 4, 11, 6, 1, 8, 3, 10, 5]
    # the three questions
    assert inverse(7, 10) == 3 and inverse(4, 9) == 7 and inverse(6, 9) is None
    assert pow(3, 402, 20) == 9 and units(20) and 402 == 8 * 50 + 2
    assert 9 * 3 % 26 == 1 and 13 * 2 % 26 == 0
    print('ok')
