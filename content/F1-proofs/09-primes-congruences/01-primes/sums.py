"""The sums of F1 9.1: the bags and the streets, the bell, the slips of Districts 4, 11 and 46 streets, the play, the puzzles."""
from math import gcd

prime = lambda n: n >= 2 and all(n % d for d in range(2, n))
rows = lambda n: [r for r in range(1, n+1) if n % r == 0]


def rings(bag, houses, streets): return [m for m in range(1, streets+1) if m*houses % bag == 0]


# District 4: red bags for six
assert 4 % 6 and 9 % 6 and 4*9 == 36 == 6*6 and 9-6 == 3 and [h for h in range(1, 13) if 4*h % 6 == 0] == [3, 6, 9, 12]
assert 4*12-36 == 12 and 36-3*12 == 0  # set to twelve: three too many in each street, and none left for the fourth
assert rings(6, 9, 6) == [2, 4, 6] and rings(10, 4, 15) == [5, 10, 15] and 9 == 6+3
# District 11: grey bags for 23
assert rows(23) == [1, 23] and rows(6) == [1, 2, 3, 6] and 25*23 == 575
assert [h for h in range(20, 30) if 25*h % 23 == 0] == [23] and rings(23, 23, 25) == list(range(1, 26))
assert all(rings(23, h, 60)[0] in (1, 23) and 23 in rings(23, h, 60) for h in range(1, 200))
assert all(46*h % 23 == 0 for h in range(1, 100)) and 25 % 23 and 23*2 == 46
# the bell rings at the multiples of its first time, for each bag and each street
for bag in range(1, 40):
    for h in range(1, 60):
        r = rings(bag, h, 2*bag); assert r == list(range(r[0], 2*bag+1, r[0])) and bag % r[0] == 0 and r[0] == bag//gcd(bag, h)
# Euclid's lemma holds for the primes, and for no composite number
for n in range(2, 60):
    lemma = all(a % n == 0 or b % n == 0 for a in range(1, 2*n) for b in range(1, 2*n) if a*b % n == 0)
    assert lemma == prime(n)
# trial division up to the square root, with primes only
for n in range(2, 2000): assert prime(n) == all(n % q for q in range(2, n) if q*q <= n and prime(q))
assert [q for q in range(2, 23) if q*q <= 23 and prime(q)] == [2, 3] and 5*5 > 23
# the play: the bell after street 4 and not after street 1
can = {bag: [h for h in range(1, 31) if 4*h % bag == 0 and h % bag] for bag in (6, 10, 7, 23)}
assert can[6] == [3, 9, 15, 21, 27] and can[10] == [5, 15, 25] and can[7] == can[23] == []
# at home, puzzles
assert [n for n in range(2, 12) if len(rows(n)) == 2] == [2, 3, 5, 7, 11] and sum(range(2, 9)) == 35 <= 40
assert [n for n in (51, 53, 57, 59, 91) if prime(n)] == [53, 59] and (3*17, 3*19, 7*13) == (51, 57, 91)
assert [q for q in range(2, 91) if q*q <= 91 and prime(q)] == [2, 3, 5, 7]
assert all(a*b % 10 == 0 and a % 10 and b % 10 for a, b in ((4, 5), (4, 15), (6, 5)))
assert all(a*a % 49 == 0 for a in range(1, 500) if a*a % 7 == 0)
assert 12+11 == 23 and 61*53 == 3233
print('F1 9.1: all sums are right')
