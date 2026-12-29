"""Every number of T1 1.4 that a reader can check. A bell with period m rings on the days that leave r."""
from math import gcd, lcm

RING = {3: 2, 4: 3, 5: 3, 7: 6}
rings = lambda d, *bells: all(d % m == RING[m] for m in bells)  # noqa: E731

# the week so far, and today, day 4
assert [d for d in range(1, 8) if rings(d, 3)] == [2, 5] and [d for d in range(1, 8) if rings(d, 4)] == [3, 7]
assert [d for d in range(1, 8) if rings(d, 5)] == [3]
assert (4 % 3, 4 % 4, 4 % 12) == (1, 0, 4) and (2 % 3, 2 % 4) == (2, 2) and (3 % 3, 3 % 4) == (0, 3)
# the turns of the crank from today until both small hands are right
assert [(d % 3, d % 4) for d in range(4, 12)] == [(1, 0), (2, 1), (0, 2), (1, 3), (2, 0), (0, 1), (1, 2), (2, 3)] and rings(11, 3, 4)
# twelve pairs for twelve places; the watch shows only half of its 24
assert len({(d % 3, d % 4) for d in range(12)}) == 12 == 3*4
watch = {(d % 4, d % 6) for d in range(1000)}
assert len(watch) == 12 == lcm(4, 6) and 4*6 == 24 and (0, 1) not in watch and all((a-b) % 2 == 0 for a, b in watch)
assert [(d % 4, d % 6) for d in (5, 7, 12)] == [(1, 5), (3, 1), (0, 0)]
# from bell to bell: the hands that are right stay right
assert [d for d in range(1, 84) if rings(d, 3, 4)] == [11, 23, 35, 47, 59, 71, 83] and 11 % 5 == 1 and 23 % 5 == 3
assert [d for d in range(1, 421) if rings(d, 3, 4, 5)] == [23, 83, 143, 203, 263, 323, 383] and 23 % 7 == 2 and 83 % 7 == 6
assert [d for d in range(1, 421) if rings(d, 3, 4, 5, 7)] == [83] and 3*4*5*7 == 420 and 83+420 == 503
assert (83-4) == 79 and 83//7 == 11
# eleven hills agree in the end, but nobody in this tale knows it
assert all(83 % m == r for m, r in ((11, 6), (13, 5), (17, 15), (19, 7), (23, 14), (29, 25), (31, 21)))
# the secret: the two helpers for 3 and 4, and the general rule
assert (4 % 3, 4 % 4, 9 % 3, 9 % 4) == (1, 0, 0, 1) and 4*2+9*3 == 35 and 35 % 12 == 11
for m in range(1, 13):
    for n in range(1, 13):
        g, L = gcd(m, n), lcm(m, n)
        for a in range(m):
            for b in range(n):
                s = [x for x in range(L) if x % m == a and x % n == b]
                assert len(s) == (1 if (a-b) % g == 0 else 0)
# units, and the roots of 1 on twelve chairs
ones = [x for x in range(12) if x*x % 12 == 1]
assert [x for x in range(12) if gcd(x, 12) == 1] == [x for x in range(12) if x % 3 and x % 4 in (1, 3)] == ones == [1, 5, 7, 11]
# at home: a number below 60 from three remainders
assert all((40*(x % 3)+45*(x % 4)+36*(x % 5)) % 60 == x for x in range(60)) and 40*1+45*3+36*2 == 247 and 247 % 60 == 7 and (7 % 3, 7 % 4, 7 % 5) == (1, 3, 2)
# puzzles
assert [x for x in range(1, 61) if x % 3 == 1 and x % 4 == 2 and x % 5 == 3] == [58] and lcm(3, 4, 5) == 60
assert [d for d in range(12) if (d % 4, d % 6) == (3, 5)] == [11] and [d for d in range(12) if (d % 4, d % 6) == (2, 0)] == [6] and (1, 2) not in watch
assert {(x % 3, x % 4): x for x in (1, 5, 7, 11)} == {(1, 1): 1, (2, 1): 5, (1, 3): 7, (2, 3): 11}
assert [x for x in range(15) if x*x % 15 == 1] == [1, 4, 11, 14] and {(x % 3, x % 5) for x in (1, 4, 11, 14)} == {(1, 1), (1, 4), (2, 1), (2, 4)}
# the other jobs of the play
assert [x for x in range(35) if (x % 5, x % 7) == (3, 6)] == [13] and [x for x in range(18) if (x % 6, x % 9) == (2, 5)] == [14]
assert not [x for x in range(99) if (x % 6, x % 9) == (1, 5)] and [x for x in range(105) if (x % 3, x % 5, x % 7) == (2, 3, 2)] == [23]
# the card of Sunzi
assert 70*2+21*3+15*2 == 233 and 233-2*105 == 23
print('T1 1.4 ok')
