"""The numbers of P1 1.3: the weights of Oliver, the drawers of the cabinet, and the form with noughts."""
from fractions import Fraction as F
from itertools import combinations, product

# three tries of Oliver, in the order garden, tea house, kite loft, orchard, ferry
one = [F(3, 10), F(4, 10), F(5, 10), F(4, 10), F(0)]
two = one[:4] + [F(-6, 10)]
three = [w / sum(one) for w in one]
assert sum(one) == F(16, 10) and sum(two) == 1 and two[2] + two[4] == F(-1, 10)
assert three == [F(3, 16), F(4, 16), F(5, 16), F(4, 16), 0] and sum(three) == 1


def close(sets, whole):
    """The smallest family with these sets, their opposites and their unions."""
    fam = {frozenset(), frozenset(whole)} | {frozenset(s) for s in sets}
    while True:
        new = fam | {frozenset(whole) - a for a in fam} | {a | b for a in fam for b in fam}
        if new == fam: return fam
        fam = new


fields = set(product((0, 1), repeat=2))                          # (ship bell, bread bell)
ship, bread = {f for f in fields if f[0]}, {f for f in fields if f[1]}
drawers = close([ship, bread], fields)
assert len(fields) == 4 and len(drawers) == 16 == 2**4
assert all(frozenset(c) in drawers for r in range(5) for c in combinations(fields, r))
# with rain there are eight cases, and "rain" is still in no drawer
cases = set(product((0, 1), repeat=3))
fam = close([{c for c in cases if c[0]}, {c for c in cases if c[1]}], cases)
assert len(fam) == 16 and frozenset(c for c in cases if c[2]) not in fam

# the play: the four questions
assert len(ship - bread) == 1 and len(ship | bread) == 3 and len({f for f in fields if f[0] == f[1]}) == 2

# the gentleman: eleven years of nights, each with the weight nought
assert 11 * 365 + 2 == 4017 and sum([F(0)] * 4017) == 0
assert sum(F(1, 2**n) for n in range(1, 60)) == 1 - F(1, 2**59)

# puzzles
assert 1 - F(30 + 25 + 20 + 15, 100) == F(1, 10)
eight = set(product((0, 1), repeat=3))
assert len(eight) == 8 and 2**8 == 256
assert len(close([{1}, {2}], {1, 2, 3, 4})) == 8 and frozenset({3}) not in close([{1}, {2}], {1, 2, 3, 4})
print('P1 1.3: all numbers agree')
