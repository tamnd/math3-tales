"""The sums of T1 6.5: floors with four squares, the four dances of Euler, from three trays to one, Lagrange for small numbers, Jacobi and the puzzles."""
from itertools import product
from math import isqrt


def dances(p, q):
    """The four results: in each dance each number of the one load has one partner in the other."""
    (a, b, c, d), (w, x, y, z) = p, q
    return a*w+b*x+c*y+d*z, a*x-b*w+c*z-d*y, a*y-b*z-c*w+d*x, a*z+b*y-c*x-d*w


def four(n):
    abc = ((a, b, c) for a in range(isqrt(n), -1, -1) for b in range(min(a, isqrt(n-a*a)), -1, -1) for c in range(min(b, isqrt(n-a*a-b*b)), -1, -1))
    return [(*t, d) for t in abc for d in [isqrt(n-norm(t))] if d <= t[2] and norm(t)+d*d == n]


def norm(p): return sum(t*t for t in p)


# the floors on the edge of the well
FLOORS = ((7, (2, 1, 1, 1)), (11, (3, 1, 1, 0)), (15, (3, 2, 1, 1)), (21, (4, 2, 1, 0)), (28, (5, 1, 1, 1)), (28, (4, 2, 2, 2)), (28, (3, 3, 3, 1)))
for n, f in (*FLOORS, (23, (3, 3, 2, 1)), (43, (5, 4, 1, 1)), (129, (10, 5, 2, 0))):
    assert norm(f) == n and f in four(n), n
assert four(7) == [(2, 1, 1, 1)] and four(15) == [(3, 2, 1, 1)] and four(23) == [(3, 3, 2, 1)] and len(four(28)) == 3
# the loads that the girl and Rennagrun try in one hour, and the ones with two floors
assert all(four(n) for n in range(2000))
# three trays of 43
assert 3*43 == 129 and [t % 3 for t in (10, 5, 2, 0)] == [1, 2, 2, 0]
rest = (1, -1, -1, 0)
assert all((t-r) % 3 == 0 for t, r in zip((10, 5, 2, 0), rest, strict=False)) and norm(rest) == 3
got = dances((10, 5, 2, 0), rest)
assert got == (3, -15, -12, -3) and [t//3 for t in got] == [1, -5, -4, -1] and norm(got) == 387 == 129*3 == 9*43 and norm((1, 5, 4, 1)) == 43
assert 100 % 3 == 1 and 25 % 3 == 1 and 4 % 3 == 1
# the identity, and the partners: each pair dances once
for p in product(range(-2, 3), repeat=4):
    for q in ((1, 2, 3, 4), (0, 1, -1, 2), (3, 0, 0, 1)): assert norm(dances(p, q)) == norm(p)*norm(q)
# the step from m trays to fewer, for each prime below 200 and each start
for p in [n for n in range(3, 200, 2) if all(n % t for t in range(3, isqrt(n)+1, 2))]:
    x, y = next((x, y) for x in range((p+1)//2) for y in range((p+1)//2) if (x*x+y*y+1) % p == 0)
    f = (x, y, 1, 0); m = norm(f)//p; assert m < p
    while m > 1:
        if m % 2 == 0:
            a, b, c, d = sorted(f, key=lambda t: t % 2); f = ((a+b)//2, (a-b)//2, (c+d)//2, (c-d)//2); assert (a+b) % 2 == 0
        else:
            r = tuple((t+m//2) % m-m//2 for t in f); assert norm(r) % m == 0 and 0 < norm(r) < m*m
            g = dances(f, r); assert all(t % m == 0 for t in g); f = tuple(t//m for t in g)
        assert norm(f) % p == 0 and 0 < norm(f)//p < m; m = norm(f)//p
    assert norm(f) == p
# the pigeonholes for 43: 22 squares and 22 numbers in 43 places
assert len({x*x % 43 for x in range(22)}) == 22 == len({(-1-y*y) % 43 for y in range(22)}) and 22+22 > 43 and 8*8+8*8+1 == 129
# Jacobi
for n in range(1, 20):
    k = isqrt(n); assert sum(1 for t in product(range(-k, k+1), repeat=4) if norm(t) == n) == 8*sum(d for d in range(1, n+1) if n % d == 0 and d % 4)
assert 8*(1+7) == 64 == 4*2**4
# the puzzles
assert dances((1, 1, 1, 0), (2, 1, 0, 0)) == (3, -1, -2, -1) and norm((3, 1, 2, 1)) == 15
assert norm((4, 2, 1, 1)) == 22 and norm((3, 1, 1, 0)) == 11
# the play: the largest square first is not always right
greedy = {}
for n in (7, 15, 23, 43, 48, 79, 96):
    left, k = n, 0
    while left: left -= isqrt(left)**2; k += 1
    greedy[n] = k
assert greedy == {7: 4, 15: 4, 23: 5, 43: 5, 48: 5, 79: 5, 96: 5}, greedy
# the load of nobody: these need an empty floor
assert all(all(0 in f for f in four(n)) for n in (1, 2, 3, 5, 6, 8, 9, 11)) and 7+11+15+21+28 == 82
# the lamps: twelve loads and the choir, three for each
assert 13*3 == 39
print('T1 6.5 ok')
