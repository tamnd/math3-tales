"""The numbers of the workshop of T1 Chapter 10: the lantern with less oil, three bowls, paper strips and the puzzles."""
from bisect import bisect_right
from math import comb, factorial, isqrt, log

TOP = 1_300_000
_sieve = bytearray([1]) * (TOP + 1)
_sieve[0] = _sieve[1] = 0
for _d in range(2, isqrt(TOP) + 1):
    if _sieve[_d]:
        _sieve[_d * _d::_d] = bytes(len(range(_d * _d, TOP + 1, _d)))
PRIMES = [p for p in range(TOP + 1) if _sieve[p]]
FIRST = PRIMES[:10]


def after(n):
    """The first house behind stone n."""
    return PRIMES[bisect_right(PRIMES, n)]


def reach(n, part):
    """The last stone with light, if the lantern has oil for one part-th of the way so far."""
    return n + n // part


def far(n, part):
    """The farthest house in the light, or None."""
    p = PRIMES[bisect_right(PRIMES, reach(n, part)) - 1]
    return p if p > n else None


def walk(n, part, end):
    """The houses where one fills the lantern, from house n until one is beyond stone end."""
    out = [n]
    while out[-1] <= end:
        out.append(far(out[-1], part))
    return out


def dark(part, end):
    """The houses up to end at which the light goes out before the next house."""
    return [p for p in PRIMES if p <= end and after(p) > reach(p, part)]


def theta(n):
    return sum(log(p) for p in PRIMES[:bisect_right(PRIMES, n)])


def psi(n):
    return sum(log(p) * int(log(n) / log(p) + 1e-9) for p in PRIMES[:bisect_right(PRIMES, n)])


def often(p, n):
    """How often the prime p is in n."""
    k = 0
    while n % p == 0:
        n, k = n // p, k + 1
    return k


def parts(n):
    """The prime factors of n."""
    out = []
    for p in PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            out.append(p)
            n //= p
    return out + [n] * (n > 1)


# the first hundred digits of e, and six more
CARD = 2718281828459045235360287471352662497757247093699959574966967627724076630353547594571382178525166433

FILLINGS = {1: 4, 2: 6, 4: 10, 10: 25}
GIFT = {'stones': [1 / m for m in range(2, 12)], 'houses': [1 / p for p in FIRST], 'squares': [1 / m ** 2 for m in range(2, 12)]}

if __name__ == '__main__':
    M = 10 ** 6
    # the road on the table
    assert walk(2, 1, 150) == [2, 3, 5, 7, 13, 23, 43, 83, 163] and [p for p in PRIMES if p <= 163][-2:] == [157, 163]
    assert dark(1, M) == [] and dark(2, M) == [3, 7] and dark(4, M) == [2, 3, 5, 7, 13, 23]
    assert len(dark(10, M)) == 14 and dark(10, M)[-1] == 113
    assert reach(113, 10) == 124 and after(113) == 127 and reach(7, 2) == 10 and after(7) == 11 and reach(23, 4) == 28 and after(23) == 29
    assert {part: len(walk(127, part, 1000)) - 1 for part in FILLINGS} == FILLINGS
    # the farthest house is never a bad choice: compare with all other ways
    for part in FILLINGS:
        spots, steps = {127}, 0
        while max(spots) <= 1000:
            spots = {q for p in spots for q in PRIMES[:400] if p < q <= reach(p, part)}
            steps += 1
        assert steps == FILLINGS[part]
    # the bowls, in cups and in grams
    assert {k: round(sum(v), 2) for k, v in GIFT.items()} == {'stones': 2.02, 'houses': 1.53, 'squares': .56}
    assert [round(200 * x) for x in GIFT['stones'][:5]] == [100, 67, 50, 40, 33] and round(200 * sum(GIFT['stones'][5:])) == 114
    assert [round(200 * x) for x in GIFT['houses'][:5]] == [100, 67, 40, 29, 18] and round(200 * sum(GIFT['houses'][5:])) == 53
    assert [round(200 * x, 1) for x in GIFT['squares'][:5]] == [50, 22.2, 12.5, 8, 5.6] and round(200 * sum(GIFT['squares'][5:])) == 13
    assert after(397) == 401 and 200 / 401 < .5 < 200 / 397 and 2 < sum(1 / p for p in PRIMES if p <= 397) < 2.06
    # the strips
    assert [round(log(p), 1) for p in FIRST] == [.7, 1.1, 1.6, 1.9, 2.4, 2.6, 2.8, 2.9, 3.1, 3.4]
    assert round(theta(30), 1) == 22.6 and round(psi(30), 1) == 28.5 and round(theta(160), 1) == 141.7 and round(psi(160), 1) == 156.7
    assert bisect_right(PRIMES, 160) == 37 and sum(1 for p in PRIMES for k in range(2, 9) if p ** k <= 160) == 13
    assert .5 < 10 * (8 * log(2) - 5 * log(3)) < .53 and 0 < 10 * (12 * log(3) - 19 * log(2)) < 1 / 7
    assert (2 ** 19, 3 ** 12) == (524_288, 531_441)
    # the puzzles
    zeros = [often(5, factorial(n)) for n in range(1, 420)]
    assert zeros.index(100) + 1 == 405 and zeros[399] == 99 == 80 + 16 + 3 and 5 not in zeros and 81 + 16 + 3 == 100
    assert comb(40, 20) == 137_846_528_820 and parts(comb(40, 20)) == [2, 2, 3, 3, 5, 7, 11, 13, 23, 29, 31, 37]
    assert all(isqrt(factorial(n)) ** 2 != factorial(n) for n in range(2, 200))
    assert after(20) == 23 and after(2) == 3 and after(24) == 29 and after(4) == 5 and (12 + 11, 14 + 15) == (23, 29)
    assert parts(10_001) == [73, 137] and [p for p in PRIMES if p <= 100 and p % 8 == 1] == [17, 41, 73, 89, 97]
    # the card on the door
    assert len(str(CARD)) == 100 and all(CARD % p for p in PRIMES[:1000]) and len(str(isqrt(CARD))) == 50
    root = isqrt(CARD)
    assert root / log(root) / 1e9 / (365.25 * 86400) > 1e31
    print('T1 10 workshop: all numbers agree')
