"""The sums of F1 6.2: the four rules at the door, the wrong step of the scribe, the eight patterns, the puzzles."""
from itertools import product


def ref(R, S): return all((x, x) in R for x in S)
def sym(R): return all((y, x) in R for x, y in R)
def anti(R): return all(x == y or (y, x) not in R for x, y in R)
def tra(R): return all((x, w) in R for x, y in R for z, w in R if y == z)


# rule 1, the page of the lane (6.1): knowing. The sweep knows the doctor, and not the other way round
L = 'ABCDE'
knows = {tuple(p) for p in 'AB AC AD AE BD CA CB DB DE EB EE'.split()}
assert not ref(knows, L) and not sym(knows) and ('A', 'B') in knows and ('B', 'A') not in knows
# rule 2: at most one door apart. A with B, B with C, but not A with C. If it is made to pass on, the whole lane is one guild
near = {(x, y) for x in L for y in L if abs(L.index(x)-L.index(y)) <= 1}
assert ref(near, L) and sym(near) and not tra(near) and ('A', 'B') in near and ('B', 'C') in near and ('A', 'C') not in near
big = set(near)
while not tra(big): big |= {(x, w) for x, y in big for z, w in big if y == z}
assert big == set(product(L, L))
# rule 3: at least as old as. It goes to the back door, because no two people are born at the same moment
age = dict(zip(L, (91, 44, 17, 60, 52), strict=True))
old = {(x, y) for x in L for y in L if age[x] >= age[y]}
assert ref(old, L) and not sym(old) and anti(old) and tra(old)
# rule 4: at the same table on Sunday. Five people at two tables and Gavonn at none
table = dict(a=1, b=1, c=1, d=2, e=2)
T = {(x, y) for x in table for y in table if table[x] == table[y]}
assert ref(T, table) and sym(T) and tra(T) and not ref(T, [*table, 'gavonn'])
assert 239+1 == 240 and 240**3 == 13_824_000

# the play: all eight patterns of yes and no are possible with three people, and three people are needed for "no, yes, no"... count the pages of each pattern
def count(n):
    S, P, c = range(n), list(product(range(n), repeat=2)), {}
    for bits in product((0, 1), repeat=len(P)):
        R = {p for p, b in zip(P, bits, strict=True) if b}
        k = (ref(R, S), sym(R), tra(R)); c[k] = c.get(k, 0)+1
    return c


c3, c2 = count(3), count(2)
assert len(c3) == 8 and sum(c3.values()) == 512 and c3[(True, True, True)] == 5
assert len(c2) == 5 and (True, True, False) not in c2 and (False, True, True) in c2 and (False, True, False) in c2
print('patterns with three people:', {''.join('yn'[not x] for x in k): v for k, v in sorted(c3.items())})

# puzzle 1: "is a brother or a sister of" among the three children of one house: no, yes, no
S = range(3); sib = {(x, y) for x in S for y in S if x != y}
assert not ref(sib, S) and sym(sib) and not tra(sib) and (0, 1) in sib and (1, 0) in sib and (0, 0) not in sib
# puzzle 2: "divides" goes through the back door, "the sum is even" through the front door
N = range(1, 13)
div = {(a, b) for a in N for b in N if b % a == 0}; even = {(a, b) for a in N for b in N if (a+b) % 2 == 0}
assert ref(div, N) and anti(div) and tra(div) and not sym(div) and ref(even, N) and sym(even) and tra(even) and not anti(even)
# puzzle 3: three people, both ways and passing on, but not reflexive: from 0 to 4 arrows
sizes = set()
P = list(product(S, S))
for bits in product((0, 1), repeat=9):
    R = {p for p, b in zip(P, bits, strict=True) if b}
    if sym(R) and tra(R) and not ref(R, S): sizes.add(len(R))
assert min(sizes) == 0 and max(sizes) == 4
# both symmetric and antisymmetric: equality
E = {(x, x) for x in S}
assert sym(E) and anti(E)
print('F1 6.2: all sums are right')
