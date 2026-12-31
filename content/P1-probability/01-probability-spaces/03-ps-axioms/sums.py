"""The numbers of P1 1.3: Oliver's breakfast forecast, the 16 questions of two bells, and the judge of the rooms."""
from fractions import Fraction as F
from itertools import combinations

FIRST = {'porridge': F(1, 2), 'pancakes': F(1, 2), 'eggs': F(2, 5), 'kippers': F(1, 5)}
REPAIRED = {**FIRST, 'toast': F(-3, 5)}
DIVIDED = {k: v / sum(FIRST.values()) for k, v in FIRST.items()}
ATOMS = ('door', 'kitchen', 'both', 'none')  # what one can hear in a night


def closure(whole, start):
    """The smallest family with the given sets that is closed under opposite and or."""
    family = {frozenset(), frozenset(whole)} | {frozenset(s) for s in start}
    while True:
        more = {frozenset(whole) - a for a in family} | {a | b for a in family for b in family}
        if more <= family:
            return family
        family |= more


class Rooms:
    """A set of rooms that is finite (inside=True) or has only finitely many rooms missing."""
    def __init__(self, listed, inside=True):
        self.listed, self.inside = frozenset(listed), inside

    def verdict(self):
        return 0 if self.inside else 1

    def disjoint(self, o):
        if self.inside and o.inside:
            return not self.listed & o.listed
        if self.inside:
            return self.listed <= o.listed
        return o.inside and o.listed <= self.listed  # two sets of the second kind always meet

    def union(self, o):
        if self.inside and o.inside:
            return Rooms(self.listed | o.listed)
        a, b = (self, o) if not self.inside else (o, self)
        return Rooms(a.listed - b.listed, False) if b.inside else Rooms(a.listed & b.listed, False)


if __name__ == '__main__':
    assert sum(FIRST.values()) == F(8, 5) and sum(REPAIRED.values()) == 1
    assert REPAIRED['eggs'] + REPAIRED['toast'] == F(-1, 5)
    assert REPAIRED['porridge'] + REPAIRED['pancakes'] + REPAIRED['eggs'] == F(7, 5)
    assert list(DIVIDED.values()) == [F(5, 16), F(5, 16), F(4, 16), F(2, 16)] and sum(DIVIDED.values()) == 1
    # two bells: closure, and a second way: all choices among four pieces
    door, kitchen = {'door', 'both'}, {'kitchen', 'both'}
    family = closure(ATOMS, [door, kitchen])
    every = {frozenset(c) for n in range(5) for c in combinations(ATOMS, n)}
    assert family == every and len(family) == 16
    assert [sum(len(a) == n for a in family) for n in range(5)] == [1, 4, 6, 4, 1]
    assert len(closure(ATOMS, [door])) == 4
    assert {'door', 'kitchen'} in family  # exactly one bell
    # think about it: {1} and {2} inside {1, 2, 3, 4}
    assert len(closure({1, 2, 3, 4}, [{1}, {2}])) == 8
    # the judge obeys the rule for two sets
    few = [frozenset(c) for n in range(4) for c in combinations(range(1, 7), n)]
    sets = [Rooms(c, i) for c in few for i in (True, False)]
    pairs = [(a, b) for a in sets for b in sets if a.disjoint(b)]
    assert len(pairs) > 100 and all(a.union(b).verdict() == a.verdict() + b.verdict() for a, b in pairs)
    print('ok')
