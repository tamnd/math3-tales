"""The numbers of T1 2.3: primitive roots modulo 41, and the test with two looks."""
from math import gcd


def way(a, n):
    w = [1]
    while (x := w[-1]*a % n) != 1: w.append(x)
    return w


def primes(m): return [q for q in range(2, m+1) if m % q == 0 and all(q % r for r in range(2, q))]
def passes(g, p): return all(pow(g, (p-1)//q, p) != 1 for q in primes(p-1))
def roots(p): return [g for g in range(1, p) if len(way(g, p)) == p-1]


# the ways that are danced
two, three, six = way(2, 41), way(3, 41), way(6, 41)
assert two == [1, 2, 4, 8, 16, 32, 23, 5, 10, 20, 40, 39, 37, 33, 25, 9, 18, 36, 31, 21] and 3 not in two and 2*21-41 == 1
assert len(three) == 8 and three[1] == 3 and [len(way(a, 41)) for a in (2, 3, 4, 5, 6)] == [20, 8, 10, 20, 40]
assert set(way(4, 41)) < set(two)
assert six[1:10] == [6, 36, 11, 25, 27, 39, 29, 10, 19] and six[20:25] == [40, 35, 5, 30, 16]
assert six[27:34] == [12, 31, 22, 9, 13, 37, 17] and six[34:] == [20, 38, 23, 15, 8, 7]
assert six[39] == 7 and sorted(six) == list(range(1, 41)) and all(9 in way(a, 41) for a in (2, 3, 6))
# sixteen good ones, and the test finds the same ones
assert len(roots(41)) == 16 == sum(gcd(k, 40) == 1 for k in range(1, 41))
assert [k for k in range(1, 41) if gcd(k, 40) == 1] == [k for k in range(1, 41) if k % 2 and k % 5]
assert all([g for g in range(1, p) if passes(g, p)] == roots(p) for p in (3, 5, 7, 11, 13, 17, 31, 41, 61))
# seven divisors, two looks
small = [d for d in range(1, 40) if 40 % d == 0]
assert small == [1, 2, 4, 5, 8, 10, 20] and all(8 % d == 0 or 20 % d == 0 for d in small) and [40//q for q in primes(40)] == [20, 8]
# Alice in the sand
assert 25*25-15*41 == 10 and 10*10-2*41 == 18 and 18*18-7*41 == 37 and 37*10-9*41 == 1
assert 6*6-41 == -5 and pow(6, 4, 41) == 25 and pow(6, 8, 41) == 10 and pow(6, 16, 41) == 18 and 18*25-10*41 == 40 == pow(6, 20, 41)
# the smallest primitive root for each prime below 1000
least = {p: next(g for g in range(1, p) if passes(g, p)) for p in range(3, 1000) if all(p % q for q in range(2, int(p**.5)+1))}
assert max(least.values()) == 21 and [p for p, g in least.items() if g == 21] == [409]
# home: ten notes
assert way(2, 11) == [1, 2, 4, 8, 5, 10, 9, 7, 3, 6] and len(way(3, 11)) == 5 and len(roots(11)) == 4
# puzzles
assert pow(7, 8, 41) == 37 and pow(7, 20, 41) == 40 and [30//q for q in primes(30)] == [15, 10, 6]
assert roots(13) == [2, 6, 7, 11] and [g for g in roots(13) if g in roots(41)] == [6, 7, 11] and [16//q for q in primes(16)] == [8]
# the piano: every key once, the last one is 30, and no jump comes twice
keys = way(3, 89)
assert len(keys) == 88 and keys[:6] == [1, 3, 9, 27, 81, 65] and keys[-1] == 30 and len({b-a for a, b in zip(keys, keys[1:], strict=False)}) == 87
print('T1 2.3 ok')
