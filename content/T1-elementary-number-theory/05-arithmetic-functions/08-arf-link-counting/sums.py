"""The sums of T1 5.8: three lists, one drawer of 360 cards, and the signs of the grey book."""
from itertools import combinations, product
from math import comb, gcd, prod


def primes(n): return [p for p in range(2, n+1) if n % p == 0 and all(p % q for q in range(2, p))]


def mu(n): return 0 if any(n % (p*p) == 0 for p in primes(n)) else (-1)**len(primes(n))


def phi(n): return sum(1 for k in range(1, n+1) if gcd(k, n) == 1)


def divs(n): return [d for d in range(1, n+1) if n % d == 0]


def lists(n): return [(prod(s), (-1)**len(s)*(n//prod(s))) for r in range(len(primes(n))+1) for s in combinations(primes(n), r)]


# the drawer of 360 cards
cards = range(1, 361); take = {p: sum(1 for c in cards if c % p == 0) for p in (2, 3, 5)}
assert take == {2: 180, 3: 120, 5: 72} and 180+120+72 == 372 and 360-372 == -12
assert lists(360) == [(1, 360), (2, -180), (3, -120), (5, -72), (6, 60), (10, 36), (15, 24), (30, -12)]
assert 60+36+24 == 120 and 360-372+120 == 108 and 108-12 == 96 == phi(360) == sum(1 for c in cards if c % 2 and c % 3 and c % 5)
assert 360-96 == 264 and [c for c in cards if c % 30 == 0][:3] == [30, 60, 90] and len([c for c in cards if c % 30 == 0]) == 12
# the circles on the floor: which card lies where
where = {c: ''.join(str(p) for p in (2, 3, 5) if c % p == 0) for c in (4, 9, 25, 6, 10, 15, 30, 7)}
assert where == {4: '2', 9: '3', 25: '5', 6: '23', 10: '25', 15: '35', 30: '235', 7: ''}
# the signs are the ones of the grey book, and the four is nothing
assert [mu(d) for d in (1, 2, 3, 5, 6, 10, 15, 30, 4)] == [1, -1, -1, -1, 1, 1, 1, -1, 0]
assert all(phi(n) == sum(mu(d)*n//d for d in divs(n)) == sum(v for _, v in lists(n)) for n in range(1, 400))
# one card that is on r lists counts 1-r+C(r, 2)-... times
assert [sum((-1)**k*comb(r, k) for k in range(r+1)) for r in range(6)] == [1, 0, 0, 0, 0, 0]
# the day, the visitors and the cups
day = divs(5040); assert len(day) == 60 and 360 in day and 5040//360 == 14 and len(divs(360)) == 24 and 43716+60 == 43776
assert {1, 2, 3, 4, 7, 2520} <= set(day) and 2*5040 == 10080
# at home: a pack of 52 cards; red, picture, hearts or spades
pack = list(product('HDCS', range(1, 14))); T = [lambda c: c[0] in 'HD', lambda c: c[1] > 10, lambda c: c[0] in 'HS']
assert [sum(map(t, pack)) for t in T] == [26, 12, 26] and 26+12+26 == 64
assert [sum(1 for c in pack if a(c) and b(c)) for a, b in combinations(T, 2)] == [6, 13, 6] and sum(1 for c in pack if all(t(c) for t in T)) == 3
assert 52-64+25-3 == 10 == sum(1 for c in pack if not any(t(c) for t in T)) and all(c[0] == 'C' and c[1] <= 10 for c in pack if not any(t(c) for t in T))
# puzzles
assert 100-50-20+10 == 40 == phi(100) and len(lists(210)) == 16 and phi(210) == 48
assert [d for d in day if d % 2 and d % 3 and d % 5] == [1, 7]
assert [sum(1 for d in day if d % k == 0) for k in (2, 3, 5, 6, 10, 15, 30)] == [48, 40, 30, 32, 24, 20, 16]
assert 48+40+30 == 118 and 60-118+76-16 == 2 and 32+24+20 == 76
rows = [''.join(r) for r in product('bg', repeat=4)]; rings = {min(r[i:]+r[:i] for i in range(4)) for r in rows}
assert len(rows) == 16 and len(rings) == 6 == (16+4+2*2)//4 and sorted(len({r[i:]+r[:i] for i in range(4)}) for r in rings) == [1, 1, 2, 4, 4, 4]
print('T1 5.8 ok')
