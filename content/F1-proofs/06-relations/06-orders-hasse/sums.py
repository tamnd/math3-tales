"""The sums of F1 6.6: the needs of the guilds, the two lists, the five lines, the nets of the play, the divisors, the cube, the card."""
from itertools import combinations, permutations, product


def closure(pairs):
    R = set(pairs)
    while True:
        new = {(a, d) for a, b in R for c, d in R if b == c}-R
        if not new: return R
        R |= new


def covers(R): return {(a, b) for a, b in R if not any((a, c) in R and (c, b) in R for c in {x for p in R for x in p})}
def lines(items, R): return [p for p in permutations(items) if all(p.index(a) < p.index(b) for a, b in R)]
def divides(ns): return {(a, b) for a in ns for b in ns if a != b and b % a == 0}


# the sheet of the mayor: M Mill, F Forge, O Oven, W Wheel, C Counter
need = {('M', 'O'), ('F', 'W'), ('M', 'W'), ('O', 'C'), ('W', 'C')}
R = closure(need)
assert len(R) == 7 and R-need == {('M', 'C'), ('F', 'C')} and covers(R) == need
assert {(a, b) for a, b in combinations('MFOWC', 2) if (a, b) not in R and (b, a) not in R} == {('M', 'F'), ('F', 'O'), ('O', 'W')}
L = lines('MFOWC', R)
assert len(L) == 5 and sum(p[0] == 'M' for p in L) == 3 and sum(p[0] == 'F' for p in L) == 2
mill, forge = tuple('MOFWC'), tuple('FMWOC')
assert mill in L and forge in L
assert {(a, b) for a, b in permutations('MFOWC', 2) if mill.index(a) < mill.index(b) and forge.index(a) < forge.index(b)} == R  # puzzle 3
# the bells of 6.3 would put the Oven (two o'clock) before the Mill (four o'clock)
bells = dict(O=2, M=4, F=5, W=6, C=7)
assert tuple(sorted(bells, key=bells.get)) not in L
# the ladies: 81 and came at 30, 79 and came at 2
assert 81-30 == 51 < 79-2 == 77
# the same net as 2, 3, 4, 6, 12 under "divides"
name = dict(M=2, F=3, O=4, W=6, C=12)
assert {(name[a], name[b]) for a, b in R} == divides([2, 3, 4, 6, 12])
# the partial order test, all three questions, for the numbers up to 60
D = {(a, b) for a in range(1, 61) for b in range(1, 61) if b % a == 0}
assert all((a, a) in D for a in range(1, 61)) and all(a == b for a, b in D if (b, a) in D) and closure(D) == D
# the play: town, socks and shoes, divisors of 8; and how many rounds if all who can go at once
def rounds(items, R):
    left, n = set(items), 0
    while left: left -= {x for x in left if not any(a in left for a, b in R if b == x)}; n += 1
    return n
socks = {('a', 'A'), ('b', 'B')}
assert [len(L), len(lines('abAB', socks)), len(lines([1, 2, 4, 8], divides([1, 2, 4, 8])))] == [5, 6, 1]
assert [rounds('MFOWC', R), rounds('abAB', socks), rounds([1, 2, 4, 8], divides([1, 2, 4, 8]))] == [3, 2, 4]
# puzzle 1: 18; puzzle 2: the cube
d18 = divides([1, 2, 3, 6, 9, 18])
assert covers(d18) == {(1, 2), (1, 3), (2, 6), (3, 6), (3, 9), (6, 18), (9, 18)}
assert {(a, b) for a, b in combinations([1, 2, 3, 6, 9, 18], 2) if (a, b) not in d18} == {(2, 3), (2, 9), (6, 9)}
sub = [frozenset(s) for k in range(4) for s in combinations('xyz', k)]
S = {(a, b) for a in sub for b in sub if a < b}
assert len(sub) == 8 and len(covers(S)) == 12
def ways(a): return 1 if len(a) == 3 else sum(ways(b) for x, b in covers(S) if x == a)
assert ways(frozenset()) == 6
# the ring at the end: Forge needs bread, the Mill needs an iron nail
ring = closure(need | {('O', 'F'), ('F', 'M')})
assert ('M', 'F') in ring and ('F', 'M') in ring and ('M', 'M') in ring
# the card: 1, 3, 19, 219 orders on 1, 2, 3, 4 named people, and 4231 on five
def orders(n):
    k = 0
    P = list(combinations(range(n), 2))
    for t in product((0, 1, 2), repeat=len(P)):
        T = {(a, b) if v == 1 else (b, a) for (a, b), v in zip(P, t, strict=True) if v}
        k += all((a, d) in T for a, b in T for c, d in T if b == c)
    return k
assert [orders(n) for n in (1, 2, 3, 4, 5)] == [1, 3, 19, 219, 4231]
print('F1 6.6: all sums are right')
