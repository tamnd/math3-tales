"""The sums of F1 6.4: the five pieces of the cake, the sets of cuts, the gap and the overlap, the council of twelve."""
from itertools import combinations, product


def partitions(S):
    if not S: yield []; return
    a, *r = S
    for p in partitions(r):
        yield [[a], *p]
        for i in range(len(p)): yield [*p[:i], [a, *p[i]], *p[i+1:]]


def rel(blocks): return {(x, y) for b in blocks for x in b for y in b}
def ref(R, S): return all((x, x) in R for x in S)
def sym(R): return all((y, x) in R for x, y in R)
def tra(R): return all((x, w) in R for x, y in R for z, w in R if y == z)


# the cake: five pieces with 240 figures
size = {'Oven': 36, 'Mill': 30, 'Forge': 48, 'Wheel': 54, 'Counter': 72}
assert sum(size.values()) == 240
# the ways to cut a cake with n figures: 1, 2, 5, 15, 52, and with three figures the uncut cake is one of the five
bell = [sum(1 for _ in partitions(list(range(n)))) for n in range(1, 6)]
assert bell == [1, 2, 5, 15, 52]
three = [sorted(map(len, p)) for p in partitions([1, 2, 3])]
assert sorted(three) == [[1, 1, 1], [1, 2], [1, 2], [1, 2], [3]]
# both ways round: the relations that pass the three questions are exactly "in the same piece", for 3 and for 4 people
for n in (3, 4):
    S = range(n); P = list(product(S, S)); good = set()
    for bits in product((0, 1), repeat=n*n):
        R = frozenset(p for p, b in zip(P, bits, strict=True) if b)
        if ref(R, S) and sym(R) and tra(R): good.add(R)
    assert good == {frozenset(rel(p)) for p in partitions(list(S))} and len(good) == bell[n-1]
# a crumb: somebody lies in no piece, question 1 fails and the other two do not. An overlap: only question 3 fails
S = 'abcde'
gap, lap = rel(['ab', 'cd']), rel(['abc', 'cde'])
assert not ref(gap, S) and sym(gap) and tra(gap) and ref(lap, S) and sym(lap) and not tra(lap)
# puzzle 1: 34 pairs in the council of twelve
council = [3, 2, 2, 4, 1]
assert sum(council) == 12 and sum(k*k for k in council) == 34 == 9+4+4+16+1
assert sum(k*k for k in (3, 2, 1)) == 14  # figure 4


# puzzle 2: the pieces of {1..6}
def is_partition(bl, S): return all(bl) and sorted(x for b in bl for x in b) == sorted(S)


S6 = range(1, 7)
assert is_partition([[1, 4], [2, 6], [3, 5]], S6) and not is_partition([[1, 2, 3], [3, 4], [5, 6]], S6) and not is_partition([[1, 6], [2, 5], [4]], S6)
# puzzle 3: four figures. By sizes: 1 uncut, 4 with a single one and a three, 3 with two and two, 6 with a two and two single ones, 1 with four single ones
four = [tuple(sorted(map(len, p))) for p in partitions([1, 2, 3, 4])]
assert {k: four.count(k) for k in set(four)} == {(4,): 1, (1, 3): 4, (2, 2): 3, (1, 1, 2): 6, (1, 1, 1, 1): 1} and 1+4+3+6+1 == 15
assert len(list(combinations(range(4), 2))) == 6
# the number of ways to cut the cake of the town has 346 digits (the triangle of Bell numbers)
r = [1]
for _ in range(240):
    q = [r[-1]]
    for x in r: q.append(q[-1]+x)
    r = q
assert len(str(r[0])) == 346 and str(r[0]).startswith('22913')
print('F1 6.4: all sums are right')
