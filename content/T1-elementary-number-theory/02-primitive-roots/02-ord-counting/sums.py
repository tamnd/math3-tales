"""The numbers of T1 2.2: how many dancers need d steps, and the twelve twelfths."""
from fractions import Fraction
from math import gcd


def order(a, n):
    k, x = 1, a % n
    while x != 1: x, k = x*a % n, k+1
    return k


def way(a, n):
    w = [1]
    while (x := w[-1]*a % n) != 1: w.append(x)
    return w


def phi(n): return sum(1 for k in range(1, n+1) if gcd(k, n) == 1)
def rows(n): return {d: [a for a in range(1, n) if gcd(a, n) == 1 and order(a, n) == d] for d in range(1, phi(n)+1) if phi(n) % d == 0}


# the eight who stay
assert way(5, 13) == [1, 5, 12, 8] and way(8, 13) == [1, 8, 12, 5] and way(4, 13) == [1, 4, 3, 12, 9, 10] and set(way(10, 13)) == set(way(4, 13))
assert max(len(way(a, 13)) for a in (1, 12, 3, 9, 5, 8, 4, 10)) == 6 and sum(12 in way(a, 13) for a in (1, 12, 3, 9, 5, 8, 4, 10)) == 5
# the chairs: home at beat four, home at beat six
assert sorted(way(5, 13)) == [a for a in range(1, 13) if pow(a, 4, 13) == 1] and sorted(way(4, 13)) == [a for a in range(1, 13) if pow(a, 6, 13) == 1]
assert [5**k % 13 for k in (2, 3, 4)] == [12, 8, 1]
# the hooks and the watch
assert rows(13) == {1: [1], 2: [12], 3: [3, 9], 4: [5, 8], 6: [4, 10], 12: [2, 6, 7, 11]}
watch = {}
for k in range(1, 13): watch.setdefault(Fraction(k, 12).denominator, []).append(k)
assert watch == {12: [1, 5, 7, 11], 6: [2, 10], 4: [3, 9], 3: [4, 8], 2: [6], 1: [12]}
assert all(sum(phi(d) for d in range(1, n+1) if n % d == 0) == n for n in range(1, 200))
for p in (7, 11, 13, 19, 31): assert all(len(v) == phi(d) for d, v in rows(p).items())
# the way of the Two, its mirror, and the ways of the other three
two = way(2, 13)
assert two == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7] and all(two[k]+two[k+6] == 13 for k in range(6))
assert way(7, 13)[1:] == two[:0:-1] and way(11, 13)[1:] == way(6, 13)[:0:-1] and all(len(way(a, 13)) == 12 for a in (2, 6, 7, 11))
# counted by eight
assert rows(8) == {1: [1], 2: [3, 5, 7], 4: []}
# home: twenty pieces, six rows
assert [phi(d) for d in (1, 2, 4, 5, 10, 20)] == [1, 1, 2, 4, 4, 8] and len({Fraction(k, 20).denominator for k in range(1, 21)}) == 6
# puzzles
assert {d: len(v) for d, v in rows(11).items()} == {1: 1, 2: 1, 5: 4, 10: 4} and rows(11)[10] == [2, 6, 7, 8]
assert len(rows(31)[5]) == 4 and len(rows(31)[6]) == 2 and 7 not in rows(31)
# the card: fractions below 1 with denominators below 100
assert sum(phi(d) for d in range(2, 100)) == 3003 and sum(range(1, 99)) == 4851
print('T1 2.2 ok')
