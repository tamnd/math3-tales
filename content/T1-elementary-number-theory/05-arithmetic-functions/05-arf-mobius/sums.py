"""The sums of T1 5.5: the book of plus, minus and nothing, and what it takes out of the red book."""
from itertools import product


def divs(n): return [d for d in range(1, n+1) if n % d == 0]


def primes(n):
    r, p = [], 2
    while n > 1:
        while n % p == 0: r.append(p); n //= p
        p += 1
    return r


def mu(n):
    r = primes(n)
    return 0 if len(set(r)) < len(r) else (-1)**len(r)


def mix(f, g): return {n: sum(f[d]*g[n//d] for d in divs(n)) for n in f}


N = range(1, 101)
ones, plain, sign, red = {n: 1 for n in N}, {n: n for n in N}, {n: mu(n) for n in N}, {n: 2**n for n in N}
thin = {n: int(n == 1) for n in N}
own = mix(red, sign)
# the visitors of day 5,038: four times plus, four times minus, and nobody gets nothing
day = divs(5038)
assert day == [1, 2, 11, 22, 229, 458, 2519, 5038] and [mu(d) for d in day] == [1, -1, -1, 1, -1, 1, 1, -1] and primes(5038) == [2, 11, 229]
# the book under the head
assert [sign[n] for n in range(1, 13)] == [1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0] and sign[30] == -1 and primes(30) == [2, 3, 5]
assert mix(sign, ones) == thin and [sign[d] for d in divs(12)] == [1, -1, -1, 0, 1, 0]
# page 12
assert [red[k] for k in (12, 6, 4, 3, 2, 1)] == [4096, 64, 16, 8, 4, 2] and 4096-64-16+4 == 4020 == own[12]
assert mix(own, ones) == red and [own[n] for n in range(1, 13)] == [2, 2, 6, 12, 30, 54, 126, 240, 504, 990, 2046, 4020]
# which amounts are left when page 6 and page 4 go and page 2 comes back
left = {e: sum(s for page, s in ((12, 1), (6, -1), (4, -1), (2, 1)) if page % e == 0) for e in divs(12)}
assert left == {1: 0, 2: 0, 3: 0, 4: 0, 6: 0, 12: 1}
# the tray: rows of beads in two colours that are not a shorter row repeated


def rows(n): return [w for w in product('bg', repeat=n) if not any(w == w[:d]*(n//d) for d in divs(n)[:-1])]


assert len(rows(4)) == 12 == own[4] and 16-4 == 12 and all(len(rows(n)) == own[n] and own[n] % n == 0 for n in range(1, 13))
assert 4020//12 == 335 and 54//6 == 9 and 12//4 == 3
# puzzles
assert 64-8-4+2 == 54 == own[6] and 12-6-4+2 == 4 == mix(plain, sign)[12] and own[7] == 128-2 == 126 == 7*18
# the card of the running sum: below the root up to 10,000
s = 0
for n in range(1, 10001):
    s += mu(n)
    assert n == 1 or s*s < n
print('T1 5.5 ok')
