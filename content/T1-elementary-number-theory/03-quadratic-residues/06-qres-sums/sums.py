"""The numbers of T1 3.6."""
from math import isqrt


def prime(n): return n > 1 and all(n % d for d in range(2, isqrt(n)+1))
def res(p): return {x*x % p for x in range(1, p)}
def leg(a, p): return 0 if a % p == 0 else 1 if a % p in res(p) else -1


def first(p):
    n = 2
    while pow(n, (p-1)//2, p) == 1: n += 1
    return n


assert {p: first(p) for p in (13, 17, 19, 23, 41, 47, 71, 101, 479)} == {13: 2, 17: 3, 19: 2, 23: 5, 41: 3, 47: 5, 71: 7, 101: 2, 479: 13}
# The hall of 71: leaps of ten, and leaps of seven
assert 8*10 % 71 == 9 and 11*7 % 71 == 6 and 8*7 < 71 < 9*8 and 11 not in res(71)
assert {n for n in range(1, 11)} & res(71) == {1, 2, 3, 4, 5, 6, 8, 9, 10}
# The great gallery
assert 479 % 4 == 3 and 479 % 8 == 7 and 478 not in res(479) and 22*21 == 462 < 479 < 23*22 == 506
assert [n for n in range(1, 23) if n not in res(479)] == [13, 17, 19] and prime(479)
assert 37*13-479 == 2 and 37 not in res(479) and 24*24 % 13 == 4 and (479-1)//2 == 239
# Each prime below 1000: the bound, and the first one with 13
assert all((first(p)-1)*first(p) < p and prime(first(p)) for p in range(3, 1000) if prime(p))
assert min(p for p in range(3, 1000) if prime(p) and first(p) == 13) == 479 and max(first(p) for p in range(3, 1000) if prime(p)) == 13
# The table
for p, n, m, over in ((23, 5, 5, 2), (71, 7, 11, 6), (311, 11, 29, 8), (479, 13, 37, 2)):
    assert first(p) == n and m*n-p == over and over < n <= m and m not in res(p)
# The sum over a parabola, and the circle
for p in (3, 5, 7, 11, 13, 17, 19, 23):
    for a in range(1, p):
        assert sum(leg(x*x+a, p) for x in range(p)) == -1
        assert sum((x*x+y*y-a) % p == 0 for x in range(p) for y in range(p)) == p-leg(-1, p)
assert [leg(x*x+1, 7) for x in range(7)] == [1, 1, -1, -1, -1, -1, 1]
C13 = sorted((x, y) for x in range(13) for y in range(13) if (x*x+y*y) % 13 == 1)
assert len(C13) == 12 and (2, 6) in C13 and sum((x*x+y*y) % 7 == 1 for x in range(7) for y in range(7)) == 8
assert C13 == [(0, 1), (0, 12), (1, 0), (2, 6), (2, 7), (6, 2), (6, 11), (7, 2), (7, 11), (11, 6), (11, 7), (12, 0)]
# The bars of 101
r = res(101)
runs, k = [], 1
while k < 101:
    j = k
    while j in r: j += 1
    if j > k: runs.append((j-k, k, j-1))
    k = j+1
assert max(runs)[0] == 7 and (7, 19, 25) in runs
# Puzzles
assert first(47) == 5 and 10*5-47 == 3 and 10 not in res(47) and 10*9 < 101 < 11*10
# The table of Salie: the first prime with first silent number n
WANT = {2: 3, 3: 7, 5: 23, 7: 71, 11: 311, 13: 479, 17: 1559, 19: 5711, 23: 10559, 29: 18191, 31: 31391, 37: 422231, 41: 701399, 43: 366791}
got, sieve = {}, bytearray([1])*710000
for q in range(2, isqrt(710000)+1):
    if sieve[q]: sieve[q*q::q] = bytes(len(range(q*q, 710000, q)))
for q in range(3, 710000):
    if sieve[q]: got.setdefault(first(q), q)
assert {n: got[n] for n in WANT} == WANT and first(3818929) == 47 and prime(3818929) and 3818929 % 8 == 1
assert all(WANT[n] % 8 == 7 for n in WANT if n > 3) and WANT[43] < WANT[37]
print('T1 3.6 ok')
