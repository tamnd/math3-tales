"""The numbers of P1 1.1: a red and a white die, the map of 36 pairs, and the events on it."""
from fractions import Fraction
from itertools import product

PAIRS = list(product(range(1, 7), repeat=2))  # (red, white)
EACH = Fraction(1, len(PAIRS))
WAYS = {s: sum(r + w == s for r, w in PAIRS) for s in range(2, 13)}
SEVEN = {p for p in PAIRS if sum(p) == 7}
RED6 = {p for p in PAIRS if p[0] == 6}
FOUR = {p for p in PAIRS if sum(p) == 4}
SMALL = {p for p in PAIRS if max(p) <= 3}


def chance(event):
    """The sum of the weights of the pairs in the event."""
    return sum((EACH for _ in event), Fraction(0))


if __name__ == '__main__':
    assert len(PAIRS) == 36 and sum(WAYS.values()) == 36
    assert list(WAYS.values()) == [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
    assert WAYS[7] == 6 * WAYS[2] and WAYS[3] == 2 == len({(1, 2), (2, 1)})
    assert sorted(SEVEN) == [(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)]
    assert SEVEN & RED6 == {(6, 1)} and len(SEVEN | RED6) == 11 == 6 + 6 - 1
    assert len(set(PAIRS) - SEVEN) == 30 and not SEVEN & FOUR and len(SEVEN | FOUR) == 9 == 6 + 3
    assert len(SMALL) == 9 and chance(SMALL) == Fraction(1, 4)
    assert {p for p in PAIRS if sum(p) == 12} <= RED6
    assert chance(SEVEN) == Fraction(6, 36) and chance(PAIRS) == 1 and chance(()) == 0
    # the bet: of the 7 cells that end it, 1 is good for Oliver. The second way is a long sum over the round in which it ends.
    q = 1 - chance(SEVEN) - Fraction(1, 36)
    assert Fraction(1, 36) / (1 - q) == Fraction(1, 7)
    assert abs(sum(float(q) ** n / 36 for n in range(400)) - 1 / 7) < 1e-12
    # think about it: two white dice; the larger number is 3; the wheel with three weights
    assert len({tuple(sorted(p)) for p in PAIRS}) == 21 == 6 + 15
    assert sum(max(p) == 3 for p in PAIRS) == 5 and sum(max(p) == 1 for p in PAIRS) == 1
    # history: three dice
    three = [sum(t) for t in product(range(1, 7), repeat=3)]
    assert len(three) == 216 and three.count(9) == 25 and three.count(10) == 27
    assert [len({tuple(sorted(t)) for t in product(range(1, 7), repeat=3) if sum(t) == s}) for s in (9, 10)] == [6, 6]
    two = list(product('HT', repeat=2))
    assert sum('H' in t for t in two) == 3 and len(two) == 4
    print('ok')
