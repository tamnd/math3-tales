"""The numbers of P1 10.4: a bell for each large distance, two sums, sixteen products, and the binary digits of a number."""
import random
import runpy
from fractions import Fraction as F
from itertools import product
from math import comb, exp
from pathlib import Path

BOOK = runpy.run_path(str(Path(__file__).parent.with_name('02-lln-weak-law') / 'sums.py'))['BOOK']


def rings(night):
    """The crossings at which the bell rings: the share of heads is at least 1/10 away from 1/2, or |heads - tails| >= n/5."""
    d, r = 0, []
    for n, x in enumerate(night, 1):
        d += 2 * x - 1
        if 5 * abs(d) >= n:
            r.append(n)
    return r


def nights(count=1000, n=2000, start=1713):
    """The ringing crossings of so many nights with n crossings each, from a generator with a fixed start."""
    r = random.Random(start)
    return [rings([r.getrandbits(1) for _ in range(n)]) for _ in range(count)]


def later(all_nights, n):
    """How many nights have a ring after crossing n."""
    return sum(bool(x) and x[-1] > n for x in all_nights)


def chance(n):
    """The exact chance of a ring at crossing n."""
    return F(sum(comb(n, k) for k in range(n + 1) if 5 * abs(2 * k - n) >= n), 2 ** n)


def fourth(n):
    """The exact mean of the fourth power of heads minus tails after n throws."""
    return F(sum(comb(n, k) * (2 * k - n) ** 4 for k in range(n + 1)), 2 ** n)


def binary(p, q, n):
    """The first n binary digits of the fraction p/q."""
    r = []
    for _ in range(n):
        p *= 2
        r.append(p // q)
        p %= q
    return r


if __name__ == '__main__':
    b = rings(BOOK)
    print('rings of the logbook', len(b), b[-12:])
    a = nights()
    print([(n, later(a, n)) for n in (10, 50, 100, 200, 300, 500, 1000)], 'mean number', sum(map(len, a)) / 1000, 'latest', max(x[-1] for x in a))
    s = 0.0
    for n in range(1, 1501):
        s += float(chance(n))
    print('exact mean number of rings', s, float(chance(100)), float(chance(1000)))
    assert all(fourth(n) == 3 * n * n - 2 * n for n in range(1, 40))
    four = [(x, len({x.count(i) % 2 for i in (0, 1)} | {0}) == 1) for x in product((0, 1), repeat=4)]
    assert (len(four), sum(ok for _, ok in four)) == (16, 8) and fourth(2) == 8
    for e in (1, 2):
        print(e, [round(sum(1 / k ** e for k in range(1, 10 ** j + 1)), 3) for j in range(1, 6)])
    print('Hoeffding', 2 / (exp(.02) - 1), 'fourth', 1875 * 1.644934)
    print(binary(1, 3, 12), binary(1, 4, 12), binary(1, 7, 12), binary(1, 5, 12))
    print('ok')
