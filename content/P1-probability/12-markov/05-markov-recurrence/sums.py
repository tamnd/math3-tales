"""The numbers of tale 12.5: a moth that flies from lamp to lamp by a fair coin."""
import random
from fractions import Fraction
from itertools import product
from math import comb

HALF = Fraction(1, 2)


def reach(n):
    """The chances to get to lamp n before home, from the lamps 0 to n."""
    return [Fraction(i, n) for i in range(n + 1)]


def flights(n):
    """The mean number of flights until home or lamp n, from the lamps 0 to n."""
    return [i * (n - i) for i in range(n + 1)]


def street(n):
    """The chance to be at home after 2n flights on the street."""
    return Fraction(comb(2 * n, n), 4**n)


def triples(n):
    """The sum over k of comb(n, k)^2 comb(2k, k)."""
    return sum(comb(n, k) ** 2 * comb(2 * k, k) for k in range(n + 1))


def space(n):
    """The chance to be at home after 2n flights in space, with six directions."""
    return Fraction(comb(2 * n, n) * triples(n), 36**n)


def lists(size):
    """The chances for 0, 2, 4, ..., 2 size flights in decimals: street, net and space."""
    a, b, before = [1.0], [1.0], 0.0
    for n in range(size):
        a.append(a[-1] * (2 * n + 1) / (2 * n + 2))
        now = ((10 * n * n + 10 * n + 3) * b[-1] - n * n * before) / (9 * (n + 1) ** 2)
        before = b[-1]
        b.append(now)
    return a, [x * x for x in a], [x * y for x, y in zip(a, b, strict=True)]


def missing(u):
    """The chance that the moth has not come back yet after 0, 2, 4, ... flights, from the chances to be at home."""
    out, size = [1.0], len(u)
    for n in range(1, size):
        out.append(1 - sum(out[m] * u[n - m] for m in range(n)))
    return out


SIZE = 5000
LISTS = lists(SIZE)
MARKS = (5, 50, 500, 5000)
VISITS = [[sum(u[1:m + 1]) for m in MARKS] for u in LISTS]
STREET_MISSING = [LISTS[0][m] for m in (1, *MARKS)]


def walk(seed, steps):
    r = random.Random(seed)
    path = [0]
    for _ in range(steps):
        path.append(path[-1] + r.choice((1, -1)))
    return path


SEED, STEPS = 7, 200
WALK = walk(SEED, STEPS)
BACK = [n for n, x in enumerate(WALK) if n and x == 0]

if __name__ == '__main__':
    for n in (4, 10, 100, 1000):
        h, k = reach(n), flights(n)
        assert (h[0], h[n], k[0], k[n]) == (0, 1, 0, 0)
        assert all(h[i] == HALF * h[i - 1] + HALF * h[i + 1] for i in range(1, n))
        assert all(k[i] == 1 + HALF * k[i - 1] + HALF * k[i + 1] for i in range(1, n))
        assert h[1] == Fraction(1, n) and k[1] == n - 1
    assert reach(4)[1:4] == [Fraction(1, 4), HALF, Fraction(3, 4)] and flights(4) == [0, 3, 4, 3, 0]
    # All flights, one after the other: street, net and space, and the two coins for the net.
    line = [(1,), (-1,)]
    net = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    air = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    for steps, rule, most in ((line, street, 5), (net, lambda n: street(n) ** 2, 4), (air, space, 3)):
        for n in range(1, most + 1):
            home = sum(all(sum(c) == 0 for c in zip(*way, strict=True)) for way in product(steps, repeat=2 * n))
            assert rule(n) == Fraction(home, len(steps) ** (2 * n)), (n, home)
    coins = {(1, 1): (1, 0), (-1, -1): (-1, 0), (1, -1): (0, 1), (-1, 1): (0, -1)}
    assert all(x + y == u and x - y == v for (u, v), (x, y) in coins.items())
    assert [street(n) for n in (1, 2, 3)] == [HALF, Fraction(3, 8), Fraction(5, 16)]
    assert [street(n) ** 2 for n in (1, 2, 3)] == [Fraction(1, 4), Fraction(9, 64), Fraction(25, 256)]
    assert [space(n) for n in (1, 2)] == [Fraction(1, 6), Fraction(5, 72)]
    for n in (1, 2, 3, 10, 60):
        assert all(abs(u[n] - float(x)) < 1e-12 for u, x in zip(LISTS, (street(n), street(n) ** 2, space(n)), strict=True))
        assert 4 * n * street(n) ** 2 >= 1
    ways = [w for w in product('LR', repeat=4) if w.count('L') == 2]
    assert [''.join(w) for w in ways] == ['LLRR', 'LRLR', 'LRRL', 'RLLR', 'RLRL', 'RRLL']
    assert [n for n in range(1, 40) if sum(LISTS[0][1:n + 1]) <= 3.15][-1] * 2 == 24     # where the line of the street leaves figure 5
    # First returns on the street: not back after 2n flights has the same chance as being at home after 2n flights.
    gone = missing(LISTS[0][:400])
    assert all(abs(x - y) < 1e-9 for x, y in zip(gone, LISTS[0][:400], strict=True))
    lost = [missing(u[:1001])[-1] for u in LISTS[1:]]
    print('street, not back after 2, 10, 100, 1000, 10000 flights:', [round(x, 4) for x in STREET_MISSING])
    print('net and space, not back after 2000 flights:', lost)
    for name, v in zip(('street', 'net', 'space'), VISITS, strict=True):
        print(name, 'mean returns within 10, 100, 1000, 10000 flights:', [round(x, 3) for x in v])
    f = 0.340537
    print('space: f/(1-f) =', round(f / (1 - f), 4), ' rest after 10000:', round(f / (1 - f) - VISITS[2][-1], 4))
    print('walk', max(WALK), min(WALK), BACK)
    print('ok')
