"""The numbers of A2 1.5: panels with three switches, bad threes, the seven cards, the puzzles and the play."""
from itertools import combinations, product

ALL = range(8)
P = range(1, 8)


def made(front):
    """What one can make from the front panels, one entry for each order."""
    out = [0]
    for p in front: out += [x ^ p for x in out]
    return out


# The two storekeepers; 110 on 101 leaves 011; how 100, 010, 001 come out of the second front.
assert sorted(made([4, 2, 1])) == list(ALL) and set(made([6, 5, 3, 7])) == set(ALL)
assert 6 ^ 5 == 3 and 3 ^ 7 == 4 and 5 ^ 7 == 2 and 6 ^ 7 == 1

# Any four panels that are not 000: sixteen orders, each setting in exactly two ways.
for four in combinations(P, 4):
    m = made(four); assert len(m) == 16 and all(m.count(x) == 2 for x in ALL)
assert all(len(made(two)) == 4 for two in combinations(P, 2))

# Bad threes: seven of thirty-five, and each is a line of the drawing.
threes = list(combinations(P, 3)); bad = [t for t in threes if len(set(made(t))) < 8]
assert len(threes) == 35 and len(bad) == 7 == 7*6//(3*2) and 35-7 == 28 == 7*6*4//6
assert all(a ^ b == c for a, b, c in bad)
drawing = ['100 110 010', '010 011 001', '001 101 100', '100 111 011', '010 111 101', '001 111 110', '110 011 101']
assert {frozenset(int(x, 2) for x in s.split()) for s in drawing} == {frozenset(t) for t in bad}
assert all(sum({a, b} <= set(t) for t in bad) == 1 for a, b in combinations(P, 2)) and all(len(set(s) & set(t)) == 1 for s, t in combinations(bad, 2))

# The seven cards, and why there is no eighth one.
cards = [set(s) for s in '123 145 167 246 257 347 356'.split()]
assert all(len(a & b) == 1 for a, b in combinations(cards, 2))
assert not [c for c in combinations('1234567', 3) if all(len(set(c) & k) == 1 for k in cards)]
assert 7*7+7+1 == 57 and 5*5+5+1 == 31 and 57-55 == 2 and 1892-1871 == 21

# The puzzles: four switches, and three switches with three positions.
assert 2**4 == 16 and len({frozenset((0, x)) for x in range(1, 16)}) == 15 and 12 not in [2**k for k in range(10)]
V = [v for v in product(range(3), repeat=3) if any(v)]
assert len(V)+1 == 27 and len({frozenset((v, tuple(2*x % 3 for x in v))) for v in V}) == 13

# The play: four panels without a bad three can be found in seven ways, five panels in none.
none = lambda s: not any(set(b) <= set(s) for b in bad)  # noqa: E731
assert [sum(none(s) for s in combinations(P, k)) for k in (3, 4, 5)] == [28, 7, 0]
