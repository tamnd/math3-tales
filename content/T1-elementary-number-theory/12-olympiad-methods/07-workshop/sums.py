"""The numbers of the workshop of T1 Chapter 12: wheels that say no, a raisin, a trick with two numbers, puzzles, and a giant."""
from itertools import product
from math import gcd, isqrt

# the five riddles of the play: exponent, how many powers, the number
RIDDLES = {'A': (3, 2, 1732), 'B': (3, 3, 1003), 'C': (2, 2, 2027), 'D': (2, 3, 4007), 'E': (3, 3, 33)}
# the example of the first picture: is 21 a sum of two squares, on the wheel of 9
EXAMPLE = (2, 2, 21, 9)
WHEELS = range(2, 17)
GIANT = 2**729 + 1


def reach(k, count, m):
    """The places on the wheel of m that a sum of count k-th powers can reach."""
    return sorted({sum(t) % m for t in product({pow(x, k, m) for x in range(m)}, repeat=count)})


def noes(k, count, n, wheels=WHEELS):
    return [m for m in wheels if n % m not in reach(k, count, m)]


CASES = {name: noes(*riddle) for name, riddle in RIDDLES.items()}


def raisin(m):
    """The places of the doubling walk from 1 on a dial of m, the length of its tail and of its loop."""
    seen, v = [], 1
    while v not in seen:
        seen.append(v)
        v = 2 * v % m
    return seen, seen.index(v), len(seen) - seen.index(v)


DIALS = {m: raisin(m) for m in (7, 9, 10, 11, 12)}


def chain(k, length):
    """The numbers of the trick: k, its cube, and then k² times the last less the one before."""
    out = [k, k**3]
    while len(out) < length:
        out.append(k * k * out[-1] - out[-2])
    return out


CHAINS = {2: chain(2, 5), 3: chain(3, 4), 4: chain(4, 4), 5: chain(5, 3)}


def depth(p, n):
    k = 0
    while n % p == 0:
        n, k = n // p, k + 1
    return k


if __name__ == '__main__':
    assert CASES == {'A': [7, 9, 14], 'B': [9], 'C': [4, 8, 12, 16], 'D': [8, 16], 'E': []}
    assert noes(3, 3, 33, range(2, 80)) == [] and 8866128975287528**3 - 8778405442862239**3 - 2736111468807040**3 == 33
    assert [n % 7 for n in (1732,)] == [3] and reach(3, 2, 7) == [0, 1, 2, 5, 6]
    # the example is none of the five, and its wheel says nothing about the riddle with two squares
    assert noes(2, 2, 21)[0] == 9 and reach(2, 2, 9) == [0, 1, 2, 4, 5, 7, 8] and 21 % 9 == 3 and 9 not in CASES['C']
    assert reach(2, 3, 4) == [0, 1, 2, 3]  # for three squares the wheel of 4 has no gap
    # the raisin
    assert raisin(16)[0] == [1, 2, 4, 8, 0]
    assert DIALS[7] == ([1, 2, 4], 0, 3) and DIALS[9] == ([1, 2, 4, 8, 7, 5], 0, 6)
    assert {m: DIALS[m] for m in (10, 11, 12)} == {10: ([1, 2, 4, 8, 6], 1, 4), 11: ([1, 2, 4, 8, 5, 10, 9, 7, 3, 6], 0, 10), 12: ([1, 2, 4, 8], 2, 2)}
    assert raisin(13)[1:] == (0, 12) and raisin(16)[1:] == (4, 1) and all(raisin(m)[1] == depth(2, m) for m in range(2, 300))
    # the trick
    assert CHAINS == {2: [2, 8, 30, 112, 418], 3: [3, 27, 240, 2133], 4: [4, 64, 1020, 16256], 5: [5, 125, 3120]}
    for k in range(2, 12):
        c = chain(k, 9)
        assert all(-(-b // a) == k * k and a * a + b * b == k * k * (a * b + 1) for a, b in zip(c[:-1], c[1:], strict=True))
    # puzzles
    assert [n for n in range(1, 13) if (2**n - 1) % 5 == 0] == [4, 8, 12]
    assert depth(3, 2**27 + 1) == 4 and depth(3, 10**27 - 1) == 5
    assert (3**2 - 1) % 2 == 0 and (3**4 - 1) % 4 == 0 and not [n for n in range(3, 400, 2) if (3**n - 1) % n == 0]
    twins = [(1, 1), (1, 2), (2, 5), (5, 13), (13, 34)]
    assert all(x * x + y * y + 1 == 3 * x * y for x, y in twins)
    assert 1023 == 3 * 11 * 31 and depth(3, 63) == 2
    assert [n for n in range(1, 25) if pow(2, n, 11) == 1] == [10, 20] and [n for n in range(1, 11) if pow(2, n, 31) == 1] == [5, 10]
    assert {x**4 % 16 for x in range(16)} == {0, 1} and 2015 == 16 * 125 + 15 and 15 not in reach(4, 14, 16)
    assert [(x, isqrt(2**x + 1)) for x in range(1, 500) if isqrt(2**x + 1)**2 == 2**x + 1] == [(3, 3)]
    assert 513 == 3 * 171 and 171 == 9 * 19 and (2**171 + 1) % 513 == 0
    # the riddle of 1986: an odd square is 1 on the wheel of 8, and a difference of squares never stops at 2 on the wheel of 4
    assert {(2 * u + 1)**2 % 8 for u in range(8)} == {1} and {(w * w - u * u) % 4 for w in range(4) for u in range(4)} == {0, 1, 3}
    # the giant
    assert len(str(GIANT)) == 220 and GIANT % 10 == 3 and GIANT % 7 == 2 and depth(3, GIANT) == 7 and 729 == 3**6 and isqrt(GIANT)**2 != GIANT
    assert [2**n % 10 for n in range(1, 6)] == [2, 4, 8, 6, 2] and 729 % 4 == 1 and gcd(GIANT, 7) == 1
    print('ok')
