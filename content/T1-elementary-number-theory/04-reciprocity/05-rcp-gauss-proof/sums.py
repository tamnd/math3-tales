"""T1 4.5: the chord to the power q. A stick has q notches, one for each bracket; sticks that are turns of each other make a bundle."""
from cmath import exp, pi
from itertools import product
from math import gcd, prod


def primes(bound):
    return [p for p in range(2, bound) if all(p % d for d in range(2, int(p ** .5) + 1))]


def sign(a, p):
    return 0 if a % p == 0 else 1 if a % p in {x * x % p for x in range(1, p)} else -1


def star(p):
    """p with the sign that belongs to it: 5, -7, -11, 13, ..."""
    return sign(-1, p) * p


def turns(stick):
    return {stick[k:] + stick[:k] for k in range(len(stick))}


def bundles(p, q):
    """All sticks with q notches 1 to p-1, tied in bundles of turns."""
    return {min(turns(s)): turns(s) for s in product(range(1, p), repeat=q)}


def power(p, q):
    """The chord of p to the power q as the numbers in front of the arrows 1, z, ..., z^(p-1), only with whole numbers."""
    out = [1] + [0] * (p - 1)
    for _ in range(q):
        new = [0] * p
        for i, c in enumerate(out):
            for a in range(1, p):
                new[(i + a) % p] += c * sign(a, p)
        out = new
    return out


CHECK = [(q, sign(7, q), sign(-7, q), sign(q, 7)) for q in (3, 5, 11, 13)]

if __name__ == '__main__':
    b = bundles(5, 3)
    sizes = [len(v) for v in b.values()]
    assert 4 ** 3 == 64 and sizes.count(3) == 20 and sizes.count(1) == 4 and len(sizes) == 24
    singles = [0] * 5
    for a in range(1, 5):
        singles[3 * a % 5] += sign(a, 5) ** 3
    assert singles == [0, -1, 1, 1, -1]
    rest = [0] * 5
    for key, v in b.items():
        if len(v) == 3:
            rest[sum(key) % 5] += prod(sign(a, 5) for a in key)
    assert [s + 3 * r for s, r in zip(singles, rest, strict=True)] == power(5, 3)
    z = [exp(2j * pi * k / 5) for k in range(5)]
    g = 5 ** .5
    assert abs(sum(c * w for c, w in zip(power(5, 3), z, strict=True)) - 5 * g) < 1e-9 and abs(sum(c * w for c, w in zip(rest, z, strict=True)) - 2 * g) < 1e-9
    assert 5 * 5 == -5 + 3 * 10 and 5 * (5 + 1) == 30 and sign(5, 3) == sign(3, 5) == -1
    # a stick with four notches can come back after two turns
    assert len(turns((1, 2, 1, 2))) == 2 and sum(len(turns(s)) == 2 for s in product((1, 2), repeat=4)) == 2
    assert all(len(turns(s)) in (1, 5) for s in product((1, 2, 3), repeat=5)) and (1 + 1) ** 4 == 1 + 4 + 6 + 4 + 1
    assert CHECK == [(3, 1, -1, -1), (5, -1, -1, -1), (11, -1, 1, 1), (13, -1, -1, -1)] and -7 % 11 == 4 and 11 % 7 == 4
    odd = primes(60)[1:]
    for p in odd:
        for q in odd:
            if p != q:
                assert gcd(2 * star(p), q) == 1 and sign(star(p), q) == sign(q, p)
                assert (star(p) ** ((q - 1) // 2) - sign(star(p), q)) % q == 0
                assert (sign(p, q) == sign(q, p)) == (not p % 4 == q % 4 == 3)
    for p, q in ((3, 5), (5, 3), (5, 7), (7, 3), (7, 5), (7, 11), (11, 7), (13, 5)):
        single = [0] * p
        for a in range(1, p):
            single[q * a % p] += sign(a, p)
        assert single == [sign(q, p) * sign(a, p) for a in range(p)]
        assert all((x - y) % q == 0 for x, y in zip(power(p, q), single, strict=True))
    # seven notches for the chord of 3
    b = bundles(3, 7)
    assert 2 ** 7 == 128 and len(b) == 2 + 18 and 126 == 7 * 18 and (-3) ** 3 == -27 == 1 - 28 and -3 % 7 == 4 and sign(-3, 7) == sign(7, 3) == 1
    assert power(3, 7)[1] - power(3, 7)[0] == -27 and power(3, 7)[2] - power(3, 7)[0] == 27 and 5 * (5 - 1) % 3 != 0
    # the questions at the end
    b = bundles(3, 5)
    assert len(b) == 2 + 6 and star(3) == -3 and (-3) ** 2 == 9 and 9 % 5 == 4 and sign(-3, 5) == sign(5, 3) == -1 and 2 ** 5 == 32
    assert star(13) == 13 and star(19) == -19 and star(29) == 29
    print('ok')
