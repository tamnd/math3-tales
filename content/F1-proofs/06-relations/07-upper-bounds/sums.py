"""The sums of F1 6.7: the tops of the poles, the halves of the cat, suprema, the divisors of 60 and the play, the puzzles."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, lcm

# the banners: the top of a pole lies above its step and below the next one
tops = dict(mill=Q(234, 10), forge=Q(315, 10), oven=Q(283, 10), wheel=Q(406, 10), counter=Q(372, 10))
assert [int(t) for t in tops.values()] == [23, 31, 28, 40, 37]
ok = [n for n in range(100) if all(t <= n for t in tops.values())]
assert ok[0] == 41 and 40 not in ok and 60 in ok and ok == list(range(41, 100)) and max(tops.values())-40 > Q(1, 2)
assert 60-41 == 19 and 36+30+48+54+72 == 240 and 2*240 == 480 and 480-2 == 478
# the cat: half of the rest each time
at, places = Q(0), []
for _ in range(200): at += (41-at)/2; places.append(at)
assert places[:3] == [Q(41, 2), Q(123, 4), Q(287, 8)] == [Q('20.5'), Q('30.75'), Q('35.875')]
assert all(p == 41-Q(41, 2**(n+1)) for n, p in enumerate(places)) and all(p < 41 for p in places) and places == sorted(set(places))
assert next(n for n, p in enumerate(places, 1) if p > max(tops.values())) == 7
assert next(n for n, p in enumerate(places, 1) if p > Q('40.9')) == 9 and round(float(41-places[8]), 2) == .08
for k in range(1, 100): assert any(p > 41-Q(1, 10**(k//4+1)) for p in places)
assert all(places[n]-(places[n-1] if n else 0) == 41-places[n] for n in range(200))  # as much in front as he has walked last


def up(S, A, le): return [a for a in A if all(le(s, a) for s in S)]
def lub(S, A, le):
    U = up(S, A, le); low = [b for b in U if all(le(b, u) for u in U)]
    assert len(low) <= 1
    return low[0] if low else None


div = lambda a, b: b % a == 0
D = [d for d in range(1, 61) if 60 % d == 0]
assert len(D) == 12 and all(lub(p, D, div) == lcm(*p) for p in combinations(D, 2))
assert lub((4, 6), range(1, 500), div) == 12 and [m for m in (2, 3, 4, 6) if not any(m != x and div(m, x) for x in (2, 3, 4, 6))] == [4, 6]
assert [lcm(*p) for p in ((4, 6), (4, 10), (2, 3), (6, 10), (3, 12), (4, 15))] == [12, 20, 6, 30, 12, 60]
# the second net of the play: a and b below c and d, and e on top
R = {(x, x) for x in 'abcde'} | {(x, y) for x in 'ab' for y in 'cde'} | {('c', 'e'), ('d', 'e')}
le = lambda x, y: (x, y) in R
assert up('ab', 'abcde', le) == list('cde') and lub('ab', 'abcde', le) is None and lub('cd', 'abcde', le) == 'e' and lub('ac', 'abcde', le) == 'c'
# puzzles
X = [1-Q(1, n) for n in range(1, 400)]
assert X == sorted(set(X)) and max(X) < 1 and any(x > Q(99, 100) for x in X)
E = [1, 2, 3, 4, 6, 12]
assert lub((2, 3), E, div) == 6 and [g for g in E if 2 % g == 0 and 3 % g == 0] == [1] and gcd(2, 3) == 1
# the hole: from any fraction above the root of 2 one gets to a lower one that is still above it
u = Q(2)
for v in (Q(2), Q('1.5'), Q('1.42'), Q(99, 70)): assert v*v > 2 and ((v+2/v)/2)**2 > 2 and (v+2/v)/2 < v
# the strip of 32 cm: 16, 8, 4, 2, 1, and the piece in the hand is as long as the free line
s, rest = 0, 32
for _ in range(5): rest //= 2; s += rest
assert s == 31 and rest == 1 and Q(15)/Q(1, 2) == 30
print('F1 6.7: all sums are right')
