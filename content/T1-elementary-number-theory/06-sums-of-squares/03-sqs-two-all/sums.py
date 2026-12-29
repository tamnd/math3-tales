"""The numbers of T1 6.3: two ways to cross the loads 5 and 13, bad primes that must come twice, and the twelve labels."""
from math import isqrt


def floors(n): return [(a, b) for a in range(isqrt(n), -1, -1) for b in range(a+1) if a*a+b*b == n]


def parts(n): return [p for p in range(2, n+1) if n % p == 0 and all(p % q for q in range(2, p))]


def power(n, p): return 0 if n % p else 1+power(n//p, p)


# the piper and the trumpet
assert floors(65) == [(8, 1), (7, 4)] and 64+1 == 49+16 == 5*13 == 65
# five houses of thirteen: 13 = 9 + 4 and 5 = 4 + 1 give four squares of sides 6, 4, 3, 2
a, b, c, d = 3, 2, 2, 1
assert [a*c, b*c, a*d, b*d] == [6, 4, 3, 2] and 36+16+9+4 == 65
# the first way: 6 and 2 corner to corner, two gaps of 6 by 2, the others have 25 tiles, 24 go into the gaps
assert (6+2)**2 == 36+4+2*6*2 and 16+9-24 == 1 == (4-3)**2
# the second way: 4 and 3 corner to corner, two gaps of 4 by 3, the others have 40 tiles
assert (4+3)**2 == 16+9+2*4*3 and 36+4-24 == 16 == (6-2)**2
# the gaps have the same size in both ways, for all loads
R = range(8)
assert all((x*x+y*y)*(u*u+v*v) == (x*u-y*v)**2+(x*v+y*u)**2 == (x*u+y*v)**2+(x*v-y*u)**2 for x in R for y in R for u in R for v in R)
# two bad loads can make a good one: three houses of fifteen
assert not floors(15) and not floors(3) and floors(45) == [(6, 3)] and 45 == 3*15 == 9*5
# what a square leaves over three and over seven
assert {x*x % 3 for x in range(99)} == {0, 1} and {x*x % 7 for x in range(99)} == {0, 1, 2, 4}
assert [(r, s) for r in (0, 1) for s in (0, 1) if (r+s) % 3 == 0] == [(0, 0)]
assert [(r, s) for r in (0, 1, 2, 4) for s in (0, 1, 2, 4) if (r+s) % 7 == 0] == [(0, 0)]
# the labels of the twelve loads
LOADS = [5, 7, 10, 11, 13, 15, 17, 21, 28, 41, 45, 65]
good = [n for n in LOADS if all(power(n, q) % 2 == 0 for q in parts(n) if q % 4 == 3)]
assert good == [n for n in LOADS if floors(n)] == [5, 10, 13, 17, 41, 45, 65] and [n for n in LOADS if n not in good] == [7, 11, 15, 21, 28]
assert [parts(n) for n in (10, 15, 21, 28, 45, 65)] == [[2, 5], [3, 5], [3, 7], [2, 7], [3, 5], [5, 13]] and 28 == 4*7 and 45 == 3*3*5
assert all(bool(floors(n)) == all(power(n, q) % 2 == 0 for q in parts(n) if q % 4 == 3) for n in range(1, 700))
# the number of ways: good divisors minus bad ones, times four
for n in range(1, 500):
    r = sum(x*x+y*y == n for x in range(-23, 24) for y in range(-23, 24))
    assert r == 4*sum((n % t == 0)*{1: 1, 3: -1}.get(t % 4, 0) for t in range(1, n+1))
    if n == 65: assert r == 16
    assert not (n < 65 and len([f for f in floors(n) if f[1] and f[0] != f[1]]) > 1)
# at home and puzzles
assert floors(25) == [(5, 0), (4, 3)] and floors(50) == [(7, 1), (5, 5)] and [n for n in range(1, 65) if len(floors(n)) > 1] == [25, 50]
assert floors(10*17) == [(13, 1), (11, 7)] and floors(98) == [(7, 7)] and not floors(99) and floors(90) == [(9, 3)] and not floors(91) and not floors(92)
assert floors(221) == [(14, 5), (11, 10)] and 13*17 == 221
# the card about Diophantus
assert 257**2 == 66049 and 258**2 == 66564 and 66049+66564 == 13*10201 and 101**2 == 10201 and 6*101**2 < 257**2
print('T1 6.3 ok')
